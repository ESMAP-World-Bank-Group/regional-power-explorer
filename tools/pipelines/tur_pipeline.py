"""
Türkiye supply + trade pipeline, from TEİAŞ's annual statistics
("Türkiye Elektrik Üretim-İletim İstatistikleri",
https://www.teias.gov.tr/turkiye-elektrik-uretim-iletim-istatistikleri).

Reads from data-source/raw/TUR/ (TEİAŞ file numbers; 2025 edition):
  teias_63_generation.xls   file 63: gross generation by primary source (GWh), from 2000
  teias_64_renewables.xlsx  file 64: renewable generation, wind and geothermal apart (GWh)
  teias_9_capacity.xls      file 9:  installed capacity by source, end of year (MW), from 2006
  teias_26_demand.xls       file 26: instantaneous and hourly peak load (MW), from 1980
  teias_33_peak_times.xlsx  file 33: date and time of the peaks, from 2017
  teias_47_balance.xls      file 47: generation, imports and exports by country, gross demand, 1996-2011
  teias_48_balance.xlsx     file 48: the same, 2012 onwards

Every year in the files is used: a new TEİAŞ edition needs no code change.
Each table is checked against the others (see _check) and the run stops on a
mismatch.

Outputs:
  public/data/supply/TUR.json  (keys country, generation, capacity, peak; any
                                other top-level key, e.g. load_profile, is kept)
  public/data/trade/TUR.json

Definitions (TEİAŞ footnotes and "TANIMLAR 2025"):
  Gross generation: measured at the generator terminals, all plants including
    autoproducers and unlicensed (mostly rooftop solar) plants.
  Gross demand = electricity requirement = apparent consumption
               = gross generation + imports - exports (the explorer's definition).
  Peak load: instantaneous peak of the interconnected system.

Corrections to TEİAŞ's own tables (December 2026 review):
  - Gross demand is read from files 47-48, not file 26: file 26 prints gross
    generation in its demand column for 2020 and 2025 (306,703 instead of
    306,109 GWh; 366,920 instead of 364,830 GWh). Files 47-48, file 60 and
    the 2025 monthly report agree with gen + imports - exports.
  - Trade is read from files 47-48 (annual table by country) instead of a CSV
    compiled from the monthly files 86-92. The monthly export file puts 372 GWh
    of 2015 exports under "Turkmenistan-(Iran)"; file 48 puts them under Iraq,
    which the monthly files themselves do elsewhere (row-label slips in file 87).
"""
import json
import math
import re
import warnings
from pathlib import Path

import pandas as pd

warnings.filterwarnings('ignore')

ROOT = Path(__file__).resolve().parents[2]
RAW  = ROOT / 'data-source' / 'raw' / 'TUR'
OUT_SUPPLY = ROOT / 'public' / 'data' / 'supply' / 'TUR.json'
OUT_TRADE  = ROOT / 'public' / 'data' / 'trade'  / 'TUR.json'
FIRST_YEAR = 2000


def _num(v) -> float:
    """Cell as a number; blank, NaN or text count as 0."""
    try:
        f = float(str(v).strip())
        return 0.0 if math.isnan(f) else f
    except Exception:
        return 0.0


def _r(v):
    try:
        f = float(v)
        return None if math.isnan(f) else round(f, 1)
    except Exception:
        return None


def _year_rows(path, year_col):
    """Rows of a TEİAŞ sheet whose year column holds a 4-digit year, keyed by year."""
    raw = pd.ExcelFile(path).parse(0, header=None)
    out = {}
    for _, row in raw.iterrows():
        s = str(row[year_col]).strip()
        if re.fullmatch(r'\d{4}', s):
            out[int(s)] = row
    return out


# ─── Generation (files 63 and 64) ─────────────────────────────────────────────
# File 63: col 1=YEARS, 5=total coal, 10=total liquid fuels, 11=natural gas,
#          12=renewables+waste+waste heat, 14=hydro, 15=geothermal+wind, 16=solar, 17=total
# File 64: col 1=YEARS, 5=geothermal, 6=wind
def _build_generation():
    g63 = _year_rows(RAW / 'teias_63_generation.xls', 1)
    g64 = _year_rows(RAW / 'teias_64_renewables.xlsx', 1)
    records = []
    for year, row in sorted(g63.items()):
        if year < FIRST_YEAR:
            continue
        geo, wind = _num(g64[year][5]), _num(g64[year][6])
        combined = _num(row[15])
        # Both tables round to 0.1 GWh before 2015, so allow half a GWh.
        if abs(geo + wind - combined) > 0.5:
            raise ValueError(f'{year}: file 64 geothermal + wind {geo + wind:.1f} != file 63 {combined:.1f}')
        records.append({
            'year':       year,
            'Coal':       _num(row[5]),
            'Gas':        _num(row[11]),
            'Hydro':      _num(row[14]),
            'Wind':       wind,
            'Geothermal': geo,
            'Solar':      _num(row[16]) or None,
            'Other':      _num(row[12]) + _num(row[10]),
            'total':      _num(row[17]),
        })
    return pd.DataFrame(records).set_index('year')


# ─── Capacity (file 9) ────────────────────────────────────────────────────────
# col 2=YEARS, 3=hard coal (incl. imported coal and asphaltite), 4=lignite,
# 5=liquid fuels, 6=natural gas, 7=renewables+waste, 9=solid+liquid multi-fuel,
# 10=liquid+gas multi-fuel, 13=hydro, 14=geothermal, 15=wind, 16=solar
def _build_capacity():
    records = []
    for year, row in sorted(_year_rows(RAW / 'teias_9_capacity.xls', 2).items()):
        if year < 2006:
            continue
        # File 9's footnote (***): for 2006 and 2007 the geothermal column
        # includes wind, so those two years are shown as one combined fuel.
        combined = year <= 2007
        records.append({
            'year':            year,
            'Coal':            _num(row[3]) + _num(row[4]),
            'Gas':             _num(row[6]) + _num(row[10]),
            'OtherThermal':    _num(row[5]) + _num(row[7]) + _num(row[9]),
            'Hydro':           _num(row[13]),
            'Geothermal':      None if combined else (_num(row[14]) or None),
            'Wind':            None if combined else (_num(row[15]) or None),
            'Wind+Geothermal': (_num(row[14]) + _num(row[15])) if combined else None,
            'Solar':           _num(row[16]) or None,
        })
    return pd.DataFrame(records).set_index('year')


# ─── Peak (files 26 and 33) ───────────────────────────────────────────────────
# File 26: col 1=YEARS, 3=instantaneous peak (MW), 4=hourly peak (MW).
# File 33: row "TOPLAM" = instantaneous peak by year, row "Ani Puant Zamanı" = "(dd.mm.yyyy) - hh:mm".
def _build_peak():
    f26 = _year_rows(RAW / 'teias_26_demand.xls', 1)
    peaks = {y: _num(r[3]) for y, r in f26.items() if y >= FIRST_YEAR}
    raw33 = pd.ExcelFile(RAW / 'teias_33_peak_times.xlsx').parse(0, header=None)
    header = next(r for _, r in raw33.iterrows() if str(r[2]).strip().isdigit())
    years33 = {c: int(str(header[c]).strip()) for c in raw33.columns[2:] if str(header[c]).strip().isdigit()}
    label = raw33[1].astype(str).str.strip()
    total = raw33[label == 'TOPLAM'].iloc[0]
    times = raw33[label.str.startswith('Ani Puant Zaman')].iloc[0]
    dates = {}
    for c, y in years33.items():
        if abs(_num(total[c]) - peaks.get(y, 0)) > 0.5:
            raise ValueError(f'{y}: file 33 peak {_num(total[c])} != file 26 {peaks.get(y)}')
        m = re.match(r'\((\d{2})\.(\d{2})\.(\d{4})\)\s*-\s*(\d{1,2}:\d{2})', str(times[c]).strip())
        if not m or int(m.group(3)) != y:
            raise ValueError(f'{y}: cannot read peak time "{times[c]}"')
        dates[y] = f'{m.group(3)}-{m.group(2)}-{m.group(1)} {m.group(4)}'
    years = sorted(peaks)
    return years, [_r(peaks[y]) for y in years], [dates.get(y) for y in years]


# ─── Balance and trade (files 47 and 48) ──────────────────────────────────────
# Header row (English): YEARS, THERMAL, HYDRO, ..., TOTAL (generation), then the
# import countries and TOTAL, the export countries and TOTAL, then gross demand.
PARTNER = {'BULGARIA': 'Bulgaria', 'GREECE': 'Greece', 'AZERBAIJAN': 'Azerbaijan', 'GEORGIA': 'Georgia',
           'SYRIA': 'Syria', 'IRAN': 'Iran', 'IRAQ': 'Iraq'}
TRADE_NOTE = ('Flows as TEİAŞ records them at each border. Georgia\'s own statistics show '
              '1.3 TWh of exports to Türkiye in 2023, against 4.7 TWh here: most of the gap is '
              'power from Azerbaijan carried through Georgia (2.1 TWh to Türkiye in Azerbaijan\'s '
              'statistics). Iran includes power from Turkmenistan carried through Iran; Azerbaijan '
              'is the Nakhchivan border. 2020 exports to Bulgaria and Syria are from TEİAŞ\'s '
              'monthly file 88: the annual table puts both in Syria\'s column. A blank in '
              'TEİAŞ\'s tables reads as 0.')


def _balance_table(path):
    raw = pd.ExcelFile(path).parse(0, header=None)
    hdr_i = next(i for i, v in raw[1].astype(str).items() if v.strip() == 'YEARS')
    hdr = [str(v).strip().upper() for v in raw.iloc[hdr_i]]
    totals = [c for c, h in enumerate(hdr) if h == 'TOTAL']        # generation, imports, exports
    gen_total_c, imp_total_c, exp_total_c = totals[0], totals[1], totals[2]
    demand_c = next(c for c in range(exp_total_c + 1, len(hdr)) if 'GWH' in hdr[c])
    imp_cols = {c: PARTNER[hdr[c]] for c in range(gen_total_c + 1, imp_total_c) if hdr[c] in PARTNER}
    exp_cols = {c: PARTNER[hdr[c]] for c in range(imp_total_c + 1, exp_total_c) if hdr[c] in PARTNER}
    out = {}
    for _, row in raw.iloc[hdr_i + 1:].iterrows():
        s = str(row[1]).strip()
        if not re.fullmatch(r'\d{4}', s):
            continue
        out[int(s)] = {
            'gen': _num(row[gen_total_c]),
            'imp_total': _num(row[imp_total_c]), 'exp_total': _num(row[exp_total_c]),
            'demand': _num(row[demand_c]),
            'imports': {p: _num(row[c]) for c, p in imp_cols.items()},
            'exports': {p: _num(row[c]) for c, p in exp_cols.items()},
        }
    return out


# Where TEİAŞ's annual table (file 48) disagrees with its own monthly files and
# with the neighbour's data. Each fix keeps the year's export total unchanged.
TRADE_FIXES = [
    # File 48 puts the 2020 exports to Bulgaria in Syria's column (327.571 =
    # 325.987 + 1.584). The monthly export file 88 splits them, and ENTSO-E
    # records 324.8 GWh from Türkiye on the Bulgarian side.
    (2020, 'exports', {'Bulgaria': 325.987, 'Syria': 1.584}),
]


def _build_balance():
    bal = {**_balance_table(RAW / 'teias_47_balance.xls'), **_balance_table(RAW / 'teias_48_balance.xlsx')}
    for year, flow, values in TRADE_FIXES:
        before = sum(bal[year][flow].values())
        bal[year][flow].update(values)
        if abs(sum(bal[year][flow].values()) - before) > 0.01:
            raise ValueError(f'{year} {flow}: fix changes the total')
    for y, b in bal.items():
        imp, exp = sum(b['imports'].values()), sum(b['exports'].values())
        # File 92's TOTAL omits Syria in some years, so the country sum is the reference.
        if abs(imp - b['imp_total']) > 0.1 or abs(exp - b['exp_total']) > 0.1:
            print(f'  [tur] {y}: country sum differs from TEİAŞ total '
                  f'(imports {imp:.1f} vs {b["imp_total"]:.1f}, exports {exp:.1f} vs {b["exp_total"]:.1f})')
        if abs(b['gen'] + imp - exp - b['demand']) > 1.0:
            raise ValueError(f'{y}: generation + imports - exports != gross demand in files 47-48')
    return bal


def _check(gen, bal):
    """File 63's total must equal the balance table's generation, year by year."""
    for y in gen.index:
        if y in bal and abs(gen.loc[y, 'total'] - bal[y]['gen']) > 1.0:
            raise ValueError(f'{y}: file 63 total {gen.loc[y, "total"]:.1f} != files 47-48 {bal[y]["gen"]:.1f}')


# ─── Build and write JSONs ────────────────────────────────────────────────────
def run():
    gen = _build_generation()
    cap = _build_capacity()
    bal = _build_balance()
    _check(gen, bal)
    peak_years, peak_values, peak_dates = _build_peak()

    gen_years = gen.index.tolist()
    supply = json.loads(OUT_SUPPLY.read_text(encoding='utf-8')) if OUT_SUPPLY.exists() else {}
    supply.update({
        "country": "Turkiye",
        "generation": {
            "source": "TEİAŞ annual statistics, files 63 and 64 (generation) and 47-48 (gross demand)",
            "unit": "GWh",
            "note": "Gross generation of all plants, including autoproducers and unlicensed solar.",
            "demand_note": "Gross generation plus imports minus exports, calendar year (TEİAŞ gross demand).",
            "years": gen_years,
            "fuels": {
                f: [_r(v) for v in gen[f]]
                for f in ('Coal', 'Gas', 'Hydro', 'Wind', 'Geothermal', 'Solar', 'Other')
            },
            "demand": [_r(bal[y]['demand']) if y in bal else None for y in gen_years],
        },
        "capacity": {
            "source": "TEİAŞ annual statistics, file 9 (installed capacity, end of year)",
            "unit": "MW",
            "note": ("Multi-fuel plants are counted under gas (liquid and gas) or other thermal (solid and liquid). "
                     "TEİAŞ reports wind and geothermal together for 2006 and 2007."),
            "years": cap.index.tolist(),
            "fuels": {f: [_r(v) for v in cap[f]] for f in cap.columns},
        },
        # Top level, with its own source: see src/utils/supplyPeak.js.
        "peak": {
            "source": "TEİAŞ annual statistics, files 26 and 33 (peak load)",
            "note": "Highest instantaneous load of the interconnected system in the year.",
            "unit": "MW",
            "years": peak_years,
            "values": peak_values,
            "dates": peak_dates,
        },
    })
    if not any(peak_dates):
        del supply['peak']['dates']

    OUT_SUPPLY.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT_SUPPLY, 'w', encoding='utf-8') as f:
        json.dump(supply, f, indent=2, ensure_ascii=False, allow_nan=False)
    print(f'TUR supply -> {OUT_SUPPLY}')

    years = sorted(bal)
    partners = {}
    for flow in ('imports', 'exports'):
        names = sorted({p for y in years for p, v in bal[y][flow].items() if round(v, 1)},
                       key=lambda p: -sum(bal[y][flow].get(p, 0) for y in years))
        partners[flow] = {p: [round(bal[y][flow].get(p, 0.0), 1) for y in years] for p in names}
    trade = {
        "country": "Turkiye",
        "unit": "GWh",
        "source": "TEİAŞ annual statistics, files 47-48 (imports and exports by country) and 88 (2020 exports)",
        "note": TRADE_NOTE,
        "years": years,
        "imports": partners['imports'],
        "exports": partners['exports'],
    }
    OUT_TRADE.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT_TRADE, 'w', encoding='utf-8') as f:
        json.dump(trade, f, indent=2, ensure_ascii=False, allow_nan=False)
    print(f'TUR trade  -> {OUT_TRADE}')


if __name__ == '__main__':
    run()
