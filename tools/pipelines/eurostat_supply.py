"""
Generation, demand and capacity from Eurostat for the European countries it covers (data
review lot 1, docs/data-review/LOT1_EUROPE.md). Writes the `generation` and/or `capacity`
block of public/data/supply/<ISO3>.json; every other key is left as it is.

  nrg_bal_peh  gross electricity production by fuel (GEP), GWh
  nrg_cb_e     imports and exports of electricity, GWh
  nrg_inf_epc  net maximum electrical capacity (CAP_NET_ELC), all operators, MW, end of year
  https://ec.europa.eu/eurostat/databrowser/view/nrg_bal_peh/default/table

These are the figures each statistics office reports to Eurostat (the joint IEA/Eurostat/
UNECE questionnaire), so Eurostat is the primary source. A series has the years Eurostat
has published: 2025 for EU members since 17 December 2026; other reporters (Norway,
Iceland, the Western Balkans) end in 2024 until their 2025 is out. No year is filled in
from another source.

Generation (Eurostat), 36 countries: every lot 1 country except Switzerland (not covered),
the UK (to 2019 only; DESNZ instead), Ukraine (to 2020 only; Ember) and Moldova (right bank
only; Ember with both banks), and from lot 2 Romania, Bulgaria and Georgia (Georgia's 2025
is added from GSE's balance by blacksea_national.py). Why not Ember, which copies Eurostat
for past years:
  - 2015-2024 Ember is within 2% of Eurostat for most countries, but its latest year is
    an estimate from monthly grid data. Against Eurostat 2025 it is off by up to 6.5%
    (LTU -6.5%, AUT +6.0%, DEU -3.8%, GRC -3.4%, ITA -3.2%): monthly data miss
    industrial and small plants, and Austria's dry year.
  - Where Ember is wrong in past years:
  ALB  Ember adds about 0.5 TWh of hydro in 2024 and 1.6 TWh in 2025 (2025: 8.1 TWh
       against INSTAT's 6.5 TWh); INSTAT equals Eurostat exactly in 2018-2022.
  KOS  Ember repeats 2021 in 2022 for every fuel (wind 130 against 363 GWh).
  MKD  Ember's solar is 12-37% above the national figure in 2022-2024.
  BIH  Ember's wind and solar are 0.2 TWh (2024) to 0.7 TWh (2025) below the regulator's.
Capacity stays Ember for most countries: wind, solar, hydro and nuclear are the same in both
(Ember takes them from Eurostat), and Eurostat does not split thermal capacity by fuel.
Capacity (Eurostat 2015-2024):
  ISL  Ember gives no geothermal capacity (about 790 MW, a quarter of the total).
  ALB  replaces an ENTSO-E block (2018-2024) that missed a quarter of the capacity.

Mapping (Ember's, checked against Ember for the countries where Ember is right):
  Coal = solid fossil fuels; Oil & Other Fossil = oil, manufactured gases, peat, oil shale,
  non-renewable waste and other fuels; Gas; Nuclear; Hydro = RA100 (pumped-storage output
  is a separate code, left out, as are batteries); Solar = thermal + PV; Wind; Bioenergy;
  Other Renewables = geothermal, tide and wave.
  Capacity: hydro without pure pumped storage; combustible fuels (CF) go to the one fuel
  they are in each country (oil in Iceland and Albania).
Demand = generation above + imports - exports (nrg_cb_e), as for every country.

Raw responses are cached in data-source/raw/EUROSTAT/ (gitignored).

Usage:
  python tools/pipelines/eurostat_supply.py
"""
from __future__ import annotations

import hashlib
import json
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SUPPLY = ROOT / 'public' / 'data' / 'supply'
RAW = ROOT / 'data-source' / 'raw' / 'EUROSTAT'
API = 'https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/'
FIRST_YEAR = 2015

GENERATION = {
    # EU members
    'AUT': 'AT', 'BEL': 'BE', 'CYP': 'CY', 'CZE': 'CZ', 'DEU': 'DE', 'DNK': 'DK', 'ESP': 'ES',
    'EST': 'EE', 'FIN': 'FI', 'FRA': 'FR', 'GRC': 'EL', 'HRV': 'HR', 'HUN': 'HU', 'IRL': 'IE',
    'ITA': 'IT', 'LTU': 'LT', 'LUX': 'LU', 'LVA': 'LV', 'MLT': 'MT', 'NLD': 'NL', 'POL': 'PL',
    'PRT': 'PT', 'SVK': 'SK', 'SVN': 'SI', 'SWE': 'SE', 'BGR': 'BG', 'ROU': 'RO',
    # other reporters
    'NOR': 'NO', 'ISL': 'IS', 'SRB': 'RS', 'MNE': 'ME', 'ALB': 'AL', 'KOS': 'XK', 'MKD': 'MK', 'BIH': 'BA',
    'GEO': 'GE',
}
CAPACITY = {'ISL': ('IS', 'Oil & Other Fossil'), 'ALB': ('AL', 'Oil & Other Fossil')}   # where CF goes

GEN_FUELS = {
    'Coal': ['C0000X0350-0370'],
    'Gas': ['G3000'],
    'Oil & Other Fossil': ['O4000XBIO', 'C0350-0370', 'P1000', 'S2000', 'W6100_6220', 'X9900', 'H8000', 'HYD'],
    'Nuclear': ['N900H'],
    'Hydro': ['RA100'],
    'Solar': ['RA410', 'RA420'],
    'Wind': ['RA300'],
    # Renewables minus the other renewables. Eurostat's own bioenergy aggregate (BIOE) does
    # not fit inside its renewables total in DNK, NLD, ITA and DEU (by up to 0.9% of
    # generation), so the fuels would not add up to the total.
    'Bioenergy': ['RA000', '-RA100', '-RA200', '-RA300', '-RA410', '-RA420', '-RA500'],
    'Other Renewables': ['RA200', 'RA500'],
}
CAP_FUELS = {'Nuclear': (['N9000'], []), 'Hydro': (['RA100'], ['RA130']), 'Wind': (['RA300'], []),
             'Solar': (['RA410', 'RA420'], []), 'Other Renewables': (['RA200', 'RA500'], [])}
GEN_SOURCE = 'Eurostat, gross electricity production by fuel (nrg_bal_peh)'
CAP_SOURCE = 'Eurostat, electricity production capacities (nrg_inf_epc), net maximum capacity'


def fetch(dataset: str, query: str) -> dict:
    q = f'format=JSON&lang=EN&{query}&sinceTimePeriod={FIRST_YEAR}'
    cache = RAW / f'{dataset}_{hashlib.md5(q.encode()).hexdigest()[:10]}.json'
    if not cache.exists():
        RAW.mkdir(parents=True, exist_ok=True)
        cache.write_bytes(urllib.request.urlopen(f'{API}{dataset}?{q}', timeout=300).read())
    return json.loads(cache.read_text(encoding='utf-8'))


def decode(d: dict, dim: str) -> dict[str, dict[int, float]]:
    """{code of `dim`: {year: value}}; every other dimension is fixed by the query."""
    ids, sizes = d['id'], d['size']
    cats = [sorted(d['dimension'][k]['category']['index'], key=d['dimension'][k]['category']['index'].get) for k in ids]
    assert all(n == 1 for k, n in zip(ids, sizes) if k not in (dim, 'time')), dict(zip(ids, sizes))
    out: dict[str, dict[int, float]] = {}
    for key, v in d['value'].items():
        i, coord = int(key), {}
        for k, n, c in zip(reversed(ids), reversed(sizes), reversed(cats)):
            coord[k] = c[i % n]
            i //= n
        if v is not None:
            out.setdefault(coord[dim], {})[int(coord['time'])] = v
    return out


def generation(geo: str) -> dict:
    codes = sorted({c.lstrip('-') for cs in GEN_FUELS.values() for c in cs} | {'TOTAL', 'RA130', 'BA100'})
    gen = decode(fetch('nrg_bal_peh', f'geo={geo}&nrg_bal=GEP&unit=GWH&' + '&'.join(f'siec={c}' for c in codes)), 'siec')
    bal = decode(fetch('nrg_cb_e', f'geo={geo}&siec=E7000&unit=GWH&nrg_bal=IMP&nrg_bal=EXP'), 'nrg_bal')
    years = sorted(y for y in gen['TOTAL'] if gen['TOTAL'][y])

    def value(code: str, y: int) -> float:
        return -gen.get(code[1:], {}).get(y, 0.0) if code.startswith('-') else gen.get(code, {}).get(y, 0.0)

    fuels = {}
    for fuel, cs in GEN_FUELS.items():
        vals = [round(sum(value(c, y) for c in cs), 1) for y in years]
        if any(vals):
            fuels[fuel] = vals
    demand = []
    for i, y in enumerate(years):
        assert all(v[i] >= 0 for v in fuels.values()), (geo, y, {f: v[i] for f, v in fuels.items()})
        total = sum(v[i] for v in fuels.values())
        expected = gen['TOTAL'][y] - gen.get('RA130', {}).get(y, 0.0) - gen.get('BA100', {}).get(y, 0.0)
        assert abs(total - expected) <= max(1.0, 0.001 * expected), (geo, y, total, expected)
        assert y in bal.get('IMP', {}) and y in bal.get('EXP', {}), (geo, y, 'no imports or exports')
        demand.append(round(total + bal['IMP'].get(y, 0.0) - bal['EXP'].get(y, 0.0), 1))
    return {'source': GEN_SOURCE, 'unit': 'GWh', 'years': years, 'fuels': fuels,
            'note': 'Gross generation, pumped-storage output left out.',
            'demand': demand, 'demand_note': 'Generation plus net imports (Eurostat), calendar year.'}


def capacity(geo: str, cf_fuel: str) -> dict:
    s = decode(fetch('nrg_inf_epc', f'geo={geo}&plant_tec=CAP_NET_ELC&operator=TOTAL&unit=MW'), 'siec')
    years = sorted(s['TOTAL'])
    fuels = {}
    for fuel, (plus, minus) in {**CAP_FUELS, cf_fuel: (['CF'], [])}.items():
        vals = [round(sum(s.get(c, {}).get(y, 0.0) for c in plus) - sum(s.get(c, {}).get(y, 0.0) for c in minus), 1)
                for y in years]
        if any(vals):
            fuels[fuel] = vals
    for i, y in enumerate(years):          # every MW of the total is in a fuel
        total = s['TOTAL'][y] - s.get('RA130', {}).get(y, 0.0)
        assert abs(sum(f[i] for f in fuels.values()) - total) < 1, (geo, y)
    return {'source': CAP_SOURCE, 'unit': 'MW', 'years': years, 'fuels': fuels}


def run() -> None:
    for iso in sorted(set(GENERATION) | set(CAPACITY)):
        path = SUPPLY / f'{iso}.json'
        supply = json.loads(path.read_text(encoding='utf-8')) if path.exists() else {}
        if iso in GENERATION:
            supply['generation'] = generation(GENERATION[iso])
        if iso in CAPACITY:
            supply['capacity'] = capacity(*CAPACITY[iso])
        path.write_text(json.dumps(supply, indent=2, ensure_ascii=False, allow_nan=False), encoding='utf-8')
        blocks = [b for b in ('generation', 'capacity') if (b == 'generation' and iso in GENERATION) or (b == 'capacity' and iso in CAPACITY)]
        print(iso, ', '.join(f"{b} {supply[b]['years'][0]}-{supply[b]['years'][-1]}" for b in blocks))


if __name__ == '__main__':
    run()
