# Pilot: Türkiye and India (16 December 2026)

Source inventories: [sources/TUR.md](sources/TUR.md), [sources/IND.md](sources/IND.md).
Registries: `data-source/sources/TUR.yaml`, `data-source/sources/IND.yaml`.

## Changes for every country

| Change | Before | Now |
|---|---|---|
| Peak demand (Load tab, Supply tab, assistant) | Estimated where not published: annual demand at a 55% load factor (India ~432 GW against 250 GW measured) | Published peak only, with its year, date and source (`src/utils/supplyPeak.js`); none otherwise |
| Daily load profile (Load tab) | One European shape for all 39 ENTSO-E countries, Türkiye included | The country's measured profile (`load_profile`, average weekday of a full year) or none |
| Demand label | "Demand (grid)" | "Demand", with its definition on hover (generation plus net imports) |
| EPİAŞ yearly figures (Market tab) | Each daily run overwrote the year with its own few weeks: 2026 day-ahead mean 61.0 instead of 46.5 USD/MWh; 2021 517.6 instead of 508.1 TL/MWh | Rolled up from the daily block (`epias_pipeline.py`); 2017 (two months) dropped. The live file corrects itself on the next daily run after deployment |
| Tariffs | One file-level year and source, "approximate"; an "average" of residential and industrial | Per-country year and source where sourced (Eurostat for Türkiye); the meaningless average removed |
| Fiscal-year trade files | Not supported | Labelled by period ("2024-25"), left out of regional sums of calendar years |

## Türkiye

Source: TEİAŞ annual statistics, 2025 edition (the page used before was dead).

- **2025 added:** generation 366.9 TWh, gross demand 364.8 TWh, capacity 123.3 GW,
  instantaneous peak 60.4 GW on 28 July 2025 at 15:00. 2000-2024 values are unchanged.
- **Wind and geothermal separated** (file 64), checked against file 63's combined column.
- **Errors in TEİAŞ's own tables, corrected:**
  - Gross demand 2020 and 2025: file 26 prints generation in the demand column. Demand now
    comes from files 47-48 (306,109 instead of 306,703 GWh for 2020), which equal
    generation + imports - exports every year.
  - Exports 2020: file 48 puts the 326 GWh to Bulgaria in Syria's column. The monthly file
    88 and ENTSO-E's Bulgarian data (324.8 GWh) give Bulgaria.
  - Exports 2015: 372 GWh are Iraq in file 48 and "Turkmenistan via Iran" in file 88; file
    48 kept (Iraq was the regular buyer, Turkmenistan via Iran is implausible).
- **Trade** now comes from TEİAŞ's annual table by country (files 47-48, 1996-2025)
  instead of a hand-compiled CSV, which had dropped Iran before 2001 and filed Iran's
  flows under Turkmenistan. Partners are borders: Georgia includes power carried through
  Georgia (TEİAŞ 4.7 TWh from Georgia in 2023 against 1.3 TWh in Georgia's statistics).
- **Tariffs:** Eurostat 2025, 71 USD/MWh residential and 93 industrial (were 85 and 70,
  unsourced).
- **Country note** realigned on 2025.
- **Checks:** Bulgaria and Greece borders agree with ENTSO-E within 1%. GEM's map layer is
  close to TEİAŞ for coal, gas and wind and below it for small hydro and distributed
  solar (plant-size thresholds). OpenStreetMap shows Akkuyu as operating; it is under
  construction (to fix in OpenStreetMap).
- **Daily load profile** from EPİAŞ real-time consumption, 2025 (the Black Sea project's
  EPİAŞ account): 8,760 hours, daily means equal to the market file, highest hour equal
  to TEİAŞ's hourly peak (59,504 MW). Türkiye is not in ENTSO-E's load data.
- **Capacity 2006-2007:** TEİAŞ reports wind and geothermal together; shown as one fuel.

## India

- **Annual series stay on Ember.** Ember includes captive plants, like the explorer, and
  matches CEA's utilities-plus-captive totals within 0.5%. Fuel differences (solar,
  bioenergy, oil, coal and hydro capacity) are listed in `IND.yaml`; none has an official
  replacement on the same definition.
- **Peak added:** highest monthly peak met of each calendar year (CEA): 249.9 GW in May
  2024, 242.5 GW in June 2025, 270.8 GW in May 2026 (January to October).
- **Grid demand added beside annual demand:** CEA energy requirement by fiscal year,
  1,707 TWh in FY2025-26, against Ember's 2,083 TWh for calendar 2025 (captive use and
  losses explain the gap).
- **Trade file created** (there was none): net flow by neighbour and fiscal year,
  FY2013-14 to FY2024-25 (CERC Table-35, from Grid-India). Exports to Bangladesh probably
  leave out the Godda plant's own line: to check in the South Asia lot.
- **Tariff removed:** no all-India average exists (CEA tariff book, March 2026); the
  earlier figure had no source.
- **Daily load profile** from Grid-India's daily reports for 2025 (15-minute all-India
  demand met; downloaded through a VPN exit in India, as Grid-India answers only Indian
  addresses). 99.1% of the hours; every month's maximum equals CEA's peak met (10 months
  exactly, the other two within 0.03%).

## Verification

A second, independent pass re-read every changed figure from the primary files (about
1,400 values: TEİAŞ files 9, 26, 33, 47, 48, 63, 64, 88 and 92; Eurostat and ECB
re-fetched; all 94 CEA monthly peak reports; the 11 CEA energy reports; CERC Table-35).
The raw TEİAŞ files in the repo are byte-identical to the 2025 edition.

- All values match their source, except the 2020 exports to Bulgaria and Syria, which
  deliberately follow the monthly file 88 (confirmed by ENTSO-E) instead of file 48.
- Labels fixed after the check: the trade source now names file 88; 2006-2007 geothermal
  capacity includes wind; India's peak excludes supply to Bangladesh; India's gross
  flows are partly published (CEA General Review); three sentences of the Türkiye note
  (coal share, 2025 exports, "other thermal").
- Information: Bulgaria's 2015 exports to Türkiye are 3,440 GWh in ENTSO-E against 4,842
  in TEİAŞ (probably an ENTSO-E gap, lot 1). In 2022, 151 GWh imported from Iran match
  151 GWh exported to Nakhchivan month by month (transit).
