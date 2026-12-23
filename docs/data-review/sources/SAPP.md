# SAPP Coordination Centre and RERA: regional data for lot 6

Reviewed on 2026-12-22. Scope: what the Southern African Power Pool (SAPP) Coordination Centre and the Regional Electricity Regulators Association of Southern Africa (RERA) publish for the SAPP members: Angola, Botswana, DR Congo, Eswatini, Lesotho, Malawi, Mozambique, Namibia, South Africa, Tanzania, Zambia and Zimbabwe. Public documents only.

Tables in `data-source/raw/SAPP/` (cross-checks, not used by the pipeline):

- `sapp_capacity.csv`: 186 rows. Installed and operating capacity by member (7 financial years), installed capacity by utility and technology (4 years), and monthly "available at time of peak" for LEC and EEC (2024 to Q1 2026).
- `sapp_peaks.csv`: 210 rows. Maximum demand by member (7 financial years), the historic peak table 2015-2020, peaks quoted in the 2022 report text, and monthly snapshots for LEC and EEC (2024 to Q1 2026).
- `sapp_flows.csv`: 186 rows. Net imports and net exports by member (7 financial years) and regional traded volumes (competitive market by product, bilateral total) for 2014/15 to 2021/22.
- `sapp_tariffs.csv`: 46 rows. Average tariff by utility or country, USc/kWh: 2014/15, 2015/16, 2019/20 and February 2021.

## 1. Summary

| Block | Coverage | Source | Status |
|---|---|---|---|
| Installed and operating capacity by member | SAPP years 2014/15 to 2020/21 (April-March) | SAPP utility general statistics tables (annual reports 2015-2021, statistics files) | Found. 2015/16 repeats 2014/15 exactly. Several later rows repeat earlier years. No member table after 2020/21. |
| Installed capacity by technology and utility | 2014/15 (repeated as 2015/16), 2017/18, 2018/19, 2019/20 | "Generation mix" tables | Found. Utility-level only (EDM and HCB separate, ZESCO and LHPC separate). Totals do not always match the general table. |
| Maximum demand by member | 2014/15 to 2020/21 | Same general statistics tables | Found. No date, no definition. Many values repeat across years. |
| Historic actual peak demand | 2010 to 2020 (2015-2020 kept) | Annual Report 2021, Table 2 | Found. Year basis and definition not stated. |
| Monthly peak and available capacity | Monthly or quarterly snapshots, 2024 to Q1 2026 | SAPP monthly and quarterly reports | Extracted for LEC and EEC only. Other members are in the same tables. Definition changed in October 2025 (recorded after load shedding, then potential without load shedding). |
| Trade by member | Net imports and net exports, 2014/15 to 2020/21 | General statistics tables | Found as member totals only. No partner, no gross flows. |
| Trade between members (from/to) | none | | Not published by SAPP in any document found. |
| Regional traded volumes | 2014/15 to 2021/22 (competitive total); product split 2016/17 and 2019/20; bilateral total 2016/17 and 2019/20 | Annual reports, markets sections | Found. 2022/23 onwards only monthly (market performance reports), not summed here. |
| Average tariffs | 2014/15, 2015/16, 2019/20, February 2021 | SAPP statistics files and Annual Report 2021 | Found. One average per utility. VAT treatment not stated. |
| RERA tariff publication | Editions for 2009, 2009-2010 (published 2011), 2012-2013, 2014 | RERA, archived | Old only. No edition with data after 2014 found online. Nothing for 2025. |

**Main findings.**

- **SAPP publishes no member-to-member flow table.** The only member-level trade figures are "Net Imports" and "Net Exports" (GWh) in the utility statistics tables. They give no partner and do not say how wheeling or the netting is handled.
- **The member tables are often stale.** The 2015/16 table copies 2014/15 in full. The 2020/21 table repeats the 2017/18 energy columns for nine of twelve members. Lesotho's row is the same from 2017/18 to 2020/21, rounded in the 2019/20 file (74 MW installed, 70 MW operating, 150 MW maximum demand, 332 GWh sent out, 294.39 GWh net imports). Treat these tables as utility submissions that were often not updated.
- **Utility scope, not national.** Each row is one utility (or a group such as EDM/HCB/MOTRACO). For Eswatini the row is EEC (SEC before 2018) only. It does not include the sugar mills. For Lesotho it is LEC, which buys from the 'Muela plant. LHPC in the generation-mix tables is the Lunsemfwa Hydro Power Company of Zambia, not a Lesotho entity.
- **No SAPP annual report after the 2022 edition (year to March 2022) is online.** Later data exist only in monthly and quarterly reports.

## 2. Definitions and scope

- **SAPP year.** The annual reports cover the SAPP financial year from 1 April to 31 March. The Operating Sub-Committee report in the 2022 edition says: "The period under review is from 1 April 2021 to 31 March 2022". Each statistics table carries a label such as "2017/2018". The CSVs use basis `FY Apr-Mar (2017-18)` and year = the year the period starts. The tables do not state the reference date for capacity.
- **Utility general statistics tables.** Columns: Installed Capacity (MW), Net or Operating Capacity (MW), Maximum Demand (MW), from 2017/18 "Peak Demand Plus Reserves", Sales (GWh), customers, employees, Generation Sent Out (GWh), Net Imports (GWh), Net Exports (GWh), transmission losses (%), revenue and financial ratios. The column is called "Net Capacity" in 2014/15 to 2016/17 and "Operating Capacity" from 2017/18. Neither term is defined. I put both in `available_mw`.
- **Scope of each row.** The row is the member utility, as reported by it to SAPP. Angola is ENE, then RNT. Mozambique is EDM/HCB (2014/15 to 2016/17), then EDM/HCB/MOTRACO. Zambia is ZESCO, then ZESCO/CEC/LHPC (plus Ndola Energy in 2020/21). Eswatini is SEC, renamed EEC. Whether IPPs, captive plants or imports under contract are included is never stated. Generation is "sent out", so net of station use.
- **Maximum demand.** No date, no time, no definition (gross or net, with or without exports, with or without load shedding).
- **Historic actual peak demand (2021 report, Table 2).** Labelled by year (2010 to 2020) without saying calendar or financial year. Values for 2014 to 2018 match the "Maximum Demand" of the statistics tables of the same or next year, so the table is likely a compilation of those submissions. The 2022 report text calls 2020 and 2021 values "annual peak demand in 2021 compared to 2020" (for Eskom 31,470 and 31,952 MW), which suggests calendar years at least for the last points.
- **Monthly and quarterly snapshots.** Table "Power Supply - Demand Situation" in each monthly or quarterly report, by utility. Up to August 2025: "Available (MW), during time of peak", "Recorded Peak Demand (MW)" with note "Recorded peak demand - after load shedding", and "Load Shed (MW)". From October 2025: "Available (MW), during time of peak", "Firm Imports", "Potential Peak Demand (MW)" with note "Potential Peak Demand without load shedding", and "Load Shed (MW) (Estimated)". Note 2 flags "Estimated figures". These are monthly or quarterly values, not annual maxima. I did not derive any annual maximum from them.
- **Net imports and net exports.** Member totals as published. No partner. Not stated whether metered, scheduled or settled, or whether wheeled power is counted at both ends.
- **Regional traded volumes.** Competitive market = Day-Ahead Market (DAM), Intra-Day Market (IDM), Forward Physical Market monthly and weekly (FPM-M, FPM-W); before 2015/16, DAM and post-DAM (PDAM). "Bilateral" = energy traded under bilateral contracts as reported to SAPP. These are regional totals only.
- **Average tariffs.** One "average electricity tariff" per utility in US cents per kWh. Customer mix, taxes, exchange rate and period are not stated.

## 3. Sources

All saved under `data-source/raw/SAPP/` in the repo. Accessed 2026-12-22. Listing pages saved in `sapp/web_2026-12-22/` (annual reports, statistics, monthly reports, market reports, demand and supply, RERA resource library).

### 3.1 SAPP annual reports (`sapp/annual_reports/`)

Listed on https://www.sapp.co.zw/annual-reports. URL pattern `https://www.sapp.co.zw/sites/default/files/<file>`.

| Report (period) | File | Pages used |
|---|---|---|
| Annual Report 2015 (Apr 2014 to Mar 2015) | `SAPP Annual Report-2015 (1).pdf` | Table 1 "SAPP Utility General Information - 2014/15", PDF p.40 (printed 38); traded volume, PDF p.26 (printed 24) |
| Annual Report 2016 (Apr 2015 to Mar 2016); image only | `SAPP ANNUAL REPORT 2016 (2).pdf` | Table 1 "... 2015/16", PDF p.45 (printed 42); tariff chart PDF p.46 (printed 43) |
| Annual Report 2017 (Apr 2016 to Mar 2017) | `SAPP.pdf` | "SAPP Utility General Statistics 2016/2017", PDF p.46 (printed 44), rotated; market tables PDF pp.27-28 (printed 25-26) |
| Annual Report 2018 (Apr 2017 to Mar 2018) | `30955_Sapp Annual Report 2018.pdf` | section 16 "SAPP Utility General Statistics 2017/2018", PDF pp.60-61; traded volume PDF p.40 |
| Annual Report 2019 (Apr 2018 to Mar 2019); image only | `SAPP ANNUAL REPORT 2019.pdf` | section 15 "Utility Statistics": general statistics 2018/19 PDF p.81 (printed 79); generation mix 2018/2019 PDF p.82 (printed 80) |
| Annual Report 2020 (Apr 2019 to Mar 2020) | `Sapp Annual Report 2020.pdf` | Planning Table 1 PDF p.18; market tables PDF pp.38 and 42. No utility statistics table in this edition |
| Annual Report 2021 (Apr 2020 to Mar 2021) | `Full Report SAPP.pdf` | Table 1 "SAPP Utility General Statistics - 2020/21" PDF p.56 (printed 54); Table 2 "SAPP Utility Actual Peak Demand 2010 to 2020" and Graph 1 tariffs PDF p.57 (printed 55); market text PDF p.29 (printed 27) |
| Annual Report 2022 (Apr 2021 to Mar 2022) | `SAPP Annual Report 2022.pdf` | OSC text PDF p.30; market PDF pp.44-46. No utility statistics table in this edition |

### 3.2 SAPP statistics files (`sapp/statistics/`)

Listed on https://www.sapp.co.zw/sapp-statistics.

| File | Content used |
|---|---|
| `R9 - SAPP Statistics - 2015.pdf` | Table 1 "SAPP Existing Generation Stations - 2014/15" (mix by utility, MW), PDF p.1; Graph 3 "Average Electricity Tariff 2014/15", PDF p.2 (chart labels). A second link (`..._0.pdf`) is the same file (same MD5) and was not kept. |
| `R9 - SAPP Statistics - 2016.pdf` | Table 1 "... 2015/16" (identical numbers to 2014/15); Graph 3 "Average Electricity Tariff 2015/16", PDF p.1 (chart labels) |
| `Utility general statistics and forecasts 2017_18.pdf` | "SAPP Utility General Statistics 2017/2018" PDF p.1; generation mix 2017/2018 PDF p.2; tariff chart PDF p.3 (no data labels, not used) |
| `Statistics 2019-20.pdf` | "Statistics 2019/20" PDF p.1; generation mix 2019/20 PDF pp.2-3; tariff table PDF p.5 |

### 3.3 SAPP monthly and quarterly reports (`sapp/monthly/`, `sapp/quarterly/`)

Listed on https://www.sapp.co.zw/monthly-reports-0. Used for the "Power Supply - Demand Situation" table (LEC and EEC rows). Monthly: January, February, April, May, July, October and November 2024; January, February, April, May, July, August, October and November 2025. Quarterly: Q1 to Q4 of 2024/25, Q1 to Q4 of 2025/26. Page numbers per row are in the CSVs.

### 3.4 SAPP market performance reports (`sapp/market/`)

Listed on https://www.sapp.co.zw/market-reports (monthly from January 2015 to August 2026). Saved March 2024 and March 2025 to check content. They give monthly regional volumes by market and the bilateral total, never by member. Not used for values.

### 3.5 RERA and SADC (`rera/`, `sadc/`)

- `rera/acismoz_rera tariff publication_2011-edition.pdf`: "RERA Publication on Electricity Tariffs & Selected Performance Indicators for the SADC Region", USAID Southern Africa Trade Hub / AECOM, August 2011 (data mostly 2009). Copy hosted at https://www.acismoz.com/wp-content/uploads/2017/06/rera%20tariff%20publication.pdf.
- `rera/wayback_20250210_307_RERA-Tariff-Publication-2012-2013_TRUNCATED-1MiB.pdf` and `rera/wayback_20250210_c0e_RERA-Tariff-Publication-2014_TRUNCATED-1MiB.pdf`: Internet Archive captures of https://rerasadc.com/wp-content/uploads/2021/03/307_RERA-Tariff-Publication-2012-2013.pdf and .../c0e_RERA-Tariff-Publication-2014.pdf. Both captures stop at 1 MiB; only the first pages open. The live URLs return 404.
- `sadc/SADC_ENERGY_MONITOR_2018.pdf`: SADC Secretariat, "SADC Energy Monitor 2018", https://sadc.int/sites/default/files/2021-07/SADC_ENERGY_MONITOR_2018.pdf. Section 2.5, PDF p.25 (printed 24): RERA "noted in October 2017 ... that they are lagging behind in producing the Tariffs Publication due to in-house capacity constraints".

## 4. The series

### 4.1 Installed / operating (net) capacity, MW (`sapp_capacity.csv`)

| Member | 2014/15 | 2015/16 | 2016/17 | 2017/18 | 2018/19 | 2019/20 | 2020/21 |
|---|---|---|---|---|---|---|---|
| AGO | 2,210 / 1,805 | 2,210 / 1,805 | 2,210 / 1,772 | 3,129 / 2,500 | 5,235.8 / 4,245.5 | 4,898 / 4,426 | 5,878 / 4,877 |
| BWA | 892 / 460 | 892 / 460 | 892 / 410 | 927 / 459 | 928 / 459 | 928 / 459 | 892 / 322 |
| COD | 2,442 / 1,485 | 2,442 / 1,485 | 2,442 / 1,098 | 2,457 / 1,076 | 2,624 / 1,588.6 | 2,777 / 1,589 | 2,879.5 / 2,769.3 |
| LSO | 72 / 72 | 72 / 72 | 74 / 70 | 74 / 70 | 74 / 70 | 74 / 70 | 74 / 70 |
| MWI | 351 / 351 | 351 / 351 | 366 / 351 | 352 / 351 | 496.5 / 330 | 497 / 330 | 506 / 330 |
| MOZ | 2,308 / 2,279 | 2,308 / 2,279 | 3,074 / 2,279 | 2,724 / 2,279 | 2,744 / 2,279 | 2,744 / 2,279 | 2,796 / 2,642 |
| NAM | 501 / 392 | 501 / 392 | 508 / 354 | 538 / 354 | 614 / 389.5 | 614 / 390 | 624 / 389.5 |
| ZAF | 46,963 / 41,074 | 46,963 / 41,074 | 46,963 / 44,134 | 50,774 / 48,463 | 50,774 / 48,463 | 51,849 / 42,817 | 60,326 / 48,215 |
| SWZ | 70.6 / 70 | 70.6 / 70 | 61 / 55 | 70 / 55 | 61 / 55 | 61 / 55 | 71 / 65 |
| TZA | 1,380 / 1,143 | 1,380 / 1,143 | 1,366.6 / 1,225.2 | 1,366 / 823 | 1,565.7 / 1,325 | 2,324 / 1,758 | 1,565 / 1,382.1 |
| ZMB | 2,128 / 2,029 | 2,128 / 2,029 | 2,877.8 / 1,385 | 2,734 / 2,734 | 2,926 / 2,766 | 2,975 / 2,766 | 2,891 / 2,736 |
| ZWE | 2,045 / 1,600 | 2,045 / 1,600 | 2,045 / 1,555 | 2,045 / 1,555 | 2,412 / 1,555 | 2,416 / 1,555 | 2,412 / 1,400 |

Generation-mix tables (installed MW by technology, by utility) add: LEC 74 MW hydro in every edition; SEC 70 MW in 2014/15 (61 hydro, 9 coal), then 61 MW hydro in 2017/18, 2018/19 and 2019/20. The technology split for every utility is in the `definition` column.

### 4.2 Maximum demand, MW (`sapp_peaks.csv`)

| Member | 2014/15 | 2015/16 | 2016/17 | 2017/18 | 2018/19 | 2019/20 | 2020/21 |
|---|---|---|---|---|---|---|---|
| AGO | 1,599 | 1,599 | 1,599 | 1,869 | 2,209.3 | 2,041 | 2,209 |
| BWA | 610 | 610 | 610 | 610 | 610 | 610 | 587 |
| COD | 1,381 | 1,381 | 1,359 | 1,376 | 1,610 | 1,610 | 1,610 |
| LSO | 150 | 150 | 140 | 150 | 150 | 150 | 150 |
| MWI | 326 | 326 | 323 | 326 | 316.51 | 317 | 351.05 |
| MOZ | 830 | 830 | 1,780 | 1,850 | 1,850 | 1,850 | 1,948 |
| NAM | 629 | 629 | 629 | 647 | 695 | 695 | 695 |
| ZAF | 36,170 | 36,170 | 34,122 | 38,897 | 38,897 | 38,897 | 35,005 |
| SWZ | 221 | 221 | 232 | 232 | 238 | 238 | 226 |
| TZA | 935 | 935 | 1,051.3 | 1,051.3 | 1,116.6 | 1,117 | 1,120.1 |
| ZMB | 1,987 | 1,987 | 2,005 | 2,194 | 2,237 | 2,237 | 2,510 |
| ZWE | 1,671 | 1,671 | 1,521 | 1,615 | 1,724 | 1,724 | 1,724 |

Historic actual peak demand, MW (Annual Report 2021, Table 2):

| Member | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 |
|---|---|---|---|---|---|---|
| AGO | 1,599 | 1,599 | 1,869 | 2,209 | 2,361 | 2,353 |
| BWA | 610 | 610 | 610 | 610 | 578 | 626 |
| COD | 1,381 | 1,359 | 1,376 | 1,610 | 1,603 | 1,806 |
| LSO | 150 | 140 | 150 | 150 | 170 | 167 |
| MWI | 326 | 323 | 373 | 316 | 335 | 340 |
| MOZ | 830 | 1,780 | 1,850 | 1,850 | 1,870 | 1,948 |
| NAM | 629 | 629 | 647 | 695 | 643 | 640 |
| ZAF | 36,170 | 34,122 | 38,897 | 38,897 | 32,955 | 31,470 |
| SWZ | 221 | 232 | 232 | 238 | 245 | 233 |
| TZA | 935 | 1,051 | 1,051 | 1,117 | 1,153 | 1,181 |
| ZMB | 1,953 | 2,134 | 2,195 | 2,237 | 2,146 | 1,977 |
| ZWE | 1,671 | 1,521 | 1,847 | 1,724 | 1,699 | 1,546 |

Other peaks in the CSV: the 2022 report's OSC text (Eskom 31,470 MW in 2020 and 31,952 MW in 2021; Eskom 31,953 MW in July 2021 and 27,288 MW in December 2021; LEC 182 MW in July 2021 and 139 MW in December 2021; Zambia 1,880 MW in June 2020 and 2,192 MW in June 2021).

Monthly and quarterly snapshots for LEC and EEC (MW; available / peak; "R" = recorded after load shedding, "P" = potential without load shedding):

| Period | EEC | LEC |
|---|---|---|
| Jan 2024 | 228.7 / 234.69 R | 166 / 143 R |
| Feb 2024 | 228.7 / 234 R | 166 / 143 R |
| Apr 2024 | 228.7 / 234 R | 166 / 146 R |
| May 2024 | 229 / 234 R | 104 / 176 R |
| Apr-Jun 2024 (quarter) | 71 / 234 R | 104 / 200 R (estimated) |
| Jul 2024 | 229 / 234 R | 104 / 202 R |
| Jul-Sep 2024 (quarter) | 70 / 210 R | 104 / 190 R |
| Oct 2024 | 70 / 210 R | 104 / 190 R |
| Nov 2024 | 70 / 223.6 R | 104 / 150 R |
| Oct-Dec 2024 (quarter) | 70 / 223.6 R | 104 / 190 R |
| Jan 2025 | 70 / 223.6 R | 104 / 141 R (146 in the Q4 report) |
| Feb 2025 | 70 / 223.6 R | 104 / 146 R |
| Apr 2025 | 70 / 223.6 R | 104 / 158.8 R |
| May 2025 | 70 / 229.37 R | 104 / 159 R |
| Apr-Jun 2025 (quarter) | 60 / 216 R | 78 / 172 R |
| Jul 2025 | 60 / 216 R | 78 / 172 R |
| Aug 2025 | 60 (imports 156) / 216 R | 78 (imports 115) / 193 R |
| Jul-Sep 2025 (quarter) | 60, firm imports 200 / 214.5 P | 78, firm imports 130 / 193 P |
| Oct 2025 | 60, 200 / 215 P | 78, 130 / 190 P |
| Nov 2025 | 60, 200 / 212 P | 78, 130 / 160 P |
| Oct-Dec 2025 (quarter) | 60, 200 / 215 P | 78, 130 / 190 P |
| Jan-Mar 2026 (quarter) | 60, 100 / 248 P | 78, 130 / 157 P |

EEC's "available" fell from about 229 MW (July 2024) to 70 MW (July-September 2024 quarter). The earlier figure probably included contracted imports, the later one EEC's own plants (about 60-70 MW). This is my reading; the tables do not say. Load shedding was nil for both utilities in every table.

### 4.3 Net imports / net exports, GWh (`sapp_flows.csv`)

| Member | 2014/15 | 2015/16 | 2016/17 | 2017/18 | 2018/19 | 2019/20 | 2020/21 |
|---|---|---|---|---|---|---|---|
| AGO | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 61.16 / 0 | 61 / 0 | 0 / 0 |
| BWA | 1,207 / 0 | 1,207 / 0 | 1,207 / 0 | 311.86 / 0 | 311.86 / 0 | 312 / 0 | 311.86 / 0 |
| COD | 95 / 0 | 95 / 0 | 778 / 50 | 0 / 0 | 750.4 / 69.8 | 750 / 70 | 0 / 0 |
| LSO | 175 / 2.7 | 175 / 2.7 | 175 / 2.7 | 294.39 / 0.73 | 294.39 / 0.73 | 294 / 1 | 294.39 / 0.73 |
| MWI | 0 / 0 | 0 / 0 | 0 / 0 | 0 / 0 | 40.9 / 1.9 | 41 / 2 | 0 / 0 |
| MOZ | 1,004 / 233 | 1,004 / 233 | 1,004 / 233 | 68.23 / 280.33 | 52 / 457 | 52 / 457 | 68.23 / 280.33 |
| NAM | 1,337 / 37 | 1,337 / 37 | 1,337 / 36 | 1,756.02 / 0 | 3,537 / 114 | 3,537 / 114 | 1,756.02 / 0 |
| ZAF | 542 / 4,909 | 542 / 4,909 | 7,418 / 15,093 | 2.94 / 4,168.78 | 2.94 / 4,168.78 | 3 / 4,169 | 2.94 / 4,168.78 |
| SWZ | 889 / 0 | 889 / 0 | 1,045.98 / 0 | 840.87 / 0 | 926 / 0 | 926 / 0 | 840.87 / 0 |
| TZA | 0 / 0 | 0 / 0 | 102.39 / 0 | 0 / 0 | 121.13 / 0 | 121 / 0 | 0 / 0 |
| ZMB | 165 / 3,441 | 165 / 3,441 | 2,104 / 768 | 360.63 / 7.92 | 16.55 / 1,272.31 | 17 / 1,272 | 656.57 / 1,223.43 |
| ZWE | 979 / 1,231 | 979 / 1,231 | 636 / 961 | 1,177.86 / 355.04 | 828 / 356 | 828 / 356 | 1,177.86 / 355.04 |

Only the 2017/18 table balances. Its member net imports add up to 4,812.80 GWh and its net exports to 4,812.80 GWh (sums computed here). The other years do not balance: 2014/15 6,393 against 9,853.7; 2016/17 15,807.4 against 17,143.7; 2018/19 6,942.3 against 6,440.5 (computed). So 2017/18 looks like one consistent data set, and the other years mix submissions of different dates. Mozambique's HCB sales to Eskom and the Mozal supply through MOTRACO are not visible as such.

Regional traded volumes (all members, GWh): competitive market 508.264 (2014/15, DAM and PDAM), 1,059.54 (2015/16; the chart table on the next page of the same report says 1,059.155), 1,023.056 (2016/17), 2,123.67 (2017/18), 2,054.2 (2018/19), 2,004.4 (2019/20), 1,498.55 (2020/21), 1,438.6 (2021/22). Product split: 2016/17 FPM-M 83.6, FPM-W 110.9, DAM 761.1, IDM 67.4; 2019/20 FPM-M 45.0, FPM-W 131.6, DAM 1,607.8, IDM 220.0. Bilateral contracts: 7,991.6 (2016/17) and 7,390.0 (2019/20).

### 4.4 Average tariffs, USc/kWh (`sapp_tariffs.csv`)

| Member | 2014/15 | 2015/16 | 2019/20 | Feb 2021 |
|---|---|---|---|---|
| AGO | 6 | 3.17 | 3.17 | 2.48 |
| BWA | 7 |  | 7.26 | 9.46 |
| COD | 4.8 |  | 7.50 | 8.37 |
| LSO | 5.9 | 6.4 | 7.3 | 7.39 |
| MWI | 6.8 | 8.0 | 8 | 12.81 |
| MOZ | 7.5 | 6.3 | 10.58 | 10.35 |
| NAM | 8.6 | 13.0 | 11.51 | 16.00 |
| ZAF | 8.7 | 9.73 | 6.6 | 7.15 |
| SWZ | 11.5 | 9.0 | 14.58 | 13.72 |
| TZA | 8.2 | 11.05 | 11 | 10.54 |
| ZMB | 5.7 | 6.0 | 5.2 | 7.40 |
| ZWE | 9.8 | 9.86 | 10 | 9.34 |

2014/15, 2015/16 and February 2021 are read from the data labels printed on bar charts. 2019/20 is a printed table. Angola's 3.17 in 2019/20 equals its 2015/16 value. These are averages over all customers, not the 300 kWh household or an industrial energy rate, and are not 2025 values.

### 4.5 RERA "Electricity Tariffs and Selected Performance Indicators for the SADC Region"

| Edition | Data year | Found | Content |
|---|---|---|---|
| 2009 | 2008-2009 | Listed in Internet Archive (`6d3_RERA-Tariff-Publication-2009.pdf`), not downloaded (out of range) | |
| 2011 | mostly 2009 | Full copy (acismoz.com) | Ch.2 demographic and economic indicators; Ch.3 technical and system indicators; Ch.4 tariffs: generation, transmission and end-user tariffs by country, average domestic, business and industrial tariffs in USc/kWh, subsidies and levies, last tariff increase |
| 2012 and 2013 | 2012, 2013 | Internet Archive capture, truncated at 1 MiB (cover, copyright 2015, foreword only) | Same structure according to the foreword; prepared by ERB Zambia for the RERA Economic Regulation Subcommittee |
| 2014 | 2014 | Internet Archive capture, truncated at 1 MiB (does not open) | |
| 2015 | 2015 | Cited by SADC documents; not found online | |
| 2016 onwards | | Not found. The SADC Energy Monitor 2018 says RERA was "lagging behind in producing the Tariffs Publication" (October 2017) | |

The current RERA website (rerasadc.com, resource library) lists five documents, none of them a tariff publication. So RERA gives no regional cross-check for 2025 tariffs. No tariff values from RERA are in `sapp_tariffs.csv`.

## 5. Comparison with the explorer (Lesotho and Eswatini only)

The country reviews compare their own countries. For Lesotho and Eswatini (explorer: Ember for generation and capacity, UN Comtrade for trade):

| Item | SAPP | Explorer |
|---|---|---|
| LSO capacity | LEC 72-74 MW installed, 70-72 MW operating (2014/15 to 2020/21); generation mix 74 MW hydro | Ember hydro 70 MW (2015-2023), 80 MW (2024); solar 30 MW from 2023 |
| LSO generation | LEC "generation sent out" 486 GWh (2014/15, repeated 2015/16 and 2016/17), 332 GWh (2017/18, repeated to 2020/21) | Ember hydro 520-540 GWh (2015-2018) |
| LSO net imports | 175 GWh (2014/15 to 2016/17), 294.39 GWh (2017/18 to 2020/21) | Ember implied net imports 260-580 GWh (demand minus generation); Comtrade imports 633.7 GWh (2017), 513.7 (2018), 134.9 (2019), 470.9 (2020) |
| SWZ capacity | SEC/EEC 61-71 MW installed, 55-70 MW operating (utility only) | Ember 180-210 MW (hydro 60, bioenergy 110, oil 10, solar up to 30): Ember includes the sugar mills |
| SWZ generation | SEC/EEC sent out 288.1 GWh (2014/15), 118.9 (2016/17), 197 (2017/18), 266 (2018/19, 2019/20) | Ember 360-660 GWh including bioenergy about 200 GWh |
| SWZ net imports | 889 GWh (2014/15), 1,045.98 (2016/17), 840.87 (2017/18), 926 (2018/19 and 2019/20) | Ember implied 900-1,080 GWh; Comtrade 1,240.5 (2019), 1,449.7 (2020), 2,128.3 (2021), 367.9 (2022), 761.8 (2023) |

SAPP's net imports for both countries are close to Ember's implied net imports and far from several Comtrade years. SAPP's LEC generation is well below Ember. The SAPP rows are utility submissions on a financial-year basis and often stale, so they are a cross-check, not a series to publish.

## 6. Open doubts

1. **Stale rows.** The 2015/16 table copies 2014/15. The 2019/20 file repeats most 2018/19 energy figures. The 2020/21 table repeats 2017/18 energy figures for nine members. Only the values that change between editions can be trusted as new submissions.
2. **"Net" or "operating" capacity.** Not defined. For some members it falls far below installed (Botswana 322 MW of 892 in 2020/21) and for others equals installed.
3. **Historic peak table year basis.** Not stated. Its 2014-2018 values coincide with the financial-year statistics, but the 2022 report treats 2020 and 2021 as calendar years. Zambia's 2020 value (1,977 MW) differs from the 2022 report text (1,880 MW in June 2020).
4. **Net imports and wheeling.** Not explained. Totals balance across members only in 2017/18. Mozambique's net exports (233 to 457 GWh) look far too small to include HCB's sales to Eskom; the Mozambique review should check how EDM/HCB/MOTRACO reported them.
5. **2017/18 generation-mix totals** equal the 2016/17 installed capacity for most utilities, not the 2017/18 general table.
6. **Monthly snapshots** are often carried forward unchanged (EEC 223.6 MW for six reports in a row; DR Congo 1,976 MW for two years). The switch from "recorded after load shedding" to "potential without load shedding" in October 2025 breaks the series.
7. **2015/16 competitive volume.** The 2017 report gives 1,059,540 MWh in the text and 1,059,154.8 MWh in the chart table.

## 7. Sources tried without result

- SAPP annual reports for the years to March 2023, 2024 and 2025: not listed on https://www.sapp.co.zw/annual-reports; guessed file names (`SAPP%20Annual%20Report%202023.pdf`, `...2024.pdf`, `...2025.pdf`, `SAPP%20ANNUAL%20REPORT%202023.pdf`, `Annual%20Report%202023.pdf`, `SAPP%20Annual%20Report%202022-23.pdf`) return 404. Web search found no copy elsewhere.
- SAPP statistics files for 2016/17, 2018/19, 2020/21 onwards: not on https://www.sapp.co.zw/sapp-statistics (the 2016/17 and 2018/19 tables exist only inside the annual reports).
- Any SAPP table of energy exchanged between members or utilities (from/to): not found in annual reports 2015-2022, statistics files, quarterly reports 2024-2026, monthly reports or market performance reports. The interconnectors page lists lines, not flows.
- The "SAPP Pool Plan", "Transfer Limits" and "Interconnectors" pages: no trade or demand data by member (not used).
- The undated "Demand and Supply" page (https://www.sapp.co.zw/demand-and-supply, saved) reproduces the 2017/18 figures with small changes (NamPower 614 / 389 / 695). Not used as a separate source.
- RERA tariff publications 2015 to 2025: not on rerasadc.com (resource library, publications category); live URLs of the 2012-2013 and 2014 editions return 404; Internet Archive captures are truncated. Web searches found only the 2011 and 2012-2013 editions.
- RERA 2009 and 2011 archive files (`6d3_RERA-Tariff-Publication-2009.pdf`, `337_RERA-Tariff-Publication-2011.pdf`): listed in the Internet Archive; not downloaded because they predate 2015.
- OCR was not available on this machine. The two image-only annual reports (2016, 2019) were read from page images.
