"""
Hourly load from ENTSO-E, and the measured daily load profile derived from it.

For each country, fetches one calendar year of "Actual Total Load" (A65) from
the ENTSO-E Transparency Platform and writes:

  public/data/load/<ISO3>.json   one row of 24 hourly values (MW, local clock
                                 hours) per day; read by the Load tab (day views,
                                 download)
  public/data/supply/<ISO3>.json top-level "load_profile": {source, year, unit,
                                 note, weekday[24]}

Average weekday = mean of every Monday-to-Friday hour of the year, public
holidays included. Quarter-hourly series are averaged to hourly first. On the
autumn clock change the repeated hour is averaged. A year with less than 90% of
its hours is not used; below 98% the note gives the share reported.

Cleaning (counts printed, details in docs/data-review/sources/HOURLY_LOAD.md):
zero or negative hours are dropped, and so are isolated one-hour spikes (below
half or above twice both neighbours). Multi-hour events are kept: the Iberian
blackout of 28 April 2025 is real.

The supply file's generation and capacity blocks are left untouched
(reconcile_supply.py may replace those; a top-level key survives it).

The yearly figures (energy, hourly maximum, coverage) are printed so they can
be compared with national statistics. They are not published: ENTSO-E load is
not the national demand definition used in the explorer (see DATA_LINEAGE.md).

Not covered: GBR (not reported to ENTSO-E since 2021; see neso_load_profile.py),
TUR (not on ENTSO-E; see epias_load_profile.py), ISL and UKR (no 2025 data),
MKD (the series reported is load net of distributed solar, near zero at midday
in summer, with whole days at zero).

Raw responses are cached in data-source/raw/ENTSOE/load_<area>_<year>.csv
(not committed). Token: env var API_TOKEN_ENTSOE or config/api_tokens.ini.

Usage:
  python tools/pipelines/entsoe_load_profile.py --year 2025
  python tools/pipelines/entsoe_load_profile.py --year 2025 --countries FRA DEU
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
from entsoe_supply_pipeline import _load_token  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
SUPPLY = ROOT / 'public' / 'data' / 'supply'
LOAD = ROOT / 'public' / 'data' / 'load'
RAW = ROOT / 'data-source' / 'raw' / 'ENTSOE'
MIN_COVERAGE = 0.90

# ISO3 -> (ENTSO-E area, local time zone). Country areas, not bidding zones, so
# that DEU, DNK, ITA, NOR and SWE are national totals.
AREAS = {
    'ALB': ('AL', 'Europe/Tirane'),     'AUT': ('AT', 'Europe/Vienna'),
    'BEL': ('BE', 'Europe/Brussels'),   'BGR': ('BG', 'Europe/Sofia'),
    'BIH': ('BA', 'Europe/Sarajevo'),   'CHE': ('CH', 'Europe/Zurich'),
    'CYP': ('CY', 'Asia/Nicosia'),      'CZE': ('CZ', 'Europe/Prague'),
    'DEU': ('DE', 'Europe/Berlin'),     'DNK': ('DK', 'Europe/Copenhagen'),
    'ESP': ('ES', 'Europe/Madrid'),     'EST': ('EE', 'Europe/Tallinn'),
    'FIN': ('FI', 'Europe/Helsinki'),   'FRA': ('FR', 'Europe/Paris'),
    'GEO': ('GE', 'Asia/Tbilisi'),      'GRC': ('GR', 'Europe/Athens'),
    'HRV': ('HR', 'Europe/Zagreb'),     'HUN': ('HU', 'Europe/Budapest'),
    'IRL': ('IE', 'Europe/Dublin'),     'ITA': ('IT', 'Europe/Rome'),
    'LTU': ('LT', 'Europe/Vilnius'),    'LUX': ('LU', 'Europe/Luxembourg'),
    'LVA': ('LV', 'Europe/Riga'),       'MDA': ('MD', 'Europe/Chisinau'),
    'MNE': ('ME', 'Europe/Podgorica'),  'NLD': ('NL', 'Europe/Amsterdam'),
    'NOR': ('NO', 'Europe/Oslo'),       'POL': ('PL', 'Europe/Warsaw'),
    'PRT': ('PT', 'Europe/Lisbon'),     'ROU': ('RO', 'Europe/Bucharest'),
    'SRB': ('RS', 'Europe/Belgrade'),   'SVK': ('SK', 'Europe/Bratislava'),
    'SVN': ('SI', 'Europe/Ljubljana'),  'SWE': ('SE', 'Europe/Stockholm'),
}

# Countries whose summer weekday load dips at midday well below the evening
# (June-July 2025, mean of 12-15h under 85% of 19-22h): part of the rooftop
# solar is probably not counted in the load reported.
ROOFTOP_GAP = {'HUN', 'MDA', 'ROU', 'SVN'}


def fetch_load(area: str, year: int, tz: str) -> pd.Series:
    """Hourly load (MW) for one calendar year in local time, from cache or the API."""
    cache = RAW / f'load_{area}_{year}.csv'
    if cache.exists():
        s = pd.read_csv(cache, index_col=0).iloc[:, 0]
        s.index = pd.to_datetime(s.index, utc=True)
    else:
        from entsoe import EntsoePandasClient
        client = EntsoePandasClient(api_key=_load_token())
        start = pd.Timestamp(f'{year}-01-01', tz=tz)
        end = pd.Timestamp(f'{year + 1}-01-01', tz=tz)
        df = client.query_load(area, start=start, end=end)
        s = (df['Actual Load'] if isinstance(df, pd.DataFrame) else df).astype(float)
        RAW.mkdir(parents=True, exist_ok=True)
        s.to_csv(cache)
        s.index = pd.to_datetime(s.index, utc=True)
    s = s.tz_convert(tz)
    s = s[(s.index >= pd.Timestamp(f'{year}-01-01', tz=tz)) & (s.index < pd.Timestamp(f'{year + 1}-01-01', tz=tz))]
    # Quarter-hourly or hourly: average to clock hours.
    return s.resample('h').mean().dropna()


def clean(hourly: pd.Series) -> tuple[pd.Series, dict]:
    """Drop zero/negative hours and isolated one-hour spikes. Returns the series and counts."""
    s = hourly[hourly > 0]
    zeros = len(hourly) - len(s)
    step = pd.Timedelta('1h')

    def neighbours(x):
        return x.reindex(x.index - step).to_numpy(), x.reindex(x.index + step).to_numpy()

    # Against both neighbours, or the only one there is next to a gap. Dips
    # first, then peaks against what is left, so a valid hour between two
    # bad ones is kept.
    prev, nxt = neighbours(s)
    lo = s.to_numpy() < 0.5 * np.fmin(prev, nxt)
    s = s[~lo]
    prev, nxt = neighbours(s)
    hi = s.to_numpy() > 2 * np.fmax(prev, nxt)
    s = s[~hi]
    return s, {'zero_or_negative': int(zeros), 'spikes': int(lo.sum() + hi.sum())}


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


def write_load_file(iso: str, year: int, hourly, source: str, note: str, timezone: str) -> None:
    """public/data/load/<ISO3>.json: one row of 24 hourly values (MW, local clock
    hours) per day of the year, null where nothing was reported. Read by the Load
    tab (day views, download). One day per line keeps diffs readable. A clock hour
    that occurs twice (autumn clock change) gets the mean of both."""
    dates = [t.strftime('%Y-%m-%d') for t in hourly.index]
    hours = [t.hour for t in hourly.index]
    by = pd.Series(list(hourly.values)).groupby([dates, hours]).mean().to_dict()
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


def write_supply_profile(iso: str, year: int, weekday: list, source: str, note: str) -> None:
    """Top-level load_profile in public/data/supply/<ISO3>.json; other keys untouched."""
    path = SUPPLY / f'{iso}.json'
    supply = json.loads(path.read_text(encoding='utf-8'))
    supply['load_profile'] = {'source': source, 'year': year, 'unit': 'MW', 'note': note, 'weekday': weekday}
    path.write_text(json.dumps(supply, indent=2, ensure_ascii=False, allow_nan=False), encoding='utf-8')
    print(f'  {iso}: load_profile written to {path.relative_to(ROOT)}')


def note_for(iso: str, coverage: float) -> str:
    parts = ['Local time.']
    if iso in ROOFTOP_GAP:
        parts.append('Part of rooftop solar is probably not counted.')
    if coverage < 0.98:
        parts.append(f'{coverage:.0%} of hours reported.')
    return ' '.join(parts)


def run(year: int, countries: list[str]) -> None:
    for iso in countries:
        area, tz = AREAS[iso]
        hourly, removed = clean(fetch_load(area, year, tz))
        weekday, stats = profile(hourly, year)
        print(f'{iso} {year}: {stats}; removed {removed}')
        if weekday is None:
            print(f'  {iso}: not written (coverage {stats["coverage"]:.1%} or incomplete hours)')
            continue
        source, note = 'ENTSO-E Transparency Platform, actual total load', note_for(iso, stats['coverage'])
        write_load_file(iso, year, hourly, source, note, tz)
        write_supply_profile(iso, year, weekday, source, note)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('--year', type=int, required=True)
    ap.add_argument('--countries', nargs='+', default=list(AREAS))
    a = ap.parse_args()
    run(a.year, a.countries)
