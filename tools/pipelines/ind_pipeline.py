"""
India: national figures added beside Ember's annual series.

Ember stays the source of India's annual generation, capacity and demand: it
covers captive (industrial) plants, like the explorer's definition, and its
totals agree with CEA's utilities-plus-captive figures within 0.5% (December
2026 review, docs/data-review/). This pipeline adds what Ember does not have,
from data-source/raw/IND/ (sources in data-source/sources/IND.yaml):

  cea_peak_monthly.csv         CEA Power Supply Position (Peak), all-India peak
                               demand and peak met by month, 2019 onwards
  cea_psp_energy_fy.csv        CEA Power Supply Position (Energy), all-India energy
                               requirement and supplied by fiscal year
  cerc_cross_border_net_fy.csv CERC, Short-term Power Market report 2024-25, Table-35:
                               net flow with each neighbour by fiscal year

Outputs:
  public/data/supply/IND.json  top-level "peak" and "grid_demand" (the Ember
                               blocks are not touched; reconcile_supply.py
                               replaces only those, so these keys survive it)
  public/data/trade/IND.json   fiscal-year file ("year_basis": "fiscal")

Fiscal years (April to March) are never put on calendar years: "years" holds
the first calendar year of each fiscal year and "period_labels" its name.
"""
import calendar
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / 'data-source' / 'raw' / 'IND'
OUT_SUPPLY = ROOT / 'public' / 'data' / 'supply' / 'IND.json'
OUT_TRADE = ROOT / 'public' / 'data' / 'trade' / 'IND.json'


def _rows(name):
    with open(RAW / name, encoding='utf-8') as f:
        return list(csv.DictReader(f))


def build_peak():
    """Highest monthly peak met of each calendar year, with its month."""
    by_year = {}
    for r in _rows('cea_peak_monthly.csv'):
        y = int(r['month'][:4])
        by_year.setdefault(y, []).append((int(r['peak_met_mw']), r['month']))
    years = sorted(by_year)
    values, dates = [], []
    for y in years:
        mw, month = max(by_year[y])
        values.append(mw)
        dates.append(month)
    last_months = len(by_year[years[-1]])
    note = ('Highest monthly peak demand met in the calendar year, all-India (excluding supply to '
            'Bangladesh), from the state utilities\' returns compiled by CEA.')
    if last_months < 12:
        last = max(m for _, m in by_year[years[-1]])
        note += f' {years[-1]}: January to {calendar.month_name[int(last[5:])]} only.'
    return {
        'source': 'CEA, Power Supply Position (peak), monthly reports',
        'note': note,
        'unit': 'MW',
        'years': years,
        'values': values,
        'dates': dates,
    }


def build_grid_demand():
    rows = _rows('cea_psp_energy_fy.csv')
    return {
        'source': 'CEA, Power Supply Position (energy), March reports',
        'note': ('Energy requirement of the grid as reported by state utilities, fiscal year April to March. '
                 'It leaves out captive plants\' own use and exports to Bangladesh, so it is lower than the '
                 'annual demand above (generation plus net imports, calendar year).'),
        'basis': 'fiscal',
        'unit': 'GWh',
        'years': [int(r['fy'][:4]) for r in rows],
        'period_labels': [r['fy'] for r in rows],
        'values': [int(r['energy_requirement_mu']) for r in rows],
    }


def build_trade():
    rows = _rows('cerc_cross_border_net_fy.csv')
    partners = {'bhutan': 'Bhutan', 'nepal': 'Nepal', 'bangladesh': 'Bangladesh', 'myanmar': 'Myanmar'}
    for r in rows:
        total = sum(float(r[k]) for k in partners)
        if abs(total - float(r['india_net'])) > 0.02:
            raise ValueError(f'{r["fy"]}: partners sum {total:.2f} != India net {r["india_net"]}')
    imports, exports = {}, {}
    for key, name in partners.items():
        net = [float(r[key]) for r in rows]
        if any(v > 0 for v in net):
            imports[name] = [round(v, 1) if v > 0 else 0.0 for v in net]
        if any(v < 0 for v in net):
            exports[name] = [round(-v, 1) if v < 0 else 0.0 for v in net]
    return {
        'country': 'India',
        'unit': 'GWh',
        'source': 'CERC, Report on Short-term Power Market in India 2024-25, Table-35 (from Grid-India monthly reports)',
        'note': ('Net flow with each neighbour per fiscal year (April to March): a neighbour shows as an import or '
                 'an export by the sign of the year\'s balance. Gross flows by neighbour are published only for some '
                 'years (CEA General Review), with imports from Nepal and Bhutan combined. '
                 'Exports to Bangladesh probably leave out the Godda plant, which has its own line (since 2023).'),
        'year_basis': 'fiscal',
        'years': [int(r['fy'][:4]) for r in rows],
        'period_labels': [r['fy'] for r in rows],
        'imports': imports,
        'exports': exports,
    }


def run():
    supply = json.loads(OUT_SUPPLY.read_text(encoding='utf-8'))
    supply['peak'] = build_peak()
    supply['grid_demand'] = build_grid_demand()
    OUT_SUPPLY.write_text(json.dumps(supply, indent=2, ensure_ascii=False, allow_nan=False), encoding='utf-8')
    print(f'IND supply -> {OUT_SUPPLY} (peak, grid_demand)')
    OUT_TRADE.write_text(json.dumps(build_trade(), indent=2, ensure_ascii=False, allow_nan=False), encoding='utf-8')
    print(f'IND trade  -> {OUT_TRADE}')


if __name__ == '__main__':
    run()
