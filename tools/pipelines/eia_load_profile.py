"""
Hourly demand for the United States (Lower 48) from EIA-930, via EIA API v2.

Series: respondent US48, type D (demand), hourly, UTC, hour ending. Each value is
shifted one hour back to hour beginning and converted to US Eastern time, the
time zone EIA uses for the US48 total in its Hourly Electric Grid Monitor.

Writes public/data/load/USA.json (one row of 24 values per day, read by the Load
tab) and the top-level load_profile in public/data/supply/USA.json. Alaska and
Hawaii are not in US48.

Raw rows cached in data-source/raw/EIA/us48_demand_<year>.csv (not committed).
Key: env var API_TOKEN_EIA or `eia` in config/api_tokens.ini.

Usage:
  python tools/pipelines/eia_load_profile.py --year 2025
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.parse
import urllib.request
from configparser import ConfigParser
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
from entsoe_load_profile import clean, profile, write_load_file, write_supply_profile  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / 'data-source' / 'raw' / 'EIA'
TZ = 'America/New_York'
URL = 'https://api.eia.gov/v2/electricity/rto/region-data/data/'


def _key() -> str:
    if os.environ.get('API_TOKEN_EIA'):
        return os.environ['API_TOKEN_EIA']
    cp = ConfigParser()
    cp.read(ROOT / 'config' / 'api_tokens.ini', encoding='utf-8')
    for section in cp.sections():
        if cp.has_option(section, 'eia'):
            return cp.get(section, 'eia').strip()
    raise SystemExit('EIA key missing: set API_TOKEN_EIA or `eia` in config/api_tokens.ini')


def fetch(year: int) -> pd.Series:
    """US48 demand (MW), UTC hour-ending index, for the local calendar year plus margins."""
    cache = RAW / f'us48_demand_{year}.csv'
    if not cache.exists():
        rows, offset = [], 0
        while True:
            q = {
                'api_key': _key(), 'frequency': 'hourly', 'data[0]': 'value',
                'facets[respondent][]': 'US48', 'facets[type][]': 'D',
                'start': f'{year - 1}-12-31T00', 'end': f'{year + 1}-01-01T12',
                'sort[0][column]': 'period', 'sort[0][direction]': 'asc',
                'offset': offset, 'length': 5000,
            }
            req = urllib.request.Request(URL + '?' + urllib.parse.urlencode(q),
                                         headers={'User-Agent': 'rpe-data-pipeline'})
            with urllib.request.urlopen(req, timeout=120) as r:
                resp = json.loads(r.read().decode('utf-8'))['response']
            batch = resp['data']
            rows += batch
            offset += len(batch)
            if not batch or offset >= int(resp['total']):
                break
        df = pd.DataFrame(rows)[['period', 'value', 'value-units']]
        RAW.mkdir(parents=True, exist_ok=True)
        df.to_csv(cache, index=False)
    df = pd.read_csv(cache)
    units = set(df['value-units'].dropna())
    if units != {'megawatthours'}:
        raise SystemExit(f'unexpected units {units}')
    s = pd.Series(pd.to_numeric(df['value'], errors='coerce').values,
                  index=pd.to_datetime(df['period'], format='%Y-%m-%dT%H', utc=True))
    return s[~s.index.duplicated()].dropna().sort_index()


def run(year: int) -> None:
    raw = fetch(year)
    s = raw.copy()
    s.index = (s.index - pd.Timedelta('1h')).tz_convert(TZ)     # hour ending -> hour beginning, Eastern
    s = s[(s.index >= pd.Timestamp(f'{year}-01-01', tz=TZ)) & (s.index < pd.Timestamp(f'{year + 1}-01-01', tz=TZ))]
    s, removed = clean(s)
    weekday, stats = profile(s, year)
    print(f'USA {year}: {stats}; removed {removed}')
    if weekday is None:
        print('  USA: not written')
        return
    source, note = 'EIA, Hourly Electric Grid Monitor (EIA-930)', 'Lower 48 states, Eastern time.'
    write_load_file('USA', year, s, source, note, TZ)
    write_supply_profile('USA', year, weekday, source, note)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('--year', type=int, required=True)
    run(ap.parse_args().year)
