"""
Türkiye's measured daily load profile, from EPİAŞ real-time consumption.

Türkiye is not in ENTSO-E's load data, so its profile comes from EPİAŞ
("Gerçek Zamanlı Tüketim", hourly, MWh per hour = average MW). Fetches one
calendar year month by month (needs an EPİAŞ account, see epias_pipeline.py
for where the credentials are read), caches it in
data-source/raw/EPIAS/rt_cons_<year>.csv (not committed) and writes the
top-level "load_profile" of public/data/supply/TUR.json, with the same method
as entsoe_load_profile.py (average of every Monday-to-Friday hour, local time).

Usage:
  python tools/pipelines/epias_load_profile.py --year 2025
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import date
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
import epias_pipeline as ep  # noqa: E402
from entsoe_load_profile import profile, write_load_file  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / 'data-source' / 'raw' / 'EPIAS'
OUT = ROOT / 'public' / 'data' / 'supply' / 'TUR.json'
TZ = 'Europe/Istanbul'


def hourly_consumption(year: int) -> pd.Series:
    cache = RAW / f'rt_cons_{year}.csv'
    if cache.exists():
        s = pd.read_csv(cache, index_col=0).iloc[:, 0]
        s.index = pd.to_datetime(s.index, utc=True)
        return s
    from eptr2 import EPTR2
    user, pwd = ep._load_credentials()
    client = EPTR2(username=user, password=pwd, ssl_verify=False)
    cfg = ep.SERIES['rt_cons']
    df = ep._fetch_endpoint(client, cfg['endpoint'], date(year, 1, 1), date(year, 12, 31))
    s = ep._extract_series(df, cfg['endpoint'], cfg['value_field']).astype(float)
    RAW.mkdir(parents=True, exist_ok=True)
    s.to_csv(cache)
    return s


def run(year: int) -> None:
    s = hourly_consumption(year).tz_convert(TZ)
    s = s[(s.index >= pd.Timestamp(f'{year}-01-01', tz=TZ)) & (s.index < pd.Timestamp(f'{year + 1}-01-01', tz=TZ))]
    s = s[~s.index.duplicated(keep='first')]
    weekday, stats = profile(s, year)
    print(f'TUR {year}: {stats}')
    if weekday is None:
        print('  not written: incomplete year')
        return
    supply = json.loads(OUT.read_text(encoding='utf-8'))
    # Checks behind these figures (coverage, match with TEİAŞ's peak): data-source/sources/TUR.yaml.
    source, note = 'EPİAŞ Transparency Platform', 'Real-time consumption, local time (UTC+3).'
    supply['load_profile'] = {'source': source, 'year': year, 'unit': 'MW', 'note': note, 'weekday': weekday}
    OUT.write_text(json.dumps(supply, indent=2, ensure_ascii=False, allow_nan=False), encoding='utf-8')
    print(f'  load_profile written to {OUT.relative_to(ROOT)}')
    write_load_file('TUR', year, s, source, note, 'UTC+3')


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description='Türkiye load profile from EPİAŞ real-time consumption')
    ap.add_argument('--year', type=int, required=True)
    run(ap.parse_args().year)
