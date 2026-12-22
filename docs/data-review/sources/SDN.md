# Sudan (SDN): data review, lot 5

**Decisions in the explorer (21 December 2026), where they differ from the text below:**

- Generation: the central bank's tables, 2015-2021; Ember's 2022-2024 are not kept. Capacity: the 2025 return to EAPP only (thermal = steam, gas turbines and combined cycle). Peak: 2022, from EAPP, without a date (the page's date is an "as of" date). 2019 imports from Egypt, and so 2019 demand, are left empty.
- No tariff is shown: the schedule is known from press reports only, and no 2025 average exchange rate is published.


Reviewed on 2026-12-20. All sources were accessed on that date. Official statistics stop in 2021. The war that began on 15 April 2023 stopped most publication. No figure below is estimated by us. Sums and differences we computed are marked as such.

## 1. Summary

| Block | Coverage | Source | Status |
|---|---|---|---|
| Generation | 2014-2021, calendar years, public plants, hydro and thermal (thermal split by technology, not fuel) | Central Bank of Sudan (CBoS) annual reports, tables taken from the Ministry of Water Resources and Electricity | Official. Nothing official for 2022-2025. |
| Generation, solar and sugar mills | Not in the national tables | UNSD only (international), mostly small values | No official source. |
| Capacity | 2025 snapshot (installed 3,928 MW, effective 2,202 MW); 2023 planning base (3,900 MW); 2015-2024 by type from UNSD | EAPP website (country returns), EAPP Power Balance Statement 2023, UNSD | Regional and international only. No national publication found. |
| Balance | 2014-2021: generation, imports, consumption (sales by sector) | CBoS; EAPP for 2020-2021 imports | Official, losses not published. |
| Trade | Ethiopia 2014-2019 (national); Egypt and Ethiopia 2020-2025 (EAPP); mirror data from Egypt (EEHC, fiscal years) and Ethiopia (EEP, fiscal years) | CBoS, EAPP bulletins and website, EEHC, EEP | 2023 incomplete (Q4 missing). No export figure to South Sudan anywhere. |
| Peak | 2022 only: 3,454 MW on 16 April 2022, and 3,197 MW for Q3 2022 | EAPP website (Sudan's returns to EAPP) | Regional. No operator publication found. |
| Tariffs | Schedule published 12 March 2025 (in force until 30 April 2026); residential blocks from 1 May 2026 | News reports of the electricity company's notices | No official notice online. Taxes not stated. |
| Exchange rate | Quarter-end rates 2025; no 2025 average | CBoS Economic and Financial Statistics Reviews 2025 | Official, but no annual average. |

## 2. Definitions

- **Generation (CBoS).** "Electric power generated" by the public plants of the Merowe Dam company, the Sudanese Hydro Generation Company and the Sudanese Thermal Generation Company. The tables come from the Ministry of Water Resources and Electricity. They do not say gross or net. They contain no solar and no sugar-mill (bagasse) plants.
- **Thermal.** The CBoS splits thermal into steam, gas, diesel and combined cycle. These are technologies, not fuels. In the CSV the fuel is "Thermal". Sudan has no natural gas: the UNSD Energy Statistics Database has no natural gas record for Sudan (query saved as data-source/raw/SDN/UNdata/UNdata_EDATA_NG_SDN_p1.html, "No data"). So "gas" means gas turbines burning oil products.
- **Imports beside generation.** For 2014-2019 the CBoS prints "Ethiopian Transmission" as a line of "Total Generated Power". We keep it as an "Imports" row. Our "Total" for those years is hydro plus thermal, which equals the printed total minus the Ethiopian line. For 2020-2021 the printed total has no import line.
- **Consumption.** "Consumed electric power by sectors": residential, industrial, agricultural, government and "unified" (also "standardized"), which the CBoS defines as commercial and light load. In 2021 a line "other" appears. These are sales. Losses are not published.
- **Editions.** Each annual report gives two years. The second year is preliminary and is revised in the next report. We use the latest edition for each year, except 2019 (see doubts). All editions are in SDN_generation_editions.csv.
- **Fiscal years.** None for the national data. The mirror data from Egypt (EEHC, July to June) and Ethiopia (EEP, 8 July to 7 July) are fiscal years and are labelled so.

## 3. Sources

All saved under data-source/raw/SDN/ in the repo.

1. **CBoS, 55th Annual Report 2015 (English).** Table (8-14), PDF p.157 (printed p.151); Table (8-15), PDF p.158 (printed p.152). https://cbos.gov.sd/sites/default/files/Central%20Bank%20of%20Sudan%20Annual%20Report%202015_0.pdf. Saved as CBOS_Annual_Report_2015_en.pdf.
2. **CBoS, 56th Annual Report 2016 (English).** Table (8-16), PDF p.155 (printed p.149); Table (8-17), PDF p.156 (printed p.150). https://cbos.gov.sd/sites/default/files/Annual%20report%202016.pdf. Saved as CBOS_Annual_Report_2016_en.pdf.
3. **CBoS, Annual Report 2017 (English, 57th).** Table (8-16), PDF p.168 (printed p.164); Table (8-17), PDF p.170 (printed p.166). Both tables are images; values read from the rendered pages. https://cbos.gov.sd/sites/default/files/2017%20english%20annual.pdf. Saved as CBOS_Annual_Report_2017_en.pdf.
4. **CBoS, 58th Annual Report 2018 (English).** Table (8-14), PDF p.177 (printed p.165); Table (8-15), PDF p.178 (printed p.166). https://cbos.gov.sd/sites/default/files/CBOS%20-%2058th%20Annual%20Report%202018.pdf. Saved as CBOS_58th_Annual_Report_2018_en.pdf.
5. **CBoS, 59th Annual Report 2019 (Arabic).** Table (8-14), PDF p.172 (printed p.157); Table (8-15), PDF p.174 (printed p.159). https://cbos.gov.sd/sites/default/files/%D8%A7%D9%84%D8%AA%D9%82%D8%B1%D9%8A%D8%B1%20%D8%A7%D9%84%D8%B3%D9%86%D9%88%D9%8A%202019.pdf. Saved as CBOS_annual_report_2019_ar.pdf.
6. **CBoS, 60th Annual Report 2020 (Arabic).** Table (8-14), PDF p.171 (printed p.164); Table (8-15), PDF p.172 (printed p.165). Found only on the staging server of the bank's new website: https://cbos01jo2022.dev2.dot.jo/uploads/2025/12/altqryr-alsnwy-2020.pdf. Saved as CBOS_annual_report_2020_ar_full_devhost.pdf.
7. **CBoS, 61st Annual Report 2021 (Arabic).** Chapter 8, Table (8-10), Chapter_8.pdf PDF p.21; Table (8-11), PDF p.23. https://cbos.gov.sd/sites/default/files/Chapter_8.pdf. The full laid-out report (same tables on PDF p.190-191, printed p.184-185) is on the staging server: https://cbos01jo2022.dev2.dot.jo/uploads/2025/12/altqryr-alsnwy-2021.pdf. Saved as CBOS_annual_report_2021_ar_Chapter_8.pdf and CBOS_annual_report_2021_ar_full_devhost.pdf.
8. **CBoS, "Developments of the Sudanese economy 2023" (Arabic).** Introduction says the bank could not complete the 2022 and 2023 annual reports. No electricity table. https://cbos.gov.sd/sites/default/files/%D8%AA%D9%82%D8%B1%D9%8A%D8%B1%20%D8%AA%D8%B7%D9%88%D8%B1%D8%A7%D8%AA%20%D8%A7%D9%84%D8%A7%D9%82%D8%AA%D8%B5%D8%A7%D8%AF%20%D8%A7%D9%84%D8%B3%D9%88%D8%AF%D8%A7%D9%86%D9%8A%20%D9%84%D8%B9%D8%A7%D9%85%202023.pdf. Saved as CBOS_sudanese_economy_developments_2023_ar.pdf.
9. **CBoS, 64th Annual Report 2024 (Arabic).** No electricity table. Exchange rates: Table (2-3), PDF p.36-37 (printed p.30-31). https://cbos.gov.sd/sites/default/files/%D8%A7%D9%84%D8%AA%D9%82%D8%B1%D9%8A%D8%B1%20%D8%A7%D9%84%D8%B3%D9%86%D9%88%D9%8A%20%D9%84%D9%84%D8%B9%D8%A7%D9%85%202024.pdf. Saved as CBOS_annual_report_2024_ar.pdf.
10. **CBoS, Economic and Financial Statistics Reviews, Jan-Jun, Jan-Sep and Jan-Dec 2025.** Exchange rate commentary, PDF p.6 of each. URLs in SDN_fx_tax.md. Saved as CBOS_economic-and-financial-statistics-review-janjune-2025.pdf, CBOS_economic-financial-statistics-review-jan-sep-2025.pdf, CBOS_Econ_Fin_Stat_Review_Jan-Dec_2025.pdf.
11. **EAPP Quarterly Bulletins #2 to #18** (except #8 and #13, not online). Trade tables, pages cited row by row in SDN_trade.csv. https://eappool.org/library/files/bulletin-NN.pdf. Saved in EAPP/.
12. **EAPP website**, "Trade and performance" page (https://eappool.org/grid/trade.php) and Sudan country page (https://eappool.org/members/country.php?c=sdn). Saved as EAPP/EAPP_grid_trade_page_2026-12-20.html and EAPP/EAPP_country_sdn_2026-12-20.html. The country page cites EAPP "country returns" workbooks that are not published as files.
13. **EAPP Power Balance Statement 2023** (published March 2025), section 1.1.10.9, PDF p.25; Table 1, PDF p.6-7. https://eappool.org/library/files/pbs-2023.pdf. Saved as EAPP/EAPP_pbs-2023.pdf.
14. **UN Statistics Division, Energy Statistics Database** (international compilation, used only for comparison and for capacity). https://data.un.org/Data.aspx?d=EDATA&f=cmID%3aEL%3bcrID%3a729 (generation and balance) and ...cmID%3aEC... (capacity). Saved in UNdata/ as CSV and HTML pages.
15. **Mirror data.** Egyptian Electricity Holding Company annual reports 2019/2020 to 2024/2025, and Ethiopian Electric Power "Facts in Brief" 2022/23 to 2025/26. Transcribed by the lot 5 Egypt and Ethiopia reviews (EGY_trade.csv, ETH_trade.csv); files saved under data-source/raw/EGY and data-source/raw/ETH. Full citations are in SDN_trade.csv.
16. **Tariff news.** Al-Ahdath News and Fajaj Press, 12 March 2025; Al-Zaawia and Sudaray, 3 May 2026; Asharq Al-Awsat, 26 January 2022 (context only). Saved in tariffs/.
17. **Tax.** Sudan Taxation Chamber VAT pages (tax.gov.sd), VAT Act 2001 text (mohamah.net), tax guide (lookuptax.com). Saved in tax/.

## 4. The series

### Generation, public plants (GWh, calendar years, CBoS)

| Year | Hydro | Thermal | of which steam | gas turbines | diesel | combined cycle | Domestic total | Ethiopian import line | Edition used |
|---|---|---|---|---|---|---|---|---|---|
| 2014 | 8,913.6 | 2,465.9 | 1,399.8 | 0 | 202.1 | 864.0 | 11,379.5 | 468.5 | 2015 |
| 2015 | 8,365.8 | 4,636.1 | 3,054.3 | - | 277.8 | 1,304 | 13,001.9 | 130.8 | 2016 |
| 2016 | 8,051.4 | 6,379.6 | 4,360.5 | 102.3 | 330.1 | 1,586.7 | 14,431.0 | 439 | 2017 |
| 2017 | 9,346.9 | 6,194.7 | 4,228.3 | 297.0 | 344.3 | 1,325.1 | 15,541.6 | 891.1 | 2018 |
| 2018 | 9,657 | 5,788 | 4,328 | 226 | 287 | 947 | 15,445 | 808 | 2019 (revised) |
| 2019 | 10,210 | 5,877 | 4,357 | 152 | 116 | 1,251 | 16,087 | 175 | 2019 (preliminary) |
| 2020 | 11,007.0 | 6,052.3 | 3,341.1 | 225.1 | 988.2 | 1,497.9 | 17,059.3 | not printed | 2021 (revised) |
| 2021 | 10,949.0 | 6,614.0 | 3,832.7 | 352.0 | 988.3 | 1,441.0 | 17,563.0 | not printed | 2021 (preliminary) |
| 2022-2025 | none | none | | | | | none | | no national publication |

### Balance (GWh)

| Year | Generation | Imports | Consumption (sales) | Import source |
|---|---|---|---|---|
| 2014 | 11,379.5 | 468.5 | 9,709 | CBoS |
| 2015 | 13,001.9 | 130.8 | 10,490.7 | CBoS |
| 2016 | 14,431.0 | 439 | 11,795.5 | CBoS |
| 2017 | 15,541.6 | 891.1 | 12,984 | CBoS |
| 2018 | 15,445 | 808 | 12,911 | CBoS |
| 2019 | 16,087 | 175 | 13,251 | CBoS |
| 2020 | 17,059.3 | 1,329 | 13,990 | EAPP (374 Egypt + 955 Ethiopia) |
| 2021 | 17,563.0 | 1,596 | 13,699.4 | EAPP (492 Egypt + 1,104 Ethiopia) |

No exports are printed. Losses are not published.

### Trade (GWh, imports into Sudan)

| Year | Ethiopia (CBoS) | Ethiopia (EAPP) | Egypt (EAPP) | Ethiopia (EEP, FY starting that July) | Egypt (EEHC, FY starting that July) |
|---|---|---|---|---|---|
| 2014 | 468.5 | | | | |
| 2015 | 130.8 | | | | |
| 2016 | 439 | | | | |
| 2017 | 891.1 | | | | |
| 2018 | 808 | | | 501.7 | |
| 2019 | 175 | | | 585.99 | 125 |
| 2020 | | 955 | 374 | 1,109.77 | 489 |
| 2021 | | 1,104 | 492 | 1,052.7 | 505 |
| 2022 | | 882 | 506 | 690.17 | 532 |
| 2023 | | Q1-Q3 only: 400.9 | Q1-Q3 only: 388.8 | 271.64 | 532 |
| 2024 | | 126.5 | 220.9 | 17.49 | 216.2 |
| 2025 | | 0.6 | 421.6 | 0.0 | |

The 2023 Q1-Q3 and 2024-2025 annual values are our sums of published quarters. The Q2 and Q3 2023 tables do not print a direction; all other periods show flows into Sudan only.

### Capacity (MW)

| Date | Hydro | Thermal | Bioenergy | Solar | Other | Total | Source |
|---|---|---|---|---|---|---|---|
| end 2015 | 1,593 | 1,527 | 199 | 20 | | 3,330 | UNSD |
| end 2018 | 1,907 | 1,932 | 199 | 60 | | 4,098 | UNSD |
| end 2022 | 1,885 | 1,935 | 199 | (190, estimate) | | 4,209 | UNSD |
| 2023 | | | | | | 3,900 | EAPP PBS 2023 (planning base) |
| 2025 | 1,908 | 1,700 (steam 990, gas turbines 310, combined cycle 400) | | | 320 | 3,928 installed; 2,202 effective | EAPP website (Sudan's returns) |

All UNSD years are in SDN_capacity.csv. UNSD values flagged as estimates are left out.

### Peak

3,454 MW on 16 April 2022 (annual peak 2022 returned to EAPP), and 3,197 MW as the Q3 2022 quarterly peak. Both from the EAPP website. No other year is published.

### Tariffs

Schedule published on 12 March 2025, in SDG per kWh (printed per 100 kWh):

- Residential, successive slices: 40 (first 100 kWh), 50 (second 100), 60 (third 100), 60 (301-500), 65 (501-800), 70 (801-1,500), 75 (above 1,500). A 300 kWh month costs 15,000 SDG (our sum), or 50 SDG/kWh on average.
- Industrial: 50 (single rate).
- Unified (commercial and light load): 90. Agricultural: 20, 25 and 35 by volume. Schools 45. Private hospitals and universities 90.
- From 1 May 2026, residential: 70, 90 and 110 for the first three slices. Other categories not published.
- No fixed or demand charges are listed in the reports. Taxes are not stated.

## 5. Comparison with the explorer

### Generation (GWh)

| Year | Ember hydro | CBoS hydro | Ember oil | CBoS thermal | Ember solar | UNSD solar (main + autoproducer) | Ember bioenergy | UNSD autoproducer combustible |
|---|---|---|---|---|---|---|---|---|
| 2015 | 8,340 | 8,365.8 | 4,630 | 4,636.1 | 29 | 13 | 110 | 111 |
| 2016 | 8,050 | 8,051.4 | 6,380 | 6,379.6 | 37 | 18 | 120 | 120 |
| 2017 | 9,350 | 9,346.9 | 6,200 | 6,194.7 | 49 | 20 | 130 | 130 |
| 2018 | 9,660 | 9,657 | 6,600 | 5,788 | 76 | 20 | 120 | 122 |
| 2019 | 10,210 | 10,210 | 5,880 | 5,877 | 112 | 22 | 110 | 109 |
| 2020 | 11,010 | 11,007.0 | 6,050 | 6,052.3 | 160 | 28 | 110 | 108 (estimate) |
| 2021 | 10,950 | 10,949.0 | 6,610 | 6,614.0 | 205 | 27 | 110 | 107 (estimate) |
| 2022 | 11,800 | none | 4,740 | none | 270 | 125 | 110 | 89 |
| 2023 | 11,500 | none | 2,760 | none | 349 | 125 | 110 | 87 |
| 2024 | 11,500 | none | 3,000 | none | 423 | 125 | 110 | 87 (estimate) |

Findings:

- **2015-2021.** Ember follows the CBoS tables, rounded to 10 GWh (2015 hydro differs by 26 GWh). The only gap is 2018 thermal: Ember keeps the preliminary 6,598.4 GWh of the 2018 report. The 2019 report revised it to 5,788 GWh, so Ember is 812 GWh too high for 2018. The 2018 consumption was revised down in the same way (14,719 to 12,911 GWh).
- **2022-2024.** No national source exists. Ember's values cannot be checked. Its hydro is flat at 11,500 GWh in 2023 and 2024, which looks estimated. UNSD shows hydro 12,044 GWh in 2022 (not flagged), and 11,218 and 11,131 GWh in 2023 and 2024 (both flagged as estimates). UNSD thermal is 5,928 GWh in 2022 and 2,141 GWh in 2024 (not flagged), against Ember's 4,740 and 3,000.
- **Solar.** The national tables have no solar line. UNSD has 13 to 125 GWh. Ember has 29 to 423 GWh, three to ten times more. Ember's solar looks derived from capacity, not from reported output.
- **Bioenergy.** Ember's 110-130 GWh matches the UNSD autoproducer (sugar-mill) line. No national source publishes it.

### Imports and demand (GWh)

| Year | Ember net imports (demand minus generation) | National or EAPP imports | Ember demand | CBoS generation + imports |
|---|---|---|---|---|
| 2015 | 130 | 130.8 (CBoS) | 13,239 | 13,132.7 |
| 2016 | 440 | 439 (CBoS) | 15,027 | 14,870.0 |
| 2017 | 890 | 891.1 (CBoS) | 16,619 | 16,432.7 |
| 2018 | 800 | 808 (CBoS) | 17,256 | 16,253 |
| 2019 | 210 | 175 (CBoS); UNSD 207 (estimate) | 16,522 | 16,262 |
| 2020 | 730 | 1,329 (EAPP) | 18,060 | 18,388.3 |
| 2021 | 930 | 1,596 (EAPP) | 18,805 | 19,159.0 |
| 2022 | 880 | 1,388 (EAPP) | 17,800 | no generation data |
| 2023 | 650 | Q1-Q3 only: 789.7 (EAPP) | 15,369 | no generation data |
| 2024 | 800 | 347.5 (EAPP, our sum of quarters) | 15,833 | no generation data |

- Ember's demand includes its solar and bioenergy, which the national tables do not cover. That explains about 140-330 GWh a year.
- From 2020 Ember's imports are far from EAPP's. They are close to UNSD for 2021 and 2022 (993 and 882 GWh). UNSD's 882 GWh for 2022 equals the Ethiopia flow alone. So Ember (and UNSD) seem to leave out the Egypt link in 2022, and part of it in 2020-2021.
- For 2024, Ember's 800 GWh of net imports is more than twice the EAPP quarterly total of 347.5 GWh.

### EAPP flows in the explorer's trade file

The explorer's trade file (from data-source/raw/EAPP/eapp_interconnections.csv) shows Egypt 373.9, 492.2, 506.7, 483.0, 259.58 GWh and Ethiopia 955.2, 1,144.7, 881.9, 485.0, 188.01 GWh for 2020-2024.

- 2020 and 2022 agree with the bulletins.
- 2021 Ethiopia: the bulletins print 1,101 (Bulletin #3) and 1,104 (Bulletin #5), not 1,144.7.
- 2023: the bulletins give only Q1-Q3 (Egypt 388.8, Ethiopia 400.9 GWh). The file's 483.0 and 485.0 would mean Q4 2023 flows of 94.2 and 84.1 GWh; we could not check this.
- 2024: the four published quarters sum to 220.9 (Egypt) and 126.5 (Ethiopia), against 259.58 and 188.01 in the file. The file is 38.7 and 61.5 GWh higher. We do not know the file's source document.
- 2025 is now available: Egypt 421.6 GWh, Ethiopia 0.6 GWh. The Ethiopian link has carried almost nothing since Q1 2025.
- The mirror data differ a lot from the EAPP and CBoS figures, partly because of fiscal years. Egypt's EEHC prints 125 GWh for 2019/20 in that year's report (in-kind exchange excluded), while the chart in its 2023/2024 report shows 982 GWh of outgoing energy for 2019/2020 (noted by the Egypt review; the partner behind the 982 GWh is not clear). EEHC's 2023/24 value is identical to 2022/23 (532 GWh). Ethiopia's EEP prints 501.7 GWh for 2018/19, while the CBoS prints 808 (2018) and 175 (2019).

### Capacity

- Ember 2024: gas 810, oil 1,340, hydro 1,480, solar 190, bioenergy 200 (total 4,020 MW).
- **Hydro is too low in Ember.** UNSD has 1,885 MW (2020-2022) and EAPP 1,908 MW (2025). Ember is about 400 MW short.
- **"Gas" is wrong as a fuel.** Sudan has no natural gas. The 810 MW are gas turbines and combined-cycle units burning oil products. EAPP lists gas turbines 310 MW and combined cycle 400 MW, together 710 MW. They should sit under "Oil & Other Fossil", or under "Thermal".
- **Available against nameplate.** EAPP reports 3,928 MW installed and 2,202 MW effective in 2025. That is 56% available, as reported to EAPP. News reports quote lower figures (see doubts).

### Tariffs

The explorer shows 0.025 USD/kWh (residential) and 0.02 (industry), unsourced. The 2025 schedule gives 50 SDG/kWh on average for 300 kWh, and 50 SDG/kWh for industry. At CBoS quarter-end rates in 2025 (2,141.56 to 2,749.15 SDG/USD), that is 1.8 to 2.3 US cents. The explorer's values are of the right size but have no source, and the industrial one is a little too low compared with the residential one (they are equal in the schedule).

## 6. Open doubts

1. **2019 edition choice.** The 60th report (2020) prints 2019 thermal as 5,508.0 GWh and the total as 15,718.0, but its own parts add up to 5,876.0. We kept the 59th report (5,877 thermal, 16,087 domestic total), which is internally consistent. Its 2019 values are preliminary.
2. **2019 Ethiopian import of 175 GWh.** It is low compared with 808 (2018) and with the EAPP figure for 2020 (955). EEP's fiscal 2019/20 value is 585.99 GWh. The 2020 report dropped the import line, so the 175 was never revised.
3. **2021 consumption.** The cbos.gov.sd chapter file prints a total of 12,983 GWh. Its rows, including "other" 716.29, add up to 13,699.4, which the full laid-out report prints. We used 13,699.4.
4. **Two CBoS reports come from a staging server.** The 2020 report and the laid-out 2021 report are only at cbos01jo2022.dev2.dot.jo, which appears to host the bank's new website before launch. The 2021 chapter files are on cbos.gov.sd.
5. **Capacity snapshots rest on EAPP's unpublished workbooks.** The EAPP site cites country returns we cannot see. News reports quote other figures: 4,400 MW before the war and 1,100 MW in September 2026 (AP); about 2,500 MW before the war and 1,900 MW later (minister, as reported); about 3,000 MW of hydro and thermal "baseline" (Sudan Tribune, citing official data). None of these is an official publication; none is in the CSV.
6. **"Other 320 MW" in the EAPP capacity split** is not explained.
7. **Peak.** The two EAPP figures for 2022 differ (3,454 MW annual, 3,197 MW in Q3). The EAPP Power Balance Statement's 4.8 GW for 2023 is a projection; it is not in the CSV. The World Bank's 2019 diagnostic gives 3,146 MW (2018), excluding unmet demand. It is not an operator publication and is not in the CSV.
8. **Tariffs rest on news reports.** No official notice from the electricity company or ministry is online. The start date of the 2025 schedule is not printed, and the rates in force in January and February 2025 were not found. Whether VAT applies to bills is not stated.
9. **Exports to South Sudan (Renk).** Sudan's grid supplies Renk. No Sudanese, South Sudanese or EAPP document gives a volume. UNSD shows exports of 5 GWh (2015) and 6 GWh (2016) with no partner. The EAPP Power Balance Statement lists a 200 MW SDN-SSD link; other documents say 12 MW or 32 MW (see the South Sudan report).
10. **2022-2025.** Nothing official exists. If the explorer must show something for these years, only UNSD remains, and most of its 2023-2024 values are flagged as estimates.

## 7. Sources tried without result

- **Central Bureau of Statistics** (cbs.gov.sd): the domain does not resolve. The Internet Archive holds PDFs up to 2019; the latest summary is "Sudan in Figures 2016". Nothing covers 2017 or later (list saved as CBS_webarchive_cdx_pdf_list.txt).
- **Ministry of Energy and Oil, SETCO, SEDC, the thermal and hydro generation companies, the Electricity Regulatory Authority** (moe.gov.sd, sedc.com.sd, setco.gov.sd, era.gov.sd): the domains do not resolve or have broken certificates. The Internet Archive copy of sedc.com.sd is an empty page.
- **CBoS annual reports 2022 and 2023:** never completed, per the bank's 2023 report. The 2024 annual report has no electricity table (only GDP of "electricity, water and gas": -19.5% in 2023, +9.3% in 2024 at constant prices, Table (6-1), PDF p.101). The 2025 annual report is not online (404).
- **CBoS Economic and Financial Statistics Reviews 2025:** no electricity quantities. The foreign trade tables cite the Sudan Electricity Holding Company as a source but show no electricity line.
- **EAPP Quarterly Bulletins #1, #8 and #13:** not online (404). So Q4 2023 flows by link are missing.
- **Energy minister's statements** (SUNA via allAfrica, 2 June 2026): no figures.
- **GlobalPetrolPrices** (5 SDG/kWh residential, June 2025): not official and inconsistent with the 2025 schedule. Not used.
- **Official SEDC or ministry tariff notice** for 2025 or 2026: none found online.

## Exchange rate and taxes (tariff)


Access date for every source: 2026-12-20.

## Exchange rate (SDG per USD)

The Central Bank of Sudan (CBoS) has not published a 2025 annual average that we could find. Its 2025 annual report is not on its website (the latest annual report online is the 64th, for 2024). The rate is not stable. The bank publishes the weighted average rate of commercial banks and exchange bureaus at the end of each quarter:

| Date | SDG per USD | Source |
|---|---|---|
| End of March 2025 | 2,141.5554 | CBoS, Economic and Financial Statistics Review, Jan-Jun 2025, commentary "Exchange Rate", PDF p.6. File Eco_%26_fin_stat_review_Q1.pdf on cbos.gov.sd |
| End of June 2025 | 2,205.0542 | Same document, same page |
| End of September 2025 | 2,742.87 | CBoS, Economic and Financial Statistics Review, Jan-Sep 2025, commentary "Exchange Rate", PDF p.6 |
| End of December 2025 | 2,749.15 | CBoS, Economic and Financial Statistics Review, Jan-Dec 2025, commentary "Exchange Rate", PDF p.6 |

For context, the 2024 annual average in the regulated market was 1,602 SDG per USD, and the parallel market averaged 1,960. The rate at the end of 2024 was 2,073. Source: CBoS, 64th Annual Report 2024 (Arabic), section 3.2.2.2 "Exchange rate", Table (2-3) and text, PDF p.36-37 (printed p.30-31).

We do not compute a 2025 average from four quarter-end points. That would be an estimate.

URLs:

- https://cbos.gov.sd/sites/default/files/Eco_%26_fin_stat_review_Q1.pdf (saved as data-source/raw/SDN/CBOS_economic-and-financial-statistics-review-janjune-2025.pdf)
- https://cbos.gov.sd/sites/default/files/Economic%20Statistics%20Jan%20-Sep%202025..pdf (saved as data-source/raw/SDN/CBOS_economic-financial-statistics-review-jan-sep-2025.pdf)
- https://cbos.gov.sd/sites/default/files/Econ_stat_rview_2025.pdf, listed on https://cbos.gov.sd/en/content/economic-financial-statistics-review-jan-dec-2025 (saved as data-source/raw/SDN/CBOS_Econ_Fin_Stat_Review_Jan-Dec_2025.pdf)
- https://cbos.gov.sd/sites/default/files/%D8%A7%D9%84%D8%AA%D9%82%D8%B1%D9%8A%D8%B1%20%D8%A7%D9%84%D8%B3%D9%86%D9%88%D9%8A%20%D9%84%D9%84%D8%B9%D8%A7%D9%85%202024.pdf (saved as data-source/raw/SDN/CBOS_annual_report_2024_ar.pdf)

Tariffs in force in 2025 are in SDG. At the end-December 2025 rate, the 50 SDG/kWh industrial rate is about 1.8 US cents per kWh. This conversion is ours.

## Taxes

- **VAT law.** The Value Added Tax Act 2001, Article 14(1) as originally published, sets the rate at 15%. Source: Arabic text of the Act on mohamah.net (saved as data-source/raw/SDN/tax/mohamah_Sudan_VAT_Law_2001_text.html).
- **Current rate.** The Act has been amended several times. A tax-guide site reports that the Sudan Taxation Chamber said on 28 March 2026 that VAT is charged at a fixed rate of 17% (lookuptax.com, saved as data-source/raw/SDN/tax/lookuptax_sudan_vat.html). We did not find the amending act itself. Treat 17% as not confirmed from the law.
- **Electricity is not exempt.** The Taxation Chamber's VAT page lists the exempt goods and services (agricultural products, livestock, medicines, flour, bread, financial, insurance, education and medical services, and others). Electricity is not on the list, and Article 37 of the 2001 Act does not mention it either. Source: https://tax.gov.sd/en/value-added-tax-vat/ (saved as data-source/raw/SDN/tax/taxgov_en_value-added-tax-vat_2026-12-20.html; the Arabic page is saved as taxgov_ar_vat_2026-12-20.html).
- **Bills.** No published source says whether the electricity tariffs include VAT or any other levy. The tariff news reports do not mention taxes. The "taxes" column of SDN_tariffs.csv therefore says "not stated".
