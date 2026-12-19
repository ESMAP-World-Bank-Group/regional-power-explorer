"""
Cross-border electricity trade by partner country, from Eurostat, written to
public/data/trade/<ISO3>.json.

  imports: nrg_ti_eh  (Imports of electricity and heat by partner country), siec E7000, GWh
  exports: nrg_te_eh  (Exports of electricity and heat by partner country), siec E7000, GWh
  https://ec.europa.eu/eurostat/databrowser/view/nrg_ti_eh/default/table

These are the national statistics each country reports to Eurostat (the joint
IEA/Eurostat/UNECE electricity questionnaire), the same figures as in its energy
balance: imports minus exports here equal the net imports in Ember's and the
statistics office's demand (generation plus net imports), within rounding.

Why not ENTSO-E (December 2026 review, docs/data-review/LOT1_EUROPE.md): the
explorer's earlier ENTSO-E physical-flow files queried one bidding zone for
Norway, Sweden and Denmark (Norway and Sweden showed net imports instead of
15-33 TWh of net exports), repeated the Austrian border as Germany before the
October 2018 DE-AT split, and missed whole borders (Italy for Greece and
Montenegro, Kosovo for its neighbours, Morocco and Andorra for Spain,
Northern Ireland for Ireland).

Each country reports by its own convention (physical or scheduled flows, transit
counted or not), so the two sides of a border can differ; each file shows the
reporting country's own figures. Where the partner breakdown does not add up to
the reported total, the rest goes to "Other or not specified".

Serbia's "not specified" partner is Kosovo from 2021 and is labelled so.
Albania's own split is replaced for 2021-2024 by its neighbours' reports, and Montenegro
gets 2025 from its grid operator (europe_national.py, which runs after this script).

Lot 2 adds Romania and Bulgaria. Georgia is left out: it books all its trade as partner
"not specified"; its file comes from GSE's balances (blacksea_national.py).

Germany is left out: its partner breakdown omits Belgium, Switzerland, Denmark,
Norway and Sweden in most years. Switzerland is not in Eurostat, the United
Kingdom only to 2019, Ukraine only to 2020; they come from national sources.

Raw responses are cached in data-source/raw/EUROSTAT/ (gitignored).

Usage:
  python tools/pipelines/eurostat_trade.py                # all countries in COUNTRIES
  python tools/pipelines/eurostat_trade.py --countries NOR SWE
  python tools/pipelines/eurostat_trade.py --check        # print, write nothing
"""
from __future__ import annotations

import argparse
import hashlib
import json
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'public' / 'data' / 'trade'
RAW = ROOT / 'data-source' / 'raw' / 'EUROSTAT'
REGIONS = ROOT / 'public' / 'data' / 'regions.json'
API = 'https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/'
FIRST_YEAR = 2015
SOURCE = 'Eurostat, electricity imports and exports by partner country (nrg_ti_eh, nrg_te_eh)'
NOTE = "As reported by the country's statistics office."

# Reporting countries (ISO3 -> Eurostat geo code).
COUNTRIES = {
    'ALB': 'AL', 'AUT': 'AT', 'BEL': 'BE', 'BIH': 'BA', 'CZE': 'CZ', 'DNK': 'DK', 'ESP': 'ES',
    'EST': 'EE', 'FIN': 'FI', 'FRA': 'FR', 'GRC': 'EL', 'HRV': 'HR', 'HUN': 'HU', 'IRL': 'IE',
    'ITA': 'IT', 'KOS': 'XK', 'LTU': 'LT', 'LUX': 'LU', 'LVA': 'LV', 'MKD': 'MK', 'MLT': 'MT',
    'MNE': 'ME', 'NLD': 'NL', 'NOR': 'NO', 'POL': 'PL', 'PRT': 'PT', 'SRB': 'RS', 'SVK': 'SK',
    'SVN': 'SI',  'SWE': 'SE',
    # lot 2 (Black Sea); Georgia has no partner breakdown in Eurostat (national source instead)
    'BGR': 'BG', 'ROU': 'RO',
}
# Partner codes -> ISO3 (for the display name in regions.json); others keep Eurostat's label.
PARTNERS = {
    **{v: k for k, v in COUNTRIES.items()},
    'DE': 'DEU', 'CH': 'CHE', 'UK': 'GBR', 'UA': 'UKR', 'MD': 'MDA', 'BG': 'BGR', 'RO': 'ROU',
    'TR': 'TUR', 'GE': 'GEO', 'CY': 'CYP', 'IS': 'ISL', 'MA': 'MAR', 'TN': 'TUN', 'DZ': 'DZA',
    'LY': 'LBY', 'EG': 'EGY', 'AM': 'ARM', 'AZ': 'AZE', 'IR': 'IRN', 'RU': 'RUS', 'BY': 'BLR',
}
OTHER = 'Other or not specified'


def fetch(dataset: str, geos: list[str]) -> dict:
    q = '&'.join([f'geo={g}' for g in geos] + [f'sinceTimePeriod={FIRST_YEAR}', 'siec=E7000', 'unit=GWH'])
    cache = RAW / f'{dataset}_{hashlib.md5(q.encode()).hexdigest()[:10]}.json'
    if not cache.exists():
        RAW.mkdir(parents=True, exist_ok=True)
        cache.write_bytes(urllib.request.urlopen(f'{API}{dataset}?format=JSON&lang=EN&{q}', timeout=300).read())
    return json.loads(cache.read_text(encoding='utf-8'))


def decode(d: dict) -> tuple[dict, dict]:
    """JSON-stat -> ({(geo, partner, year): GWh}, partner labels)."""
    ids, sizes = d['id'], d['size']
    cats = [sorted(d['dimension'][k]['category']['index'], key=d['dimension'][k]['category']['index'].get) for k in ids]
    out = {}
    for key, v in d['value'].items():
        i, coord = int(key), {}
        for k, n, c in zip(reversed(ids), reversed(sizes), reversed(cats)):
            coord[k] = c[i % n]
            i //= n
        out[(coord['geo'], coord['partner'], int(coord['time']))] = v
    return out, d['dimension']['partner']['category']['label']


def names() -> dict[str, str]:
    reg = json.loads(REGIONS.read_text(encoding='utf-8'))
    return {c['iso']: c['name'] for r in reg['regions'] for c in r['countries']}


def build(iso: str, geo: str, flows: dict, labels: dict, display: dict) -> tuple[dict, list[str]]:
    """One trade file; also a list of warnings (partner sums against totals)."""
    warn = []
    years = sorted({y for (g, p, y) in flows['imp'] if g == geo and p == 'TOTAL'}
                   & {y for (g, p, y) in flows['exp'] if g == geo and p == 'TOTAL'})
    # a trailing year Eurostat lists with no value at all is not a year of data
    years = [y for y in years if flows['imp'].get((geo, 'TOTAL', y)) is not None]
    block = {}
    for flow, key in (('imp', 'imports'), ('exp', 'exports')):
        series = {}
        partners = sorted({p for (g, p, y) in flows[flow] if g == geo and p != 'TOTAL' and y in years
                           and flows[flow][(g, p, y)]})
        for p in partners:
            label = OTHER if p == 'NSP' else display.get(PARTNERS.get(p), labels.get(p, p).rstrip('*'))
            vals = [flows[flow].get((geo, p, y)) or 0.0 for y in years]
            prev = series.get(label)
            series[label] = [round(a + b, 1) for a, b in zip(prev, vals)] if prev else [round(v, 1) for v in vals]
        for i, y in enumerate(years):
            total = flows[flow].get((geo, 'TOTAL', y)) or 0.0
            parts = sum(v[i] for v in series.values())
            gap = total - parts
            if gap > max(5.0, 0.001 * total):
                series.setdefault(OTHER, [0.0] * len(years))[i] = round(series.get(OTHER, [0.0] * len(years))[i] + gap, 1)
                warn.append(f'{iso} {y} {key}: partners {parts:,.0f} < total {total:,.0f} GWh, {gap:,.0f} to "{OTHER}"')
            elif gap < -max(5.0, 0.001 * total):
                warn.append(f'{iso} {y} {key}: partners {parts:,.0f} > total {total:,.0f} GWh')
        if iso == 'SRB' and OTHER in series:
            # Serbia reports its flows with Kosovo as "not specified"; from 2021, when Kosovo
            # got its own control area, they match Kosovo's own figures (imports within 1.3 GWh
            # in 2021-2023) and the "UNMIK" border on EMS's map (2024).
            k = [v if y >= 2021 else 0.0 for y, v in zip(years, series[OTHER])]
            series[OTHER] = [v if y < 2021 else 0.0 for y, v in zip(years, series[OTHER])]
            series[display['KOS']] = k
            series = {p: v for p, v in series.items() if any(v)}
        series = {p: v for p, v in series.items() if any(v)}      # flows under 0.05 GWh round to 0
        block[key] = dict(sorted(series.items(), key=lambda kv: (kv[0] == OTHER, -sum(kv[1]))))
    return {'country': display.get(iso, iso), 'unit': 'GWh', 'source': SOURCE, 'note': NOTE,
            'years': years, 'imports': block['imports'], 'exports': block['exports']}, warn


def run(countries: list[str], check: bool) -> None:
    geos = [COUNTRIES[i] for i in countries]
    flows, labels = {}, {}
    for flow, ds in (('imp', 'nrg_ti_eh'), ('exp', 'nrg_te_eh')):
        flows[flow], lab = decode(fetch(ds, sorted(COUNTRIES.values())))
        labels.update(lab)
    display = names()
    for iso, geo in zip(countries, geos):
        data, warn = build(iso, geo, flows, labels, display)
        net = [sum(v[i] for v in data['imports'].values()) - sum(v[i] for v in data['exports'].values())
               for i in range(len(data['years']))]
        print(f"{iso}: {data['years'][0]}-{data['years'][-1]}, {len(data['imports'])} import / "
              f"{len(data['exports'])} export partners, net imports {data['years'][-1]}: {net[-1] / 1000:,.1f} TWh")
        for w in warn:
            print('   ', w)
        if not check:
            (OUT / f'{iso}.json').write_text(json.dumps(data, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--countries', nargs='*', default=sorted(COUNTRIES))
    ap.add_argument('--check', action='store_true')
    a = ap.parse_args()
    run(a.countries, a.check)
