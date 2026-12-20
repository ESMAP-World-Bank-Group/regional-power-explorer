"""
National sources for South Asia (data review lot 3, docs/data-review/LOT3_SOUTHASIA.md). Runs
after reconcile_supply.py; writes blocks of public/data/supply/<ISO3>.json and
public/data/trade/<ISO3>.json from the cited tables in data-source/raw/<ISO3>/.

Fiscal years (decision 2 of the review): a series is converted to calendar years only when
monthly figures exist for every part of it; otherwise it stays by fiscal year, labelled
("2024-25", `basis: 'fiscal'`, `years` = the year each fiscal year starts), and is never
mixed with calendar years or added to other countries' calendar years.

  PAK  Ember kept (calendar years; NEPRA's monthly data match it within 1% except solar,
       where Ember adds its own estimate of rooftop and off-grid solar). Beside it: NEPRA's
       national generation plus imports as grid demand, NTDC's recorded peak and NEPRA's
       imports from Iran, by fiscal year (July to June). Tariffs: NEPRA uniform tariff.
  BGD  BPDB generation and capacity by fiscal year (Ember's years are BPDB's fiscal years
       relabelled, its gas adds an estimate of captive plants, its 2024-2025 imports miss
       the Godda plant). Imports by calendar year from PGCB's monthly reports. Tariffs: the
       government order of February 2024.
  LKA  CEB gross generation 2015-2024 and capacity 2015-2025 (rooftop solar on CEB's network
       included). Tariffs: PUCSL, three periods in 2025.
  MDV  URA's national study, 2018-2022 (resorts included; Ember leaves them out).
  AFG  NSIA statistical yearbooks: fiscal years 1394-1400, which NSIA equates with calendar
       years 2015-2021; imports by partner to 2020, total in 2021. Capacity stays Ember.
  NPL  NEA annual reports by Nepali fiscal year (mid-July to mid-July): generation, trade,
       capacity, peak (Load Dispatch Centre). Ember's years were NEA's fiscal years relabelled.
  BTN  NSB statistical yearbooks, calendar years: generation, exports to and imports from India
       (Ember stopped subtracting exports from 2021). Capacity stays Ember (equal within 0.5%).

Peaks for BGD, LKA and BTN are written by europe_peaks.py (data-source/raw/<ISO3>/<iso3>_peak.csv).

Usage:
  python tools/pipelines/southasia_national.py
"""
from __future__ import annotations

import csv
import json
import re
import sys
from collections import defaultdict
from datetime import date
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / 'data-source' / 'raw'
SUPPLY = ROOT / 'public' / 'data' / 'supply'
TRADE = ROOT / 'public' / 'data' / 'trade'
REGIONS = ROOT / 'public' / 'data' / 'regions.json'
sys.path.insert(0, str(Path(__file__).parent))

FUELS = ['Coal', 'Gas', 'Oil & Other Fossil', 'Nuclear', 'Hydro', 'Solar', 'Wind', 'Bioenergy', 'Other Renewables']
OTHER = 'Other or not specified'


def names() -> dict[str, str]:
    reg = json.loads(REGIONS.read_text(encoding='utf-8'))
    return {c['iso']: c['name'] for r in reg['regions'] for c in r['countries']}


def rows(path: Path) -> list[dict]:
    with open(path, encoding='utf-8') as f:
        return list(csv.DictReader(f))


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding='utf-8'))


def write_json(path: Path, data: dict) -> None:
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False, allow_nan=False) + '\n', encoding='utf-8')


def fy_label(start: int) -> str:
    return f'{start}-{str(start + 1)[2:]}'


def rnd(v: float, n: int = 1) -> float:
    """Round half up on the decimal value (6,958.65 -> 6,958.7; plain round() gives 6,958.6)."""
    return float(Decimal(str(round(v, 6))).quantize(Decimal(1).scaleb(-n), rounding=ROUND_HALF_UP))


def raw_total(data: dict[int, dict[str, float]], y: int) -> float:
    """Sum of a year's fuels before rounding (demand is built from this, not from rounded fuels)."""
    return sum(v for f, v in data[y].items() if f in FUELS)


def long_table(path: Path, key: str, value: str) -> dict[int, dict[str, float]]:
    """{year or fiscal start year: {fuel: value}} from a long table."""
    out: dict[int, dict[str, float]] = defaultdict(dict)
    for r in rows(path):
        out[int(r[key])][r['fuel']] = float(r[value])
    return out


def block(data: dict[int, dict[str, float]], fiscal: bool, extra: tuple[str, ...] = (),
          gaps: bool = False) -> dict:
    """years, fuels in the explorer's order (None where a fuel is not given), fiscal labels.
    `gaps`: a fiscal series may skip a year its publisher did not report (labels show it)."""
    years = sorted(data)
    assert gaps or years == list(range(years[0], years[-1] + 1)), years
    for y in years:
        assert set(data[y]) <= set(FUELS) | set(extra), (y, set(data[y]) - set(FUELS))
    fuels = {f: [None if data[y].get(f) is None else rnd(data[y][f]) for y in years]
             for f in FUELS if any(f in data[y] for y in years)}
    out = {'years': years, 'fuels': fuels}
    if fiscal:
        out = {'basis': 'fiscal', 'period_labels': [fy_label(y) for y in years], **out}
    return out


def total(b: dict, i: int) -> float:
    return sum(v[i] or 0 for v in b['fuels'].values())


# ── tariffs ──────────────────────────────────────────────────────────────────

def rate(table: list[dict], customer: str, band: str, period: str) -> float:
    """The one row whose customer, band and period start with the given texts."""
    hit = [r for r in table if r['customer'].startswith(customer) and r['band'].startswith(band)
           and r['period'].startswith(period)]
    assert len(hit) == 1, (customer, band, period, len(hit))
    return float(hit[0]['value'])


def days(a: str, b: str) -> int:
    return (date.fromisoformat(b) - date.fromisoformat(a)).days + 1


def tariff_entries() -> dict[str, dict]:
    out = {}
    # Pakistan: three tariffs in 2025 (January, April with the Rs 1.71 relief of SRO 590, July),
    # weighted by days; households with 18% sales tax, industry without.
    t, fx = rows(RAW / 'PAK' / 'pak_tariffs_2025.csv'), rows(RAW / 'PAK' / 'pak_fx.csv')[0]
    usd, tax = float(fx['per_usd']), float(fx['tax_rate'])
    pk = [('2025-01-01', '2025-03-31'), ('2025-04-01', '2025-06-30'), ('2025-07-01', '2025-12-31')]
    res = sum(rate(t, 'Residential, DISCOs uniform tariff, unprotected', '201-300 kWh/month', a) * days(a, b) for a, b in pk) / 365
    ind = sum(rate(t, 'Industrial B2(a)', 'Flat (non time of use)', a) * days(a, b) for a, b in pk) / 365
    out['PAK'] = {'res': round(res * (1 + tax) / usd, 4), 'ind': round(ind / usd, 4), 'year': 2025,
                  'source': 'NEPRA, uniform tariff (DISCOs)',
                  'note': ('Households 201-300 kWh a month (unprotected) with sales tax, industry B2(a) without; '
                           'three tariffs weighted by days; fixed charges and surcharges left out; 2025 at the central bank rate.')}
    # Bangladesh: one tariff all year (order of February 2024); households with 5% VAT.
    t, fx = rows(RAW / 'BGD' / 'bgd_tariffs_2025.csv'), rows(RAW / 'BGD' / 'bgd_fx.csv')[0]
    usd, tax = float(fx['per_usd']), float(fx['tax_rate'])
    res = rate(t, 'Residential LT-A', 'step 3: 201-300 kWh', '2025')
    ind = rate(t, 'Industrial MT-3', 'flat rate', '2025')
    out['BGD'] = {'res': round(res * (1 + tax) / usd, 4), 'ind': round(ind / usd, 4), 'year': 2025,
                  'source': 'Power Division (Bangladesh), S.R.O. 43-Law/2024',
                  'note': ('Households 201-300 kWh a month with VAT, industry MT-3 (11 kV) without; demand charges '
                           'left out; 2025 at the central bank rate.')}
    # Sri Lanka: a household using 300 kWh a month (blocks and the fixed charge of the top block),
    # each 2025 tariff weighted by its days in force; industry I-2, day rate.
    t, fx = rows(RAW / 'LKA' / 'lka_tariffs_2025.csv'), rows(RAW / 'LKA' / 'lka_fx.csv')[0]
    usd = float(fx['per_usd'])
    periods = [('2025-01-01', '2025-01-17'), ('2025-01-18', '2025-06-11'), ('2025-06-12', '2025-12-31')]
    blocks = [('Block 1: 0-60', 60), ('Block 2: 61-90', 30), ('Block 3: 91-120', 30), ('Block 4: 121-180', 60),
              ('Block 5: above 180', 120)]
    res_w = ind_w = 0.0
    for a, b in periods:
        bill = sum(kwh * rate(t, 'Domestic, monthly use above 60 kWh', f'{blk} kWh, energy charge', a)
                   for blk, kwh in blocks)
        bill += rate(t, 'Domestic, monthly use above 60 kWh', 'Block 5: above 180 kWh, fixed charge', a)
        res_w += bill / 300 * days(a, b)
        ind_w += rate(t, 'Industrial I-2', 'Day 05:30-18:30, energy charge', a) * days(a, b)
    sscl = 0.025   # Social Security Contribution Levy on electricity bills (SSCL Act No. 25 of 2022)
    out['LKA'] = {'res': round(res_w / 365 * (1 + sscl) / usd, 4), 'ind': round(ind_w / 365 / usd, 4), 'year': 2025,
                  'source': 'PUCSL, tariff decisions of January and June 2025',
                  'note': ('Households at 300 kWh a month (blocks and fixed charge) with the 2.5% SSCL levy, industry '
                           'I-2 day rate without; no VAT; weighted by days in force; 2025 at the central bank rate.')}
    # Maldives: households, 201-300 kWh band, old rate to 31 May and new one from 1 June;
    # no industrial category.
    t, fx = rows(RAW / 'MDV' / 'mdv_tariffs_2025.csv'), rows(RAW / 'MDV' / 'mdv_fx.csv')[0]
    usd = float(fx['per_usd'])
    old = rate(t, 'Domestic (household)', '201-300 kWh/month', '2025-01-01')
    new = rate(t, 'Domestic (household)', '201-300 kWh/month', 'from 2025-06-01')
    res = (old * days('2025-01-01', '2025-05-31') + new * days('2025-06-01', '2025-12-31')) / 365
    out['MDV'] = {'res': round(res / usd, 4), 'ind': None, 'year': 2025,
                  'source': 'URA, electricity tariffs (STELCO and FENAKA)',
                  'note': ('Households 201-300 kWh a month, rate cut on 1 June weighted by days; fuel surcharge or '
                           'discount left out; GST exempt; no industrial tariff; 2025 at the central bank rate.')}
    # Nepal: one tariff all year (ERC order 2078), blocks charged on successive slices of use
    # (ERC order; NEA's billing method); a 15 A household using 300 kWh a month; industry at
    # 132 kV; no VAT in 2025.
    t, fx = rows(RAW / 'NPL' / 'npl_tariffs_2025.csv'), rows(RAW / 'NPL' / 'npl_fx.csv')[0]
    usd = float(fx['per_usd'])
    slices = [('0-20', 20), ('21-30', 10), ('31-50', 20), ('51-100', 50), ('101-250', 150), ('above 250', 50)]
    res = sum(kwh * rate(t, 'Residential, single phase 230 V, 15 A', f'{b} kWh/month, energy charge', '2025')
              for b, kwh in slices) / 300
    ind = rate(t, 'Industrial, high voltage 132 kV', 'energy charge (non-ToD tariff)', '2025')
    out['NPL'] = {'res': round(res / usd, 4), 'ind': round(ind / usd, 4), 'year': 2025,
                  'source': 'ERC (Nepal), tariff order 2078',
                  'note': ('Households (15 A) at 300 kWh a month (blocks), industry at 132 kV; demand and minimum '
                           'charges left out; no VAT in 2025; 2025 at the IMF rate.')}
    # Bhutan: a household using 300 kWh a month (block I at 1.28, block II at 2.66 Nu/kWh);
    # high-voltage industry energy charge, 1.90 to June and 1.60 from July, by days.
    t, fx = rows(RAW / 'BTN' / 'btn_tariffs_2025.csv'), rows(RAW / 'BTN' / 'btn_fx.csv')[0]
    usd = float(fx['per_usd'])
    b1 = rate(t, 'Residential and other LV customers, others', 'Block I, 0-100 kWh', '2025')
    b2 = rate(t, 'Residential and other LV customers, all', 'Block II, above 100 kWh', '2025')
    h1 = rate(t, 'HV industry', 'energy charge', '1 January')
    h2 = rate(t, 'HV industry', 'energy charge', '1 July')
    ind = (h1 * days('2025-01-01', '2025-06-30') + h2 * days('2025-07-01', '2025-12-31')) / 365
    out['BTN'] = {'res': round((100 * b1 + 200 * b2) / 300 / usd, 4), 'ind': round(ind / usd, 4), 'year': 2025,
                  'source': 'ERA (Bhutan), tariff orders',
                  'note': ('Urban households at 300 kWh a month (two blocks), high-voltage industry energy charge by '
                           'days in force; demand charges left out; no tax in 2025; 2025 at the central bank rate.')}
    return out


def write_tariffs(entries: dict[str, dict], drop: list[str]) -> None:
    import eurostat_tariffs
    path = eurostat_tariffs.OUT
    text = path.read_text(encoding='utf-8')
    for iso in drop:   # unsourced entries: "No source, no figure"
        text = re.sub(rf'\n\s*"{iso}": \{{[^\n]*\}},?(?=\n)', '', text)
        text = re.sub(r',(\s*\n\s*\})', r'\1', text)
    json.loads(text)
    path.write_text(text, encoding='utf-8')
    t = json.loads(text)
    t['countries'].update({k: {kk: vv for kk, vv in v.items() if vv is not None} for k, v in entries.items()})
    eurostat_tariffs._write(t, list(entries))
    for iso, e in entries.items():
        print(f"{iso} tariff {e['year']}: {e['res']} / {e['ind']} USD/kWh")


# ── countries ────────────────────────────────────────────────────────────────

def pakistan(display: dict) -> None:
    raw = RAW / 'PAK'
    path = SUPPLY / 'PAK.json'
    supply = load(path)
    gd = rows(raw / 'pak_grid_demand_nepra.csv')
    years = [int(r['start_year']) for r in gd]
    supply['grid_demand'] = {
        'source': 'NEPRA, State of Industry Reports',
        'note': ('Fiscal year (July to June). Whole country incl. K-Electric, plus imports from Iran; '
                 'captive plants and rooftop solar used on site not included. 2024-25 leaves out 1.4 TWh of '
                 'net-metered exports counted in 2023-24.'),
        'basis': 'fiscal', 'unit': 'GWh', 'years': years, 'period_labels': [fy_label(y) for y in years],
        'values': [rnd(float(r['generation_gwh']) + float(r['imports_gwh'])) for r in gd],
    }
    pk = rows(raw / 'pak_peak_ntdc.csv')
    py = [int(r['start_year']) for r in pk]
    supply['peak'] = {
        'source': 'NTDC, Power System Statistics; NEPRA from 2022-23', 'unit': 'MW', 'basis': 'fiscal',
        'note': "Recorded maximum demand of the national grid, supply to K-Electric included, not K-Electric's own plants. Fiscal year.",
        'years': py, 'period_labels': [fy_label(y) for y in py], 'values': [float(r['mw']) for r in pk],
    }
    gen = supply.get('generation') or {}
    caveat = "Solar includes Ember's estimate of rooftop and off-grid solar."
    if gen.get('source', '').startswith('Ember') and caveat not in gen.get('note', ''):
        gen['note'] = f"{gen.get('note', '')} {caveat}".strip()
    write_json(path, supply)

    tr = rows(raw / 'pak_trade_iran.csv')
    ty = [int(r['start_year']) for r in tr]
    write_json(TRADE / 'PAK.json', {
        'country': display['PAK'], 'unit': 'GWh', 'source': 'NEPRA, State of Industry Reports',
        'note': 'Fiscal year (July to June). Imports from Iran for Makran and Balochistan; no exports.',
        'year_basis': 'fiscal', 'years': ty, 'period_labels': [fy_label(y) for y in ty],
        'imports': {display.get('IRN', 'Iran'): [rnd(float(r['imports_gwh'])) for r in tr]}, 'exports': {},
    })
    print(f"PAK: grid demand and peak {fy_label(years[0])} to {fy_label(years[-1])}, trade with Iran (NEPRA)")


def bangladesh(display: dict) -> None:
    raw = RAW / 'BGD'
    g = long_table(raw / 'bgd_generation_bpdb.csv', 'start_year', 'gwh')
    gen = block(g, fiscal=True, extra=('Import', 'Total incl. import'))
    demand = []
    for i, y in enumerate(gen['years']):
        assert abs(total(gen, i) + g[y]['Import'] - g[y]['Total incl. import']) <= 2, (y, total(gen, i), g[y])
        demand.append(rnd(g[y]['Total incl. import']))
    c = long_table(raw / 'bgd_capacity_bpdb.csv', 'start_year', 'mw')
    cap = block(c, fiscal=True, extra=('Import contracts', 'Total incl. import contracts'))
    for i, y in enumerate(cap['years']):
        gap = c[y]['Total incl. import contracts'] - c[y]['Import contracts'] - total(cap, i)
        if abs(gap) > 1:
            print(f'  BGD capacity {fy_label(y)}: fuels {total(cap, i):,.0f} MW, printed total {gap:+,.0f} MW apart')
    path = SUPPLY / 'BGD.json'
    supply = load(path)
    supply['generation'] = {
        'source': 'BPDB, annual reports', 'unit': 'GWh', **gen,
        'note': ('Fiscal year (July to June). Grid only: captive and off-grid plants are not published. '
                 'Solar includes wind until 2022-23.'),
        'demand': demand, 'demand_note': 'Grid generation plus imports, fiscal year.',
    }
    supply['capacity'] = {'source': 'BPDB, annual reports', 'unit': 'MW', **cap,
                          'note': 'Grid plants on 30 June. Solar includes wind from 2023-24. Captive and off-grid not split by fuel.'}
    write_json(path, supply)

    tr = rows(raw / 'bgd_trade_pgcb.csv')
    ty = [int(r['year']) for r in tr]
    assert ty == list(range(ty[0], ty[-1] + 1)), ty
    write_json(TRADE / 'BGD.json', {
        'country': display['BGD'], 'unit': 'GWh', 'source': 'PGCB, monthly reports (all import routes)',
        'note': ("Physical imports from India, including the Godda plant and, from late 2024, Nepal's sales "
                 'through India. Calendar year.'),
        'years': ty, 'imports': {display['IND']: [rnd(float(r['imports_gwh'])) for r in tr]}, 'exports': {},
    })
    print(f"BGD: generation {gen['period_labels'][0]} to {gen['period_labels'][-1]} (BPDB), imports {ty[0]}-{ty[-1]} (PGCB)")


def sri_lanka() -> None:
    raw = RAW / 'LKA'
    g = long_table(raw / 'lka_generation_ceb.csv', 'year', 'gwh')
    gen = block(g, fiscal=False, extra=('Total',))
    for i, y in enumerate(gen['years']):
        assert abs(total(gen, i) - g[y]['Total']) <= 1, (y, total(gen, i), g[y]['Total'])
    cap = block(long_table(raw / 'lka_capacity_ceb.csv', 'year', 'mw'), fiscal=False)
    path = SUPPLY / 'LKA.json'
    supply = load(path)
    supply['generation'] = {
        'source': 'CEB, Sales and Generation Data Books', 'unit': 'GWh', **gen,
        'note': "Gross generation. Rooftop solar from 2018, only what is fed into CEB's network.",
        'demand': [rnd(raw_total(g, y)) for y in gen['years']],
        'demand_note': 'Generation (no interconnection), calendar year.',
    }
    supply['capacity'] = {'source': 'CEB, Statistical Digests', 'unit': 'MW', **cap,
                          'note': "Solar includes rooftop systems on CEB's network (1,935 MW in 2025); 2015 includes bioenergy."}
    write_json(path, supply)
    print(f"LKA: generation {gen['years'][0]}-{gen['years'][-1]}, capacity {cap['years'][0]}-{cap['years'][-1]} (CEB)")


def maldives() -> None:
    raw = RAW / 'MDV'
    g = long_table(raw / 'mdv_generation_ura.csv', 'year', 'gwh')
    gen = block(g, fiscal=False)
    cap = block(long_table(raw / 'mdv_capacity_ura.csv', 'year', 'mw'), fiscal=False)
    path = SUPPLY / 'MDV.json'
    supply = load(path)
    supply['generation'] = {
        'source': 'URA, Energy Supply and Demand Study 2018-2022', 'unit': 'GWh', **gen,
        'note': 'All inhabited islands and resorts; industrial islands not covered.',
        'demand': [rnd(raw_total(g, y)) for y in gen['years']],
        'demand_note': 'Generation (no interconnection), calendar year.',
    }
    supply['capacity'] = {'source': 'URA, Energy Supply and Demand Study 2018-2022', 'unit': 'MW', **cap,
                          'note': "Utilities only (STELCO, FENAKA); resorts' own plants not included."}
    write_json(path, supply)
    print(f"MDV: generation and capacity {gen['years'][0]}-{gen['years'][-1]} (URA)")


def afghanistan(display: dict) -> None:
    raw = RAW / 'AFG'
    g = long_table(raw / 'afg_generation_nsia.csv', 'year', 'gwh')
    gen = block(g, fiscal=False, extra=('Total',))
    for i, y in enumerate(gen['years']):
        assert abs(total(gen, i) - g[y]['Total']) <= 0.2, (y, total(gen, i), g[y]['Total'])
    tr = rows(raw / 'afg_trade_nsia.csv')
    years = gen['years']
    tot = {int(r['year']): float(r['imports_gwh']) for r in tr if r['partner'] == 'TOTAL'}
    assert sorted(tot) == years, (sorted(tot), years)
    split = {int(r['year']) for r in tr if r['partner'] != 'TOTAL'}   # years with partners published
    imp: dict[str, list] = defaultdict(lambda: [0.0 if y in split else None for y in years])
    for r in tr:
        if r['partner'] != 'TOTAL':
            imp[display.get({'Iran': 'IRN', 'Tajikistan': 'TJK', 'Uzbekistan': 'UZB', 'Turkmenistan': 'TKM'}[r['partner']],
                            r['partner'])][years.index(int(r['year']))] += float(r['imports_gwh'])
    for i, y in enumerate(years):
        rest = rnd(tot[y] - sum(v[i] or 0 for v in imp.values()))
        assert rest >= -0.5, (y, rest)
        if rest > 0.5:
            imp[OTHER][i] = rest
    imports = {p: [None if x is None else rnd(x) for x in v]
               for p, v in sorted(imp.items(), key=lambda kv: (kv[0] == OTHER, -sum(x or 0 for x in kv[1])))}
    write_json(TRADE / 'AFG.json', {
        'country': display['AFG'], 'unit': 'GWh', 'source': 'NSIA, statistical yearbooks',
        'note': 'Afghan years 1394-1400, December to December. Partners not published for 2021.',
        'years': years, 'imports': imports, 'exports': {},
    })
    path = SUPPLY / 'AFG.json'
    supply = load(path)
    supply['generation'] = {
        'source': 'NSIA, statistical yearbooks', 'unit': 'GWh', **gen,
        'note': ('Afghan years 1394-1400 (December to December, NSIA equates them with 2015-2021). Gas: the Mazar '
                 'and Bayat plants. NSIA later restated 2021 at 1,061 GWh, basis not stated.'),
        'demand': [rnd(raw_total(g, y) + tot[y]) for y in years],
        'demand_note': 'Generation plus imports (NSIA).',
    }
    write_json(path, supply)
    print(f"AFG: generation and imports {years[0]}-{years[-1]} (NSIA)")


def nepal(display: dict) -> None:
    raw = RAW / 'NPL'
    g = long_table(raw / 'npl_generation_nea.csv', 'start_year', 'gwh')
    gen = block(g, fiscal=True, extra=('Total',))
    for i, y in enumerate(gen['years']):
        assert abs(total(gen, i) - g[y]['Total']) <= 0.5, (y, total(gen, i), g[y]['Total'])
    tr = rows(raw / 'npl_trade_nea.csv')
    imp, exp = defaultdict(float), defaultdict(float)
    for r in tr:   # physical flows all cross the Indian border, sales to Bangladesh included
        imp[int(r['start_year'])] += float(r['imports_gwh'] or 0)
        exp[int(r['start_year'])] += float(r['exports_gwh'] or 0)
    years = gen['years']
    assert sorted(imp) == years, (sorted(imp), years)
    c = long_table(raw / 'npl_capacity_nea.csv', 'start_year', 'mw')
    cap = block(c, fiscal=True, extra=('Total',), gaps=True)
    for i, y in enumerate(cap['years']):
        assert abs(total(cap, i) - c[y]['Total']) <= 0.5, (y, total(cap, i), c[y]['Total'])
    path = SUPPLY / 'NPL.json'
    supply = load(path)
    supply['generation'] = {
        'source': 'NEA, annual reports', 'unit': 'GWh', **gen,
        'note': ("Fiscal year (mid-July to mid-July). Hydro includes private solar plants (not published apart). "
                 '2025-26 provisional.'),
        'demand': [rnd(raw_total(g, y) + imp[y] - exp[y]) for y in years],
        'demand_note': 'Generation plus net imports (NEA), fiscal year.',
    }
    supply['capacity'] = {'source': 'NEA, annual reports', 'unit': 'MW', **cap,
                          'note': ('End of fiscal year; 2015-16 and 2024-25 missing (reports not found). Hydro includes private '
                                   'solar until 2020-21 and bagasse until 2021-22.')}
    pk = rows(raw / 'npl_peak_nea.csv')
    py = [int(r['start_year']) for r in pk]
    supply['peak'] = {
        'source': 'NEA, Load Dispatch Centre', 'unit': 'MW', 'basis': 'fiscal',
        'note': 'National demand, exports excluded, since load shedding ended in 2018. Fiscal year; 2025-26 provisional.',
        'years': py, 'period_labels': [fy_label(y) for y in py], 'values': [float(r['mw']) for r in pk],
        'dates': [r['when_local'] for r in pk],
    }
    write_json(path, supply)
    write_json(TRADE / 'NPL.json', {
        'country': display['NPL'], 'unit': 'GWh', 'source': 'NEA, annual reports',
        'note': ('Fiscal year (mid-July to mid-July); 2025-26 provisional. Exports include sales to Bangladesh '
                 'through India from 2024-25.'),
        'year_basis': 'fiscal', 'years': years, 'period_labels': [fy_label(y) for y in years],
        'imports': {display['IND']: [rnd(imp[y]) for y in years]},
        'exports': {display['IND']: [rnd(exp[y]) for y in years]},
    })
    print(f"NPL: generation and trade {gen['period_labels'][0]} to {gen['period_labels'][-1]} (NEA)")


def bhutan(display: dict) -> None:
    raw = RAW / 'BTN'
    g = long_table(raw / 'btn_generation_nsb.csv', 'year', 'gwh')
    gen = block(g, fiscal=False, extra=('Total',))
    for i, y in enumerate(gen['years']):
        assert abs(total(gen, i) - g[y]['Total']) <= 1.5, (y, total(gen, i), g[y]['Total'])
    tr = {int(r['year']): r for r in rows(raw / 'btn_trade_nsb.csv')}
    years = gen['years']
    assert sorted(tr) == years, (sorted(tr), years)
    path = SUPPLY / 'BTN.json'
    supply = load(path)
    supply['generation'] = {
        'source': 'NSB, Statistical Yearbooks of Bhutan', 'unit': 'GWh', **gen,
        'note': 'Generation of all plants, calendar year.',
        'demand': [rnd(raw_total(g, y) + float(tr[y]['imports_gwh']) - float(tr[y]['exports_gwh'])) for y in years],
        'demand_note': 'Generation plus imports minus exports to India (NSB), calendar year.',
    }
    write_json(path, supply)
    write_json(TRADE / 'BTN.json', {
        'country': display['BTN'], 'unit': 'GWh', 'source': 'NSB, Statistical Yearbooks of Bhutan',
        'note': 'Calendar year.', 'years': years,
        'imports': {display['IND']: [rnd(float(tr[y]['imports_gwh'])) for y in years]},
        'exports': {display['IND']: [rnd(float(tr[y]['exports_gwh'])) for y in years]},
    })
    print(f"BTN: generation and trade {years[0]}-{years[-1]} (NSB)")


def run() -> None:
    display = names()
    pakistan(display)
    bangladesh(display)
    sri_lanka()
    maldives()
    afghanistan(display)
    nepal(display)
    bhutan(display)
    write_tariffs(tariff_entries(), drop=['AFG'])


if __name__ == '__main__':
    run()
