# Bangladesh (BGD): official electricity statistics 2015-2025

**Second check (20 December 2026), corrections to the text below:**

- BPDB's unsplit renewable line is shown as solar (with wind until 2022-23 in generation, from 2023-24 in capacity).
- 2014-15 is left out of the explorer: BPDB's figures for it exclude rural electrification (REB).
- File names below are working names; the repo tables are `data-source/raw/BGD/bgd_*.csv`.
- Only page 1 of the scanned MIS reports lacks a text layer; the December 2022 MIS report is not saved locally.
- The residual range quoted below is approximate (December 2023 comes out at -70 GWh).


Lot 3, review of the Regional Power Explorer data. Compiled 2026-12-20. Every source below was accessed on 2026-12-20, and copies are saved in `data-source/raw/BGD/`. Values are as published. Where a value was computed (a sum or difference of published numbers), the CSV row says so. Nothing was estimated.

Output files, all in the same folder as this note:

- `BGD_generation.csv`
- `BGD_capacity.csv`
- `BGD_trade.csv`
- `BGD_peak.csv`
- `BGD_tariffs.csv`
- `BGD_fx_tax.md`

## 1. Fiscal year and calendar year

- **BPDB (Bangladesh Power Development Board)** publishes by fiscal year (FY), July to June. Its Annual Reports have no monthly generation tables. The 2024-25 report is the latest. The "Annual Report 2025-26" posted on the BPDB site is a one-page cover with no content (`d3865420-6c98-4b3c-a3cb-ef43ddaed56b.pdf`).
- **Monthly data** come from PGCB (Power Grid Bangladesh PLC, the national grid company and system operator). Two monthly report series are used:
  - The **MIS monthly report**. Its generation table is built from BPDB's commercial operation statistics, as the declaration page of each report states. Its monthly totals and imports, summed July to June, reproduce the BPDB Annual Report fiscal totals exactly. Example for FY 2024-25: 100,309.2 GWh against BPDB's single-buyer total of 100,309 GWh, and imports of 16,406.6 against 16,407. This is the basis of the calendar-year totals.
  - The **monthly operational report**, an Excel file whose sheet QF-MIS-03 is "System Operation Data". It gives monthly generation by fuel, monthly import and monthly maximum generation. It is the only monthly fuel split found. Its monthly maximum generation reproduces every BPDB fiscal-year maximum from 2014-15 to 2024-25 to the MW.
- In every file, fiscal and calendar values sit on separate rows: basis `FY` (period `2024-25`), `CY` (`2024`) or `month` (`2024-07`). They are never mixed in one series.

## 2. Definitions and scope

- **BPDB net generation (FY).** Grid-connected net generation bought by BPDB as single buyer. It covers:
  - public plants: BPDB, APSCL, EGCB, RPCL, NWPGCL, B-R Powergen, CPGCBL;
  - joint ventures: BCPCL Payra, BIFPCL Rampal;
  - IPPs, SIPPs, rental, quick rental and NENP plants;
  - REB/PBS purchases from small IPPs;
  - imports.

  It excludes captive generation (industrial self-generation, mostly gas) and off-grid supply (solar home systems, mini-grids). A few rooftop solar plants that sell to BPDB appear in the 2024-25 plant list (KEPZ, BRB, Akij, Sailo: about 10 GWh in total). Net-metered rooftop solar does not appear.

  FY 2014-15 is the exception: its fuel table excludes REB (43,738 GWh). From 2015-16 the fuel tables include REB.
- **BPDB fuel lines.** Natural gas, furnace oil, diesel/HSD, coal, hydro, solar and wind (split only from 2023-24), and import. From 2017-18 to 2022-23 BPDB gives a single "Renewable Energy" line. It is kept as "Solar and wind (not split by BPDB)" and is not assigned to solar. "Oil & Other Fossil" is furnace oil plus diesel/HSD. Both parts are also given as "of which" rows. There is no nuclear: the BPDB daily report of 16 December 2026 still lists Rooppur (1,200 MW) as a test run.
- **Captive and off-grid.** These are published only as occasional totals, never by fuel:
  - installed capacity of 25,235 MW at 30 June 2021 and 28,134 MW at 30 June 2023, including captive and off-grid (BPDB Annual Report 2020-21 PDF p.8; 2022-23 PDF p.8);
  - per-capita generation "including captive and off-grid renewable energy" of 661 kWh against 585.40 kWh on the grid in FY 2024-25 (Annual Report 2024-25 PDF p.10).

  No GWh figure for captive generation is published, so none is given.
- **PGCB MIS (month).**
  - "Total net generation (BPDB, JV, IPP, RPP & imported)" excludes REB and non-grid supply.
  - "Imported" includes Adani Godda (from about March 2023) and Nepal (from November 2024).
  - "Domestic" = total minus imported, computed.
- **PGCB operational (month).**
  - Grid generation by fuel, including REB. Plants owned by BPDB are counted gross (station use not deducted); other plants are counted net. The fuel rows therefore add up to "total net generation" plus BPDB station use, to within 1 GWh in most months.
  - Known breaks:
    1. From August 2023 to July 2024, 360 to 1,451 GWh a month sits in the total but in no fuel row: 2,455 GWh in Aug-Dec 2023 and 6,914 GWh in Jan-Jul 2024. The size and timing match the 1,224 MW S.S. Power coal plant (Banshkhali), which started then, but the report does not say so. That residual is a separate computed row, and the CY 2023 and CY 2024 coal sums are flagged as incomplete.
    2. "Import from India" in this report excludes Adani Godda up to July 2024 and includes it from August 2024.
    3. In April and May 2020 the printed total is below the sum of the fuels by 1.1 and 1.6 TWh. The total looks wrong; the fuel rows are kept.
    4. Solar appears from September 2017 and wind from August 2024. Earlier months have no row, so the first year of each is flagged as partial.
- **Peak.** "Maximum generation (MW)": system total at generation end, including imports. The BPDB daily generation report lists the Bheramara HVDC, Tripura, Nepal and Adani rows inside the gross total, and "Highest generation (generation end)" equals that total (`BPDB_daily/2026-12-16.pdf`). One definition is used for every year.

## 3. Main results

### Generation by fuel, BPDB, fiscal year (GWh)

| FY | Gas | Oil | Coal | Hydro | Solar | Wind | Solar+wind | Import | Total incl. import |
|---|---|---|---|---|---|---|---|---|---|
| 2014-15 | 29,731 | 9,119 | 941 | 566 |  |  |  | 3,380 | 43,738 (excl. REB) |
| 2015-16 | 35,822 | 10,740 | 847 | 962 |  |  |  | 3,822 | 52,193 |
| 2016-17 | 38,052 | 12,577 | 1,009 | 982 |  |  |  | 4,656 | 57,276 |
| 2017-18 | 39,804 | 15,370 | 1,693 | 1,024 |  |  | 4 | 4,783 | 62,678 |
| 2018-19 | 48,306 | 13,448 | 1,230 | 725 |  |  | 39 | 6,786 | 70,533 |
| 2019-20 | 51,290 | 9,600 | 2,968 | 825 |  |  | 62 | 6,674 | 71,419 |
| 2020-21 | 48,403 | 18,106 | 4,997 | 655 |  |  | 158 | 8,103 | 80,423 |
| 2021-22 | 47,136 | 24,350 | 5,342 | 744 |  |  | 323 | 7,712 | 85,607 |
| 2022-23 | 46,013 | 20,650 | 10,081 | 610 |  |  | 671 | 10,425 | 88,450 |
| 2023-24 | 46,579 | 11,797 | 19,138 | 825 | 873 | 69 |  | 16,715 | 95,996 |
| 2024-25 | 44,613 | 10,850 | 27,040 | 957 | 1,222 | 99 |  | 16,407 | 101,187 |

Notes:

- FY 2024-25 diesel/HSD is printed as -10 GWh: auxiliary use of idle HSD plants. Oil is therefore 10,860 - 10 = 10,850.
- FY 2020-21: the printed items sum to 80,422, against a printed total of 80,423.

### Calendar years (GWh)

| CY | MIS total incl. import | MIS import | MIS domestic | PGCB gas | PGCB oil | PGCB coal | PGCB hydro | PGCB solar | PGCB wind |
|---|---|---|---|---|---|---|---|---|---|
| 2015 | 46,324 | 3,611 | 42,712 | 34,606 | 9,000 | 1,004 | 898 |  |  |
| 2016 | 53,791 | 4,239 | 49,551 | 37,503 | 12,931 | 1,178 | 885 |  |  |
| 2017 | 57,984 | 4,924 | 53,060 | 39,784 | 13,962 | 1,113 | 1,030 | 1 (Sep-Dec) |  |
| 2018 | 64,522 | 5,261 | 59,261 | 43,613 | 15,664 | 1,762 | 865 | 16 |  |
| 2019 | 71,250 | 7,418 | 63,832 | 51,290 | 12,905 | 2,074 | 823 | 76 |  |
| 2020 | 71,786 | 7,051 | 64,735 | 48,398 | 13,821 | 4,803 | 701 | 73 |  |
| 2021 | 80,994 | 7,548 | 73,446 | 50,070 | 19,817 | 5,226 | 682 | 235 |  |
| 2022 | 86,320 | 8,581 | 77,739 | 45,301 | 26,298 | 7,866 | 775 | 420 |  |
| 2023 | 90,591 | 14,397 | 76,194 | 48,151 | 15,093 | 10,365 (incomplete) | 702 | 599 |  |
| 2024 | 97,026 | 16,438 | 80,589 | 45,403 | 11,661 | 17,284 (incomplete) | 939 | 846 | 32 (Aug-Dec) |
| 2025 | 104,532 | 17,228 | 87,304 | 45,089 | 11,554 | 30,070 | 882 | 1,407 | 64 |

- Demand = generation + imports - exports. Bangladesh exports nothing, so the official calendar-year demand on the grid is the MIS total including imports.
- That total excludes REB purchases from small IPPs. These are about 0.9 to 2.0 TWh a year: BPDB FY values are 1,999 GWh (2015-16), 1,882 (2017-18), 1,426 (2022-23), 1,165 (2023-24) and 878 (2024-25).
- The PGCB fuel columns include REB and count BPDB plants gross. Their sum is therefore not equal to "MIS domestic".

**Check of the PGCB monthly fuel data against BPDB, by fiscal year.** PGCB's July-June sums agree with BPDB by fuel as follows:

| Fuel | Difference, PGCB minus BPDB |
|---|---|
| Gas | within ±2.3%, except 2014-15 (+8.7%, because BPDB 2014-15 excludes REB) |
| Hydro | within ±1.7%, except 2024-25 (-10%) |
| Coal | +7% to +18% in 2014-15 to 2021-22, because Barapukuria is counted gross; -7% in 2022-23 and 2024-25; -43% in 2023-24 (the unallocated residual) |
| Oil | -0.5% to +17% (dual-fuel plants are classed differently) |

The monthly fuel split is therefore suitable for shares and seasonality. The fiscal-year BPDB values remain the reference by fuel.

### Installed capacity (MW, 30 June, grid incl. REB and import contracts)

| FY (30 June) | Gas | Oil | Coal | Hydro | Solar | Solar+wind | Import contracts | Total |
|---|---|---|---|---|---|---|---|---|
| 2014-15 | 6,781 | 3,228 | 200 | 230 |  |  | 500 | 10,939 (derated, see note) |
| 2015-16 | 7,628 | 3,657 | 250 | 230 |  |  | 600 | 12,365 |
| 2016-17 | 8,810 | 3,665 | 250 | 230 |  |  | 600 | 13,555 |
| 2017-18 | 9,413 | 4,823 | 524 | 230 | 3 |  | 660 | 15,953 (items sum to 15,653) |
| 2018-19 | 10,877 | 6,140 | 524 | 230 | 30 |  | 1,160 | 18,961 |
| 2019-20 | 10,979 | 6,830 | 1,146 | 230 | 38 |  | 1,160 | 20,383 |
| 2020-21 | 11,450 | 7,294 | 1,768 | 230 | 129 |  | 1,160 | 22,031 |
| 2021-22 | 11,476 | 7,619 | 1,768 | 230 | 229 |  | 1,160 | 22,482 |
| 2022-23 | 11,372 | 7,502 | 2,692 | 230 | 459 |  | 2,656 | 24,911 |
| 2023-24 | 12,441 | 7,068 | 5,108 | 230 |  | 595 | 2,656 | 28,098 |
| 2024-25 | 11,794 | 6,247 | 5,683 | 230 |  | 764 | 2,696 | 27,414 |

- **2014-15** is the derated "generation capacity", the only fuel split in that report. Installed capacity was 11,534 MW (Annual Report 2024-25 PDF p.44).
- **2017-18**: the fuel side of the table does not add up. It sums to 15,653 MW, while the printed total and the plant-type side give 15,953 MW. The row is kept as published and flagged.
- **Captive and off-grid** totals (no fuel split): 25,235 MW in 2020-21 and 28,134 MW in 2022-23.
- **No calendar-year capacity** is published. BPDB gives 30 June only. PGCB does not publish capacity by fuel monthly.

### Imports by partner and route (GWh, FY, BPDB purchases from India)

| FY | Bheramara HVDC | Tripura | Adani Godda | Nepal | PTC 40 MW (route not stated) | Sum of contracts (billed) | BPDB operational total |
|---|---|---|---|---|---|---|---|
| 2014-15 | 3,513 |  |  |  |  | 3,513 | 3,380 |
| 2015-16 | 3,713 | 191 |  |  |  | 3,904 | 3,822 |
| 2016-17 | 3,779 | 718 |  |  | 197 | 4,694 | 4,656 |
| 2017-18 | 3,496 | 991 |  |  | 300 | 4,788 | 4,783 |
| 2018-19 | 5,657 | 1,028 |  |  | 95 | 6,781 | 6,786 |
| 2019-20 | 5,684 | 1,005 |  |  |  | 6,689 | 6,674 |
| 2020-21 | 7,100 | 1,029 |  |  |  | 8,129 | 8,103 |
| 2021-22 | 6,703 | 941 |  |  |  | 7,644 | 7,712 |
| 2022-23 | 7,843 | 1,074 | 1,598 |  |  | 10,515 | 10,425 |
| 2023-24 | 7,676 | 972 | 8,167 |  |  | 16,815 | 16,715 |
| 2024-25 | 7,900 | 478 | 8,032 | 16 |  | 16,425 | 16,407 |

**Contract to route mapping.**

- **Bheramara-Baharampur HVDC**: NVVN 250 MW; PTC 250 MW (until 2018-19); NVVN 300 MW; PTC 200 MW; Sembcorp 250 MW. The HVDC station is 1,000 MW = 250 + 300 + 200 + 250 (BPDB daily report: "Bheramara (HVDC) India 1000").
- **Tripura-Cumilla**: NVVN Tripura 100 MW, then 160 MW (daily report: "Import (Tripura) India 160").
- **Adani Godda**: the dedicated plant in Jharkhand (1,496 MW).
- **Nepal**: the 40 MW NEA contract, which reaches Bangladesh through the Indian grid and Bheramara. The daily report lists it beside Bheramara in the Khulna zone.
- **PTC 40 MW** (2016-17 to 2018-19): BPDB gives no route. The NTV report on the cabinet approval says it came from West Bengal, which would mean Bheramara. It is kept as "route not stated".

The BPDB plant-wise tables use other labels. In 2018-19 to 2020-21, for example, the PTC 200 MW energy is labelled "Import from Tripura (2nd Phase) 60 MW". The purchase table was preferred because it names the contracts consistently.

**Monthly imports.** PGCB MIS gives monthly imports covering all routes and partners. It is complete for 2014-01 to 2026-08 and gives the calendar-year totals in `BGD_trade.csv`. Imports by route by month or by calendar year are not published.

- PGCB's live page "ভারত থেকে আমদানিকৃত বিদ্যুৎ" (`https://erp.powergrid.gov.bd/w/generations/imported_power_india_bn`) gives half-hourly MW for Bheramara, Tripura and Adani. Turning that into energy would be an estimate, so it was not used.
- Bangladesh exports nothing: no export row in BPDB, PGCB or CERC.

### Annual peak (MW, maximum generation incl. imports)

| FY | MW | When (local) | CY | MW | When (local) |
|---|---|---|---|---|---|
| 2014-15 | 7,817 | 2015-05-31 21:00 | 2015 | 8,177 | 2015-08-13 21:00 |
| 2015-16 | 9,036 | 2016-06-30 21:00 | 2016 | 9,036 | 2016-06-30 21:00 |
| 2016-17 | 9,479 | 2017-06-07 21:00 | 2017 | 9,507 | 2017-10-18 19:30 |
| 2017-18 | 10,958 | 2018-05-28 21:00 | 2018 | 11,623 | 2018-09-19 19:30 |
| 2018-19 | 12,893 | 2019-05-29 21:00 | 2019 | 12,893 | 2019-05-29 21:00 |
| 2019-20 | 12,738 | 2019-08-05 19:30 | 2020 | 12,892 | 2020-09-05 19:30 |
| 2020-21 | 13,792 | 2021-04-27 20:00 | 2021 | 13,792 | 2021-04-27 20:00 |
| 2021-22 | 14,782 | 2022-04-16 21:00 | 2022 | 14,782 | 2022-04-16 21:00 |
| 2022-23 | 15,648 | 2023-04-19 21:00 | 2023 | 15,648 | 2023-04-19 21:00 |
| 2023-24 | 16,477 | 2024-04-30 21:00 | 2024 | 16,477 | 2024-04-30 21:00 |
| 2024-25 | 16,603 | 2025-05-10 21:00 | 2025 | 16,794 | 2025-07-23 21:00 |

- **Sources.** FY values come from BPDB Annual Report 2024-25 PDF pp.46-47. The dates and times, and all CY values, come from the PGCB monthly operational reports. The dates in the BPDB Annual Reports agree: 7 June 2017, 28 May 2018, 29 May 2019, 27 April 2021, 19 April 2023, 30 April 2024 and 10 May 2025. So does the 16,794 MW of 23 July 2025 quoted in the 2024-25 report.
- **CY 2014**: 7,418 MW on 2014-07-18. **FY 2025-26**: 17,200.79 MW on 2026-05-20, PGCB only.
- **Do not use** the BPDB "daily max generation" database (`misc.bpdb.gov.bd/daily-max-generation`). It stores the daily evening-peak value under the report date, the day after the event. Its values differ from the official maxima, for example 14,243 MW on 2023-04-20 against the official 15,648 MW on 2023-04-19.

### Tariffs 2025 and exchange rate

- **Tariffs**: see `BGD_tariffs.csv`.
  - The tariff in force throughout 2025 was set by the Power Division notification S.R.O. 43-Law/2024 of 29 February 2024, effective from billing month February 2024. It was issued under section 34A of the BERC Act, so it is a government order, not a BERC order. The next change was the BERC order effective June 2026, which BPDB lists as "Tariff Rate: Effect from June 2026". BPDB lists no 2025 retail change.
  - Residential (LT-A), BDT/kWh: lifeline (consumers using at most 50 kWh in the month) 4.63; 0-75 kWh 5.26; 76-200 kWh 7.20; 201-300 kWh 7.59; 301-400 kWh 8.02; 401-600 kWh 12.67; above 600 kWh 14.61. Demand charge 42 BDT/kW/month.
  - Industry at 11 kV (MT-3): flat 10.88, off-peak 9.75, peak 13.62 BDT/kWh. At 33 kV (HT-3): flat 10.75, off-peak 9.69, peak 13.47 BDT/kWh. Demand charge 90 BDT/kW/month for both. Peak is 17:00-23:00.
  - VAT is 5% on top of these rates.
- **Exchange rate**: see `BGD_fx_tax.md`. CY 2025: 122.107 BDT/USD, the mean of Bangladesh Bank's 12 monthly averages (computed, not a published annual figure).

## 4. Comparison with Ember (explorer `BGD.json`)

Ember's Bangladesh year Y is, in practice, BPDB fiscal year (Y-1)-Y relabelled. Its implied net imports (demand minus generation) equal BPDB's FY imports to the GWh for 2015-2023:

| Ember year | Ember net imports (GWh) | BPDB FY imports (GWh) |
|---|---|---|
| 2015 | 3,380 | FY 2014-15: 3,380 |
| 2016 | 3,820 | FY 2015-16: 3,822 |
| 2019 | 6,790 | FY 2018-19: 6,786 |
| 2023 | 10,430 | FY 2022-23: 10,425 |

Ember coal, oil and hydro are BPDB's FY values (FY ending in Y) increased by about 6%, which looks like a net-to-gross step. Ember gas is far higher than any official figure, which points to captive generation being added.

Differences over 5% against official calendar-year data, and their causes:

| Item | Ember | Official CY data | Difference | Cause |
|---|---|---|---|---|
| Total generation | | PGCB fuel sum | The PGCB sum is 15-26% below Ember every year | Mostly gas (next row) |
| Gas | 13 to 24 TWh above PGCB CY gas | PGCB CY gas | Ember 33-53% higher, e.g. 2024: 67,030 against 45,403 GWh | Ember adds captive (industrial) gas generation, which BPDB and PGCB exclude. BPDB publishes no captive GWh, so this cannot be checked. |
| Imports 2015-2022 | | MIS CY imports | 6-11%; MIS higher except in 2021 | FY versus CY timing in a growing series |
| Imports 2023 | 10,430 | MIS CY 14,397 | Ember 28% lower | Ember 2023 = FY 2022-23, which holds only 1,598 GWh of Adani |
| Imports 2024 | 10,000 | MIS CY 16,438; BPDB FY 2023-24 16,715 | Ember 39% lower | Ember appears to leave out most Adani Godda supply (8.2 TWh a year). India's non-Adani supply was about 8.5 TWh. |
| Imports 2025 | 14,650 | MIS CY 17,228 | Ember 15% lower | Same as 2024 |
| Coal 2019, 2020, 2022 | | PGCB CY coal | PGCB 39-60% higher | FY timing while Payra (2020) and Rampal (2022-23) ramped up |
| Coal 2024 | 20,290 | PGCB CY 17,284 | Ember 17% higher | The PGCB figure misses up to 6.9 TWh (unallocated residual); Ember is close to BPDB FY 2023-24 (19,138) |
| Coal 2025 | 22,252 | PGCB CY 30,070; BPDB FY 2024-25 27,040 | Ember 26% lower | Ember lags |
| Solar | 1.8 to 6 times PGCB in 2019-2025 | PGCB grid solar | | Ember includes off-grid solar home systems and rooftop solar; BPDB and PGCB are grid only. Example 2025: Ember 2,501 GWh against PGCB grid 1,407 GWh. |
| Wind | 0 in 2023-2025 | BPDB 69 (FY 2023-24) and 99 GWh (FY 2024-25); PGCB 64 GWh (CY 2025) | | The 60 MW US-DK plant at Cox's Bazar |
| Hydro | | PGCB CY hydro | ±10-50% | Monsoon timing, FY versus CY. Only Karnafuli (Kaptai) produces. |
| Oil 2020, 2023 | | PGCB CY oil | 2020 +36%, 2023 -31% | FY versus CY: oil swung sharply with gas and LNG shortages in 2022 |

Implication for the explorer: the official grid demand (MIS, CY) is 12-26% below Ember's demand, because of captive generation and off-grid solar. The official series and Ember are not interchangeable. If official data replace Ember, the explorer should say "grid only, excludes captive and off-grid".

## 5. India mirror (`public/data/trade/IND.json`, CERC, India FY April-March)

PGCB monthly operational imports exclude Adani Godda up to July 2024. Summed April-March, they match CERC's India exports to Bangladesh within -3.6% to +1.0% (GWh):

| India FY | PGCB (Apr-Mar) | CERC | Difference |
|---|---|---|---|
| 2014-15 | 3,306 | 3,272 | +1.0% |
| 2015-16 | 3,676 | 3,654 | +0.6% |
| 2016-17 | 4,392 | 4,420 | -0.6% |
| 2017-18 | 4,780 | 4,809 | -0.6% |
| 2018-19 | 5,622 | 5,690 | -1.2% |
| 2019-20 | 6,868 | 6,988 | -1.7% |
| 2020-21 | 7,374 | 7,552 | -2.4% |
| 2021-22 | 7,254 | 7,302 | -0.7% |
| 2022-23 | 8,311 | 8,622 | -3.6% |
| 2023-24 | 8,314 | 8,414 | -1.2% |

In the same 2023-24 window, the PGCB MIS imports including Adani were 16,282 GWh, about twice CERC's figure. So **CERC's exports to Bangladesh exclude the Adani Godda plant**. The note in `IND.json` ("probably excluded") can be made firm.

For 2024-25 a like-for-like monthly comparison is impossible, because the operational series includes Adani from August 2024. BPDB's non-Adani, non-Nepal purchases for July 2024 to June 2025 were 8,377 GWh, against CERC's 8,118 GWh for April 2024 to March 2025.

## 6. Sources

All BPDB annual reports are listed on `https://bpdb.gov.bd/pages/static-pages/6922dee6933eb65569e1e3c8` (saved as `web_pages/6922dee6933eb65569e1e3c8.html`). Object-storage base: `https://objectstorage.ap-dcc-gazipur-1.oraclecloud15.com/n/axvjbnqprylg/b/V2Ministry/o/office-bpdb/`.

| Document | Local file (raw/BGD) | Pages used |
|---|---|---|
| BPDB Annual Report 2014-15 (scanned) | `b811cdcb98d4486db1b8198ce82b8fa3.pdf` (2024/12/) | p.13 generation capacity by fuel, p.14 energy by fuel |
| BPDB Annual Report 2015-16 (scanned) | `bd5116d2b7a741909cce5dacfa6b8c3e.pdf` | p.13 capacity, p.14 energy, p.106 purchases from India FY 2015-16 and 2014-15 |
| BPDB Annual Report 2016-17 | `7b2fab50fc25485db3713054b483d369.pdf` | p.10 key statistics, p.13 capacity, p.14 energy, p.102 purchases |
| BPDB Annual Report 2017-18 | `b03f22241a3348c3a4efa7c753a7494e.pdf` | p.9, p.12, p.13, p.52, p.101 |
| BPDB Annual Report 2018-19 | `88f4c583b05a4c2e9b6d66bbff020a32.pdf` | p.9, p.12, p.13, p.52, p.101 |
| BPDB Annual Report 2019-20 | `218f3fdc40a944c6a1fd7d70bbdd231c.pdf` | p.13, p.14, p.59, p.109 |
| BPDB Annual Report 2020-21 | `060d5987327f4dafbd1832b9938972fd.pdf` | p.8, p.13, p.14, p.59, p.109 |
| BPDB Annual Report 2021-22, revised (scanned) | `1f5c041688094a2a90ee9100e9f206e4.pdf` | p.13 capacity, p.14 energy (same values in the original, `bb3c955a856b4ed1b7b8b5931f80edfa.pdf`) |
| BPDB Annual Report 2022-23, revised | `651fabb73895432c99a7f6760e1b381d.pdf` | p.8, p.11, p.14, p.15, p.120 (original `2748e7706f364e26a80152e91e6b8c81.pdf` has the same values) |
| BPDB Annual Report 2023-24 | `Bangladesh Power Development Board (BPDB) AR 23-24.pdf` (Google Drive link on the BPDB page) | p.11, p.13-15, p.49, p.118 |
| BPDB Annual Report 2024-25 | `Annual Report 2024-25(রিপ্লেস).pdf` (Google Drive link on the BPDB page) | p.10-11 key statistics, p.13-15, p.43-47 year-wise tables, p.51 import by contract, p.121 note 28.2 purchases |
| BPDB "Annual Report 2025-26" | `d3865420-6c98-4b3c-a3cb-ef43ddaed56b.pdf` (2026/9/) | cover only, no data |
| PGCB monthly operational reports, Jan 2013 to Aug 2026 (161 files) | `PGCB_monthly_operational/` (original names, e.g. `December-2025.xlsx`) | sheet QF-MIS-03 |
| PGCB MIS monthly reports, Jan 2013 to Aug 2026 (160 files) | `PGCB_MIS_monthly/` (e.g. `MIS Dec-25.pdf`) | page 1 table A-1 Generation |
| BPDB daily generation report 16 Dec 2026 | `BPDB_daily/2026-12-16.pdf` (`https://misc.bpdb.gov.bd/storage/daily_entry/2026-12-16.pdf`) | import rows and route names, definition of highest generation |
| Retail tariff gazette 29 Feb 2024 | `tariff/80314de9884b4d84b4d98f15baa82bd5.pdf` (same file as `628c48fb...pdf`) | pp.1914-1919 |
| BERC tariff effective June 2026 (to show the 2024 tariff ran to May 2026) | `tariff/e37ed032-...pdf`, `tariff/c6120d83-...pdf` | list position only |
| VAT and SD Act 2012, schedules (bdlaws) | `vat_fx/2026-08-27-...-(1st,-2nd,-3rd-schedule).pdf` | p.77 S057 |
| NBR letter 24 May 2017 on VAT on electricity | `vat_fx/Electricity_Price_under_new_VAT.pdf` | para 4 |
| Bangladesh Bank Major Economic Indicators, July 2025 and December 2025 (Internet Archive copies) | `vat_fx/2025_july.pdf`, `vat_fx/2025_december_final.pdf` | table 16, PDF p.31 |

Source URLs:

- PGCB monthly operational reports: list at `https://erp.powergrid.gov.bd/w/report/<id>/show_report`, linked from `https://pgcb.gov.bd/` as "মাসিক পরিচালন প্রতিবেদন". Files at `https://erp.powergrid.gov.bd/web/files/download?location=erp%2Fweb%2Freport_docs%2F<n>.xlsx`.
- PGCB MIS monthly reports: list linked from `https://pgcb.gov.bd/` as "এমআইএস প্রতিবেদন".
- Retail tariff gazette: `https://objectstorage.ap-dcc-gazipur-1.oraclecloud15.com/n/axvjbnqprylg/b/V2Ministry/o/office-bpdb/2024/12/80314de9884b4d84b4d98f15baa82bd5.pdf`, listed on `https://bpdb.gov.bd/pages/static-pages/6922df14933eb65569e1fb91`.

Notes on access and reading:

- **PGCB list pages** include junk test uploads ("pentest-canary", "t", "y"). These were not downloaded.
- **Scanned reports** (Annual Reports 2014-15, 2015-16 and 2021-22; MIS April, May, June and December 2018) were read visually from rendered page images. No OCR was available.
- **Sites that blocked or broke automated access:**
  - bb.org.bd: captcha, so Internet Archive copies were used.
  - berc.org.bd: incomplete TLS certificate chain, so not used. The BERC/Power Division tariff documents are on BPDB's site instead.
  - The old portal bpdb.portal.gov.bd no longer resolves.
- **Gaps in the PGCB report series:**
  - MIS reports missing on the site: October-November 2016 and February 2017. Those months were taken from the next month's report or from the same-month-last-year column.
  - MIS reports that are scanned without a text layer: July-August 2015, August-October 2018 and January-June 2019. Those months come from the next month's report or the next year's report (`basis_row` in the CSV).
  - The operational report for December 2015 returns 404 and July 2015 is not listed. Both months come from the following month's report.

## 7. Open doubts and what is missing

1. **Calendar-year generation by fuel** exists only from PGCB's operational series. It is not identical to BPDB's fuel accounting: plants are counted gross or net differently, and dual-fuel plants are classed differently. Coal is incomplete in CY 2023 and CY 2024 because of the unallocated residual. Coal and oil should be read as approximate shares, not BPDB-consistent totals.
2. **Captive and off-grid generation** (GWh) is not published by BPDB, PGCB or the Power Cell in the documents found. Only capacity totals and per-capita figures appear. Ember's extra gas cannot be checked against an official source. SREDA's renewable-energy database (off-grid solar capacity) was not consulted.
3. **Imports by route** are available by fiscal year only, and only as billed contract energy. The route is inferred from contract names and capacities. Monthly and calendar-year route splits are not published.
4. **Nepal by calendar year**: BPDB FY 2024-25 shows 15.83 GWh from NEA. The FY 2025-26 report (which covers the June-November 2025 Nepal season) is not yet published, and PGCB MIS does not split Nepal from India. Calendar-year imports are therefore India and Nepal together.
5. **2025 FX** is a computed mean of monthly averages, not a Bangladesh Bank annual figure.
6. **Tariff structure**: the gazette gives the slab rates but does not say in words whether residential billing is telescopic (each slab rate applied to the kWh within that slab). The lifeline footnote implies that consumers above 50 kWh are billed from the 0-75 kWh step.
7. **FY 2014-15** generation excludes REB. FY 2014-15 capacity is derated. FY 2017-18 capacity by fuel does not add up in the source.
8. **MIS revisions**: a few months were revised in later reports, the largest being May 2018 (5,479 to 5,463.70 GWh). The month's own report is used throughout; the alternative values are in `mis_monthly_final.csv`, column `alts`. The MIS fiscal-year sums reproduce BPDB's FY totals except 2018-19 (68,407 against 68,616 GWh, -0.3%), where five months come from the next year's reports.

## 8. Scripts


| Script | Purpose |
|---|---|
