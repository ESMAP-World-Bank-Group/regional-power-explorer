# Nepal: official electricity statistics 2015-2025

**Second check (20 December 2026), corrections to the text below:**

- IPP solar capacity is listed from 2021-22 (the text below says it is not listed).
- The 6 MW of bagasse capacity is two 3 MW sugar mills.



## 1. Fiscal year, not calendar year

Nepal Electricity Authority (NEA) publishes energy only by Nepali fiscal year (FY).

- The FY runs from Shrawan 1 to the last day of Ashadh, about 16-17 July to 15-16 July.
- NEA labels its 10-year tables by the year in which the FY ends. In NEA tables "2025" is FY 2024/25, that is mid-July 2024 to mid-July 2025.
- In the CSVs, FY periods are written `2024-25` with basis `FY`.

**Monthly data exist but cannot be summed to calendar years.**

- NEA's monthly data (Load Dispatch Centre energy and capacity balances) are by Nepali month. Each Nepali month runs from about the middle of one Gregorian month to the middle of the next. For example, Poush is mid-December to mid-January.
- These months are in the CSVs with basis `BS-month`, labelled for example `2082-04 Shrawan 2082 BS`. BS month numbers are: Baishakh 01, Jestha 02, Ashadh 03, Shrawan 04, Bhadra 05, Ashwin 06, Kartik 07, Mangsir 08, Poush 09, Magh 10, Falgun 11, Chaitra 12.
- The LDC daily operation reports would allow a January-December sum, but they sit on nea.org.np, which blocks automated access, and the Internet Archive holds none of them. No other national publisher gives calendar-year electricity data.
- **No calendar-year energy figure for Nepal is reported here, and no FY value is relabelled as a calendar year.**

**Two calendar-year items are available.**

- **Calendar-year peaks.** For 2016, 2017, 2019, 2023, 2024 and 2025 the calendar-year national peak follows exactly from published annual and monthly peaks (section 6).
- **India's calendar-year 2025 mirror.** The Grid-India daily reports give the net India-Nepal exchange by Gregorian day for 2025 (section 8).

**How Ember labels Nepal's years.** Ember's year t matches NEA's FY t/(t+1), the fiscal year that starts in July of year t (section 7). If the explorer must place NEA FY values on a calendar axis, it has two options:

- label FY 2024/25 as 2025, NEA's own convention;
- label it as 2024, Ember's apparent convention.

Either way, FY and CY values must not be mixed in one series.

## 2. Access problems

- **NEA website.** nea.org.np (including cms. and the directorate subdomains) answers automated requests with an F5 bot challenge and a "Security Access Restricted" page. All NEA annual reports were therefore taken from Internet Archive copies, cited with their capture time.
  - FY 2024/25: the full annual report could not be obtained. Its nepalindata.com copy refused connections from this laptop and from the WebFetch service. FY 2024/25 values come from the 10-year tables of the FY 2025/26 report. Monthly data, peaks and their dates come from the NEA Transmission Directorate year book FY 2024/25, which was downloadable from the NEA website development server (neasite.dryicesolutions.net).
  - FY 2015/16: no copy of the annual report was found. Its values come from the 10-year table in the FY 2021/22 report and from the previous-year column of the FY 2016/17 report.
- **NRB.** Nepal Rastra Bank (www.nrb.org.np and its forex API) closes the connection. See `NPL_fx_tax.md`.
- **IRD.** The Inland Revenue Department PDFs at ird.gov.np/public/pdf/ return 404. An Internet Archive copy was used.

## 3. Sources

**NEA annual reports, "A Year in Review" (Internet Archive copies).** Saved in `raw/NPL/NEA/` under the original file names.

| FY | Original URL | Capture | Used for |
|---|---|---|---|
| 2025/26 (Aug 2026, provisional) | https://nea.org.np/uploads/shares/td_tender/A%20Year%20In%20Review%20Annual%20Report%202025_2026_compressed.pdf | 20260905004101 | 10-year tables FY 2016/17-2025/26 (printed pp.158-163, PDF pp.168-173); monthly capacity and energy balance (p.165-166, PDF 175-176); power plant capacity (p.175, PDF 185); tariffs (pp.169-171, PDF 179-181); LDC highlights (PDF p.54); MD report (PDF p.13); Finance Directorate (p.139, PDF 149) |
| 2023/24 (Aug 2024) | https://www.nea.org.np/admin/assets/uploads/annual_publications/NEA_annual_report_2081.pdf | 20240909043858 | LDC highlights (PDF p.68); load curves (PDF p.187); monthly capacity and energy balance (PDF pp.188-189); capacity (PDF p.199); tariffs (PDF pp.192-198) |
| 2022/23 (Aug 2023) | https://www.nea.org.np/admin/assets/uploads/annual_publications/NEA_Annual_Report_2023.pdf | 20230923020130 | LDC highlights (PDF p.54); Finance highlights (PDF p.131); monthly capacity balance (PDF p.150); capacity (PDF p.162) |
| 2021/22 (Aug 2022) | https://www.nea.org.np/admin/assets/uploads/annual_publications/Annual_Report_2021-22.pdf | 20221020192242 | 10-year tables FY 2012/13-2021/22 (PDF pp.181-185), used for FY 2014/15 and 2015/16; LDC highlights (PDF p.63); load curves (PDF p.186); monthly capacity balance (PDF p.187); capacity (PDF p.199) |
| 2020/21 (Aug 2021) | https://www.nea.org.np/admin/assets/uploads/annual_publications/Annual_report_2020.pdf | 20210915140416 | Finance highlights incl. thermal (PDF p.219); LDC highlights (PDF p.70); load curve (PDF p.236); monthly balance (PDF p.237); capacity (PDF p.248) |
| 2019/20 (Aug 2020) | https://www.nea.org.np/admin/assets/uploads/annual_publications/Annual_book_2077.pdf | 20200901080426 | LDC highlights (PDF p.71); load curve (PDF p.229); monthly capacity balance (PDF p.230); capacity (PDF p.241) |
| 2018/19 (Aug 2019) | https://nea.org.np/admin/assets/uploads/annual_publications/annual_report_2076.pdf | 20200131094844 | Finance highlights incl. thermal (PDF p.181); LDC highlights (PDF p.65); load curve (printed p.195); capacity (PDF p.206) |
| 2017/18 (Aug 2018) | http://nea.org.np/admin/assets/uploads/supportive_docs/90599295.pdf | 20180831210614 | Finance highlights (PDF p.163); peak-day load curve (PDF p.175); capacity (PDF p.180); end of load shedding on 14 May 2018 (PDF p.9) |
| 2016/17 (Aug 2017) | http://nea.org.np:80/admin/assets/uploads/supportive_docs/87757284.pdf | 20170829040949 | Finance highlights, FY 2016/17 and 2015/16 columns (PDF p.144); peak-day load curve (PDF p.156); capacity (PDF p.161) |
| 2014/15 (Aug 2015) | http://www.nea.org.np/admin/assets/uploads/supportive_docs/year-review-2014-15.pdf | 20180831061218 | Finance highlights, thermal and peak (PDF p.95); capacity (PDF p.111) |

Internet Archive URLs have the form `https://web.archive.org/web/<capture>/<original URL>`.

**Other NEA documents**

- NEA Transmission Directorate, "A Year Book, Fiscal Year 2024/2025 (2081/2082)", https://neasite.dryicesolutions.net/uploads/shares/annual_report/Transmission_Directorate_2082.pdf, saved as `NEA/Transmission_Directorate_2082.pdf`. Used for:
  - LDC highlights with the FY 2024/25 peaks and their dates (PDF p.44);
  - the figure list with the AD dates (PDF p.77);
  - the monthly capacity balance (PDF p.79) and energy balance (PDF p.80);
  - the 40 MW export to Bangladesh from 15 June 2025 (PDF p.6).
- NEA consumer tariff sheet, `Consumer_Tarrif_data.pdf`, Internet Archive capture 20260508143251 of https://nea.org.np/uploads/shares/Tarrif_rates/Consumer_Tarrif_data.pdf. It is in Nepali and has the same values as the ERC order.

**Regulator, tax, exchange rate and India**

- **ERC tariff order.** Electricity Regulatory Commission (ERC), NEA consumer tariff order 2078, https://www.erc.gov.np/erc-notice-file/Notices-202602151535381532.pdf (112 pages, in Nepali), saved as `ERC/Notices-202602151535381532.pdf`.
  - The order is listed first on https://www.erc.gov.np/charge-order (page saved as `ERC/ERC_charge-order_page_2026-12-20.html`).
  - The tariff schedule is on pp.74-79.
- **VAT and exchange rate.** See `NPL_fx_tax.md`: IRD and Law Commission VAT Act copies, press reports on the 2026 VAT change, the World Bank WDI exchange rate, and NRB Macroeconomic Indicators.
- **India mirror.**
  - CERC net cross-border flows by Indian FY, as already stored in the repo (`data-source/raw/IND/cerc_cross_border_net_fy.csv`, `public/data/trade/IND.json`).

## 4. Definitions

**Two NEA sources disagree, and the CSVs use the Finance one for annual series.**

- **Finance Directorate (annual statistics).** "Total Energy Available" is NEA own generation plus energy purchased from NEA subsidiaries, from IPPs and from India. These are purchased (billed) quantities.
  - "Export Sales" and "Total Internal Sales" come from the sales table.
  - "Net system loss %" is losses as a share of total available energy.
  - The annual series (FY rows in `NPL_generation.csv`, `NPL_balance.csv` and `NPL_trade.csv`) use this source, in the latest edition that covers each year.
- **Load Dispatch Centre (LDC).** These are SCADA metered values by Nepali month: IPP, NEA subsidiary, NEA run-of-river and peaking run-of-river, NEA storage, NEA solar, thermal, import, export and "interruption".
  - "Interruption" is an estimate of load not served.
  - National demand = supply + interruption - export. System demand = national demand + export.
  - LDC values are given with basis `BS-month`, and as `FY-LDC` for the printed annual totals.
  - They differ from the Finance figures. For FY 2025/26, LDC IPP is 11,170 GWh against Finance 10,825; imports 1,155 against 1,171; exports 3,938 against 3,965.

**Generation by fuel**

- NEA does not split its purchases from IPPs by technology. The IPP row therefore includes the IPP solar plants (130 MW at mid-July 2026) and one 6 MW bagasse plant.
- NEA's own solar output is reported only by the LDC: 34 GWh in FY 2024/25 and 33 GWh in FY 2025/26.
- NEA thermal output: 1.24 GWh in FY 2014/15, 0.05 to 0.28 GWh in FY 2015/16 to 2020/21, and 0 from FY 2023/24. FY 2021/22 and 2022/23 are not in the CSV.
- **Nepal's generation is therefore almost entirely hydro.** An exact hydro-only total cannot be computed because IPP solar output is not published.
- No wind generation appears in any NEA table.

**Balance.**

- Generation = NEA own + subsidiaries + IPPs. Imports = purchases from India. Exports = export sales.
- Consumption = total internal sales, which excludes NEA's own use.
- Losses = generation + imports - exports - consumption. This is computed here, includes NEA self-consumption, and is slightly above NEA's published net system loss. The published % is quoted in each source cell.

**Peak.**

- **National peak** is the domestic load served plus interruptions, excluding exports.
- **System peak** includes exports. NEA has published it separately since FY 2021/22.
- **Load-shedding years.** Up to FY 2017/18, the peak-day load curves (FY 2016/17 PDF p.156, FY 2017/18 PDF p.175) show a "LOAD SHEDDING" band inside the peak. Those peaks include load that was shed, so they are not comparable with later years. Load shedding ended on 14 May 2018.
- For FY 2014/15 and 2015/16 the definition is not stated.

**Capacity.** Capacity is installed capacity at the end of the FY (mid-July), from the "Electricity Generation Power Plants and Projects" table. It is converted from kW to MW.

## 5. Key series (GWh, NEA FY; FY 2025/26 provisional)

| FY | NEA own | NEA subsidiaries | IPPs | Domestic generation | Imports (India) | Exports | Internal sales | Losses (computed) | Net system loss % (NEA) |
|---|---|---|---|---|---|---|---|---|---|
| 2014-15 | 2,368 | 147 | 1,122 | 3,637 | 1,370 | 3 | 3,741 | 1,263 | 24.44 |
| 2015-16 | 2,133 | 154 | 1,012 | 3,299 | 1,778 | 3 | 3,716 | 1,358 | 25.78 |
| 2016-17 | 2,305 | 155 | 1,623 | 4,083 | 2,175 | 3 | 4,774 | 1,481 | 22.90 |
| 2017-18 | 2,308 | 149 | 2,019 | 4,476 | 2,582 | 3 | 5,557 | 1,498 | 20.45 |
| 2018-19 | 2,548 | 157 | 2,033 | 4,738 | 2,813 | 35 | 6,303 | 1,213 | 15.32 |
| 2019-20 | 3,021 | 155 | 2,836 | 6,012 | 1,729 | 107 | 6,418 | 1,216 | 15.27 |
| 2020-21 | 2,804 | 148 | 3,093 | 6,045 | 2,806 | 38 | 7,275 | 1,538 | 17.18 |
| 2021-22 | 3,259 | 1,976 | 4,286 | 9,521 | 1,543 | 494 | 8,842 | 1,728 | 15.38 |
| 2022-23 | 2,930 | 2,488 | 5,118 | 10,536 | 1,833 | 1,346 | 9,347 | 1,676 | 13.46 |
| 2023-24 | 2,911 | 2,597 | 6,564 | 12,072 | 1,895 | 1,946 | 10,219 | 1,802 | 12.73 |
| 2024-25 | 2,953 | 2,400 | 8,606 | 13,959 | 1,681 | 2,380 | 11,319 | 1,941 | 12.26 |
| 2025-26 | 2,803 | 3,826 | 10,825 | 17,454 | 1,171 | 3,965 | 12,367 | 2,293 | 12.16 |

Notes on the table:

- **Upper Tamakoshi.** The jump in "NEA subsidiaries" from FY 2021/22 is the 456 MW Upper Tamakoshi plant. Before FY 2021/22, subsidiary capacity was listed with the IPPs.
- **Net exporter.** Nepal has been a net exporter by NEA FY since FY 2023/24: -51, -699 and -2,794 GWh net imports.
- **Exports by partner.** All exports are to or through India.
  - FY 2025/26: 3,817 GWh to India and 148 GWh to Bangladesh (Finance Directorate, PDF p.149).
  - FY 2024/25: Bangladesh is not split out. The 40 MW supply to Bangladesh started on 15 June 2025.
- **Domestic supply.** Generation + imports - exports, the explorer's "demand", is 13,260 GWh in FY 2024/25 and 14,660 GWh in FY 2025/26. The LDC national energy demand, which includes interruptions, is 14,067 GWh (FY 2024/25 table; the highlights say 14,115) and 15,140 GWh.

**Capacity (MW, end of FY)**

| End of FY | Hydro | Thermal (NEA) | Solar NEA | Solar IPP | Bagasse | Total |
|---|---|---|---|---|---|---|
| 2014-15 | 733.6 | 53.4 | 0.1 | not listed | | 787.1 |
| 2016-17 | 919.0 | 53.4 | 0.1 | not listed | | 972.5 |
| 2017-18 | 1,020.6 | 53.4 | 0.1 | not listed | | 1,074.1 |
| 2018-19 | 1,128.7 | 53.4 | 0.1 | not listed | | 1,182.2 |
| 2019-20 | 1,278.1 | 53.4 | 1.35 | not listed | | 1,332.9 |
| 2020-21 | 1,396.6 | 53.4 | 1.35 | not listed | | 1,451.3 |
| 2021-22 | 2,081.8 | 53.4 | 21.6 | 33.1 | | 2,189.9 |
| 2022-23 | 2,538.3 | 53.4 | 25.0 | 61.9 | 6.0 | 2,684.6 |
| 2023-24 | 2,990.8 | 53.4 | 25.0 | 81.9 | 6.0 | 3,157.2 |
| 2025-26 | 3,905.9 | 53.4 | 25.0 | 129.9 | 6.0 | 4,120.3 |

Notes on capacity:

- The hydro split (NEA, NEA subsidiaries, IPPs) is in `NPL_capacity.csv`.
- **Thermal plants are idle.** The two thermal plants (Duhabi multifuel 39 MW, Hetauda diesel 14.41 MW) are marked "not in normal operation" in FY 2025/26.
- **Missing years.** End of FY 2015/16 (no report found) and end of FY 2024/25 (full report not obtainable) are missing.

## 6. Peaks

| Period | National peak MW | When | System peak (incl. export) MW | When |
|---|---|---|---|---|
| FY 2014-15 | 1,291.10 (load-shedding period) | not given | | |
| FY 2015-16 | 1,385.30 (load-shedding period) | not given | | |
| FY 2016-17 | 1,444.06 (includes shed load) | 30 Oct 2016 18:20 | | |
| FY 2017-18 | 1,508.16 (includes shed load) | 19 Oct 2017 18:35 | | |
| FY 2018-19 | 1,320.28 | 30 Jun 2019 19:55 | | |
| FY 2019-20 | 1,407.94 | 9 Sep 2019 19:05 | | |
| FY 2020-21 | 1,481.85 | 26 Apr 2021 19:15 | | |
| FY 2021-22 | 1,747.53 | 12 Jul 2022 19:50 | 1,963.98 | 6 Jul 2022 19:50 |
| FY 2022-23 | 1,986.39 (LDC) or 1,870.46 (Finance) | 1 Jun 2023 | 2,171.15 | 11 Jul 2023 |
| FY 2023-24 | 2,212 | 29 May 2024 | 2,467 | 15 Jul 2024 |
| FY 2024-25 | 2,409 | 10 Jun 2025 | 2,901 | 1 Jul 2025 |
| FY 2025-26 | 2,479 | 28 Jun 2026 | 3,226 | 6 Jul 2026 |

**Calendar-year national peaks** (`NPL_peak.csv`, basis `CY`) follow exactly from the published values, without any estimate.

| Year | National peak MW | When | Includes shed load |
|---|---|---|---|
| 2016 | 1,444.06 | 30 Oct 2016 | yes |
| 2017 | 1,508.16 | 19 Oct 2017 | yes |
| 2019 | 1,407.94 | 9 Sep 2019 | no |
| 2023 | 1,986.39 | 1 Jun 2023 | no |
| 2024 | 2,337 | Ashwin 2081 (mid-Sep to mid-Oct 2024), day not published | no |
| 2025 | 2,418 | Ashwin 2082 (mid-Sep to mid-Oct 2025), day not published | no |

**Method.** The annual peak of the FY that ends in July bounds January to July. The monthly national peaks of Shrawan to Mangsir, which lie wholly within July to mid-December, cover the second half.

**Years left empty.**

- 2020, 2021 and 2022 are left empty. In each, the deciding value is either the Poush peak or a monthly peak whose month straddles two calendar years. Poush runs mid-December to mid-January and its peak day is not published.
  - 2020: 1,432.99 (Shrawan 2077) or 1,466.33 (Poush 2077).
  - 2021: 1,614.85 (Ashwin 2078) or 1,702.25 (Poush 2078).
  - 2022: 1,814.65 (Bhadra 2079) or 1,839.99 (Poush 2079).
- 2015 and 2018 lack the monthly data needed.

**System peak in calendar years.** The monthly "system peak" rows in the capacity balances are the national peak plus exports at that hour, not the monthly maximum of system demand. For example, Ashadh 2083 shows 3,130 MW while the annual system peak that month was 3,226 MW. Calendar-year system peaks therefore cannot be derived the same way.

## 7. Comparison with Ember (public/data/supply/NPL.json)

**Ember's year t is NEA's fiscal year t/(t+1).** Ember's calendar year t tracks NEA's FY t/(t+1), the fiscal year that starts in July of year t:

- Ember hydro equals NEA total domestic generation of that FY within 0.1% to 4%. For example, Ember 2021 hydro is 9,530 against FY 2021/22 9,521, and Ember 2022 is 10,590 against FY 2022/23 10,536.
- Ember net imports equal NEA FY net imports: 1,050 for Ember 2021 against 1,049 for FY 2021/22; 490 against 487; -50 against -51.


| CY | Ember generation | Ember demand | NEA FY t/(t+1) generation | NEA FY t/(t+1) generation + imports - exports | Ratio, generation | Ratio, demand |
|---|---|---|---|---|---|---|
| 2015 | 3,456 | 5,226 | 3,299 | 5,074 | 1.048 | 1.030 |
| 2016 | 4,177 | 6,347 | 4,083 | 6,255 | 1.023 | 1.015 |
| 2017 | 4,543 | 7,123 | 4,476 | 7,055 | 1.015 | 1.010 |
| 2018 | 4,831 | 7,611 | 4,738 | 7,516 | 1.020 | 1.013 |
| 2019 | 6,141 | 7,761 | 6,012 | 7,634 | 1.021 | 1.017 |
| 2020 | 6,295 | 9,065 | 6,045 | 8,813 | 1.041 | 1.029 |
| 2021 | 9,862 | 10,912 | 9,521 | 10,570 | 1.036 | 1.032 |
| 2022 | 10,922 | 11,412 | 10,536 | 11,023 | 1.037 | 1.035 |
| 2023 | 10,922 | 10,872 | 12,072 | 12,021 | 0.905 | 0.904 |
| 2024 | 11,333 | 11,233 | 13,959 | 13,260 | 0.812 | 0.847 |

Problems in Ember:

- **Half a year early.** Ember's values describe mid-July t to mid-July t+1, not January to December.
- **Extra solar and wind.** Ember adds solar (16 to 323 GWh) and wind (10 GWh every year) on top of a hydro figure that already equals NEA's total. Ember solar is flat at 322-323 GWh for 2021-2024. NEA reports no wind, and 323 GWh of solar is not consistent with about 55-107 MW of solar capacity in those years. This is why Ember runs 1.5% to 5% above NEA.
- **2023 is a copy of 2022.** Ember 2023 generation repeats 2022 exactly (hydro 10,590 both years).
- **2024 is too low.** Ember 2024 (11,333) is 19% below the matching FY 2024/25 (13,959), and also below FY 2023/24 (12,072).
- **Demand understated.** As a result, Ember demand for 2023-2024 is 10-15% too low against NEA's domestic supply.
- **Capacity.**
  - Ember "Oil & Other Fossil 50 MW" matches NEA's 53.41 MW of idle thermal plant.
  - Ember "Bioenergy 10 MW" has no NEA match; NEA lists one 6 MW bagasse plant from FY 2022/23.
  - Ember hydro 2024 (3,290 MW) lies between NEA's 2,990.8 (mid-July 2024) and 3,905.9 (mid-July 2026).
  - Ember solar 2024 (170 MW) is above NEA's 106.9 MW at mid-July 2024.

## 8. India mirror (`NPL_trade_mirror_IND.csv`)

**CERC, by Indian FY.** CERC's India-Nepal net flow is by Indian FY (April-March) and is net only. NEA's FY runs mid-July to mid-July, so the comparison is indicative.

| Year | NEA imports | NEA exports | NEA net import | CERC India net export to Nepal |
|---|---|---|---|---|
| 2014-15 | 1,370 | 3 | 1,367 | 997.2 |
| 2015-16 | 1,778 | 3 | 1,775 | 1,469.6 |
| 2016-17 | 2,175 | 3 | 2,172 | 2,021.2 |
| 2017-18 | 2,582 | 3 | 2,579 | 2,389.0 |
| 2018-19 | 2,813 | 35 | 2,778 | 2,798.8 |
| 2019-20 | 1,729 | 107 | 1,622 | 2,373.1 |
| 2020-21 | 2,806 | 38 | 2,768 | 1,865.0 |
| 2021-22 | 1,543 | 494 | 1,049 | 1,921.1 |
| 2022-23 | 1,833 | 1,346 | 487 | 158.1 |
| 2023-24 | 1,895 | 1,946 | -51 | 154.1 |
| 2024-25 | 1,681 | 2,380 | -699 | -497.3 |

- **Same direction, different levels.** The direction and turning point match: India is a net exporter to Nepal until 2022-23, and Nepal is a net exporter from 2023-24 (NEA) or 2024-25 (CERC).
- **Larger gaps in 2014-15 to 2015-16 and 2019-20 to 2022-23.** These come from the 3.5-month offset between the two fiscal years. Imports are concentrated in the dry season (Poush to Baishakh) and exports in the monsoon. CERC coverage of treaty and radial-line flows may also be incomplete.
- **The repo's IND.json shows only net flows** for Nepal, so gross exports from India to Nepal cannot be compared.

**Grid-India, calendar 2025.** Summing the Grid-India daily PSP reports ("Transnational Exchanges", column Nepal, actual MU; 364 of 365 days, 10 Nov 2025 missing) gives:

- **Calendar-year 2025 net: Nepal exported 1,782.29 GWh** to India and beyond.
- **January to May:** Nepal was a net importer (245, 328, 358, 349 and 194 GWh).
- **June to December:** Nepal was a net exporter (226, 484, 551, 632, 742, 505 and 116 GWh).

These monthly values agree in size with NEA's LDC monthly imports and exports for the overlapping Nepali months. For example, LDC imports in Falgun and Chaitra 2081 (mid-Feb to mid-Apr 2025) were 357 and 362 GWh. The Indian-side figure includes Nepal's exports to Bangladesh from 15 June 2025, which flow through the Nepal-India border.

## 9. Tariffs 2025 (`NPL_tariffs.csv`)

**The 2021 ERC order applied throughout 2025.**

- The order is ERC's NEA consumer tariff order, decided at the Commission's 140th meeting on 2078/07/08 BS (25 October 2021), petition CT-2/2078/079. It applies to consumption from Mangsir 2078 (mid-November 2021) and to billing from Poush 2078.
- It applied unchanged through 2025. NEA's tariff tables in the FY 2023/24 annual report (Annex-1) and the FY 2025/26 annual report (Appendix 4) carry identical values. The ERC web page still lists this order as the current NEA tariff order.

**Residential, single phase.**

| Block (kWh/month) | 5 A: minimum charge (NPR/month) | 5 A: energy (NPR/kWh) | 15 A: minimum charge (NPR/month) | 15 A: energy (NPR/kWh) |
|---|---|---|---|---|
| 0-20 | 30 | 0 | 50 | 4.00 |
| 21-30 | 50 | 6.50 | 75 | 6.50 |
| 31-50 | 50 | 8.00 | 75 | 8.00 |
| 51-100 | 75 | 9.50 | 100 | 9.50 |
| 101-250 | 100 | 9.50 | 125 | 9.50 |
| above 250 | 150 | 11.00 | 175 | 11.00 |

- 5 A consumers using more than 20 kWh pay 3.00 NPR/kWh for units 1-20.
- Billing is incremental by block.

**Industrial, flat (non-ToD) tariff.**

| Supply | Demand charge (NPR/kVA/month) | Energy (NPR/kWh) |
|---|---|---|
| Low voltage, small industry | 110 | 9.60 |
| 11 kV | 255 | 8.60 |
| 33 kV | 255 | 8.40 |
| 66 kV | 240 | 8.30 |
| 132 kV | 230 | 8.20 |

**Industrial, time-of-day (ToD) tariff.**

- 132 kV, Baishakh to Mangsir: peak (17-23 h) 10.00, off-peak (23-05 h) 4.65, other 8.20 NPR/kWh.
- 132 kV, Paush to Chaitra: peak 10.00, other 8.20 NPR/kWh.
- 33 kV and 11 kV ToD rates are in the CSV.

**No VAT in 2025** (see `NPL_fx_tax.md`). In US dollars at 139.12 NPR/USD, the 15 A block of 101-250 kWh is 9.50 NPR = 0.068 USD/kWh before minimum charges. This conversion is for orientation only, and the CSV keeps NPR.

## 10. Conflicts and open doubts

1. **FY 2022/23 peak.**
   - The LDC gives a national peak of 1,986.39 MW (1 Jun 2023) and a system peak of 2,171.15 MW (11 Jul 2023), with matching monthly rows.
   - The Finance Directorate gives 1,870.46 MW.
   - The FY 2025/26 10-year table shows 1,870 as national and 1,986 as system peak for 2023, which looks like a shifted column.
   - The CSV recommends the LDC values and keeps the Finance value as a separate row.
2. **LDC against Finance.** LDC IPP energy is 3-5% above Finance "purchase from IPPs" in FY 2023/24 to 2025/26. Imports and exports differ by up to 2%. The two are different measurement points (SCADA against billed purchases). Finance values are used for annual series.
3. **The FY 2023/24 LDC energy balance does not add up.** Its components sum to 14,592 GWh against a printed system demand of 14,624 GWh. The gaps are in Poush, Magh, Falgun, Chaitra and Jestha. A solar row is probably missing. The values are reported as printed.
4. **The FY 2025/26 monthly system peak in Ashadh is not the maximum.** The table shows 3,130 MW while the annual system peak on Ashadh 22 was 3,226 MW, because the monthly "system" row is measured at the national-peak hour. All FY 2025/26 values are provisional.
5. **Revisions between editions.**
   - FY 2018/19 exports: 35 GWh (latest table), 34.74 (FY 2018/19 highlights), 42.50 (FY 2018/19 LDC).
   - FY 2020/21 exports: 38 (latest), 44 (FY 2020/21 report).
   - FY 2014/15 NEA own generation: 2,368 (FY 2021/22 table) against 2,366.88 (hydro 2,365.64 plus thermal 1.24 in the FY 2014/15 report).
   - Latest editions are used.
6. **Consumption in FY 2025/26 is published three ways.** Total internal sales 12,367; "domestic consumption including NEA own use" 12,376 (MD report); "utilized in Nepal" 12,394 (Finance Directorate). The CSV uses 12,367.
7. **15 A billing method.** The 15 A billing-method text in the NEA reports mentions "Rs. 10.00 per unit for 151 units to 250 units". This contradicts both the tariff table and NEA's own worked example (9.50). The ERC table value (9.50) is used.
8. **Peaks before FY 2018/19 include shed load.** They should not be shown on the same line as later peaks without a note.
9. **Exports to Bangladesh in FY 2024/25 are not reported separately.**

## 11. Missing

- Calendar-year generation, demand and trade. Only the Grid-India 2025 net-flow mirror is available.
- Hydro-only generation. IPP solar output is not published separately.
- Thermal output for FY 2021/22 and 2022/23.
- Capacity at the end of FY 2015/16 and FY 2024/25.
- Peak dates for FY 2014/15 and 2015/16.
- Calendar-year peaks for 2015, 2018, 2020, 2021 and 2022.
- Monthly LDC energy data before FY 2023/24. Only FY 2023/24 to 2025/26 were transcribed. Earlier reports have similar tables if needed.
- The full FY 2024/25 NEA annual report, and an NRB calendar-year exchange rate (sources blocked).

## 12. Files


- `NPL_generation.csv`
- `NPL_balance.csv`
- `NPL_trade.csv`
- `NPL_trade_mirror_IND.csv`
- `NPL_capacity.csv`
- `NPL_peak.csv`
- `NPL_tariffs.csv`
- `NPL_fx_tax.md`
- `NEPAL.md`
