# Bhutan: official electricity statistics 2015-2025 (lot 3)

**Second check (20 December 2026), corrections to the text below:**

- The explanation of negative losses below does not fit NSB's numbers; losses are not used by the explorer.


Prepared 2026-12-20. All downloads were made on 2026-12-20 and are saved under
`data-source/raw\BTN\` in publisher subfolders (NSB, BPC, DGPC, ERA, RMA, DRC, DoE, news), with original file names.


| File | Content |
|---|---|
| BTN_generation.csv | Generation by plant and fuel, CY 2015-2025 (NSB yearbooks). Monthly production of the major plants, Jul 2019 to Dec 2025 (RMA bulletins). |
| BTN_capacity.csv | Installed capacity by plant and fuel, 2015-2022, 2024, 2025. 2023 is empty. |
| BTN_trade.csv | Imports from and exports to India, CY 2015-2025. Monthly imports, Oct 2023 to Dec 2025, with gaps. |
| BTN_trade_mirror_IND.csv | India mirror: CERC net flow by Indian FY 2015-16 to 2024-25, and Grid-India monthly net flow for 2025. |
| BTN_balance.csv | Generation, imports, exports, consumption (BPC sales) and losses, CY 2015-2025. |
| BTN_peak.csv | National coincidental peak load, 2015-2025, with date and time. |
| BTN_tariffs.csv | 2025 retail tariffs: LV blocks, MV and HV energy and demand charges. |
| BTN_fx_tax.md | 2025 Nu/USD rate and tax treatment. |

## 1. Calendar year or fiscal year

- Every Bhutanese energy source used here is on a **calendar year** (January to December): NSB yearbooks, DoE/DHPS power system reports, BPC annual reports and Power Data Books, DGPC annual reports.
- DGPC labels its years "FY 2025" etc., but its financial year is the calendar year. The 2025 report compares "10,691.03 GWh in 2024 to 11,302.79 GWh in 2025", and its accounts close on 31 December.
- BPC reports cover "January 1, 2025, to December 31, 2025" (BPC Annual Report 2025, p.16).
- The government fiscal year (July to June) is used only by RMA (FY exchange rate, FY macro tables) and by ERA (annual reports, tariff periods 1 July to 30 June). ERA annual reports contain no energy balance.
- So all Bhutanese series in the CSVs are `CY`. No FY series were needed, and none are mixed in.
- The India mirror from CERC is by Indian fiscal year (April to March). It cannot be compared with Bhutan's calendar years one to one, so it sits in a separate file. The Grid-India 2025 data are daily, so a calendar 2025 sum was possible.

## 2. Definitions

- **Generation**: gross generation of all plants (MU = GWh), as in NSB Table 9.3 "Electricity Generation (MU)".
  - Large hydro plants: Chhukha 336 MW, Kurichhu 60, Basochhu 64, Tala 1,020, Dagachhu 126, Mangdechhu 720 (2019), Nikachhu 118 (January 2024), Punatsangchhu-II 1,020 (2025).
  - Small hydro: Suchhu 18 MW (2025).
  - Also BPC/DGPC mini and micro hydro, a 0.6 MW wind plant, small solar (DSP-SI from July 2023, Sephu 22.38 MWp from July 2025) and diesel sets (0 output).
- **Exports and imports**: "Total Exports (MU)" and "Total Imports (MU)" of the same table.
  - All trade is with India.
  - Imports since 2022 are winter imports bought by DGPC (DGET) on the Indian power exchanges ("Import by Gencos").
- **Consumption**: BPC "Total Energy Sales" (MU) to all domestic customers: LV, MV and HV.
  - HV industry is 89 to 91% of sales by 2025: ferro-alloys, cement and crypto-mining data centres.
- **Losses**: "Energy Losses (MU)" of the NSB table (domestic supply minus sales). They are left empty where the published value is negative or inconsistent (2015, 2023-2025).
- **Demand for the explorer**: generation + imports - exports. This is larger than BPC sales. The gap covers plant auxiliary consumption, transmission and transformation losses (including on export lines), and domestic losses.
  - Example, 2024: 11,673.26 + 1,461.06 - 5,468.20 = 7,666.12 GWh, against BPC sales of 7,183.11 GWh.
- **Peak**: BPC/BPSO "national coincidental peak load".
  - NSB SYB 2025, note to Table 9.3: "calculated as: Total Hydropower Generation - Total Export/Import", sourced from BPSO's Annual Transmission System Performance Reports.
  - It is the domestic peak served. No load shedding is reported for these peaks.
- **Capacity**: installed capacity at the end of the year, or "as of" the year.

## 3. Key series (calendar years)

| Year | Generation | of which solar+wind | Imports | Exports | Gen+imp-exp | BPC sales | Peak MW |
|---|---|---|---|---|---|---|---|
| 2015 | 7,747.2 | wind n.a. | 124.5 | 5,383.2 | 2,488.5 | 2,057.1 | 336.52 |
| 2016 | 7,959.6 | 0.70 | 86.62 | 5,763.13 | 2,283.09 | 2,008.91 | 335.87 |
| 2017 | 7,722.43 | 1.11 | 91.92 | 5,700.99 | 2,113.36 | 2,185.75 | 362.09 |
| 2018 | 6,959.81 | 1.13 | 133.98 | 4,580.86 | 2,512.93 | 2,328.44 | 399.35 |
| 2019 | 8,645.94 | 0.00 | 96.37 | 6,146.60 | 2,595.71 | 2,279.74 | 387.66 |
| 2020 | 11,370.84 | 1.11 | 81.83 | 9,259.65 | 2,193.02 | 1,960.66 | 374.53 |
| 2021 | 10,822.78 | 0.49 | 98.04 | 8,075.50 | 2,845.32 | 2,474.49 | 435.35 |
| 2022 | 10,771.64 | 0.52 | 203.92 | 7,482.69 | 3,492.87 | 3,465.18 | 629.23 |
| 2023 | 10,535.58 | 0.83 | 681.99 | 5,144.11 | 6,073.46 | 5,689.74 | 955.51 |
| 2024 | 11,673.26 | 3.58 | 1,461.06 | 5,468.20 | 7,666.12 | 7,183.11 | 1,026.44 |
| 2025 | 15,919.60 | 20.40 | 1,336.92 | 7,927.46 | 9,329.06 | 8,677.62 | 1,477.00 |

Units: GWh except the peak.

- Generation, imports and exports, by year:
  - 2015: SYB 2020.
  - 2016: SYB 2021.
  - 2017: SYB 2022.
  - 2018-2021: SYB 2023.
  - 2022-2025: SYB 2025.
- The "Gen+imp-exp" column is computed from those three columns.
- BPC sales by year:
  - 2015-2022: same NSB tables.
  - 2023-2025: BPC Power Data Book 2025, Table 1.0.
- Peak: BPC (see BTN_peak.csv).

Domestic demand quadrupled between 2020 and 2025 (BPC sales 1,961 to 8,678 GWh). The growth is almost entirely HV industry, with crypto-mining loads at Gedu and Jigmeling (PDB 2025 Table 4.2: "BitDeer Jigmeling" 428.16 MW in 2025). Bhutan became a winter importer from 2022.

Capacity, by year:

| Year | MW | Composition | Source |
|---|---|---|---|
| 2015 | 1,614.1 hydro | 1,606 large + 8.1 mini; diesel 8.0 | SYB 2020 Table 9.3 |
| 2016 | 1,614.1 hydro | diesel 8.9, wind 0.6 | SYB 2020 Table 9.3 |
| 2017 | 1,622.7 total | same plants as 2016 | SYB 2020 Table 9.3 |
| 2018 | 1,622.7 total | same plants as 2016 | SYB 2020 Table 9.3 |
| 2019 | 2,341.5 total | adds Mangdechhu 720 | SYB 2020 Table 9.3 |
| 2020 | 2,343 total | 2,334 hydro | SYB text, editions 2021-2023 |
| 2021 | 2,343 total | 2,334 hydro | SYB text, editions 2021-2023 |
| 2022 | 2,343 total | 2,334 hydro | SYB text, editions 2021-2023 |
| 2023 | not published | | |
| 2024 | 2,453 | 2,444 large hydro + 9 embedded | DGPC AR 2024, Note 1. DoE gives 2,452 MW |
| 2025 | 3,482 hydro | eight large plants + Suchhu; mini/micro 7.417 MW | SYB 2025 p.194 and Table 9.5 |

- 2015 and 2016: the published totals (1,614.1 and 1,623.0) do not equal the sum of their components. Only components are kept.
- 2025 solar: no year-end total is published (see open points).

## 4. Sources (all accessed 2026-12-20)

National Statistics Bureau (NSB), Statistical Yearbook of Bhutan. List page: https://nsb.gov.bt/statistical-year-book

| Edition | URL | Used | Underlying source |
|---|---|---|---|
| 2020 | https://nsb.gov.bt/wp-content/uploads/2026/09/Statistical-Yearbook-2020.pdf | Table 9.3, PDF p.256 (printed p.236): 2015 generation by plant, trade, sales, peak; installed capacity 2015-2019 | DHPS (MoEA) and BPC |
| 2021 | https://nsb.gov.bt/wp-content/uploads/2026/09/Statistical-Yearbook-2021.pdf | Table 9.3, PDF p.235 (printed p.213): 2016 values. Intro, PDF p.232: 2020 capacity | Power System Information Report 2020, DHPS |
| 2022 | https://nsb.gov.bt/wp-content/uploads/2026/09/Statistical-Yearbook-2022.pdf | Table 9.3, PDF p.219 (printed p.199): 2017 values. Intro, PDF p.217: 2021 capacity | Annual Power System Information Report 2021, DHPS |
| 2023 | https://nsb.gov.bt/wp-content/uploads/2026/09/Statistical-Yearbook-2023.pdf | Tables 9.1, 9.3 and 9.4, PDF pp.200-202 (printed pp.180-182): 2018-2021 values and 2022 plant capacities. Intro, PDF p.199: 2022 capacity | Annual Power System Information Report 2022, DoE (MoENR) |
| 2025 | https://nsb.gov.bt/wp-content/uploads/2026/09/Statistical-Yearbook-2025.pdf | Tables 9.1-9.3, PDF pp.216-218 (printed pp.195-197): 2022-2025 values. Table 9.5, PDF p.220: 2025 capacity by plant. Intro, PDF p.215: 3,482 MW | Table 9.3 cites DGPC; Tables 9.1-9.2 cite BPC |

- The 2023 edition is a scanned layout; tables were read from page images.
- Also downloaded: the 2016, 2017 and 2018 editions, superseded by later editions for the years used.
- There is no 2024 edition on the NSB page.

Bhutan Power Corporation (BPC). Downloads page: https://www.bpc.bt/downloads ; files under https://www.bpc.bt/wp-content/themes/bpc/assets/downloads/

- **Power Data Book 2025** (`PDB_2025.pdf`):
  - Table 1.0 overview 2021-2025, printed pp.2-3 (PDF pp.6-7).
  - Table 2.1 generation and export by plant, printed p.24 (PDF p.28).
  - Table 3.1, purchases and imports, printed p.26 (PDF p.30); Table 3.3, energy wheeled, printed p.27 (PDF p.31).
  - Table 4.1 national coincidental load, printed p.28 (PDF p.32).
  - Tables 6.1-6.4, tariffs, printed p.60 (PDF p.64).
- **Power Data Book 2024** (`Power Data Book 2024.pdf`): Table 1.0 for 2020-2024, PDF pp.6-7; Table 4.1, printed p.30 (PDF p.34).
- **Power Data Book 2023** (`Power Data Book 2023.pdf`): Table 1.0 for 2019-2023, PDF pp.6-7; Table 4.1, printed p.26 (PDF p.30).
- **Annual Reports**, peak date and time, sales, wheeling, tariff notes:
  - 2015: `BPC-Annual-report-2015.pdf` pp.8, 18.
  - 2016: `Annual-Report-2016.pdf` p.10.
  - 2017: `Final-BPC-Report-2017.pdf` p.14.
  - 2018: `BPC-Annual-Report-2018.pdf` p.12.
  - 2022: `annual-report-2022.pdf` p.11.
  - 2023: `Annual_report_2023_new.pdf` p.17.
  - 2024: `BPC_Annual_Report_2024new.pdf` pp.3, 17-18.
  - 2025: `BPC Annual Report 2025.pdf` pp.3, 16-18.
- **Electricity tariff page**: https://www.bpc.bt/electricity-tariff/ (saved as `BPC_electricity-tariff_page_2026-12-20.html`).

Druk Green Power Corporation (DGPC). Investor relations page: https://www.drukgreen.bt/dgpc-investor-relation/

- **Annual Report 2025**: https://www.drukgreen.bt/wp-content/uploads/2026/11/Annual-Report-2025.pdf
  - p.7: plants and capacities.
  - p.8: annual statistics.
  - p.12: operations, imports by month range, Puna-II and Suchhu.
- **Annual Report 2024**: https://www.drukgreen.bt/wp-content/uploads/2026/11/Annual-Report-2024.pdf
  - Note 1, PDF p.64: 2,453 MW portfolio.
  - PDF p.23: 2024 operations.
- **Annual Report 2023**: https://www.drukgreen.bt/wp-content/uploads/2026/11/Annual-report-2023.pdf
  - Operations section: 2023 imports of 592.17 MU.
- **Older reports**: the corporate profiles and the 2022 report at the old URLs (drukgreen.bt/wp-content/uploads/2023/..., 2024/11/...) now return 404 or 500.
- DGPC figures cover DGPC plants only, plus subsidiaries in some tables. They are used for cross-checks, not for national totals.

Electricity Regulatory Authority (ERA, formerly BEA)

- **Approved tariff page**: https://era.gov.bt/approved-tariff/ (saved as `ERA_approved-tariff_page_2026-12-20.html`).
- **BPC Tariff Review Report 2022-2025**: https://era.gov.bt/wp-content/uploads/2023/12/Final-_-BPC-Tariff-Review-Report-2022.pdf
  - Executive Summary, printed pp.1-2 (PDF pp.4-5).
  - Section 6.3, import cost allocation, PDF p.43.
  - Final tariff table, PDF p.48.
- **Annual Report 2024-2025**: https://era.gov.bt/wp-content/uploads/2025/11/annual-report-2024-2025.pdf
  - p.28: provisional operational licence for 510 MW of Punatsangchhu-II (units 1-3) and operation licence for 18 MW Suchhu, both 6 June 2025.
  - p.33: BPC tariff expired 30 June 2025.
- **Annual Reports 2023-2024 and 2025-2026**: no energy balance.
- **Tariff Review Report of the 22.38 MWp Sephu Solar Project**, July 2025: https://era.gov.bt/wp-content/uploads/2025/12/Sephu_Review_Report-1.pdf
  - p.1: Phase I 17.38 MWp commissioned July 2025; Phase II 5 MWp expected September 2025.
- **DSP-SI solar Tariff Review Report 2026**: https://era.gov.bt/wp-content/uploads/2026/07/DSP-3-phases-TRR.pdf
  - Phase I 0.765 MW commissioned July 2023; phases II (3.85 MW) and III (5.016 MW), dates not given in the text read.

Royal Monetary Authority (RMA). Publication list: https://www.rma.org.bt/publication/31/

- **Monthly Statistical Bulletins**, table "Operations of Major Hydropower Projects": monthly production by plant (MU), export and domestic sales (Nu only), import quantity (MU, from DGPC).
  - January 2022 (PDF p.29): Jul 2019 to Nov 2021.
  - December 2023 (PDF p.29): 2021 to Oct 2023.
  - December 2024 (xlsx): Jan 2022 to Oct 2024.
  - December 2025 (xlsx): Oct 2023 to Oct 2025.
  - December 2026 (xlsx): Nov 2024 to Oct 2026.
  - For each month the latest bulletin is used.
- **Exchange rate**: sheet "Exchange Rate" of the December 2026 bulletin (see BTN_fx_tax.md).
- **Annual Report 2025**: FY exchange rate and peg statement.

Others

- **Department of Energy (MoENR)**, "Energy sector in Bhutan", ADB Asia Clean Energy Forum, June 2025: https://asiacleanenergyforum.adb.org/wp-content/uploads/2025/06/Energy-sector-in-Bhutan_Sonam-Tshering-1.pdf
  - Slide 5: IC 2,452 MW including SHPs; 2024 generation 11,195 MU.
  - Slide 10: winter imports 240 / 680 / 1,500 MU in 2022-2024.
  - Rounded presentation figures, used only as a cross-check.
- **Department of Revenue and Customs (DRC)**: GST Act and FAQ (see BTN_fx_tax.md).
- **Grid-India (NLDC) daily PSP reports, 2025**: already in `data-source\raw\IND\grid_india_psp\` (not re-downloaded).
  - The file dated dd.mm.yy is the report for that operational day: sheet MOP_E says "Report for previous day", and the date of reporting is the next day.
- **CERC cross-border net flows**: `data-source\raw\IND\cerc_cross_border_net_fy.csv` and `public\data\trade\IND.json`.
- **Not used / not available**:
  - The DoE "Annual Power System Information Report" and the "Bhutan Energy Data Directory 2022" were not found on an official site. The latter is only on Scribd, so it was not used. Their figures reach us through the NSB yearbooks.
  - The BPSO Annual Transmission System Performance Reports were not found online.

## 5. Choices, revisions and conflicts between publishers

- **Latest edition wins.** Each year's generation, trade, sales and losses come from the latest NSB yearbook that covers it. Revisions between editions:
  - 2016 generation: 7,953.6 (SYB 2020), revised to 7,959.6 (SYB 2021).
  - 2017 generation: 7,729.8 (SYB 2020), then 7,722.4 (SYB 2021 and 2022).
  - 2017 domestic supply: 2,243.71, revised to 2,455.00. Losses go from 57.96 (2.58%) to 269.25 (10.97%).
  - 2019 generation: 8,856.92 (SYB 2020, Mangdechhu 1,532.28), revised to 8,645.94 (SYB 2021-2023, Mangdechhu 1,320.3). Ember (8,650) uses the revised value.
  - 2021 supply: 2,621.35 (SYB 2022), then 2,574.21 (SYB 2023 Table 9.3). SYB 2023 Table 9.1 itself still prints 2,621.35.
- **SYB 2018 Table 9.1 is internally wrong for 2017.** Its "Total" of 7,256.82 does not equal the sum of its plants (7,717.17). It was not used.
- **Generation, three published measures:**
  - NSB Table 9.3 (sourced to DGPC for 2022-2025) is gross generation of all plants.
  - BPC PDB 2025 Table 2.1 "Actual Generation" is lower: 10,800.30 / 10,754.05 / 10,516.02 / 11,636.46 / 15,803.33 for 2021-2025. It is probably ex-bus or metered at the BPC interface. This is not stated.
  - The DoE presentation gives 11,195 MU for 2024 (rounded, source unclear).
  - NSB was kept.
- **Exports:**
  - BPC "energy wheeled" for export: 2019 6,172.44, 2020 9,156.71, 2021 8,074.27, 2022 7,240.21, 2023 5,135.06, 2024 5,456.44, 2025 7,924.69. These are within 0.5% of NSB, except 2022 (NSB 7,482.69, 242 GWh higher).
  - BPC Annual Report 2015, p.18, gives 5,541.759 GWh wheeled in 2015, against NSB 5,383.2.
- **Imports (GWh), five publishers disagree:**

| Year | NSB Table 9.3 | BPC PDB/AR (import at border) | DGPC | RMA monthly sum | DoE slide |
|---|---|---|---|---|---|
| 2022 | 203.92 | 203.92 | n.a. | n.a. | 240 |
| 2023 | 681.99 | 597.68 | 592.17 (AR 2023, Jan-Apr and Dec); 621.994 (AR 2025 statistics) | Oct-Dec only | 680 |
| 2024 | 1,461.06 | 1,406.38 | 1,460.58 (Jan-May and Nov-Dec) | 1,214 (Jan-May; Nov-Dec printed as 0) | 1,500 |
| 2025 | 1,336.92 | 1,102.38 | 1,148.02 (Jan-Apr and Nov-Dec) | 1,000.00, plus 39.80 "import of solar" | n.a. |

  - NSB is used because it comes from the same table as generation and exports.
  - The differences may reflect metering point (Indian bus, border or Bhutan bus), deviation-settlement volumes and solar imports through PTC. None of the documents explains them.
- **Monthly imports (RMA):**
  - Kept in BTN_trade.csv as published, except November and December 2024. RMA prints 0 for those months, while DGPC (AR 2025 p.12) reports imports in November and December 2024. Those two months are left out.
  - The RMA monthly values do not add up to any annual total. Treat them as indicative.
- **BPC sales:**
  - 2024: 7,183.11 (PDB 2025), 7,125.00 (PDB 2024, SYB 2025), 7,256.10 (BPC AR 2025 text).
  - 2025: 8,677.62 (PDB 2025 and SYB 2025 Table 9.1), 7,909.11 (SYB 2025 Tables 9.2-9.3), 8,897.81 (BPC AR 2025 text).
  - PDB 2025 also prints identical LV category values for 2024 and 2025, which looks like a copy error.
  - The latest PDB is used. The figures are flagged.
- **Losses:**
  - Left empty for 2015, 2023, 2024 and 2025. SYB 2020 prints (7,196.0) for 2015, and SYB 2025 prints (366.02) and (35.35) for 2023 and 2024, because its "Total Energy Supply" excludes imports.
  - BPC's own loss rates (PDB 2025 Table 1.0): global system loss including wheeling 1.83% / 1.81% / 2.14% / 2.15% / 1.90% for 2021-2025. Distribution loss excluding HV industries is 7.5 to 8.1%.
- **Peak:**
  - 2020: PDB 374.53 MW, against NSB 369.45.
  - 2021: PDB 435.35 MW, against BPC AR 2022's 487.760 MW (30 Dec 2021, 16:00).
  - 2022: PDB 629.23 MW, against NSB 629.61. Times also differ between the PDB and the annual reports.
  - BTN_peak.csv uses the PDB value and the annual-report time where the report gives seconds (2024, 2025). The alternatives are in the source column.

## 6. Ember comparison and the Bhutan demand error

Ember (BTN.json) against official values, GWh:

| Year | Official gen | Ember gen | Official net imports (imp - exp) | Ember implied net imports (demand - gen) | Official gen+imp-exp | Ember demand |
|---|---|---|---|---|---|---|
| 2015 | 7,747.2 | 7,730 | -5,258.7 | -5,600 | 2,488.5 | 2,130 |
| 2016 | 7,959.6 | 7,880 | -5,676.5 | -5,680 | 2,283.1 | 2,200 |
| 2017 | 7,722.4 | 7,650 | -5,609.1 | -5,610 | 2,113.4 | 2,040 |
| 2018 | 6,959.8 | 6,890 | -4,446.9 | -4,450 | 2,512.9 | 2,440 |
| 2019 | 8,645.9 | 8,650 | -6,050.2 | -6,050 | 2,595.7 | 2,600 |
| 2020 | 11,370.8 | 11,370 | -9,177.8 | -5,180 | 2,193.0 | 6,190 |
| 2021 | 10,822.8 | 10,820 | -7,977.5 | +830 | 2,845.3 | 11,650 |
| 2022 | 10,771.6 | 10,771 | -7,278.8 | +830 | 3,492.9 | 11,601 |
| 2023 | 10,535.6 | 11,161 | -4,462.1 | +830 | 6,073.5 | 11,991 |
| 2024 | 11,673.3 | 11,006 | -4,007.1 | +1,460 | 7,666.1 | 12,466 |

- **What explains the jump.** Ember's net imports match the official ones to within 4 GWh in 2016-2019. They then break:
  - In 2020 Ember counts only about 5.2 TWh of net exports, against 9.2 TWh actually exported.
  - From 2021 Ember's net imports are positive: a flat +830 GWh in 2021-2023, and +1,460 GWh in 2024. 1,460 GWh is exactly DGPC's 2024 import (1,460.58).
  - In other words, Ember's demand from 2021 is generation plus imports with exports set to zero, and 2020 is only partly corrected.
  - Bhutan exported 4.0 to 8.1 TWh a year over 2021-2024 (NSB). So Ember's demand overstates the real figure by 1.6 to 3.6 times.
  - The cause is in Ember's trade input for Bhutan. I did not check which upstream dataset Ember uses.
- **Generation.** Ember matches NSB within 1% for 2015-2022. It differs in 2023 (+625 GWh, Ember higher) and 2024 (-667 GWh, Ember lower). Ember's 2023-2024 values look estimated. NSB's 2024 value (11,673.26) equals DGPC 10,691.03 + Dagachhu 449.24 + Nikachhu 529.41 + solar 3.53 + wind 0.05 exactly.
- **2025.** Ember has no 2025. Official 2025 generation is 15,919.60 GWh (+36% on 2024, Punatsangchhu-II).
- **Recommendation.** Replace the Ember block with the NSB series. Its demand (gen + imp - exp) is 2,113 to 2,596 GWh for 2015-2020, 2,845 (2021), 3,493 (2022), 6,073 (2023), 7,666 (2024) and 9,329 (2025).

## 7. India mirror

Annual comparison. Bhutan is on a calendar year, CERC on India's fiscal year, so the columns are not like for like:

| Bhutan CY | Bhutan net exports (NSB) | India FY | CERC net import from Bhutan |
|---|---|---|---|
| 2015 | 5,258.7 | 2015-16 | 5,555.07 |
| 2016 | 5,676.5 | 2016-17 | 5,863.58 |
| 2017 | 5,609.1 | 2017-18 | 5,611.14 |
| 2018 | 4,446.9 | 2018-19 | 4,657.07 |
| 2019 | 6,050.2 | 2019-20 | 6,310.73 |
| 2020 | 9,177.8 | 2020-21 | 9,318.17 |
| 2021 | 7,977.5 | 2021-22 | 7,670.34 |
| 2022 | 7,278.8 | 2022-23 | 6,379.95 |
| 2023 | 4,462.1 | 2023-24 | 3,862.78 |
| 2024 | 4,007.1 | 2024-25 | 4,466.45 |

- **Annual comparison.** Both series have the same level and turning points: the 2020 peak with Mangdechhu, and the post-2022 fall as domestic load grew. The fiscal shift (April-March includes the next January-March import months) explains part of the gaps.
- **Calendar 2025, like for like.**
  - Grid-India daily PSP "Transnational Exchanges, Bhutan, Actual", summed over 364 days (10 November missing): **6,759.97 GWh** net import by India.
  - Bhutan's own figures: NSB 7,927.46 - 1,336.92 = 6,590.54 (Grid-India +2.6%). BPC wheeled 7,924.69 - BPC import 1,102.38 = 6,822.31 (Grid-India -0.9%).
  - So the 2025 export level is confirmed by India's operational data.
- **Monthly 2025 (Grid-India, net, GWh).**
  - Bhutan was a net importer in Jan 158.13, Feb 216.73, Mar 147.08, Apr 45.44 and Dec 300.72.
  - It was a net exporter in May 553.47, Jun 1,148.25, Jul 1,517.72, Aug 1,610.50, Sep 1,593.64, Oct 938.35 and Nov 266.14 (29 days).
  - These are in BTN_trade_mirror_IND.csv.
- **CEA monthly.** Not used. The Grid-India dailies give 2025 directly. For earlier years, the CEA monthly "import from Bhutan" figures could extend the monthly mirror. Grid-India answers only from Indian IP addresses, per the repo pipeline notes.

## 8. Monthly data

- **Generation (BTN_generation.csv, basis `month`).** RMA monthly production of the major plants, July 2019 to December 2025: Chhukha, Kurichhu, Basochhu, Tala, Dagachhu and Mangdechhu, then Nikachhu (2024), Punatsangchhu-II (December 2024 onward) and Suchhu (April 2025 onward). Plant rows and the published monthly total are included.
- **Annual sums against NSB (same plants):**

| Year | RMA monthly sum | NSB | Difference |
|---|---|---|---|
| 2020 | 11,354.70 | 11,346.0 | +8.7 |
| 2021 | 10,795.10 | 10,801.3 | -6.2 |
| 2022 | 10,749.63 | 10,752.23 | -2.6 |
| 2023 | 10,537.46 | 10,515.12 | +22.3 |
| 2024 | 11,662.99 | 11,652.78 | +10.2 |
| 2025 | 15,904.36, including Suchhu 38.32 | 15,860.88 large plants | |

  - 2024: RMA includes 10.94 MU of Punatsangchhu-II trial generation in December 2024, which NSB does not count.
  - The months are consistent with the annual totals.
- **Monthly exports.** No Bhutanese publication gives monthly export quantities. RMA gives export sales in Nu only.
- **Monthly imports.** RMA monthly import quantities (October 2023 onward) are in BTN_trade.csv, with the caveats of section 5.

## 9. Tariffs 2025 (BTN_tariffs.csv)

- **Approved schedule.** ERA approved the BPC schedule for 1 September 2022 to 30 June 2025 (BPC Tariff Review Report 2022-2025). BPC's tariff page states it "continues to remain applicable beyond 30th June 2025 until a revised tariff is approved".
- **LV, the residential tariff, unchanged all of 2025:**
  - Block I rural 0-100 kWh: 0 Nu/kWh.
  - Block I highlanders 0-200 kWh: 0.
  - Block I others 0-100 kWh: 1.28.
  - Block II, all customers above 100 kWh: 2.66.
  - The tables do not state the block period. The blocks are applied per monthly bill.
- **MV and HV, the industry tariff:**
  - Demand charges: MV 170 and HV 496 Nu/kVA/month.
  - Energy charges: BPC Annual Report 2024 (p.18) states that ERA raised the HV and MV energy charge to Nu 1.9/kWh "effective from November 2024 till June 2025". BPC Annual Report 2025 (p.18) states that an ERA interim tariff order of 1 July 2025 reinstated Nu 1.6/kWh.
  - So 2025 HV/MV energy charges are 1.90 (January to June) and 1.60 (July to December).
  - The BPC tariff page and PDB 2025 Table 6.1 still show 1.60 throughout. I could not find the ERA interim orders themselves on era.gov.bt.
  - HV customers also bear any import cost above Nu 1.6/kWh in net-import months (BPC Tariff Review Report, section 6.3, PDF p.43).
  - The approved "uniform tariff" is 2.66 Nu/kWh for HV, MV and LV alike (Executive Summary; PDB 2025 Table 6.2). For HV this is the energy-plus-demand average.
- **Taxes.** None in 2025. GST of 5% applies from 1 January 2026; see BTN_fx_tax.md.
- **Exchange rate.** 2025 mean 87.15 Nu/USD, so LV Block II = 0.0305 USD/kWh and HV energy 0.0184 to 0.0218 USD/kWh.
- **Tariff revision.** In March 2026 ERA approved new 2025-2028 tariffs (LV 5.63 Nu/kWh), and the government then asked ERA to review them (The Bhutanese, `news\thebhutanese_nu-3-bn-subsidies_p43346.html`). These are outside 2025 and not in the CSV.

## 10. Open points and what is missing

1. **Capacity 2023.** No official year-end figure was found. Plants were unchanged from 2022 (Nikachhu was commissioned in January 2024), but nothing states this as a 2023 total. The row is left empty.
2. **Solar capacity at end-2025.** Not published as a total.
   - Sephu: 17.38 MWp from July 2025, plus 5 MWp "expected" in September 2025.
   - DSP-SI: phases of 0.765, 3.85 and 5.016 MW, with commissioning dates not confirmed for phases II-III.
   - The DoE slide gives 5.6 MW of solar in mid-2025.
   - The 2025 capacity file therefore has hydro only.
3. **Punatsangchhu-II capacity during 2025.** ERA licensed 510 MW (units 1-3) on 6 June 2025. NSB counts the full 1,020 MW for 2025. Unit-by-unit commissioning dates are not documented here.
4. **2015 wind and 2015 losses.** Not published.
5. **Imports.** Inconsistent across five publishers (section 5). Monthly RMA imports are indicative only, and November-December 2024 were dropped.
6. **HV/MV 1.90 Nu/kWh interim energy charge.** Documented only in BPC annual reports, not in ERA's published tariff pages.
7. **Fiscal-year series.** Not applicable: Bhutanese energy data are calendar-year. Indian-FY mirror only from CERC.
8. **Monthly data before July 2019.** RMA bulletins before January 2022 are not on the RMA site and were not searched in the Internet Archive.
9. **The DoE Annual Power System Information Report**, underlying the NSB tables, was not found online. NSB is cited as the publisher.
10. **Tax in 2025.** The "no tax" finding rests on the official tariff tables and a press report. No official statement that electricity was outside the pre-2026 Sales Tax was found.
