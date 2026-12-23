"""
Annual peak load for European, Black Sea, South Asian, Central Asian, Eastern African and
Southern African countries, as published by each grid operator or regulator (data review lots 1
to 6, docs/data-review/LOT1_EUROPE.md to LOT6_SAPP.md). Writes the top-level `peak` block of public/data/supply/<ISO3>.json
(read by src/utils/supplyPeak.js), which reconcile_supply.py leaves alone.

Input: data-source/raw/<ISO3>/<iso3>_peak.csv (year, mw, when_local, source), one series
and one definition per country, transcribed from the reports cited in each row.

Definitions differ between operators (hourly or quarter-hour, gross or net of plants' own
use, whole system or transmission only), so each series carries its own note and series
are never added together. ENTSO-E's hourly load statistics are not used for peaks: they
hold isolated bad hours (Switzerland 15,866 MW on 30 April 2025, Estonia 1,607 MW,
Bosnia 16,591 MW in 2021), and leave out plants' own use where operators include it.
Exception: Norway, from ENTSO-E's monthly hourly load values, which equal every peak
Statnett has published (2016, 2021, 2024). Finland and Sweden publish winter peaks; each is
filed under the year of its date (a winter that peaked in December leaves the next year
empty). A country whose operator publishes no peak (Netherlands, North Macedonia, Ukraine
since 2022, Armenia) has none.

Usage:
  python tools/pipelines/europe_peaks.py
"""
from __future__ import annotations

import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RAW = ROOT / 'data-source' / 'raw'
SUPPLY = ROOT / 'public' / 'data' / 'supply'

GROSS = "Gross (plants' own use included)"
META = {   # ISO3: (source, note)
    'ALB': ('ERE, annual report', 'Hourly.'),
    'AUT': ('E-Control', 'Public grid, pumping excluded.'),
    'BEL': ('Elia open data, total load', 'Quarter-hour, highest in Elia\'s data.'),
    'CHE': ('Swissgrid', 'Quarter-hour, losses and pumping included.'),
    'DEU': ('Bundesnetzagentur', 'General-supply grid, losses included.'),
    'DNK': ('Danish Energy Agency, from Energinet data', 'Both price zones together.'),
    'ESP': ('REE', 'Peninsula only, hourly.'),
    'FIN': ('Fingrid', 'Peak of the winter season, filed under the year it fell in. Hourly.'),
    'FRA': ('RTE', 'Gross consumption.'),
    'GBR': ('NESO, historic demand data', 'Great Britain, national demand, half-hourly. Embedded generation excluded.'),
    'IRL': ('EirGrid', 'Ireland only, quarter-hour.'),
    'ISL': ('Landsnet', 'Transmission grid infeed.'),
    'ITA': ('Terna', 'Hourly.'),
    'LUX': ('ILR', 'Quarter-hour, Creos and Sotel grids.'),
    'MLT': ('REWS, from Enemalta', 'System demand.'),
    'NOR': ('ENTSO-E power statistics (Statnett data)', 'Highest hour of the year.'),
    'PRT': ('REN', 'Mainland, public grid.'),
    'SWE': ('Svenska kraftnät', 'Peak of the winter season, filed under the year it fell in. Hourly.'),
    'BIH': ('DERK and NOS BiH', 'Hourly.'),
    'CYP': ('TSO Cyprus, annual reports', 'With an estimate of rooftop solar.'),
    'CZE': ('ERÚ, yearly report on the power system', f'{GROSS}, quarter-hour.'),
    'EST': ('Elering, hourly consumption data', 'Highest hour of the year.'),
    'GRC': ('IPTO (ADMIE), monthly energy bulletins', 'Hourly, interconnected system.'),
    'HRV': ('HOPS', 'Hourly.'),
    'HUN': ('MEKH and MAVIR, statistical data', f'{GROSS}, quarter-hour.'),
    'KOS': ('ERO, from KOSTT data', 'Hourly.'),
    'LTU': ('Litgrid', 'Hourly.'),
    'LVA': ('AST', 'Hourly.'),
    'MDA': ('Moldelectrica, technical-economic indicators', 'Maximum load reported by the grid operator.'),
    'MNE': ('CGES, business reports', 'Hourly.'),
    'POL': ('PSE, annual report on the power system', f'{GROSS}, working days.'),
    'SRB': ('EMS', 'Hourly, without Kosovo.'),
    'SVK': ('SEPS, yearbooks', f'{GROSS}, hourly.'),
    'SVN': ('ELES, annual reports', 'Hourly offtake from the transmission grid.'),
    # lot 2 (Black Sea)
    'BGR': ('ESO EAD, statistical pocketbooks', f'{GROSS}, hourly.'),
    'ROU': ('Transelectrica, annual reports', "Hourly, net of plants' own use."),
    'GEO': ('GNERC, activity report 2025 (annex 4)', 'System peak load.'),
    # lot 3 (South Asia); Pakistan's fiscal-year peak is written by southasia_national.py
    'BGD': ('PGCB, monthly reports', 'Maximum generation, imports included.'),
    'LKA': ('CEB, Statistical Digests', 'Night maximum demand.'),
    'BTN': ('BPC, annual reports', 'Domestic system, heavy industry included.'),
    # lot 4 (Central Asia); no annual peak published for the other four
    'KAZ': ('KEGOC; Ministry of Energy for 2019', 'Maximum consumption of the unified power system; 2021-2022 with crypto mining curtailed.'),
    # lot 5 (EAPP); Ethiopia's and Egypt's fiscal-year peaks are written by eapp_national.py
    'KEN': ('EPRA, statistics reports', 'Interconnected system; 2023-2025 the higher of two half-year peaks.'),
    'RWA': ('RURA, statistics reports', 'Highest of the quarterly system peaks; day not published.'),
    'BDI': ('REGIDESO, annual report 2016', 'Evening peak of the interconnected grid; no later year published.'),
    'LBY': ('GECOL, via AUE to 2018 and the statistics bureau', 'Maximum load served on the public network; Med-TSO put summer 2023 peak demand at up to 10,100 MW. 2019-2021 not published.'),
    'TZA': ('Ministry of Energy (TANESCO data); Economic Survey', 'Main grid; 2025 as of December.'),
    'UGA': ('ERA, electricity sector reports', 'Maximum system demand, exports included.'),
    'SDN': ('EAPP, Sudan country profile', 'Annual peak reported by Sudan to EAPP for 2022; later returns are estimates or blank.'),
    # lot 6 (SAPP); the fiscal-year peaks of Lesotho, Eswatini, Botswana and Namibia are written by
    # sapp_national.py
    'ZAF': ('NTCSA (system operator), weekly system status reports', 'RSA contracted demand: renewables and interrupted load included, rooftop solar and load shed not. Hour not published.'),
    'MOZ': ('EDM, business plans', 'Integrated peak of the EDM systems; the Mozal smelter, supplied by Eskom, is not included. Date not published.'),
    'ZMB': ('ZESCO, integrated reports; ERB, energy sector reports', 'System maximum demand, held down by load shedding in most years. 2016 and 2023 not published.'),
}


def run() -> None:
    for iso, (source, note) in sorted(META.items()):
        path = RAW / iso / f'{iso.lower()}_peak.csv'
        if not path.exists():
            print(f'{iso}: no peak table')
            continue
        with open(path, encoding='utf-8') as f:
            rows = sorted(csv.DictReader(f), key=lambda r: int(r['year']))
        sup_path = SUPPLY / f'{iso}.json'
        supply = json.loads(sup_path.read_text(encoding='utf-8'))
        supply['peak'] = {
            'source': source, 'note': note, 'unit': 'MW',
            'years': [int(r['year']) for r in rows],
            'values': [round(float(r['mw'])) for r in rows],
            'dates': [r['when_local'] or None for r in rows],
        }
        sup_path.write_text(json.dumps(supply, indent=2, ensure_ascii=False, allow_nan=False), encoding='utf-8')
        print(f"{iso}: peak {rows[0]['year']}-{rows[-1]['year']}, latest {rows[-1]['mw']} MW")


if __name__ == '__main__':
    run()
