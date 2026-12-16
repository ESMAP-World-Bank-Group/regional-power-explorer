"""
Measured daily load profile from ENTSO-E hourly load.

For each country, fetches one calendar year of "Actual Total Load" (A65) from
the ENTSO-E Transparency Platform and writes, at the top level of
public/data/supply/<ISO3>.json:

  "load_profile": {
    "source": "ENTSO-E Transparency Platform, actual total load (<data provider>)",
    "year": 2025,
    "unit": "MW",
    "note": "...",
    "weekday": [24 hourly means, local time, hour 0 = 00:00-01:00]
  }

Average weekday = mean of every Monday-to-Friday hour of the year, public
holidays included. Quarter-hourly series are averaged to hourly first. A year
with less than 95% of its hours is not used. The supply file's generation and
capacity blocks are left untouched (reconcile_supply.py may replace those; a
top-level key survives it).

The yearly figures (energy, hourly maximum, coverage) are printed so they can
be compared with national statistics. They are not published: ENTSO-E load is
not the national demand definition used in the explorer (see DATA_LINEAGE.md).

Raw responses are cached in data-source/raw/ENTSOE/load_<ISO2>_<year>.csv
(not committed). Token: env var API_TOKEN_ENTSOE or config/api_tokens.ini.

Usage:
  python tools/pipelines/entsoe_load_profile.py --year 2025 --countries TUR
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
from entsoe_supply_pipeline import _load_token  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
SUPPLY = ROOT / 'public' / 'data' / 'supply'
RAW = ROOT / 'data-source' / 'raw' / 'ENTSOE'
MIN_COVERAGE = 0.95

# ISO3 -> (ENTSO-E area code, local time zone, data provider shown in the source)
AREAS = {
    'TUR': ('TR', 'Europe/Istanbul', 'TEİAŞ'),
}


def fetch_load(iso2: str, year: int, tz: str) -> pd.Series:
    """Hourly load (MW) for one calendar year in local time, from cache or the API."""
    cache = RAW / f'load_{iso2}_{year}.csv'
    if cache.exists():
        s = pd.read_csv(cache, index_col=0).iloc[:, 0]
        s.index = pd.to_datetime(s.index, utc=True)
    else:
        from entsoe import EntsoePandasClient
        client = EntsoePandasClient(api_key=_load_token())
        start = pd.Timestamp(f'{year}-01-01', tz=tz)
        end = pd.Timestamp(f'{year + 1}-01-01', tz=tz)
        df = client.query_load(iso2, start=start, end=end)
        s = (df['Actual Load'] if isinstance(df, pd.DataFrame) else df).astype(float)
        RAW.mkdir(parents=True, exist_ok=True)
        s.to_csv(cache)
        s.index = pd.to_datetime(s.index, utc=True)
    s = s.tz_convert(tz)
    s = s[(s.index >= pd.Timestamp(f'{year}-01-01', tz=tz)) & (s.index < pd.Timestamp(f'{year + 1}-01-01', tz=tz))]
    # Quarter-hourly or hourly: average to clock hours.
    return s.resample('h').mean().dropna()


def profile(hourly: pd.Series, year: int) -> tuple[list[float] | None, dict]:
    hours_in_year = (pd.Timestamp(f'{year + 1}-01-01') - pd.Timestamp(f'{year}-01-01')).days * 24
    stats = {
        'hours': int(len(hourly)),
        'coverage': round(len(hourly) / hours_in_year, 4),
        'energy_twh': round(float(hourly.sum()) / 1e6, 2),
        'max_mw': round(float(hourly.max()), 1) if len(hourly) else None,
        'max_at': hourly.idxmax().isoformat() if len(hourly) else None,
        'min_mw': round(float(hourly.min()), 1) if len(hourly) else None,
    }
    if stats['coverage'] < MIN_COVERAGE:
        return None, stats
    wk = hourly[hourly.index.dayofweek < 5]
    by_hour = wk.groupby(wk.index.hour).mean()
    if len(by_hour) != 24:
        return None, stats
    return [round(float(by_hour[h]), 0) for h in range(24)], stats


LOAD = ROOT / 'public' / 'data' / 'load'


def write_load_file(iso: str, year: int, hourly, source: str, note: str, timezone: str) -> None:
    """public/data/load/<ISO3>.json: one row of 24 hourly values (MW, local clock
    hours) per day of the year, null where nothing was reported. Read by the Load
    tab (day views, download). One day per line keeps diffs readable."""
    by = {(t.strftime('%Y-%m-%d'), t.hour): v for t, v in hourly.items()}
    days = pd.date_range(f'{year}-01-01', f'{year}-12-31', freq='D').strftime('%Y-%m-%d')
    rows = [[None if (d, h) not in by else round(float(by[(d, h)])) for h in range(24)] for d in days]
    head = {'iso': iso, 'year': year, 'unit': 'MW', 'timezone': timezone,
            'source': source, 'note': note, 'start': f'{year}-01-01'}
    text = json.dumps(head, ensure_ascii=False)[:-1] + ', "days": [\n'
    text += ',\n'.join(json.dumps(r) for r in rows) + '\n]}\n'
    json.loads(text)
    LOAD.mkdir(parents=True, exist_ok=True)
    (LOAD / f'{iso}.json').write_text(text, encoding='utf-8')
    print(f'  {iso}: hourly file written to public/data/load/{iso}.json')


def run(year: int, countries: list[str]) -> None:
    for iso in countries:
        iso2, tz, provider = AREAS[iso]
        hourly = fetch_load(iso2, year, tz)
        weekday, stats = profile(hourly, year)
        print(f'{iso} {year}: {stats}')
        if weekday is None:
            print(f'  {iso}: not written (coverage {stats["coverage"]:.1%} or incomplete hours)')
            continue
        path = SUPPLY / f'{iso}.json'
        supply = json.loads(path.read_text(encoding='utf-8'))
        supply['load_profile'] = {
            'source': f'ENTSO-E Transparency Platform, actual total load ({provider})',
            'year': year,
            'unit': 'MW',
            'note': (f'Average of every Monday-to-Friday hour of {year}, public holidays included, '
                     f'local time; {stats["coverage"]:.1%} of the year\'s hours reported.'),
            'weekday': weekday,
        }
        path.write_text(json.dumps(supply, indent=2, ensure_ascii=False, allow_nan=False), encoding='utf-8')
        print(f'  {iso}: load_profile written to {path.relative_to(ROOT)}')


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('--year', type=int, required=True)
    ap.add_argument('--countries', nargs='+', default=list(AREAS))
    a = ap.parse_args()
    run(a.year, a.countries)
