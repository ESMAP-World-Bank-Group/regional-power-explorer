# Rwanda: official electricity statistics 2015-2025

**Decisions in the explorer (21 December 2026), where they differ from the text below:**

- 2016 generation left out. Capacity labelled by fiscal year (30 June). Trade by line from RURA, shared plants as imports; the EAPP figures below are not used for Rwanda.



## 1. Summary

| Block | Coverage | Source | Status |
|---|---|---|---|
| Generation by fuel | 2015, 2017-2024 (2016 incomplete) | RURA quarterly statistics reports (data EUCL-REG) for 2015-2020, 2022-2023; NISR Statistical Yearbook (data REG) for 2021 and 2024 | Complete except 2016. Per-plant figures summed by type; every year matches the published total |
| Capacity by fuel | 30 June 2020, 30 June 2023, 30 June 2024; 30 June 2025 total only | REG annual reports; MININFRA annual report FY 2024-25 | Fiscal-year-end dates only. No calendar year-end series |
| Balance | 2015, 2017-2020, 2022-2023 complete; 2021, 2024 without consumption and losses | RURA reports; NISR Yearbook 2025 | Closes to the kWh in 2017-2023 |
| Trade by partner | 2015, 2017-2024 (2016 totals only) | RURA Dec 2015; NISR Yearbooks 2020, 2023, 2025 | Complete. Regional shared plants shown separately |
| Peak | calendar 2017-2023 (2021 from quarterly chart labels); FY 2019-20, 2021-22, 2022-23, 2023-24 | RURA reports; REG annual reports | No calendar 2024 or 2025 peak found |
| Tariffs 2025 | full year, two periods (tariff changed 1 October 2025) | RURA Board Decision of 17/01/2020; RURA public notice of 17/09/2025 | Complete |
| FX and taxes | 2025 | BNR; VAT law 049/2023 | See `RWA_fx_tax.md` |
| 2025 data | none | no 2025 generation, trade or peak published yet (NISR Yearbook 2026 not out; RURA reports stop at Q2 2024) | Gap |

**Main findings.**

- Ember's 2024 figures for Rwanda look carried over from 2023. REG reports 511 GWh from methane (Ember 300), 9 GWh from fuel oil (Ember 100) and 127 GWh from peat (Ember 170). Shema Power (SPLK, methane) produced 296 GWh in 2024.
- Ember leaves out most peat in 2022 (50 vs 134 GWh): Hakan produced 112 GWh that year.
- Ember counts Rwanda's take from the shared hydro plant Rusizi II as domestic hydro in 2019-2022 (Ember hydro minus REG domestic hydro = 59, 80, 81, 71 GWh; Rusizi II = 62, 77, 76, 65 GWh), but not in 2023.
- Ember's demand leaves out the shared plants in 2023-2024: 1,196 vs 1,264 GWh supplied in 2023.
- The EAPP figure of 93 GWh imported from Uganda in 2023 is supported by REG: 85.3 GWh came through Mirama-Shango and 6.0 GWh through Kabale. The lead that trade only began in October 2023 does not hold for physical flows (see section 5.3).

## 2. Definitions

**Domestic generation.** EUCL-REG "Total domestic generation": all plants located in Rwanda, on-grid and off-grid, including independent producers. Gross or net of auxiliaries is not stated.

**Regional shared plants.** Rwanda takes a share of two plants owned with its neighbours:

- Rusizi II (Ruzizi II), on the Ruzizi river at the DR Congo-Rwanda border, owned by SINELAC for Burundi, DR Congo and Rwanda. Its output is split at the Mururu II substation.
- Rusumo Falls (80 MW), on the Kagera river at the Rwanda-Tanzania border, owned by Rusumo Power Company (RPCL) for Burundi, Rwanda and Tanzania. Rwanda's share first appears in 2023 (18.4 GWh).

How they are counted:

- REG and RURA show them on a separate line, "Regional shared HPP", next to domestic generation and imports. They are not in domestic generation.
- Up to 2017, and in the NISR yearbooks up to the 2023 edition, Rusizi II was listed inside imports. From the 2025 edition NISR shows it under "Total regional shared".
- In `RWA_generation.csv` the shared plants are left out. In `RWA_balance.csv` they are added to imports, so that generation + imports - exports equals the electricity supplied published by RURA. In `RWA_trade.csv` they have their own rows.

**Electricity supplied.** RURA "electricity supplied to the national grid": domestic generation + regional shared + imports - exports. It includes network losses. This is the `consumption` column. It is the same quantity as the explorer's demand definition.

**Losses.** Electricity supplied minus electricity sold in Rwanda (computed here). Sold excludes exports.

**Fuel classes.** Per-plant figures summed by type:

- Hydro: plants marked HPP or MHPP.
- Gas: methane from Lake Kivu (KivuWatt, the KP1 pilot "Methane Gas", Shema Power/SPLK).
- Coal: peat (Gishoma peat plant, Hakan peat-to-power). Shown under Coal, as Ember does; label "peat" kept in the source text.
- Oil & Other Fossil: Jabana I and II (TPP), the rented units (Aggreko Gikondo, SO Energy Mukungwa, Masoro and Birembo). RURA describes them as "heavy and light fuel oil used to run generators".
- Thermal: SES KSEZ and (SES) CIMERWA (2015-2017). No fuel is stated; RURA Dec 2017 counts them in "Thermal". They are not split further.
- Solar: Jali, GigaWatt Global (Rwamagana), Nasho.

The NISR Yearbook 2020 (Table 7.1, column "SOURCE") and the Yearbook 2022 (Table 7.1, grouped by source) give the same types.

## 3. Sources

### 3.1 RURA, quarterly "Electricity statistics" reports (data EUCL-REG)

Listed on https://rura.rw/sectors/energy/statistics (4 pages). Files at `https://rura.rw/fileadmin/user_upload/RURA/Documents/Sectors/Energy/Energy_Statistics/<file>`. Saved under `RURA/` with the same names.

| Report | Used for | Tables (PDF page) |
|---|---|---|
| `Energy_Statistics_report_as_of_December___2015_for_publication.pdf` | 2015 generation, trade, supply | T2 on-grid (p.5-6), T3 off-grid (p.6), Fig 3 national production (p.7), T4 imports (p.7), T5 exports (p.8), T6 supplied/billed (p.8) |
| `Energy_Statistics_report_as_of_march_2016.pdf` | Q1 2016 | T2 (p.5-6), T3 (p.6), T4-T6 (p.7-9) |
| `Energy_Statistics_report_as_of_June_2016.pdf` | Q2 2016 | T2 monthly (p.5-6), T3 (p.6), T4-T6 (p.7-8) |
| `Electricity_statistics_report_as_of_March_2017.pdf` | Q3-Q4 2016 | T2 per plant Q2 2016-Q1 2017 (p.5), T3 trade (p.6), Fig 2 supplied/billed (p.7) |
| `Electricity_Statistics_Report_as_of_December_2017.pdf` | 2017 | T3 per plant (p.6), T4 energy mix (p.7), T5 trade (p.8), Fig 3 peak (p.8), T6 supplied/sold (p.9) |
| `Electricity_Statistics_Report_as_of__December_of_the_year__2018.pdf` | 2018 | T1 per plant, quarters only (p.3), Fig 1 peak and Fig 2 exports (p.5), Fig 3 supplied (p.6), T3 sold (p.7) |
| `Report_for_Electricity_Statistics__as_of_December_2019.pdf` | 2019 | T1 (p.4), text and Fig 1-3 (p.5-7), T3 sold (p.8) |
| `Report_for_Electricity_Statistics_as_of_December_2020__1_.pdf` | 2020 | T1 (p.3-4), Fig 1 peak (p.5), exports (p.6), supplied (p.7), T3 sold (p.8) |
| `Electricity_Statistics_Report_as_of_June_2022.pdf` | 2021 quarterly peaks | Fig 1, Q1 2021-Q2 2022 (p.5, chart labels) |
| `Electricity_Statistics_Report_as_of_the_Fourth_Quarter_2022.pdf` | 2022 | T1 (p.3-4), Fig 1 (p.5), text supplied (p.6), T3 sold (p.7) |
| `Electricity_Statistics_Report_as_of_the_Fourth_Quarter_2023.pdf` | 2023 | T1 (p.3-4), T2 mix (p.4), Fig 1 (p.5), Fig 2 (p.6), T3 sold (p.7), tariffs (p.9-10) |
| `Electricity_Statistics_Report_as_of_the_Second_Quarter_2024.pdf` | H1 2024 cross-check | T1, Fig 1 (Q1 2024 228.87 MW, Q2 2024 233.74 MW) |

The other quarterly reports in the folder (2015, 2017-2019, 2022-2024) were read but not needed. No report after Q2 2024 is on the RURA site.

### 3.2 NISR, "Rwanda Statistical Yearbook" (data REG), chapter 7 "Water and energy production"

Pages from https://statistics.gov.rw/statistical-publications/statistical-yearbook/rwanda-statistical-yearbook-YYYY. Saved under `NISR/`.

| Edition | File | Used |
|---|---|---|
| 2025 | `RWANDA_STATISTICAL_YEARBOOK_2025.pdf` (https://statistics.gov.rw/sites/default/files/documents/2026-01/RWANDA_STATISTICAL_YEARBOOK_2025.pdf) and `Rwanda_Statistical_Yearbook_2025.xlsx` (sheet "WATER and ENERGY PRODUCTION") | Table 7.1 per plant 2022-2024 (p.109-110); Table 7.3 trade and regional shared 2021-2024 (p.111-112); Table 7.4 sales by category (p.112); Table 7.5 tariffs (p.113) |
| 2024 | `YB2024_Statistical_Year_Book_2024.pdf` | Table 7.1 per plant 2021-2023 (p.87-88): 2021 generation |
| 2023 | `YB2023_Rwanda Statistical YearBook 2023.pdf` | Table 7.1 (p.79) 2021 total 897,921,804 kWh; Table 7.3 trade 2018-2022 (p.80) |
| 2022 | `YB2022_Rwanda Statistical YearBook 2022.pdf` | Table 7.1 grouped by source 2020-2021 (p.69): fuel classes |
| 2021 | `YB2021_Rwanda Statistical YearBook 2021.pdf` | Table 7.1 2020 by source (p.98-99): export total incl. Kamanyola |
| 2020 | `YB2020_Rwanda_Statistical_YearBook_2020.pdf` | Table 7.1 2019 with "SOURCE" column (p.98); Table 7.3 trade 2017-2019 (p.100) |
| 2015-2019 | `YB2015...`, `YB2016...`, `YB2017...`, `YB2018...`, `YB2019...` | cross-checks only (see section 6) |

### 3.3 REG and MININFRA (fiscal years July-June)

- REG, "Annual report 2019-2020": capacity by source at 30 June 2020 (Table 2, p.7); FY peak 151.02 MW (p.7). URL https://www.reg.rw/fileadmin/user_upload/FINAL_REG_ANNUAL_REPORT_19-_2020.pdf (404 on the live site; copy from the Internet Archive). Saved as `REG/FINAL_REG_ANNUAL_REPORT_19-_2020.pdf`.
- REG, "Annual report 2022-2023": Annex 2 capacity per plant at 30 June 2023 (p.35-36); peaks 201.46 MW (9 June 2023) and 178.71 MW (June 2022) (p.9). URL https://www.reg.rw/fileadmin/user_upload/REG_ANNUAL_REPORT_2022-2023.pdf (Internet Archive copy). Saved as `REG/REG_ANNUAL_REPORT_2022-2023.pdf`.
- REG Holding, "Consolidated annual report for the year ended 30 June 2024": capacity by technology (Table 3, p.9-10); peak 233.74 MW on 13 June 2024 (p.9); generation by technology FY 2023-24. URL https://www.reg.rw/fileadmin/user_upload/REG_Consolidated_Financials_Audit_Report_2023-2024.pdf (Internet Archive copy). Saved as `REG/REG_Consolidated_Financials_Audit_Report_2023-2024.pdf`.
- MININFRA, "Infrastructure sector annual report for FY 2024-25": installed capacity 462.82 MW at 30 June 2025 (p.19). URL https://www.mininfra.gov.rw/fileadmin/user_upload/Mininfra/Publications/Reports/INFRASTRUCTURE_SECTOR_ANNUAL_REPORT_FOR_FY_2024-25.pdf. Saved under `MININFRA/`.
- REG, "Least Cost Power Development Plan 2024-2050" (`REG/LCPDP_2024_2050.pdf`): saved, not used.

### 3.4 Tariffs, FX, VAT

- RURA Board Decision N°01/BD/ER-EWS/RURA/2020 of 17/01/2020: https://www.rura.rw/fileadmin/user_upload/RURA/Documents/Tariffs/Board_Decision_on_Electricity_End_User_Tariffs_in_Rwanda.pdf (English annex p.8-9). Saved under `RURA/`.
- RURA public notice, electricity end-user tariff, 17 September 2025, effective 1 October 2025: https://www.rura.rw/fileadmin/user_upload/RURA/Documents/Tariffs/Public_Notice_on_Electricity_End_User_Tariff__October_2025_.pdf (p.1-2). Saved under `RURA/`.
- BNR monthly and annual average exchange rates: see `RWA_fx_tax.md`.
- Law nº 049/2023 establishing VAT: see `RWA_fx_tax.md`.

## 4. The series

### 4.1 Generation (GWh, calendar year, domestic plants)

| Year | Coal (peat) | Gas (methane) | Oil & Other Fossil | Thermal (KSEZ, CIMERWA) | Hydro | Solar | Total |
|---|---|---|---|---|---|---|---|
| 2015 | | 16.3 | 122.8 | 80.0 | 280.1 | 13.2 | 512.4 |
| 2016 (incomplete) | 5.3 | 150.9 | 64.9 | 66.9 | 269.4 | 14.2 | 571.7 |
| 2017 | 25.4 | 201.9 | 115.5 | 12.8 | 303.0 | 13.9 | 672.5 |
| 2018 | 31.6 | 202.6 | 125.7 | | 350.1 | 17.9 | 728.0 |
| 2019 | 19.1 | 211.1 | 190.8 | | 340.9 | 17.8 | 779.8 |
| 2020 | 26.3 | 205.7 | 90.2 | | 450.0 | 18.0 | 790.2 |
| 2021 | 42.9 | 219.2 | 149.6 | | 468.5 | 17.8 | 898.0 |
| 2022 | 134.3 | 209.4 | 183.6 | | 489.2 | 17.5 | 1,034.0 |
| 2023 | 170.7 | 299.3 | 86.5 | | 492.4 | 17.8 | 1,066.7 |
| 2024 | 126.9 | 510.9 | 8.8 | | 522.5 | 17.7 | 1,186.8 |

Checks: the sum of plants equals the published total within 2 kWh in every year except 2021. For 2021 the Yearbook 2024 column sums to 898.02 GWh; the Yearbook 2022/2023 total is 897.92 GWh (the earlier edition had no Janja row, 0.10 GWh).

**2016 is incomplete.** The Q1 2016 table (RURA March 2016) has no KivuWatt row, although KivuWatt produced 46.6 GWh in Q2 2016. Q1 2016 generation + imports - exports is 47 GWh below the electricity supplied in that quarter; Q3 and Q4 2016 close exactly. Do not use 2016 generation.

### 4.2 Balance (GWh)

Imports include Rwanda's take from the shared plants (section 2).

| Year | Generation | Imports (incl. shared) | of which shared plants | Exports | Supplied (consumption) | Losses | Sold in Rwanda |
|---|---|---|---|---|---|---|---|
| 2015 | 512.4 | 86.8 | 61.1 (Rusizi II) | 2.9 | 596.4 | 127.6 | 468.8 |
| 2016 | 571.7 (incomplete) | 73.1 | n/a | 4.4 | 685.0 | 144.8 | 540.2 |
| 2017 | 672.5 | 76.7 | 44.8 (NISR) | 4.1 | 745.1 | 149.2 | 595.9 |
| 2018 | 728.0 | 93.8 | 64.2 (NISR) | 4.5 | 817.3 | 163.4 | 654.0 |
| 2019 | 779.8 | 96.2 | 61.9 | 5.4 | 870.6 | 167.1 | 703.5 |
| 2020 | 790.2 | 104.8 | 77.2 | 5.9 | 889.0 | 174.0 | 715.0 |
| 2021 | 898.0 | 107.1 | 76.2 | 9.7 | not published | | |
| 2022 | 1,034.0 | 97.3 | 65.4 | 9.1 | 1,122.2 | 196.6 | 925.6 |
| 2023 | 1,066.7 | 208.0 | 98.2 | 10.7 | 1,264.0 | 217.0 | 1,047.0 |
| 2024 | 1,186.8 | 288.4 | 194.6 | 19.6 | not published | | |

Generation + imports - exports equals the published electricity supplied to within 1 kWh in 2017-2023 (2015: 0.03 GWh).

### 4.3 Trade by partner (GWh; full detail in `RWA_trade.csv`)

| Year | DR Congo imports (Rusizi I, SNEL) | DR Congo exports (Kamanyola, Goma) | Uganda imports (Kabale; Mirama-Shango from 2023) | Uganda exports (Cyanika-Kisoro; Mirama from 2024) | Rusizi II | Rusumo | Mururu II exports (partner not given) |
|---|---|---|---|---|---|---|---|
| 2015 | 23.3 | 0.0 | 2.4 | 2.8 | 61.1 | | 0.08 |
| 2017 | 19.7 | 0.0 | 12.8 | 3.9 | 44.8 | | 0.31 |
| 2018 | 21.1 | 0.3 | 8.4 | 3.8 | 64.2 | | 0.22 |
| 2019 | 26.7 | 1.0 | 7.5 | 4.3 | 61.9 | | 0.05 |
| 2020 | 20.9 | 1.5 | 6.7 | 4.5 | 77.2 | | 0.02 |
| 2021 | 22.9 | 4.0 | 8.0 | 5.7 | 76.2 | | 0.03 |
| 2022 | 24.8 | 2.3 | 7.0 | 6.8 | 65.4 | | 0.11 |
| 2023 | 18.6 | 2.8 | 91.2 | 7.6 | 79.8 | 18.4 (exports 0.002) | 0.24 |
| 2024 | 0.0 | 3.0 | 93.8 | 16.2 | 92.2 | 102.4 (exports 0.13) | 0.19 |

2016: totals only (imports 73.1, exports 4.4).

### 4.4 Capacity (MW, domestic plants, fiscal year end)

| Date | Hydro | Gas (methane) | Coal (peat) | Oil & Other Fossil | Solar | Total domestic | Source |
|---|---|---|---|---|---|---|---|
| 30 June 2020 | 94.7 | 29.8 | 15.0 | 58.8 | 12.1 | 210.3 | REG AR 2019-20 (plus 18.1 "Import") |
| 30 June 2023 | 109.7 | 29.8 | 85.0 | 58.8 | 12.1 | 295.3 | REG AR 2022-23 Annex 2 (sum of plants, equal to the 295.30 MW in the text; plus 58.1 imports and shared) |
| 30 June 2024 | 109.7 | 85.8 | 85.0 | 28.8 | 12.1 | 321.3 | REG 2023-24 Table 3 (plus 46.1 import, 39 shared) |
| 30 June 2025 | | | | | | 462.82 incl. imports and shared | MININFRA FY 2024-25 |

In the June 2023 list Shema Power (SPLK, methane) has no capacity; in June 2024 methane is 85.79 MW (Shema 56 MW added, per the 2023-24 report). Peat rose from 15 to 85 MW when Hakan reached 70 MW (FY 2022-23).

### 4.5 Peak demand (MW)

| Year | MW | When | Basis |
|---|---|---|---|
| 2017 | 133.94 | Q4 2017 | calendar, published annual maximum |
| 2018 | 138.71 | Q2 2018 | calendar |
| 2019 | 146.91 | Q4 2019 | calendar |
| 2020 | 154.79 | Q4 2020 | calendar |
| 2021 | 170.66 | Q4 2021 | calendar, highest of four published quarterly peaks (chart labels) |
| 2022 | 185.16 | Q4 2022 | calendar |
| 2023 | 210.94 | Q3 2023 | calendar |
| FY 2019-20 | 151.02 | February 2020 | REG |
| FY 2021-22 | 178.71 | June 2022 | REG |
| FY 2022-23 | 201.46 | 9 June 2023 | REG |
| FY 2023-24 | 233.74 | 13 June 2024 | REG |

Definition: "system peak demand" (EUCL-REG). Gross or net, and the treatment of exports, are not stated.

### 4.6 Tariffs 2025

See `RWA_tariffs.csv` and `RWA_fx_tax.md`. Residential blocks (RWF/kWh, VAT excluded): 89 / 212 / 249 until 30 September 2025 (blocks 0-15, 15-50, >50 kWh); 89 / 310 / 369 from 1 October 2025 (blocks 0-20, 20-50, >50 kWh). Large industry energy charge: 94 RWF/kWh until 30 September, 110 RWF/kWh from 1 October (category redefined). VAT 18% on top. FX 2025: 1,428.48 RWF/USD (BNR).

The explorer's tariff layer has 0.18 USD/kWh (households) and 0.15 USD/kWh (industry), unsourced. At 1,428.48 RWF/USD the 2025 rates before VAT are: households at 300 kWh 0.166 USD/kWh (January-September) and 0.241 USD/kWh (October-December); large industry 0.066 and 0.077 USD/kWh.

## 5. Comparison with the explorer

### 5.1 Generation, Ember vs official (GWh)

| Year | Coal: Ember / REG | Gas | Oil | Hydro | Solar | Total | Demand: Ember / official |
|---|---|---|---|---|---|---|---|
| 2015 | 0 / 0 | 20 / 16 | 200 / 123 (+80 thermal) | 280 / 280 | 10 / 13 | 510 / 512 | 590 / 596 |
| 2016 | 10 / 5 | 100 / 151 | 210 / 65 (+67 thermal) | 300 / 269 | 20 / 14 | 640 / 572 (incomplete) | 710 / 640 |
| 2017 | 20 / 25 | 110 / 202 | 220 / 115 (+13 thermal) | 280 / 303 | 20 / 14 | 650 / 673 | 720 / 745 |
| 2018 | 30 / 32 | 210 / 203 | 240 / 126 | 310 / 350 | 30 / 18 | 820 / 728 | 910 / 817 |
| 2019 | 20 / 19 | 210 / 211 | 190 / 191 | 400 / 341 | 22 / 18 | 842 / 780 | 872 / 871 |
| 2020 | 30 / 26 | 210 / 206 | 90 / 90 | 530 / 450 | 25 / 18 | 885 / 790 | 905 / 889 |
| 2021 | 40 / 43 | 220 / 219 | 150 / 150 | 550 / 469 | 26 / 18 | 986 / 898 | 1,006 / 995 |
| 2022 | 50 / 134 | 210 / 209 | 180 / 184 | 560 / 489 | 30 / 18 | 1,030 / 1,034 | 1,050 / 1,122 |
| 2023 | 170 / 171 | 300 / 299 | 90 / 87 | 500 / 492 | 36 / 18 | 1,096 / 1,067 | 1,196 / 1,264 |
| 2024 | 170 / 127 | 300 / 511 | 100 / 9 | 520 / 523 | 40 / 18 | 1,130 / 1,187 | 1,220 / 1,456 |

Official demand = generation + imports (incl. shared plants) - exports; it equals RURA's electricity supplied.

What explains the differences:

- **2015-2018 oil and gas.** Ember's oil is too high and its gas too low in 2016-2017. KivuWatt (methane) produced 202 GWh in 2017; Ember has 110 GWh of gas. Ember's 2018 total (820) is 92 GWh above REG (728).
- **Hydro 2019-2022.** Ember hydro minus REG hydro is close to Rusizi II: 2019 +59 (Rusizi II 62), 2020 +80 (77), 2021 +81 (76), 2022 +71 (65). Ember seems to count the shared plant as domestic generation in these years, then again in demand.
- **Peat 2022.** Ember 50 vs REG 134 GWh (Hakan 112 GWh).
- **Solar.** Ember is about twice REG from 2022 (36-40 vs 18 GWh). REG counts grid plants only (Jali, GigaWatt, Nasho). Ember may include off-grid solar home systems; not checked.
- **2024.** Ember repeats 2023 for peat, methane and oil. REG: methane 511 GWh (KivuWatt 215, Shema 296), fuel oil 9 GWh (Jabana II only; the SO Energy rentals stopped in 2023).
- **Demand 2023-2024.** Ember's demand leaves out the shared plants (98 GWh in 2023, 195 GWh in 2024, when Rusumo started fully).

### 5.2 Capacity, Ember vs REG (MW)

| | Hydro | Gas | Coal (peat) | Oil | Solar | Total |
|---|---|---|---|---|---|---|
| Ember 2020 | 120 | 30 | 10 | 70 | 10 | 240 |
| REG 30 June 2020 | 94.7 | 29.8 | 15.0 | 58.8 | 12.1 | 210.3 |
| Ember 2024 | 150 | 90 | 90 | 40 | 20 | 390 |
| REG 30 June 2024 | 109.7 | 85.8 | 85.0 | 28.8 | 12.1 | 321.3 |

Ember's hydro is about 40 MW above REG's domestic hydro in 2024. REG counts 39 MW of shared plants separately (Rwanda's share of Rusizi II and Rusumo). Ember probably includes them.

### 5.3 Trade, EAPP vs REG

The explorer's trade file holds the EAPP net flow Uganda to Rwanda: 0, 0, 0, 93.0, 89.77 GWh (2020-2024).

| Year | EAPP (net, UGA->RWA) | REG imports from Uganda | REG exports to Uganda | REG net from Uganda |
|---|---|---|---|---|
| 2020 | 0 | 6.7 | 4.5 | 2.2 |
| 2021 | 0 | 8.0 | 5.7 | 2.4 |
| 2022 | 0 | 7.0 | 6.8 | 0.3 |
| 2023 | 93.0 | 91.2 | 7.6 | 83.7 |
| 2024 | 89.77 | 93.8 | 16.2 | 77.6 |

- 2023: REG records 85.26 GWh through Mirama-Shango (UETCL) and 5.98 GWh through Kabale. RURA's quarterly imports jump to 61.0 GWh in Q3 2023 from 7-15 GWh in earlier quarters. So the large flows started before October 2023. The Nile Basin Initiative says the grids were synchronised in June 2023 and that trading began in October 2023. Commercial trading may have started in October, but energy flowed from mid-2023. The EAPP 93 GWh is consistent with REG.
- 2024: EAPP 89.77 GWh is close to REG's gross Mirama-Shango imports (90.99 GWh), not to the net (REG also exported 9.06 GWh to Uganda through Mirama-Shango and 7.18 GWh through Cyanika).
- The EAPP file has no flows with DR Congo: REG shows 19-27 GWh a year imported from Rusizi I (SNEL) up to 2023, and 1-4 GWh a year exported at Kamanyola and Goma. It also has no row for the shared plants.

## 6. Open doubts

1. **2016 generation is incomplete** (KivuWatt missing in Q1 2016). No other 2016 source was found: the NISR yearbooks skip 2016 (the 2018 edition repeats 2011-2015, the 2019 edition starts at 2017), and the RURA reports for September and December 2016 are not on the site.
2. **NISR 2015 differs from RURA 2015.** The NISR yearbooks 2016-2018 give 2015 domestic production of 523.7 GWh and imports of 41.6 GWh; RURA gives 512.4 and 86.8 GWh. NISR's 2015 imports look like part of a year. RURA is used: its year closes with electricity supplied.
3. **NISR vs RURA 2017.** NISR Yearbook 2019 gives 665.3 GWh for 2017, RURA 672.5 GWh. NISR has visible copying errors (Nkora repeats Rugezi's 4,984,604 kWh). RURA is used.
4. **Fuel of SES KSEZ and CIMERWA** (80 GWh in 2015, 67 GWh in 2016, 13 GWh in 2017) is not stated. Probably diesel or fuel oil; kept as Thermal.
5. **Peat under Coal.** Gishoma and Hakan burn peat. Shown as Coal to match Ember's convention; the explorer may prefer "Other".
6. **2021 annual peak** (170.66 MW) is the highest of four quarterly peaks read from chart labels, not a figure printed as the annual peak.
7. **Calendar 2024 peak** not published in the sources found. Q1 2024 228.87 MW, Q2 2024 233.74 MW (13 June 2024); H2 2024 unknown.
8. **Capacity** exists only at fiscal-year ends and not for every year (FY 2020-21 and 2021-22 reports not reachable). The MININFRA June 2025 figure (462.82 MW, also 466.4 MW on the same page) includes imports under contract and the shared plants, with no split in MW.
9. **"Regulatory fee"** excluded from the 2020 tariffs: rate not found.
10. **Mururu II exports** (0.02-0.31 GWh a year) have no partner in the source. Mururu II is the Rwandan substation of the Rusizi II plant.
11. **2025**: no annual generation, trade or peak found. RURA has not published reports after Q2 2024; the NISR Yearbook 2026 was not found on 2026-12-20.

## 7. Sources tried without result

- RURA statistics reports after Q2 2024: not on https://rura.rw/sectors/energy/statistics. The older URL pattern `rura.rw/fileadmin/Documents/Energy/Statistics/...` gives 404.
- REG website: https://www.reg.rw/what-we-do/generation/ gives a plant list without a date and with totals that do not match (332.6, 390, 406.402, 472.95 MW on the same page). The tariff page (/customer-service/tariffs/) and several REG PDF links give 404. Used the Internet Archive for the three REG annual reports.
- REG Annual report 2020-2021 (ESMAP RISE library): 403 Forbidden; no archive copy.
- NISR Statistical Yearbook 2026: not found.
- Annual peak for calendar 2024 and 2025: not found in REG, RURA or MININFRA documents.
- The New Times article on Rwanda-Uganda power trading: 403.

## Exchange rate and taxes (tariff)


All sources accessed 2026-12-20. Saved copies are under `data-source/raw/RWA/`.

## 1. Exchange rate, calendar 2025

**1,428.48 RWF per USD** (1,428.478275501643), average for 2025.

- Source: National Bank of Rwanda (BNR), "Monthly average Exchange rate for USD EURO GBP DTS YEN, up to September 2026", sheet "Sheet1", row " Annual Average 2025" (row 385 of the sheet), column "USD".
- URL: https://www.bnr.rw/documents/Monthly_average_Exchange_rate_for_USD_EURO_GBP_DTS_YEN._up_to_SEPTEMBER_2026.xlsx, listed by the BNR site page "Monthly and Annual Exchange Rates" (https://www.bnr.rw/avgexchangerate, file list served at https://www.bnr.rw/fmdavg).
- Saved as `BNR/Monthly_average_Exchange_rate_for_USD_EURO_GBP_DTS_YEN._up_to_SEPTEMBER_2026.xlsx`.
- Same file: monthly averages from 1,388.43 (January 2025) to 1,452.29 (December 2025). Annual average 2024: 1,318.13.

## 2. Taxes on electricity in 2025

**VAT 18%.**

- Law nº 049/2023 of 05/09/2023 establishing value added tax, Article 4 "Rates of value added tax": "(b) or 18% for other goods and services supplied in Rwanda or imported".
- Electricity is not in the zero-rated list (Article 7) or the exempted list (Article 8). Article 8 exempts "energy supply equipment" on a ministerial list, not the supply of electricity.
- Source: Rwanda Revenue Authority, compilation of the 2023 tax laws, https://www.rra.gov.rw/fileadmin/user_upload/LAW_ESTABLISHING_VALUE_ADDED_TAX.pdf (Law nº 049/2023 starts at printed p.62). Saved as `RRA/LAW_ESTABLISHING_VALUE_ADDED_TAX.pdf`.

**The published tariffs exclude VAT.**

- January-September 2025: RURA Board Decision N°01/BD/ER-EWS/RURA/2020 of 17/01/2020, Annex, column "Tariff (VAT and regulatory fee Exclusive) - FRW/kWh". In force from 21 January 2020.
- October-December 2025: RURA public notice of 17 September 2025, effective 1 October 2025, column "Tariff (VAT Exclusive) Frw/kWh".

**Regulatory fee.** The 2020 decision also excludes a "regulatory fee". I did not find its rate or legal base in the sources read. The 2025 notice does not mention it.

## 3. Tariffs in force during 2025 (detail in `RWA_tariffs.csv`)

| Period | Residential blocks (RWF/kWh, VAT excl.) | Large industry energy charge (RWF/kWh, VAT excl.) |
|---|---|---|
| 1 Jan - 30 Sep 2025 | 0-15 kWh: 89; 15-50 kWh: 212; >50 kWh: 249 | 94 (more than 660,000 kWh/year, smart meter); flat 106 without smart meter |
| 1 Oct - 31 Dec 2025 | 0-20 kWh: 89; >20-50 kWh: 310; >50 kWh: 369 | 110 (manufacturing, 1,000,000 kWh/year or more, smart meter); flat 124 without smart meter; steel, mining and cement 97 |

A household using 300 kWh a month, with blocks applied to successive slices, pays before VAT:

- before October 2025: 15 x 89 + 35 x 212 + 250 x 249 = 71,005 RWF, i.e. 236.7 RWF/kWh on average;
- from October 2025: 20 x 89 + 30 x 310 + 250 x 369 = 103,330 RWF, i.e. 344.4 RWF/kWh on average.

These two averages are computed here from the published blocks. Neither text says in so many words that the blocks apply to successive slices; the 2025 notice speaks of the "first block" being widened from 15 to 20 kWh, which fits that reading.
