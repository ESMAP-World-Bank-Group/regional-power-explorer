"""
Hourly demand for Great Britain from NESO (National Energy System Operator).

Source: NESO Data Portal, "Historic Demand Data <year>" (half-hourly, NESO Open
Data Licence). The UK has not reported load to ENTSO-E since 2021.

Demand used = ND (national demand: transmission-connected generation serving
GB customers, without station load, pumping or exports) + embedded wind and
embedded solar generation (NESO estimates). ND alone would show a midday dip
caused by distribution-connected solar, which is consumption all the same.
Northern Ireland is not included (it is part of the Irish single market).

Settlement periods run from local midnight, 46 on the spring clock-change day
and 50 in autumn, so each period is placed in UTC from local midnight, then the
two half-hours of each clock hour are averaged (the repeated autumn hour too).

Writes public/data/load/GBR.json and the top-level load_profile in
public/data/supply/GBR.json, with the cleaning and coverage rules of
entsoe_load_profile.py.

Raw file cached in data-source/raw/NESO/neso_demand_<year>.csv (not committed).

Usage:
  python tools/pipelines/neso_load_profile.py --year 2025
"""
from __future__ import annotations

import argparse
import json
import sys
import urllib.request
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
from entsoe_load_profile import clean, profile, write_load_file, write_supply_profile  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / 'data-source' / 'raw' / 'NESO'
TZ = 'Europe/London'
API = 'https://api.neso.energy/api/3/action/'
DATASET = 'historic-demand-data'


def _get(url: str) -> bytes:
    req = urllib.request.Request(url, headers={'User-Agent': 'rpe-data-pipeline'})
    with urllib.request.urlopen(req, timeout=180) as r:
        return r.read()


def fetch(year: int) -> pd.DataFrame:
    cache = RAW / f'neso_demand_{year}.csv'
    if not cache.exists():
        pkg = json.loads(_get(API + f'package_show?id={DATASET}'))['result']
        res = [r for r in pkg['resources'] if r['name'].strip() == f'Historic Demand Data {year}']
        if len(res) != 1:
            raise SystemExit(f'NESO resource for {year} not found')
        RAW.mkdir(parents=True, exist_ok=True)
        cache.write_bytes(_get(res[0]['url']))
    return pd.read_csv(cache, encoding='utf-8-sig')


def hourly_demand(df: pd.DataFrame) -> pd.Series:
    need = ['SETTLEMENT_DATE', 'SETTLEMENT_PERIOD', 'ND', 'EMBEDDED_WIND_GENERATION', 'EMBEDDED_SOLAR_GENERATION']
    missing = [c for c in need if c not in df.columns]
    if missing:
        raise SystemExit(f'NESO columns missing: {missing}')
    midnight = pd.to_datetime(df['SETTLEMENT_DATE']).dt.tz_localize(TZ)
    start = midnight.dt.tz_convert('UTC') + pd.to_timedelta((df['SETTLEMENT_PERIOD'] - 1) * 30, unit='min')
    mw = df['ND'] + df['EMBEDDED_WIND_GENERATION'] + df['EMBEDDED_SOLAR_GENERATION']
    s = pd.Series(mw.astype(float).values, index=pd.DatetimeIndex(start)).sort_index()
    s = s[~s.index.duplicated()]
    return s.resample('h').mean().dropna().tz_convert(TZ)


def run(year: int) -> None:
    s = hourly_demand(fetch(year))
    s = s[(s.index >= pd.Timestamp(f'{year}-01-01', tz=TZ)) & (s.index < pd.Timestamp(f'{year + 1}-01-01', tz=TZ))]
    s, removed = clean(s)
    weekday, stats = profile(s, year)
    print(f'GBR {year}: {stats}; removed {removed}')
    if weekday is None:
        print('  GBR: not written')
        return
    source = 'NESO, historic demand data'
    note = 'Great Britain only. National demand plus embedded wind and solar, local time.'
    write_load_file('GBR', year, s, source, note, TZ)
    write_supply_profile('GBR', year, weekday, source, note)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('--year', type=int, required=True)
    run(ap.parse_args().year)
