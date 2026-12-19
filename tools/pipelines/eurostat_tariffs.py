"""
Retail electricity prices from Eurostat, written per country into
public/data/tariffs.json.

  residential: nrg_pc_204, households, band DC (2,500-4,999 kWh a year),
               all taxes and levies included (what a household pays)
  industrial:  nrg_pc_205, non-households, band ID (2,000-19,999 MWh a year),
               excluding VAT and other recoverable taxes (what a firm bears)

Yearly value = plain mean of the year's two semesters, in EUR/kWh, converted
to USD at the ECB's annual average reference rate (series EXR.A.USD.EUR.SP00.A).
The year is the latest with both semesters in both datasets, unless --year is given.

Each country entry gets its own year, source and note, so the rest of
tariffs.json (other sources, other years) is left as it is.

Raw responses are cached in data-source/raw/EUROSTAT/ (not committed).

Usage:
  python tools/pipelines/eurostat_tariffs.py                 # every country in GEO
  python tools/pipelines/eurostat_tariffs.py --countries TUR
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import re
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'public' / 'data' / 'tariffs.json'
RAW = ROOT / 'data-source' / 'raw' / 'EUROSTAT'
API = 'https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/'
ECB = 'https://data-api.ecb.europa.eu/service/data/EXR/A.USD.EUR.SP00.A?format=csvdata'

# ISO3 -> Eurostat geo code. Switzerland and the United Kingdom are not in these tables.
GEO = {
    'TUR': 'TR',
    'ALB': 'AL', 'AUT': 'AT', 'BEL': 'BE', 'BIH': 'BA', 'CYP': 'CY', 'CZE': 'CZ', 'DEU': 'DE',
    'DNK': 'DK', 'ESP': 'ES', 'EST': 'EE', 'FIN': 'FI', 'FRA': 'FR', 'GRC': 'EL', 'HRV': 'HR',
    'HUN': 'HU', 'IRL': 'IE', 'ISL': 'IS', 'ITA': 'IT', 'KOS': 'XK', 'LTU': 'LT', 'LUX': 'LU',
    'LVA': 'LV', 'MDA': 'MD', 'MKD': 'MK', 'MLT': 'MT', 'MNE': 'ME', 'NLD': 'NL', 'NOR': 'NO',
    'POL': 'PL', 'PRT': 'PT', 'SRB': 'RS', 'SVK': 'SK', 'SVN': 'SI', 'SWE': 'SE', 'UKR': 'UA',
    'BGR': 'BG', 'ROU': 'RO', 'GEO': 'GE',
}
SERIES = {
    'res': ('nrg_pc_204', 'KWH2500-4999', 'I_TAX'),
    'ind': ('nrg_pc_205', 'MWH2000-19999', 'X_VAT'),
}


def _get(url: str, cache: Path) -> bytes:
    if not cache.exists():
        RAW.mkdir(parents=True, exist_ok=True)
        cache.write_bytes(urllib.request.urlopen(url, timeout=60).read())
    return cache.read_bytes()


def semesters(dataset: str, band: str, tax: str, geo: str) -> dict[str, float]:
    """{'2025-S1': EUR/kWh, ...} for one country."""
    url = (f'{API}{dataset}?format=JSON&lang=EN&geo={geo}&nrg_cons={band}'
           f'&currency=EUR&unit=KWH&tax={tax}&sinceTimePeriod=2020-S1')
    try:
        d = json.loads(_get(url, RAW / f'{dataset}_{geo}_{band}_{tax}.json'))
    except urllib.error.HTTPError as e:   # Eurostat answers 500 to a query with no data
        print(f'  {dataset} {geo}: HTTP {e.code}')
        return {}
    index = d['dimension']['time']['category']['index']
    return {t: d['value'][str(i)] for t, i in index.items() if str(i) in d['value']}


def ecb_rates() -> dict[int, float]:
    rows = csv.DictReader(io.StringIO(_get(ECB, RAW / 'ecb_usd_eur_annual.csv').decode('utf-8')))
    return {int(r['TIME_PERIOD']): float(r['OBS_VALUE']) for r in rows}


def run(countries: list[str], year: int | None) -> None:
    tariffs = json.loads(OUT.read_text(encoding='utf-8'))
    rates = ecb_rates()
    for iso in countries:
        geo = GEO[iso]
        data = {k: semesters(*SERIES[k], geo) for k in SERIES}
        full = [y for y in range(2020, 2100)
                if all(f'{y}-S1' in s and f'{y}-S2' in s for s in data.values()) and y in rates]
        y = year or (max(full) if full else None)
        if y is None or y not in full:
            print(f'{iso}: no complete year in Eurostat ({sorted(data["res"])})')
            continue
        eur = {k: (s[f'{y}-S1'] + s[f'{y}-S2']) / 2 for k, s in data.items()}
        usd = {k: round(v * rates[y], 4) for k, v in eur.items()}
        tariffs['countries'][iso] = {
            **usd,
            'year': y,
            'source': 'Eurostat (nrg_pc_204, nrg_pc_205)',
            'note': f'Households with taxes, industry without VAT; {y} average at the ECB rate.',
        }
        print(f'{iso} {y}: {tariffs["countries"][iso]}')
    _write(tariffs, countries)


def _write(tariffs: dict, changed: list[str]) -> None:
    """Rewrite only the changed countries' lines: the file keeps one country per
    line, so the diff shows exactly what moved."""
    text = OUT.read_text(encoding='utf-8')
    for iso in changed:
        if iso not in tariffs['countries']:
            continue
        line = f'"{iso}": ' + json.dumps(tariffs['countries'][iso], ensure_ascii=False, separators=(', ', ': '))
        pattern = re.compile(rf'^(\s*)"{iso}": \{{.*\}}(,?)$', re.M)
        if pattern.search(text):
            text = pattern.sub(lambda m: m.group(1) + line + m.group(2), text, count=1)
        else:
            text = re.sub(r'(\n)(\s*)("[A-Z]{3}": \{.*\})(\n\s*\}\s*\n\}\s*)$',
                          lambda m: f'{m.group(1)}{m.group(2)}{m.group(3)},\n{m.group(2)}{line}{m.group(4)}', text)
    json.loads(text)  # still valid JSON
    OUT.write_text(text, encoding='utf-8')


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description='Retail electricity prices from Eurostat')
    ap.add_argument('--countries', nargs='+', default=list(GEO))
    ap.add_argument('--year', type=int, default=None)
    a = ap.parse_args()
    run(a.countries, a.year)
