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

  # Skip TUR, EPIAS and ENTSO-E (OWID and Comtrade, then reconciliation and national sources):
  python tools/build_all.py --ca-only

Pipelines:
  TUR     — TEİAS XLS -> supply/TUR.json + trade/TUR.json
  EPIAS   — EPIAS Transparency Platform (eptr2) -> market/TUR.json
            Requires [api_tokens] epias_username/epias_password in config/api_tokens.ini
  OWID    — OWID/Ember CSV -> supply/{ISO3}.json for its default list (Africa and others;
            Central Asia left out since lot 4, Eastern Africa since lot 5, Southern Africa since
            lot 6: see centralasia_national.py, eapp_national.py and sapp_national.py)
  Comtrade — UN Comtrade HS 2716 API -> trade/{ISO3}.json for its default list (Central
             Asia, Eastern and Southern Africa left out since lots 4 to 6). Requires [api_tokens]
             comtrade key in config/api_tokens.ini
  Reconcile — checks every supply/{ISO3}.json against Ember, replaces
             incomplete ENTSO-E series, refreshes Ember ones, writes docs/SUPPLY_QA.md
  IND     — runs after Reconcile: CEA and CERC tables (data-source/raw/IND/) ->
            peak and grid demand added to supply/IND.json (Ember series untouched),
            trade/IND.json by fiscal year
  Europe and Black Sea — runs after Reconcile: eurostat_supply.py (generation and demand
            for 36 countries; capacity for ISL, ALB), eurostat_trade.py (trade/{ISO3}.json,
            32 countries), europe_national.py (CHE, GBR, DEU, MDA, UKR, KOS, ALB, BIH, MNE;
            tariffs for CHE and GBR), blacksea_national.py (ARM, AZE, GEO; tariffs for ARM
            and AZE), southasia_national.py (PAK, BGD, LKA, MDV, AFG, NPL, BTN; fiscal years
            labelled), centralasia_national.py (KAZ, TKM, KGZ, TJK, UZB; tariffs for all
            five), eapp_national.py (Eastern Africa Power Pool and Madagascar; flows between
            members from EAPP's quarterly bulletins, data-source/raw/EAPP/eapp_flows.csv),
            sapp_national.py (Southern African Power Pool: ZAF, ZWE, ZMB, BWA, MOZ, MWI, NAM,
            LSO, SWZ, AGO; fiscal years labelled), all
            from data-source/raw/<ISO3>/, then europe_peaks.py (grid operators' annual peaks,
            data-source/raw/<ISO3>/<iso3>_peak.csv)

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
    owid_pipeline,
    comtrade_pipeline,
    entsoe_supply_pipeline,
    reconcile_supply,
    ind_pipeline,
    eurostat_supply,
    eurostat_trade,
    europe_national,
    blacksea_national,
    southasia_national,
    centralasia_national,
    eapp_national,
    sapp_national,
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

        print('=== OWID pipeline ===')
        owid_pipeline.run()
        print()

        print('=== Comtrade pipeline ===')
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

    # Europe and the Black Sea (data review lots 1 and 2): Eurostat generation and demand
    # for the countries it covers, Eurostat trade by partner, then national sources
    # (Switzerland, United Kingdom, Germany, Moldova, Ukraine, Kosovo, Albania, Bosnia,
    # Montenegro; Armenia, Georgia, Azerbaijan), South Asia, Central Asia, Eastern and Southern
    # Africa (lots 3 to 6), then grid operators' peaks. Eurostat responses are cached in data-source/raw/EUROSTAT/
    # and fetched (no token) when missing.
    print('=== Europe, Black Sea, South and Central Asia, Eastern and Southern Africa: Eurostat and national sources ===')
    eurostat_supply.run()
    eurostat_trade.run(sorted(eurostat_trade.COUNTRIES), check=False)
    europe_national.run()
    blacksea_national.run()
    southasia_national.run()
    centralasia_national.run()
    eapp_national.run()
    sapp_national.run()
    europe_peaks.run()
    print()

    print('=== Briefing notes check ===')
    check_notes.main([])
    print()

    print('Done.')
