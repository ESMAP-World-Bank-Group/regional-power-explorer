"""
Run all country data pipelines and regenerate public/data/ JSON files.

Usage:
  conda activate gams_env

  # All pipelines (ENTSO-E is slow on first run, fast thereafter):
  python tools/build_all.py

  # Skip ENTSO-E (quick local-file pipelines only):
  python tools/build_all.py --no-entsoe

  # ENTSO-E only, specific countries:
  python tools/build_all.py --entsoe-only BG RO GR

  # Central Asia only (OWID + Comtrade + enrichments):
  python tools/build_all.py --ca-only

Pipelines:
  TUR     — TEİAS XLS -> supply/TUR.json + trade/TUR.json
  AZE     — SSC XLS + CSV -> supply/AZE.json + trade/AZE.json
  GEO     — ESCO PDFs + TYNDP xlsx -> supply/GEO.json
  ARM     — OWID/Ember + IEA/Armstat + ESCO PDFs -> supply/ARM.json + trade/ARM.json
  EPIAS   — EPIAS Transparency Platform (eptr2) -> market/TUR.json
            Requires [api_tokens] epias_username/epias_password in config/api_tokens.ini
  OWID    — OWID/Ember CSV -> supply/{ISO3}.json for any country list
            Default countries: KAZ UZB KGZ TJK TKM
  UZB     — SIAT JSONs -> enriches supply/UZB.json with capacity (MW)
            Runs after OWID pipeline.
  Comtrade — UN Comtrade HS 2716 API -> trade/{ISO3}.json for any country list
             Requires [api_tokens] comtrade key in config/api_tokens.ini
  Reconcile — checks every supply/{ISO3}.json against Ember, replaces
             incomplete ENTSO-E series, refreshes Ember ones, writes docs/SUPPLY_QA.md
  IND     — runs after Reconcile: CEA and CERC tables (data-source/raw/IND/) ->
            peak and grid demand added to supply/IND.json (Ember series untouched),
            trade/IND.json by fiscal year
  Europe  — runs after Reconcile: eurostat_supply.py (generation for ALB, KOS, MKD, BIH;
            capacity for ISL, ALB), eurostat_trade.py (trade/{ISO3}.json, 30 countries),
            europe_national.py (CHE, GBR, DEU, MDA, UKR, KOS, ALB, BIH, MNE from
            data-source/raw/<ISO3>/; tariffs for CHE and GBR), europe_peaks.py
            (grid operators' annual peaks, data-source/raw/<ISO3>/<iso3>_peak.csv)

Run by hand, not here (they need the network or a token):
  eurostat_tariffs.py    — Eurostat retail prices -> tariffs.json, per country
  entsoe_load_profile.py — ENTSO-E hourly load -> load/{ISO3}.json and load_profile in supply/{ISO3}.json (34 countries)
  neso_load_profile.py   — NESO half-hourly demand -> load/GBR.json and supply/GBR.json load_profile
  eia_load_profile.py    — EIA-930 US48 hourly demand -> load/USA.json and supply/USA.json load_profile
  epias_load_profile.py  — EPİAŞ real-time consumption -> load_profile in supply/TUR.json
  gridindia_load_profile.py — Grid-India daily reports (Indian IP needed) -> load_profile in supply/IND.json
  ENTSO-E — ENTSO-E API -> entsoe/{ISO3}.json (fuel detail); trade/{ISO3}.json only where that file is still ENTSO-E's
             First run ~30-60 min; subsequent runs use cached CSVs (instant).
             Cache: data-source/raw/ENTSOE/  (gitignored)
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

from pipelines import (
    tur_pipeline,
    epias_pipeline,
    aze_pipeline,
    geo_pipeline,
    arm_pipeline,
    owid_pipeline,
    uzb_pipeline,
    comtrade_pipeline,
    entsoe_supply_pipeline,
    reconcile_supply,
    ind_pipeline,
    eurostat_supply,
    eurostat_trade,
    europe_national,
    europe_peaks,
)
import check_notes

if __name__ == '__main__':
    args = sys.argv[1:]
    no_entsoe    = '--no-entsoe'   in args
    entsoe_only  = '--entsoe-only' in args
    ca_only      = '--ca-only'     in args
    entsoe_countries = [a for a in args if not a.startswith('--')] or None

    if not entsoe_only:
        if not ca_only:
            print('=== TUR pipeline ===')
            tur_pipeline.run()
            print()
            print('=== EPIAS pipeline (TUR market prices) ===')
            epias_pipeline.run()
            print()
            print('=== AZE pipeline ===')
            aze_pipeline.run()
            print()
            print('=== GEO pipeline ===')
            geo_pipeline.run()
            print()
            print('=== ARM pipeline ===')
            arm_pipeline.run()
            print()

        print('=== OWID pipeline (Central Asia) ===')
        owid_pipeline.run()
        print()

        print('=== UZB enrichment (SIAT capacity) ===')
        uzb_pipeline.run()
        print()

        print('=== Comtrade pipeline (Central Asia) ===')
        comtrade_pipeline.run()
        print()

    if not no_entsoe and not ca_only:
        print('=== ENTSO-E pipeline ===')
        entsoe_supply_pipeline.run(iso2_filter=entsoe_countries)
        print()

    # Last: check every supply file against Ember and repair what the source
    # pipelines left incomplete (see tools/pipelines/reconcile_supply.py).
    print('=== Supply reconciliation (Ember check) ===')
    reconcile_supply.run()
    print()

    # National figures added on top of the Ember series (top-level keys, which
    # reconcile_supply.py does not touch).
    print('=== IND pipeline (CEA peak and grid demand, CERC trade) ===')
    ind_pipeline.run()
    print()

    # Europe (data review lot 1): Eurostat where Ember is proven wrong, Eurostat trade by
    # partner, then national sources (Switzerland, United Kingdom, Germany, Moldova,
    # Ukraine, Kosovo, Albania, Bosnia, Montenegro). Eurostat responses are cached in
    # data-source/raw/EUROSTAT/ and fetched (no token) when missing.
    print('=== Europe: Eurostat supply and trade, national sources ===')
    eurostat_supply.run()
    eurostat_trade.run(sorted(eurostat_trade.COUNTRIES), check=False)
    europe_national.run()
    europe_peaks.run()
    print()

    print('=== Briefing notes check ===')
    check_notes.main()
    print()

    print('Done.')
