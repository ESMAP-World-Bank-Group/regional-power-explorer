<!-- Source inventory written during the data review pilot (16 December 2026) by a research
     agent; figures used in the explorer were checked again before publication (see
     ../PILOT_TUR_IND.md). "<working folder>" was a temporary folder, not kept. -->

# India (IND): official sources for the RPE data review (pilot)

Access date for every source below: 2026-12-16. Units: GWh = MU; MW. FY = Indian fiscal year April to March (FY2024-25 = 1 Apr 2024 to 31 Mar 2025). CY = calendar year. "CEA" = Central Electricity Authority (Ministry of Power). "Utilities" = CEA's term for grid power stations (public, IPP, central). "Non-utilities" = captive plants of industries (CEA threshold: demand of 0.5 MW and above from FY2021-22; 1 MW and above before).

CEA report links: CEA now serves reports through listing pages `https://cea.nic.in/reports/dashboardView?...` and files at `https://cea.nic.in/api/dashboardReports/download-pdf/en/<token>` (or `download-excel/en/<token>`). The tokens below all worked today, but another session observed that tokens can change when the listing is reloaded, so the listing page is the stable reference.

---

## (a) Summary: what is available and what is not

1. **Ember's annual India series includes captive generation.** Ember's methodology (v1.6, India section) says annual generation comes from the Energy Institute (EI), and that CEA monthly coal "covers only power fed into the grid. It is therefore lower than annual data, which includes captive industrial generation." The numbers confirm it.
   - Ember 2024 total: 2,036,520 GWh.
   - CEA calendar-2024 utility generation, which I built from CEA monthly reports: 1,804,918 GWh.
   - Adding a time-weighted share of CEA's FY captive generation gives 2,037,217 GWh (-0.03%).
   - On fuels, Ember nuclear and wind equal CEA utility calendar-year values exactly (within 30 GWh). Ember hydro is within 0.4%. Ember coal and gas exceed CEA utility values by about the captive steam and captive gas generation.
2. **Annual generation by fuel, FY2019-20 to FY2024-25, utilities and captive separately, is fully available.**
   - Sources: CEA General Review (All India Electricity Statistics) editions 2021 to 2025 (Table 4.1); RE split from CEA RE generation reports and GR Table 4.7. FY2024-25 (provisional) comes from MoSPI Energy Statistics India 2026 (Tables 3.6 A/B).
   - FY2025-26 utilities only: provisional, from CEA monthly reports (Executive Summary March 2026; NPP March 2026). FY2025-26 captive is not yet published.
   - The General Review for FY2024-25 (GR 2026) is not yet on the CEA site.
3. **Monthly utility generation by fuel is machine-readable. Captive generation is not available monthly at all.**
   - Sources: CEA RE generation reports in Excel, monthly since Sep 2020; CEA/NPP monthly conventional generation reports in xls, by sub-report, no login.
   - With these I built CY2023, CY2024 and CY2025 utility generation by fuel (table Q3).
   - A calendar-year all-plant series (Ember's definition) cannot be built from monthly data alone, because captive generation is published only by FY.
4. **Capacity.**
   - CEA monthly installed-capacity reports give utilities at 31 Dec 2023, 2024 and 2025. RES comes from MNRE and includes rooftop and off-grid solar. Totals: 428,299 / 462,065 / 513,730 MW.
   - Latest captive: 80,926 MW at 31.03.2024 (GR 2025) and 81,700 MW (P) at 31.03.2025 (MoSPI).
   - Ember's 2025 total of 555,460 MW is about CEA utilities 513,730 MW plus captive gas and diesel, plus about 24 GW more coal (GEM). Ember hydro is lower by about 7 GW (pumped storage, hypothesis).
5. **Power Supply Position, FY2015-16 to FY2025-26: complete.** Source: CEA monthly Energy and Peak PSP reports, March issues, plus LGBR 2026-27. These are grid figures compiled from state utilities (requirement at state level). They are not comparable to Ember's demand.
6. **Calendar-year peak demand met.**
   - CEA monthly "Peak Met" maxima are available and official for every year: 2024 = 249,854 MW (May); 2025 = 242,493 MW (June).
   - The Grid-India SCADA daily maxima with time come from a third-party parse of the official PSP files, or from ministry statements. Grid-India's own servers are not reachable from the WB network. See Q6.
7. **Hourly demand 2025.**
   - The official source is the Grid-India daily PSP report, sheet "TimeSeries": 15-minute all-India demand met, from about 4 Nov 2024. Grid-India blocks non-Indian IPs, so it is not downloadable from here.
   - New find: the CEA site serves 2-minute all-India demand met and generation by source as JSON, with no login and reachable from the WB laptop. It holds data only from 25 Oct 2026 onward, so it does not cover 2025.
8. **Cross-border trade.**
   - Official net trade by partner (Bhutan, Nepal, Bangladesh, Myanmar) exists by FY, FY2013-14 to FY2024-25: CERC Table-35, from Grid-India monthly reports.
   - Gross imports and exports by partner exist only patchily: Parliament answers, CEA GR Table 6.x.
   - No monthly or calendar-year series was obtainable.
9. **Tariffs.** The CEA tariff book (March 2026 edition, rates as on 31.03.2026) has no All-India average. It gives only state and utility rates plus national maximum and minimum. The app's 0.085 / 0.065 USD/kWh has no source.

---

## (b) Tables by question

### Q1. Definitions: Ember's coverage vs CEA

| Item | Value / statement | Source | Location | URL |
|---|---|---|---|---|
| Ember annual India generation source | "Annual electricity generation is taken from EI. Annual net imports are taken from the EIA." Monthly generation is from CEA. | Ember, "Data Methodology" (PDF title "Ember Methodology v1.6") | India section, PDF p.49 | https://files.ember-energy.org/public-downloads/ember_electricity_data_methodology.pdf |
| Captive treatment (India) | "Monthly Coal generation data covers only power fed into the grid. It is therefore lower than annual data, which includes captive industrial generation." | same | PDF p.49 | same |
| Captive treatment (general) | Captive power "is generally included in national yearly statistics, but may be excluded from monthly statistics... We include this data whenever possible". | same | "Captive power", PDF p.13 | same |
| Latest-year method | The latest year is projected by "applying absolute changes by fuel from available annualised monthly data to historical annual values". So Ember 2025 is partly an estimate. | same | PDF p.11 | same |
| Ember capacity | "Coal capacity is taken from GEM. All other capacity data is taken from IRENA." | same | PDF p.49 | same |
| Ember subnational note | "The annual data is from BP and includes estimation for captive generation, which this dataset does not." | Ember, "Methodology for India's subnational data" (Nov 2022) | p.1 | https://ember-energy.org/app/uploads/2024/11/Ember-India-Data-Methodology.pdf |
| Ember total generation 2024 (app) | 2,036,520 GWh, CY | App (Ember) | sum of 8 fuels | - |
| CEA total gross generation FY2023-24, utilities + non-utilities | 1,958,277.77 GWh (utilities 1,734,375.08 + non-utilities 223,902.69) | CEA General Review 2025 (data 2023-24, Nov 2025) | Table 1.0, PDF p.25 | https://cea.nic.in/api/dashboardReports/download-pdf/en/d5c498e6-f3d0-4c9d-8f1d-d049766d83db (listing: https://cea.nic.in/reports/dashboardView?headingId=107&subHeadingId=1001&subSubHeadingId=10084&lang=en) |
| CEA total gross generation FY2024-25 (P), utilities + non-utilities | 2,059,312 GWh (utilities 1,824,214 + non-utilities 235,098) | MoSPI, Energy Statistics India 2026 (30 Mar 2026), source CEA | Table 3.6(A) PDF p.67; Table 3.6(B) PDF p.68 | https://www.mospi.gov.in/uploads/publications_reports/publications_reports1776236408576_e41fac2e-cde2-4002-9055-aa42a4140c25_Energy_Statistics_India_2026_Final.pdf |
| CEA CY2024 utility generation (built from monthly reports) | 1,804,918 GWh | CEA/NPP monthly reports (method in Q3) | Q3 table | Q3 |
| Consistency check (not a conversion) | CY2024 utilities 1,804,918 + 0.25 x FY23-24 captive + 0.75 x FY24-25 captive (232,299) = 2,037,217 GWh. Ember 2,036,520 is -0.03%. The same check for 2023 gives 1,925,963 against Ember 1,918,260 (-0.40%). | my calculation | - | - |

Conclusion: Ember's annual series is on an all-plants basis, utilities plus captive, and its totals agree with CEA within 0.5%. Fuel-level differences above 2%, after aligning definitions, are listed under Q3.

### Q2. CEA annual generation by fuel, FY, GWh (gross)

**Utilities.**

| FY | Coal + lignite ("Steam") | Gas | Diesel | Nuclear | Large hydro (>25 MW) | Wind | Solar | Biomass | Bagasse | Small hydro | Others (WtE) | RES total | Utilities total | Source |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2019-20 | 994,196.99 | 48,442.64 | 198.53 | 46,472.45 | 155,769.12 | 64,646.37 | 50,131.10 | 2,937.96 | 10,804.46 | 9,451.23 | 365.90 | 138,337.02 | 1,383,416.75 | Note 1 |
| 2020-21 | 981,443.23 | 50,944.00 | 223.54 | 43,029.08 | 150,299.52 | 60,149.95 | 60,402.25 | 3,512.98 | 11,302.85 | 10,258.41 | 1,621.06 | 147,247.51 | 1,373,186.88 | Note 2 |
| 2021-22 | 1,078,581.47 | 36,015.77 | 214.15 | 47,112.06 | 151,627.33 | 68,640.07 | 73,483.94 | 3,482.70 | 12,573.88 | 10,463.54 | 2,268.17 | 170,912.30 | 1,484,463.08 | Note 3 |
| 2022-23 | 1,182,095.92 | 23,885.04 | 409.46 | 45,861.09 | 162,098.77 | 71,814.16 | 102,014.24 | 3,161.32 | 12,863.16 | 11,170.61 | 2,529.18 | 203,552.68 | 1,617,902.96 | Note 4 |
| 2023-24 | 1,294,852.39 | 31,295.95 | 400.58 | 47,937.41 | 134,053.93 | 83,385.35 | 115,975.11 | 3,417.19 | 10,825.59 | 9,485.04 | 2,746.55 | 225,834.83 | 1,734,375.09 | Note 5 |
| 2024-25 (P) | 1,331,867 | 31,580 | 443 | 56,681 | 148,634 | 83,347.19 | 144,150.23 | 3,738.67 | 9,335.32 | 11,568.04 | 2,869.73 | 255,009 | 1,824,214 | Note 6 |
| 2025-26 (prov., monthly) | 1,280,668.84 | 26,026.36 | 435.41 | 55,190.52 | 167,203.78 | 106,700 | 174,760 | 4,140 | 9,940 | 12,010 | 3,030 | 310,590 | about 1,840,110 (excludes Bhutan import of 7,831.24) | Note 7 |

**Non-utilities (captive).**

| FY | Hydro | Steam (coal etc.) | Diesel | Gas | RES | Total | Threshold | Source |
|---|---|---|---|---|---|---|---|---|
| 2019-20 | 348.04 | 205,545.78 | 1,919.32 | 25,443.15 | 6,310.47 | 239,566.75 | 1 MW and above | GR 2021 Table 4.1 (PDF p.70) |
| 2020-21 | 339.12 | 193,142.60 | 2,504.19 | 21,683.55 | 7,157.94 | 224,827.40 | 1 MW and above | GR 2022 Table 4.1 (PDF p.68) |
| 2021-22 | 356.66 | 179,235.45 | 2,104.51 | 20,801.17 | 6,812.98 | 209,310.77 | 0.5 MW and above | GR 2023 Table 4.1 (PDF p.71) |
| 2022-23 | 290.70 | 179,831.20 | 2,035.36 | 21,086.63 | 8,687.92 | 211,931.81 | 0.5 MW and above | GR 2024 Table 4.1 (PDF p.82) |
| 2023-24 | 273.57 | 183,093.29 | 10,157.69 | 21,677.33 | 8,700.81 | 223,902.69 | 0.5 MW and above | GR 2025 Table 4.1 (PDF p.73) and Table 1.6 (PDF p.31) |
| 2024-25 (P) | 380 | 186,900 | 12,010 | 23,008 | 12,800 | 235,098 | as reported | MoSPI ES 2026 Table 3.6(B), PDF p.68 |
| 2025-26 | not yet published | | | | | | | |

**Utilities + non-utilities, and energy available (GR Table 1.0).** Energy available = total generation + net import.

| FY | Total generation | Net import (+) / export (-) | Total energy available | Source |
|---|---|---|---|---|
| 2019-20 | 1,622,983.50 | -3,140.31 | 1,619,843.19 | GR 2021 Table 1.0, PDF p.23 |
| 2020-21 | 1,598,014.28 | -25.85 | 1,597,988.43 | GR 2022 Table 1.0, PDF p.22 |
| 2021-22 | 1,693,773.84 | -1,275.39 | 1,692,498.46 | GR 2023 Table 1.0, PDF p.23 |
| 2022-23 | 1,829,834.78 | -6,152.16 | 1,823,682.61 | GR 2024 Table 1.0, PDF p.28 |
| 2023-24 | 1,958,277.77 | -5,147.95 | 1,953,129.82 | GR 2025 Table 1.0, PDF p.25 |
| 2024-25 (P) | 2,059,312 | not in MoSPI table | - | MoSPI ES 2026 Table 3.6(B) |

Notes on sources:
1. **FY2019-20.**
   - Conventional, nuclear, large hydro, RES total and the captive table: CEA General Review 2021, Table 4.1, PDF p.70 (printed p.53). File token 8ad25bcb-be87-4704-83cf-9b00ea8337a0.
   - RES split: CEA RE Project Monitoring Division, "Monthly Report of Renewable Generation", March 2021, sheet "Overview March 2021", column "April'2019-March'2020". Excel token 90366358-0e5a-422f-bed5-5b84201714b2 (listing: https://cea.nic.in/reports/dashboardView?headingId=107&subHeadingId=1003&subSubHeadingId=10068&lang=en).
2. **FY2020-21.**
   - Conventional: GR 2022, Table 4.1, PDF p.68 (printed p.52). Token 25ae0df7-7c77-4879-82b4-318c745b2878.
   - RES split: same March 2021 RE report, column "April'2020-March'2021".
3. **FY2021-22.**
   - Conventional: GR 2023, Table 4.1, PDF p.71 (printed p.59). Token 746b66c1-bbfe-464e-a87c-25b40442ba53.
   - RES split: RE report March 2022, sheet "Overview March 2022". Excel token d63d7e37-2e27-4d17-a4af-0fccecbc40a4.
4. **FY2022-23.**
   - Conventional: GR 2024, Table 4.1, PDF p.82 (printed p.66; the page is rotated, so text extracts reversed). Token 40f442d4-5586-4917-9a1b-69b5ddddf229.
   - RES split: GR 2024 Table 4.7, PDF p.90 (printed p.74).
   - GR 2025 restates FY2022-23 utilities as 1,617,904.85 and RES as 203,554.56.
5. **FY2023-24.**
   - Conventional: GR 2025, Table 4.1, PDF p.73. RES split: Table 4.7, PDF p.79. Token d5c498e6-f3d0-4c9d-8f1d-d049766d83db.
   - Column headings in GR Table 4.7: Wind, Solar, Biomass, Bagasse, Small Hydro, Waste to Energy.
6. **FY2024-25 (P).**
   - Conventional and RES total: MoSPI Energy Statistics India 2026, Table 3.6(A), PDF p.67.
   - RES split: CEA RE report March 2025, sheet "Overview March 2025", column "April 2024-March 2025". Excel token ecfd3b85-1a43-4d94-be92-60dac5862c82. Its total excluding large hydro, 255,009.19, equals MoSPI's figure.
   - Cross-check: CEA Executive Summary March 2025, p.5. It gives thermal 1,363.89 BU, nuclear 56.68, large hydro 148.63, RES 255.01, Bhutan import 5.48, and an All-India total of 1,829.70 BU that includes the Bhutan import.
7. **FY2025-26 (provisional actuals; no GR or MoSPI yet).**
   - Thermal split: NPP sub-reports for March 2026.
     - Sub-report 1, thermal: 1,307,130.61; nuclear 55,190.52; hydro 167,203.78; Bhutan import 7,831.24.
     - Sub-report 15, "TOTAL EXCL. COAL/L": 26,461.77; diesel 435.41.
     - Coal + lignite = thermal minus "excl. coal" (my calculation).
   - RES by source: CEA Executive Summary March 2026, p.6 ("All India Generation From Renewables", Apr-25 to Mar-26: wind 106.70, solar 174.76, biomass 4.14, bagasse 9.94, small hydro 12.01, others 3.03, total 310.59 BU), converted to GWh by x1000. Exec Summary token 0a258484-9f56-463f-91bf-9060ac6e2243 (listing: https://cea.nic.in/reports/dashboardView?headingId=107&subHeadingId=1003&subSubHeadingId=10071&lang=en).
   - Exec Summary p.5 All India = 1,847.94 BU including Bhutan import.

Definitions: CEA "Steam" is coal plus lignite; "Gas" includes naphtha/liquid-fuel combined cycle; "RES" excludes large hydro; "Hydro" excludes Bhutan imports. All figures are gross generation.

### Q3. Monthly generation by fuel (CEA): availability, and calendar-year utility figures built from it

| Dataset | Content | Format, access | Coverage | URL |
|---|---|---|---|---|
| CEA "Monthly Renewable Energy Generation" / "Monthly Report of Renewable Generation" (RE Project Monitoring Division) | Month and FY-to-date generation (MU) by wind, solar, biomass, bagasse, small hydro, others, large hydro; state-wise; installed and monitored capacity | xlsx (also PDF); no login | xlsx from 2020-09 to 2026-10, with some months PDF only (for example 2026-03, 2026-05, 2026-07); PDF from 2016-04 | Listing: https://cea.nic.in/reports/dashboardView?headingId=107&subHeadingId=1003&subSubHeadingId=10068&lang=en ; files: https://cea.nic.in/api/dashboardReports/download-excel/en/<token> |
| CEA/NPP "Monthly Generation Reports (Actual)", 20 sub-reports | Month and FY-to-date generation (GWh) of monitored conventional utility stations. Sub-report 1 = All India thermal/nuclear/hydro/Bhutan import; 11 = coal/lignite stations; 12-14 = gas and liquid fuel by sector; 15 = diesel, with the line "TOTAL EXCL. COAL/L"; 17 = gas-based summary | xls and PDF; no login (the listing page is a POST form; the files are plain GET) | Checked Dec 2022 to Mar 2026 | Listing: https://npp.gov.in/monthlyGenerationReportsAct ; file pattern: https://npp.gov.in/public-reports/cea/monthly/generation/18_col_act/{YYYY}/{MON}//18_col_act-{N}_{YYYY}-{MON}.xls (for example .../2025/DEC//18_col_act-1_2025-DEC.xls) |
| CEA "Executive Summary on Power Sector" (monthly) | Month and FY-to-date generation (BU) by thermal, nuclear, large hydro, RES by source, Bhutan import; installed capacity; PSP | PDF only | 2006-01 to 2026-10 | Listing: https://cea.nic.in/reports/dashboardView?headingId=107&subHeadingId=1003&subSubHeadingId=10071&lang=en |
| CEA site JSON (home-page widgets) | 2-minute all-India generation by source (thermal, gas, hydro, nuclear, solar, wind) and demand met | JSON; no login | From 25 Oct 2026 only | https://cea.nic.in/api/merit-india/generation?date=YYYY-MM-DD ; https://cea.nic.in/api/merit-india/demand-met?date=YYYY-MM-DD |
| Captive (non-utility) generation | Not published monthly. Annual FY only (GR Ch.5; MoSPI). | - | - | - |
| NITI Aayog ICED, data.gov.in | Not used. The ICED API returns encrypted payloads (noted by the Q6/Q7 sub-search). data.gov.in was not checked in depth. | - | - | - |

**Calendar-year utility generation built from CEA monthly cumulative reports (GWh).** Method: CY(Y) = FY(Y-1/Y) - AprDec(Y-1) + AprDec(Y).
- AprDec(Y) and AprDec(Y-1) come from the December-Y report ("current" and "same period last year" columns).
- FY(Y-1/Y) comes from the March-(Y+1) report "last year" column (revised) where available, else the March-Y report.
- Coal + lignite = thermal minus "TOTAL EXCL. COAL/L"; gas + liquid = "TOTAL EXCL. COAL/L" minus diesel.
- Script: <working folder>\scripts_ind\cy_build.py.

| Fuel (utilities only) | CY2023 | CY2024 | CY2025 | Ember 2023 / 2024 / 2025 (app) | Comment |
|---|---|---|---|---|---|
| Coal + lignite | 1,265,109 | 1,328,212 | 1,284,282 | 1,445,440 / 1,517,900 / 1,474,150 | Ember is +180 to +190 TWh higher, about equal to captive steam (179.8 to 186.9 TWh per FY). Definitions differ; consistent. |
| Gas + liquid | 29,404 | 33,929 | 26,005 | 50,800 / 56,440 / 48,540 | Ember is +21 to +23 TWh higher, about equal to captive gas (21.1 to 23.0 TWh per FY). Consistent. |
| Diesel | 395 | 430 | 435 | Oil & other: 3,850 / 4,090 / 4,100 | **Difference over 2% after alignment.** Utility diesel 0.4 TWh plus CEA captive diesel (2.0 TWh FY22-23; 10.2 TWh FY23-24; 12.0 TWh FY24-25 P) is well above Ember's 4 TWh from 2023. |
| Nuclear | 48,204 | 54,704 | 53,815 | 48,200 / 54,700 / 53,830 | Equal (all within 15 GWh) |
| Large hydro | 138,953 | 144,808 | 165,309 | - | - |
| Small hydro | 9,869 | 11,160 | 12,079 | - | - |
| Hydro (large + small) | 148,822 | 155,968 | 177,388 | 149,430 / 156,530 / 177,970 | +0.3 to +0.4% (captive hydro is about 0.3 TWh) |
| Wind | 82,106 | 81,544 | 104,007 | 82,110 / 81,540 / 103,980 | Equal |
| Solar | 113,409 | 133,795 | 164,543 | 115,420 / 143,070 / 195,990 | **Difference over 2%:** +1.8% / +6.9% / +19.1%. CEA RE reports cover only "monitored capacity for which generation data is available" (solar: 85,899 MW of 105,646 MW installed at 31.03.2025, RE report March 2025). Ember probably adds rooftop, off-grid and captive solar. |
| Biomass + bagasse + others (WtE) | 17,604 | 16,336 | 17,174 | 23,010 / 22,250 / 23,040 | **Difference over 2%:** Ember is +5.4 to +5.9 TWh higher, probably captive bagasse/biomass cogeneration (captive RES 8.7 to 12.8 TWh per FY). |
| Bhutan import (in CEA generation reports) | 4,761 | 5,284 | 7,985 | - | Import, not generation |
| **Total utilities** | **1,705,053** | **1,804,918** | **1,827,649** | 1,918,260 / 2,036,520 / 2,081,600 | Difference is about captive |

Source months used:
- **NPP sub-reports 1 and 15:** DEC-2022, MAR-2023, DEC-2023, MAR-2024, DEC-2024, MAR-2025, DEC-2025, MAR-2026.
- **CEA RE xlsx,** with Excel tokens:

  | Month | Excel token |
  |---|---|
  | 2022-12 | 14d6ed56-0a39-4085-810b-a628d5871363 |
  | 2023-03 | 577efe82-f69b-4db3-af94-9e571fe22c55 |
  | 2023-12 | 7e97b710-5d7c-4c15-b278-d4089b099292 |
  | 2024-03 | 682c6131-6212-4ad1-aeba-45db4c75967c |
  | 2024-12 | 1fa1266c-1c08-494a-bbb7-0fcd7bb7bed0 |
  | 2025-03 | ecfd3b85-1a43-4d94-be92-60dac5862c82 |
  | 2025-12 | 509280e9-9c17-43db-8a2e-fbd6d0ca40e2 |

- **Validation:** the FY totals implied by these reports reproduce the General Review values. For example, FY2023-24 coal + lignite = 1,326,548.93 - 31,696.52 = 1,294,852.41, against GR "Steam" 1,294,852.39.

### Q4. Installed capacity (MW)

**CEA utilities at 31 December.** Source: CEA "Installed Capacity" monthly report, All India table and the RES break-up box, PDF p.1. RES figures come from MNRE and include ground-mounted, rooftop, hybrid and off-grid/KUSUM solar.
- Listing: https://cea.nic.in/reports/dashboardView?headingId=107&subHeadingId=1003&subSubHeadingId=10014&lang=en
- File tokens:

  | Date | Token |
  |---|---|
  | 31.12.2023 | 58875441-e79f-4aab-a83b-b6862015c696 |
  | 31.12.2024 | fbcc3ef3-701e-47a1-8002-f683f8ce2a53 |
  | 31.12.2025 | 7b6b69dc-547c-4850-a6e7-9cce9d33adfb |
  | 30.11.2026 (Excel also available) | ab9b1429-b239-4d6c-a765-0fdd82bbdbff, PDF p.4 |

| Fuel | 31.12.2023 | 31.12.2024 | 31.12.2025 | 30.11.2026 (latest) | Ember 2023 / 2024 / 2025 (app) | Ember vs CEA, 2025 |
|---|---|---|---|---|---|---|
| Coal | 207,775.51 | 212,413.00 | 219,610.00 | 225,067.50 | - | - |
| Lignite | 6,620.00 | 6,620.00 | 6,620.00 | 6,370.00 | - | - |
| Coal + lignite | 214,395.51 | 219,033.00 | 226,230.00 | 231,437.50 | 237,500 / 241,490 / 250,650 | +10.8% (GEM, see below) |
| Gas | 25,038.21 | 24,818.21 | 20,122.42 | 19,144.02 | 31,500 / 31,320 / 26,620 | +32.3% (captive gas included by Ember) |
| Diesel | 589.20 | 589.20 | 589.20 | 288.34 | Oil & other: 19,130 / 19,200 / 19,320 | captive diesel included by Ember |
| Nuclear | 7,480.00 | 8,180.00 | 8,780.00 | 8,780.00 | 7,480 / 8,180 / 8,780 | 0.0% |
| Large hydro (includes pumped storage) | 46,910.17 | 46,968.17 | 50,914.66 | 52,314.66 | - | - |
| Small hydro (25 MW or less) | 4,986.75 | 5,100.55 | 5,158.61 | 5,189.26 | - | - |
| Hydro, large + small | 51,896.92 | 52,068.72 | 56,073.27 | 57,503.92 | 47,330 / 47,510 / 49,120 | -12.4% (-8.8% in 2023 and 2024) |
| Wind | 44,736.24 | 48,163.16 | 54,510.93 | 59,769.02 | 44,740 / 48,160 / 54,510 | 0.0% |
| Solar | 73,318.49 | 97,864.72 | 135,809.94 | 180,537.42 | 73,050 / 98,480 / 135,500 | -0.2% |
| Biomass / cogeneration | 10,261.81 | 10,728.21 | 10,757.31 | 10,869.17 | - | - |
| Waste to energy | 582.89 | 619.94 | 856.62 | 1,017.52 | - | - |
| Bio total | 10,844.70 | 11,348.15 | 11,613.93 | 11,886.69 | 10,460 / 10,930 / 10,960 | -5.6% (+1.9% against biomass/cogen alone) |
| RES total (excl. large hydro) | 133,886.18 | 162,476.58 | 207,093.41 | 257,382.39 | - | - |
| **Total utilities** | **428,299.27** | **462,065.16** | **513,729.69** | **569,346.92** | 471,190 / 505,270 / 555,460 | +8.1% |

**Captive (non-utility) capacity, latest.**

| Date | Hydro | Steam | Diesel | Gas | RES | Total | Source |
|---|---|---|---|---|---|---|---|
| 31.03.2024 | 120.01 | 46,064.31 | 19,604.07 | 6,204.31 | 8,933.36 | 80,926.07 | CEA GR 2025, Table 1.5, PDF p.30 (Table 1.0 prints 80,926.52; text p.18 prints RES 8,933.82) |
| 31.03.2025 (P) | 120 | 46,500 | 19,700 | 6,250 | 9,130 | 81,700 | MoSPI ES 2026, Table 2.3(B), PDF p.51; total utilities + non-utilities 556,912 MW |

Other reference points:
- Utilities at 31.03.2025 were 475,212 MW (MoSPI Table 2.3(A), PDF p.50; CEA Exec Summary March 2025, p.8: 475,211.80).
- Utilities at 31.03.2026 were 532,739.68 MW (CEA Exec Summary March 2026, p.9).

How Ember's 2025 total (555,460 MW) relates to CEA:
- **Equal to CEA/MNRE:** nuclear, wind and solar (solar includes rooftop and off-grid).
- **Gas,** 26,620: about CEA utility gas 20,122 plus captive gas 6,250 (31.03.2025 P) = 26,372 (+0.9%). For 2024: 24,818 + 6,204 = 31,022, against Ember 31,320 (+1.0%).
- **Oil and other fossil,** 19,320: about utility diesel 589 plus captive diesel 19,700 = 20,289 (-4.8%).
- **Coal,** 250,650, from GEM: 24.4 GW above CEA utility coal + lignite (226,230), and below utility plus captive steam (226,230 + 46,500 = 272,730). This is consistent with GEM covering captive units of 30 MW or more but not smaller ones (hypothesis, not verified).
- **Hydro,** 49,120: 6.95 GW below CEA large + small hydro; the gap was 4.6 GW in 2023 and 2024. This is consistent with IRENA excluding pure pumped storage, which CEA counts in large hydro (hypothesis; India's pumped-storage capacity was not checked).
- **Net:** 513,729.69 + 24,420 (coal) + 6,497.58 (gas) + 18,730.80 (oil) - 6,953.27 (hydro) - 653.93 (bio) - 309.94 (solar) - 0.93 (wind) + 0 (nuclear) = 555,460.

### Q5. All-India Power Supply Position by FY (CEA)

Definitions:
- "Energy Requirement" and "Energy Supplied" are in MU net. The report note says it is "compiled based on the data furnished by State Utilities/ Electricity Departments", at the state/system level, and that it "Excludes energy exported to Bangladesh".
- That makes it grid demand. Power-station auxiliary consumption and captive self-use are outside it (my inference from "net" and the utility coverage; not stated in the report).
- Do not compare it with Ember demand. The Ember-like official figure is GR Table 1.0 "Total Energy available in the Country" (Q2).
- "Peak Demand" = Peak Met + Demand not Met, in MW.

| FY | Energy requirement (MU) | Energy supplied (MU) | Gap (MU, %) | Peak demand (MW) | Peak met (MW) | Gap (MW, %) |
|---|---|---|---|---|---|---|
| 2015-16 | 1,114,408 | 1,090,850 | 23,558 (2.1) | 153,366 | 148,463 | 4,903 (3.2) |
| 2016-17 | 1,142,928 | 1,135,332 | 7,596 (0.7) | 159,542 | 156,934 | 2,608 (1.6) |
| 2017-18 | 1,213,326 | 1,204,697 | 8,629 (0.7) | 164,066 | 160,752 | 3,314 (2.0) |
| 2018-19 | 1,274,595 | 1,267,526 | 7,070 (0.6) | 177,022 | 175,528 | 1,494 (0.8) |
| 2019-20 | 1,291,010 | 1,284,444 | 6,566 (0.5) | 183,804 | 182,533 | 1,271 (0.7) |
| 2020-21 | 1,275,534 | 1,270,663 | 4,871 (0.4) | 190,198 | 189,395 | 802 (0.4) |
| 2021-22 | 1,379,812 | 1,374,024 | 5,787 (0.4) | 203,014 | 200,539 | 2,475 (1.2) |
| 2022-23 | 1,513,497 | 1,505,914 | 7,583 (0.5) | 215,888 | 207,231 | 8,657 (4.0) |
| 2023-24 | 1,626,132 | 1,622,020 | 4,112 (0.3) | 243,271 | 239,931 | 3,340 (1.4) |
| 2024-25 | 1,693,959 | 1,692,369 | 1,590 (0.1) | 249,856 | 249,854 | 2 (0.0) |
| 2025-26 | 1,707,493 | 1,706,985 | 508 (0.0) | 245,444 | 245,416 | 28 (0.0) |
| 2026-27 (anticipated, LGBR) | 1,886,625 | - | - | 271,643 | - | - |

Sources:
- **Energy:** CEA "Power Supply Position - Energy", March issue of each year, All India row, "April to March" columns. Listing: https://cea.nic.in/reports/dashboardView?headingId=107&subHeadingId=1003&subSubHeadingId=10010&lang=en

  | March issue | Token |
  |---|---|
  | 2016-03 | f886ddde-0f55-4634-b346-972ba063816e |
  | 2017-03 | f3771b3f-89fe-4ee2-80b1-535618abe988 |
  | 2018-03 | be8defec-fa3c-4529-9c01-5eede4594eec |
  | 2019-03 | 887ee89b-973f-47d3-af72-c01430885fbd |
  | 2020-03 | b8596ae5-aa18-49a1-9d09-31f05593825c |
  | 2021-03 | eee579f3-7484-47fe-bb93-644beebb80f6 |
  | 2022-03 | aa7c04fd-2faf-4216-be3f-77110c595646 |
  | 2023-03 | 46ac1c6a-1659-416f-ba61-5064c838e778 |
  | 2024-03 | a0a94ff5-80d8-4c0c-bd5e-626b2efa9949 |
  | 2025-03 | b428cfd5-4a88-4b69-8169-c05168076630 |
  | 2026-03 | 77107c97-6d0b-4140-ade4-0d25a7c19c5e |

- **Peak:** CEA "Power Supply Position - Peak", March issues.
  - Listing: https://cea.nic.in/reports/dashboardView?headingId=107&subHeadingId=1003&subSubHeadingId=10011&lang=en
  - Tokens: 2016-03 cf9f7a3e-e12e-436d-94f6-7ac80d8227c9; 2017-03 9cafa5d1-2d5a-4744-8632-d5579638c6e2; 2018-03 a6799c0e-87e5-46c2-9276-54ec3605d51d.
  - The 2019 to 2026 March issues were downloaded by the Q6 sub-search (gridindia folder).
- **Cross-check:** CEA "Load Generation Balance Report 2026-27".
  - Chart on PDF p.10: the energy requirement and peak demand series for 2015-16 to 2026-27 are identical to the table above.
  - PDF p.13 gives the FY2025-26 values. Token 77eea7b3-4d2c-4791-a744-95ec7c445aa0 (listing: https://cea.nic.in/reports/dashboardView?headingId=107&subHeadingId=1001&subSubHeadingId=10003&lang=en).

Note:
- CEA's FY "Peak Met" is the met value in the peak-demand month, not the highest met in the year. For FY2022-23 the FY row shows 207,231 (April 2022), but June 2022 met was 211,726 (CEA June 2022 report).
- The March 2026 energy report notes that February 2026 data were used where March 2026 data were not received.

### Q6. Calendar-year maximum all-India demand met

From the Q6/Q7 sub-search (Grid-India values) plus my reading of the CEA monthly maxima (file <working folder>\scripts_ind\cea_allindia.csv, parsed from the 94 CEA monthly Peak PSP reports in ind_dl\gridindia\).
- Definition G = Grid-India (NLDC SCADA) "Maximum Demand Met During the Day", with time (IST).
- Definition C = CEA monthly "Peak Met" (net MW, compiled from utilities). This is the official downloadable value.

| CY | G: MW, date, time | G source | C: max monthly Peak Met (month) | Note |
|---|---|---|---|---|
| 2019 | 182,610, 30 May 2019, 14:58 | Power Secretary statement of 30 Dec 2020 (Business Standard): **press only** | 182,533 (May 2019) | The PSP for that day was not available |
| 2020 | 182,888, 30 Dec 2020, 09:48 | same statement (press); third-party parse of the official PSP | 182,784 (Dec 2020) | |
| 2021 | 200,570, 7 Jul 2021, 12:01 | MoP statement via PTI (Daily Excelsior); PSP parse | 200,539 (Jul 2021) | |
| 2022 | 211,856, 10 Jun 2022, 14:47 | Power Minister statement (press); PSP parse | 211,726 (Jun 2022) | |
| 2023 | 239,978, 1 Sep 2023, 12:22 | third-party parse of the official PSP 01.09.23; no primary statement found | 239,931 (Sep 2023) | PIB 1988262 gives 243,271 MW as peak *demand* |
| 2024 | 250,070, 30 May 2024, 14:57 | PSP parse; PIB 2256313 (28 Apr 2026) gives "250 GW recorded on 30th May 2024" | 249,854 (May 2024) | https://pib.gov.in/PressReleasePage.aspx?PRID=2256313 |
| 2025 | 242,493, 12 Jun 2025, 15:49 | CEA June 2025 report (equal to G); PSP parse | 242,493 (Jun 2025) | CEA June 2025: https://cea.nic.in/api/dashboardReports/view-pdf/en/c3946779-c2b0-4829-bd6a-abbb3b7aca01 |
| 2026 (to Nov) | 270,820, 21 May 2026, 15:45 | MoP post via PTI; CEA May 2026 (equal) | 270,820 (May 2026) | CEA May 2026: https://cea.nic.in/api/dashboardReports/view-pdf/en/3ab9de22-b3d2-47e7-ab3b-5ee77d936d56 ; 1 to 16 Dec 2026 not checked |

The third-party parse is GitHub insightLegion/india-renewable-power-research, `data/processed/generation_demand/psp_daily_india.csv`. It matched ministry figures exactly in 2020, 2021, 2022 and 2026, and CEA monthly figures in 2025 and 2026.

Recommendation: show C in the app (primary, downloadable, one definition for all years), with G as a labelled note where a primary statement exists (2024, 2025, 2026). The app's ~432 GW estimate is wrong under both definitions.

### Q7. Hourly all-India demand met, full CY2025

| Dataset | Resolution | Format | Years | Login | Reachable from WB laptop | URL |
|---|---|---|---|---|---|---|
| Grid-India (NLDC) Daily PSP Report, sheet "TimeSeries": "15 Min (INSTANTANEOUS) ALL INDIA GRID FREQUENCY, GENERATION & DEMAND MET (SCADA DATA)". Columns: TIME, FREQUENCY, DEMAND MET (MW), NUCLEAR, WIND, SOLAR, HYDRO, GAS, THERMAL, OTHERS, NET DEMAND MET, TOTAL GENERATION, NET TRANSNATIONAL EXCHANGE | 15-min instantaneous (96 per day) | one xls/xlsx (and PDF) per day | from about 4 Nov 2024 (third-party claim), so all of 2025 | no | **No**: grid-india.in and webapi.grid-india.in reset TLS from WB; reportedly India-only | List: POST https://webapi.grid-india.in/api/v1/file with {"_source":"GRDW","_type":"DAILY_PSP_REPORT","_fileDate":"2025-26","_month":"06"}; files at https://webcdn.grid-india.in/<FilePath> (from third-party code, untested) |
| CEA site widgets (MERIT feed) | 2-minute (about 708 points per day) | JSON {timeStamp (UTC), valueOfData MW} | **only from 25 Oct 2026 (12:30 IST)**; earlier dates return [] | no | **Yes** (tested today) | https://cea.nic.in/api/merit-india/demand-met?date=YYYY-MM-DD ; generation by source: https://cea.nic.in/api/merit-india/generation?date=YYYY-MM-DD |
| NITI Aayog ICED "India's Hourly Load Profile" | hourly, state-wise (ICED manual p.44: from POSOCO, from 1 Jan 2017) | web; API payloads AES-encrypted; XLS export behind an e-mail form | 2017 onward | e-mail form | page yes; data not cleanly | https://iced.niti.gov.in/energy/electricity/distribution/national-level-consumption/load-curve |

Third-party copy, labelled as such: insightLegion `psp_ts_15min.csv.gz` covers 363 of 365 days of 2025 (15 Jul and 20 Aug missing). Path: <working folder>\ind_dl\gridindia\thirdparty_insightLegion_psp_ts_15min.csv.gz.

Building the official 2025 file needs an Indian IP (an India-office colleague or VPN): about 13 list calls and 365 downloads, then about half a day of parsing.

### Q8. Cross-border trade (from the Q8/Q9 sub-search; spot-checked)

**A. Net by partner, FY, MU** (+ import, - export). Source: CERC, "Report on Short-term Power Market in India 2024-25", Chapter III, Table-35, PDF pp.2-3 (printed pp.94-95), "Source: Grid-India Monthly Reports". https://cercind.gov.in/2025/market_monitoring/Annual-2024-25/Chapter%20III.pdf

I re-read FY2023-24 and FY2024-25 in the PDF: Bhutan 3,862.78 and 4,466.45; India total -4,713.29 for FY2023-24.

| FY | Bhutan | Nepal | Bangladesh | Myanmar | India net |
|---|---|---|---|---|---|
| 2015-16 | 5,555.07 | -1,469.59 | -3,654.40 | 0.00 | 431.08 |
| 2016-17 | 5,863.58 | -2,021.21 | -4,419.61 | -3.23 | -580.47 |
| 2017-18 | 5,611.14 | -2,388.96 | -4,808.83 | -5.07 | -1,591.72 |
| 2018-19 | 4,657.07 | -2,798.84 | -5,690.31 | -6.67 | -3,838.75 |
| 2019-20 | 6,310.73 | -2,373.06 | -6,987.94 | -8.61 | -3,058.88 |
| 2020-21 | 9,318.17 | -1,865.05 | -7,551.99 | -9.24 | -108.11 |
| 2021-22 | 7,670.34 | -1,921.09 | -7,301.74 | -8.80 | -1,561.29 |
| 2022-23 | 6,379.95 | -158.05 | -8,622.14 | -9.80 | -2,410.04 |
| 2023-24 | 3,862.78 | -154.08 | -8,413.52 | -8.47 | -4,713.29 |
| 2024-25 | 4,466.45 | 497.29 | -8,118.27 | -9.01 | -3,163.54 |

**B. Gross flows, MU** (partial).
- Rajya Sabha Unstarred Question 1438 (01.08.2023), Annexure-III, PDF p.45. https://www.powermin.gov.in/static/uploads/2025/08/cf1c853811b1d9d8e05fed05e964c1dd.pdf

  | FY | Bhutan import | Bhutan export | Nepal import | Nepal export | Bangladesh export | Myanmar export |
  |---|---|---|---|---|---|---|
  | FY2020-21 | 9,318 | 0 | 0 | 1,866 | 7,552 | 9 |
  | FY2021-22 | 7,819 | 138 | 164 | 2,084 | 7,322 | 9 |
  | FY2022-23 | 6,580 | 200 | 1,263 | 1,421 | 8,622 | 10 |

- Rajya Sabha Unstarred Question 1752 (04.08.2025), Annexure-IV, PDF p.36, gives exports only.
  - FY2023-24: Nepal 1,850, Bangladesh 8,394, Myanmar 8.78, Bhutan 1,868.
  - FY2024-25: 1,686 / 8,084 / 9.08 / 1,764 in the same order.
  - URL: https://www.powermin.gov.in/static/uploads/2025/08/2d6bae29e1f01268e259e5fdc0f1add4.pdf
  - Its Bhutan exports for FY2020-21 to FY2022-23 (219 / 322 / 522) contradict RS 1438 (0 / 138 / 200).

**C. CEA General Review, Table 6.1/6.2 (utility returns; another basis).**

| FY | Imports | Exports to Nepal | Exports to Bangladesh | Net (Table 1.0) |
|---|---|---|---|---|
| 2019-20 | 6,350.60 (Bhutan) | 2,380.41 | 7,101.81 | -3,140.31 |
| 2023-24 | 6,147.23 (Nepal and Bhutan) | 1,424.93 | 8,531.18 | -5,147.95 |

FY2023-24 also has exports to Bhutan of 1,330.61.

**D. Calendar-year Bhutan import from CEA monthly generation reports** (my build, Q3): CY2023 4,761; CY2024 5,284; CY2025 7,985 GWh.

**Comparison with Ember.** The app's implied net imports (demand minus generation) are:

| CY | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|
| Implied net imports, GWh | -3,140 | -110 | -30 | -1,730 | -2,060 | -2,300 | +1,220 |

- Ember 2019 (-3,140) equals CEA GR FY2019-20 (-3,140.31), and Ember 2020 (-110) is close to Grid-India FY2020-21 (-108.11). This suggests Ember's EIA-sourced annual net imports are fiscal-year values labelled as calendar years (not proven).
- No monthly or calendar-year official series by partner was obtainable. Grid-India monthly reports are unreachable from WB, and posoco.in is dead.

### Q9. Tariffs (from the Q8/Q9 sub-search)

| Item | Value | Source |
|---|---|---|
| Does an All-India average exist? | **No.** No All-India, national, weighted or simple-average row in the report. It gives per state/utility rates and national maximum and minimum only. | CEA, "Electricity Tariff & Duty and Average Rates of Electricity Supply in India", March 2026 edition (rates as on 31.03.2026; foreword dated 18 Aug 2026). PDF token 6ca1dad4-b797-446a-a325-b7b544477f48 ; listing https://cea.nic.in/reports/dashboardView?headingId=107&subHeadingId=1001&subSubHeadingId=10008&lang=en |
| Domestic, 1 kW, 100 kWh/month: max / min | 880 / 180 paise/kWh incl. duty | same, "Category-wise maximum & minimum effective rates", PDF p.20 (printed p.3) |
| Domestic, 2 kW, 200 kWh/month: max / min | 1,137 / 220 paise/kWh | same |
| Large industry, 11 kV, 1000 kW, 60% load factor | state rows only (Table 6(f)) | Part 3 tables, PDF pp.166-234 |
| Unweighted mean of state/utility rows (derived, not CEA) | Domestic 100 kWh: 521.3 paise/kWh; domestic 200 kWh: 584.9; large industry 6(f): 863.6 | sub-search calculation; label as derived if used |
| Closest official national figures | PFC "Report on Performance of Power Utilities": average cost of supply (ACS) and average revenue realised (ARR), all consumers, Rs/kWh. The PFC site failed TLS from here, so the levels are unverified. PIB 2215761 (18 Jan 2026) gives the ACS-ARR gap of Rs 0.06/kWh in FY2024-25. | https://www.pib.gov.in/PressReleasePage.aspx?PRID=2215761 |

The app's residential 0.085 and industrial 0.065 USD/kWh are not traceable to any CEA figure. No USD conversion was made.

---

## (c) Working download URLs and local files

All downloaded files are under <working folder>\ind_dl\ (untrusted data, read only with `python -I`). Scripts are in <working folder>\scripts_ind\.

**Ember**
- https://files.ember-energy.org/public-downloads/ember_electricity_data_methodology.pdf, saved as ind_dl\ember_electricity_data_methodology.pdf
- https://ember-energy.org/app/uploads/2024/11/Ember-India-Data-Methodology.pdf, saved as ind_dl\Ember-India-Data-Methodology.pdf

**CEA General Review** (https://cea.nic.in/api/dashboardReports/download-pdf/en/<token>)

| Edition | Token | Local file |
|---|---|---|
| GR 2025 | d5c498e6-f3d0-4c9d-8f1d-d049766d83db | ind_dl\CEA_AIES_2024_d5c498e6.pdf |
| GR 2024 | 40f442d4-5586-4917-9a1b-69b5ddddf229 | ind_dl\trade_tariff\cea_aies_2023.pdf |
| GR 2023 | 746b66c1-bbfe-464e-a87c-25b40442ba53 | ind_dl\trade_tariff\cea_aies_2022.pdf |
| GR 2022 | 25ae0df7-7c77-4879-82b4-318c745b2878 | ind_dl\trade_tariff\cea_aies_2021.pdf |
| GR 2021 | 8ad25bcb-be87-4704-83cf-9b00ea8337a0 | ind_dl\trade_tariff\cea_aies_2020.pdf |
| GR 2020 | bd9a63ab-8fd2-4945-bcbd-50e573ad0c38 | ind_dl\trade_tariff\cea_aies_2019.pdf |

**MoSPI**
- Energy Statistics India 2026: https://www.mospi.gov.in/uploads/publications_reports/publications_reports1776236408576_e41fac2e-cde2-4002-9055-aa42a4140c25_Energy_Statistics_India_2026_Final.pdf, saved as ind_dl\MoSPI_Energy_Statistics_India_2026.pdf
- Press release: ind_dl\mospi_ES2026_press.pdf

**CEA monthly** (folder ind_dl\cea_monthly\)
- exec_summary_2025-03.pdf, exec_summary_2025-12.pdf, exec_summary_2026-03.pdf
- re_monthly_{2021-03, 2022-03, 2022-12, 2023-03, 2023-12, 2024-03, 2024-12, 2025-03, 2025-12}.xlsx
- re_broad_overview_2025-03.pdf
- installed_capacity_{2023-12, 2024-12, 2025-12, 2026-11}.pdf

**NPP monthly generation** (folder ind_dl\npp\)
- 18_col_act-{1,15,17}_{2022-DEC ... 2026-MAR}.xls
- 18_col_act-{3,4,11}_2025-DEC.xls
- Pattern: https://npp.gov.in/public-reports/cea/monthly/generation/18_col_act/{YYYY}/{MON}//18_col_act-{N}_{YYYY}-{MON}.xls

**CEA PSP** (folder ind_dl\cea_psp\)
- psp_energy_{2016..2026}-03.pdf
- psp_peak_{2016,2017,2018}-03.pdf
- LGBR_2026-27.pdf
- The 2019-2026 monthly peak reports are in ind_dl\gridindia\cea_peak_YYYY-MM.pdf

**CEA JSON API samples** (tested; no login)
- ind_dl\cea_api_demand-met_2026-12-15.json and ind_dl\cea_api_generation_2026-12-15.json
- probe files in ind_dl\cea_api_probe\
- Dashboard JSON: https://cea.nic.in/api/power-sector-performance (monthly KPIs, 2026 only); https://cea.nic.in/api/dashboard/peak-demand ; https://cea.nic.in/api/dashboard/energy-supply-position (latest month, by state)

**Sub-search files**
- Q6/Q7: ind_dl\gridindia\ holds the CEA peak PDFs, PIB pages, the Wayback copy of the Grid-India PSP 29.05.24 (xls, pdf) and the third-party CSVs.
- Q8/Q9: ind_dl\trade_tariff\ holds the CERC Chapter III PDFs, Parliament answers (mop_RS_*.pdf, mop_LS_*.pdf), the MoP Annual Report 2023-24, the CEA tariff books (cea_tariff_march2026.pdf, cea_tariff_march2025.pdf) and the BPC Power Data Book 2023.

**Not reachable from the WB laptop:** grid-india.in, webapi.grid-india.in, report.grid-india.in (DNS), posoco.in, meritindia.in, vidyutpravah.in, pfcindia.co.in, energyinst.org (Cloudflare challenge).

---

## (d) Open doubts

1. **Ember's EI source is unverified.** I could not open EI's own India notes (energyinst.org blocked), so whether EI uses CEA FY data relabelled or converts to CY is unverified. The near-exact CY match for nuclear and wind (monthly-based) suggests Ember or EI works from monthly data for those fuels.
2. **Captive diesel jump.** CEA captive diesel jumps from 2,035 GWh (FY2022-23) to 10,158 GWh (FY2023-24), and is 12,010 (P) in FY2024-25. Ember's "Oil & other fossil" (about 4 TWh) does not follow it. Either Ember excludes it or CEA reclassified something; this needs a decision on which to show.
3. **Solar.** Ember solar is 6.9% (2024) and 19.1% (2025) above CEA monitored utility solar. CEA publishes no official generation estimate for rooftop or off-grid solar, so no official national figure on Ember's definition exists.
4. **Coal and hydro capacity gaps unexplained.** Reasons for Ember coal (GEM) +24 GW and hydro -7 GW against CEA are hypotheses (captive units at 30 MW or more; pumped-storage exclusion). They were not verified against GEM or IRENA files.
5. **FY2024-25 captive values look estimated.** MoSPI's FY2024-25 non-utility values are provisional and look rounded (186,900; 12,010; 12,800). GR 2026 (FY2024-25 final) is not yet published.
6. **The calendar-year build mixes revision vintages.** The FY totals are from later reports and the Apr-Dec values from December reports. Differences are up to about 0.06% for thermal (FY2024-25 thermal 1,363,889.76 originally against 1,363,069.19 revised).
7. **CEA "Peak Met" for an FY is not the year's maximum met.** It is the met at the peak-demand month (FY2022-23: 207,231 against a June 2022 met of 211,726).
8. **Q6.** 2019 rests on press only. The exact 2023 and 2024 Grid-India values rest on a third-party parse of the official files. December 2026 has not been checked.
9. **Q8 and Ember's net imports.**
   - Grid-India "import/export" figures by partner are net values.
   - The two Rajya Sabha answers disagree on gross exports to Bhutan.
   - The CEA GR basis differs from Grid-India (FY2023-24 net -5,147.95 against -4,713.29).
   - Ember's annual net imports appear to follow FY values.
10. **Tokens may change.** CEA download tokens can change on page reload; cite the listing pages.
