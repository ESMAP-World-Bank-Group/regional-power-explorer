"""
National sources for the Southern African Power Pool (data review lot 6,
docs/data-review/LOT6_SAPP.md). Runs after eapp_national.py (Tanzania and DR Congo, also SAPP
members, are written there); writes blocks of public/data/supply/<ISO3>.json and
public/data/trade/<ISO3>.json from the cited tables in data-source/raw/<ISO3>/.

  ZAF  Ember kept for generation and capacity: its total is Stats SA's calendar-year total
       (within 0.5% to 2021), plus its own estimate of rooftop solar from 2022. Grid demand from
       Stats SA (P4141), peak from NTCSA (europe_peaks.py), trade from Eskom by fiscal year
       (April to March), exports by contract partner.
  MOZ  MIREME energy statistics, 2018-2024 (no national total for 2015-2017); trade by partner
       from INE's yearbook, 2020-2024. Peak from EDM (europe_peaks.py).
  ZMB  ERB energy sector reports, energy sent out, 2015-2025. Trade totals from ERB (ZESCO,
       CEC and traders where published); partners from Zimbabwe's and Tanzania's records and
       CEC's exports to DR Congo.
  ZWE  ZERA annual reports, energy delivered by plant and trade by counterparty, 2018-2025.
       Capacity stays Ember (no yearly national series).
  LSO  'Muela (LHDA) and the Ha Ramarothole solar plant, trade from the Bureau of Statistics,
       2015-2024; LEWA's peak by fiscal year. Capacity stays Ember.
  SWZ  ESERA by fiscal year (April to March), 2016-17 to 2025-26, sugar mills included; imports
       by partner (Eskom's own sales where EEC and ESERA give none); EEC's peak. Capacity stays
       Ember.
  BWA  Statistics Botswana (BPC data), 2015-2025, split by fuel only for 2025; imports by
       supplier from 2021; BPC's capacity and peak by fiscal year.
  NAM  ECB monthly energy profiles 2021-2025 by fuel (NSA's total for 2020); trade totals from
       NSA, suppliers from ECB; NamPower's peak by fiscal year (July to June). Capacity stays
       Ember.
  MWI  Ministry of Energy, Energy Statistics Digest 2020: grid producers 2015-2020 (no
       national total after 2020). Capacity stays Ember; no trade file.
  AGO  Ember kept: official figures stop in 2017 and disagree. Trade status note.
Tariffs for all ten: the utility or regulator schedules in force in 2025, weighted by days.

Usage:
  python tools/pipelines/sapp_national.py
"""
from __future__ import annotations

import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from southasia_national import (RAW, SUPPLY, TRADE, OTHER, days, fy_label, load, names, rate, rnd,  # noqa: E402
                                rows, write_json, write_tariffs)
from eapp_national import balance, block, fuel_sum, fx, split, table  # noqa: E402


def add(per: dict, y: int, d: str, partner: str, v: float) -> None:
    per[y][d][partner] = per[y][d].get(partner, 0.0) + v


def totals_from(path: Path, label: str) -> dict[int, dict[str, float]]:
    """{year: {'imports', 'exports'}} from the rows of a trade table whose partner is `label`."""
    return {int(r['year']): {'imports': float(r['imports_gwh'] or 0), 'exports': float(r['exports_gwh'] or 0)}
            for r in rows(path) if r['partner'] == label}


# ── countries ────────────────────────────────────────────────────────────────

def south_africa(display: dict) -> None:
    raw = RAW / 'ZAF'
    path = SUPPLY / 'ZAF.json'
    supply = load(path)
    gen = supply['generation']
    assert gen['source'].startswith('Ember'), gen['source']
    for caveat in ("Solar includes Ember's estimate of rooftop solar, which no official source publishes.",
                   "Nuclear, hydro and oil for 2015-2021 are Eskom's April-March years; coal is the rest of "
                   "Stats SA's calendar-year total."):
        if caveat not in gen.get('note', ''):
            gen['note'] = f"{gen.get('note', '')} {caveat}".strip()
    gd = rows(raw / 'zaf_grid_demand_statssa.csv')
    supply['grid_demand'] = {
        'source': 'Stats SA, P4141',
        'note': ("Electricity available for distribution: all producers' generation less power-station use, plus "
                 'imports minus exports. Calendar year. Rooftop solar not included.'),
        'unit': 'GWh', 'years': [int(r['year']) for r in gd], 'values': [rnd(float(r['gwh'])) for r in gd],
    }
    write_json(path, supply)

    tr = rows(raw / 'zaf_trade_eskom.csv')
    years = sorted({int(r['year']) for r in tr})
    totals = {int(r['year']): {'imports': float(r['imports_gwh']), 'exports': float(r['exports_gwh'])}
              for r in tr if r['partner'] == 'TOTAL'}
    assert sorted(totals) == years, (sorted(totals), years)
    by_name = {v: v for v in display.values()}
    per: dict = defaultdict(lambda: {'imports': {}, 'exports': {}})
    for r in tr:
        p = r['partner']
        if p == 'TOTAL' or p.startswith('Wheeling'):
            continue
        assert not r['imports_gwh'], r   # imports are published as a total only
        if p.startswith('SAPP'):
            continue   # the SAPP short-term market: no country, stays in OTHER
        per[int(r['year'])]['exports'][by_name[p]] = float(r['exports_gwh'])
    flows, unsplit = split(per, totals)
    assert not unsplit['exports']['none'] and not unsplit['exports']['over'], unsplit
    write_json(TRADE / 'ZAF.json', {
        'country': display['ZAF'], 'unit': 'GWh', 'source': 'Eskom, integrated reports',
        'note': ("Fiscal year (April to March). Eskom's sales by contract partner; Mozambique includes the Mozal "
                 "smelter. Other: sales on the SAPP short-term market. Imports are not split by partner (mostly "
                 "Cahora Bassa, Mozambique). Power wheeled across South Africa is left out."),
        'year_basis': 'fiscal', 'years': years, 'period_labels': [fy_label(y) for y in years], **flows,
    })
    print(f"ZAF: grid demand {gd[0]['year']}-{gd[-1]['year']} (Stats SA); trade {fy_label(years[0])} to "
          f"{fy_label(years[-1])} (Eskom); Ember generation and capacity kept")


def mozambique(display: dict) -> None:
    raw = RAW / 'MOZ'
    g = table(raw / 'moz_generation_mireme.csv', 'gwh')
    gen = block(g, tol=1.5)
    assert gen['years'] == list(range(2018, 2025)), gen['years']
    bal = balance(raw / 'moz_balance_mireme.csv')
    assert sorted(bal) == gen['years'], sorted(bal)
    for y in bal:
        assert abs(bal[y]['generation'] - g[y]['Total']) <= 0.1, (y, bal[y], g[y]['Total'])
    c = table(raw / 'moz_capacity_mireme.csv', 'mw')
    cap = block(c, tol=1.5, zero=('Thermal',))
    path = SUPPLY / 'MOZ.json'
    supply = load(path)
    supply['generation'] = {
        'source': 'MIREME, energy statistics reports', 'unit': 'GWh', **gen,
        'note': ('All plants in the country, Cahora Bassa included (80% of the total). Oil: liquid-fuel plants (the '
                 "balance's diesel row). Bioenergy: sugar mills, mostly for their own use; not published for "
                 '2023-2024. No national total is published for 2015-2017.'),
        'demand': [rnd(fuel_sum(g, y) + bal[y]['imports'] - bal[y]['exports']) for y in gen['years']],
        'demand_note': ("Generation plus imports minus exports (MIREME). Imports from South Africa include Eskom's "
                        'supply to the Mozal smelter.'),
    }
    supply['capacity'] = {'source': 'MIREME, energy statistics reports', 'unit': 'MW', **cap,
                          'note': 'Installed capacity; reference date not stated. Thermal plants split by fuel from 2022.'}
    write_json(path, supply)

    tr = rows(raw / 'moz_trade_ine.csv')
    totals = {int(r['year']): {'imports': float(r['imports_gwh'] or 0), 'exports': float(r['exports_gwh'] or 0)}
              for r in tr if r['partner'] == 'TOTAL'}
    code = {'South Africa': 'ZAF', 'Zimbabwe': 'ZWE', 'Zambia': 'ZMB', 'Botswana': 'BWA', 'Lesotho': 'LSO',
            'Eswatini': 'SWZ', 'Malawi': 'MWI', 'DR Congo': 'COD'}
    per: dict = defaultdict(lambda: {'imports': {}, 'exports': {}})
    for r in tr:
        p = r['partner']
        if p == 'TOTAL' or p.startswith(('Border villages', 'SAPP')):
            continue   # border villages (not split by country) and the SAPP markets stay in OTHER
        for d in ('imports', 'exports'):
            if r[f'{d}_gwh']:
                per[int(r['year'])][d][display[code[p]]] = float(r[f'{d}_gwh'])
    flows, unsplit = split(per, totals)
    assert not any(u['over'] for u in unsplit.values()), unsplit
    years = sorted(totals)
    write_json(TRADE / 'MOZ.json', {
        'country': display['MOZ'], 'unit': 'GWh', 'source': "INE, statistical yearbook 2024 (MIREME's data)",
        'note': ('Partners are contract partners: Botswana and Lesotho are reached through neighbours. Exports to South '
                 'Africa are Cahora Bassa\'s sales to Eskom; imports from South Africa include Eskom\'s supply to the '
                 'Mozal smelter. Other: SAPP markets and border villages. Totals differ slightly from the MIREME balance used '
                 'for demand.'),
        'years': years, **flows,
    })
    print(f"MOZ: generation {gen['years'][0]}-{gen['years'][-1]} (MIREME), trade {years[0]}-{years[-1]} (INE)")


def zambia(display: dict) -> None:
    raw = RAW / 'ZMB'
    g = table(raw / 'zmb_generation_erb.csv', 'gwh')
    gen = block(g, tol=0.1, zero=('Solar',))
    assert gen['years'] == list(range(2015, 2026)), gen['years']
    c = table(raw / 'zmb_capacity_erb.csv', 'mw')
    assert set(c[2022]) == {'Total'}, c[2022]
    del c[2022]   # published as a total only: drawn as a gap
    cap = block(c, tol=0.1)
    # National trade: ZESCO, plus CEC and the traders where ERB publishes them
    tr = rows(raw / 'zmb_trade_erb.csv')
    totals: dict = defaultdict(lambda: {'imports': 0.0, 'exports': 0.0})
    per: dict = defaultdict(lambda: {'imports': {}, 'exports': {}})
    check = {}
    for r in tr:
        y = int(r['year'])
        if r['partner'].startswith('TOTAL'):
            check[y] = float(r['exports_gwh'])
            continue
        for d in ('imports', 'exports'):
            totals[y][d] += float(r[f'{d}_gwh'] or 0)
        if r['partner'] == 'Democratic Republic of Congo (CEC)':
            add(per, y, 'exports', display['COD'], float(r['exports_gwh']))
    for y, v in check.items():
        assert abs(totals[y]['exports'] - v) <= 0.5, (y, totals[y], v)
    totals = dict(sorted(totals.items()))
    # Zimbabwe's records (ZERA): ZESCO's sales to the Zimplats mines and ZPC's sales to ZESCO. ZPC's sales
    # to CEC (858.9 GWh in 2025) exceed CEC's imports as ERB counts them (686.67): not used
    for r in rows(RAW / 'ZWE' / 'zwe_trade_zera.csv'):
        y, p = int(r['year']), r['partner']
        if p.startswith('Zambia') and r['imports_gwh']:
            add(per, y, 'exports', display['ZWE'], float(r['imports_gwh']))
        if p == 'Zambia (ZESCO)' and r['exports_gwh']:
            add(per, y, 'imports', display['ZWE'], float(r['exports_gwh']))
    for r in rows(RAW / 'TZA' / 'tza_trade.csv'):   # Tanzania's purchases from Zambia
        if r['partner'] == 'Zambia' and r['imports_gwh']:
            add(per, int(r['year']), 'exports', display['TZA'], float(r['imports_gwh']))
    flows, unsplit = split(per, totals)
    assert not any(u['over'] for u in unsplit.values()), unsplit
    path = SUPPLY / 'ZMB.json'
    supply = load(path)
    supply['generation'] = {
        'source': 'ERB, energy sector reports', 'unit': 'GWh', **gen,
        'note': ('Energy sent out by grid plants of ZESCO and independent producers. From 2024 also the Dangote '
                 'cement plant\'s coal unit (242 GWh in 2024). Sugar estates\' own plants and rooftop solar not '
                 'counted.'),
        'demand': [rnd(fuel_sum(g, y) + totals[y]['imports'] - totals[y]['exports']) for y in gen['years']],
        'demand_note': 'Generation sent out plus imports minus exports (ERB).',
    }
    supply['capacity'] = {'source': 'ERB, energy sector reports', 'unit': 'MW', **cap,
                          'note': ('Installed capacity on 31 December, grid and off-grid. 2015 without the total; 2022 '
                                   'published as a total only (3,777 MW).')}
    write_json(path, supply)
    years = sorted(totals)
    write_json(TRADE / 'ZMB.json', {
        'country': display['ZMB'], 'unit': 'GWh', 'source': "ERB; Zimbabwe's and Tanzania's records by partner",
        'note': ('Totals from ERB: ZESCO, plus CEC\'s imports in 2015-2018 and 2025 and the exports of CEC and '
                 'traders from 2024; 2024 imports are ZESCO\'s only. Partners from Zimbabwe\'s regulator (ZERA), '
                 'Tanzania\'s Economic Survey and CEC\'s exports to DR Congo. Other: SAPP market trades and contracts '
                 'with Mozambique, South Africa, Namibia, Botswana and DR Congo, for which ERB gives 2024 shares only.'),
        'years': years, **flows,
    })
    print(f"ZMB: generation {gen['years'][0]}-{gen['years'][-1]}, capacity, trade (ERB); unsplit {unsplit}")


def zimbabwe(display: dict) -> None:
    raw = RAW / 'ZWE'
    g = table(raw / 'zwe_generation_zera.csv', 'gwh')
    gen = block(g, tol=0.2, zero=('Bioenergy', 'Oil & Other Fossil', 'Other'))
    assert gen['years'] == list(range(2018, 2026)), gen['years']
    bal = balance(raw / 'zwe_balance_zera.csv')
    assert sorted(bal) == gen['years'], sorted(bal)
    tr = rows(raw / 'zwe_trade_zera.csv')
    totals = {int(r['year']): {'imports': float(r['imports_gwh'] or 0), 'exports': float(r['exports_gwh'] or 0)}
              for r in tr if r['partner'] == 'TOTAL (ZERA)'}
    for y in bal:
        assert abs(fuel_sum(g, y) - bal[y]['generation']) <= 0.2, (y, fuel_sum(g, y), bal[y])
        for d in ('imports', 'exports'):
            assert abs(totals[y][d] - bal[y][d]) <= 0.2, (y, d, totals[y], bal[y])
    code = {'South Africa': 'ZAF', 'Mozambique': 'MOZ', 'Zambia': 'ZMB', 'Namibia (NamPower,': 'NAM'}
    per: dict = defaultdict(lambda: {'imports': {}, 'exports': {}})
    for r in tr:
        p = r['partner']
        iso = next((v for k, v in code.items() if p.startswith(k)), None)
        if iso is None:
            assert p.startswith(('TOTAL', 'SAPP', 'EnPower', 'Namibia (NamPower) and SAPP')), p
            continue   # SAPP market trades, the trader EnPower, NamPower and the market together (2018)
        for d in ('imports', 'exports'):
            if r[f'{d}_gwh']:
                add(per, int(r['year']), d, display[iso], float(r[f'{d}_gwh']))
    flows, unsplit = split(per, totals)
    assert not any(u['over'] for u in unsplit.values()), unsplit
    path = SUPPLY / 'ZWE.json'
    supply = load(path)
    supply['generation'] = {
        'source': 'ZERA, annual reports', 'unit': 'GWh', **gen,
        'note': ('Energy delivered to the grid by plants in Zimbabwe. Coal: Hwange (units 7 and 8 from 2023), the '
                 'small coal stations and the ZZEE plant (from 2022). Other: two mines, technology not stated. Own-use plants (sugar estates, '
                 'smelters) and rooftop solar not counted.'),
        'demand': [rnd(fuel_sum(g, y) + totals[y]['imports'] - totals[y]['exports']) for y in gen['years']],
        'demand_note': 'Generation plus imports minus exports (ZERA).',
    }
    write_json(path, supply)
    years = sorted(totals)
    write_json(TRADE / 'ZWE.json', {
        'country': display['ZWE'], 'unit': 'GWh', 'source': 'ZERA, annual reports',
        'note': ('By contract partner: Eskom, Cahora Bassa and EDM, ZESCO (including its sales to the Zimplats '
                 'mines) and CEC, NamPower. Exports are ZPC\'s own sales. Other: SAPP market trades and a trader; '
                 'in 2018 NamPower and the market together.'),
        'years': years, **flows,
    })
    print(f"ZWE: generation and trade {years[0]}-{years[-1]} (ZERA); Ember capacity kept")


def lesotho(display: dict) -> None:
    raw = RAW / 'LSO'
    g = table(raw / 'lso_generation_lhda.csv', 'gwh')
    bal = balance(raw / 'lso_balance.csv')
    assert sorted(bal) == sorted(g), (sorted(bal), sorted(g))
    for y in g:   # the balance's generation is the sum of the two plants: their total
        g[y]['Total'] = bal[y]['generation']
    gen = block(g, tol=0.01, zero=('Solar',))
    tr = rows(raw / 'lso_trade.csv')
    totals = {int(r['year']): {'imports': float(r['imports_gwh']), 'exports': float(r['exports_gwh'])}
              for r in tr if r['partner'] == 'TOTAL'}
    for y in bal:
        for d in ('imports', 'exports'):
            assert abs(totals[y][d] - bal[y][d]) <= 0.01, (y, d, totals[y], bal[y])
    per: dict = defaultdict(lambda: {'imports': {}, 'exports': {}})
    for r in tr:
        if r['partner'] != 'TOTAL':
            iso = {'South Africa': 'ZAF', 'Mozambique': 'MOZ'}[r['partner']]
            for d in ('imports', 'exports'):
                if r[f'{d}_gwh']:
                    add(per, int(r['year']), d, display[iso], float(r[f'{d}_gwh']))
    flows, unsplit = split(per, totals)
    assert not any(u['over'] for u in unsplit.values()), unsplit
    pk = rows(raw / 'lso_peak_fiscal.csv')
    py = [int(r['year']) for r in pk]
    path = SUPPLY / 'LSO.json'
    supply = load(path)
    supply['generation'] = {
        'source': 'LHDA; Bureau of Statistics', 'unit': 'GWh', **gen,
        'note': ("'Muela hydropower station (LHDA) and, from November 2023, the Ha Ramarothole solar plant (energy "
                 "bought by LEC). LEC's small plants (1 to 2 GWh a year) not counted. 'Muela was shut from October "
                 '2024 for tunnel maintenance.'),
        'demand': [rnd(fuel_sum(g, y) + bal[y]['imports'] - bal[y]['exports']) for y in gen['years']],
        'demand_note': 'Generation plus imports minus exports (Bureau of Statistics, from LHDA and LEC).',
    }
    supply['peak'] = {
        'source': 'LEWA, annual reports', 'unit': 'MW', 'basis': 'fiscal',
        'note': ("The country's maximum demand as LEWA reports it; definition and date not published. LEC's own "
                 'figures are lower. Fiscal year (April to March).'),
        'years': py, 'period_labels': [fy_label(y) for y in py], 'values': [float(r['mw']) for r in pk],
        'dates': [None for _ in pk],
    }
    write_json(path, supply)
    years = sorted(totals)
    write_json(TRADE / 'LSO.json', {
        'country': display['LSO'], 'unit': 'GWh', 'source': 'Bureau of Statistics, energy reports (LHDA and LEC data)',
        'note': ("LEC's purchases from Eskom and EDM (split from 2022; EDM's power crosses South Africa). Exports: "
                 "'Muela's surplus sold to Eskom."),
        'years': years, **flows,
    })
    print(f"LSO: generation and trade {years[0]}-{years[-1]} (LHDA, BOS); LEWA peak; Ember capacity kept")


def eswatini(display: dict) -> None:
    raw = RAW / 'SWZ'
    g = table(raw / 'swz_generation_esera.csv', 'gwh')
    # ESERA's 2017-18 total (492) is 1.9 GWh above its own rows (EEC 207, RESCorp 118, USL 165, Wundersight 0.1)
    gen = block(g, tol=2.0, fiscal=True)
    bal = balance(raw / 'swz_balance_esera.csv')
    assert sorted(bal) == gen['years'], sorted(bal)
    tr = rows(raw / 'swz_trade.csv')
    totals = {int(r['year']): {'imports': float(r['imports_gwh'])} for r in tr if r['partner'] == 'TOTAL'}
    for y in bal:
        assert abs(totals[y]['imports'] - bal[y]['imports']) <= 0.01 and not bal[y]['exports'], (y, totals[y], bal[y])
    per: dict = defaultdict(lambda: {'imports': {}})
    for r in tr:
        if r['partner'] in ('South Africa', 'Mozambique', 'Botswana'):
            iso = {'South Africa': 'ZAF', 'Mozambique': 'MOZ', 'Botswana': 'BWA'}[r['partner']]
            add(per, int(r['year']), 'imports', display[iso], float(r['imports_gwh']))
    # Eskom's own sales to Eswatini where EEC and ESERA do not give them (equal to them from 2018-19)
    for r in rows(RAW / 'ZAF' / 'zaf_trade_eskom.csv'):
        y = int(r['year'])
        if r['partner'] == 'Eswatini' and y in totals and display['ZAF'] not in per[y]['imports']:
            add(per, y, 'imports', display['ZAF'], float(r['exports_gwh']))
    flows, unsplit = split(per, totals, directions=('imports',))
    assert not unsplit['imports']['over'], unsplit
    pk = rows(raw / 'swz_peak_fiscal.csv')
    py = [int(r['year']) for r in pk]
    path = SUPPLY / 'SWZ.json'
    supply = load(path)
    supply['generation'] = {
        'source': 'ESERA, annual reports', 'unit': 'GWh', **gen,
        'note': ("Fiscal year (April to March). EEC's hydro and solar plants, a small solar producer and the sugar "
                 "mills' plants (bagasse, with a small hydro unit), mostly for their own use. A distillery's coal unit "
                 'and own-use rooftop solar not counted.'),
        'demand': [rnd(fuel_sum(g, y) + bal[y]['imports']) for y in gen['years']],
        'demand_note': 'Generation plus imports (ESERA), fiscal year; no exports.',
    }
    supply['peak'] = {
        'source': 'EEC, annual reports', 'unit': 'MW', 'basis': 'fiscal',
        'note': ("Maximum demand on EEC's grid, the sugar mills included when they draw from it. 2023-24 and 2025-26 "
                 'held down by load shedding; EEC puts demand at 252.5 and 258.3 MW. Fiscal year (April to March).'),
        'years': py, 'period_labels': [fy_label(y) for y in py], 'values': [float(r['mw']) for r in pk],
        'dates': [r['when_local'] or None for r in pk],
    }
    write_json(path, supply)
    years = sorted(totals)
    write_json(TRADE / 'SWZ.json', {
        'country': display['SWZ'], 'unit': 'GWh', 'source': "EEC and ESERA; Eskom's sales for 2024-25 and 2025-26",
        'note': ("Imports only, fiscal year (April to March), by contract partner: Eskom, EDM and, from 2024-25, BPC "
                 "(through South Africa). Other: SAPP market purchases, and EDM in 2018-19 to 2020-21 and from "
                 "2024-25. Totals: EEC to 2015-16, ESERA after. The Mozal smelter's supply crossing Eswatini is not "
                 'counted.'),
        'year_basis': 'fiscal', 'years': years, 'period_labels': [fy_label(y) for y in years], 'exports': {}, **flows,
    })
    print(f"SWZ: generation {gen['period_labels'][0]} to {gen['period_labels'][-1]} (ESERA), imports, EEC peak; "
          'Ember capacity kept')


def not_split_total(g: dict) -> dict:
    """A year published as a total only is drawn as 'Other' (not split by fuel)."""
    return {y: ({'Other': d['Total'], 'Total': d['Total']} if set(d) == {'Total'} else d) for y, d in g.items()}


def botswana(display: dict) -> None:
    raw = RAW / 'BWA'
    g = not_split_total(table(raw / 'bwa_generation_statsbots.csv', 'gwh', start=2015))
    gen = block(g, tol=0.1, zero=('Other',))   # 'Other' is 0 in the year split by fuel
    assert gen['years'] == list(range(2015, 2026)), gen['years']
    bal = {y: v for y, v in balance(raw / 'bwa_balance_statsbots.csv').items() if y >= 2015}
    assert sorted(bal) == gen['years'], sorted(bal)
    tr = [r for r in rows(raw / 'bwa_trade_statsbots.csv') if int(r['year']) >= 2015]
    totals = {int(r['year']): {'imports': float(r['imports_gwh'])} for r in tr if r['partner'] == 'TOTAL'}
    code = {'South Africa': 'ZAF', 'Zambia': 'ZMB', 'Mozambique': 'MOZ', 'Namibia': 'NAM'}
    per: dict = defaultdict(lambda: {'imports': {}})
    for r in tr:
        iso = next((v for k, v in code.items() if r['partner'].startswith(k)), None)
        if iso:
            add(per, int(r['year']), 'imports', display[iso], float(r['imports_gwh']))
        else:
            assert r['partner'].startswith(('TOTAL', 'SAPP', 'Cross-border')), r['partner']
    for y in bal:
        assert abs(totals[y]['imports'] - bal[y]['imports']) <= 0.01, (y, totals[y], bal[y])
    flows, unsplit = split(per, totals, directions=('imports',))
    assert not unsplit['imports']['over'], unsplit
    # BPC's installed capacity at 31 March, in the years its report lists both the coal and the diesel plants
    c = defaultdict(dict)
    for r in rows(raw / 'bwa_capacity_bpc.csv'):
        if r['basis'].startswith('FY Apr-Mar (') and r['fuel'] != 'Total':
            c[int(r['year'])][r['fuel']] = float(r['mw'])
    c = {y: d for y, d in c.items() if {'Coal', 'Oil & Other Fossil'} <= set(d)}
    cap = block(c, tol=0, fiscal=True)
    pk = rows(raw / 'bwa_peak_fiscal.csv')
    py = [int(r['year']) for r in pk]
    path = SUPPLY / 'BWA.json'
    supply = load(path)
    supply['generation'] = {
        'source': 'Statistics Botswana (BPC data)', 'unit': 'GWh', **gen,
        'note': ('Generation sent out by BPC (Morupule coal plants, diesel peaking plants, solar). Split by fuel only '
                 'for 2025; earlier years are totals.'),
        'demand': [rnd(fuel_sum(g, y) + bal[y]['imports']) for y in gen['years']],
        'demand_note': ("Generation plus imports (Statistics Botswana); BPC's market sales, up to 221 GWh a year, are "
                        'not published by calendar year.'),
    }
    supply['capacity'] = {'source': 'BPC, annual reports', 'unit': 'MW', **cap,
                          'note': ("Installed capacity at 31 March: Morupule A and B (coal), Orapa and Matshelagabedi "
                                   '(diesel), utility solar where listed. Years in which BPC does not list every plant '
                                   'are left out.')}
    supply['peak'] = {
        'source': 'BPC, annual reports', 'unit': 'MW', 'basis': 'fiscal',
        'note': 'System maximum demand; definition and date not published. Fiscal year (April to March).',
        'years': py, 'period_labels': [fy_label(y) for y in py], 'values': [float(r['mw']) for r in pk],
        'dates': [None for _ in pk],
    }
    write_json(path, supply)
    years = sorted(totals)
    write_json(TRADE / 'BWA.json', {
        'country': display['BWA'], 'unit': 'GWh', 'source': 'Statistics Botswana (BPC data)',
        'note': ('Imports by contract partner, from 2021 (2022: total only); BPC pays wheeling charges for power '
                 "crossing neighbours. Other: SAPP markets and cross-border supplies. Exports (BPC's market sales) are "
                 'not published by calendar year.'),
        'years': years, 'exports': {}, **flows,
    })
    print(f"BWA: generation {gen['years'][0]}-{gen['years'][-1]} and imports (Statistics Botswana); BPC capacity and peak")


def namibia(display: dict) -> None:
    raw = RAW / 'NAM'
    g = not_split_total(table(raw / 'nam_generation_ecb.csv', 'gwh'))
    gen = block(g, tol=0.2, zero=('Other',))   # 'Other' is 0 in the years split by fuel
    assert gen['years'] == list(range(2020, 2026)), gen['years']
    bal = balance(raw / 'nam_balance_nsa.csv')
    assert sorted(bal) == gen['years'], sorted(bal)
    tr = rows(raw / 'nam_trade.csv')
    totals = {int(r['year']): {'imports': float(r['imports_gwh']), 'exports': float(r['exports_gwh'])}
              for r in tr if r['partner'] == 'TOTAL'}
    for y in bal:
        for d in ('imports', 'exports'):
            assert abs(totals[y][d] - bal[y][d]) <= 0.01, (y, d, totals[y], bal[y])
    code = {'South Africa': 'ZAF', 'Zambia': 'ZMB', 'Zimbabwe': 'ZWE'}
    per: dict = defaultdict(lambda: {'imports': {}, 'exports': {}})
    for r in tr:
        iso = next((v for k, v in code.items() if r['partner'].startswith(k)), None)
        if iso:
            add(per, int(r['year']), 'imports', display[iso], float(r['imports_gwh']))
        else:
            assert r['partner'].startswith(('TOTAL', 'SAPP')), r['partner']
    flows, unsplit = split(per, totals)
    assert not any(u['over'] for u in unsplit.values()), unsplit
    pk = rows(raw / 'nam_peak_fiscal.csv')
    py = [int(r['year']) for r in pk]
    path = SUPPLY / 'NAM.json'
    supply = load(path)
    supply['generation'] = {
        'source': 'ECB, monthly energy profiles (NamPower data); NSA for 2020', 'unit': 'GWh', **gen,
        'note': ('Grid generation: NamPower plants (Ruacana hydro, Van Eck coal, Anixas diesel, solar) and independent '
                 'producers. 2020: total only (NSA). Rooftop solar and mines\' own plants not counted.'),
        'demand': [rnd(fuel_sum(g, y) + bal[y]['imports'] - bal[y]['exports']) for y in gen['years']],
        'demand_note': ("Generation plus imports minus exports; trade from NSA, Eskom's direct supply to Orange River "
                        'customers included.'),
    }
    supply['peak'] = {
        'source': 'NamPower, annual reports; ECB to 2017-18', 'unit': 'MW', 'basis': 'fiscal',
        'note': ("Maximum hourly demand on NamPower's transmission system, imports included, the Skorpion mine (fed by "
                 'Eskom) left out. Fiscal year (July to June).'),
        'years': py, 'period_labels': [fy_label(y) for y in py], 'values': [float(r['mw']) for r in pk],
        'dates': [r['when_local'] or None for r in pk],
    }
    write_json(path, supply)
    years = sorted(totals)
    write_json(TRADE / 'NAM.json', {
        'country': display['NAM'], 'unit': 'GWh', 'source': 'NSA (totals); ECB (suppliers)',
        'note': ('Imports by contract partner from 2021: Eskom, ZESCO and ZPC (Zimbabwe power reaches Namibia through '
                 "neighbours). Other: SAPP market purchases and Eskom's direct supply to Orange River customers. Exports, "
                 'mostly SAPP market sales, are not published by partner.'),
        'years': years, **flows,
    })
    print(f"NAM: generation and trade {years[0]}-{years[-1]} (ECB, NSA); NamPower peak; Ember capacity kept")


def malawi() -> None:
    raw = RAW / 'MWI'
    g = table(raw / 'mwi_generation_digest.csv', 'gwh', start=2015)
    gen = block(g, tol=0.1, zero=('Oil & Other Fossil', 'Solar'))
    assert gen['years'] == list(range(2015, 2021)), gen['years']
    path = SUPPLY / 'MWI.json'
    supply = load(path)
    supply['generation'] = {
        'source': 'Ministry of Energy, Energy Statistics Digest 2020', 'unit': 'GWh', **gen,
        'note': ('Grid producers: EGENCO, independent producers and a rental diesel plant. Sugar mills left out '
                 '(estimates). No national total after 2020: independent producers\' output is not published.'),
        'demand': [rnd(fuel_sum(g, y)) for y in gen['years']],
        'demand_note': ('Generation; border-town supplies (about 10 GWh in and 20 GWh out in 2020) are not '
                        'published for the other years.'),
    }
    cap = supply.get('capacity') or {}
    caveat = 'Oil keeps the 78 MW rental plant after its contract ended in March 2022.'
    if cap.get('source', '').startswith('Ember') and caveat not in cap.get('note', ''):
        cap['note'] = f"{cap.get('note', '')} {caveat}".strip()
    write_json(path, supply)
    print(f"MWI: generation {gen['years'][0]}-{gen['years'][-1]} (Digest); Ember capacity kept")


def angola() -> None:
    path = SUPPLY / 'AGO.json'
    supply = load(path)
    gen = supply['generation']
    assert gen['source'].startswith('Ember'), gen['source']
    caveat = ("Official figures stop in 2017, apart from a chart total for 2019, and disagree: for 2017 PRODEL's "
              'plants give 9.7 TWh and the energy ministry 13.1 TWh. Ember is kept.')
    gen['note'] = gen.get('note', '').split(' No official series after 2017.')[0]   # an earlier wording
    if caveat not in gen.get('note', ''):
        gen['note'] = f"{gen.get('note', '')} {caveat}".strip()
    write_json(path, supply)
    write_json(TRADE / 'AGO.json', {
        'country': 'Angola', 'status': 'none',
        'note': ('No cross-border flow of the national grid is published. Namibia\'s regulator reports small '
                 'NamPower sales to supply points in Angola, not split by country.'),
        'source': 'ECB, statistical bulletin 2022 (Namibia)',
    })
    print('AGO: Ember kept (official figures stop in 2017 and disagree)')


# ── tariffs ──────────────────────────────────────────────────────────────────

def tariff_entries() -> dict[str, dict]:
    out = {}
    # South Africa: Tshwane (Pretoria), 100 kWh in block 1 and 200 in block 2; new rates on 1 July
    t = rows(RAW / 'ZAF' / 'zaf_tariffs_2025.csv')
    usd, vat = fx('ZAF')
    h = 'Household, City of Tshwane (Pretoria), domestic standard supply'
    per = [('1 Jul 2024', '2025-01-01', '2025-06-30'), ('1 Jul 2025', '2025-07-01', '2025-12-31')]
    c = sum(rate(t, h, '300 kWh a month', a) * days(b, e) for a, b, e in per) / 365
    out['ZAF'] = {'res': round(c / 100 * (1 + vat) / usd, 4), 'ind': None, 'year': 2025,
                  'source': 'City of Tshwane, tariff gazettes; Eskom, schedule of standard prices',
                  'note': ('Households in Tshwane (Pretoria) at 300 kWh a month (two blocks), with VAT; new rates from '
                           "1 July, weighted by days. Industry (Eskom's Megaflex) pays time-of-use rates only. At "
                           "the mean of the central bank's daily rates.")}
    # Mozambique: EDM's tariffs of March 2019, published with VAT, unchanged in 2025
    t = rows(RAW / 'MOZ' / 'moz_tariffs_2025.csv')
    usd, vat = fx('MOZ')
    out['MOZ'] = {'res': round(rate(t, 'Households: "Tarifa Doméstica"', '0-300 kWh', '1 Jan') / usd, 4),
                  'ind': round(rate(t, 'Industry: "Média Tensão', 'energy', '1 Jan') / (1 + vat) / usd, 4),
                  'year': 2025, 'source': 'EDM tariffs, as listed by MIREME',
                  'note': ('Households at 300 kWh a month (domestic tariff, first band; prepaid 8.44 MZN/kWh), with '
                           'VAT; medium-voltage energy charge without VAT; fixed and power charges left out. Tariffs of '
                           'March 2019, unchanged in 2025. At the central bank rate.')}
    # Zambia: emergency tariff to 31 October, new tariff from 1 November; VAT 16% and excise 3% on top
    t = rows(RAW / 'ZMB' / 'zmb_tariffs_2025.csv')
    usd, vat = fx('ZMB')
    per = [('1 Jan 2025', '2025-01-01', '2025-10-31'), ('1 Nov 2025', '2025-11-01', '2025-12-31')]
    bill = sum(rate(t, 'ZESCO residential, 300 kWh/month', 'bill for 300 kWh', a) * days(b, e) for a, b, e in per) / 365
    ind = sum(rate(t, 'ZESCO maximum demand MD2', 'energy charge', a) * days(b, e) for a, b, e in per) / 365
    out['ZMB'] = {'res': round(bill / 300 * (1 + vat + 0.03) / usd, 4), 'ind': round(ind / usd, 4), 'year': 2025,
                  'source': 'ERB, tariff decisions',
                  'note': ('Households at 300 kWh a month (ZESCO residential, blocks on successive slices) with VAT '
                           'and the 3% excise duty; emergency tariff to 31 October, new tariff from 1 November, '
                           'weighted by days. Industry: MD2 energy charge (301-2,000 kVA), without taxes. At the '
                           "Bank of Zambia's average rate.")}
    # Zimbabwe: set in US dollars; domestic electricity VAT-exempt, 6% rural electrification levy
    t = rows(RAW / 'ZWE' / 'zwe_tariffs_2025.csv')
    out['ZWE'] = {'res': round(rate(t, 'ZETDC domestic, 300 kWh/month', 'bill for 300 kWh', '1 Jan') / 300 * 1.06, 4),
                  'ind': None, 'year': 2025, 'source': 'ZETDC tariff schedule, approved by ZERA',
                  'note': ('Set in US dollars, paid in ZiG. Households on the stepped prepaid tariff at 300 kWh a '
                           'month, with the 6% rural electrification levy; no VAT on domestic electricity. Industry '
                           '(11 kV maximum demand) pays time-of-use rates only. Unchanged since December 2023.')}
    # Lesotho: 30 kWh at the lifeline rate, 270 at the domestic rate; new rates on 1 April
    t = rows(RAW / 'LSO' / 'lso_tariffs_2025.csv')
    usd, _ = fx('LSO')
    per = [('1 Jan', '2025-01-01', '2025-03-31'), ('1 Apr', '2025-04-01', '2025-12-31')]
    res = sum((30 * rate(t, 'Households: Domestic, block 1', 'first 30', a)
               + 270 * rate(t, 'Households: Domestic (prepaid and credit)', 'consumption above 30', a)) / 300
              * days(b, e) for a, b, e in per) / 365
    ind = sum(rate(t, 'Industry: Industrial HV', 'energy charge', a) * days(b, e) for a, b, e in per) / 365
    out['LSO'] = {'res': round(res / usd, 4), 'ind': round(ind / usd, 4), 'year': 2025,
                  'source': 'LEWA, approved LEC charges',
                  'note': ('Households at 300 kWh a month (30 kWh lifeline, the rest at the domestic rate); industrial '
                           'high-voltage energy charge; levies included, VAT not; demand charge left out; new rates from '
                           '1 April, weighted by days. At the rand rate (the loti is pegged to the rand).')}
    # Eswatini: S1 domestic, one rate on every kWh; new rates on 1 April; households VAT-exempt
    t = rows(RAW / 'SWZ' / 'swz_tariffs_2025.csv')
    usd, _ = fx('SWZ')
    res = sum(rate(t, 'Households: S1 Domestic', 'all kWh', a) * days(b, e) for a, b, e in per) / 365
    out['SWZ'] = {'res': round(res / usd, 4), 'ind': None, 'year': 2025, 'source': 'EEC, tariff schedules',
                  'note': ('Households on the domestic tariff (one rate on every kWh), with the 2.5% rural '
                           'electrification levy; no VAT on household supply; new rates from 1 April, weighted by '
                           'days. Industry (medium voltage) pays time-of-use rates only. At the central bank rate.')}
    # Angola: Decreto Executivo 122/19 to 3 June, IRSEA Despacho 3133/25 from 4 June
    t = rows(RAW / 'AGO' / 'ago_tariffs_2025.csv')
    usd, _ = fx('AGO')
    per = [('1 Jan', '2025-01-01', '2025-06-03'), ('4 Jun', '2025-06-04', '2025-12-31')]
    res = sum(rate(t, 'Households: "BT - Doméstica Monofásica', 'energy', a) * days(b, e) for a, b, e in per) / 365
    ind = sum(rate(t, 'Industry: "MT - Indústria (MTI)"', 'energy', a) * days(b, e) for a, b, e in per) / 365
    out['AGO'] = {'res': round(res / usd, 4), 'ind': round(ind / usd, 4), 'year': 2025,
                  'source': 'Decreto Executivo 122/19; IRSEA, Despacho 3133/25',
                  'note': ('Households on the single-phase domestic tariff (300 kWh a month is above the social '
                           'tariffs); medium-voltage industry energy charge; fixed and demand charges left out; new '
                           'tariffs from 4 June, weighted by days; the instruments do not mention VAT. At the mean of '
                           "the central bank's daily rates.")}
    # Botswana: VAT included; 10 thebe/kWh levy on top. To 30 June every unit is charged at the rate of the
    # band the month's consumption falls in (BERA's 2020 FAQ: 300 kWh = 300 x the upper rate); from 1 July
    # the two bands are successive blocks (BPC's 2026-27 consultation paper, Table 4: band averages)
    t = rows(RAW / 'BWA' / 'bwa_tariffs_2025.csv')
    usd, vat = fx('BWA')
    per = [('1 January', '2025-01-01', '2025-06-30'), ('1 July', '2025-07-01', '2025-12-31')]
    levy = rate(t, 'All categories', 'levy', '1 January')
    res = (rate(t, 'Domestic (TOU 4)', 'energy, above 200', '1 January') * days('2025-01-01', '2025-06-30')
           + (200 * rate(t, 'Domestic (TOU 4)', 'energy, first 200', '1 July')
              + 100 * rate(t, 'Domestic (TOU 4)', 'energy, above 200', '1 July')) / 300
           * days('2025-07-01', '2025-12-31')) / 365
    ind = sum(rate(t, 'Large Business (TOU 8; business', 'energy', a) * days(b, e) for a, b, e in per) / 365
    out['BWA'] = {'res': round((res + levy) / usd, 4), 'ind': round((ind / (1 + vat) + levy) / usd, 4), 'year': 2025,
                  'source': 'BPC, tariff sheet',
                  'note': ('Households at 300 kWh a month with VAT: every unit at the upper band\'s rate to 30 June, '
                           'two blocks from 1 July; large business '
                           '(11 kV and above) energy charge without VAT; both with the 10 thebe/kWh levy; fixed and '
                           'demand charges left out; new rates from 1 July, weighted by days. At the central bank '
                           'rate.')}
    # Namibia: City of Windhoek prepaid, one rate on every kWh, plus surcharge and levies; zero-rated
    t = rows(RAW / 'NAM' / 'nam_tariffs_2025.csv')
    usd, _ = fx('NAM')
    per = [('2025-01-01', '2025-01-01', '2025-07-31'), ('2025-08-01', '2025-08-01', '2025-12-31')]
    w = 'Household: City of Windhoek, Residential Prepaid'
    levies = rate(t, 'Levy: ECB levy', 'per kWh', 'whole') + rate(t, 'Levy: NEF levy', 'per kWh', 'whole')
    res = sum((rate(t, w, 'energy', a) + rate(t, w, 'Local Authority surcharge', a)) * days(b, e)
              for a, b, e in per) / 365 + levies
    out['NAM'] = {'res': round(res / usd, 4), 'ind': None, 'year': 2025,
                  'source': 'City of Windhoek and NamPower schedules, approved by ECB',
                  'note': ('Households in Windhoek on the prepaid tariff (one rate on every kWh), with the local '
                           'authority surcharge and the ECB and NEF levies; no VAT on residential supply; new rates '
                           'from 1 August, weighted by days. Industry pays time-of-use rates only. At the central '
                           'bank rate.')}
    # Malawi: prepaid domestic, 50 kWh then the rest; 16% increase on 1 February
    t = rows(RAW / 'MWI' / 'mwi_tariffs_2025.csv')
    usd, _ = fx('MWI')
    per = [('in force until', '2025-01-01', '2025-01-31'), ('1 Feb 2025', '2025-02-01', '2025-12-31')]
    h = 'Household: ET1 Domestic, Prepaid'
    res = sum((50 * rate(t, h, 'First 50', a) + 250 * rate(t, h, 'Above 50', a)) / 300 * days(b, e)
              for a, b, e in per) / 365
    out['MWI'] = {'res': round(res / usd, 4), 'ind': None, 'year': 2025, 'source': 'ESCOM, tariff schedules (MERA)',
                  'note': ('Households on the prepaid domestic tariff at 300 kWh a month (50 kWh, then the higher '
                           'block), levies included; the schedules do not say whether VAT is included; new rates from '
                           '1 February, weighted by days. Industry (medium voltage) pays time-of-use rates only. At '
                           'the central bank rate.')}
    return out


def run() -> None:
    display = names()
    zimbabwe(display)
    zambia(display)
    south_africa(display)
    mozambique(display)
    lesotho(display)
    eswatini(display)
    botswana(display)
    namibia(display)
    malawi()
    angola()
    write_tariffs(tariff_entries(), drop=[])


if __name__ == '__main__':
    run()
