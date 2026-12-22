# EAPP Secretariat regional data: review for lot 5

Reviewed on 2026-12-20. Scope: what the Eastern Africa Power Pool (EAPP) General Secretariat publishes for its 13 members (Egypt, Libya, Sudan, South Sudan, Ethiopia, Djibouti, Kenya, Tanzania, Somalia, Uganda, Rwanda, Burundi, DR Congo). Public documents only.


- `EAPP_flows.csv`: 174 rows. Quarterly and annual flows by border and direction, each with a full citation.
- `EAPP_peaks.csv`: 26 rows.
- `EAPP_capacity.csv`: 43 rows.

## 1. Summary

| Block | Coverage | Source | Status |
|---|---|---|---|
| Flows by border and direction, quarterly | Q3 2020; Q1 and Q3 of 2021 and 2022; Q1 to Q3 2023; every quarter Q1 2024 to Q2 2026 | EAPP Practitioner's Quarterly Bulletins #2 to #18 (#1, #8 and #13 are not online). Q1 2025 from the eappool.org trade page | Found. Q4 2023 by direction is not public. |
| Flows by border, annual as printed | 2020, 2021, 2022 (5 links, plus Ethiopia-Kenya in 2022) | Bulletin #3 Table 4 and Bulletin #5 Table 3 | Found. 2021 was revised between the two issues. |
| Flows by border, annual 2024 and 2025 | 7 links (2024), 8 links (2025) | Sum of four published quarters (computed here) | Computed and flagged. Totals equal the EAPP website's own quarterly totals. |
| Flows 2015 to 2019 | none by border | | Not published by EAPP. Arab Union of Electricity gives country totals only (2015 to 2018). |
| Gross flows in both directions | Kenya-Uganda only, Q3 2020 to Q1 2023. Kenya to Uganda = 0 on the website for Q3 2024 to Q4 2025 | Bulletins #2 to #5; eappool.org trade page | Other links are printed in one direction only. |
| Peak demand | One recent value per country for 11 of 13 members (2022 to 2025). PBS 2023 base-year values for 10 members | eappool.org country profiles ("reported to EAPP"); EAPP Power Balance Statement 2023 | Partial. No annual series. |
| Installed capacity | Same pattern: latest quarter for 11 members; PBS 2023 values | Same | Partial. |
| Check of `eapp_interconnections.csv` | 2020 to 2024 | | 2024 column built wrongly. Kenya-Uganda direction reversed and mixed basis. 2023 not reproducible. Uganda-Rwanda 2023 (93 GWh) not plausible. |

## 2. Definitions

- **What the bulletins report.** Each quarterly bulletin has an "Interconnection Performance" section. It gives, per line, the energy exchanged in the quarter (MWh), with max and min exchange power. Text: "a summary of data from member countries on interconnection exchange power and outages". The data come from member utilities. The bulletins do not say whether the figures are metered, scheduled or settled, nor at which end they are measured. From Issue #9 on, each value carries a phrase such as "(Kenya imported from Ethiopia)", so it is the importing side's view.
- **Gross or net.** EAPP never uses either word. For 2020 to Q1 2023 the Kenya-Uganda line is printed in both directions (U-K and K-U). All other lines are printed in one direction only. In `EAPP_flows.csv`:
  - `gross` = energy in the printed direction. The reverse flow is not published, except where a zero is printed or shown.
  - `total_both_directions` = the Kenya-Uganda "Bi-directional" annual totals of Bulletins #3 and #5 (sum of both directions, not net).
  - `line_total_direction_not_stated` = Q2 and Q3 2023 tables (Bulletins #6 and #7), which print a line name and a value with no direction. `from_iso` and `to_iso` then follow the printed line name, not a flow direction.
  - `not_a_border_flow` = the Q2 2023 row "Rwanda - Ruzizi 2" (see 5.2).
- **Periods.** All periods are calendar quarters or calendar years. No fiscal years appear in EAPP trade data.
- **Peaks and capacity on the website.** The country profiles show the latest quarter "reported to EAPP" by member utilities, taken from EAPP workbooks ("EAPP total Energy and Peak Demand for 2025", "EAPP demand consolidation 2020-2025"). The workbooks themselves are not released. "Operating" or "effective" capacity is the utility's available capacity. Most peaks are quarterly peaks, not annual maxima. Only Egypt 2025, Libya 2025 and Sudan 2022 are given as annual peaks with a date.
- **PBS 2023.** The Power Balance Statement 2023 is a 10-year adequacy study. Its 2023 figures are the first year of the reference-scenario projection. They are planning values, not stated to be measured. "Supply-side capacity" and "existing capacity" are both given for some countries and differ.

## 3. Sources


EAPP General Secretariat (saved in `eappool\`):

| Document | URL | Pages used |
|---|---|---|
| Practitioner's Quarterly Bulletin #2 (Feb 2022): Q3 2021 and Q3 2020 | https://eappool.org/library/files/bulletin-02.pdf | p.6, Table 1 |
| Bulletin #3 (Jul 2022): Q1 2022, Q1 2021, annual 2020-2021 | https://eappool.org/library/files/bulletin-03.pdf | p.6, Tables 3 and 4 |
| Bulletin #4 (Jan 2023): Q3 2022, Q3 2021 | https://eappool.org/library/files/bulletin-04.pdf | p.7, Table 3 |
| Bulletin #5 (Jun 2023): Q1 2023, Q1 2022, annual 2020-2022 | https://eappool.org/library/files/bulletin-05.pdf | p.16, Tables 2 and 3 |
| Bulletin #6 (Sep 2023): Apr-Jun 2023 | https://eappool.org/library/files/bulletin-06.pdf | p.20 |
| Bulletin #7 (Jan 2024): Jul-Sep 2023 | https://eappool.org/library/files/bulletin-07.pdf | p.12 |
| Bulletin #9 (Jul 2024): Jan-Mar 2024 | https://eappool.org/library/files/bulletin-09.pdf | p.17 |
| Bulletin #10 (Oct 2024): Apr-Jun 2024 | https://eappool.org/library/files/bulletin-10.pdf | p.9 |
| Bulletin #11 (Jan 2025): Jul-Sep 2024 (period not printed; incidents table is Jul-Sep) | https://eappool.org/library/files/bulletin-11.pdf | p.12 |
| Bulletin #12 (Apr 2025): Oct-Dec 2024 | https://eappool.org/library/files/bulletin-12.pdf | pp.9-10 |
| Bulletin #14 (Oct 2025): Apr-Jun 2025 | https://eappool.org/library/files/bulletin-14.pdf | p.20 |
| Bulletin #15 (Mar 2026): Q3 2025 (text says "July - October 2025") | https://eappool.org/library/files/bulletin-15.pdf | p.10 |
| Bulletin #16 (May 2026): Oct-Dec 2025 | https://eappool.org/library/files/bulletin-16.pdf | p.11 |
| Bulletin #17 (Aug 2026): Jan-Mar 2026 | https://eappool.org/library/files/bulletin-17.pdf | p.13 |
| Bulletin #18 (Dec 2026): Apr-Jun 2026 | https://eappool.org/library/files/bulletin-18.pdf | p.15 |
| EAPP Power Balance Statement 2023 (base year 2023, 2024-2033), Planning Committee, published Mar 2025 | https://eappool.org/library/files/pbs-2023.pdf | pp.4-26 |
| ToR, EAPP Regional Power System Master Plan Phase I (Nov 2025) | https://eappool.org/library/files/rpsmp-tor.pdf | no data |

PDF page equals printed page in every bulletin and in the PBS.

EAPP website pages and data files (saved in `web_2026-12-20\`):

- Trade and performance: https://eappool.org/grid/trade.php. Quarterly totals Q1 2020 to Q2 2026 and "Energy by direction, last 8 quarters (MWh)" (Q3 2024 to Q2 2026). Sources named on the page: "Quarterly Bulletins #2-#18, EAPP interconnection exchange workbook 2020-2025, EAPP Interconnection Performance Reports".
- Country profiles: https://eappool.org/members/country.php?c=xxx (13 pages) and the data file https://eappool.org/data/v1/countries.json (fields `eapp_system`, `installed_capacity`, `peak_demand`).
- Interconnector register: https://eappool.org/data/v1/interconnectors.json.
- Data platform and publications: https://eappool.org/datacentre/platform.php, https://eappool.org/datacentre/publications.php.
- Regional power balance: https://eappool.org/planning/power-balance.php.
- Wayback captures showing that Bulletins #8 and #13 existed: `wayback_20241213_eappool_quarterly-bulletin-may-2024.html`, `wayback_20250803_eappool_quarterly-bulletin-july-2025.html`.

Other public documents:

| Document | URL | Saved as | Use |
|---|---|---|---|
| Nile Basin Initiative news, "Rwanda and Uganda commence power trade through 220kV 172 km Shango-Mbarara..." (16 Aug 2024) | https://nilebasin.org/content/rwanda-and-uganda-commence-power-trade-through-220kv-172-km-shango-mbarara-power | `web_2026-12-20\nbi_rwanda-uganda-commence-power-trade_2024-08-16.html` | Uganda-Rwanda start date and Nov-Dec 2023 volumes |
| HOAI, "Update: Energy regional integration in the Horn of Africa", 27th Ministerial Meeting (Jan 2026) | https://hoainitiative.org/sites/default/files/2026-01/2026%20HOAI%20Energy%20Sector%20Presentation---.pdf | `other\HOAI_2026-01_Energy_Sector_Presentation.pdf` | p.7 table "Regional Power Trade 2024 (GWh)"; p.8 wheeling |
| HOAI energy sector presentation, 20th Ministerial Meeting (Apr 2024) | https://hoainitiative.org//sites/default/files/2024-07/HOAI-Energy-Sector-Presentation-FINAL.pdf | `other\HOAI_2024-04_Energy_Sector_Presentation.pdf` | p.4 "over 3500GWh annually" |
| World Bank PAD, RETRADE-EA Phase 1, Regional Power Trade and Market Project (P510604, P513494), Apr 2026 | https://documents.worldbank.org/curated/en/099041726170013582/pdf/BOSIB-1b4a51a5-d7c5-48e3-a048-048cc045a80d.pdf | `worldbank\WB_PAD_P513494_P510604_RETRADE_EA_Regional_Power_Trade_and_Market_2026-04.pdf` | PDF p.18 (printed p.10) Table 1 baseline 3,100 GWh; PDF p.36 (printed p.28) footnote 21 |
| World Bank, RETRADE East report P502508 (May 2024) | http://documents.worldbank.org/curated/en/099060424145082754/pdf/P502508131361a0e1ad121a38c0dceb93b.pdf | `worldbank\WB_P502508_RETRADE_East_2024-05.pdf` | no flow data |
| EAPP Power Balance Statement 2020 (ver. 3), hosted by Ea Energy Analyses | https://www.ea-energianalyse.dk/wp-content/uploads/2021/06/Power-balance-statement-2020-ver-3.pdf | `other\EAPP_Power_balance_statement_2020_ver3_EaEnergyAnalyses.pdf` | projections only |
| Arab Union of Electricity, Statistical Bulletins 2015 to 2018 (24th to 27th editions) | https://auptde.org/en/open-data | `aue\AUE_Statistical_Bulletin_*.pdf` | p.16 "I- Exchange Energy (GWh)", country totals |
| IRB Newsletter, January 2026 | https://irbeapp.org/index.php/resource-center/irb-newsletter-january-2026/download | `irb\IRB_Newsletter_January_2026.pdf` | no data |
| Africa Energy Portal, ERI article on EAPP regulatory convergence (Jun 2026) | https://africa-energy-portal.org/sites/default/files/2026-08/ERI%20EAPP%20article%20June%202026%20(1).pdf | `other\AEP_ERI_EAPP_article_June_2026.pdf` | no data |

## 4. The series

### 4.1 Annual flows by border (GWh, calendar year)

Printed values for 2020 to 2022. 2024 and 2025 are sums of four published quarters, computed here. 2023 cannot be built by direction: the Q4 2023 bulletin (#8) is not online.

| Link, printed direction | 2020 (#3 and #5) | 2021 (#3) | 2021 (#5) | 2022 (#5) | 2024 (computed) | 2025 (computed) |
|---|---:|---:|---:|---:|---:|---:|
| Egypt to Libya | 684 | 473 | 512 | 531 | 368.4 | 0.0 |
| Egypt to Sudan | 374 | 472 | 492 | 506 | 220.9 | 421.6 |
| Ethiopia to Sudan | 955 | 1,101 | 1,104 | 882 | 126.5 | 0.6 |
| Ethiopia to Djibouti | 456 | 555 | 563 | 643 | 504.9 | 491.8 |
| Ethiopia to Kenya | | | | 7 | 1,308.2 | 1,409.6 |
| Kenya-Uganda, both directions summed | 148 | 244 | 292 | 324 | | |
| Uganda to Kenya | | | | | 222.9 | 239.9 |
| Uganda to Rwanda | | | | | 89.9 | 198.2 |
| Kenya to Tanzania | | | | | not reported | 192.7 |
| Total | 2,617 printed | 2,844 printed | 2,964 printed | 2,895 printed | 2,841.9 | 2,954.4 |

- The 2024 and 2025 totals equal the yearly sums of the quarterly totals on eappool.org/grid/trade.php (2,841,876 and 2,954,433 MWh).
- Bulletin #5's table caption reads "Year 2020, 2021 and 2023", but the columns are 2020, 2021 and 2022.
- HOAI (Jan 2026, p.7) prints the same 2024 figures for Ethiopia to Djibouti (505), Ethiopia to Kenya (1,308), Ethiopia to Sudan (127) and Egypt to Sudan (221). It gives Uganda to Kenya 220 (EAPP sum 222.9) and "134 (Export to Tanzania)" for Kenya, which no EAPP source shows for 2024.

### 4.2 Quarterly flows by border (GWh)

(*) = line total, direction not printed; from/to follow the printed line name. (R) = Rwanda's offtake from the shared Ruzizi II plant, not a border flow.

| Flow (GWh) | 2020 Q3 | 2021 Q1 | 2021 Q3 | 2022 Q1 | 2022 Q3 | 2023 Q1 | 2023 Q2 | 2023 Q3 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| EGY to LBY | 196.6 | 141.8 | 230.5 | 220.8 | 198.9 | 177.1 |  |  |
| LBY to EGY (*) |  |  |  |  |  |  | 49.8 | 291.8 |
| EGY to SDN | 135.6 | 116.5 | 133.3 | 123.2 | 133.3 | 133.3 |  |  |
| EGY to SDN (*) |  |  |  |  |  |  | 148.0 | 107.5 |
| ETH to SDN | 276.8 | 213.7 | 263.7 | 247.2 | 158.3 | 207.5 |  |  |
| SDN to ETH (*) |  |  |  |  |  |  | 115.4 | 77.9 |
| ETH to DJI | 157.8 | 104.7 | 159.6 | 127.2 | 183.6 | 138.0 |  |  |
| ETH to DJI (*) |  |  |  |  |  |  | 175.5 | 181.7 |
| ETH to KEN |  |  |  |  |  | 223.7 |  |  |
| ETH to KEN (*) |  |  |  |  |  |  | 142.3 | 99.1 |
| UGA to KEN | 38.3 | 58.5 | 81.8 | 95.6 | 58.7 | 70.0 |  |  |
| KEN to UGA | 3.8 | 1.2 | 4.4 | 2.0 | 8.2 | 6.9 |  |  |
| KEN to UGA (*) |  |  |  |  |  |  | 69.6 | 44.8 |
| UGA to RWA (*) |  |  |  |  |  |  |  | 20.8 |
| RUZIZI2 to RWA (R) |  |  |  |  |  |  | 20.0 |  |

| Flow (GWh) | 2024 Q1 | 2024 Q2 | 2024 Q3 | 2024 Q4 | 2025 Q1 | 2025 Q2 | 2025 Q3 | 2025 Q4 | 2026 Q1 | 2026 Q2 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| EGY to LBY | 205.2 | 64.0 | 99.2 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |
| EGY to SDN | 74.5 | 66.7 | 43.8 | 35.9 | 48.9 | 87.6 | 144.0 | 141.1 | 141.7 | 108.7 |
| ETH to SDN | 68.5 | 40.9 | 10.1 | 7.0 | 0.0 | 0.3 | 0.2 | 0.0 | 0.0 | 0.0 |
| ETH to DJI | 87.9 | 148.4 | 170.8 | 97.8 | 57.3 | 147.4 | 179.5 | 107.5 | 72.7 | 209.1 |
| ETH to KEN | 344.7 | 325.8 | 305.1 | 332.6 | 317.2 | 325.9 | 364.9 | 401.6 | 400.4 | 410.8 |
| UGA to KEN | 55.9 | 55.6 | 54.5 | 57.0 | 17.0 | 59.2 | 83.7 | 79.9 | 90.9 | 67.5 |
| KEN to UGA |  |  | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 |  |  |
| UGA to RWA | 22.6 | 22.1 | 22.4 | 22.8 | 30.7 | 35.1 | 64.8 | 67.6 | 61.9 | 72.7 |
| KEN to TZA |  |  |  |  | 54.9 | 14.9 | 29.4 | 93.5 | 131.0 | 176.1 |

- 2025 Q1 comes from the eappool.org trade page (Bulletin #13 is not online). The Kenya to Uganda zeros come from the same page.
- Q3 2023 Libya-Egypt is printed as "291,77" (cell cut off). The CSV value 291,775.26 MWh is the printed total 823,423 minus the six other rows.
- Bulletin #15 prints Ethiopia to Kenya as "364.862.18". The printed total (866,557.37) confirms 364,862.18 MWh.
- The same quarter is printed twice in consecutive issues (for example Q3 2021 in #2 and #4, Q1 2022 in #3 and #5). The repeats agree, except Ethiopia to Djibouti Q1 2022: 127,180 (#3) against 127,181 (#5). The CSV keeps the first printing.

### 4.3 Regional quarterly totals on the EAPP website (MWh)

From https://eappool.org/grid/trade.php ("Show the numbers"). "Total" is the sum of the link values in EAPP's workbook. "Published" is the printed bulletin total.

| Quarter | Total | Published | Quarter | Total | Published |
|---|---:|---:|---|---:|---:|
| Q1 2020 | 514,091 | | Q2 2023 | 700,577 | 720,619 |
| Q2 2020 | 663,049 | | Q3 2023 | 823,425 | 823,423 |
| Q3 2020 | 808,995 | | Q4 2023 | 724,524 | |
| Q4 2020 | 675,151 | | Q1 2024 | 859,279 | 859,274 |
| Q1 2021 | 636,952 | | Q2 2024 | 723,452 | 720,452 |
| Q2 2021 | 668,899 | | Q3 2024 | 705,969 | 705,969 |
| Q3 2021 | 873,380 | 873,380 | Q4 2024 | 553,176 | 553,176 |
| Q4 2021 | 685,639 | | Q1 2025 | 526,191 | 526,191 |
| Q1 2022 | 815,874 | 815,876 | Q2 2025 | 670,425 | 670,425 |
| Q2 2022 | 748,390 | | Q3 2025 | 866,557 | 866,557 |
| Q3 2022 | 741,083 | 748,389 | Q4 2025 | 891,260 | 891,260 |
| Q4 2022 | 588,834 | | Q1 2026 | 898,553 | 898,553 |
| Q1 2023 | 953,634 | | Q2 2026 | 1,044,894 | 1,044,894 |

Yearly sums of these totals: 2020 2,661.3 GWh; 2021 2,864.9; 2022 2,894.2; 2023 3,202.2; 2024 2,841.9; 2025 2,954.4. The World Bank PAD (Apr 2026, Table 1) uses a 2026 baseline of 3,100 GWh. HOAI (2024 and 2026) says "over 3500GWh annually".

The website has the quarter-by-direction series for 2020 to 2026, but shows only the last 8 quarters. Its "Cross-border trade" dataset is marked "Not yet released".

### 4.4 Peak demand as EAPP publishes it (`EAPP_peaks.csv`)

Reported to EAPP by utilities (eappool.org country profiles):

| ISO | Year | MW | Definition |
|---|---|---:|---|
| EGY | 2025 | 39,800 | annual peak, 13 Aug 2025 20:16 |
| LBY | 2025 | 9,510 | annual peak, 25 Aug 2025 21:00 (headline shows Q4 2025 quarterly peak 8,225) |
| ETH | 2025 | 5,437.16 / 5,361.58 | quarterly peaks Q3 (26 Sep) and Q4 (20 Nov) 2025 |
| KEN | 2025 | 2,392 / 2,439 | quarterly peaks Q3 and Q4 2025 |
| TZA | 2025 | 2,069.3 | quarterly peak Q4 2025 |
| RWA | 2025 | 267.1 | quarterly peak Q3 2025 |
| UGA | 2024 | 1,117.9 | quarterly peak Q4 2024 |
| BDI | 2023 | 82.5 | quarterly peak Q4 2023 |
| SDN | 2022 | 3,454 | annual peak, 16 Apr 2022 (headline shows Q3 2022 quarterly peak 3,197) |
| SOM | 2025 | 320 | flagged suspect by EAPP itself (equals installed capacity). Do not use. |
| COD, DJI, SSD | | | nothing reported to EAPP |

PBS 2023, 2023 reference-scenario values (planning base year): BDI 83; COD 232 (East), 1,515 (South), 2,066 (West); EGY 34,200; ETH 3,760; KEN 2,170; LBY 8,200; RWA 211; UGA 825; SDN 4,800; TZA 2,180. Somalia, South Sudan and Djibouti are excluded from the PBS "because of lack of information" (p.4).

### 4.5 Installed capacity as EAPP publishes it (`EAPP_capacity.csv`)

Reported to EAPP (installed / effective, MW): EGY 60,625 / 59,547 (Q3 2025; 61,146 in Q2 2025); LBY 11,355 / 6,530.18 (Q4 2025); ETH 10,028.3 / 6,181 effective hydro only (Q4 2025); TZA 3,985.04 / 2,129.5 (Q4 2025); SDN 3,928 / 2,202 (2025, same in all four quarters); KEN 2,999.27 / 2,860.47 (Q4 2025); UGA 2,001.39 / 1,857.83 (Q4 2025); SOM 320 / 178.15 (Q2 2025); RWA 311.8 / 215.7 (Q3 2025); SSD 259.3 / 259.3 (2023); BDI 112.0 / 109.8 (Q4 2025). By-type splits are in the CSV where given (EGY, ETH, LBY, SDN, SOM, SSD). COD and DJI: nothing.

PBS 2023 gives "existing" and "supply-side" capacity for 2023 (or 2022 for Burundi). See the CSV. Regional totals on the website (17 Dec 2026 snapshot): 95,925 MW installed, 82,071 MW operating, 62,512 MW sum of national peaks (non-coincident).

### 4.6 Other regional figures (not EAPP, context only)

Arab Union of Electricity, Statistical Bulletin, p.16 "Exchange Energy (GWh)". Country totals, not by border:

| Edition | Egypt export / import | Libya export / import | Sudan export / import | Jordan export / import |
|---|---|---|---|---|
| 2015 (24th) | 730 / 51 | - / - | 5 / 129 | 50 / 604 |
| 2016 (25th) | 747 / 54 | - / 376 | 6 / 439 | 45 / 334 |
| 2017 (26th) | 333 / 65 | 0.4 / 302 | blank / 891 | 57 / 51 |
| 2018 (27th) | 425 / 81 | 0.6 / 465 | 0 / 808 | 94 / 188 |

The AUE table does not split by partner, and some rows repeat year after year (Yemen, Lebanon), so data quality is uneven. Egypt's totals mix Jordan and Libya. No later edition is online.

## 5. Comparison with the explorer

### 5.1 `eapp_interconnections.csv`, year by year (GWh)

| Link in explorer | Year | Explorer | EAPP | Comment |
|---|---|---:|---:|---|
| EGY to LBY | 2020 | 683.9 | 684 | matches (#3, #5) |
| | 2021 | 512.2 | 512 (#5); 473 (#3) | matches the later edition |
| | 2022 | 530.8 | 531 | matches |
| | 2023 | 660.0 | Q1-Q3 only: 518.6 | Q4 not public; not reproducible |
| | 2024 | 573.61 | 368.4 | wrong: equals 2 x Q1 + Q2 + Q3 |
| EGY to SDN | 2020-2022 | 373.9 / 492.2 / 506.7 | 374 / 492 / 506 | matches (rounding) |
| | 2023 | 483.0 | Q1-Q3: 388.8 | not reproducible |
| | 2024 | 259.58 | 220.9 | wrong: 2 x Q1 + Q2 + Q3 |
| ETH to SDN | 2020 | 955.2 | 955 | matches |
| | 2021 | 1,144.7 | 1,104 (#5); 1,101 (#3) | 40.7 GWh above any edition |
| | 2022 | 881.9 | 882 | matches |
| | 2023 | 485.0 | Q1-Q3: 400.9 | not reproducible |
| | 2024 | 188.01 | 126.5 | wrong: 2 x Q1 + Q2 + Q3 |
| ETH to DJI | 2020 | 456.0 | 456 | matches |
| | 2021 | 554.1 | 563 (#5); 555 (#3) | close to the older edition only |
| | 2022 | 643.2 | 643 | matches |
| | 2023 | 601.0 | Q1-Q3: 495.2 | not reproducible |
| | 2024 | 588.74 | 504.9 | wrong: Q3 2023 + Q1 + Q2 + Q3 2024 |
| ETH to KEN | 2022 | 7.5 | 7 | matches |
| | 2023 | 674.0 | Q1-Q3: 465.1 | not reproducible |
| | 2024 | 1,320.32 | 1,308.2 | wrong: 2 x Q1 + Q2 + Q3 |
| KEN to UGA | 2020 | 8.5 | 148 both directions | no public source for 8.5 |
| | 2021 | 292.5 | 292 both directions (#5) | sum of both directions, not net; direction reversed |
| | 2022 | 324.8 | 324 both directions | same |
| | 2023 | 255.0 | Q1: U-K 70.0, K-U 6.9; Q2-Q3 line totals 69.6 and 44.8 | not reproducible |
| | 2024 | 218.76 | Uganda to Kenya 222.9 | direction reversed; value matches no quarter combination tried |
| UGA to RWA | 2023 | 93.0 | Q3: 20.8 (line labelled Uganda-Rwanda) | see 5.2 |
| | 2024 | 89.77 | 89.9 | wrong method (2 x Q1 + Q2 + Q3), close by chance |


The 2023 column. Its values are whole numbers, like the annual tables of Bulletins #3 and #5. They may come from an annual table in Bulletin #8 (May 2024), which is no longer online. They imply a Q4 2023 total of 750.3 GWh. The website's Q4 2023 total is 724.5 GWh. So they do not tie to EAPP's current workbook either.

The 2020 to 2022 columns carry one decimal. No public edition prints decimals for annual values. Their source is unknown.

Labels. The explorer's trade JSON and country notes cite "EAPP Secretariat, Annual Interconnection Statistics (net annual flows)". No publication of that name exists on eappool.org or its archives. The citation should be the Quarterly Bulletins. "Net" is not supported (see section 2).

### 5.2 Answers to the four questions

1. **Net or gross?** EAPP prints one direction per line (the import side) and never says "net". For the one-way links (Egypt to Libya, Egypt to Sudan, Ethiopia to Sudan, Djibouti and Kenya, Uganda to Rwanda), the explorer's 2020 to 2022 values are gross flows in the printed direction. For Kenya-Uganda, 2021 and 2022 are the sum of both directions. 2020 (8.5) has no public source. 2023 is of unknown origin. 2024 is built wrongly.
2. **Kenya-Uganda direction.** The explorer is wrong. Every EAPP bulletin that splits the line shows Uganda to Kenya as the main flow: Q3 2020 38.3 against 3.8 GWh; Q1 2021 58.5 against 1.2; Q3 2021 81.8 against 4.4; Q1 2022 95.6 against 2.0; Q3 2022 58.7 against 8.2; Q1 2023 70.0 against 6.9. From Bulletin #9 on, the line reads "Kenya ← Uganda (Kenya imported from Uganda)". The website shows Kenya to Uganda = 0 from Q3 2024 to Q4 2025. The row should be UGA to KEN. Annual net values for 2020 to 2023 cannot be computed from public data (only two quarters a year are split).
3. **Uganda to Rwanda, 93 GWh in 2023.** Not plausible as Uganda-Rwanda trade.
   - Bulletin #6 (Q2 2023) has no Uganda-Rwanda row. It has "Rwanda - Ruzizi 2", 20,042 MWh. That is Rwanda's offtake from the Ruzizi II plant, shared through SINELAC, not a flow from Uganda. EAPP's own website drops it: its Q2 2023 total (700,577 MWh) is the printed total minus this row.
   - Bulletin #7 (Q3 2023) shows "Uganda - Rwanda" 20,767.57 MWh, max 29 MW. NBI (16 Aug 2024) says the grids were synchronised in June 2023 and trade began in October 2023. So Q3 flows are physically possible, but their nature is unclear.
   - NBI gives 6.6 GWh (Nov 2023) and 9.4 GWh (Dec 2023). The 2024 quarters run at 22 to 23 GWh.
   - To reach 93 GWh, Q4 2023 would need 52 GWh (counting the Ruzizi row) or 72 GWh (without it). That is two to three times the 2024 quarterly level. The value most likely adds the Ruzizi II offtake and possibly more. Q4 2023 itself is not public, so the 2023 figure cannot be rebuilt.
4. **Missing flows in the explorer.** Kenya to Tanzania (192.7 GWh in 2025; zero or not reported before). EAPP does not publish the 2025 annual; the explorer series stops at 2024 anyway.

### 5.3 Cross-check with Ember (explorer supply files): net trade implied by generation minus demand

| Country | Year | Ember net (+ export, - import) | EAPP flows (computed) | Comment |
|---|---|---:|---:|---|
| Egypt | 2024 | +1,399 | +589.4 (to Libya 368.4, Sudan 220.9) | EAPP excludes Jordan and Saudi links |
| Egypt | 2025 | +1,400 | +421.6 | same |
| Libya | 2024 | 0 | -368.4 | Ember shows no imports |
| Sudan | 2024 | -800 | -347.5 | Ember about 450 GWh higher |
| Ethiopia | 2024 | +1,760 | +1,939.7 | |
| Ethiopia | 2025 | +2,350 | +1,901.9 | |
| Djibouti | 2024 | -600 | -504.9 | |
| Kenya | 2024 | -1,490 | -1,531.1 | close |
| Kenya | 2025 | -1,524 | -1,456.7 (imports 1,649.5, exports to Tanzania 192.7) | |
| Uganda | 2024 | +440 | +312.9 (Kenya, Rwanda only) | EAPP excludes Uganda's 132 kV and 33 kV exports to Tanzania, DRC, South Sudan |
| Rwanda | 2024 | -90 | -89.9 | matches |
| Tanzania | 2024 | -190 | 0 | EAPP monitors no Tanzanian link in 2024 |

Capacity, EAPP-reported against Ember latest year: Egypt 60,625 (Q3 2025) against 63,480 (2025); Ethiopia 10,028 against 10,170 (2025); Libya 11,355 against 14,280 (2024); Tanzania 3,985 (Q4 2025) against 2,750 (2024; JNHPP units entered later); Kenya 2,999 against 3,320 (2023); Sudan 3,928 against 4,020; Uganda 2,001 against 2,020; Rwanda 312 against 390; Somalia 320 against 110; South Sudan 259 (2023) against 220 (2023); Burundi 112 against 120. Definitions differ (grid-connected utility returns against Ember's all-plant estimates). These are cross-checks for the country agents only.

## 6. Open doubts

- **Bulletins #1, #8 and #13 missing.** #8 (Q4 2023) and #13 (Q1 2025) were on the old WordPress site (`Issue8_May2024.pdf`, `Issue13_EAPP-Bulletin_July_2025-FINAL-DRAFT_01.pdf`) but are not archived. Q1 2025 is available only through the website table. Q4 2023 by direction is not available at all. The even quarters of 2020 to 2022 are not available by direction either.
- **Printed totals that do not add up.** Q3 2022 printed 748,389 against a row sum of 741,083. Q1 2024 printed 859,274.08 against 859,279.08. Q2 2024 printed 720,452.25 against 723,452.20. The website uses the row sums.
- **Comparison tables in Bulletins #15 to #18 are unreliable.** Columns shift and quarters are mislabelled. Examples: #18 labels the Q1 2026 values "Q2 2026"; #16 gives Uganda to Rwanda Q4 2025 as 67,929.3 against 67,582.80 in its main table; #15 gives Ethiopia to Kenya Q2 2025 as 326,866.27 against 325,866.27 in #14. Only the main "Power exchange" tables were used.
- **Website workbook and bulletins differ for some periods.** 2020: 2,661.3 GWh (website sum) against 2,617 printed. 2021: 2,864.9 against 2,844 (#3) or 2,964 (#5). Q1 2023: 953,634 against 956,634 MWh. The unreleased workbook holds values that differ from the bulletins.
- **2021 revision.** Bulletin #5 raised 2021 from 2,844 to 2,964 GWh (Egypt to Libya +39, Egypt to Sudan +20, Ethiopia to Sudan +3, Ethiopia to Djibouti +8, Kenya-Uganda +48; the rows add to 118, the totals differ by 120). No explanation is given.
- **Measurement basis.** Metered, scheduled or settled is not stated anywhere. Values are utility returns, from the importing side from Issue #9 on.
- **Kenya to Tanzania includes wheeling.** HOAI (Jan 2026, p.8) says wheeling of Ethiopian power to Tanzania through Kenya began in January 2025. EAPP still labels the flow "Tanzania imported from Kenya". Physically it is a Kenya to Tanzania flow. Commercially part of it is Ethiopian.
- **Kenya to Tanzania in 2024.** The website shows no value (a dash) for Q4 2024. The PAD says the line was commissioned in December 2024. HOAI shows 134 GWh of Kenyan exports to Tanzania for 2024. The conflict is not resolved.
- **Uganda to Kenya, Q1 2025 = 17.0 GWh.** It is low compared with other quarters (55 to 91 GWh). The value is on the website only and cannot be checked against a bulletin.
- **Bulletin #15 period.** The text says "July - October 2025". The incidents and availability tables and the website treat it as Q3 2025.
- **Peaks and capacity on the website.** They come from unreleased workbooks. The site flags Somalia (peak equals capacity) and Sudan (2023 peaks estimated, 2024 to 2025 blank). Kenya's page shows two Q3/Q4 figures. The website was rebuilt recently (footer "Site built 19 Dec 2026") and its country profiles also quote non-EAPP sources. Only the "reported to EAPP" values were taken. They may change.
- **PBS 2023 values** are planning base-year values. For Libya, "supply-side" 17.4 GW against "existing" 9.38 GW shows the two definitions are far apart.
- **Borders that EAPP does not report:** Egypt-Jordan, Egypt-Saudi Arabia, Tanzania-Zambia, Uganda-Tanzania, Uganda-South Sudan, Uganda-DRC, Rwanda-DRC, Rwanda-Burundi, DRC-Burundi, Rwanda-Tanzania and Burundi-Tanzania (Rusumo). The website lists the Rusumo and Ruzizi links as "not monitored". Facts found:
  - PAD footnote 21 (PDF p.36) mentions "power exports to Tanzania of about 65GWh (March 2026) through the existing 132kV line" from Uganda. The period is unclear.
  - Bulletin #18 (p.9) still calls Tanzania-Zambia "the proposed Tanzania-Zambia interconnector".
  - These borders are for the country agents (national utilities and regulators).

## 7. Sources tried without result

- **EAPP annual reports.** None published. The publications page lists "EAPP Annual Report 2025, including audited financial statements: Being prepared".
- **"Annual Interconnection Statistics".** No document of that name on eappool.org, its data platform, or the Wayback Machine (full CDX listing of eappool.org checked).
- **EAPP Interconnection Performance Reports** (cited by the website, for example "icp-report-2026-q2"). Not public.
- **EAPP data platform** (https://eappool.org/datacentre/platform.php). All trade, capacity and peak datasets are "Members" or "Not yet released".
- **Old EAPP site** (Wayback). The 2016 "Quarterly Report" pages for Q4 2015 and Q1 2016 are listed, but no file is captured. The 2014 Master Plan pages ("cmdownloads") were behind a login by 2019, and the plan predates 2015 anyway. The 2011 Master Plan (archived 2013) is out of range.
- **IRB** (https://irbeapp.org/index.php/resource-center). Only an FAQ flier and the January 2026 newsletter. No market monitoring report. The newsletter says the Market Monitoring and Surveillance function is still being set up.
- **EAPP Master Plan, latest update.** Only the Phase I ToR (Nov 2025). No data.
- **PBS 2020** (Ea Energy Analyses copy). Projections only, no historical country table. The PBS 2021 named in PBS 2023 was not found online.
- **World Bank.** The RETRADE-EA PAD (Apr 2026) gives only the 3,100 GWh baseline and the Uganda-Tanzania footnote. The RETRADE East report P502508 (May 2024) has no GWh data. The documents API search for other EAPP trade tables found none.
- **NBI and NELSAP.** Only the Aug 2024 news item on Uganda-Rwanda. No NELSAP trade statistics found.
- **AfDB, AUDA-NEPAD.** No border-level flow tables found. The ERI article on the Africa Energy Portal (Jun 2026) has no figures.
- **Arab Union of Electricity.** Country totals only. The last edition online is 2018.
- **EAPP Regional Trade Conference 2024** (https://eappool.org/events/item.php?slug=regional-trade-conference-2024). Agenda and logistics note only, no presentations.
- **Web searches** for the explorer's decimal values (for example 573.61, 1,320.32) found nothing.
