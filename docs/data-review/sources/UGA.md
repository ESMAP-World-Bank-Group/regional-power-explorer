# Uganda: official electricity statistics 2015-2025

**Decisions in the explorer (21 December 2026), where they differ from the text below:**

- Tariffs shown as set, the note saying the VAT treatment is not stated. Peak: maximum system demand, exports included, 2018 in December (ESI 2019) and 2025 added. 2022 imports by partner from ERA's workbook (Kenya 21.3, Rwanda 6.8).



## 1. Summary

| Block | Coverage | Source | Status |
|---|---|---|---|
| Generation by fuel | 2015-2025 | ERA Generation Statistics workbook (quarterly, by plant), checked against ERA ESI Performance Reports | Complete. Matches the ERA report tables for 2015-2017 and 2019-2024 to 0.1 GWh. 2025 is the sum of the four 2025 quarters (no annual report yet) |
| Capacity by fuel | 2015-2025, year end | Same workbook, sheet "Capacity"; totals checked against ERA reports | Complete. Totals match ERA for 2015-2024 |
| Balance | 2015-2024 | ERA generation, UETCL imports and exports, UETCL transmission losses (all from ERA reports) | No national consumption figure is published. 2025 trade not yet published |
| Trade by partner | 2015-2024 | ERA ESI reports: UETCL sales to KPLC, TANESCO, Rwanda, SNEL; UETCL purchases from KPLC and Rwanda | Complete for 2015-2024. 2025 not published (FY 2024/25 total only) |
| Peak demand | 2017-2024 | ERA ESI reports; UETCL annual report (fiscal years) | 2015, 2016 and calendar 2025 not published |
| Tariffs 2025 | full year | ERA quarterly tariff schedules (Umeme Q1, UEDCL Q2-Q4) | Complete. VAT treatment not stated by ERA |
| FX and taxes | 2025 | Bank of Uganda series via UBOS; VAT Act | See `UGA_fx_tax.md` |

**Main findings.**

- **Ember 2024 is 11% below ERA.** ERA generation was 6,788.5 GWh in 2024; the explorer shows 6,033 GWh (Ember). Ember keeps hydro flat at 4,980-5,000 GWh in 2022-2024. ERA hydro rose from 4,983 to 5,981 GWh, as Karuma (600 MW) and Achwa came online. In 2025 ERA generation reached 8,022 GWh.
- **The Kenya-Uganda flow in the explorer is reversed.** Uganda is a net exporter to Kenya in every year 2015-2024. ERA shows Uganda's sales to Kenya of 132-303 GWh a year (2020-2024) against purchases from Kenya of 14-42 GWh. The explorer's "Kenya to Uganda" values (292.5, 324.8, 255.0, 218.76 GWh in 2021-2024) are close to Uganda's exports to Kenya. The EAPP bulletins confirm the direction for 2024 ("Kenya ← Uganda", see `EAPP_flows.csv` of this lot).
- **Exports to Tanzania are missing from the explorer.** Uganda sold 61-173 GWh a year to TANESCO (2015-2024), more than to Kenya in 2024. Small sales to DR Congo (about 2 GWh a year) are also missing.

## 2. Definitions

**Generation.** ERA's "energy generated to the grid" (ESI 2024, section 1.3). It is the output that grid-connected plants licensed by ERA report each quarter to the ERA database. It covers large hydro, small hydro, solar PV, thermal and bagasse cogeneration plants. It excludes off-grid plants (for example WENRECO's Nyagak I until 2024, Kalangala, Kisiizi, Bwindi) and plants for own use only (GM Sugar, Hoima Sugar, Kamuli Sugar). ERA does not say whether the figures are gross or net of plant auxiliaries.

- **Hydro**: large plus small hydro.
- **Bioenergy**: ERA "Bagasse" (sugar mill cogeneration).
- **Solar**: ERA "Solar PV" (grid plants only, no rooftop).
- **Oil & Other Fossil**: ERA "Thermal". The two plants (Namanve/Jacobsen and Electromaxx) burn heavy fuel oil (ERA Statistical Bulletin 2010-2017, p.2; ESI 2019 Figure 4 "Thermal (HFO)").
- **Basis change for bagasse.** Up to 2023, a sugar plant's "generated" energy equals what it sold to UETCL (it is export to the grid only). From 2024 some plants report total output, including their own use. Kakira: 242.6 GWh generated against 123.7 GWh sold in 2024. Kinyara and SCOUL show the same in 2024-2025. This is why ERA bagasse jumps from 234 GWh (2023) to 609 GWh (2024).

**Imports and exports.** UETCL holds the licence for import and export and is the single buyer. Imports are UETCL purchases from Kenya Power (KPLC) and from Rwanda. Exports are UETCL sales to KPLC (Kenya), TANESCO (Tanzania), Rwanda (REG, now EUCL) and SNEL (DR Congo). Both directions are reported separately (gross). Part of the Tanzania sales comes from Kikagati, a plant on the border (UETCL data in UBOS table A.57 show "Tanzania Export-Kikagati"). There is no trade with South Sudan.

**Consumption.** Neither ERA nor UBOS publishes a national consumption or final demand figure. The explorer's demand (generation + imports - exports) can be built from the published items. Losses in `UGA_balance.csv` are UETCL transmission losses only.

**Capacity.** Installed capacity at year end ("in operation by December"), all purposes: grid, own use and grid, own use, off-grid. ERA's technology labels: Hydro Electricity, Bagasse Electricity, Biomass, Solar PV, Thermal Electricity. Bioenergy = Bagasse + Biomass.

**Peak.** ERA's "Maximum Peak demand (Domestic + Exports)": the highest system demand in the year, including exports, from UETCL system summaries. ERA also gives a "Domestic Peak Demand" without exports from 2020.

**Fiscal year.** UETCL and ERA annual reports use July to June. All ERA ESI Performance Reports and the workbook are by calendar year. The workbook is quarterly, so calendar years are complete.

## 3. Sources

### 3.1 Electricity Regulatory Authority (ERA), era.go.ug

All saved under `data-source/raw/UGA/ERA/`.

**(a) Generation Statistics workbook, Q3 2026 edition.** Quarterly generation and sales by plant, 2009 Q1 to 2026 Q3, and installed capacity by plant and year, 2000-2026. Sheet notes: "Source: ERA ESI database"; "Statistics reported here are subject to monthly revisions up to six months after original publication".

- URL: https://www.era.go.ug/media/2026/12/Generation_Statistics_-Q3_2026_261126.xlsm, listed on https://www.era.go.ug/energy-generated-to-the-national-grid/.
- Saved as `Generation_Statistics_-Q3_2026_261126.xlsm` (macro file; read with openpyxl, macros not run).
- Used: sheet "Energy Generated (MWh)" (rows by year and quarter, one column per plant, D to AZ); sheet "Energy Sold to UETCL (MWh)"; sheet "Capacity" (Technology, Classification, Plant Name, Purpose, Year, Installed Capacity).

**(b) ESI Performance Reports (calendar year).** Listed on https://www.era.go.ug/sector-performance-reports/ and https://www.era.go.ug/esi-statistical-bulletin/.

| Report | URL | Saved as | Tables used |
|---|---|---|---|
| The 2024 ESI Performance Report | https://www.era.go.ug/wp-content/uploads/2026/02/THE-2024-ESI-PERFORMANCE-REPORT.pdf | `THE-2024-ESI-PERFORMANCE-REPORT.pdf` | At a glance PDF p.9; Table 1 and 2 PDF p.11; Table 3 PDF p.13; section 2.1 PDF p.14; Table 4 PDF p.17; Table 5 PDF p.18; Appendix 1 PDF pp.39-41; Appendix 2 PDF pp.42-43; Appendix 3 PDF p.44; Appendix 4 PDF pp.44-46 (appendix page numbers restart at 0) |
| ESI Performance Report 2023 | https://www.era.go.ug/download/electricity-supply-industry-performance-report-for-the-year-2023/?wpdmdl=7469 | `ERA_ESI_Performance_Report_2023.pdf` | Table 2 PDF p.10; Table 3 PDF p.11; section 3.2 PDF p.13; Table 4 PDF p.16; Table 5 PDF p.17; Appendix 2 PDF pp.45-46; Appendix 3 PDF p.47; Appendix 4 PDF pp.47-48 |
| ESI Performance Report 2022 | https://www.era.go.ug/download/electricity-supply-industry-performance-report-for-the-year-2022/?wpdmdl=2322 | `ERA_ESI_Performance_Report_2022.pdf` | highlights PDF p.8; section 3.2 PDF p.14; Table 2 PDF p.17; Appendix 2 PDF p.54; Appendix 3 PDF pp.55-56 |
| ESI Performance Report 2021 | https://www.era.go.ug/download/electricity-supply-industry-performance-report-for-the-year-2021/?wpdmdl=2323 | `ERA_ESI_Performance_Report_2021.pdf` | highlights PDF p.10; section 3.2 PDF p.15 |
| ESI Annual Performance Report 2020 | https://www.era.go.ug/download/esi-annual-performance-report-2020/?wpdmdl=2077 | `ERA_ESI_Annual_Performance_Report_2020.pdf` | highlights PDF p.8; section 3.2 PDF p.13 |
| ESI Performance Report 2019 | https://www.era.go.ug/download/electricity-supply-industry-performance-report-2019/?wpdmdl=2076 | `ERA_ESI_Performance_Report_2019.pdf` | section 3.2 PDF p.11; Table 1 PDF p.14; Table 2 PDF p.15; Table 3 PDF p.17; Appendix 2 PDF pp.53-54; Appendix 3 PDF p.54 |
| ESI Performance 2018 Full Report | https://www.era.go.ug/download/esi-performance-2018-full-report/?wpdmdl=2074 | `ERA_ESI_Performance_2018_Full_Report.pdf` | Executive summary PDF p.7; PDF p.22; Appendix 1 PDF p.52; Appendix 2 PDF p.53; Appendix 3 PDF p.54 |

**(c) Tariff schedules 2025** (listed on https://www.era.go.ug/tariff-schedules/), saved under `ERA/tariffs/`. Each is one page, Table 1.

- Umeme, Q1 (January-March) 2025, dated 3 January 2025: https://www.era.go.ug/wp-content/uploads/2025/05/20250103_ScheduleEnduserTariffsQ12025.pdf, `ERA_Schedule_Umeme_Q1_2025.pdf`.
- UEDCL, Q2 (April-June) 2025, dated 1 April 2025: https://www.era.go.ug/wp-content/uploads/2025/05/20250401_ERATariffScheduleQ2-1-1.pdf, `ERA_Schedule_UEDCL_Q2_2025.pdf`.
- UEDCL, Q3 (July-September) 2025, dated 2 July 2025: https://www.era.go.ug/download/schedule-of-end-user-electricity-tariffs-to-be-charged-by-uganda-electricity-distribution-company-limited-uedcl-in-the-third-quarter-july-to-september-of-the-year-2025/?wpdmdl=7342, `ERA_Schedule_UEDCL_Q3_2025.pdf`.
- UEDCL, Q4 (October-December) 2025, dated 29 September 2025: https://www.era.go.ug/wp-content/uploads/2025/10/ERA-Tariff-Schedule-Oct-Dec-2025_.pdf, `ERA_Schedule_UEDCL_Q4_2025.pdf`.
- For context: Umeme Q4 2024 (`ERA_Schedule_Umeme_Q4_2024.pdf`) and UEDCL Q1 2026 (`ERA_Schedule_UEDCL_Q1_2026.pdf`).

**(d) Main Grid Tariff Review Reports** (listed on https://www.era.go.ug/quarterly-tariff-review-reports/), saved under `ERA/tariffs/`.

- Q1 2025 (REP/25/025/035, 2025-01-23): sections 8.7 (PDF p.59) and 10.1 (PDF pp.64-65). `ERA_MainGrid_Tariff_Review_Q1_2025.pdf`.
- Q2 2025 (2025-05-27): sections 8.1 (PDF p.63), 10.1-10.2 (PDF pp.67-69), Table 20 (PDF p.83). https://www.era.go.ug/wp-content/uploads/2025/10/Quarter-2-2025-Tariff-Review-Report-Publication_Reviewed.pdf, `ERA_MainGrid_Tariff_Review_Q2_2025.pdf`.
- Q4 2025 (REP/25/026/052, 2025-09-26): section 3.1, PDF p.14. `ERA_MainGrid_Tariff_Review_Q4_2025.pdf`.
- Q1 2026 (REP/25/026/054): section 2.1, PDF p.13. `ERA_MainGrid_Tariff_Review_Q1_2026.pdf`.
- Q2 and Q3 2026: monthly peaks for 2026, not used. `ERA_MainGrid_Tariff_Review_Q2_2026.pdf`, `ERA_Tariff_Review_Q3_2026.pdf`.

**(e) Read but not used for values:** ERA Statistical Bulletin "An Abstract of Commercial Performance 2010-2017" (`ERA_Statistical_Bulletin.pdf`; charts without data labels, used only for the HFO statement); ESI Report 2018-2019 (`ERA_ESI_Report_2018-2019.pdf`, 4-page summary); ERA Annual Reports FY 2014/15, 2015/16, 2016/17 (`ERA/annual_reports/`); `Detailed-Statistics.xlsx` (mini-grid operators KIS and WENRECO only).

### 3.2 Uganda Bureau of Statistics (UBOS)

- **Statistical Abstract 2025** (October 2026), chapter 9.1 and appendix tables A.54-A.57, PDF pp.130-131 and 274-278. https://www.ubos.org/wp-content/uploads/publications/10_2026Statistical_Abstract_2025_October_2026.pdf. Saved as `UBOS/10_2026Statistical_Abstract_2025_October_2026.pdf`. Tables A.56 and A.57 reproduce UETCL purchases and sales by company for 2020-2024 (source: UETCL). Used as a cross-check only.
- **Key Economic Indicators, 140th Issue** (Oct-Dec 2025): Table 19 (exchange rates, PDF p.32) and Table 42 (UETCL purchases by month, 2015-2025, PDF p.56). https://www.ubos.org/wp-content/uploads/publications/04_2026KEI-140th-Issue-Q4-2025-26-Oct-Dec.pdf. Saved as `UBOS/04_2026KEI-140th-Issue-Q4-2025-26-Oct-Dec.pdf`.

### 3.3 Uganda Electricity Transmission Company (UETCL)

- **UETCL Annual Report FY 2024/2025** (period ended 30 June 2025), PDF pp.13-16 (printed pp.11-14). Linked from https://uetcl.go.ug/2026/03/30/uetcl-annual-report-for-the-period-ended-30th-june-2025/ to a public Google Drive file (id 1DnxOja6UjkTQBCk-gSMNIMzcJ-w2CZQQ). Saved as `UETCL/UETCL_Annual_Report_FY2024-25.pdf`.

### 3.4 Uganda Revenue Authority (URA)

- **Domestic Tax Laws of Uganda**, compilation of July 2021 (VAT Act Cap. 349 and the VAT (Rate of Tax) Order 2005). https://ura.go.ug/wp-content/uploads/2023/08/10580_DT_LAWS_JULY_2021.pdf. Saved as `URA/10580_DT_LAWS_JULY_2021.pdf`.

## 4. The series

### 4.1 Generation (GWh), ERA

| Year | Hydro | Bagasse | Solar PV | Thermal (HFO) | Total | Same as ERA table |
|---|---|---|---|---|---|---|
| 2015 | 3,070.7 | 162.3 | 0.0 | 88.7 | 3,321.7 | ESI 2018 App. 1 |
| 2016 | 3,287.1 | 177.6 | 3.7 | 66.3 | 3,534.7 | ESI 2018 App. 1 |
| 2017 | 3,441.4 | 149.8 | 23.0 | 242.0 | 3,856.2 | ESI 2018 App. 1 |
| 2018 | 3,646.6 | 206.5 | 32.6 | 207.3 | 4,093.0 | revised; ESI 2018 App. 1 has 4,084.5 |
| 2019 | 4,031.8 | 196.8 | 80.6 | 105.6 | 4,414.8 | ESI 2023 Table 3 |
| 2020 | 4,082.7 | 188.3 | 89.6 | 58.1 | 4,418.8 | ESI 2024 Table 3 |
| 2021 | 4,334.3 | 281.7 | 100.7 | 52.3 | 4,769.1 | ESI 2024 Table 3 |
| 2022 | 4,982.9 | 363.2 | 99.3 | 74.9 | 5,520.3 | ESI 2024 Table 3 |
| 2023 | 5,633.6 | 234.3 | 99.2 | 65.1 | 6,032.3 | ESI 2024 Table 3 |
| 2024 | 5,981.4 | 609.0 | 120.9 | 77.2 | 6,788.5 | ESI 2024 Table 3 |
| 2025 | 7,138.4 | 625.0 | 140.5 | 117.9 | 8,021.8 | no annual table yet (sum of Q1-Q4 2025) |

The 2018 revision: the workbook adds 8.5 GWh of hydro (Bujagali 1,654.9 against 1,647.4 GWh; Isimba 0.9 GWh of first energy; Nyamwamba 30.8 against 30.7 GWh).

### 4.2 Capacity (MW, year end, all purposes), ERA workbook

| Year | Hydro | Bioenergy (bagasse + biomass) | Solar PV | Thermal | Total | ERA published total |
|---|---|---|---|---|---|---|
| 2015 | 695.0 | 64.5 | 0.0 | 136.0 | 895.5 | 895.5 |
| 2016 | 695.0 | 64.5 | 0.0 | 136.0 | 895.5 | 895.5 |
| 2017 | 706.9 | 76.4 | 18.6 | 136.0 | 937.9 | 937.9 |
| 2018 | 744.3 | 96.2 | 41.8 | 101.6 | 984.0 | 983.9 |
| 2019 | 1,003.5 | 96.2 | 51.8 | 100.0 | 1,251.6 | 1,251.6 |
| 2020 | 1,010.0 | 96.2 | 61.9 | 100.0 | 1,268.2 | 1,268.2 |
| 2021 | 1,077.6 | 122.1 | 62.1 | 100.0 | 1,361.8 | 1,361.8 |
| 2022 | 1,099.7 | 136.3 | 67.9 | 100.0 | 1,403.9 | 1,403.9 |
| 2023 | 1,510.9 | 148.3 | 88.3 | 100.0 | 1,847.5 | 1,847.5 |
| 2024 | 1,715.1 | 149.3 | 88.3 | 100.0 | 2,052.7 | 2,052.7 |
| 2025 | 1,721.7 | 188.6 | 88.3 | 100.0 | 2,098.6 | not yet published |

Published totals: ESI 2024 Table 1 (PDF p.11). The 2023 and 2024 splits by technology match ESI 2023 Table 2 and ESI 2024 Table 2. Thermal 136 MW in 2015-2017 includes Electromaxx at 86 MW in the workbook. ERA's reports describe two 50 MW HFO plants, but the published totals include the 136 MW.

### 4.3 Trade (GWh), ERA: UETCL exports and imports

| Year | Exp. Kenya | Exp. Tanzania | Exp. Rwanda | Exp. DRC | Exp. total | Imp. Kenya | Imp. Rwanda | Imp. total | Net exports |
|---|---|---|---|---|---|---|---|---|---|
| 2015 | 55.7 | 61.4 | 2.7 | 2.3 | (122.1) | 44.7 | 3.8 | 48.5 | 73.6 |
| 2016 | 83.2 | 77.2 | 2.4 | 2.2 | (165.0) | 37.0 | 3.8 | 40.7 | 124.3 |
| 2017 | 225.9 | 79.2 | 9.3 | 2.5 | (316.9) | 9.6 | 3.8 | 13.4 | 303.5 |
| 2018 | 129.2 | 93.4 | 8.3 | 2.2 | (233.1) | 34.8 | 4.2 | 39.0 | 194.1 |
| 2019 | 208.1 | 81.1 | 7.5 | 2.5 | 299.2 | 16.2 | 4.3 | 20.5 | 278.7 |
| 2020 | 132.0 | 81.4 | 6.7 | 2.2 | 222.2 | 16.5 | 4.9 | 21.4 | 200.8 |
| 2021 | 282.8 | 99.9 | 8.0 | 1.8 | 392.6 | 18.2 | 5.7 | 23.9 | 368.7 |
| 2022 | 303.4 | 112.6 | 7.0 | 2.0 | 425.1 | 14.4 | 6.6 | 28.1 (sum 21.0) | 397.0 |
| 2023 | 249.5 | 141.6 | 91.3 | 2.5 | 484.8 | 33.7 | 7.6 | 41.2 | 443.6 |
| 2024 | 217.6 | 172.5 | 85.2 | 2.8 | 478.1 | 42.1 | 7.8 | 49.9 | 428.2 |

Export totals in brackets are sums of the four destinations; ERA does not print a total for 2015-2018. Net exports are computed here (exports total minus imports total). UETCL fiscal-year totals: exports 494.0 GWh in FY 2023/24 and 535.9 GWh in FY 2024/25 (UETCL Annual Report FY 2024/25, PDF p.16). That report gives only shares by partner for FY 2024/25: Kenya 42.4%, Tanzania 36.2%, Rwanda 21.4%, DRC 0.6%.

### 4.4 Balance (GWh)

| Year | Generation | Imports | Exports | Gen + imp - exp | UETCL transmission losses |
|---|---|---|---|---|---|
| 2015 | 3,321.7 | 48.5 | 122.1 | 3,248.1 | 126.5 |
| 2016 | 3,534.7 | 40.7 | 165.0 | 3,410.4 | 148.9 |
| 2017 | 3,856.2 | 13.4 | 316.9 | 3,552.7 | 151.2 |
| 2018 | 4,093.0 | 39.0 | 233.1 | 3,898.9 | 153.2 |
| 2019 | 4,414.8 | 20.5 | 299.2 | 4,136.1 | 156.0 |
| 2020 | 4,418.8 | 21.4 | 222.2 | 4,218.0 | 162.8 |
| 2021 | 4,769.1 | 23.9 | 392.6 | 4,400.4 | 206.4 |
| 2022 | 5,520.3 | 28.1 | 425.1 | 5,123.3 | 265.4 |
| 2023 | 6,032.3 | 41.2 | 484.8 | 5,588.7 | 288.3 |
| 2024 | 6,788.5 | 49.9 | 478.1 | 6,360.3 | 321.5 |

Losses 2015-2019: ESI 2019 Table 3. Losses 2020-2024: UETCL purchases minus sales (ESI 2024 Tables 4 and 5), computed here. The "gen + imp - exp" column is the explorer's demand definition, computed here; it is not a published consumption figure. For 2025, UETCL bought 7,793.2 GWh in total (UBOS KEI Table 42, "Source: Electricity Regulatory Authority"; label says "000 GWh" but the values are MWh). This total includes imports, and the 2025 trade split is not yet published.

### 4.5 Peak demand (MW)

| Year | Domestic + exports | When | Domestic only |
|---|---|---|---|
| 2017 | 625.27 | November 2017 | not given |
| 2018 | 644.79 | August 2018 (the 2019 report says 645.4 MW, December 2018) | not given |
| 2019 | 723.8 | December 2019 | not given |
| 2020 | 736.7 | December 2020 | 661.1 |
| 2021 | 794.0 | December 2021 | 705.0 |
| 2022 | 843.0 | December 2022 | 784.7 |
| 2023 | 987.83 | December 2023 | 867.9 |
| 2024 | 1,117.9 | December 2024 | 972.9 |
| FY 2023/24 | 1,029.9 (UETCL) | | 915.5 (chart label) |
| FY 2024/25 | 1,202.9 (UETCL) | | 1,044.2 |

No time of day is published. **Calendar 2025 is not published as an annual figure.** ERA's tariff review reports give pieces only: 1,287.43 MW on 29 July 2025 (Q4 2025 report, PDF p.14); 1,335.80 MW in September 2025 as the highest of November 2024 to October 2025 (Q1 2026 report, PDF p.13; domestic 1,157.24 MW). The Q2 2026 report has a chart of monthly peaks for July 2025 to February 2026 with labels up to 1,350.61 MW, but its text gives only January and February 2026. I did not derive an annual 2025 peak.

### 4.6 Tariffs 2025 (UGX/kWh, as published by ERA)

| Category | Q1 (Jan-Mar), Umeme | Q2-Q4 (Apr-Dec), UEDCL |
|---|---|---|
| Domestic 10.1: lifeline, first 15 kWh (only if the 6-month average is at most 100 kWh) | 250.0 | 250.0 |
| Domestic: 1-15 kWh if not eligible, and 16-80 kWh | 775.7 | 756.2 |
| Domestic: 81-150 kWh ("cooking tariff", every domestic customer) | 412.0 | 412.0 |
| Domestic: above 150 kWh | 775.7 | 756.2 |
| Large Industrial (Manufacturing) 30.1, Block 1, average (primary industry category) | 351.5 | 300.4 |
| Medium Industrial (Manufacturing) 20.1, average | 417.8 | 355.1 |
| Extra-Large Industrial 40, average | 299.1 | 203.6 |

A household using 300 kWh a month pays: 80 kWh at the domestic rate, 70 kWh at 412.0, and 150 kWh at the domestic rate. It is not eligible for the lifeline. Computed here for illustration: 207,251 UGX (Q1) and 202,766 UGX (Q2-Q4) before VAT and before the monthly service charge. That is 690.8 and 675.9 UGX/kWh, or 0.192 and 0.188 USD/kWh at 3,603 UGX/USD. With 18% VAT: 0.226 and 0.221 USD/kWh. The industrial rate (Code 30.1, Block 1) is 0.098 USD/kWh in Q1 and 0.083 USD/kWh from April, before VAT.

The tariff fell on 1 April 2025, when Umeme's concession ended and UEDCL took over ("weighted average reduction of 14 percent", Q2 2025 schedule). Q2, Q3 and Q4 2025 have identical rates.

## 5. Comparison with the explorer

### 5.1 Generation: ERA against the explorer (Ember, refreshed 20 December 2026), GWh

| Year | ERA total | Ember total | Diff | ERA hydro | Ember hydro | ERA bagasse | Ember bio | ERA solar | Ember solar | ERA thermal | Ember oil |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2015 | 3,321.7 | 3,550 | +6.9% | 3,070.7 | 3,090 | 162.3 | 350 | 0.0 | 30 | 88.7 | 80 |
| 2016 | 3,534.7 | 3,770 | +6.7% | 3,287.1 | 3,300 | 177.6 | 360 | 3.7 | 40 | 66.3 | 70 |
| 2017 | 3,856.2 | 3,780 | -2.0% | 3,441.4 | 3,440 | 149.8 | 210 | 23.0 | 60 | 242.0 | 70 |
| 2018 | 4,093.0 | 4,300 | +5.1% | 3,646.6 | 3,640 | 206.5 | 280 | 32.6 | 70 | 207.3 | 310 |
| 2019 | 4,414.8 | 4,580 | +3.7% | 4,031.8 | 4,040 | 196.8 | 270 | 80.6 | 130 | 105.6 | 140 |
| 2020 | 4,418.8 | 4,600 | +4.1% | 4,082.7 | 4,080 | 188.3 | 260 | 89.6 | 140 | 58.1 | 120 |
| 2021 | 4,769.1 | 5,270 | +10.5% | 4,334.3 | 4,640 | 281.7 | 370 | 100.7 | 130 | 52.3 | 130 |
| 2022 | 5,520.3 | 5,750 | +4.2% | 4,982.9 | 4,980 | 363.2 | 470 | 99.3 | 150 | 74.9 | 150 |
| 2023 | 6,032.3 | 5,903 | -2.1% | 5,633.6 | 4,980 | 234.3 | 470 | 99.2 | 283 | 65.1 | 170 |
| 2024 | 6,788.5 | 6,033 | -11.1% | 5,981.4 | 5,000 | 609.0 | 470 | 120.9 | 393 | 77.2 | 170 |

What explains the differences:

- **Hydro.** Ember matches ERA within 1% in 2015-2020 and 2022. Ember is 7% high in 2021. In 2023 and 2024 Ember stays at the 2022 level, while ERA hydro grows by 651 and 348 GWh. That growth is Karuma (404 GWh in 2023, 675 GWh in 2024) and Achwa 1 and 2 (375 GWh in 2024). Ember misses it.
- **Bioenergy.** Ember is above ERA in 2015-2023 (for example 350 against 162 GWh in 2015). ERA counted only energy sold to the grid by the sugar mills until 2023. Ember probably also counts the mills' own use; Ember does not say. In 2024 ERA itself includes own use and goes above Ember.
- **Solar.** Ember is above ERA in every year, 1.6 to 3.3 times from 2018. ERA counts grid solar plants only. Ember's higher figure likely includes estimated rooftop and off-grid solar, which no Ugandan source publishes.
- **Thermal.** Ember is far below ERA in 2017 (70 against 242 GWh) and above in 2018-2024 (for example 120-170 against 52-77 GWh in 2020-2024). No source explains Ember's values.
- **Demand.** ERA-based demand (generation + imports - exports) is 6,360 GWh in 2024. Ember shows 5,593 GWh (-12%). In 2015-2022 Ember is 4-11% above in every year except 2017, because it counts more bioenergy, solar and thermal.

### 5.2 Capacity: ERA against Ember, MW

| Year | ERA total | Ember total | ERA hydro | Ember hydro | ERA bio | Ember bio | ERA solar | Ember solar | ERA thermal | Ember oil |
|---|---|---|---|---|---|---|---|---|---|---|
| 2015 | 895.5 | 890 | 695.0 | 690 | 64.5 | 60 | 0.0 | 0 | 136.0 | 140 |
| 2016 | 895.5 | 900 | 695.0 | 690 | 64.5 | 60 | 0.0 | 10 | 136.0 | 140 |
| 2017 | 937.9 | 960 | 706.9 | 710 | 76.4 | 80 | 18.6 | 30 | 136.0 | 140 |
| 2018 | 984.0 | 990 | 744.3 | 740 | 96.2 | 100 | 41.8 | 50 | 101.6 | 100 |
| 2019 | 1,251.6 | 1,260 | 1,003.5 | 1,000 | 96.2 | 100 | 51.8 | 60 | 100.0 | 100 |
| 2020 | 1,268.2 | 1,300 | 1,010.0 | 1,020 | 96.2 | 110 | 61.9 | 70 | 100.0 | 100 |
| 2021 | 1,361.8 | 1,360 | 1,077.6 | 1,070 | 122.1 | 110 | 62.1 | 80 | 100.0 | 100 |
| 2022 | 1,403.9 | 1,390 | 1,099.7 | 1,100 | 136.3 | 110 | 67.9 | 80 | 100.0 | 100 |
| 2023 | 1,847.5 | 1,820 | 1,510.9 | 1,510 | 148.3 | 110 | 88.3 | 100 | 100.0 | 100 |
| 2024 | 2,052.7 | 2,020 | 1,715.1 | 1,710 | 149.3 | 110 | 88.3 | 100 | 100.0 | 100 |

Capacity agrees within 3%. Ember's capacity series shows Karuma, but its generation series does not. Ember bioenergy (110 MW) is 39 MW below ERA in 2023-2024. ERA counts 22.4 MW of own-use sugar plants (GM Sugar, Hoima Sugar, Kamuli Sugar) and Mayuge's expansion to 22-23 MW; Ember may leave these out. Ember solar is 8-18 MW above ERA from 2017. The explorer's capacity ends in 2024; ERA gives 2,098.6 MW for end-2025.

### 5.3 Trade: ERA against the explorer's EAPP flows

The explorer file `data-source/raw/EAPP/eapp_interconnections.csv` has two Uganda rows.

| Year | Explorer KEN to UGA | ERA: UGA to KEN | ERA: KEN to UGA | Explorer UGA to RWA | ERA: UGA to RWA | ERA: RWA to UGA |
|---|---|---|---|---|---|---|
| 2020 | 8.5 | 132.0 | 16.5 | 0.0 | 6.7 | 4.9 |
| 2021 | 292.5 | 282.8 | 18.2 | 0.0 | 8.0 | 5.7 |
| 2022 | 324.8 | 303.4 | 14.4 | 0.0 | 7.0 | 6.6 |
| 2023 | 255.0 | 249.5 | 33.7 | 93.0 | 91.3 | 7.6 |
| 2024 | 218.76 | 217.6 | 42.1 | 89.77 | 85.2 | 7.8 |

- **Kenya-Uganda direction: reversed in the explorer.** The pipeline docstring says the KEN to UGA direction was an assumption. ERA shows Uganda selling to Kenya far more than it buys, every year from 2015 to 2024. The explorer's 2021-2024 values are close to ERA's Uganda-to-Kenya sales. The 2021 and 2022 values also match the EAPP bulletins' "Kenya-Uganda (Bi-directional)" totals (292 and 324 GWh), which add both directions. The 2020 value (8.5 GWh) matches neither ERA (132.0 and 16.5) nor the EAPP bi-directional total (148 GWh). The EAPP quarterly bulletins for 2024 label the flow "Kenya ← Uganda", 222.9 GWh in the year (see this lot's `EAPP_flows.csv`). Kenyan statistics quoted in the earlier pass also show imports from Uganda.
- **Fix:** flip the row to UGA to KEN, preferably with ERA's gross values in both directions.
- **Uganda-Rwanda:** direction right. ERA values are slightly lower (91.3 and 85.2 against 93.0 and 89.77). ERA also shows small two-way trade in 2020-2022 (6.7-8.0 GWh out, 4.9-6.6 GWh in) that the explorer shows as zero. Note for the Rwanda review: Ugandan sources (ERA, and UETCL via UBOS: "EUCL Exports" 91.24 GWh) put 2023 exports to Rwanda at about 91 GWh. That conflicts with the lead that trade on the new line began in October 2023.
- **Missing partners:** Tanzania (61-173 GWh a year of Ugandan exports) and DR Congo (about 2 GWh a year).
- **2025:** no Ugandan trade figures yet. The EAPP agent's `EAPP_flows.csv` has quarterly EAPP values for Uganda to Rwanda in 2025 (198.2 GWh for the year, sum of four quarters) and zero Kenya-to-Uganda flows from Q3 2024 to Q4 2025. I did not check those.

### 5.4 Tariffs against the explorer

The explorer shows 0.172 USD/kWh for households and 0.132 USD/kWh for industry (unsourced "2023" approximations). ERA 2025 gives about 0.188-0.192 USD/kWh before VAT for a 300 kWh household (0.221-0.226 with VAT). The large-industry energy charge is 0.083-0.098 USD/kWh before VAT (medium industry 0.099-0.116). The explorer's industry value is well above ERA's 2025 energy charges, even before the demand charge is added.

## 6. Open doubts

1. **2022 import total.** ERA's purchase table gives 28.1 GWh of imports (ESI 2022 Table 2 and ESI 2024 Table 4). The plant appendix gives Kenya 14.4 + Rwanda 6.6 = 21.0 GWh. The totals differ in the same way (5,489.6 against 5,453.99 GWh). UETCL's own table (UBOS A.56) gives Kenya 7.1 and Rwanda 3.2 for 2022. Not resolved.
2. **UETCL and ERA import figures differ in 2023-2024.** UETCL via UBOS (Table A.56): Kenya 33.64 and 40.7 GWh; Rwanda ("EUCL Imports") 7.58 and 15.9 GWh; Tanzania 0.00114 and 2 GWh. ERA: Kenya 33.7 and 42.1; Rwanda 7.6 and 7.8; no Tanzania. The CSV uses ERA. Exports agree between the two.
3. **Bagasse basis change in 2024.** See section 2. The bioenergy series is not homogeneous: up to 2023 it is grid sales; from 2024 it includes own use for some mills. 2015 also misses Kinyara and SAIL (8.7 and 1.1 GWh bought by UETCL, no generation reported).
4. **Gross or net generation:** not stated by ERA.
5. **2018 generation:** two ERA vintages (4,084.5 GWh in the 2018 report, 4,093.0 GWh in the current workbook). The CSV uses the workbook.
6. **2025 generation** is the sum of four quarters from the workbook. ERA warns that figures may be revised up to six months after publication. The last 2025 quarter is more than six months old, but the annual ESI report may still differ.
7. **Peak conflicts.** 2018: 644.79 MW in August (2018 report) against 645.4 MW in December (2019 report). 2020: 736.7 MW in section 3.2 against 723.8 MW in the highlights of the same report (the 2019 value). The CSV keeps 644.79 and 736.7. The 2023 report's own at-a-glance table swaps the 2022 total and domestic peaks; the CSV uses the text values.
8. **VAT inclusion** is not stated by ERA. The CSV treats the published tariffs as before VAT, which is my reading, not ERA's words. The VAT law was read in the July 2021 URA compilation; later amendments were not checked.
9. **Lifeline for non-eligible customers.** The schedules print only "Lifeline - First 15 Units". That households above the 100 kWh threshold pay the 16-80 kWh rate on their first 15 kWh is my reading of ERA's Q2 2025 review report (section 10.1 and the "Above Lifeline" column of Table 20).
10. **Q1 2025 covers Umeme only.** UEDCL also served a few territories before April 2025; no separate Q1 2025 UEDCL schedule is listed by ERA. The Q1 2025 Umeme schedule also changed the wording of Code 30.1 ("average demand of at least 1,500 kVA" instead of "500 kVA up to 1,500 kVA").
11. **Service charge after March 2025.** The UEDCL review reports do not mention the monthly service charge. Its 2025 status under UEDCL is unknown.
12. **Thermal capacity 136 MW in 2015-2017** (Electromaxx 86 MW in the workbook) against ERA's narrative of two 50 MW HFO plants. Kept as published, because ERA's totals include it.
13. **UBOS wording.** The UBOS Statistical Abstract 2025 summary calls 6,622.9 GWh "electricity generated" in 2024. That figure is UETCL purchases; its section 9.1.2 gives generation as 6,788.5 GWh. The earlier lead of "ERA about 6,570 GWh" for 2024 matches neither ERA figure.

## 7. Sources tried without result

- **Bank of Uganda website** (bou.or.ug): a JavaScript app; its data API (`/api/...`) returned "504 Gateway Time-out" on four tries. The exchange rate was taken from UBOS, which reproduces the Bank of Uganda series.
- **UEDCL website** (uedcl.co.ug): returned a 944-byte bot-check page for the home page and for its tariff PDF.
- **ERA "Energy Generation and Sales" page:** no documents listed.
- **Peak demand 2015 and 2016:** not found in the ERA ESI reports, the ERA Statistical Bulletin (chart without labels) or the ERA Annual Reports FY 2014/15-2016/17. A UETCL Grid Development Plan chart was mentioned in search results but not retrieved.
- **2025 trade by partner:** the 2025 ESI Performance Report is not yet published. The ERA tariff review reports give only forecasts for 2025-2026. The UETCL annual report gives fiscal-year shares only.
- **Kenyan, Rwandan and Tanzanian mirror data:** not pursued here (other agents of this lot cover those countries).
- **Customer information booklet** (rise.esmap.org copy) and a secondary article on VAT on bills (ugbusiness.com): both returned HTTP 403.

## Exchange rate and taxes (tariff)


All sources accessed 2026-12-20. Saved copies are under `data-source/raw/UGA/` in the repo.

## 1. Exchange rate, calendar 2025

**3,603 UGX per USD**: Bank of Uganda official mid-rate, average for calendar year 2025.

- Source: Uganda Bureau of Statistics (UBOS), "Key Economic Indicators", 140th Issue, Q2 2025/26 (Oct-Dec 2025). Table 19 "Foreign Exchange Rates, Jan 2022 - Dec 2025 (UGX per USD)", PDF p.32. Row "Calendar Year 2025", column "Official Mid-Rate". The table footnote reads "Source: Bank of Uganda".
- URL: https://www.ubos.org/wp-content/uploads/publications/04_2026KEI-140th-Issue-Q4-2025-26-Oct-Dec.pdf (listed on https://www.ubos.org/explore-publications/).
- Saved as `UBOS/04_2026KEI-140th-Issue-Q4-2025-26-Oct-Dec.pdf`.
- Same table: calendar 2024 average 3,757; fiscal year 2024/25 average 3,676. The bureau (market) middle rate for 2025 is 3,596.
- Check: the 12 monthly official mid-rates for 2025 in the same table (3,689 in January to 3,575 in December) average 3,603.1. That matches the annual figure.

The Bank of Uganda website (bou.or.ug) is a single-page app. Its data API returned "504 Gateway Time-out" on three tries on 2026-12-20, so the rate could not be read from the central bank's own site. The UBOS table is an official reproduction of the Bank of Uganda series.

For reference, ERA set each 2025 quarterly tariff with a Bank of Uganda month-end mid-rate (from the tariff schedules, Table 2): 3,689.1 (29 Nov 2024, for Q1), 3,679.73 (28 Feb 2025, for Q2), 3,630.86 (30 May 2025, for Q3), 3,552.14 (29 Aug 2025, for Q4).

## 2. Taxes on electricity in 2025

**Do the ERA tariffs include VAT?** The ERA schedules do not say. Neither the schedules nor the ERA tariff review reports for 2025 state whether the energy charges include or exclude VAT. The only VAT wording in the Q1 2025 Tariff Review Report concerns connection costs ("excluding VAT", "VAT inclusive"). I read the published tariffs as before VAT, because VAT is a charge on the supply that the distributor adds when billing. This reading is not stated by ERA, so it is flagged as a doubt.

**VAT rate: 18%.**

- Value Added Tax Act, Cap. 349, section 11(1)(d): a supply of services includes "the provision of thermal and electrical energy, heating, gas, refrigeration, air conditioning and water". So the supply of electricity is a taxable supply.
- Section 24(3): "the rate of tax shall be as specified in Section 78(2)"; section 24(4): zero rate for the Third Schedule.
- The Value Added Tax (Rate of Tax) Order, 2005, S.I. No. 51 of 2005, paragraph 3: the rate for every taxable supply "is 18% of the taxable value".
- The Second Schedule (exempt supplies) and Third Schedule (zero-rated supplies) list no item for the supply of electricity to consumers. They list only supplies to contractors of hydro, solar, geothermal, biogas and wind projects (Second Schedule para (dda)) and solar equipment.
- Source: Uganda Revenue Authority, "Domestic Tax Laws of Uganda" compilation, July 2021: s.11 on PDF p.422; s.24 on PDF p.428; Second Schedule on PDF p.448; Third Schedule on PDF p.455; Rate of Tax Order 2005 on PDF p.475. URL: https://ura.go.ug/wp-content/uploads/2023/08/10580_DT_LAWS_JULY_2021.pdf. Saved as `URA/10580_DT_LAWS_JULY_2021.pdf`.
- Limit: the compilation is as at July 2021. The Revised Laws of Uganda renumbered the VAT Act (now Cap. 344), and later Finance and VAT amendment acts were not checked article by article. I found no source saying the electricity rate changed by 2025.

**Other levies.** The ERA schedules show no levy billed on top of the energy charge. I found no public legal text on other levies charged to consumers on electricity bills. Not checked further.

**Fixed charges (listed, left out of the comparison).**

- Monthly service charge, January-March 2025 (Umeme): UGX 3,360 per month for domestic and commercial; UGX 22,400 for medium; UGX 70,000 for large and extra-large industrial. Source: ERA, "Main Grid Tariff Review Report for the First Quarter (January to March) of 2025", section 10.1, PDF pp.64-65.
- For UEDCL, April-December 2025, the Q2 and Q4 2025 review reports do not mention a service charge. Status unknown.
- Maximum demand charge, all of 2025: UGX 16,644 per kVA per month for medium consumers (Code 20); UGX 11,096 per kVA per month up to 2,000 kVA and UGX 5,548 above 2,000 kVA for large (Code 30) and extra-large (Code 40). Sources: Q1 2025 review report section 8.7, PDF p.59; Q2 2025 review report section 8.1, PDF p.63.
