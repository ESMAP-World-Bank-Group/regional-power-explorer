"""
National sources for the Eastern Africa Power Pool and Madagascar (data review lot 5,
docs/data-review/LOT5_EAPP.md). Runs after centralasia_national.py; writes blocks of
public/data/supply/<ISO3>.json and public/data/trade/<ISO3>.json from the cited tables in
data-source/raw/<ISO3>/ and data-source/raw/EAPP/.

Flows between members come from EAPP's Practitioner's Quarterly Bulletins
(data-source/raw/EAPP/eapp_flows.csv): gross energy per line and direction, calendar years
2020-2022 as printed, 2024-2025 as the sum of four published quarters. 2023 cannot be
rebuilt (the bulletin for its fourth quarter is not online). They split a country's national
import and export totals by partner where they fit within them (the rule of lot 4).

  KEN  KNBS (Economic Survey): generation by plant type (geothermal on its own), balance and
       capacity on 31 December, calendar years. Partners from EAPP. Peak from EPRA
       (europe_peaks.py). Tariffs: EPRA.
  ETH  Ministry of Water and Energy to 2020-21, EEP from 2021-22, by Ethiopian fiscal year
       (8 July to 7 July): Ember's years are these fiscal years relabelled. Exports by
       partner from EEP over the National Bank's totals. Tariffs: EEU, five steps in 2025.
  DJI  EDD's supply via INSTAD and the central bank: local generation is supply minus
       imports from Ethiopia. Ember's capacity is removed (wind before the only wind farm
       opened); no annual series is published. Tariffs: EDD's 2020 grid.
  RWA  RURA quarterly statistics (NISR for 2021 and 2024), plant by plant; 2016 left out
       (one quarter misses a plant). Rwanda's shares of the shared Ruzizi II and Rusumo
       plants are imports, as REG and RURA report them. Capacity from REG at 30 June.
  BDI  REGIDESO (AREEN reports, INSBU's monthly bulletin from 2023). Ruzizi I (DR Congo),
       Ruzizi II and Rusumo are imports. Capacity from AREEN.
  LBY  GECOL: through the Arab Union of Electricity for 2015-2018, the statistics bureau's
       yearbooks for 2022-2024; 2019-2021 not published. Capacity: AUE, 2015-2018. Tariff:
       Cabinet Decision 92 of 2023 at the IMF average of the official rate.

Usage:
  python tools/pipelines/eapp_national.py
"""
from __future__ import annotations

import calendar
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from southasia_national import (RAW, SUPPLY, TRADE, OTHER, days, fy_label, load, names, rate, rnd,  # noqa: E402
                                rows, write_json, write_tariffs)
from centralasia_national import runs, weighted  # noqa: E402

# EAPP's first quarter of 2025 comes from its website (bulletin 13 is not online). Its Uganda to
# Kenya value (17.0 GWh, against 54-84 in other quarters) does not fit EPRA's and KPLC's
# figures, so Kenya's 2025 imports from Uganda are left unknown
EAPP_UGA_KEN_2025 = False

FUELS = ['Coal', 'Gas', 'Oil & Other Fossil', 'Thermal', 'Nuclear', 'Hydro', 'Geothermal', 'Solar', 'Wind',
         'Bioenergy', 'Other Renewables', 'Other']


def table(path: Path, value: str, start: int = 0) -> dict[int, dict[str, float]]:
    """{year: {fuel or 'Total': value}} from a long table (year, fuel, value), from `start`."""
    out: dict[int, dict[str, float]] = defaultdict(dict)
    for r in rows(path):
        if r[value] != '' and int(r['year']) >= start:
            out[int(r['year'])][r['fuel']] = float(r[value])
    return dict(out)


def fuel_sum(data: dict[int, dict[str, float]], y: int) -> float:
    return sum(v for f, v in data[y].items() if f != 'Total')


def block(data: dict[int, dict[str, float]], tol: float, fiscal: bool = False, zero: tuple[str, ...] = ()) -> dict:
    """Consecutive years; a year missing from `data` stays, with every fuel None (drawn as a
    gap, left out of the region's total). Each year is checked against its published total.
    Fiscal: `years` are the years each fiscal year starts, labelled "2024-25".
    `zero`: categories that are 0, not unknown, in a published year that does not list them:
    the year's parts add up to its total (an unsplit "Thermal" once gas and oil are printed
    apart, diesel plants no longer running)."""
    years = list(range(min(data), max(data) + 1))
    for y, d in data.items():
        assert set(d) <= set(FUELS) | {'Total'}, (y, set(d) - set(FUELS))
        if 'Total' in d:
            assert abs(fuel_sum(data, y) - d['Total']) <= tol, (y, fuel_sum(data, y), d['Total'])

    def value(y: int, f: str):
        d = data.get(y, {})
        if f in d:
            return rnd(d[f])
        if f in zero and 'Total' in d:
            return 0.0
        return None
    fuels = {f: [value(y, f) for y in years] for f in FUELS if any(f in data.get(y, {}) for y in years)}
    out = {'years': years, 'fuels': fuels}
    if fiscal:
        out = {'basis': 'fiscal', 'period_labels': [fy_label(y) for y in years], **out}
    return out


def balance(path: Path) -> dict[int, dict[str, float]]:
    return {int(r['year']): {k: float(r[k] or 0) for k in ('generation', 'imports', 'exports')} for r in rows(path)}


def eapp(iso: str, display: dict) -> dict[int, dict[str, dict[str, float]]]:
    """{year: {'imports'|'exports': {partner: GWh}}} for one member, from EAPP's bulletins."""
    out: dict = defaultdict(lambda: {'imports': {}, 'exports': {}})
    for r in rows(RAW / 'EAPP' / 'eapp_flows.csv'):
        v = float(r['gwh'])
        if r['to_iso'] == iso:
            out[int(r['year'])]['imports'][display[r['from_iso']]] = v
        if r['from_iso'] == iso:
            out[int(r['year'])]['exports'][display[r['to_iso']]] = v
    return out


def split(per: dict, totals: dict[int, dict[str, float]], directions: tuple[str, ...] = ('imports', 'exports')):
    """Flows by partner over national totals ({year: {direction: GWh}}), the rest to OTHER.
    A direction-year is not split (partners None, the total under OTHER) when no partner is
    published, or when the partners add up to more than the total beyond max(0.5 GWh, 0.5%)."""
    years = sorted(totals)
    flows, unsplit = {}, {}
    for d in directions:
        names_d = {p for y in years for p, v in per.get(y, {}).get(d, {}).items() if v is not None}
        series = {p: [None] * len(years) for p in names_d | {OTHER}}
        unsplit[d] = {'none': [], 'over': []}
        for i, y in enumerate(years):
            tot = totals[y][d]
            got = {p: v for p, v in per.get(y, {}).get(d, {}).items() if v is not None}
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


def not_split(unsplit: dict, totals: dict, labels: dict | None = None) -> str:
    """'Not split by partner: imports 2015-2019, 2023.' (years with a total above 0.5 GWh)."""
    parts = []
    for d, u in unsplit.items():
        ys = sorted(y for y in u['none'] + u['over'] if totals[y][d] > 0.5)
        if ys:
            parts.append(f"{d} {', '.join(labels[y] for y in ys) if labels else runs(ys)}")
    return f"Not split by partner: {'; '.join(parts)}." if parts else ''


# ── countries ────────────────────────────────────────────────────────────────

def kenya(display: dict) -> None:
    raw = RAW / 'KEN'
    g = table(raw / 'ken_generation_knbs.csv', 'gwh')
    gen = block(g, tol=0.2)
    bal = balance(raw / 'ken_balance_knbs.csv')
    assert sorted(bal) == gen['years'], (sorted(bal), gen['years'])
    for y in gen['years']:
        assert abs(fuel_sum(g, y) - bal[y]['generation']) <= 0.2, (y, fuel_sum(g, y), bal[y])
    cap = block(table(raw / 'ken_capacity_knbs.csv', 'mw'), tol=0.2)
    # Partners: Uganda from Uganda's own records (ERA: its sales to and purchases from Kenya,
    # 2015-2024), Ethiopia from EAPP's bulletins. Not used: EAPP's Kenya-Tanzania 2025 (with
    # Uganda's recorded purchases of 34.7 GWh it would exceed KNBS's exports) and KPLC's
    # partners (July-June years).
    per: dict = defaultdict(lambda: {'imports': {}, 'exports': {}})
    for r in rows(RAW / 'UGA' / 'uga_trade_era.csv'):
        if r['partner'] == 'Kenya':
            y = int(r['year'])
            if r['exports_gwh']:
                per[y]['imports'][display['UGA']] = float(r['exports_gwh'])
            if r['imports_gwh']:
                per[y]['exports'][display['UGA']] = float(r['imports_gwh'])
    for y, d in eapp('KEN', display).items():
        if display['ETH'] in d['imports']:
            per[y]['imports'][display['ETH']] = d['imports'][display['ETH']]
        if y == 2025 and EAPP_UGA_KEN_2025 and display['UGA'] in d['imports']:
            per[y]['imports'][display['UGA']] = d['imports'][display['UGA']]
    flows, unsplit = split(per, bal)
    path = SUPPLY / 'KEN.json'
    supply = load(path)
    supply['generation'] = {
        'source': 'KNBS, Economic Survey', 'unit': 'GWh', **gen,
        'note': ('Generation of grid and public mini-grid plants; own-use plants, rooftop solar among them, not '
                 'counted. Oil: fuel-oil and diesel engines, kerosene gas turbines. Bioenergy: a sugar mill\'s bagasse '
                 'plant to 2018, then a 2 MW biogas plant. 2025 provisional.'),
        'demand': [rnd(fuel_sum(g, y) + bal[y]['imports'] - bal[y]['exports']) for y in gen['years']],
        'demand_note': 'Generation plus imports minus exports (KNBS).',
    }
    supply['capacity'] = {'source': 'KNBS, Economic Survey', 'unit': 'MW', **cap,
                          'note': ('Installed capacity on 31 December. The 200 MW supplied from Ethiopia over the HVDC '
                                   'line, which KNBS adds to its total from 2022, is left out.')}
    write_json(path, supply)
    write_json(TRADE / 'KEN.json', {
        'country': display['KEN'], 'unit': 'GWh', 'source': "KNBS; Uganda's records and EAPP by partner",
        'note': ("Totals from KNBS. Partners where they do not exceed these totals by more than 0.5%: Uganda from "
                 "Uganda's records (ERA), Ethiopia from EAPP's quarterly bulletins. From 2025 Ethiopian power wheeled "
                 f"to Tanzania is in both imports and exports. {not_split(unsplit, bal)}").strip(),
        'years': sorted(bal), **flows,
    })
    print(f"KEN: generation, capacity, trade {gen['years'][0]}-{gen['years'][-1]} (KNBS); unsplit {unsplit}")


def ethiopia(display: dict) -> None:
    raw = RAW / 'ETH'
    g = table(raw / 'eth_generation.csv', 'gwh', start=2014)
    gen = block(g, tol=0.5, fiscal=True, zero=('Thermal', 'Bioenergy'))
    tr = rows(raw / 'eth_trade.csv')
    totals = {int(r['year']): {'exports': float(r['exports_gwh'])} for r in tr if r['partner'] == 'TOTAL'}
    assert sorted(totals) == gen['years'], (sorted(totals), gen['years'])
    per: dict = defaultdict(lambda: {'exports': {}})
    for r in tr:
        if r['partner'] != 'TOTAL' and r['exports_gwh']:
            per[int(r['year'])]['exports'][r['partner']] = float(r['exports_gwh'])
    flows, unsplit = split(per, totals, directions=('exports',))
    assert not unsplit['exports']['over'], unsplit
    # Reppie (waste to energy, from 2019): inside the ministry's thermal row in 2019-20 and 2020-21
    for i, y in enumerate(gen['years']):
        if y in (2019, 2020):
            gen['fuels']['Bioenergy'][i] = None
    cap = block(table(raw / 'eth_capacity.csv', 'mw', start=2014), tol=1.0, fiscal=True)
    cap['fuels']['Thermal'][cap['years'].index(2021)] = 0.0   # the ministry's 25 MW that year is Reppie
    pk = rows(raw / 'eth_peak_fiscal.csv')
    py = [int(r['year']) for r in pk]
    labels = {y: fy_label(y) for y in gen['years']}
    path = SUPPLY / 'ETH.json'
    supply = load(path)
    supply['generation'] = {
        'source': 'MoWE and EEP (Ministry of Water and Energy to 2020-21, EEP from 2021-22)', 'unit': 'GWh', **gen,
        'note': ('Ethiopian fiscal year (8 July to 7 July). Interconnected system. Ministry of Water and Energy to '
                 '2020-21, EEP from 2021-22 (the two agree where both exist). Bioenergy: the Reppie waste-to-energy '
                 "plant (from 2019; inside thermal in 2019-20 and 2020-21). Thermal: the ministry's thermal plants, "
                 'mainly diesel.'),
        'demand': [rnd(fuel_sum(g, y) - totals[y]['exports']) for y in gen['years']],
        'demand_note': ('Generation minus exports (National Bank of Ethiopia to 2020-21, EEP from 2021-22), fiscal '
                        'year; no imports.'),
    }
    supply['capacity'] = {'source': 'MoWE and EEP (Ministry of Water and Energy to 2021-22, EEP from 2022-23)', 'unit': 'MW', **cap,
                          'note': ('Fiscal year. Ministry net installed capacity to 2021-22, EEP installed capacity of the '
                                   'interconnected system at the end of the fiscal year from 2022-23, without the diesel '
                                   'plants being decommissioned.')}
    supply['peak'] = {
        'source': 'EEP, Facts in Brief', 'unit': 'MW', 'basis': 'fiscal',
        'note': ('Peak load of the interconnected system, suppressed by load shedding, as EEP notes; 2021-22 without '
                 'Tekeze. Fiscal year (8 July to 7 July); date not published.'),
        'years': py, 'period_labels': [fy_label(y) for y in py], 'values': [float(r['mw']) for r in pk],
        'dates': [None for _ in pk],
    }
    write_json(path, supply)
    write_json(TRADE / 'ETH.json', {
        'country': display['ETH'], 'unit': 'GWh', 'source': 'NBE annual reports to 2020-21; EEP from 2021-22 and by partner',
        'note': ("Exports only. Ethiopian fiscal year (8 July to 7 July). Totals from the National Bank's annual "
                 'reports to 2020-21 and from EEP after (the bank counts data mining as exports from 2024-25); '
                 f"partners from EEP. {not_split(unsplit, totals, labels)}").strip(),
        'year_basis': 'fiscal', 'years': sorted(totals), 'period_labels': [fy_label(y) for y in sorted(totals)],
        'imports': {}, **flows,
    })
    print(f"ETH: generation and exports {gen['period_labels'][0]} to {gen['period_labels'][-1]} (MoWE, EEP, NBE)")


def djibouti(display: dict) -> None:
    raw = RAW / 'DJI'
    t = defaultdict(dict)
    supply_only = {}
    for r in rows(raw / 'dji_supply_edd.csv'):
        if r['fuel'] == 'Supply':   # EDD's supply where its split is not published (2019)
            supply_only[int(r['year'])] = float(r['gwh'])
            continue
        t[int(r['year'])][r['fuel']] = float(r['gwh'])
    years = sorted(t)
    assert all(set(t[y]) == {'Total', 'Imports'} for y in years), t
    # local plants: diesel until the Ghoubet wind farm (10 September 2023), then diesel and
    # wind, which the statistics do not split
    g = {y: {('Oil & Other Fossil' if y <= 2022 else 'Other'): t[y]['Total']} for y in years}
    gen = block(g, tol=0)
    path = SUPPLY / 'DJI.json'
    supply = load(path)
    supply['generation'] = {
        'source': 'EDD, via INSTAD and the central bank', 'unit': 'GWh', **gen,
        'note': ("Local generation: EDD's supply minus imports from Ethiopia. Diesel plants until 2022; from 2023 "
                 'diesel and the Ghoubet wind farm (September 2023), not split. 2019 imports not published.'),
        'demand': [rnd(t[y]['Total'] + t[y]['Imports']) if y in t else rnd(supply_only[y]) if y in supply_only else None
                   for y in gen['years']],
        'demand_note': "EDD's supply: local generation plus imports; no exports.",
    }
    supply.pop('capacity', None)   # no published series; Ember's shows wind before the farm opened
    write_json(path, supply)
    write_json(TRADE / 'DJI.json', {
        'country': display['DJI'], 'unit': 'GWh', 'source': 'EDD, via INSTAD and the central bank',
        'note': 'Imports from Ethiopia, the only interconnection. 2019 not published.',
        'years': years, 'imports': {display['ETH']: [rnd(t[y]['Imports']) for y in years]}, 'exports': {},
    })
    print(f"DJI: generation and imports {runs(years)} (EDD); capacity removed")


def rwanda(display: dict) -> None:
    raw = RAW / 'RWA'
    g = table(raw / 'rwa_generation_rura.csv', 'gwh')
    gen = block(g, tol=0.01, zero=('Thermal', 'Coal'))
    assert gen['years'] == list(range(2015, 2025)) and 2016 not in g, gen['years']
    bal = balance(raw / 'rwa_balance.csv')
    assert sorted(bal) == sorted(g), (sorted(bal), sorted(g))
    for y in bal:
        assert abs(fuel_sum(g, y) - bal[y]['generation']) <= 0.01, (y, fuel_sum(g, y), bal[y])
    cap = block(table(raw / 'rwa_capacity_reg.csv', 'mw'), tol=0.01, fiscal=True)
    tr = rows(raw / 'rwa_trade_rura.csv')
    per: dict = defaultdict(lambda: {'imports': {}, 'exports': {}})
    totals: dict = defaultdict(lambda: {'imports': 0.0, 'exports': 0.0})
    for r in tr:
        y = int(r['year'])
        if r['partner'] == 'TOTAL':
            continue
        name = display['COD'] if r['partner'] == 'DR Congo' else display.get({'Uganda': 'UGA'}.get(r['partner'], ''), r['partner'])
        for d in ('imports', 'exports'):
            v = float(r[f'{d}_gwh'] or 0)
            totals[y][d] += v
            if r['partner'] != 'Other':
                per[y][d][name] = per[y][d].get(name, 0.0) + v
    for r in tr:   # a year published as a total only
        y = int(r['year'])
        if r['partner'] == 'TOTAL' and y not in totals:
            totals[y] = {'imports': float(r['imports_gwh']), 'exports': float(r['exports_gwh'])}
    totals = dict(sorted(totals.items()))
    flows, unsplit = split(per, totals)
    path = SUPPLY / 'RWA.json'
    supply = load(path)
    supply['generation'] = {
        'source': 'RURA, statistics reports; NISR for 2021 and 2024', 'unit': 'GWh', **gen,
        'note': ('Domestic plants, on and off grid, plant by plant. Gas: Lake Kivu methane. Coal: peat. Thermal: '
                 "plants whose fuel is not stated (2015-2017). Rwanda's shares of the shared Ruzizi II and Rusumo "
                 'plants are counted as imports. 2016 left out: the first-quarter table has no KivuWatt.'),
        'demand': [rnd(bal[y]['generation'] + bal[y]['imports'] - bal[y]['exports']) if y in bal else None
                   for y in gen['years']],
        'demand_note': ('Generation plus imports minus exports (RURA; NISR for 2021 and 2024), shared plants included '
                        'in imports.'),
    }
    supply['capacity'] = {'source': 'REG, annual reports', 'unit': 'MW', **cap,
                          'note': ('Installed capacity on 30 June, end of the fiscal year; no figures by source found '
                                   'for 2020-21 and 2021-22. Shared plants and imports not included. Coal: peat.')}
    write_json(path, supply)
    write_json(TRADE / 'RWA.json', {
        'country': display['RWA'], 'unit': 'GWh', 'source': 'RURA (2015-2016); NISR yearbooks, data REG (2017-2024)',
        'note': ("Flows by line: RURA for 2015, NISR yearbooks (data REG) from 2017. Ruzizi II (with Burundi and DR Congo) and Rusumo (with Burundi and "
                 "Tanzania, from 2023): Rwanda's shares, counted as imports. "
                 f"{not_split(unsplit, totals)}").strip(),
        'years': list(totals), **flows,
    })
    print(f"RWA: generation {runs(sorted(g))} (RURA), capacity {cap['period_labels'][0]} to {cap['period_labels'][-1]} "
          f"(REG), trade {runs(list(totals))}; unsplit {unsplit}")


def burundi(display: dict) -> None:
    raw = RAW / 'BDI'
    g = table(raw / 'bdi_generation_regideso.csv', 'gwh')
    gen = block(g, tol=0.01)
    bal = balance(raw / 'bdi_balance.csv')
    assert sorted(bal) == gen['years'], (sorted(bal), gen['years'])
    for y in gen['years']:
        assert abs(fuel_sum(g, y) - bal[y]['generation']) <= 0.01, (y, fuel_sum(g, y), bal[y])
    cap = block(table(raw / 'bdi_capacity_areen.csv', 'mw'), tol=0.01)
    tr = rows(raw / 'bdi_trade_regideso.csv')
    totals = {int(r['year']): {'imports': float(r['imports_gwh'])} for r in tr if r['partner'] == 'TOTAL'}
    assert sorted(totals) == gen['years'], sorted(totals)
    per: dict = defaultdict(lambda: {'imports': {}})
    for r in tr:
        if r['partner'] != 'TOTAL':
            name = display['COD'] if r['partner'] == 'DR Congo' else r['partner']
            per[int(r['year'])]['imports'][name] = float(r['imports_gwh'])
    flows, unsplit = split(per, totals, directions=('imports',))
    assert not unsplit['imports']['over'] and not unsplit['imports']['none'], unsplit
    for y in gen['years']:
        assert abs(totals[y]['imports'] - bal[y]['imports']) <= 0.01, (y, totals[y], bal[y])
    path = SUPPLY / 'BDI.json'
    supply = load(path)
    supply['generation'] = {
        'source': "REGIDESO, via AREEN and INSBU", 'unit': 'GWh', **gen,
        'note': ('REGIDESO grid. Ruzizi I (DR Congo) and the shared Ruzizi II and Rusumo plants are counted as imports. '
                 "The SOSUMO sugar mill's own-use plant (4 to 7 GWh a year) is not included. 2023-2025 from INSBU's "
                 'monthly bulletin.'),
        'demand': [rnd(fuel_sum(g, y) + bal[y]['imports']) for y in gen['years']],
        'demand_note': 'Generation plus imports (REGIDESO, which records no exports).',
    }
    supply['capacity'] = {'source': 'AREEN, annual reports', 'unit': 'MW', **cap,
                          'note': ('End of year, all plants in Burundi: includes ABER and private micro-hydro, small solar '
                                   "plants and SOSUMO's sugar-mill plant (Bioenergy), which are not in generation. 2023 "
                                   "from AREEN's 2023 report, same as 2022.")}
    write_json(path, supply)
    write_json(TRADE / 'BDI.json', {
        'country': display['BDI'], 'unit': 'GWh', 'source': "REGIDESO, via AREEN and INSBU",
        'note': ("Imports only. Ruzizi I from DR Congo; Burundi's shares of Ruzizi II (with DR Congo and Rwanda) "
                 'and Rusumo (with Rwanda and Tanzania, from 2023).'),
        'years': sorted(totals), **flows, 'exports': {},
    })
    print(f"BDI: generation and imports {gen['years'][0]}-{gen['years'][-1]} (REGIDESO), capacity {cap['years'][0]}-{cap['years'][-1]}")


def libya(display: dict) -> None:
    raw = RAW / 'LBY'
    g = table(raw / 'lby_generation.csv', 'gwh')
    gen = block(g, tol=0)
    tr = {int(r['year']): r for r in rows(raw / 'lby_trade_totals.csv')}
    totals = {y: {'imports': float(r['imports_gwh']), 'exports': float(r['exports_gwh'])} for y, r in sorted(tr.items())}
    flows, unsplit = split(eapp('LBY', display), totals)
    cap = block(table(raw / 'lby_capacity_aue.csv', 'mw'), tol=0)
    path = SUPPLY / 'LBY.json'
    supply = load(path)
    supply['generation'] = {
        'source': 'GECOL, via AUE to 2018 and the statistics bureau', 'unit': 'GWh', **gen,
        'note': ("All plants thermal (gas and oil), not split by fuel. 2015-2018: GECOL's returns to the Arab Union "
                 "of Electricity, basis not stated; 2022-2024: GECOL's gross generation in the statistics bureau's "
                 'yearbooks. 2019-2021 not published.'),
        'demand': [rnd(fuel_sum(g, y) + totals[y]['imports'] - totals[y]['exports']) if y in g and y in totals else None
                   for y in gen['years']],
        'demand_note': 'Generation plus imports minus exports (GECOL); 2015 trade not published.',
    }
    supply['capacity'] = {'source': 'AUE, statistical bulletins', 'unit': 'MW', **cap,
                          'note': 'Installed (nameplate) capacity reported by GECOL; no official figure after 2018.'}
    write_json(path, supply)
    write_json(TRADE / 'LBY.json', {
        'country': display['LBY'], 'unit': 'GWh', 'source': 'GECOL; EAPP bulletins by partner',
        'note': ("Totals from GECOL (2016 from the Arab Union of Electricity). Egypt from EAPP's quarterly bulletins "
                 'where it fits within these totals; Tunisia not published. 2024 exports above imports, as published. '
                 f"{not_split(unsplit, totals)}").strip(),
        'years': list(totals), **flows,
    })
    print(f"LBY: generation {runs(sorted(g))}, capacity {cap['years'][0]}-{cap['years'][-1]}, trade {runs(list(totals))}; "
          f"unsplit {unsplit}")


def egypt(display: dict) -> None:
    raw = RAW / 'EGY'
    g = table(raw / 'egy_generation_eehc.csv', 'gwh')
    gen = block(g, tol=0.5, fiscal=True)
    bal = balance(raw / 'egy_balance_eehc.csv')
    assert sorted(bal) == gen['years'], (sorted(bal), gen['years'])
    for y in gen['years']:
        assert abs(fuel_sum(g, y) - bal[y]['generation']) <= 0.5, (y, fuel_sum(g, y), bal[y])
    cap = block(table(raw / 'egy_capacity_eehc.csv', 'mw'), tol=1.0, fiscal=True)   # EEHC's totals: 1 MW off in 2 years
    tr = rows(raw / 'egy_trade_eehc.csv')
    totals = {int(r['year']): {'imports': float(r['imports_gwh']), 'exports': float(r['exports_gwh'])}
              for r in tr if r['partner'] == 'TOTAL'}
    assert sorted(totals) == gen['years'], sorted(totals)
    for y in gen['years']:
        assert totals[y] == {k: bal[y][k] for k in ('imports', 'exports')}, (y, totals[y], bal[y])
    per: dict = defaultdict(lambda: {'imports': {}, 'exports': {}})
    for r in tr:   # in-kind exchanges, partner not stated, stay in the rest
        # 2023-24: EEHC prints its 2022-23 figures again for Libya and Sudan, and EAPP's quarters
        # contradict both (more to Libya, at most about 425 GWh to Sudan): not used
        if r['year'] == '2023' and r['partner'] in ('Libya', 'Sudan'):
            continue
        if r['partner'] in ('Libya', 'Jordan', 'Sudan'):
            for d in ('imports', 'exports'):
                per[int(r['year'])][d][r['partner']] = float(r[f'{d}_gwh'] or 0)
    flows, unsplit = split(per, totals)
    assert not any(u['over'] for u in unsplit.values()), unsplit
    pk = rows(raw / 'egy_peak_fiscal.csv')
    py = [int(r['year']) for r in pk]
    labels = {y: fy_label(y) for y in gen['years']}
    path = SUPPLY / 'EGY.json'
    supply = load(path)
    supply['generation'] = {
        'source': 'EEHC, annual reports', 'unit': 'GWh', **gen,
        'note': ('Fiscal year (July to June). Generated and purchased energy, private plants included. Thermal: gas, '
                 'steam and combined-cycle plants, not split by fuel. Solar includes the whole Kuriemat hybrid plant '
                 '(140 MW, 20 MW of it solar). Other: isolated units and purchases from industry.'),
        'demand': [rnd(fuel_sum(g, y) + bal[y]['imports'] - bal[y]['exports']) for y in gen['years']],
        'demand_note': 'Generation plus imports minus exports (EEHC), fiscal year.',
    }
    supply['capacity'] = {'source': 'EEHC, annual reports', 'unit': 'MW', **cap,
                          'note': ('Installed capacity of the unified grid on 30 June, end of the fiscal year. Solar '
                                   'includes the whole Kuriemat hybrid plant (140 MW).')}
    supply['peak'] = {
        'source': 'EEHC, annual reports', 'unit': 'MW', 'basis': 'fiscal',
        'note': 'Peak load of the unified grid. Fiscal year; 2023-24 under load shedding (served load).',
        'years': py, 'period_labels': [fy_label(y) for y in py], 'values': [float(r['mw']) for r in pk],
        'dates': [r['when_local'] or None for r in pk],
    }
    write_json(path, supply)
    write_json(TRADE / 'EGY.json', {
        'country': display['EGY'], 'unit': 'GWh', 'source': 'EEHC, annual reports',
        'note': ('Fiscal year (July to June). In-kind exchanges, partner not stated, are under other (exports in '
                 '2019-20, both ways from 2021-22). 2023-24: EEHC prints the same figures for Libya and Sudan as in '
                 "2022-23, which EAPP's bulletins contradict; both are left under other. No flows with Saudi Arabia "
                 f"to June 2025. {not_split(unsplit, totals, labels)}").strip(),
        'year_basis': 'fiscal', 'years': sorted(totals), 'period_labels': [fy_label(y) for y in sorted(totals)],
        **flows,
    })
    print(f"EGY: generation, capacity, trade {gen['period_labels'][0]} to {gen['period_labels'][-1]} (EEHC)")


def tanzania(display: dict) -> None:
    raw = RAW / 'TZA'
    g = table(raw / 'tza_generation_es.csv', 'gwh')
    gen = block(g, tol=0.2, zero=('Thermal',))
    bal = balance(raw / 'tza_balance_es.csv')
    assert sorted(bal) == gen['years'], (sorted(bal), gen['years'])
    for y in gen['years']:
        assert abs(fuel_sum(g, y) - bal[y]['generation']) <= 0.2, (y, fuel_sum(g, y), bal[y])
    cap = block(table(raw / 'tza_capacity_es.csv', 'mw'), tol=0.2, zero=('Thermal',))
    tr = rows(raw / 'tza_trade.csv')
    totals = {int(r['year']): {'imports': float(r['imports_gwh'])} for r in tr if r['partner'] == 'TOTAL'}
    assert sorted(totals) == gen['years'] and all(totals[y]['imports'] == bal[y]['imports'] for y in totals), totals
    per: dict = defaultdict(lambda: {'imports': {}})
    for r in tr:
        if r['partner'] != 'TOTAL':
            per[int(r['year'])]['imports'][r['partner']] = float(r['imports_gwh'])
    flows, unsplit = split(per, totals, directions=('imports',))
    assert not unsplit['imports']['over'], unsplit
    path = SUPPLY / 'TZA.json'
    supply = load(path)
    supply['generation'] = {
        'source': 'Ministry of Finance, Economic Survey; NBS for 2015-2016', 'unit': 'GWh', **gen,
        'note': ('Mainland, by plant type. Thermal: 2015-2016, not split into gas and oil. Other: off-grid stations, '
                 'fuel not split (2015-2016 also small power producers; 2022 as published). 2017-2018 oil and gas '
                 "include purchases from small producers, as the Survey groups them. Tanzania's share of Rusumo "
                 'counted as hydro.'),
        'demand': [rnd(bal[y]['generation'] + bal[y]['imports']) for y in gen['years']],
        'demand_note': ("Generation plus imports (Economic Survey; NBS for 2015-2016); no exports reported. NBS's 2015 "
                        "total is 41 GWh above the Survey's 6,417."),
    }
    supply['capacity'] = {'source': 'Ministry of Finance, Economic Survey; NBS for 2019', 'unit': 'MW',
                          **cap, 'note': ('Installed capacity, Mainland, from 2017 (the 2015-2016 tables count '
                                          "TANESCO's own plants only). Gas and oil split by plant.")}
    write_json(path, supply)
    write_json(TRADE / 'TZA.json', {
        'country': display['TZA'], 'unit': 'GWh', 'source': 'Ministry of Finance, Economic Survey',
        'note': ('Imports only; Tanzanian sources report no exports (Kenya reports buying 34 GWh from Tanzania in '
                 "FY 2024/25). Partners from the Survey from 2021, Uganda from Uganda's records before. "
                 f"{not_split(unsplit, totals)}").strip(),
        'years': sorted(totals), **flows, 'exports': {},
    })
    print(f"TZA: generation, capacity, imports {gen['years'][0]}-{gen['years'][-1]} (Economic Survey); unsplit {unsplit}")


def uganda(display: dict) -> None:
    raw = RAW / 'UGA'
    g = table(raw / 'uga_generation_era.csv', 'gwh')
    gen = block(g, tol=0.2)
    bal = balance(raw / 'uga_balance_era.csv')
    for y in bal:
        assert abs(fuel_sum(g, y) - bal[y]['generation']) <= 0.2, (y, fuel_sum(g, y), bal[y])
    cap = block(table(raw / 'uga_capacity_era.csv', 'mw'), tol=0.2)
    per: dict = defaultdict(lambda: {'imports': {}, 'exports': {}})
    for r in rows(raw / 'uga_trade_era.csv'):
        name = display['COD'] if r['partner'] == 'DR Congo' else r['partner']
        for d in ('imports', 'exports'):
            if r[f'{d}_gwh']:
                per[int(r['year'])][d][name] = float(r[f'{d}_gwh'])
    totals = {y: {'imports': b['imports'], 'exports': b['exports']} for y, b in sorted(bal.items())}
    flows, unsplit = split(per, totals)
    path = SUPPLY / 'UGA.json'
    supply = load(path)
    supply['generation'] = {
        'source': 'ERA, electricity sector reports', 'unit': 'GWh', **gen,
        'note': ('Grid plants. Oil: heavy fuel oil plants. Bioenergy: bagasse; from 2024 some mills include own use '
                 '(182 GWh in 2024). 2025 exports not yet published.'),
        'demand': [rnd(bal[y]['generation'] + bal[y]['imports'] - bal[y]['exports']) if y in bal else None
                   for y in gen['years']],
        'demand_note': "Generation plus imports minus exports (ERA); from 2024 includes sugar mills' own use.",
    }
    supply['capacity'] = {'source': 'ERA, electricity sector reports', 'unit': 'MW', **cap,
                          'note': 'Installed capacity at year end, all plants (grid, own use and off-grid).'}
    write_json(path, supply)
    write_json(TRADE / 'UGA.json', {
        'country': display['UGA'], 'unit': 'GWh', 'source': 'ERA, electricity sector reports',
        'note': ('Totals and partners from ERA. Uganda sells to Kenya, Tanzania, Rwanda and DR Congo and buys small '
                 f"amounts from Kenya and Rwanda. {not_split(unsplit, totals)}").strip(),
        'years': list(totals), **flows,
    })
    print(f"UGA: generation {gen['years'][0]}-{gen['years'][-1]}, trade {runs(list(totals))} (ERA); unsplit {unsplit}")


def congo(display: dict) -> None:
    raw = RAW / 'COD'
    g: dict = defaultdict(lambda: defaultdict(float))
    for r in rows(raw / 'cod_generation_snel.csv'):   # SNEL's own plants plus Busanga's deliveries to SNEL
        if r['fuel'] != 'Total':
            g[int(r['year'])][r['fuel']] += float(r['gwh'])
    g = {y: dict(d) for y, d in g.items()}
    gen = block(g, tol=0)
    bal = balance(raw / 'cod_balance_snel.csv')
    assert sorted(bal) == gen['years'], (sorted(bal), gen['years'])
    for y in gen['years']:
        # 2018: SNEL's printed total (10,561.35, as the central bank's) is 38.5 GWh above its plants
        assert abs(fuel_sum(g, y) - bal[y]['generation']) <= (38.6 if y == 2018 else 0.05), (y, fuel_sum(g, y), bal[y])
    cap = block(table(raw / 'cod_capacity_snel.csv', 'mw'), tol=0.05)
    tr = rows(raw / 'cod_trade.csv')
    totals = {y: {'imports': b['imports'], 'exports': b['exports']} for y, b in sorted(bal.items())}
    per: dict = defaultdict(lambda: {'imports': {}, 'exports': {}})
    for r in tr:
        if r['partner'] != 'TOTAL':
            for d in ('imports', 'exports'):
                if r[f'{d}_gwh']:
                    per[int(r['year'])][d][r['partner']] = float(r[f'{d}_gwh'])
    flows, unsplit = split(per, totals)
    assert not any(u['over'] for u in unsplit.values()), unsplit
    path = SUPPLY / 'COD.json'
    supply = load(path)
    supply['generation'] = {
        'source': 'SNEL; Busanga plant from 2021', 'unit': 'GWh', **gen,
        'note': ("SNEL's own plants plus the Busanga plant's output fed into SNEL's grid (from 2021). Other producers, "
                 "including mining companies' own plants, not counted. SNEL's share of the shared Ruzizi II plant is "
                 "shown as an import. 2018: SNEL's printed total is 38.5 GWh above the sum of hydro and thermal."),
        'demand': [rnd(fuel_sum(g, y) + bal[y]['imports'] - bal[y]['exports']) for y in gen['years']],
        'demand_note': "Generation plus imports minus exports (SNEL).",
    }
    supply['capacity'] = {'source': 'SNEL', 'unit': 'MW', **cap,
                          'note': "SNEL's own plants; Busanga and mining companies' plants not included."}
    write_json(path, supply)
    write_json(TRADE / 'COD.json', {
        'country': display['COD'], 'unit': 'GWh', 'source': "SNEL; SINELAC and neighbours' records by partner",
        'note': ("Totals from SNEL. No Congolese source gives flows by partner: Burundi, Rwanda and Uganda from their "
                 "own records, Ruzizi II from SINELAC. Imports from Zambia are in the rest. Imports by mining "
                 f"companies under their own licences may not be included. {not_split(unsplit, totals)}").strip(),
        'years': list(totals), **flows,
    })
    print(f"COD: generation, capacity, trade {gen['years'][0]}-{gen['years'][-1]} (SNEL); unsplit {unsplit}")


def madagascar() -> None:
    raw = RAW / 'MDG'
    g = table(raw / 'mdg_generation_jirama.csv', 'gwh')
    for d in g.values():   # solar of 1.7 and 0.2 MWh in 2016-2017: below the rounding, left out
        if d.get('Solar', 1) < 0.05:
            d.pop('Solar')
    gen = block(g, tol=0.01)   # ORE's 2015 figures in kWh: 1.5 MWh off
    path = SUPPLY / 'MDG.json'
    supply = load(path)
    supply['generation'] = {
        'source': 'JIRAMA, via ORE to 2017 and INSTAT', 'unit': 'GWh', **gen,
        'note': ("JIRAMA's grids, gross production including purchases from private plants. Other: thermal plants and "
                 "solar, not split (from 2018). The Ambatovy mine's own coal plant and other self-producers not "
                 'counted.'),
        'demand': [rnd(fuel_sum(g, y)) for y in gen['years']],
        'demand_note': 'Generation; no interconnection.',
    }
    if supply.get('capacity'):   # Ember's, not reviewed: no national series is published
        supply['capacity']['note'] = ("Ember's figures, not reviewed. They include the Ambatovy mine's 120 MW coal plant, "
                                      'which the generation leaves out.')
    write_json(path, supply)
    t = load(TRADE / 'MDG.json')
    t['note'] = 'Island system, no interconnection.'
    t['source'] = 'Government of Madagascar, national energy compact (2025)'
    write_json(TRADE / 'MDG.json', t)
    print(f"MDG: generation {gen['years'][0]}-{gen['years'][-1]} (JIRAMA); capacity stays Ember")


def sudan(display: dict) -> None:
    raw = RAW / 'SDN'
    g = table(raw / 'sdn_generation_cbos.csv', 'gwh')
    gen = block(g, tol=0.05)
    per: dict = defaultdict(lambda: {'imports': {}})
    for r in rows(raw / 'sdn_trade_cbos.csv'):
        per[int(r['year'])]['imports'][r['partner']] = float(r['imports_gwh'])
    for y, d in eapp('SDN', display).items():
        assert not d['exports'], (y, d)
        per[y]['imports'].update(d['imports'])
    totals = {y: {'imports': sum(per[y]['imports'].values())} for y in sorted(per)}
    flows, _ = split(per, totals, directions=('imports',))
    # Egypt's line opened in 2019 (EEHC: March 2019) and no calendar figure is published for
    # that year: unknown, not 0; Sudan's 2019 imports, and so its demand, are then not known
    egy = flows['imports'][display['EGY']]
    egy[sorted(totals).index(2019)] = None
    c = table(raw / 'sdn_capacity_eapp.csv', 'mw')
    cap = block(c, tol=0.05)
    path = SUPPLY / 'SDN.json'
    supply = load(path)
    supply['generation'] = {
        'source': 'CBOS, annual reports (Ministry of Water Resources and Electricity)', 'unit': 'GWh', **gen,
        'note': ('Public plants. Thermal: oil-fired plants, not split by fuel. Nothing published since 2021: the '
                 'central bank could not complete its 2022 and 2023 reports.'),
        'demand': [None if y == 2019 else rnd(fuel_sum(g, y) + totals[y]['imports']) for y in gen['years']],
        'demand_note': ('Generation plus imports; exports to South Sudan not published. 2019: imports from Egypt not '
                        'published.'),
    }
    supply['capacity'] = {'source': "EAPP, Sudan country profile", 'unit': 'MW', **cap,
                          'note': ("Installed capacity reported by Sudan to EAPP for 2025 (2,202 MW available); no "
                                   'national series published. Thermal: steam, gas-turbine and combined-cycle units.')}
    write_json(path, supply)
    write_json(TRADE / 'SDN.json', {
        'country': display['SDN'], 'unit': 'GWh', 'source': 'CBOS to 2019; EAPP bulletins from 2020',
        'note': ("Imports from Ethiopia (central bank tables to 2019, EAPP's quarterly bulletins from 2020) and from "
                 'Egypt (EAPP, from 2020; 2019 not published); 2023 not published in full; 2025 first quarter from '
                 "EAPP's website. 2019 imports from Ethiopia are the central bank's preliminary figure (EEP sold Sudan "
                 '502 and 586 GWh in the fiscal years around it). Exports to South Sudan not published.'),
        'years': list(totals), **flows, 'exports': {},
    })
    print(f"SDN: generation {gen['years'][0]}-{gen['years'][-1]} (CBOS), imports {runs(list(totals))}, capacity 2025 (EAPP)")


def south_sudan() -> None:
    raw = RAW / 'SSD'
    g = table(raw / 'ssd_generation_unsd.csv', 'gwh')
    gen = block(g, tol=0.5)
    path = SUPPLY / 'SSD.json'
    supply = load(path)
    supply['generation'] = {
        'source': 'UNSD, Energy Statistics Database', 'unit': 'GWh', **gen,
        'note': ('No national publication. All plants, oil-field own-use plants included (more than half of thermal '
                 'in 2015-2016). 2023-2024 left out: UNSD marks part of them as estimates. The first grid solar plant '
                 'opened in January 2025.'),
        'demand': [rnd(fuel_sum(g, y)) for y in gen['years']],
        'demand_note': 'Generation; imports at Renk, from Sudan, not published.',
    }
    supply.pop('capacity', None)   # no consistent series; Ember's has solar before the first grid plant (2025)
    write_json(path, supply)
    (TRADE / 'SSD.json').unlink(missing_ok=True)   # interconnected at Renk; no flow published
    print(f"SSD: generation {gen['years'][0]}-{gen['years'][-1]} (UNSD); capacity removed; trade file removed")


def somalia() -> None:
    raw = RAW / 'SOM'
    g = table(raw / 'som_generation_unsd.csv', 'gwh')
    gen = block(g, tol=0.5)
    cap = block(table(raw / 'som_capacity_unsd.csv', 'mw'), tol=1.0)   # UNSD rounds its items
    path = SUPPLY / 'SOM.json'
    supply = load(path)
    supply['generation'] = {
        'source': 'UNSD, Energy Statistics Database', 'unit': 'GWh', **gen,
        'note': ('No national publication. Public plants; UNSD does not say which territory is covered. Later years '
                 'left out: UNSD marks them as estimates.'),
        'demand': [rnd(fuel_sum(g, y)) for y in gen['years']],
        'demand_note': 'Generation; no interconnection.',
    }
    supply['capacity'] = {'source': 'UNSD, Energy Statistics Database', 'unit': 'MW', **cap,
                          'note': 'Public plants, net capacity; territory not stated.'}
    write_json(path, supply)
    t = load(TRADE / 'SOM.json')
    t['note'] = 'No interconnector in operation (EAPP: member, not yet interconnected); no cross-border flow published.'
    t['source'] = 'EAPP, Somalia country profile'
    write_json(TRADE / 'SOM.json', t)
    print(f"SOM: generation {gen['years'][0]}-{gen['years'][-1]}, capacity {cap['years'][0]}-{cap['years'][-1]} (UNSD)")


# ── tariffs ──────────────────────────────────────────────────────────────────

def fx(iso: str) -> tuple[float, float]:
    r = rows(RAW / iso / f'{iso.lower()}_fx.csv')[0]
    return float(r['per_usd']), float(r['tax_rate'] or 0)


def tariff_entries() -> dict[str, dict]:
    out = {}
    # Kenya: a household using 300 kWh a month is a DC3 customer and pays one rate on every kWh.
    # EPRA publishes the all-in tariff (pass-through costs, taxes and levies) for July-December only.
    t = rows(RAW / 'KEN' / 'ken_tariffs_2025.csv')
    usd, _ = fx('KEN')
    months = [(m, calendar.monthrange(2025, m)[1]) for m in range(1, 13)]
    h2 = [(m, n) for m, n in months if m >= 7]
    res = sum(rate(t, 'Domestic DC3 Ordinary (100-15000', 'overall retail', f'2025-{m:02d}') * n for m, n in h2) / sum(
        n for _, n in h2)
    # industry (CI2, 11 kV): energy charge plus the monthly pass-through charges, without VAT,
    # levies and the demand charge
    ind = 0.0
    for m, n in months:
        energy = rate(t, 'Commercial Industrial CI2', 'energy charge', '1 Jan' if m <= 6 else '1 Jul')
        passthrough = sum(rate(t, 'All categories (pass-through)', b, f'2025-{m:02d}')
                          for b in ('Fuel energy cost', 'Foreign exchange', 'Inflation', 'Water Resources'))
        ind += (energy + passthrough) * n
    ind /= 365
    out['KEN'] = {'res': round(res / usd, 4), 'ind': round(ind / usd, 4), 'year': 2025,
                  'source': 'EPRA, statistics reports',
                  'note': ("Households at 300 kWh a month (DC3, one rate on every kWh): EPRA's overall retail tariff "
                           'with pass-through costs, taxes and levies, July-December 2025 (no figures for January-June). '
                           'Industry (CI2, 11 kV): energy charge plus monthly pass-through charges including the water '
                           'levy, without VAT and other levies; demand charge left out. 2025 at the central bank rate.')}
    # Ethiopia: one rate on the whole month (the band the consumption reaches), five steps in 2025;
    # households pay VAT and a 0.5% regulatory fee on the energy charge
    t = rows(RAW / 'ETH' / 'eth_tariffs_2025.csv')
    usd, vat = fx('ETH')
    et = [('1 Jan 2025', '2025-01-01', '2025-01-08'), ('9 Jan 2025', '2025-01-09', '2025-04-08'),
          ('9 Apr 2025', '2025-04-09', '2025-07-07'), ('8 Jul 2025', '2025-07-08', '2025-10-10'),
          ('11 Oct 2025', '2025-10-11', '2025-12-31')]
    res = weighted(t, 'Households (EEU residential', '201-300', et) * (1 + vat + 0.005)
    ind = weighted(t, 'Industry: EEU medium-voltage industry (15', 'all kWh', et)
    out['ETH'] = {'res': round(res / usd, 4), 'ind': round(ind / usd, 4), 'year': 2025,
                  'source': 'EEU, tariff notices',
                  'note': ('Households at 300 kWh a month (one rate on every kWh) with VAT and the regulatory fee; '
                           'medium-voltage industry without them; service and demand charges left out. Five steps in '
                           '2025, weighted by days; at the mean of the central bank\'s daily rates.')}
    # Djibouti: EDD's July 2020 grid, unchanged in 2025; 300 kWh a month is the whole first tranche
    t = rows(RAW / 'DJI' / 'dji_tariffs_2025.csv')
    usd, _ = fx('DJI')
    res = rate(t, 'Households: DOMESTIQUE (code 2)', 'first tranche', '1 Jan')
    ind = rate(t, 'Industry: INDUSTRIEL II', 'all kWh', '1 Jan')
    out['DJI'] = {'res': round(res / usd, 4), 'ind': round(ind / usd, 4), 'year': 2025,
                  'source': 'EDD, tariff grid of July 2020',
                  'note': ('Domestic tariff, first tranche (up to 300 kWh a month); Industriel II (medium voltage); fixed '
                           'charges left out; the grid does not say whether VAT is included; at the fixed parity.')}
    # Rwanda: blocks on successive slices; households with VAT, industry without; new tariffs from 1 October
    t = rows(RAW / 'RWA' / 'rwa_tariffs_2025.csv')
    usd, vat = fx('RWA')
    a = (15 * rate(t, 'Residential', '0-15', '1 Jan') + 35 * rate(t, 'Residential', '15-50', '1 Jan')
         + 250 * rate(t, 'Residential', '>50', '1 Jan')) / 300
    b = (20 * rate(t, 'Residential', '0-20', '1 Oct') + 30 * rate(t, 'Residential', '>20-50', '1 Oct')
         + 250 * rate(t, 'Residential', '>50', '1 Oct')) / 300
    na, nb = days('2025-01-01', '2025-09-30'), days('2025-10-01', '2025-12-31')
    res = (a * na + b * nb) / 365 * (1 + vat)
    ind = (rate(t, 'Large industry', 'energy charge', '1 Jan') * na + rate(t, 'Large industry', 'energy charge', '1 Oct') * nb) / 365
    out['RWA'] = {'res': round(res / usd, 4), 'ind': round(ind / usd, 4), 'year': 2025,
                  'source': 'RURA, tariff decisions',
                  'note': ('Households at 300 kWh a month (three blocks) with VAT; large industry energy charge without; '
                           'new tariffs from 1 October, weighted by days; 2025 at the central bank rate.')}
    # Burundi: the 2017 grid, still in force; blocks on successive slices
    t = rows(RAW / 'BDI' / 'bdi_tariffs_2025.csv')
    usd, _ = fx('BDI')
    res = (50 * rate(t, 'Households', '0-50', 'whole') + 100 * rate(t, 'Households', '51-150', 'whole')
           + 150 * rate(t, 'Households', '151', 'whole')) / 300
    ind = rate(t, 'Medium voltage with subscribed power, no', 'single rate', 'whole')
    out['BDI'] = {'res': round(res / usd, 4), 'ind': round(ind / usd, 4), 'year': 2025,
                  'source': 'REGIDESO grid, Ordonnance ministérielle 760/1333 of 2017',
                  'note': ('Households at 300 kWh a month (three blocks); medium voltage with subscribed power, single '
                           'rate; fixed and subscribed-power charges left out; the grid does not say whether VAT is '
                           'included; 2025 at the central bank rate.')}
    # Egypt: EgyptERA tariff from August 2024 consumption, unchanged in 2025; a household using
    # 300 kWh a month pays the first two blocks on successive slices; electricity is VAT-exempt
    t = rows(RAW / 'EGY' / 'egy_tariffs_2025.csv')
    usd, _ = fx('EGY')
    res = (200 * rate(t, 'Residential, consumer 101-650', 'first 200', '1 Jan')
           + 100 * rate(t, 'Residential, consumer 101-650', '201-350', '1 Jan')) / 300
    ind = rate(t, 'Industry: medium voltage', 'all kWh', '1 Jan')
    out['EGY'] = {'res': round(res / usd, 4), 'ind': round(ind / usd, 4), 'year': 2025,
                  'source': 'EgyptERA, tariff of August 2024',
                  'note': ('Households at 300 kWh a month (two blocks); medium voltage (no industrial category); '
                           'electricity is exempt from VAT; stamp duties and the service charge left out; at the mean of '
                           "the central bank's daily rates.")}
    # Tanzania: tariffs approved from 1 April 2016, unchanged in 2025; T1 has one rate on every kWh
    t = rows(RAW / 'TZA' / 'tza_tariffs_2025.csv')
    usd, _ = fx('TZA')
    out['TZA'] = {'res': round(rate(t, 'Households: T1', 'all kWh', '1 Jan') / usd, 4),
                  'ind': round(rate(t, 'Industry: T3-MV', 'energy charge', '1 Jan') / usd, 4), 'year': 2025,
                  'source': 'EWURA, approved TANESCO tariffs',
                  'note': ('Households on T1 (general usage, one rate); medium-voltage industry (T3-MV) energy charge; '
                           'service and demand charges left out; the tables do not say whether VAT is included; 2025 at '
                           "the central bank's average.")}
    # Uganda: ERA's quarterly schedules; a 300 kWh household pays the domestic rate except on the
    # 81-150 kWh "cooking" block
    t = rows(RAW / 'UGA' / 'uga_tariffs_2025.csv')
    usd, _ = fx('UGA')
    hh = 'Households: Domestic Consumers, Code 10.1 (low'
    q = [('1 Jan', '2025-01-01', '2025-03-31'), ('1 Apr', '2025-04-01', '2025-06-30'),
         ('1 Jul', '2025-07-01', '2025-09-30'), ('1 Oct', '2025-10-01', '2025-12-31')]
    res = sum((15 * rate(t, hh, 'first 15 kWh/month for customers not eligible', a) + 65 * rate(t, hh, '16-80', a)
               + 70 * rate(t, hh, '81-150', a) + 150 * rate(t, hh, 'above 150', a)) / 300 * days(b, c) for a, b, c in q) / 365
    ind = weighted(t, 'Industry (primary): Large Industrial', 'average energy charge', q)
    out['UGA'] = {'res': round(res / usd, 4), 'ind': round(ind / usd, 4), 'year': 2025,
                  'source': 'ERA, quarterly tariff schedules',
                  'note': ('Households at 300 kWh a month (domestic rate, cooking tariff on 81-150 kWh); large industry '
                           'average energy charge; fixed and demand charges left out; the schedules do not say whether '
                           'VAT is included; four quarters, weighted by days; 2025 at the central bank rate.')}
    # DR Congo: SNEL's 2009 grid in dollars, unchanged in 2025; blocks on successive slices
    t = rows(RAW / 'COD' / 'cod_tariffs_2025.csv')
    r1 = 'Résidentiel 1, tranche'
    res = 100 * (rate(t, 'Households (BT)', 'Résidentiel 1 (BT ordinary, metered), tranche 1-100', '2025') + rate(t, 'Households (BT)', f'{r1} 101-200', '2025')
                 + rate(t, 'Households (BT)', f'{r1} 201-300', '2025')) / 300
    out['COD'] = {'res': round(res, 4),
                  'ind': round(rate(t, 'Industry (MT force motrice', 'MT force motrice, subscribed power 400-1.599', '2025'), 4),
                  'year': 2025, 'source': 'SNEL, tariff grid of 2009',
                  'note': ('Households at 300 kWh a month (Résidentiel 1, three blocks); medium-voltage motive power, '
                           '400 to 1,599 kW subscribed, energy charge; demand charge left out; set in dollars, billed in '
                           'francs; the grid does not say whether VAT is included.')}
    # Madagascar: JIRAMA's June 2021 grid; Economique households, blocks on successive slices
    t = rows(RAW / 'MDG' / 'mdg_tariffs_2025.csv')
    usd, _ = fx('MDG')
    eco = 'Households, Economique (Tarif 20)'
    res = (130 * rate(t, eco, 'energy, T1', '4 Jun 2021') + 170 * rate(t, eco, 'energy, T2', '4 Jun 2021')) / 300
    out['MDG'] = {'res': round(res / usd, 4), 'ind': None, 'year': 2025,
                  'source': 'JIRAMA, tariff grid of June 2021',
                  'note': ("Households on the Economique tariff (up to 3.3 kW) at 300 kWh a month (two blocks), before VAT "
                           '(20%; the scope of the exemption up to 100 kWh is not settled) and the 10% communal electricity '
                           'tax; fixed charges left out; industry pays time-of-use rates only; at the IMF average rate.')}
    # South Sudan: JEDCO (Juba), in dollars, from April 2025 (earlier rate not published)
    t = rows(RAW / 'SSD' / 'ssd_tariffs_2025.csv')
    ss = [('2025-04-01', '2025-04-01', '2025-10-31'), ('from 2025-11-01', '2025-11-01', '2025-12-31')]
    n = sum(days(b, c) for _, b, c in ss)
    res = sum(rate(t, 'Household (JEDCO, Juba)', 'domestic, consumption >100', a) * days(b, c) for a, b, c in ss) / n
    ind = sum(rate(t, 'Industry (JEDCO', 'energy rate', a) * days(b, c) for a, b, c in ss) / n
    out['SSD'] = {'res': round(res, 4), 'ind': round(ind, 4), 'year': 2025,
                  'source': 'JEDCO (Juba), as reported in the press',
                  'note': ('Juba only, in dollars. Households above 100 kWh a month; industrial rate; April-December 2025 '
                           '(earlier rate not published), cut from 1 November, weighted by days; no VAT in 2025.')}
    # Somalia: one rate for every customer in Mogadishu
    t = rows(RAW / 'SOM' / 'som_tariffs_2025.csv')
    r = rate(t, 'all customers in Mogadishu', 'single rate', 'in force')
    out['SOM'] = {'res': r, 'ind': r, 'year': 2025,
                  'source': 'Ministry of Energy and Water Resources',
                  'note': ('Mogadishu (BECO and Blue Sky; Mogadishu Power 0.33), same rate for households and businesses, '
                           'in dollars; other cities 0.59 to 0.90, Somaliland 0.73 (0.59 from December), Berbera 0.20; '
                           'sales tax treatment not stated.')}
    # Libya: Cabinet Decision 92 of 2023, flat rates, no VAT
    t = rows(RAW / 'LBY' / 'lby_tariffs_2025.csv')
    usd, _ = fx('LBY')
    out['LBY'] = {'res': round(rate(t, 'Residential (', 'all kWh', '2025') / usd, 4),
                  'ind': round(rate(t, 'Industry: heavy industry', 'all kWh', '2025') / usd, 4), 'year': 2025,
                  'source': 'Cabinet Decision 92 of 2023',
                  'note': ('Households, one rate on every kWh; heavy industry; the decision states no tax; at the IMF '
                           'average of the official rate (devaluation of 6 April 2025 included).')}
    return out


def run() -> None:
    display = names()
    kenya(display)
    ethiopia(display)
    djibouti(display)
    rwanda(display)
    burundi(display)
    libya(display)
    egypt(display)
    tanzania(display)
    uganda(display)
    congo(display)
    madagascar()
    sudan(display)
    south_sudan()
    somalia()
    # Sudan: tariffs only in press reports and no 2025 average exchange rate: no figure
    write_tariffs(tariff_entries(), drop=['SDN'])


if __name__ == '__main__':
    run()
