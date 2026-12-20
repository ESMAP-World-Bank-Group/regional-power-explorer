"""
National sources for Central Asia (data review lot 4, docs/data-review/LOT4_CENTRALASIA.md). Runs
after southasia_national.py; writes blocks of public/data/supply/<ISO3>.json and
public/data/trade/<ISO3>.json from the cited tables in data-source/raw/<ISO3>/.

  KAZ  Bureau of National Statistics: generation by plant type (thermal not split by fuel:
       BNS prints only fuel inputs; Ember's coal and gas split is its own) and balance.
       Capacity 2020-2025 and trade 2016-2025 by partner from KEGOC, the system operator.
       Peak from KEGOC and the government (europe_peaks.py). Tariffs: Almaty.
  TKM  Generation from the UN Statistics Division (2023 not used: every item repeats 2022).
       Exports only, by partner from the importers' records (Afghanistan, NSIA) and the
       regional dispatch centre CDC Energiya, over UNSD's and official totals. Capacity stays
       Ember. Tariff: business rate of the October 2017 decree, the latest found (no household
       price: see tariff_entries).
  KGZ  National Statistical Committee: generation and capacity by plant type, electricity
       balance. Partners from CDC Energiya where its flows fit within the balance's totals.
       Tariffs: NESK and Cabinet Resolution No. 227.
  TJK  TajStat: generation, capacity, balance. Thermal = all plants minus hydro (TajStat
       publishes the two), by plant type for 2025. Partners from CDC Energiya and
       Afghanistan's import records where they fit within TajStat's totals. Tariffs:
       government resolutions No. 546 and No. 165.
  UZB  Statistics Agency (SIAT): total, solar and wind generation, supply (generation plus net
       imports), capacity. Hydro from UNSD (the national questionnaire; 2025 from the Ministry
       of Energy), thermal = total minus the rest. Gross imports and exports from UNSD (their
       net equals SIAT's) and the 2025 energy balance. Partners from CDC Energiya and
       Afghanistan's import records where they fit. Tariffs: Resolution No. 204 as amended.

Thermal plants are shown as "Thermal" where the statistics do not split them by fuel
(Kazakhstan, Kyrgyzstan, Tajikistan, Uzbekistan): the review does not estimate a split.

UN Comtrade is no longer used for these countries: customs records miss most of the region's
flows (Kyrgyz imports from 2016, Tajik exports to Afghanistan, all Turkmen exports).

Usage:
  python tools/pipelines/centralasia_national.py
"""
from __future__ import annotations

import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from southasia_national import (RAW, SUPPLY, TRADE, OTHER, days, load, names, rate, rnd, rows,  # noqa: E402
                                write_json, write_tariffs)

FUELS = ['Coal', 'Gas', 'Oil & Other Fossil', 'Thermal', 'Nuclear', 'Hydro', 'Solar', 'Wind', 'Bioenergy',
         'Other Renewables', 'Other']
PARTNER_ISO = {'Russia': 'RUS', 'Kazakhstan': 'KAZ', 'Kyrgyzstan': 'KGZ', 'Tajikistan': 'TJK', 'Uzbekistan': 'UZB',
               'Turkmenistan': 'TKM', 'Afghanistan': 'AFG', 'Iran': 'IRN'}


def table(path: Path, value: str) -> dict[int, dict[str, float]]:
    """{year: {fuel or 'Total': value}} from a long table (year, fuel, value)."""
    out: dict[int, dict[str, float]] = defaultdict(dict)
    for r in rows(path):
        out[int(r['year'])][r['fuel']] = float(r[value])
    return dict(out)


def fuel_sum(data: dict[int, dict[str, float]], y: int) -> float:
    return sum(v for f, v in data[y].items() if f != 'Total')


def block(data: dict[int, dict[str, float]], tol: float) -> dict:
    """Consecutive years; a year missing from `data` stays, with every fuel None (drawn as a
    gap, left out of the region's total). Each year is checked against its published total."""
    years = list(range(min(data), max(data) + 1))
    for y, d in data.items():
        assert set(d) <= set(FUELS) | {'Total'}, (y, set(d) - set(FUELS))
        if 'Total' in d:
            assert abs(fuel_sum(data, y) - d['Total']) <= tol, (y, fuel_sum(data, y), d['Total'])
    fuels = {f: [None if data.get(y, {}).get(f) is None else rnd(data[y][f]) for y in years]
             for f in FUELS if any(f in data.get(y, {}) for y in years)}
    return {'years': years, 'fuels': fuels}


def balance(path: Path) -> dict[int, dict[str, float]]:
    return {int(r['year']): {k: float(r[k]) for k in ('generation', 'imports', 'exports')} for r in rows(path)}


def partners(table_rows: list[dict], display: dict, totals: dict[int, dict[str, float]],
             directions: tuple[str, ...] = ('imports', 'exports')) -> tuple[dict, dict]:
    """Flows by partner over national totals ({year: {direction: GWh}}), the rest to OTHER.
    A direction-year is not split (partners None, the total under OTHER) when no partner is
    published, or when the partners add up to more than the total beyond 0.5%: another
    basis (transit counted by the dispatch centre), not a rounding difference."""
    years = sorted(totals)
    per = {d: defaultdict(dict) for d in directions}
    for r in table_rows:
        y = int(r['year'])
        if y not in totals:
            continue
        name = display.get(PARTNER_ISO[r['partner']], r['partner'])
        for d in directions:
            v = float(r.get(f'{d}_gwh') or 0)
            if v:
                per[d][y][name] = per[d][y].get(name, 0.0) + v
    flows, unsplit = {}, {}
    for d in directions:
        names_d = {p for y in per[d] for p in per[d][y]}
        series = {p: [None] * len(years) for p in names_d | {OTHER}}
        unsplit[d] = {'none': [], 'over': []}
        for i, y in enumerate(years):
            tot = totals[y][d]
            got = per[d].get(y, {})
            s = sum(got.values())
            if got and s <= tot + max(0.5, 0.005 * tot):
                rest = rnd(tot - s)
                for p in names_d:
                    # a partner not named that year is unknown (None) while part of the total
                    # is unassigned; it is 0 only when the named partners make up the total
                    series[p][i] = rnd(got[p]) if p in got else (None if rest > 0.5 else 0.0)
                series[OTHER][i] = rest if rest > 0.5 else 0.0
                continue
            unsplit[d]['over' if got else 'none'].append(y)
            series[OTHER][i] = rnd(tot)
        flows[d] = {p: v for p, v in sorted(series.items(), key=lambda kv: (kv[0] == OTHER, -sum(x or 0 for x in kv[1])))
                    if any(v)}
    return flows, unsplit


def runs(years: list[int]) -> str:
    out: list[list[int]] = []
    for y in years:
        if out and y == out[-1][1] + 1:
            out[-1][1] = y
        else:
            out.append([y, y])
    return ', '.join(f'{a}' if a == b else f'{a}-{b}' for a, b in out)


def not_split(unsplit: dict, totals: dict) -> str:
    """'Not split by partner: imports 2015, 2017; exports 2015-2018.' (years with a total above 0)."""
    parts = []
    for d, u in unsplit.items():
        ys = sorted(y for y in u['none'] + u['over'] if totals[y][d] > 0.5)
        if ys:
            parts.append(f'{d} {runs(ys)}')
    return f"Not split by partner: {'; '.join(parts)}." if parts else ''


# ── countries ────────────────────────────────────────────────────────────────

def kazakhstan(display: dict) -> None:
    raw = RAW / 'KAZ'
    cap = block(table(raw / 'kaz_capacity_kegoc.csv', 'mw'), tol=0.6)
    tr = rows(raw / 'kaz_trade_kegoc.csv')
    totals = {int(r['year']): {'imports': float(r['imports_gwh'] or 0), 'exports': float(r['exports_gwh'] or 0)}
              for r in tr if r['partner'] == 'TOTAL'}
    years = sorted(totals)
    assert years == list(range(years[0], years[-1] + 1)), years
    flows, unsplit = partners([r for r in tr if r['partner'] != 'TOTAL'], display, totals)
    assert not any(u['over'] for u in unsplit.values()), unsplit
    g = table(raw / 'kaz_generation_bns.csv', 'gwh')
    gen = block(g, tol=0)
    bal = balance(raw / 'kaz_balance_bns.csv')
    assert sorted(bal) == gen['years'], (sorted(bal), gen['years'])
    for y in gen['years']:
        # the plant types add up to BNS's energy balance, which is up to 307 GWh (2025) above its
        # production series; both are kept as printed
        gap = fuel_sum(g, y) - bal[y]['generation']
        assert -6 <= gap <= 310, (y, gap)
    path = SUPPLY / 'KAZ.json'
    supply = load(path)
    supply['generation'] = {
        'source': 'BNS, Bureau of National Statistics (Kazakhstan)', 'unit': 'GWh', **gen,
        'note': ('Thermal: coal, gas and oil plants, not split by fuel. From 2021 thermal is the energy '
                 "balance's total minus renewables. Biogas not printed before 2018 or for 2019; inside thermal in 2021."),
        'demand': [rnd(fuel_sum(g, y) + bal[y]['imports'] - bal[y]['exports']) for y in gen['years']],
        'demand_note': "Generation plus imports minus exports (BNS energy balance).",
    }
    supply['capacity'] = {'source': 'KEGOC, annual reports', 'unit': 'MW', **cap,
                          'note': 'Installed capacity on 31 December. Gas includes steam units that can also burn fuel oil.'}
    write_json(path, supply)
    write_json(TRADE / 'KAZ.json', {
        'country': display['KAZ'], 'unit': 'GWh', 'source': 'KEGOC, annual reports and market analyses',
        'note': ('Physical flows recorded by the system operator, calendar year. Central Asian partners are not '
                 "always named. Net imports differ from the statistics bureau's balance used for demand."),
        'years': years, **flows,
    })
    print(f"KAZ: generation {gen['years'][0]}-{gen['years'][-1]} (BNS), capacity {cap['years'][0]}-{cap['years'][-1]}, trade {years[0]}-{years[-1]} (KEGOC)")


def turkmenistan(display: dict) -> None:
    raw = RAW / 'TKM'
    g = table(raw / 'tkm_generation_unsd.csv', 'gwh')
    gen = block(g, tol=1.0)          # UNSD rounds its items: gas + hydro is 1 GWh off in 2017 and 2020
    assert 2023 not in g and gen['years'][-1] == 2024, gen['years']
    tr = rows(raw / 'tkm_trade.csv')
    exports = {int(r['year']): float(r['exports_gwh']) for r in tr if r['partner'] == 'TOTAL'}
    totals = {y: {'exports': v} for y, v in exports.items()}
    flows, unsplit = partners([r for r in tr if r['partner'] != 'TOTAL'], display, totals, directions=('exports',))
    assert not unsplit['exports']['over'], unsplit
    path = SUPPLY / 'TKM.json'
    supply = load(path)
    supply['generation'] = {
        'source': 'UNSD, Energy Statistics Database', 'unit': 'GWh', **gen,
        'note': ("Gross generation. Thermal: UNSD's combustible fuels (gas-fired plants, some turbines can also "
                 'run on diesel). 2023 left out: UNSD repeats 2022 for every item. Totals are round in 2019, 2021 '
                 'and 2022; 2024 is a new UNSD balance, its source not stated; hydro not given for 2024.'),
        'demand': [rnd(fuel_sum(g, y) - exports[y]) if y in exports and y in g else None for y in gen['years']],
        'demand_note': 'Generation minus exports, where both are published; no imports reported.',
    }
    write_json(path, supply)
    write_json(TRADE / 'TKM.json', {
        'country': display['TKM'], 'unit': 'GWh', 'source': 'UNSD; importers and CDC Energiya by partner',
        'note': ("Exports only, no imports reported. Totals from UNSD, 2020 from the Minister of Energy (5.5 TWh). "
                 "Partners from Afghanistan's import records and the regional dispatch centre; the rest, Iran "
                 "included, not specified. UNSD's 2019 total (below the importers' records) and 2022-2024 totals "
                 '(the 2022 plan, 9 TWh) not used.'),
        'years': sorted(totals), 'imports': {}, **flows,
    })
    print(f"TKM: generation {gen['years'][0]}-{gen['years'][-1]} (UNSD, 2023 empty), exports {runs(sorted(totals))}")


def kyrgyzstan(display: dict) -> None:
    raw = RAW / 'KGZ'
    g = table(raw / 'kgz_generation_nsc.csv', 'gwh')
    gen = block(g, tol=0.2)
    bal = balance(raw / 'kgz_balance_nsc.csv')
    assert sorted(bal) == gen['years'], (sorted(bal), gen['years'])
    for y in gen['years']:
        assert abs(fuel_sum(g, y) - bal[y]['generation']) <= 0.2, (y, fuel_sum(g, y), bal[y])
    cap = block(table(raw / 'kgz_capacity_nsc.csv', 'mw'), tol=0.2)
    flows, unsplit = partners(rows(raw / 'kgz_trade_cdc.csv'), display, bal)
    path = SUPPLY / 'KGZ.json'
    supply = load(path)
    supply['generation'] = {
        'source': 'NSC, National Statistical Committee (Kyrgyz Republic)', 'unit': 'GWh', **gen,
        'note': 'Thermal: fossil-fuel plants, not split by fuel. Other: plant type not stated (2025).',
        'demand': [rnd(fuel_sum(g, y) + bal[y]['imports'] - bal[y]['exports']) for y in gen['years']],
        'demand_note': 'Generation plus imports minus exports (NSC balance).',
    }
    supply['capacity'] = {'source': 'NSC, National Statistical Committee (Kyrgyz Republic)', 'unit': 'MW', **cap,
                          'note': 'Installed capacity. Hydro falls and thermal rises in 2021, as published.'}
    write_json(path, supply)
    write_json(TRADE / 'KGZ.json', {
        'country': display['KGZ'], 'unit': 'GWh', 'source': 'NSC balance; CDC Energiya by partner',
        'note': ('Totals from the NSC balance (imports include transit). Partners from the regional dispatch '
                 f"centre where they match these totals within 0.5%. {not_split(unsplit, bal)}").strip(),
        'years': sorted(bal), **flows,
    })
    print(f"KGZ: generation, capacity, trade {gen['years'][0]}-{gen['years'][-1]} (NSC); unsplit {unsplit}")


def tajikistan(display: dict) -> None:
    raw = RAW / 'TJK'
    g = table(raw / 'tjk_generation_tajstat.csv', 'gwh')
    gen = block(g, tol=0.2)
    bal = balance(raw / 'tjk_balance_tajstat.csv')
    assert sorted(bal) == gen['years'], (sorted(bal), gen['years'])
    for y in gen['years']:
        # the 2025 split comes from the January-December report (23,989.9); the yearbook's final total is 23,983
        assert abs(fuel_sum(g, y) - bal[y]['generation']) <= (7.0 if y == 2025 else 1.0), (y, fuel_sum(g, y), bal[y])
    cap = block(table(raw / 'tjk_capacity_tajstat.csv', 'mw'), tol=0.2)
    flows, unsplit = partners(rows(raw / 'tjk_trade_partners.csv'), display, bal)
    path = SUPPLY / 'TJK.json'
    supply = load(path)
    supply['generation'] = {
        'source': 'TajStat, statistical yearbooks', 'unit': 'GWh', **gen,
        'note': ('Thermal: all plants minus hydro, as TajStat publishes them (fossil-fuel plants, not split; small '
                 'solar output included until 2024). 2025 by plant type from the January-December report '
                 '(23,990 GWh; final total 23,983).'),
        'demand': [rnd(fuel_sum(g, y) + bal[y]['imports'] - bal[y]['exports']) for y in gen['years']],
        'demand_note': 'Generation plus imports minus exports (TajStat balance).',
    }
    supply['capacity'] = {'source': 'TajStat, statistical yearbooks', 'unit': 'MW', **cap,
                          'note': 'Thermal: all plants minus hydro. Hydro 5,000 MW in 2017 as published.'}
    write_json(path, supply)
    write_json(TRADE / 'TJK.json', {
        'country': display['TJK'], 'unit': 'GWh', 'source': 'TajStat balance; CDC Energiya and NSIA by partner',
        'note': ("Totals from TajStat's balance. Partners from the regional dispatch centre and Afghanistan's "
                 f"import records where they match these totals within 0.5%. {not_split(unsplit, bal)}").strip(),
        'years': sorted(bal), **flows,
    })
    print(f"TJK: generation and trade {gen['years'][0]}-{gen['years'][-1]}, capacity {cap['years'][0]}-{cap['years'][-1]} "
          f"(TajStat); unsplit {unsplit}")


def uzbekistan(display: dict) -> None:
    raw = RAW / 'UZB'
    g = table(raw / 'uzb_generation.csv', 'gwh')
    for y, d in g.items():   # thermal: SIAT's total minus hydro, solar and wind
        d['Thermal'] = round(d['Total'] - d['Hydro'] - d['Solar'] - d['Wind'], 6)
        assert d['Thermal'] > 0, (y, d)
    gen = block(g, tol=0.01)
    bal = {int(r['year']): {k: float(r[k]) for k in ('generation', 'supply', 'imports', 'exports')}
           for r in rows(raw / 'uzb_balance.csv')}
    assert sorted(bal) == gen['years'], (sorted(bal), gen['years'])
    for y in gen['years']:
        b = bal[y]
        assert abs(fuel_sum(g, y) - b['generation']) < 0.01, (y, fuel_sum(g, y), b)
        # SIAT's supply (generation plus imports minus exports) against UNSD's or stat.uz's gross flows
        assert abs(b['generation'] + b['imports'] - b['exports'] - b['supply']) <= 1.0, (y, b)
    c = table(raw / 'uzb_capacity_siat.csv', 'mw')
    for y, d in c.items():   # other: SIAT's total minus thermal and hydro (solar, wind, small plants)
        d['Other'] = round(d['Total'] - d['Thermal'] - d['Hydro'], 6) + 0.0   # + 0.0: no -0.0
        assert d['Other'] >= 0, (y, d)
    cap = block(c, tol=0.01)
    flows, unsplit = partners(rows(raw / 'uzb_trade_partners.csv'), display, bal)
    path = SUPPLY / 'UZB.json'
    supply = load(path)
    supply['generation'] = {
        'source': 'Statistics Agency (SIAT); hydro from UNSD', 'unit': 'GWh', **gen,
        'note': ("Thermal: SIAT's total minus hydro, solar and wind (gas, coal and oil plants, not split; "
                 'unidentified other plants included). Hydro from the UN Statistics Division, 2025 from the '
                 'Ministry of Energy (rounded). 2025 preliminary.'),
        'demand': [rnd(bal[y]['supply']) for y in gen['years']],
        'demand_note': "SIAT's electricity supply: generation plus imports minus exports.",
    }
    supply['capacity'] = {'source': 'Statistics Agency (SIAT)', 'unit': 'MW', **cap,
                          'note': ('Other: total minus thermal and hydro (solar, wind, small plants). Hydro 3.8 GW in '
                                   "2023 and 3.1 GW in 2024 as published; the Ministry gives 2.4 GW at the start of 2026. "
                                   '2025 preliminary.')}
    write_json(path, supply)
    write_json(TRADE / 'UZB.json', {
        'country': display['UZB'], 'unit': 'GWh', 'source': 'UNSD and stat.uz; CDC Energiya and NSIA by partner',
        'note': ('Totals from UNSD (2015-2024, net equal to SIAT) and the 2025 energy balance; 2015-2017 likely '
                 "include transit. Partners from the regional dispatch centre and Afghanistan's import records "
                 f"where they match these totals within 0.5%. {not_split(unsplit, bal)}").strip(),
        'years': sorted(bal), **flows,
    })
    print(f"UZB: generation, capacity, trade {gen['years'][0]}-{gen['years'][-1]} (SIAT, UNSD); unsplit {unsplit}")


# ── tariffs ──────────────────────────────────────────────────────────────────

def weighted(t: list[dict], customer: str, band: str, periods: list[tuple[str, str, str]], taxes: str = '') -> float:
    """Tariff weighted by days in force over 2025; periods = (period text, first day, last day)."""
    total = 0.0
    for text, a, b in periods:
        hit = [r for r in t if r['customer'].startswith(customer) and r['band'].startswith(band)
               and r['period'].startswith(text) and r.get('taxes', '').startswith(taxes)]
        assert len(hit) == 1, (customer, band, text, taxes, len(hit))
        total += float(hit[0]['value']) * days(a, b)
    assert sum(days(a, b) for _, a, b in periods) == 365, periods
    return total / 365


def tariff_entries() -> dict[str, dict]:
    out = {}
    # Kazakhstan: Almaty's guaranteed supplier; households on the flat tariff with VAT, non-household
    # group 2 without; three tariffs each in 2025, weighted by days.
    t, fx = rows(RAW / 'KAZ' / 'kaz_tariffs_2025.csv'), rows(RAW / 'KAZ' / 'kaz_fx.csv')[0]
    usd = float(fx['per_usd'])
    res = weighted(t, 'Household', 'flat (group 1', [('2025-01-01', '2025-01-01', '2025-07-14'),
                                                     ('2025-07-15', '2025-07-15', '2025-08-31'),
                                                     ('2025-09-01', '2025-09-01', '2025-12-31')], taxes='incl.')
    ind = weighted(t, 'Non-household (group 2', 'flat', [('2025-01-01', '2025-01-01', '2025-07-14'),
                                                         ('2025-07-15', '2025-07-15', '2025-09-30'),
                                                         ('2025-10-01', '2025-10-01', '2025-12-31')], taxes='excl.')
    out['KAZ'] = {'res': round(res / usd, 4), 'ind': round(ind / usd, 4), 'year': 2025,
                  'source': 'Energosbyt Almaty, tariff notices',
                  'note': ('Almaty: households on the flat tariff with VAT, business and industry (group 2) without; '
                           'three tariffs each, weighted by days; 2025 at the central bank rate.')}
    # Turkmenistan: the October 2017 decree, the latest schedule found; households with VAT,
    # business without, at the fixed official rate.
    t, fx = rows(RAW / 'TKM' / 'tkm_tariffs_2017.csv'), rows(RAW / 'TKM' / 'tkm_fx.csv')[0]
    usd = float(fx['per_usd'])
    # No household figure: the 2017 rate applied above a free allowance (size not in the sources),
    # abolished in 2019 for unpublished "preferential prices".
    ind = rate(t, 'Business', 'all consumption', 'from 2017-11')
    out['TKM'] = {'res': None, 'ind': round(ind / usd, 4), 'year': 2017,
                  'source': 'Presidential decree, October 2017',
                  'note': ('Business rate without VAT, latest schedule found; no household price: the 2017 rate '
                           'applied above a free allowance, and household prices since 2019 are not published; at '
                           'the official rate of 3.5 manat per dollar.')}
    # Kyrgyzstan: 300 kWh a month sits in the first block (700 kWh); households pay no tax;
    # industry without VAT and sales tax; new tariffs from 1 May.
    t, fx = rows(RAW / 'KGZ' / 'kgz_tariffs_2025.csv'), rows(RAW / 'KGZ' / 'kgz_fx.csv')[0]
    usd = float(fx['per_usd'])
    kg = [('1 Jan', '2025-01-01', '2025-04-30'), ('1 May', '2025-05-01', '2025-12-31')]
    res = weighted(t, 'Households (население), except', 'first 700', kg)
    ind = weighted(t, 'Industr', 'flat', kg)
    out['KGZ'] = {'res': round(res / usd, 4), 'ind': round(ind / usd, 4), 'year': 2025,
                  'source': 'NESK and Cabinet Resolution No. 227',
                  'note': ('Households at 300 kWh a month (first block), no tax; industry without VAT and sales tax; '
                           'new tariffs from 1 May, weighted by days; 2025 at the central bank rate.')}
    # Tajikistan: resolutions No. 546 and No. 165 (from 1 April); VAT treatment not stated.
    t, fx = rows(RAW / 'TJK' / 'tjk_tariffs_2025.csv'), rows(RAW / 'TJK' / 'tjk_fx.csv')[0]
    usd = float(fx['per_usd'])
    tj = [('1 Jan', '2025-01-01', '2025-03-31'), ('1 Apr', '2025-04-01', '2025-12-31')]
    res = weighted(t, 'Households', 'flat', tj)
    ind = weighted(t, 'Industrial and non-industrial', 'flat', tj)
    out['TJK'] = {'res': round(res / usd, 4), 'ind': round(ind / usd, 4), 'year': 2025,
                  'source': 'Tajik government, resolutions No. 546 and No. 165',
                  'note': ('Tariffs as set, VAT treatment not stated; household rates as reported in the press; new '
                           'tariffs from 1 April, weighted by days; 2025 at the central bank rate.')}
    # Uzbekistan: CoM Resolution No. 204 as amended (new blocks from 1 May); a household using
    # 300 kWh a month pays the base norm (200 kWh) and the next slice; tariffs include VAT.
    t, fx = rows(RAW / 'UZB' / 'uzb_tariffs_2025.csv'), rows(RAW / 'UZB' / 'uzb_fx.csv')[0]
    usd, vat = float(fx['per_usd']), float(fx['tax_rate'])
    uz = [('2025-01-01', '2025-01-01', '2025-04-30'), ('2025-05-01', '2025-05-01', '2025-12-31')]
    hh = 'household (tariff group III, other household consumers)'
    base = weighted(t, hh, '0-200 kWh', uz)
    nxt = weighted(t, hh, '201-', uz)   # 201-1000 to April, 201-500 from May
    ind = weighted(t, 'legal entity (groups I and II): all other', 'flat', uz)
    out['UZB'] = {'res': round((200 * base + 100 * nxt) / 300 / usd, 4), 'ind': round(ind / (1 + vat) / usd, 4),
                  'year': 2025, 'source': 'Uzbek government, Resolution No. 204 as amended',
                  'note': ('Households at 300 kWh a month (two blocks) with VAT, legal entities (flat rate) without; '
                           'new tariffs from 1 May, weighted by days; 2025 at the central bank rate.')}
    return out


def run() -> None:
    display = names()
    kazakhstan(display)
    turkmenistan(display)
    kyrgyzstan(display)
    tajikistan(display)
    uzbekistan(display)
    write_tariffs(tariff_entries(), drop=[])


if __name__ == '__main__':
    run()
