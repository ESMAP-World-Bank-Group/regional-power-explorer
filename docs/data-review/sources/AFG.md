# Afghanistan (AFG): official electricity statistics, 2015-2025

**Second check (20 December 2026), corrections to the text below:**

- NSIA's 1401 edition restates 2021 generation at 1,061.18 GWh (basis not stated); the explorer keeps the fiscal-year 1,298.42.


Lot 3, Regional Power Explorer data review. All sources accessed 2026-12-20. Units: GWh = million kWh, MW = 1,000 kW.

## 1. Year basis (read this first)

The official series changes basis in 2021. No series in the CSVs mixes two bases.

| Basis code | Meaning | Periods | Gregorian span |
|---|---|---|---|
| `FY` | Afghan government fiscal year 1392-1400: 1 Jadi to 30 Qaws | 1394-1400 | about 22 Dec of the previous year to 21 Dec. FY1394 = Dec 2014 to Dec 2015; FY1400 = Dec 2020 to Dec 2021 |
| `SY` | Solar year (Hamal to Hoot), used again from 1401 | 1401-1403 | 1401 = 21 Mar 2022 to 20 Mar 2023; 1402 = 21 Mar 2023 to 19 Mar 2024; 1403 = 20 Mar 2024 to 20 Mar 2025 |
| `unstated` | The 1401 edition restates 1400 with a much lower value and does not say whether 1400 is now a fiscal or solar year | 1400 restated | unknown |
| `CY` | Calendar year (mirror data from exporters only) | 2017-2023 | Jan to Dec |

Evidence:
- NSIA defines its fiscal year as ending on 21 December and equates it with the calendar year: "the fiscal year 1395 (The calendar year 2016) ... changed from the Solar Year (End of Solar year 20 March) to the fiscal year (End of fiscal year 21 December) which is consistent with the International Calendar Year" (Statistical Yearbook 2019, national accounts introduction, PDF p.153, printed p.147).
- The Dari yearbook 1397 titles the electricity tables "سال مالی 1397" (fiscal year 1397), Table 9-4, PDF p.176 (printed p.160). From 2018-19 on, the English editions label the same columns 2016, 2017, 2018 (single calendar years). The older CSO editions labelled them 2015-16, 2016-17, which looks like a solar year but is the same data.
- Month order inside the editions: the 1400 edition lists months starting with January/Jadi (Table 10-6, PDF p.258); the 1401 and 1403 editions start with Hamal (Table 10-6, PDF p.256 and p.292). So the 1400 edition is on the fiscal year and the 1401 and 1403 editions are on the solar year.
- Exporter data agree with the fiscal year being close to a calendar year: Uzbekistan reports to UN Comtrade 2,591.8 GWh exported to Afghanistan in calendar 2018 and 2,023.0 GWh in 2019; NSIA has 2,592.43 GWh (FY1397) and 2,023.33 GWh (FY1398) imported from Uzbekistan.

Consequences for the explorer:
- FY1394 to FY1400 can be shown as 2015 to 2021 only with a note that the year ends on about 21 December (NSIA itself calls FY1395 "the calendar year 2016"). That choice is the caller's; the CSVs keep `FY`.
- 1401 to 1403 are March-to-March years. No monthly figures were found (section 6), so no calendar-year series can be built for 2022-2025. They must stay `SY`, or the explorer leaves 2022-2025 empty.
- The quarter 22 Dec 2021 to 20 Mar 2022 falls between FY1400 and SY1401 and is not covered by either published figure.

## 2. Key series

### 2.1 Domestic generation (GWh), NSIA Table "Electricity Production" (by plant, grouped by NSIA into hydro, thermal, diesel, solar)

| Period | Basis | Total | Hydro | Thermal | of which Kod-wa-Barq Mazar | of which Bayat | of which Kabul Thermal | Diesel | Solar | Source |
|---|---|---|---|---|---|---|---|---|---|---|
| 1394 | FY | 1,033.7 | 889.5 | 111.1 | 109.6 | . | 1.5 | 33.1 | . | S2 |
| 1395 | FY | 1,076.3 | 926.6 | 117.9 | 113.7 | . | 4.2 | 31.8 | . | S3 |
| 1396 | FY | 1,098.14 | 929.88 | 142.66 | 114.58 | . | 28.08 | 25.60 | . | S4 |
| 1397 | FY | 978.72 | 785.79 | 151.40 | 117.08 | . | 34.32 | 41.53 | . | S5 |
| 1398 | FY | 1,285.50 | 1,088.04 | 128.07 | 92.30 | . | 35.77 | 48.62 | 20.77 | S6 |
| 1399 | FY | 1,064.38 | 880.67 | 114.13 | 62.15 | 51.93 | 0.05 | 37.66 | 31.93 | S7 |
| 1400 | FY | 1,298.42 | 806.21 | 368.65 | 109.38 | 259.27 | ... | 64.44 | 59.12 | S6 |
| 1400 | unstated (restated) | 1,061.18 | 758.98 | 224.90 | 26.88 | 198.02 | 0.00 | 32.88 | 44.42 | S7 |
| 1401 | SY | 967.43 | 676.59 | 202.27 | 0 | 202.27 | 0 | 32.61 | 55.96 | S8 |
| 1402 | SY | 972.27 | 721.20 | 149.26 | 0 | 148.76 | 0.5 | 16.49 | 85.32 | S8 |
| 1403 | SY | 1,530.69 | 1,198.03 | 190.67 | 0 | 182.92 | 7.75 | 61.06 | 80.94 | S8 |

"." = not listed by NSIA for that year (left empty, not 0). "..." = printed as "..." by NSIA. Solar first appears in FY1398. For each period the value comes from the latest edition that contains it.

Coverage: the tables list the plants of DABS (and before 2020 of the Ministry of Energy and Water and the Ministry of Mines and Petroleum), plus IPPs that sell to DABS (Kajaki is in the hydro line; Bayat in thermal). Off-grid generation (household and village solar, private diesel sets, village micro-hydro) is not covered.

### 2.2 Imports by partner (GWh), NSIA Table "Value and Quantity of Imported Electricity"

| Period | Basis | Total | Uzbekistan | Tajikistan | Turkmenistan | Iran | Source |
|---|---|---|---|---|---|---|---|
| 1394 | FY | 3,778.9 | 1,354.1 | 1,155.2 | 461.5 | 808.1 | S2 |
| 1395 | FY | 4,332.5 | 1,654.1 | 1,260.9 | 633.3 | 784.3 | S3 |
| 1396 | FY | 4,611.33 | 2,009.11 | 1,219.44 | 658.82 | 723.96 | S4 |
| 1397 | FY | 4,986.41 | 2,592.43 | 914.29 | 737.10 | 742.59 | S5 |
| 1398 | FY | 4,931.56 | 2,023.33 | 1,461.84 | 688.42 | 757.97 | S5 |
| 1399 | FY | 5,151.88 | 2,674.51 | 926.79 | 733.19 | 817.39 | S5 |
| 1400 | FY | 5,314.71 DERIVED | . | . | . | . | S6 |
| 1400 | unstated | 5,234.92 DERIVED | . | . | . | . | S7 |
| 1401 | SY | 5,369.67 DERIVED | . | . | . | . | S7 |
| 1402 | SY | 5,762.50 DERIVED | . | . | . | . | S8 |
| 1403 | SY | 6,014.30 DERIVED | . | . | . | . | S8 |

From the 1400 edition on, NSIA no longer publishes imports by country. It only gives "electricity production and import" in the yearbook summary: 6,613.13 (FY1400; the Dari text has 6,613.11), 6,296.1 (1400 restated), 6,337.1 (SY1401), 6,734.77 (SY1402), 7,544.99 (SY1403). The DERIVED import total = that figure minus the production total of the same edition. Exports: not published by NSIA (left empty, not 0).

### 2.3 Demand = generation + imports - exports (GWh), same basis
FY1394 4,812.6; FY1395 5,408.8; FY1396 5,709.47; FY1397 5,965.13; FY1398 6,217.06; FY1399 6,216.26; FY1400 6,613.13; 1400 restated 6,296.1; SY1401 6,337.1; SY1402 6,734.77; SY1403 7,544.99. Exports are unknown and treated as not published, so these equal production plus imports. NSIA's own "production and imports" lines match (5,709.40; 5,965.10; 6,216.26) except FY1398 (see doubt 2).

## 3. Sources

All NSIA and CSO pages are no longer reachable directly: nsia.gov.af is now a JavaScript app whose data come from gsia.gov.af:8443 and nsia.gov.af:6001, and both reset the connection from the World Bank network and refused the web fetch service. Every yearbook was therefore taken from the Internet Archive (original URL and archive URL below). Files are saved under `data-source/raw/AFG/` with their original names.

- **S2** CSO, Afghanistan Statistical Yearbook 2017-18 (1396), English. Table 9-9 Electricity Production, PDF p.160 (printed p.148); Table 9-10 Value and Quantity of Imported Electricity, PDF p.161 (printed p.149). Original http://cso.gov.af/Content/files/سالنامه احصائیوی/سال 96/English Yearbook 1396-min (1).pdf; archive https://web.archive.org/web/20181113163143/http://cso.gov.af/Content/files/%D8%B3%D8%A7%D9%84%D9%86%D8%A7%D9%85%D9%87%20%D8%A7%D8%AD%D8%B5%D8%A7%D8%A6%DB%8C%D9%88%DB%8C/%D8%B3%D8%A7%D9%84%2096/English%20Yearbook%201396-min%20(1).pdf. File: `English Yearbook 1396-min (1).pdf`. Used for FY1394.
- **S3** NSIA, Afghanistan Statistical Yearbook 2018-19 (issue 40). Table 9-4 Electricity Production, PDF p.187 (printed p.175); Table 9-5 Imported Electricity, PDF p.188 (printed p.176). Original https://www.nsia.gov.af:8080/wp-content/uploads/2019/11/Afghanistan-Statistical-Yearbook-2018-19.pdf; archive https://web.archive.org/web/20210428125734/https://www.nsia.gov.af:8080/wp-content/uploads/2019/11/Afghanistan-Statistical-Yearbook-2018-19.pdf. Used for FY1395.
- **S4** NSIA, Statistical Yearbook 2019 (issue 41). Table 9-3-1-1 Electricity Production, PDF pp.194-195 (printed pp.191-192); Table 9-3-1-2 Imported Electricity and 9-3-1-3 Production, Imports and Consumption, PDF p.195 (printed p.192); fiscal-year definition PDF p.153 (printed p.147). Original http://nsia.gov.af:8080/wp-content/uploads/2020/05/Afghanistan-Statistical-Yearbook-2019.pdf; archive https://web.archive.org/web/20240306024054/http://nsia.gov.af:8080/wp-content/uploads/2020/05/Afghanistan-Statistical-Yearbook-2019.pdf. Used for FY1396. (The "1st Version" of the same issue, `Afghanistan-Statistical-Yearbook-2019-1st-Version.pdf`, has the same numbers but prints the unit as "Million kW".)
- **S5** NSIA, Statistical Yearbook 2020 (issue 42). Table 10-11 Electricity Production by Year, PDF pp.219-220 (printed pp.204-205); Table 10-12 Imported Electricity by Countries and Year, PDF p.220 (printed p.205); Table 10-13, PDF p.221 (printed p.206). Source line: Da Afghanistan Breshna Sherkat. Original https://www.nsia.gov.af:8080/wp-content/uploads/2021/04/Statistical-Year-book-2020.pdf; archive https://web.archive.org/web/20220725155707/https://www.nsia.gov.af:8080/wp-content/uploads/2021/04/Statistical-Year-book-2020.pdf. Used for FY1397 generation and FY1397-FY1399 imports. (`Afghanistan-Statistical-Yearbook-first-Version.pdf` is the first version of the same issue, same numbers.)
- **S6** NSIA, Statistical Yearbook 2021 / 1400 (issue 43, first version, May 2022), trilingual. Table 10-10 Electricity Production by sources, PDF pp.262-263 (printed pp.221-222), source DABS; summary PDF p.13 (English, printed p.XI) and p.9 (Dari); Table 10-6 month order PDF p.258. Original http://nsia.gov.af:8080/wp-content/uploads/2022/05/سالنامه-احصائیوی-نسخه-اول.pdf; archive https://web.archive.org/web/20240315224638/http://nsia.gov.af:8080/wp-content/uploads/2022/05/%D8%B3%D8%A7%D9%84%D9%86%D8%A7%D9%85%D9%87-%D8%A7%D8%AD%D8%B5%D8%A7%D8%A6%DB%8C%D9%88%DB%8C-%D9%86%D8%B3%D8%AE%D9%87-%D8%A7%D9%88%D9%84.pdf. Used for FY1398 and FY1400.
- **S7** NSIA, Statistical Yearbook 2022-23 / 1401 (issue 44, first version, July 2023). Table 10-10, PDF pp.260-261 (printed pp.223-224); summary PDF p.11 (printed p.IX); Table 10-6 PDF p.256. Original http://nsia.gov.af:8080/wp-content/uploads/2023/08/سالنامه-احصائیوی-1401-1.pdf; archive https://web.archive.org/web/20240214113123/http://nsia.gov.af:8080/wp-content/uploads/2023/08/%D8%B3%D8%A7%D9%84%D9%86%D8%A7%D9%85%D9%87-%D8%A7%D8%AD%D8%B5%D8%A7%D8%A6%DB%8C%D9%88%DB%8C-1401-1.pdf. Used for FY1399, 1400 restated, SY1401 supply.
- **S8** NSIA, Statistical Yearbook 2024-25 / 1403 (issue 46, July 2025). Table 10-10, PDF pp.297-298 (printed pp.256-257); summary PDF p.14 (printed p.IX); Table 10-6 PDF p.292. Original https://gsia.gov.af:8443/wp-content/uploads/2025/11/Satatistical-Yearbook-for-Pressing.pdf; archive https://web.archive.org/web/20261015230904/https://gsia.gov.af:8443/wp-content/uploads/2025/11/Satatistical-Yearbook-for-Pressing.pdf. Used for SY1401-SY1403. The 1402 edition (issue 45) was not found; its years are covered by issue 46.
- Cross-checks only (same numbers): CSO Statistical Yearbook 1395 chapter `cso_yb1395/Industries Development.pdf` (Tables 9-9 to 9-11, PDF pp.14-16; archive https://web.archive.org/web/20170705042800/http://cso.gov.af/Content/files/%D8%B3%D8%A7%D9%84%D9%86%D8%A7%D9%85%D9%87%20%D8%A7%D8%AD%D8%B5%D8%A7%D8%A6%DB%8C%D9%88%DB%8C%20%D8%B3%D8%A7%D9%84%201395/Industries%20Development.pdf), CSO workbooks `بخش معادن و انرژی 1387 الی 1394.xls` and `سالنامه  معادن و انرژی سال۱۳۹۶.xls`, Dari yearbooks 1396, 1397 (`سالنامه احصائیوی 97.pdf`, fiscal-year label, Table 9-4, PDF p.176) and 1398.
- **M1** Tavanir (Iran Ministry of Energy), "Detailed statistics of Iran electricity industry 1394, strategic management edition", table "Electricity exports abroad 1393-1394", PDF p.55 (printed p.52), MWh by country and Iranian month. Original http://amar.tavanir.org.ir/pages/report/stat94/rahbordi.pdf; archive https://web.archive.org/web/20160407095824/http://amar.tavanir.org.ir/pages/report/stat94/rahbordi.pdf. File `rahbordi.pdf`. The column was checked by word position (Afghanistan header and value share the same x-range).
- **M2** UN Comtrade, HS 2716, exporter-reported exports to Afghanistan (reporters Uzbekistan, Tajikistan, Turkmenistan), annual, quantity in 1000 kWh. Files saved 2026-06-12 by the earlier pipeline in `data-source/raw/COMTRADE/`, copied to `raw/AFG/comtrade_mirror/`. LAST RESORT, labelled so in the CSV.
- **D1** DABS, "Investment Opportunities In Energy Sector, Da Afghanistan Breshna Sherkat", January 2025 (presentation). PDF p.23: "425.9 MW Installed Capacity" (hydro); p.42: operational PPAs; pp.12-16: 1404 supply plan. Hosted by a third party at https://bndccim.com/wp-content/uploads/2025/02/hh-3.pdf (site refused connections); archive https://web.archive.org/web/20250822173618/https://bndccim.com/wp-content/uploads/2025/02/hh-3.pdf. File `hh-3.pdf`.

## 4. Comparison with Ember (explorer AFG.json, calendar years)

| Year | Ember gen | NSIA gen (period) | Ember hydro | NSIA hydro | Ember coal+oil | NSIA thermal+diesel | Ember solar | NSIA solar | Ember net imports (demand - gen) | NSIA imports |
|---|---|---|---|---|---|---|---|---|---|---|
| 2015 | 1,182 | 1,033.7 (FY1394) | 1,000 | 889.5 | 150 | 144.2 | 32 | . | 3,780 | 3,778.9 |
| 2016 | 1,206 | 1,076.3 (FY1395) | 1,020 | 926.6 | 150 | 149.7 | 36 | . | 4,330 | 4,332.5 |
| 2017 | 1,259 | 1,098.14 (FY1396) | 1,050 | 929.88 | 170 | 168.26 | 39 | . | 4,610 | 4,611.33 |
| 2018 | 1,194 | 978.72 (FY1397) | 930 | 785.79 | 200 | 192.93 | 64 | . | 4,990 | 4,986.41 |
| 2019 | 1,554 | 1,285.50 (FY1398) | 1,220 | 1,088.04 | 180 | 176.69 | 154 | 20.77 | 4,910 | 4,931.56 (4,912.12 in Table 10-13) |
| 2020 | 1,347 | 1,064.38 (FY1399) | 990 | 880.67 | 120 | 151.79 | 237 | 31.93 | 5,150 | 5,151.88 |
| 2021 | 1,270 | 1,298.42 (FY1400) / 1,061.18 (restated) | 850 | 806.21 / 758.98 | 130 | 433.09 / 257.78 | 290 | 59.12 / 44.42 | 5,700 | 5,314.71 / 5,234.92 DERIVED |
| 2022 | 1,211 | 967.43 (SY1401) | 740 | 676.59 | 130 | 234.88 | 341 | 55.96 | 5,880 | 5,369.67 DERIVED |
| 2023 | 1,297 | 972.27 (SY1402) | 750 | 721.20 | 130 | 165.75 | 417 | 85.32 | 6,220 | 5,762.50 DERIVED |
| 2024 | 1,667 | 1,530.69 (SY1403) | 750 | 1,198.03 | 130 | 251.73 | 787 | 80.94 | 5,830 | 6,014.30 DERIVED |

Findings:
- Ember's imports for 2015-2020 are NSIA's fiscal-year import totals rounded to 10 GWh (2019 uses the 4,912.12 line). Ember treats the fiscal year as the calendar year. After 2020 Ember's imports (5,700 to 6,220) are higher than any NSIA-derived total and are not from NSIA.
- Ember's hydro is 93 to 144 GWh above NSIA every year 2015-2020, and Ember keeps hydro flat at 740-750 GWh for 2022-2024 while NSIA reports 676.59, 721.20 and 1,198.03 (SY1403 includes Kajaki 369.01 and Naghlo 381.48).
- Ember shows coal (20-120 GWh) but no gas. NSIA lists no coal plant: its thermal plants are Kod-wa-Barq Mazar-e-Sharif and Bayat (gas) and Kabul Thermal (oil). Ember's coal plus oil is close to NSIA thermal plus diesel in 2015-2019, so Ember's "coal" is probably NSIA thermal misclassified.
- Ember's solar (32-787 GWh) is far above NSIA's grid solar (20.77-85.32). Ember probably includes off-grid solar estimated from capacity; NSIA covers DABS and IPP plants only.

## 5. Mirror data from exporters

| Exporter | Period (basis) | Exporter-reported to Afghanistan (GWh) | NSIA import from that partner (GWh) | Source |
|---|---|---|---|---|
| Iran | 1393 (Iranian year, 21 Mar 2014 to 20 Mar 2015) | 819.084 | 868.2 (FY1393, CSO yearbook 1395) | M1 (not in CSV, outside 2015-2025) |
| Iran | 1394 (21 Mar 2015 to 19 Mar 2016) | 792.675 | 808.1 (FY1394) | M1 |
| Uzbekistan | 2017 CY | 1,798.814 | 2,009.11 (FY1396) | M2 |
| Uzbekistan | 2018 CY | 2,591.830 | 2,592.43 (FY1397) | M2 |
| Uzbekistan | 2019 CY | 2,023.030 | 2,023.33 (FY1398) | M2 |
| Uzbekistan | 2020 CY | 3,050.746 | 2,674.51 (FY1399) | M2 |
| Uzbekistan | 2021 CY | 1,472.798 | . | M2 |
| Uzbekistan | 2022 CY | 1,649.397 | . | M2 |
| Uzbekistan | 2023 CY | 1,664.487 | . | M2 |
| Tajikistan | 2018 CY | 931.734 | 914.29 (FY1397) | M2 |
| Tajikistan | 2019 CY | 61.202 | 1,461.84 (FY1398) | M2, implausible, probably incomplete |
| Tajikistan | 2020 CY | 922.817 | 926.79 (FY1399) | M2 |
| Tajikistan | 2021 CY | 775.371 | . | M2 |
| Tajikistan | 2022 CY | 1,691.680 | . | M2 |
| Tajikistan | 2023 CY | 1,319.450 | . | M2 |

Tajikistan 2015-2017 Comtrade records carry a value (USD 44.7, 51.2, 50.9 million) but no quantity: left empty. Turkmenistan reports nothing to Comtrade for Afghanistan in 2015-2023. Iran's later Tavanir yearbooks (1395 onward) and the Iran open-data portal (data.gov.ir) were unreachable (timeouts) and are not archived in usable form; only the 1394 strategic edition was found. Uzbekistan and Tajikistan national statistics offices and utilities were not found to publish exports by country; a 1.82 billion kWh figure for Uzbekistan to Afghanistan in 2023 appears in Interfax (19 Dec 2024) without attribution and is not used.

## 6. What was looked for and not found
- **Monthly data** (to build calendar years from SY1401-SY1403): none. The Afghanistan Energy Information Center (aeic.af) had monthly and annual import and production report generators in 2020, but they were forms; the Internet Archive holds only error pages (HTTP 405). Tavanir gives Iran's monthly exports for 1393-1394 only, by Iranian month.
- **Installed capacity by fuel, 2015-2025**: no official time series. NSIA does not publish capacity. The only official figure is D1: hydro installed capacity 425.9 MW (DABS, January 2025, no reference date), in AFG_capacity.csv. D1 also lists operational IPP contracts (plant level, not a national total): Bayat Power 40 MW (gas, Sheberghan), Kajaki 151.5 MW (Helmand, 77 Construction Co.), solar 15 MW (77 Construction, Kandahar), 15 MW (Zularistan, Kandahar), 10 MW (Dynasty, Kandahar), and 22.75 MW at Naghlu (Zularistan and 77 Construction, technology not stated). Ember shows hydro 470 MW in 2022-2024.
- **Peak load**: no DABS or NSIA figure. AFG_peak.csv is header only. (AEIC 2020 page "supply 300 MW, demand 610 MW, shortage 310 MW" sits on a site full of placeholder data and is not used.)
- **Tariffs 2025, FX, taxes**: see AFG_fx_tax.md. Not found.
- **DABS annual reports**: the archived DABS report links (uploads/reports/2010.pdf to 2014.pdf and three later hashed files) were already 404 when captured. DABS statistics pages on the new site (admin.dabs.af API) refuse connections.
- **DABS 1404 plan** (D1 pp.12-16, not statistics, not in the CSVs): planned 2025 supply 8,009,930,514 kWh; planned imports 6,754,644,873 kWh (Uzbekistan 2,220,000,000; Turkmenistan 1,905,716,000; Tajikistan 1,854,499,093; Iran 774,429,780); planned domestic DABS generation 716,695,658 kWh; IPP 538,589,983 kWh.

## 7. Fuel mapping proposal for the explorer
- Hydro -> Hydro; Solar -> Solar; Diesel -> Oil & Other Fossil.
- Thermal, of which Kabul Thermal power -> Oil & Other Fossil.
- Thermal, of which Bayat -> Gas (D1 p.16 calls it "Bayat Power GPP", gas power plant).
- Thermal, of which Kod-wa-Barq Mazar-e-Sharif -> Gas. This is the gas-fed fertilizer and power plant of Mazar-e-Sharif; no official document read here states its fuel explicitly. To confirm.
- No coal, nuclear, wind or bioenergy line in the official data.

## 8. Open doubts
1. **1400 has two official values**: 1,298.42 GWh (1400 edition, fiscal year) and 1,061.18 GWh (1401 edition, basis not stated). The 1401 edition keeps 1399 unchanged (1,064.38) but cuts 1400 by 237 GWh, across all fuels. It may be a revision or a re-basing to the solar year. Both kept, separate basis codes.
2. **FY1398 imports**: partner table sums to 4,931.56 GWh (S4 Table 9-3-1-2, S5 Table 10-12) but the production-imports-consumption table gives 4,912.12 (S4 Table 9-3-1-3, S5 Table 10-13). The partner table is used.
3. **Revisions between editions**: Tajikistan FY1395 1,328.1 (1395 edition) became 1,260.9 (1396 and 2018-19 editions); FY1399 production 1,030.87 (2020 edition; thermal = Kabul 0.05 + Bayat 51.93 + "Jarqade Waq" 28.64) became 1,064.38 (1400 and 1401 editions; thermal = Kod-wa-Barq 62.15 + Kabul 0.05 + Bayat 51.93). The latest edition is used each time.
4. **FY1400 supply**: English summary 6,613.13, Dari summary 6,613.11 (S6 pp.13 and 9). English figure used.
5. **SY1401 summary text** says "from 6296.1 million kWh in the year 2021 to 6337.1 kwh in the year 2021" (typo); the Pashto and Dari text give 6,296.1 for 1400, so 6,337.1 is 1401.
6. **Coverage**: off-grid generation is outside NSIA data; Afghanistan's exports (if any) are not published.
7. **Uzbekistan 2020**: Comtrade 3,050.7 GWh (CY) vs NSIA 2,674.51 (FY1399), a 376 GWh gap not explained by the 10-day offset.
8. **Third-party hosting of D1**: the DABS presentation is only available from a non-DABS website (archived). Its content is DABS's, but provenance is weaker than a dabs.af file.
9. **Access**: nsia.gov.af (ports 6001, 8080, 8443), admin.dabs.af, data.gov.ir and amar.tavanir.org.ir could not be reached; all copies come from the Internet Archive. The government media centre item that reportedly quotes DABS on 5.76 billion kWh imported in SY1402 (gmic.gov.af/?p=9456) now redirects to the home page and is not used; it would agree with the DERIVED 5,762.50.

## 9. Files
- CSVs: AFG_generation.csv (74 rows: totals, categories, thermal plants), AFG_trade.csv (49 rows), AFG_capacity.csv (1 row), AFG_peak.csv and AFG_tariffs.csv (header only), AFG_fx_tax.md.
- Raw documents: `data-source/raw/AFG/` (yearbooks, CSO workbooks, rahbordi.pdf, hh-3.pdf, comtrade_mirror/).

## Fuel of the thermal plants


Follow-up to `AFGHANISTAN.md`. All sources accessed 2026-12-20. Local copies are in `data-source/raw/AFG/thermal_fuels/`, with original file names.

The NSIA "Electricity Production" table lists three thermal plants by name, without stating their fuel:
- "Kod Barrq Mazar sharif" (Dari: کود و برق مزار شریف, "fertilizer and power, Mazar-e-Sharif");
- "Bayat (Fabrikate bayat)" in the 1399-1400 editions, "Bayat-Jozjan" from the 1401 edition (Dari: بیات-جوزجان);
- "Kabul Thermal power" (Dari: برق حرارتی کابل, "Kabul thermal electricity").

Example: NSIA Statistical Yearbook 1403, Table 10-10, PDF pp.297-298.

The table never says "North-West" or "Tarakhil". Diesel units appear on a separate "Diesel" line with province rows (Kabul, Nangarhar, ...). So NSIA does not say which Kabul plant its "Kabul Thermal power" row covers. Both candidate plants burn diesel (section 3), so the fuel mapping holds either way.

## Summary

| NSIA row | Plant | Fuel | Strength of evidence | Explorer fuel |
|---|---|---|---|---|
| Kod-wa-Barq Mazar-e-Sharif | Northern Fertilizer and Power Plant (NFPP), "Kod-e Barq", Mazar-e-Sharif, 48 MW design | Natural gas from the Sheberghan fields | Two sources say gas is supplied to the NFPP; none names the fuel of its power units alone | Gas |
| Bayat / Bayat-Jozjan | Bayat Power 1 IPP, Yatimtaq, Sheberghan, Jowzjan, about 40-42 MW | Natural gas from the Sheberghan fields | Explicit: a government ministry and the operator | Gas |
| Kabul Thermal power | Kabul North-West thermal plant (two diesel-fired gas turbines, 21.8 + 23.0 MW) and/or Tarakhil (105 MW diesel engines) | Diesel (oil) | Explicit for both plants | Oil & Other Fossil |

## 1. Kod-wa-Barq, Mazar-e-Sharif: natural gas

**S1. Mazar IPP Environmental and Social Impact Assessment, November 2018.** Prepared by Green Tech Construction and Engineering for IFC and Ghazanfar Group; disclosed by the World Bank. Section 3, PDF p.52 (printed p.23):
> "Wells in these fields currently supply gas for the Northern Fertilizer and Power Plant (NFPP) in Mazar-e Sharif, Compressed Natural Gas (CNG) for use in transport and power generation, and cooking and heating in the Sheberghan area. The NFPP, called Kod-e Barq ("fertilizer electricity" in the local language) was established in 1966 [...]. Designed to produce 48 MW of energy, the plant began power production in 1971 and production of urea fertilizer commenced in 1974."

"These fields" are the Sheberghan gas fields in Jowzjan Province, named in the sentence before.
- URL: https://documents1.worldbank.org/curated/en/436721569357718324/pdf/Environmental-and-Social-Impact-Assessment.pdf
- File: `Environmental-and-Social-Impact-Assessment.pdf`

**S2. IFC, Environmental and Social Review Summary, project 35413 "Mazar IPP Afghan"**, disclosed 1 February 2019:
> "There are two existing industrial facilities nearby, namely; Northern Fertilizer and Power Plant ("NFPP") designed to produce 48 MW of energy located about 300 m north [...]" ... "There is an existing pipeline that provides natural gas to the NFPP."
- URL: https://disclosures.ifc.org/project-detail/ESRS/35413/mazar-ipp-afghan
- File: `ifc_esrs_35413_mazar-ipp-afghan.html`

**S3. ADB TA 7637, Power Sector Master Plan, Final Report**, April 2013. Prepared by Fichtner for the Ministry of Energy and Water; consultant's report. Section 6.1.2, PDF p.95 (printed 6-13):
> "450,000 m3/d (continuously 187 MWth) natural gas is produced at four fields from 35 wells around Sheberghan. This gas is distributed to domestic consumers and the fertilizer plant at Mazar-e-Sharif."
- The ESMAP RISE server refuses automated access (403), so I used the Internet Archive copy of 29 July 2025: https://web.archive.org/web/20250729111728/https://rise.esmap.org/data/files/library/afghanistan/Electricity%20Access/Afghanistan_Power%20Sector%20Master%20Plan%20(PSMP)%20(Final%20Report)_2013.pdf
- File: `Afghanistan_Power Sector Master Plan (PSMP) (Final Report)_2013.pdf`

**Caveat.** These sources say natural gas is supplied to the combined fertilizer and power plant. None states in one sentence that its power units burn gas. No source I read names any other fuel for the plant, and the plant takes its name from producing both fertilizer and electricity. Gas is therefore the supported mapping, but the evidence is indirect.

S3 also says, in section 5.1.2: "All the existing thermal power plants of Afghanistan are fired by imported diesel fuel". Its list of existing plants (Table 5.1.2-1, quoted in section 3) covers DABS diesel plants only and omits the Mazar fertilizer plant, so that sentence does not cover Kod-e Barq.

## 2. Bayat / Bayat-Jozjan: natural gas

**S4. Ministry of Mines and Petroleum (MoMP), news item**, 20 July 2019, "The work progress of BAYAT POWER PLANT; in production of electrical energy from natural gas":
> "The production machinery of producing electrical energy from Shebirghan's natural gas, with (42) megawatt electricity production capacity; is a private sector investment project which is located in Yatim_taq area of Shebirghan city in Jawzjan province. The contract of the mentioned project has been concluded with Bayat power company for 5 years. According to this contract, [...] Bayat power is supplying the demanded gas through Afghan_Gas public enterprise and sells the produced energy to DABS."
- URL: https://www.momp.gov.af/node/714
- File: `momp_node_714.html`

**S5. Bayat Power (the operator), ESIA of Bayat Independent Power Project**, Final Report, September 2019. Section 1.1, PDF p.23 (printed p.2 of 259):
> "Bayat Power 1 will bring domestically generated electricity to Afghan consumers, using national natural gas supplies to fire gas to power generation. Bayat Power 1 is located near the gas fields Yatimaq or Jaruduk in Sheberghan."
- URL: https://bayatpower.com/wp-content/uploads/2019/09/PART-I-_-II-ESIA-final.pdf
- File: `PART-I-_-II-ESIA-final.pdf`

**Consistency with NSIA.** Bayat first appears in the NSIA table for fiscal year 1399 (about Dec 2019 to Dec 2020): 51.93 GWh. The plant started operating in late 2019. NSIA's 1399-1400 label "Fabrikate bayat" means "Bayat plant"; from 1401 the label is "Bayat-Jozjan".

The DABS presentation of January 2025, already cited in `AFGHANISTAN.md`, lists "Bayat Power GPP" (gas power plant), 40 MW, among operational IPPs.

## 3. Kabul Thermal power: diesel (oil)

Kabul has two oil-fired DABS plants. NSIA does not say which one, or whether both, its single "Kabul Thermal power" row covers.

**S6. Kabul North-West plant (diesel-fired gas turbines). ADB TA 7637, Power Sector Master Plan** (as S3), section 5.1.2, PDF p.72 (printed 5-9):
> "All the existing thermal power plants of Afghanistan are fired by imported diesel fuel. Nearly all of this thermal generation comes from reciprocating engines with the exception of the Kabul NE power plant, which consists of two diesel-fired gas turbines."

Table 5.1.2-1 "Existing diesel-fired power plants", PDF p.73 (printed 5-10), lists:
- "NW Kabul, GT3 | GT | 21.8 MW | Kabul";
- "NW Kabul, GT4 | GT | 23.0 MW | Kabul";
- "Tarakhil | RE | 105.0 MW | Kabul".

The text says "Kabul NE" and the table says "NW Kabul" for the same two gas turbines, a typo inside the source. Table 8.2.14-1 (section 8.2.14 "Kabul", PDF p.203, printed 8-53) lists both "Kabul North West" and "Tarakhil" among the existing substations and power plants of Kabul.

**S7. ADB TA 8727 (CAREC), Study for a Power Sector Financing Road Map, Afghanistan country report**, September 2016. Prepared by PwC; consultant's report. PDF p.6:
> "There are seven oil fired thermal plants which are being directly controlled by DABS: Kabul power plant (105 MW Tarakhail and 95 MW North west thermal power plant) [...]"
- URL: https://www.carecprogram.org/uploads/CAREC_TA8727_CountryReport_Afghanistan.pdf
- File: `CAREC_TA8727_CountryReport_Afghanistan.pdf`
- The 95 MW for North-West differs from S6's 44.8 MW (21.8 + 23.0). The capacity of the North-West plant is therefore uncertain, but both sources agree it is oil-fired.

**S8. Tarakhil (diesel engines). USAID Office of Inspector General, Review of Sustainability of Operations at Afghanistan's Tarakhil Power Plant**, Report F-306-14-002-S, 19 June 2014:
- PDF p.2 (printed p.1): "Located on the outskirts of Kabul [...] Tarakhil is a modern power plant. It consists of eighteen 5.8-megawatt diesel engine generators, housed in three power blocks (A, B, and C) containing six generators each, capable of collectively producing 105 megawatts of electricity."
- PDF p.6 (printed p.5): "The cost of diesel was a big factor. The power plant's generators operate on diesel fuel, which is very expensive in Afghanistan."
- URL: https://oig.usaid.gov/sites/default/files/2018-06/f-306-14-002-s.pdf
- File: `f-306-14-002-s.pdf`

**S9. World Bank, Project Appraisal Document PAD1450, Naghlu Hydropower Rehabilitation Project**, 22 November 2015:
- PDF p.16 (printed p.4): "The only new domestic generation project in the last five years (the 105 MW diesel project at Tarakhil completed in 2010) has not been used to full capacity due to high operating cost and fuel shortages."
- PDF p.76 (printed p.64), footnote 8: "the Kabul diesel plants (mainly the relatively modern and efficient plant at Tarakhil, commissioned in 2009) are rarely used because of fuel shortages [...]".
- URL: https://documents1.worldbank.org/curated/en/320511541065030739/pdf/PAD1450-PAD-PUBLIC-Nov-22-2015-Afghanistan-Naghlu.pdf
- File: `PAD1450-PAD-PUBLIC-Nov-22-2015-Afghanistan-Naghlu.pdf`

SIGAR Audit 10-6 (2010) on Tarakhil's dual-fuel design (diesel and heavy fuel oil) could not be downloaded: sigar.mil did not resolve from this network. It is not used. Heavy fuel oil would also map to Oil & Other Fossil.

## 4. Mapping for the explorer

- Kod-wa-Barq Mazar-e-Sharif -> **Gas** (S1-S3; indirect for the power units, see the caveat in section 1).
- Bayat / Bayat-Jozjan -> **Gas** (S4, S5; explicit).
- Kabul Thermal power -> **Oil & Other Fossil** (S6-S9; explicit for both Kabul plants).
- NSIA "Diesel" line -> **Oil & Other Fossil** (diesel by definition).
- No coal plant appears in any NSIA table or in S6 and S7, which supports the finding that Ember's Afghan "coal" is misclassified.
