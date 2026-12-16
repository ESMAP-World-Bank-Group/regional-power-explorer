"""
India's measured daily load profile, from Grid-India's daily reports.

Grid-India (the national load despatch centre) publishes a "Daily PSP Report"
for each day, whose sheet "TimeSeries" gives all-India demand met every 15
minutes (instantaneous SCADA values). This script, for one calendar year:

  1. lists the reports through Grid-India's file API and downloads the Excel
     version of each day into data-source/raw/IND/grid_india_psp/ (not committed);
  2. reads the 96 values of each day and averages them to clock hours (IST);
  3. writes data-source/raw/IND/gridindia_demand_met_hourly_<year>.csv;
  4. checks each day's 15-minute maximum against the "Maximum Demand Met During
     the Day" printed in the same report, and each month's maximum against CEA's
     monthly peak met (cea_peak_monthly.csv);
  5. writes the top-level "load_profile" of public/data/supply/IND.json, with
     the method of entsoe_load_profile.py (average of every Monday-to-Friday hour).

Grid-India's site answers only from Indian IP addresses (a VPN exit in India works).

Usage:
  python tools/pipelines/gridindia_load_profile.py --year 2025
"""
from __future__ import annotations

import argparse
import csv
import json
import re
import sys
import time
import urllib.request
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
from entsoe_load_profile import profile, write_load_file  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / 'data-source' / 'raw' / 'IND'
DL = RAW / 'grid_india_psp'
OUT = ROOT / 'public' / 'data' / 'supply' / 'IND.json'
API = 'https://webapi.grid-india.in/api/v1/file'
CDN = 'https://webcdn.grid-india.in/'
UA = {'User-Agent': 'Mozilla/5.0'}
TZ = 'Asia/Kolkata'


def _fy(year: int, month: int) -> str:
    start = year if month >= 4 else year - 1
    return f'{start}-{str(start + 1)[2:]}'


def list_reports(year: int) -> dict[str, dict]:
    """{'dd.mm.yy': file record} for every day of the year, Excel versions only,
    the latest upload when a day was re-issued."""
    months = [(year, m) for m in range(1, 13)] + [(year + 1, 1)]   # 31 Dec is published in January
    out = {}
    for y, m in months:
        body = json.dumps({'_source': 'GRDW', '_type': 'DAILY_PSP_REPORT',
                           '_fileDate': _fy(y, m), '_month': f'{m:02d}'}).encode()
        req = urllib.request.Request(API, data=body, headers={**UA, 'Content-Type': 'application/json'})
        recs = json.loads(urllib.request.urlopen(req, timeout=60).read())['retData'] or []
        for r in recs:
            t = (r.get('Title_') or '').strip()
            mt = re.match(r'(\d{2})\.(\d{2})\.(\d{2})', t)
            if not mt or not re.search(r'\.xlsx?$', r.get('FilePath') or '', re.I):
                continue
            if int(mt.group(3)) != year % 100:
                continue
            key = mt.group(0)
            if key not in out or r['Id'] > out[key]['Id']:
                out[key] = r
        time.sleep(0.3)
    return out


def download(rec: dict) -> Path:
    DL.mkdir(parents=True, exist_ok=True)
    path = DL / Path(rec['FilePath']).name
    if not path.exists():
        url = CDN + rec['FilePath']   # already URL-encoded by Grid-India
        path.write_bytes(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90).read())
        time.sleep(0.3)
    return path


def read_day(path: Path, day: pd.Timestamp) -> tuple[pd.Series, float | None]:
    """15-minute demand met (MW) of one report, and the day's maximum it prints."""
    x = pd.ExcelFile(path)
    ts = x.parse('TimeSeries', header=None)
    hdr = next(i for i in range(10) if str(ts.iloc[i, 0]).strip().upper() == 'TIME')
    col = next(c for c in ts.columns if 'DEMAND MET' in str(ts.iloc[hdr, c]).upper()
               and 'NET' not in str(ts.iloc[hdr, c]).upper())
    vals = {}
    for _, row in ts.iloc[hdr + 1:].iterrows():
        m = re.match(r'^(\d{1,2}):(\d{2})', str(row[0]).strip())
        if m and pd.notna(pd.to_numeric(row[col], errors='coerce')):
            vals[day + pd.Timedelta(hours=int(m.group(1)), minutes=int(m.group(2)))] = float(row[col])
    printed = None
    mop = x.parse(x.sheet_names[0], header=None)
    for _, row in mop.iterrows():
        cells = [str(v) for v in row.tolist()]
        if any('Maximum Demand Met During the Day' in c for c in cells):
            nums = [pd.to_numeric(v, errors='coerce') for v in row.tolist()]
            nums = [n for n in nums if pd.notna(n) and n > 1000]
            printed = nums[-1] if nums else None   # the All India column is the last
            break
    return pd.Series(vals, dtype=float), printed


def run(year: int) -> None:
    reports = list_reports(year)
    days = pd.date_range(f'{year}-01-01', f'{year}-12-31', freq='D')
    missing = [d.strftime('%d.%m.%y') for d in days if d.strftime('%d.%m.%y') not in reports]
    print(f'{len(reports)} daily reports listed; missing days: {missing or "none"}')
    series, checks = [], []
    for d in days:
        key = d.strftime('%d.%m.%y')
        if key not in reports:
            continue
        s, printed = read_day(download(reports[key]), d)
        if len(s) < 90:
            print(f'  {key}: only {len(s)} quarter-hours')
        if len(s):
            series.append(s)
        checks.append((d.date(), s.max() if len(s) else None, printed))
    q = pd.concat(series).sort_index()
    q = q[~q.index.duplicated(keep='first')]
    hourly = q.groupby(q.index.floor('h')).mean()

    RAW.mkdir(parents=True, exist_ok=True)
    with open(RAW / f'gridindia_demand_met_hourly_{year}.csv', 'w', encoding='utf-8', newline='\n') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['hour_start_ist', 'demand_met_mw'])
        for t, v in hourly.items():
            w.writerow([t.strftime('%Y-%m-%d %H:%M'), round(v)])

    # Checks: the 15-minute maximum cannot exceed the printed daily maximum, and
    # should come close to it; each month's printed maximum against CEA.
    above = [(d, a, b) for d, a, b in checks if a and b and a > b + 1]
    gaps = [100 * (b - a) / b for d, a, b in checks if a and b]
    print(f'days whose 15-minute max exceeds the printed max: {len(above)}')
    if gaps:
        print(f'printed daily max above the 15-minute max: median {pd.Series(gaps).median():.2f}%, '
              f'max {max(gaps):.2f}%')
    cea = {r['month']: int(r['peak_met_mw']) for r in csv.DictReader(open(RAW / 'cea_peak_monthly.csv', encoding='utf-8'))}
    for m in range(1, 13):
        key = f'{year}-{m:02d}'
        pm = [b for d, a, b in checks if b and d.month == m]
        if pm and key in cea:
            print(f'  {key}: Grid-India max printed {max(pm):,.0f} MW, CEA peak met {cea[key]:,} MW '
                  f'({100 * (max(pm) - cea[key]) / cea[key]:+.2f}%)')

    hourly.index = hourly.index.tz_localize(TZ)
    weekday, stats = profile(hourly, year)
    print(f'IND {year}: {stats}')
    if weekday is None:
        print('  not written: incomplete year')
        return
    publish(year, hourly, weekday)


def publish(year: int, hourly: pd.Series, weekday: list[float]) -> None:
    # Checks behind these figures (coverage, match with CEA's peaks): data-source/sources/IND.yaml.
    source, note = 'Grid-India, daily reports', 'All-India demand met, Indian time (UTC+5:30).'
    supply = json.loads(OUT.read_text(encoding='utf-8'))
    supply['load_profile'] = {'source': source, 'year': year, 'unit': 'MW', 'note': note, 'weekday': weekday}
    OUT.write_text(json.dumps(supply, indent=2, ensure_ascii=False, allow_nan=False), encoding='utf-8')
    print(f'  load_profile written to {OUT.relative_to(ROOT)}')
    write_load_file('IND', year, hourly, source, note, 'UTC+5:30')


def from_cache(year: int) -> None:
    """Rebuild the published files from the committed hourly CSV (no Grid-India access needed)."""
    df = pd.read_csv(RAW / f'gridindia_demand_met_hourly_{year}.csv')
    hourly = pd.Series(df['demand_met_mw'].values,
                       index=pd.to_datetime(df['hour_start_ist']).dt.tz_localize(TZ), dtype=float)
    weekday, stats = profile(hourly, year)
    print(f'IND {year} (from the hourly CSV): {stats}')
    if weekday is not None:
        publish(year, hourly, weekday)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description="India load profile from Grid-India's daily reports")
    ap.add_argument('--year', type=int, required=True)
    ap.add_argument('--from-cache', action='store_true',
                    help='rebuild from data-source/raw/IND/gridindia_demand_met_hourly_<year>.csv, without downloading')
    a = ap.parse_args()
    from_cache(a.year) if a.from_cache else run(a.year)
