"""
National sources for the Black Sea countries outside Eurostat's partner tables (data review
lot 2, docs/data-review/LOT2_BLACKSEA.md). Runs after eurostat_supply.py; writes blocks of
public/data/supply/<ISO3>.json and public/data/trade/<ISO3>.json from the cited tables in
data-source/raw/<ISO3>/ (one row per value, each with its source).

  ARM  generation, capacity, demand and trade from ArmStat (Statistical Yearbook, energy
       chapter, editions 2020-2026; one edition per year, the latest that covers it).
       Partners from ArmStat for 2021-2025 and from the energy ministry's balances for
       2018-2019; the rest of each year's total is "Other or not specified". Tariffs: PSRC.
  AZE  generation, capacity, demand from the State Statistical Committee (tables 5.4, 5.3,
       3.1.18); trade totals from its balance, partners from the Ministry of Energy's annual
       reports (2018-2025). Tariffs: Tariff Council.
  GEO  trade by partner from GSE's actual balances (transit counted from origin to
       destination; totals equal Eurostat's), 2025 generation from GSE (Eurostat writes
       2015-2024), installed capacity from GNERC's annual reports (2017-2024).

Demand = generation + imports - exports, from the same national balance, as for every
country. Every table is checked: fuels add up to the balance's generation, partners add up
to its imports and exports.

Usage:
  python tools/pipelines/blacksea_national.py
"""
from __future__ import annotations

import csv
import sys
import json
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / 'data-source' / 'raw'
SUPPLY = ROOT / 'public' / 'data' / 'supply'
TRADE = ROOT / 'public' / 'data' / 'trade'
REGIONS = ROOT / 'public' / 'data' / 'regions.json'
sys.path.insert(0, str(Path(__file__).parent))

FUELS = ['Coal', 'Gas', 'Oil & Other Fossil', 'Nuclear', 'Hydro', 'Solar', 'Wind', 'Bioenergy', 'Other Renewables']
OTHER = 'Other or not specified'
PARTNER_ISO = {'Iran': 'IRN', 'Georgia': 'GEO', 'Armenia': 'ARM', 'Azerbaijan': 'AZE', 'Türkiye': 'TUR',
               'Russia': 'RUS'}


def names() -> dict[str, str]:
    reg = json.loads(REGIONS.read_text(encoding='utf-8'))
    return {c['iso']: c['name'] for r in reg['regions'] for c in r['countries']}


def write_json(path: Path, data: dict) -> None:
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False, allow_nan=False) + '\n', encoding='utf-8')


def _rows(path: Path) -> list[dict]:
    with open(path, encoding='utf-8') as f:
        return list(csv.DictReader(f))


def fuel_block(path: Path, unit_col: str) -> tuple[list[int], dict[str, list]]:
    """Long table (year, fuel, value) -> years and {fuel: [value or None]} in the explorer's order."""
    data: dict[int, dict[str, float]] = defaultdict(dict)
    for r in _rows(path):
        assert r['fuel'] in FUELS, r['fuel']
        data[int(r['year'])][r['fuel']] = float(r[unit_col])
    data = {y: {f: round(v, 1) for f, v in d.items()} for y, d in data.items()}
    years = sorted(data)
    fuels = {f: [data[y].get(f) for y in years] for f in FUELS if any(f in data[y] for y in years)}
    return years, fuels


def balance(path: Path) -> dict[int, dict[str, float]]:
    return {int(r['year']): {k: float(v) for k, v in r.items() if k not in ('year', 'source') and v != ''}
            for r in _rows(path)}


def trade_file(country: str, source: str, note: str, path: Path, bal: dict, display: dict) -> dict:
    """Partners as published; the rest of each year's balance total goes to OTHER."""
    years = sorted(bal)
    flows = {'imports': defaultdict(lambda: [0.0] * len(years)), 'exports': defaultdict(lambda: [0.0] * len(years))}
    for r in _rows(path):
        i = years.index(int(r['year']))
        name = display.get(PARTNER_ISO.get(r['partner']), r['partner'])
        flows['imports'][name][i] += float(r['imports_gwh'])
        flows['exports'][name][i] += float(r['exports_gwh'])
    out = {}
    for key, col in (('imports', 'imports'), ('exports', 'exports')):
        series = flows[key]
        for i, y in enumerate(years):
            rest = round(bal[y][col] - sum(v[i] for v in series.values()), 1)
            # a split that overshoots its total by rounding (under 0.5%) is kept as published
            assert rest >= -max(0.5, 0.005 * bal[y][col]), (country, y, key, rest)
            if rest > 0.5:
                series[OTHER][i] = rest
        out[key] = {p: [round(x, 1) for x in v] for p, v in
                    sorted(series.items(), key=lambda kv: (kv[0] == OTHER, -sum(kv[1]))) if any(v)}
    return {'country': country, 'unit': 'GWh', 'source': source, 'note': note, 'years': years, **out}


def national(iso: str, display: dict, files: dict[str, str], gen: dict, cap: dict, trade: dict) -> None:
    """Generation, demand and capacity from one statistics office's tables, trade by partner
    over the same balance's totals."""
    raw = RAW / iso
    bal = balance(raw / files['balance'])
    years, fuels = fuel_block(raw / files['generation'], 'gwh')
    assert years == sorted(bal), (iso, years, sorted(bal))
    demand = []
    for i, y in enumerate(years):
        total = sum(v[i] or 0 for v in fuels.values())
        assert abs(total - bal[y]['generation']) < 0.6, (iso, y, total, bal[y]['generation'])
        demand.append(round(total + bal[y]['imports'] - bal[y]['exports'], 1))
    cyears, cfuels = fuel_block(raw / files['capacity'], 'mw')

    path = SUPPLY / f'{iso}.json'
    supply = json.loads(path.read_text(encoding='utf-8'))
    supply['generation'] = {'source': gen['source'], 'unit': 'GWh', 'years': years, 'fuels': fuels,
                            'note': gen['note'], 'demand': demand, 'demand_note': gen['demand_note']}
    supply['capacity'] = {'source': cap['source'], 'unit': 'MW', 'years': cyears, 'fuels': cfuels, 'note': cap['note']}
    write_json(path, supply)

    t = trade_file(display[iso], trade['source'], trade['note'], raw / files['trade'], bal, display)
    write_json(TRADE / f'{iso}.json', t)
    print(f"{iso}: generation {years[0]}-{years[-1]} ({sum(v[-1] or 0 for v in fuels.values()):,.0f} GWh in {years[-1]}), "
          f"capacity {cyears[0]}-{cyears[-1]}, trade partners {list(t['exports'])}")


def armenia(display: dict) -> None:
    src = 'ArmStat, Statistical Yearbook of Armenia (energy chapter)'
    national('ARM', display,
             {'balance': 'arm_balance.csv', 'generation': 'arm_generation.csv', 'capacity': 'arm_capacity.csv',
              'trade': 'arm_trade.csv'},
             {'source': src,
              'note': ('Gross generation. Solar and wind not split before 2018. From 2022, solar includes '
                       "the regulator's estimate of rooftop self-use."),
              'demand_note': 'Generation plus net imports (ArmStat), calendar year.'},
             {'source': src, 'note': 'Rooftop solar of self-producers included from 2022.'},
             {'source': 'ArmStat, electricity balance; partners from ArmStat and the energy ministry',
              'note': 'Partners not published for 2015-2017 and 2020.'})


def azerbaijan(display: dict) -> None:
    national('AZE', display,
             {'balance': 'aze_balance_ssc.csv', 'generation': 'aze_generation_ssc.csv',
              'capacity': 'aze_capacity_ssc.csv', 'trade': 'aze_trade_minenergy.csv'},
             {'source': 'State Statistical Committee of Azerbaijan, tables 5.4 and 3.1.18',
              'note': ('Gross generation, Nakhchivan included. Gas: all thermal plants, autoproducers '
                       'included. Bioenergy: waste incineration and biomass.'),
              'demand_note': 'Generation plus net imports (SSC), calendar year.'},
             {'source': 'State Statistical Committee of Azerbaijan, table 5.3', 'note': 'End of year. Gas: all thermal plants.'},
             {'source': 'SSC electricity balance; partners from the Ministry of Energy',
              'note': 'Partners by contract, not published for 2015-2017. Exports to Türkiye cross Georgia.'})


def georgia(display: dict) -> None:
    """Trade by partner from GSE's balances (Eurostat books all of Georgia's trade as "not
    specified"); 2025 generation from GSE's balance, after checking that its 2024 equals
    Eurostat's. Runs after eurostat_supply.py, which writes 2015-2024."""
    raw = RAW / 'GEO'
    years: list[int] = sorted({int(r['year']) for r in _rows(raw / 'geo_trade_gse.csv')})
    imp: dict[str, list[float]] = defaultdict(lambda: [0.0] * len(years))
    exp: dict[str, list[float]] = defaultdict(lambda: [0.0] * len(years))
    own_net = {y: 0.0 for y in years}
    for r in _rows(raw / 'geo_trade_gse.csv'):
        i, y = years.index(int(r['year'])), int(r['year'])
        a, b = float(r['imports_gwh']), float(r['exports_gwh'])
        if r['transit'] == '1':
            # "Azerbaijan > Türkiye (transit)": in from the first country, out to the second
            src, dst = r['partner'].split(' (')[0].split(' > ')
            imp[display.get(PARTNER_ISO[src], src)][i] += a
            exp[display.get(PARTNER_ISO[dst], dst)][i] += b
        else:
            name = display.get(PARTNER_ISO[r['partner']], r['partner'])
            imp[name][i] += a
            exp[name][i] += b
            own_net[y] += a - b

    def tidy(s):
        return {p: [round(x, 1) for x in v] for p, v in sorted(s.items(), key=lambda kv: -sum(kv[1])) if any(v)}

    trade = {'country': display['GEO'], 'unit': 'GWh', 'source': "GSE, electricity balances of Georgia (actual)",
             'note': 'Physical flows. Transit included (Azerbaijan, Russia and Armenia to Türkiye, Russia to Armenia).',
             'years': years, 'imports': tidy(imp), 'exports': tidy(exp)}
    write_json(TRADE / 'GEO.json', trade)

    path = SUPPLY / 'GEO.json'
    supply = json.loads(path.read_text(encoding='utf-8'))
    gen = supply['generation']
    assert gen['source'].startswith('Eurostat'), gen['source']
    gse: dict[int, dict[str, float]] = defaultdict(dict)
    for r in _rows(raw / 'geo_generation_gse.csv'):
        gse[int(r['year'])][r['fuel']] = float(r['gwh'])
    for y in sorted(gse):
        parts = sum(v for f, v in gse[y].items() if f != 'Total')
        assert abs(parts - gse[y]['Total']) < 0.5, (y, parts, gse[y]['Total'])
        if y in gen['years']:
            i = gen['years'].index(y)
            estat = sum(v[i] or 0 for v in gen['fuels'].values())
            assert abs(estat - gse[y]['Total']) <= 0.001 * estat, (y, estat, gse[y]['Total'])
    for y in sorted(gse):
        if y in gen['years']:
            continue
        gen['years'].append(y)
        for f in set(gse[y]) - {'Total'} - set(gen['fuels']):
            gen['fuels'][f] = [0.0] * (len(gen['years']) - 1)     # reported as 0 in earlier years
        for f, v in gen['fuels'].items():
            v.append(round(gse[y].get(f, 0.0), 1))
        gen['demand'].append(round(gse[y]['Total'] + own_net[y], 1))
        gen['fuels'] = {f: gen['fuels'][f] for f in FUELS if f in gen['fuels']}
        gen['source'] = 'Eurostat, gross electricity production by fuel (nrg_bal_peh); 2025 GSE balance'
        gen['note'] = "Gross generation. 2025 from GSE's balance, equal to Eurostat in 2024."
        gen['demand_note'] = 'Generation plus net imports, calendar year. Includes Abkhazia.'

    # Capacity: GNERC's installed capacity (2017-2024, the years it splits by type). Eurostat's
    # net maximum capacity is 290-700 MW lower in hydro, by a gap that changes sign of trend.
    cap: dict[int, dict[str, float]] = defaultdict(dict)
    for r in _rows(raw / 'geo_capacity_gnerc.csv'):
        cap[int(r['year'])][r['fuel']] = float(r['mw'])
    cyears = sorted(cap)
    assert cyears == list(range(cyears[0], cyears[-1] + 1)), cyears
    for y in cyears:
        assert abs(sum(v for f, v in cap[y].items() if f != 'Total') - cap[y]['Total']) < 0.5, (y, cap[y])
    supply['capacity'] = {
        'source': 'GNERC (energy regulator), annual reports', 'unit': 'MW', 'years': cyears,
        'fuels': {f: [cap[y].get(f) for y in cyears] for f in FUELS if any(f in cap[y] for y in cyears)},
        'note': 'Installed, end of year. Gas: all thermal plants. Net-metering micro plants not included.',
    }
    write_json(path, supply)
    print(f"GEO: trade {years[0]}-{years[-1]} (GSE), generation {gen['years'][0]}-{gen['years'][-1]}, "
          f"capacity {cyears[0]}-{cyears[-1]} (GNERC)")


def tariff(table: Path, fx_table: Path, res: list[tuple[str, str, float]], ind: tuple[str, str], unit: float,
           source: str, note: str) -> dict:
    """One tariffs.json entry from a regulator's table (local currency, VAT included) and the
    central bank's annual rate: households with VAT, industry without, as for Eurostat.
    `res` lists (customer, band, kWh): one row for a flat price, several for a block tariff
    (the household's average price over those kWh). `unit`: local currency per table unit
    (1 for dram, 0.01 for qepik)."""
    fx = _rows(fx_table)[0]
    rate = float(next(v for k, v in fx.items() if k.endswith('_per_usd')))
    vat = float(fx['vat_rate'])
    rows = {(r['customer'], r['band']): r for r in _rows(table)}
    for c, b, _ in res:
        assert rows[(c, b)]['vat'] == 'included', (c, b)
    assert rows[ind]['vat'] == 'included', ind
    kwh = sum(k for _, _, k in res)
    r = sum(float(rows[(c, b)]['value']) * k for c, b, k in res) / kwh * unit / rate
    i = float(rows[ind]['value']) / (1 + vat) * unit / rate
    return {'res': round(r, 4), 'ind': round(i, 4), 'year': int(fx['year']), 'source': source, 'note': note}


def tariffs(entries: dict[str, dict]) -> None:
    import eurostat_tariffs
    t = json.loads(eurostat_tariffs.OUT.read_text(encoding='utf-8'))
    t['countries'].update(entries)
    eurostat_tariffs._write(t, list(entries))
    for iso, e in entries.items():
        print(f'{iso} tariff {e["year"]}: {e["res"]} / {e["ind"]} USD/kWh')


def run() -> None:
    display = names()
    armenia(display)
    azerbaijan(display)
    georgia(display)
    tariffs({
        'ARM': tariff(RAW / 'ARM' / 'arm_tariffs_psrc_2025.csv', RAW / 'ARM' / 'arm_fx.csv',
                      [('Household, 0.38 kV, 201-400 kWh/month', 'day', 1)],
                      ('110 kV (large industrial / high voltage)', 'day'), 1,
                      'PSRC, tariffs decision 478-N as amended',
                      'Households 201-400 kWh a month and 110 kV customers, day rates; households with VAT, '
                      'industry without; 2025 at the central bank rate.'),
        'AZE': tariff(RAW / 'AZE' / 'aze_tariffs_2025.csv', RAW / 'AZE' / 'aze_fx.csv',
                      [('household', 'monthly use 0-200 kWh (first 200 kWh)', 200),
                       ('household', 'monthly use 200-300 kWh (part above 200)', 100)],
                      ('non-household: industry and agriculture', 'all'), 0.01,
                      'Tariff Council (Azerbaijan), decision No 19 of 29 December 2024',
                      'Households at 300 kWh a month (block tariff), with VAT; industry and agriculture '
                      'without VAT; 2025 at the central bank rate.'),
    })


if __name__ == '__main__':
    run()
