"""
National sources for European countries that Eurostat does not cover, or covers for
another territory (data review lot 1, docs/data-review/LOT1_EUROPE.md). Runs after
reconcile_supply.py, which refreshes the Ember blocks this step adjusts.

Moldova (MDA)
  Supply stays Ember's, which covers both banks of the Dniester (the MGRES plant in
  the Transnistrian region included). National statistics (NBS, ANRE, Eurostat) cover
  the right bank only and count MGRES purchases as imports.
  Trade: commercial exchanges with Ukraine and Romania (raw/MDA/mda_trade_commercial.csv):
  Eurostat partner rows 2015-2017 and 2022 (Moldelectrica's 2022 import row is already net
  of exports, for which it prints no row), Moldelectrica's technical-economic indicators
  for the other years to 2025 (sum of quarters; identical to Eurostat within 0.5 GWh in
  2018-2021, and to ENTSO-E scheduled exchanges within 1% in 2024). Right-bank purchases from MGRES are
  internal on a both-bank view and are left out.
  Demand: Ember generation plus these net imports, every year. It equals Ember's own
  demand within 60 GWh in 2015-2023; Ember's net imports are 0.3-0.4 TWh too low in
  2024 and 2025.

Ukraine (UKR)
  Supply stays Ember's to 2022; Ukraine has published no detailed statistics since
  (IEA, World Energy Balances documentation 2025). Ember's 2022 capacity repeats 2021
  value for value and is dropped.
  Trade: ENTSO-E scheduled commercial exchanges by border, 2023-2025
  (raw/UKR/entsoe_sched_*.csv); their totals equal the regulator NEURC's annual reports
  within 1 GWh (2023 imports 806.5 / exports 366.1 GWh, 2024 4,440.7 / 366.9, 2025
  3,384 / 2,166). Earlier years are left out: Eurostat stops in 2020, 2022 has no
  complete source, and before 2022 the scheduled data do not reproduce national figures.

Switzerland (CHE), not in Eurostat
  Trade: SFOE, "Physikalische Einfuhr und Ausfuhr der Schweiz von Elektrizitaet nach
  Laendern", sheet "pro Jahr" (pubdb 9333, raw/CHE/bfe_9333_...xlsx), physical flows,
  Liechtenstein included; totals equal SFOE's electricity balance. The ENTSO-E file it
  replaces doubled exports to Italy in 2015-2016 and was 9-21% low in 2019-2024.
  Supply stays Ember's: SFOE counts pumped-storage output in hydro (not published apart)
  and nuclear net; totals agree within 5% (docs/data-review/LOT1_EUROPE.md).
  Tariffs: ElCom median tariffs 2025 (LINDAS, raw/CHE/elcom_lindas_median_swiss_2023_2026.json),
  household H4 (4,500 kWh a year) with 8.1% VAT added, business C7 (7,500 MWh a year)
  without VAT; CHF at the ECB's 2025 average.

United Kingdom (GBR), in Eurostat only to 2019
  Generation: DESNZ Energy Trends table 5.1b, all generating companies
  (raw/GBR/desnz_ET_5.1_DEC_26.xlsx, sheet "Annual"), Ember's own source. Ember adds
  pumped-storage and battery output to "Other Fossil" (1.7-3.7 TWh a year); here they
  are left out, as for every country. 2025 is provisional.
  Trade: DESNZ Energy Trends table 5.6 (raw/GBR/desnz_ET_5.6_DEC_26.xlsx), physical flows
  at the UK boundary: Ireland covers the North-South tie and the Ireland-Wales links;
  Moyle (Great Britain to Northern Ireland) is internal.
  Demand: generation above plus these net imports. Ember's net imports come from
  Eurostat to 2019 and are 4-12 TWh too low from 2020 (2024: 22.3 against 33.4 TWh).
  Capacity stays Ember's.
  Tariffs: DESNZ Quarterly Energy Prices 2025: table 2.2.1 average domestic bill for
  3,400 kWh with VAT and standing charge (GBP 1,069.34, so 31.45 p/kWh), table 3.4.2
  non-domestic Medium band (2,000-19,999 MWh) with Climate Change Levy, without VAT
  (25.91 p/kWh); GBP at the ECB's 2025 average.

Germany (DEU), trade only
  Eurostat's partner breakdown for Germany omits Belgium, Switzerland, Denmark, Norway and
  Sweden in most years. Destatis foreign trade statistics for CN 2716 cover every
  neighbour; read through Eurostat Comext DS-045409 (reporter DE, product 27160000,
  supplementary quantity in MWh; raw/DEU/eurostat_comext_DS045409_DE_27160000_flow{1,2}.json).
  Physical flows to 2022; from 2023 Destatis records scheduled commercial exchanges
  (method change announced 20 November 2026). Totals are within 3.5% of Eurostat's
  physical totals in 2015-2021.

Usage:
  python tools/pipelines/europe_national.py
"""
from __future__ import annotations

import csv
import json
import re
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / 'data-source' / 'raw'
SUPPLY = ROOT / 'public' / 'data' / 'supply'
TRADE = ROOT / 'public' / 'data' / 'trade'
REGIONS = ROOT / 'public' / 'data' / 'regions.json'
ISO2 = {'UA': 'UKR', 'PL': 'POL', 'SK': 'SVK', 'HU': 'HUN', 'RO': 'ROU', 'MD': 'MDA'}


def names() -> dict[str, str]:
    reg = json.loads(REGIONS.read_text(encoding='utf-8'))
    return {c['iso']: c['name'] for r in reg['regions'] for c in r['countries']}


def write_json(path: Path, data: dict) -> None:
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False, allow_nan=False) + '\n', encoding='utf-8')


def trade_file(country: str, source: str, note: str, flows: dict[tuple[int, str], tuple[float, float]]) -> dict:
    """flows: {(year, partner name): (imports, exports)} -> explorer trade file."""
    years = sorted({y for y, _ in flows})
    partners = sorted({p for _, p in flows})
    block = {}
    for k, key in ((0, 'imports'), (1, 'exports')):
        series = {p: [round(flows.get((y, p), (0.0, 0.0))[k], 1) for y in years] for p in partners}
        block[key] = dict(sorted(((p, v) for p, v in series.items() if any(v)), key=lambda kv: -sum(kv[1])))
    return {'country': country, 'unit': 'GWh', 'source': source, 'note': note, 'years': years, **block}


def moldova(display: dict) -> None:
    flows = {}
    with open(RAW / 'MDA' / 'mda_trade_commercial.csv', encoding='utf-8') as f:
        for r in csv.DictReader(f):
            flows[(int(r['year']), display[r['partner']])] = (float(r['imports_gwh']), float(r['exports_gwh']))
    trade = trade_file(display['MDA'], 'Moldelectrica, technical-economic indicators; Eurostat (nrg_ti_eh, nrg_te_eh) to 2017',
                       'Commercial exchanges with Ukraine and Romania.', flows)
    write_json(TRADE / 'MDA.json', trade)

    path = SUPPLY / 'MDA.json'
    supply = json.loads(path.read_text(encoding='utf-8'))
    gen = supply['generation']
    net = {y: sum(v[i] for v in trade['imports'].values()) - sum(v[i] for v in trade['exports'].values())
           for i, y in enumerate(trade['years'])}
    for i, y in enumerate(gen['years']):
        if y in net:
            total = sum(v[i] or 0 for v in gen['fuels'].values())
            gen['demand'][i] = round(total + net[y], 1)
        else:
            gen['demand'][i] = None
    gen['demand_note'] = ('Both banks of the Dniester, the Transnistrian region included. '
                          'Generation plus net imports (Moldelectrica).')
    gen['note'] = 'Values converted from TWh (Ember) to GWh. Both banks of the Dniester.'
    path.write_text(json.dumps(supply, indent=2, ensure_ascii=False, allow_nan=False), encoding='utf-8')
    print(f"MDA: trade {trade['years'][0]}-{trade['years'][-1]}, net imports 2025 {net[2025]:,.0f} GWh; demand recomputed")


UKR_TRADE = RAW / 'UKR' / 'ukr_trade_scheduled.csv'


def ukraine_sum_schedules() -> None:
    """Hourly ENTSO-E scheduled exchanges (raw/UKR/entsoe_sched_<from>_to_<to>_<year>.csv,
    fetched with entsoe-py, about 150 MB, not committed) -> yearly totals by border in
    raw/UKR/ukr_trade_scheduled.csv (committed). Runs only where the hourly files exist."""
    sums: dict[tuple[int, str], list[float]] = {}
    for p in sorted((RAW / 'UKR').glob('entsoe_sched_*_to_*_*.csv')):
        a, b, y = re.search(r'sched_([A-Z]{2})_to_([A-Z]{2})_(\d{4})', p.name).groups()
        if int(y) < 2023:
            continue
        rows = [r for r in csv.reader(p.open(encoding='utf-8')) if r and r[0]]
        ts = [datetime.fromisoformat(r[0]) for r in rows]
        step = min((t2 - t1).total_seconds() for t1, t2 in zip(ts, ts[1:])) / 3600
        gwh = sum(float(r[1]) for r in rows) * step / 1000
        sums.setdefault((int(y), ISO2[a if b == 'UA' else b]), [0.0, 0.0])[0 if b == 'UA' else 1] += gwh
    if not sums:
        return
    with open(UKR_TRADE, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['year', 'partner', 'imports_gwh', 'exports_gwh', 'source'])
        for (y, p), (i, e) in sorted(sums.items()):
            w.writerow([y, p, round(i, 1), round(e, 1), 'ENTSO-E Transparency, scheduled commercial exchanges (A09), sum of hours'])


def ukraine(display: dict) -> None:
    ukraine_sum_schedules()
    flows = _csv_flows(UKR_TRADE, display)
    trade = trade_file(display['UKR'], 'ENTSO-E scheduled commercial exchanges; totals equal NEURC annual reports',
                       'Commercial exchanges. Not published by partner for 2021-2022.', flows)
    write_json(TRADE / 'UKR.json', trade)
    for i, y in enumerate(trade['years']):
        print(f"UKR {y}: imports {sum(v[i] for v in trade['imports'].values()):,.1f}, "
              f"exports {sum(v[i] for v in trade['exports'].values()):,.1f} GWh")

    path = SUPPLY / 'UKR.json'
    supply = json.loads(path.read_text(encoding='utf-8'))
    cap = supply['capacity']
    if 2022 in cap['years'] and 2021 in cap['years']:
        i, j = cap['years'].index(2022), cap['years'].index(2021)
        if all(v[i] == v[j] for v in cap['fuels'].values()):        # Ember repeats 2021
            cap['years'] = cap['years'][:i] + cap['years'][i + 1:]
            for f in cap['fuels']:
                cap['fuels'][f] = cap['fuels'][f][:i] + cap['fuels'][f][i + 1:]
            print('UKR: 2022 capacity (a copy of 2021) dropped')
    supply['generation']['demand_note'] = ('Generation plus net imports. 2022 is an estimate that includes '
                                           'occupied areas; no detailed statistics published since.')
    path.write_text(json.dumps(supply, indent=2, ensure_ascii=False, allow_nan=False), encoding='utf-8')


def _sheet(path: Path, name: str) -> list[tuple]:
    import warnings
    import openpyxl
    with warnings.catch_warnings():
        warnings.simplefilter('ignore')
        wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    return list(wb[name].iter_rows(values_only=True))


def _num(v) -> float:
    return float(v) if isinstance(v, (int, float)) else 0.0      # '[x]' = not applicable


def switzerland(display: dict) -> None:
    rows = _sheet(RAW / 'CHE' / 'bfe_9333_physikalische_einfuhr_ausfuhr_nach_laendern.xlsx', 'pro Jahr')
    head = next(i for i, r in enumerate(rows) if r[0] == 'Jahr')
    cols = rows[head]
    imp = {c: j for j, c in enumerate(cols[:7]) if c not in ('Jahr', 'TOTAL', None)}
    start = cols.index('Jahr', 1)                                   # second block: exports
    exp = {c: start + j for j, c in enumerate(cols[start:start + 7]) if c not in ('Jahr', 'TOTAL', None)}
    de = {'Deutschland': 'DEU', 'Frankreich': 'FRA', 'Italien': 'ITA', 'Oesterreich': 'AUT', 'Liechtenstein': 'LIE'}
    flows = {}
    for r in rows[head + 2:]:
        if not str(r[0] or '').strip().isdigit() or int(str(r[0]).strip()) < 2015:   # years are text
            continue
        y = int(str(r[0]).strip())
        tot_i, tot_e = 0.0, 0.0
        for c in imp:
            partner = display.get(de[c], c if c != 'Liechtenstein' else 'Liechtenstein')
            flows[(y, partner)] = (_num(r[imp[c]]), _num(r[exp[c]]))
            tot_i, tot_e = tot_i + _num(r[imp[c]]), tot_e + _num(r[exp[c]])
        assert abs(tot_i - _num(r[cols.index('TOTAL')])) < 2 and abs(tot_e - _num(r[start + cols[start:].index('TOTAL')])) < 2, y
    trade = trade_file(display['CHE'], 'SFOE, physical imports and exports by country', 'Physical flows.', flows)
    write_json(TRADE / 'CHE.json', trade)
    print(f"CHE: trade {trade['years'][0]}-{trade['years'][-1]} (SFOE)")


def united_kingdom(display: dict) -> None:
    # Generation, table 5.1b (TWh), all generating companies
    rows = _sheet(RAW / 'GBR' / 'desnz_ET_5.1_DEC_26.xlsx', 'Annual')
    t5b = next(i for i, r in enumerate(rows) if str(r[0] or '').startswith('Table 5.1b'))
    years = [int(str(c).split()[0]) for c in rows[t5b + 1][2:] if c is not None]
    fuel_map = {'Coal': 'Coal', 'Gas': 'Gas', 'Oil': 'Oil & Other Fossil', 'Other fuels': 'Oil & Other Fossil',
                'Nuclear': 'Nuclear', 'Hydro (natural flow)': 'Hydro', 'Total wind': 'Wind', 'Solar': 'Solar',
                'Bioenergy': 'Bioenergy', 'Shoreline wave / tidal': 'Other Renewables'}
    skip = {'Onshore wind', 'Offshore wind', 'Pumped storage', 'Battery storage'}
    fuels: dict[str, list[float]] = {}
    total_row = None
    for r in rows[t5b + 2:]:
        if r[0] != 'All generating companies':
            continue
        name = str(r[1]).strip()
        vals = [_num(v) * 1000 for v in r[2:2 + len(years)]]
        if name.startswith('Total all'):
            total_row = vals
            break
        if name in skip:
            if name in ('Pumped storage', 'Battery storage'):
                fuels.setdefault('_storage', [0.0] * len(years))
                fuels['_storage'] = [a + b for a, b in zip(fuels['_storage'], vals)]
            continue
        f = fuel_map[name]
        fuels[f] = [a + b for a, b in zip(fuels.get(f, [0.0] * len(years)), vals)]
    storage = fuels.pop('_storage')
    for i, y in enumerate(years):                                   # parts add up to DESNZ's total
        assert abs(sum(v[i] for v in fuels.values()) + storage[i] - total_row[i]) < 1, y
    keep = [i for i, y in enumerate(years) if y >= 2015]
    gen_years = [years[i] for i in keep]

    # Trade, table 5.6 (GWh)
    rows = _sheet(RAW / 'GBR' / 'desnz_ET_5.6_DEC_26.xlsx', 'Annual imports and exports')
    head = next(i for i, r in enumerate(rows) if r[0] == 'Year')
    # 'Imports (France to UK)', then 'Exports (UK to France)'; Ireland has two links (to NI, to Wales)
    links = [(j, re.search(r'\((\w+)', str(c)).group(1)) for j, c in enumerate(rows[head])
             if str(c or '').startswith('Imports')]
    iso = {'France': 'FRA', 'Ireland': 'IRL', 'Netherlands': 'NLD', 'Belgium': 'BEL', 'Norway': 'NOR', 'Denmark': 'DNK'}
    assert sorted({p for _, p in links}) == sorted(iso), links
    flows = {}
    for r in rows[head + 1:]:
        if not isinstance(r[0], (int, float)) or r[0] < 2015:
            continue
        y = int(r[0])
        for j, p in links:
            assert str(rows[head][j + 1]).startswith('Exports')
            prev = flows.get((y, display[iso[p]]), (0.0, 0.0))
            flows[(y, display[iso[p]])] = (prev[0] + _num(r[j]), prev[1] + _num(r[j + 1]))
        assert abs(sum(v[0] for (yy, _), v in flows.items() if yy == y) - _num(r[1])) < 1, y
        assert abs(sum(v[1] for (yy, _), v in flows.items() if yy == y) - _num(r[2])) < 1, y
    trade = trade_file(display['GBR'], 'DESNZ, Energy Trends table 5.6', 'Physical flows at the UK boundary.', flows)
    write_json(TRADE / 'GBR.json', trade)
    net = {y: sum(v[i] for v in trade['imports'].values()) - sum(v[i] for v in trade['exports'].values())
           for i, y in enumerate(trade['years'])}

    path = SUPPLY / 'GBR.json'
    supply = json.loads(path.read_text(encoding='utf-8'))
    order = ['Coal', 'Gas', 'Oil & Other Fossil', 'Nuclear', 'Hydro', 'Solar', 'Wind', 'Bioenergy', 'Other Renewables']
    gen_fuels = {f: [round(fuels[f][i], 1) for i in keep] for f in order if f in fuels}
    demand = [round(sum(v[k] for v in gen_fuels.values()) + net[y], 1) if y in net else None
              for k, y in enumerate(gen_years)]
    supply['generation'] = {
        'source': 'DESNZ, Energy Trends table 5.1 (all generating companies)',
        'unit': 'GWh', 'years': gen_years, 'fuels': gen_fuels,
        'note': 'Pumped-storage and battery output left out. Latest year provisional.',
        'demand': demand,
        'demand_note': 'Generation plus net imports (DESNZ), calendar year.',
    }
    path.write_text(json.dumps(supply, indent=2, ensure_ascii=False, allow_nan=False), encoding='utf-8')
    print(f"GBR: generation {gen_years[0]}-{gen_years[-1]}, trade {trade['years'][0]}-{trade['years'][-1]}, "
          f"net imports 2024 {net[2024]:,.0f} GWh (DESNZ)")


def germany(display: dict) -> None:
    flows, world = {}, {}
    for flow, k in (('1', 0), ('2', 1)):
        d = json.loads((RAW / 'DEU' / f'eurostat_comext_DS045409_DE_27160000_flow{flow}.json').read_text(encoding='utf-8'))
        ids, sizes = d['id'], d['size']
        cats = [sorted(d['dimension'][x]['category']['index'], key=d['dimension'][x]['category']['index'].get) for x in ids]
        for key, v in d['value'].items():
            i, coord = int(key), {}
            for dim, n, c in zip(reversed(ids), reversed(sizes), reversed(cats)):
                coord[dim] = c[i % n]
                i //= n
            if coord['indicators'] != 'SUPPLEMENTARY_QUANTITY' or not v:
                continue
            y = int(coord['time'])
            if coord['partner'] in ('WORLD', 'WORLD_TOTAL'):
                world.setdefault(y, [0.0, 0.0])[k] = v / 1000
                continue
            iso = {'AT': 'AUT', 'BE': 'BEL', 'CH': 'CHE', 'CZ': 'CZE', 'DK': 'DNK', 'FR': 'FRA', 'LU': 'LUX',
                   'NL': 'NLD', 'NO': 'NOR', 'PL': 'POL', 'SE': 'SWE'}.get(coord['partner'])
            if not iso:                       # aggregates (EU, extra-EU...) and non-neighbours
                continue
            prev = list(flows.get((y, display[iso]), (0.0, 0.0)))
            prev[k] += v / 1000                                       # MWh -> GWh
            flows[(y, display[iso])] = tuple(prev)
    for y, (wi, we) in world.items():         # anything not attributed to a neighbour
        gi = wi - sum(v[0] for (yy, _), v in flows.items() if yy == y)
        ge = we - sum(v[1] for (yy, _), v in flows.items() if yy == y)
        assert gi > -1 and ge > -1, (y, gi, ge)
        if gi > 5 or ge > 5:
            flows[(y, 'Other or not specified')] = (max(gi, 0.0), max(ge, 0.0))
    trade = trade_file(display['DEU'], 'Destatis foreign trade statistics, CN 2716 (Eurostat Comext DS-045409)',
                       'Physical flows to 2022, scheduled exchanges from 2023.', flows)
    write_json(TRADE / 'DEU.json', trade)
    print(f"DEU: trade {trade['years'][0]}-{trade['years'][-1]}, partners {list(trade['imports'])}")


def tariffs_che_gbr() -> None:
    from eurostat_tariffs import OUT as TARIFFS, _write
    rates = {}
    with open(RAW / 'CHE' / 'ecb_chf_gbp_usd_eur_annual.csv', encoding='utf-8') as f:
        for r in csv.DictReader(f):
            rates[(r['CURRENCY'], int(r['TIME_PERIOD']))] = float(r['OBS_VALUE'])
    usd = lambda cur, y: rates[('USD', y)] / rates[(cur, y)]          # USD per unit of currency
    elcom = json.loads((RAW / 'CHE' / 'elcom_lindas_median_swiss_2023_2026.json').read_text(encoding='utf-8'))
    med = {}
    for b in elcom['results']['bindings']:
        if b['prod']['value'].endswith('/standard'):
            med[(int(b['period']['value']), b['cat']['value'].rsplit('/', 1)[1])] = float(b['total']['value'])
    t = json.loads(TARIFFS.read_text(encoding='utf-8'))
    y = 2025
    t['countries']['CHE'] = {
        'res': round(med[(y, 'H4')] * 1.081 / 100 * usd('CHF', y), 4),
        'ind': round(med[(y, 'C7')] / 100 * usd('CHF', y), 4),
        'year': y, 'source': 'ElCom median tariffs (H4, C7)',
        'note': 'Households (4,500 kWh a year) with VAT, large business (7,500 MWh) without VAT; 2025 at the ECB rate.',
    }
    t['countries']['GBR'] = {
        'res': round(1069.34 / 3400 * usd('GBP', y), 4),
        'ind': round(25.91 / 100 * usd('GBP', y), 4),
        'year': y, 'source': 'DESNZ Quarterly Energy Prices (tables 2.2.1, 3.4.2)',
        'note': 'Average household bill (3,400 kWh, with VAT), industry 2,000-19,999 MWh without VAT; 2025 at the ECB rate.',
    }
    _write(t, ['CHE', 'GBR'])
    print('Tariffs:', {k: t['countries'][k] for k in ('CHE', 'GBR')})


def _csv_flows(path: Path, display: dict) -> dict[tuple[int, str], tuple[float, float]]:
    flows = {}
    with open(path, encoding='utf-8') as f:
        for r in csv.DictReader(f):
            name = display.get(r['partner'], 'Other or not specified')
            prev = flows.get((int(r['year']), name), (0.0, 0.0))
            flows[(int(r['year']), name)] = (prev[0] + float(r['imports_gwh']), prev[1] + float(r['exports_gwh']))
    return flows


def kosovo(display: dict) -> None:
    """Trade: KOSTT's metered flows by border, from Eurostat (2021, 2023; totals only for
    2015-2020, when Kosovo was inside Serbia's control area) and ERO's annual reports
    (2022, 2024, 2025; ERO's 2023 totals equal Eurostat's exactly). Capacity: ERO's
    installed capacity by plant, 2024-2025 (Ember gives 1,330 MW of coal only, every year).
    Generation comes from Eurostat (eurostat_supply.py)."""
    flows = _csv_flows(RAW / 'KOS' / 'kos_trade.csv', display)
    trade = trade_file(display['KOS'], 'KOSTT metered flows (Eurostat; ERO annual reports)',
                       'By border from 2021, when Kosovo got its own control area.', flows)
    write_json(TRADE / 'KOS.json', trade)
    path = SUPPLY / 'KOS.json'
    supply = json.loads(path.read_text(encoding='utf-8'))
    # Demand: Eurostat generation plus these net imports. Equal to Eurostat's own balance
    # except 2022, where Eurostat's imports are 311 GWh above the sum of the borders that
    # ERO publishes (twice in its 2022 report).
    gen = supply['generation']
    net = {y: sum(v[i] for v in trade['imports'].values()) - sum(v[i] for v in trade['exports'].values())
           for i, y in enumerate(trade['years'])}
    gen['demand'] = [round(sum(v[i] or 0 for v in gen['fuels'].values()) + net[y], 1) if y in net else None
                     for i, y in enumerate(gen['years'])]
    gen['demand_note'] = 'Generation plus net imports (KOSTT), calendar year.'
    with open(RAW / 'KOS' / 'kos_capacity_ero.csv', encoding='utf-8') as f:
        rows = list(csv.DictReader(f))
    fuels = {'Coal': 'coal_mw', 'Hydro': 'hydro_mw', 'Wind': 'wind_mw', 'Solar': 'solar_mw'}
    supply['capacity'] = {'source': 'ERO (Kosovo energy regulator), annual reports', 'unit': 'MW',
                          'years': [int(r['year']) for r in rows],
                          'fuels': {k: [float(r[c]) for r in rows] for k, c in fuels.items()}}
    for r in rows:
        assert abs(sum(float(r[c]) for c in fuels.values()) - float(r['total_mw'])) < 0.5, r
    path.write_text(json.dumps(supply, indent=2, ensure_ascii=False, allow_nan=False), encoding='utf-8')
    print(f"KOS: trade {trade['years'][0]}-{trade['years'][-1]}, capacity {supply['capacity']['years']}")


def albania(display: dict) -> None:
    """Albania's own partner split in Eurostat is unusable (2015-2019 all "not specified",
    2024 all booked to Greece). For 2021-2024 the split comes from its neighbours' reports
    (Greece and Montenegro in Eurostat, Kosovo from KOSTT/ERO, the file above), which add up
    to Albania's own totals within 1 GWh. Runs after
    eurostat_trade.py and kosovo()."""
    from eurostat_trade import COUNTRIES, decode, fetch
    path = TRADE / 'ALB.json'
    alb = json.loads(path.read_text(encoding='utf-8'))
    assert alb['source'].startswith('Eurostat')
    est = {f: decode(fetch(ds, sorted(COUNTRIES.values())))[0] for f, ds in (('imp', 'nrg_ti_eh'), ('exp', 'nrg_te_eh'))}
    kos = _csv_flows(RAW / 'KOS' / 'kos_trade.csv', display)
    for y in range(2021, 2025):
        i = alb['years'].index(y)
        mirror = {   # Albania's imports = the neighbour's exports to Albania, and the other way round
            display['GRC']: (est['exp'][('EL', 'AL', y)], est['imp'][('EL', 'AL', y)]),
            display['MNE']: (est['exp'][('ME', 'AL', y)], est['imp'][('ME', 'AL', y)]),
            display['KOS']: (kos[(y, display['ALB'])][1], kos[(y, display['ALB'])][0]),
        }
        for k, key in ((0, 'imports'), (1, 'exports')):
            total = sum(v[i] for v in alb[key].values())
            assert abs(sum(m[k] for m in mirror.values()) - total) < 3, (y, key, total)
            for p in alb[key]:
                alb[key][p][i] = 0.0
            for p, m in mirror.items():
                alb[key].setdefault(p, [0.0] * len(alb['years']))[i] = round(m[k], 1)
    for key in ('imports', 'exports'):
        alb[key] = dict(sorted(((p, v) for p, v in alb[key].items() if any(v)),
                               key=lambda kv: (kv[0] == 'Other or not specified', -sum(kv[1]))))
    alb['note'] = "As reported by the country's statistics office; 2021-2024 split by neighbours' reports."
    write_json(path, alb)
    print('ALB: 2021-2024 split by partner from neighbours\' reports')


def bosnia(display: dict) -> None:
    """Capacity: DERK (the state regulator), Annex D of its annual reports, 2015-2025.
    Ember leaves out 0.2-0.3 GW of solar and wind in 2024-2025. The 420 MW Capljina
    pumped-storage plant is left out, as for every country."""
    with open(RAW / 'BIH' / 'bih_capacity_derk.csv', encoding='utf-8') as f:
        rows = list(csv.DictReader(f))
    fuels = {'Coal': 'coal_incl_industrial_mw', 'Hydro': 'hydro_excl_pumped_mw', 'Wind': 'wind_mw',
             'Solar': 'solar_mw', 'Bioenergy': 'bioenergy_mw'}
    for r in rows:      # DERK's own total; 2015 is 7 MW below the sum of its parts
        gap = sum(float(r[c]) for c in fuels.values()) + float(r['pumped_storage_capljina_mw']) - float(r['total_incl_pumped_mw'])
        assert abs(gap) < 10, r
        if abs(gap) > 0.5:
            print(f"  BIH {r['year']}: parts exceed DERK's total by {gap:.1f} MW")
    path = SUPPLY / 'BIH.json'
    supply = json.loads(path.read_text(encoding='utf-8'))
    supply['capacity'] = {'source': 'DERK (state electricity regulator), annual reports', 'unit': 'MW',
                          'years': [int(r['year']) for r in rows],
                          'fuels': {k: [round(float(r[c]), 1) for r in rows] for k, c in fuels.items()},
                          'note': 'Capljina pumped storage (420 MW) left out.'}
    path.write_text(json.dumps(supply, indent=2, ensure_ascii=False, allow_nan=False), encoding='utf-8')
    print('BIH: capacity 2015-2025 (DERK)')


def montenegro(display: dict) -> None:
    """2025 added from CGES's metered flows by border; CGES equals Eurostat border by
    border in 2024 (within 0.1 GWh). Runs after eurostat_trade.py."""
    path = TRADE / 'MNE.json'
    mne = json.loads(path.read_text(encoding='utf-8'))
    assert mne['source'].startswith('Eurostat')
    cges = _csv_flows(RAW / 'MNE' / 'mne_trade_cges.csv', display)
    i = mne['years'].index(2024)
    for (y, p), (imp, exp) in cges.items():
        if y == 2024:
            assert abs(mne['imports'].get(p, [0] * 99)[i] - imp) < 0.2 and abs(mne['exports'].get(p, [0] * 99)[i] - exp) < 0.2, p
    if 2025 not in mne['years']:
        mne['years'].append(2025)
        for key in ('imports', 'exports'):
            for p in mne[key]:
                mne[key][p].append(0.0)
    j = mne['years'].index(2025)
    for (y, p), (imp, exp) in cges.items():
        if y == 2025:
            for key, v in (('imports', imp), ('exports', exp)):
                mne[key].setdefault(p, [0.0] * len(mne['years']))[j] = round(v, 1)
    mne['note'] = "As reported by the country's statistics office; 2025 from CGES."
    write_json(path, mne)
    print('MNE: 2025 added from CGES')


def run() -> None:
    display = names()
    moldova(display)
    ukraine(display)
    switzerland(display)
    united_kingdom(display)
    germany(display)
    kosovo(display)
    albania(display)
    bosnia(display)
    montenegro(display)
    tariffs_che_gbr()


if __name__ == '__main__':
    run()
