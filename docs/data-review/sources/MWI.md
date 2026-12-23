# Malawi: official electricity statistics 2011-2025

**Decisions in the explorer (22 December 2026), where they differ from the text below:**

- Generation: the Digest's grid producers, 2015-2020 only; EGENCO's 2021-2024 figures are not shown (no national total). Demand equals generation (border trade not published by calendar year). Capacity stays Ember, with a note on the rental plant. No trade file, no peak.
- Tariff: prepaid domestic at 300 kWh, days-weighted (USD 0.0580). No industry figure: ET10 is time-of-use only.


All sources accessed 2026-12-22. Saved copies are under `data-source/raw/MWI/` in the repo. Paths below are relative to that folder.

## 1. Summary

| Block | Coverage | Source | Status |
|---|---|---|---|
| Generation by fuel, national grid | calendar 2012-2020 | Ministry of Energy, Digest of Malawi Energy Statistics 2020, Table 3.3 (main activity producers: EGENCO, IPPs, Aggreko) | Complete for 2012-2020. Nothing newer of this scope |
| Generation by station, EGENCO only | calendar 2013-2024 | Ministry of Finance, Annual Economic Report (AER) 2024 and 2025, Tables 7.2-7.3 (source line EGENCO) | Complete, but EGENCO only. IPP solar (about 100 MW from 2021-2024) and Aggreko diesel are not in it |
| Generation 2025 | none | none | Not published yet (AER 2026 not out) |
| Capacity | hydro 2011-2023; all fuels 2022, Sept 2023 (EGENCO), 2024 | AER Table 7.1 (ESCOM); Digest Table 3.4; SOE report 2024/25; National Energy Compact | Points, not a series, except hydro |
| Balance | calendar 2015-2022 (pieces); ESCOM years 2011-2023 | Digest; NSO Quarterly Statistical Bulletin; AER Table 7.1 | Imports only for 2020; losses only for 2020 |
| Trade | exports total 2011-2023; imports total 2020; Mozambique mirror 2023-2024 | AER Table 7.1 (ESCOM); Digest; Mozambique MIREME | No national import series and no partner split. No interconnector until MOMA (energised 8 August 2026, test flow only) |
| Peak | 2011-2023 | AER Table 7.1 (ESCOM) | Year basis and definition not stated; demand suppressed by load shedding |
| Tariffs 2025 | full year | ESCOM schedules of 1 Feb 2025 and 19 Jan 2026 (MERA-approved base tariff) | Complete. VAT treatment not stated in the schedules |
| FX and taxes | 2025 | RBM Financial and Economic Review; VAT Act; Energy Regulation Act | See `MWI_fx_tax.md` |

**Main findings.**

- **Ember repeats 2021 for hydro, oil and bioenergy in 2022-2024.** Hydro is 1,690 GWh every year from 2021 to 2024. EGENCO's own hydro was 2,166 (2021), 1,722 (2022), 1,987 (2023) and 2,150 GWh (2024). So Ember's hydro is 15-22% too low in 2021, 2023 and 2024. Oil is 80 GWh and bioenergy 50 GWh every year. The 22 December refresh changed only solar (from 2019; 116-237 GWh in 2021-2024) and demand.
- **Ember's oil and hydro split is wrong before 2021 too.** In 2018 Ember shows 1,420 GWh hydro and 330 GWh oil. The Digest shows 1,666.6 hydro and 162.4 diesel. In 2017 Ember shows no oil; the Digest shows 169.0 GWh of diesel (Aggreko and EGENCO). In 2020 Ember shows 10 GWh of oil against 198.2.
- **No official source gives IPP generation after 2020.** JCM Salima (60 MW, 2021), Golomoti (20 MW, 2022) and Serengeti (21 MW) solar, and Mulanje and Cedar hydro (11 MW), are counted in capacity but their output is not published. So the national total for 2021-2024 is not known from official sources. Ember's 2021-2024 solar cannot be checked.
- **Capacity.** Ember shows 130 MW of oil in 2019-2024. The Digest shows 53.3 MW of EGENCO diesel in 2022 and says Aggreko's 78 MW contract ended in March 2022. The National Energy Compact gives 52 MW of diesel for 2024. Ember's hydro (390 MW) and solar (100 MW) are close to the official 398 and 101 MW for 2024.
- **Trade.** Malawi was not interconnected until the Mozambique-Malawi line was energised on 8 August 2026 (5 MW test only, per the Ministry of Energy as reported in the press). Before that, trade was small cross-border supply to border towns: ESCOM exported 11-24 GWh a year, and imported small amounts from Mozambique and Zambia. The Comtrade record of Mozambique "importing" 181.6 GWh from Malawi in 2021 is not plausible: it is about 12 times ESCOM's total exports that year.
- **Tariffs.** ESCOM raised all tariffs by 16% on 1 February 2025 (second tranche of the MERA 2023-2027 base tariff). A household using 300 kWh a month on the prepaid domestic tariff paid 102.77 MWK/kWh from February 2025 (0.0587 USD/kWh at 1,750.21 MWK/USD), before any VAT.

## 2. Definitions and scope

**Fiscal years.** ESCOM's financial year ran July to June until June 2021. It then had a nine-month period from July 2021 to March 2022 (ESCOM financial statements, "nine-month period ended 31 March 2022"). Since then it runs April to March. EGENCO's monthly station data in the AER are by calendar month (January to December). The Digest is by calendar year. I did not convert any period.

**Generation, Digest (calendar 2012-2020).** Table 3.3 splits generation between:

- "Major Activity Producers (MAP), which are businesses whose main activity is to generate electricity, such as EGENCO". The text says diesel output comes "both from Aggreko plants and those run by EGENCO". The capacity table lists the IPPs (Mulanje Hydro from 2018). So MAP covers the grid: EGENCO, IPPs and the Aggreko rental plant. MAP hydro equals EGENCO hydro to 0.1 GWh in 2013-2018; in 2019 and 2020 it is 2.6 and 14.4 GWh higher, which fits Mulanje Hydro (8.2 MW from 2018).
- "Autoproducers", mainly sugar mills burning bagasse. The Digest says these values are estimates: bagasse output was "estimated based on NSO data for sugar production", and the other autoproducer values "were made for 2020 and repeated for 3 prior years". Following the review rules, I kept them out of the CSV and show them only in section 4.1.
- The source does not say whether generation is gross or sent out.

**Generation, EGENCO (calendar 2013-2024).** AER Table 7.3 gives each EGENCO station in kWh: hydro (Nkula A, Nkula B, Tedzani I & II, III, IV, Kapichira, Wovwe), grid diesel (Kanengo, Lilongwe A, Luwinga, Mapanga) and the island stations of Likoma and Chizumulu (diesel, and solar from 2020). It excludes all IPPs, Aggreko and autoproducers. Table 7.2 gives the same stations by month for one year, with the island diesel and solar split. In the CSV:

- Hydro and grid diesel are sums of station rows.
- For 2023 and 2024 the island diesel and solar come from the monthly Table 7.2 sums. They match the annual rows exactly (Likoma 2024: 661,380 + 988,119 = 1,649,499 kWh).
- For 2016-2022 the island stations are under "Other", because the annual table does not split diesel and solar.
- The table prints no total; the Total is my sum of the station rows.

**Fuel labels.** Hydro: hydro plants. Oil & Other Fossil: "Diesel" (EGENCO diesel and Aggreko). Solar: "Solar". Bioenergy (capacity only): "Bagasse" (Dwangwa sugar mill). Other: island stations without split (generation), "Other autoproducers, Mixed" (capacity).

**Capacity.** The Digest gives "Net capacity (MW)" of plants operating during 2022. The SOE report gives EGENCO's installed capacity "connected to the national grid" as of September 2023. The Energy Compact gives "2024 Installed" without a date. The AER row "Installed Hydro Capacity (MW)" (ESCOM) does not say which plants it covers.

**Balance and consumption.** AER Table 7.1 (ESCOM) gives "Energy generation", sales by category and "Export". Its "Total Consumption" equals domestic + general + "Energy demand" + export in 2011-2015, 2017 and 2021, so it includes exports; other years do not add up. The NSO bulletin gives calendar "Production" (it equals EGENCO's total in 2021) and ESCOM "Sales". The Digest gives final consumption by sector, which includes autoproducers' own use. Losses are only published in the 2020 energy balance.

**Trade.** All trade before August 2026 was low-voltage or distribution-level supply to border towns, with the physical neighbour. Zambia's regulator says Lundazi and Chama were "previously supplied through low voltage power imports from ... ESCOM" (ERB Energy Sector Report 2020) and that Zambia "continued to import low voltage electricity for the border towns namely, Lundazi and Chama from ESCOM of Malawi" (ERB Energy Sector Report 2021). Mozambique's statistics list imports from "Vilas Fronteiricas com Malawi" (Calomue, Biribiri, Lizulu, Tsangano) and exports to Malawi. There is no wheeling. The Ministry of Energy's web page says "27MW is imported through Mozambique-Malawi cross boarder and Zambia-Malawi cross boarder (7MW and 20MW respectively)". ESCOM's accounts list "Imported hydro" among purchase costs and "imports from Zambia and Mozambique from cross boarder trading" (MWK 1.90 billion in the nine months to March 2022; 3.45 billion in FY 2022/23; 4.67 billion in FY 2023/24), but give no volumes.

**Peak.** "Maximum (Peak) Demand (MW)" from ESCOM, in AER Table 7.1. Not stated: gross or net, the year basis, date and time. ESCOM and Power Market Limited told MERA in 2022: "It is difficult currently to determine true peak demand due to the load shedding being undertaken in the country. Peak demand has been suppressed for a number of years." So these are peaks served under load shedding.

## 3. Sources

### 3.1 Ministry of Finance and Economic Affairs (saved under `MOF/`)

| Document | URL | Saved as | Used |
|---|---|---|---|
| Annual Economic Report 2025 (Budget Document No. 2) | https://finance.gov.mw/documents/uploads/2026-01/Annual%20Economic%20Report%202025.pdf | `MOF/Annual Economic Report 2025.pdf` | Table 7.1 PDF p.109 (printed 106); Table 7.2 (Jan-Dec 2024) PDF p.110 (107); Table 7.3 (2015-2024) PDF p.111 (108); section 7.1.4 and Table 7.4 (tariffs) PDF p.113 (110); MOMA and Zambia interconnector text PDF p.126 |
| Annual Economic Report 2024 | https://finance.gov.mw/documents/uploads/2026-01/Doc%202_Annual%20Economic%20Report%202024.pdf | `MOF/Doc 2_Annual Economic Report 2024.pdf` | Table 7.1 (2011-2022) PDF p.107 (104); Table 7.2 (Jan-Dec 2023) PDF p.108 (105); Table 7.3 (2013-2023) PDF p.109 (106) |
| 2024/25 Consolidated Report for State Owned Enterprises in Malawi (December 2025) | https://finance.gov.mw/documents/uploads/2025-12/2024-2025%20SOE%20Consolidated%20Report.pdf | `MOF/2024-2025 SOE Consolidated Report.pdf` | section 4.3 EGENCO profile, PDF p.94 (89): 441.55 MW as of September 2023 |

### 3.2 Ministry of Energy (saved under `MOE/`)

- **Digest of Malawi Energy Statistics 2020** (January 2023). Original link https://energy.gov.mw/download/30/miscellaneous-documents/2461/digest-of-malawi-energy-statistics-2020 now returns 404. Internet Archive capture of 19 January 2025: https://web.archive.org/web/20250119193615/http://www.energy.gov.mw/download/30/miscellaneous-documents/2461/digest-of-malawi-energy-statistics-2020. Saved as `MOE/wayback_20250119_digest-of-malawi-energy-statistics-2020.pdf`. Used: Table 2.1 energy balance PDF p.18 (printed 5); imports and exports text PDF p.13 (3); Table 3.3 generation PDF p.26 (11); text PDF p.27 (12); Table 3.4 capacity PDF p.28 (13); Table 3.5 consumption PDF p.31 (16); data sources section 5.2.3-5.2.4 PDF pp.43-44 (28-29); conversion factors PDF p.47 (32).
- **Web page "Statistics"**, https://energy.gov.mw/statistics/, saved as `MOE/moe_statistics_page_20261222.html` (capacity "as of 2023", JCM 80 MW, Serengeti 21 MW, imports 27 MW). Also `MOE/moe_energy-demand-supply_20261222.html` (outdated: "351 MW").

### 3.3 National Statistical Office (saved under `NSO/`)

- **Quarterly Statistical Bulletin September 2023**, Table 3.2 "Electricity Production and Sales", PDF p.20 (printed 11): calendar 2021 and 2022, monthly January 2021 to March 2023. https://nsomalawi.mw/download/7524/6205/ (page https://nsomalawi.mw/bulletin/quarterly-statistical-bulletin-september-2023/). Saved as `NSO/Quarterly_Statistical_Bulletin_September_2023.pdf`.
- **Statistical Yearbook 2023**, https://nsomalawi.mw/download/7188/7189/, saved as `NSO/Statistical_Year_Book_2023.pdf`. Chapter 10 has consumers and units sold to 2019 only. Not used.

### 3.4 ESCOM (saved under `ESCOM/`)

- Tariff schedule "with effect from 1st February 2025": https://www.escom.mw/wp-content/uploads/2024/01/Copy-of-Revised-Tariff-Schedules-February-2025-WEB-002.pdf, saved as `ESCOM/Copy-of-Revised-Tariff-Schedules-February-2025-WEB-002.pdf` (old and new rates).
- Tariff schedule "with effect from 19th January 2026": https://www.escom.mw/download/current-electricity-tariff-schedule-copy-january-2026/ (from https://www.escom.mw/tariffs-and-charges/), saved as `ESCOM/REVISED-ELECTRICITY-TARIFF-SCHEDULE_COPY-JANUARY-2026.pdf`.
- Tariffs page: current (`ESCOM/escom_tariffs-and-charges_20261222.html`) and Internet Archive capture of 9 July 2025 (https://web.archive.org/web/20250709200543/https://www.escom.mw/tariffs-and-charges/, `ESCOM/wayback_20250709_escom_tariffs-and-charges.html`).
- Audited financial statements, years to 31 March 2020-2025, from https://www.escom.mw/annual-reports/ (for example https://www.escom.mw/wp-content/uploads/2026/12/2024%20Audited%20Financial%20Statements.pdf). Saved as `ESCOM/20xx Audited Financial Statements.pdf`. Used: 2022 statements (nine months to 31 March 2022) note 18 cost of sales PDF p.47; 2024 statements note 5.2.4 PDF p.33 (VAT and levies) and note 18 PDF p.48. The 2020, 2021, 2023 and 2025 files are scans without a text layer; I did not use them.
- News posts: "Unpacking EGENCO, ESCOM Roles and Future Forecast" (10 July 2025), https://www.escom.mw/unpacking-egenco-escom-roles-and-future-forecast/, saved as `ESCOM/escom_2025-07-10_unpacking-egenco-escom-roles-and-future-forecast.html`; "MOMA Project to Ease Load Shedding, Minister" (9 December 2025), https://www.escom.mw/moma-project-to-ease-load-shedding-minister/, saved as `ESCOM/escom_2025-12-09_moma-project-to-ease-load-shedding-minister.html`; MOMA project page `ESCOM/escom_moma_page_20261222.html`.

### 3.5 MERA (saved under `MERA/`)

- "The 2023-2027 Electricity Base Tariff Determination" (1 September 2023). Internet Archive copy of ESCOM's link: https://web.archive.org/web/20231203031937/https://www.escom.mw/documents/Detailed%202023-2027%20Electricity%20Base%20Tariff%20Determination%20Final%20%201%20September%2023%20a1.pdf, saved as `MERA/wayback_20231203_Detailed_2023-2027_Electricity_Base_Tariff_Determination_Final_1_September_23_a1.pdf`. Section 5.8 levies PDF p.8; summary table PDF p.11.
- "2022-26 Electricity Base Tariff Application" (MERA post, 15 August 2022), https://mera.mw/2022/08/15/2022-26-electricity-base-tariff-application/, saved as `MERA/mera_2022-08-15_2022-26-electricity-base-tariff-application.html` (section 3.1.1 on suppressed peak demand).
- "MERA Moderates Implementation of a New Electricity Base Tariff" (4 September 2023), https://mera.mw/2023/09/04/mera-moderates-implementation-of-a-new-electricity-base-tariff/, saved as `MERA/mera_2023-09-04_...html`.

### 3.6 Other government documents

- National Energy Compact for Malawi (Mission 300, 2025), FAOLEX copy https://faolex.fao.org/docs/pdf/mlw248392.pdf, saved as `OTHER/mlw248392.pdf`. Section 3.1.1 PDF p.20 (printed 13); Annex I PDF p.36 (29).
- Laws, saved under `LAW/`: Energy Regulation Act 2004 with the levy By-laws (from EGENCO's and MERA's sites); Rural Electrification Act 2004; Value Added Tax (Amendment) (No. 2) Act, 2025 (Act No. 37 of 2025). Details in `MWI_fx_tax.md`.
- Reserve Bank of Malawi, saved under `RBM/`: Financial and Economic Review Vol. 60 No. 4 (2025); December 2025 Monthly Economic Review. Details in `MWI_fx_tax.md`.

### 3.7 Mirror data from the neighbours' reviews

- Mozambique, MIREME, "Relatorio Estatistico de Energia 2024", Quadro 3.4.1 (PDF p.37) and Quadro 3.5.1 (PDF p.39); and "Relatorio Estatistico de Energia 2022-2023", Quadro 3.4.1 and Grafico 3.4.1 (PDF pp.39-40) and Quadro 3.5.1 (PDF p.41). Files `data-source/raw/MOZ/MIREME/` (URLs in the Mozambique report).
- Zambia, Energy Regulation Board, Energy Sector Report 2020 (PDF pp.56-57) and 2021 (PDF p.62), files `data-source/raw/ZMB/ERB/esr2020.pdf` and `esr2021.pdf` (URLs in the Zambia report).

## 4. The series

### 4.1 Generation, calendar (GWh), `MWI_generation.csv`

**National grid (Digest Table 3.3, main activity producers).**

| Year | Hydro | Diesel | Solar | Total MAP | Autoproducers (estimates, not in CSV) | Overall total |
|---|---|---|---|---|---|---|
| 2012 | 1,877.1 |  |  | 1,877.1 | 148.2 (biomass) | 2,025.3 |
| 2013 | 1,864.5 |  |  | 1,864.5 | 106.0 | 1,970.5 |
| 2014 | 1,969.5 |  |  | 1,969.5 | 106.3 | 2,075.8 |
| 2015 | 1,952.3 |  |  | 1,952.3 | 140.1 | 2,092.4 |
| 2016 | 1,850.6 | 5.6 |  | 1,856.2 | 133.4 | 1,989.6 |
| 2017 | 1,807.3 | 169.0 |  | 1,976.3 | 147.9 (biomass 130.8) | 2,124.2 |
| 2018 | 1,666.6 | 162.4 |  | 1,829.0 | 115.2 (biomass 98.1) | 1,944.2 |
| 2019 | 1,756.2 | 197.0 |  | 1,953.2 | 89.0 (biomass 71.9) | 2,042.2 |
| 2020 | 1,862.0 | 198.2 | 0.2 | 2,060.3 | 126.1 (biomass 109.0) | 2,186.4 |

Autoproducers in 2017-2020 also include hydro 3.4, diesel 11.8, solar 0.1 and petrol 1.8 GWh, the same each year.

**EGENCO plants only (AER Table 7.3; 2023-2024 island split from Table 7.2).**

| Year | Hydro | Diesel (grid; islands from 2023) | Solar (islands) | Islands, not split | Total |
|---|---|---|---|---|---|
| 2013 | 1,864.5 |  |  |  | 1,864.5 |
| 2014 | 1,969.5 |  |  |  | 1,969.5 |
| 2015 | 1,952.3 |  |  |  | 1,952.3 |
| 2016 | 1,850.6 | 4.6 |  | 0.6 | 1,855.8 |
| 2017 | 1,807.3 | 9.1 |  | 1.1 | 1,817.5 |
| 2018 | 1,666.6 | 15.1 |  | 1.1 | 1,682.8 |
| 2019 | 1,753.6 | 30.1 |  | 1.0 | 1,784.6 |
| 2020 | 1,847.6 | 17.3 |  | 1.0 | 1,865.9 |
| 2021 | 2,166.5 | 9.8 |  | 1.4 | 2,177.7 |
| 2022 | 1,722.1 | 10.4 |  | 1.5 | 1,734.0 |
| 2023 | 1,987.2 | 12.9 | 1.2 |  | 2,001.3 |
| 2024 | 2,150.3 | 9.6 | 1.0 |  | 2,160.9 |

The 2013-2018 EGENCO hydro equals the Digest's MAP hydro, so the two sources share data. 2022 is low because Kapichira (129.6 MW) was destroyed by Tropical Storm Ana on 24 January 2022 and resumed in April 2023 (AER 2024, PDF p.108): Kapichira gave 31.3 GWh in 2022 against 803.0 in 2021. Nkula A shows only 9.1 GWh in 2017 (116.8-221.5 in other years); both editions print it.

NSO's calendar "Production" is 2,177.6 GWh (2021) and 1,759.5 GWh (2022). The 2021 value equals EGENCO's total; the 2022 value is 25.5 GWh higher than EGENCO's 1,734.0.

### 4.2 Capacity (MW), `MWI_capacity.csv`

| Reference | Hydro | Diesel | Solar | Bioenergy | Other | Total | Source |
|---|---|---|---|---|---|---|---|
| ESCOM, 2011-2013 | 285.85 |  |  |  |  |  | AER 2024 Table 7.1 |
| ESCOM, 2014-2019 | 351 |  |  |  |  |  | AER Table 7.1 |
| ESCOM, 2020 | 369 |  |  |  |  |  | AER 2025 Table 7.1 |
| ESCOM, 2021-2022 | 401.85 |  |  |  |  |  | AER 2025 Table 7.1 |
| ESCOM, 2023 | 467.05 (printed "467,05") |  |  |  |  |  | AER 2025 Table 7.1 |
| Plants operating in 2022 (net) | 401.4 | 53.3 | 81.3 | 18.0 | 17.0 | 570.9 | Digest Table 3.4 |
| EGENCO, Sept 2023 (grid) | 390.15 | 51.4 |  |  |  | 441.55 | SOE report 2024/25 |
| 2024 installed (grid) | 398 | 52 | 101 | 0 |  | 551 (text: 550) | Energy Compact |

The 2022 fuel figures are sums of the Digest's plant rows: EGENCO hydro 390.2, IPP Mulanje 8.2 and Cedar 3.0; EGENCO diesel 53.3 (including Likoma 1.2 and Chizumulu 0.7); solar EGENCO islands 1.3, JCM Salima 60.0, Golomoti 20.0; autoproducers Dwangwa bagasse 18.0 and other 17.0. Aggreko (78.0 MW, from 2017) is listed but excluded because its contract ended in March 2022. Grid only (EGENCO + IPP) is 535.9 MW. The Ministry of Energy's web page (as of 2023) gives EGENCO hydro 390.15, Mulanje 8.2, JCM solar 80, Serengeti 21, EGENCO island solar 1.3 and EGENCO thermal 53.7 MW; I did not put it in the CSV because its "total installed capacity of approximately 398.39 MW" counts hydro only.

### 4.3 Balance (GWh), `MWI_balance.csv`

ESCOM data (AER Table 7.1); year basis not stated:

| Year | Generation | Export | Domestic sales | General | "Energy demand" | Total consumption (incl. export) |
|---|---|---|---|---|---|---|
| 2011 | 1,871.88 | 19.08 | 593.85 | 250.43 | 612.23 | 1,475.59 |
| 2012 | 1,911.51 | 21.1 | 596.10 | 244.47 | 604.88 | 1,466.52 |
| 2013 | 1,828.2 | 23.82 | 577.65 | 214.96 | 613.82 | 1,429.68 |
| 2014 | 1,906.51 | 23.62 | 614.20 | 183.26 | 639.27 | 1,460.35 |
| 2015 | 1,975.02 | 21.85 | 699.03 | 150.30 | 620 | 1,491.18 |
| 2016 | 1,976.99 | 24.43 | 766.3 | 117.4 | 620 | 1,854.82 |
| 2017 | 1,808.64 | 20.43 | 693.33 | 62.2 | 552.84 | 1,328.8 |
| 2018 | 1,792 | 19.3 | 642.6 | 156.6 | 620 | 1,477 |
| 2019 | 1,887 | 19.9 | 568.2 | 292.5 | 620 | 1,576 |
| 2020 | 1,826 | 18.94 | 643.5 | 289.3 | 620 | 1,587 |
| 2021 | 2,171.3 | 15.29 | 644.03 | 334.02 | 745.91 | 1,739 |
| 2022 | 2,240.5 | 20.87 | 773.23 | 364.34 | 796.5 | 2,151.3 |
| 2023 | 2,342.53 | 11.3 | 910.75 | 477.83 | 821.54 | 2,242.09 |

The AER text says ESCOM sold 1,739 GWh in FY 2021/22, 2,151.3 in FY 2022/23 and 2,242.09 in FY 2023/24, so the last three columns are financial years.

Calendar, other sources:

| Year | Generation | Imports | Exports | Consumption | Losses | Source |
|---|---|---|---|---|---|---|
| 2015 | 2,092.4 |  |  |  |  | Digest (overall, incl. autoproducer estimates) |
| 2016 | 1,989.6 |  |  | 1,607.3 |  | Digest |
| 2017 | 2,124.2 |  |  | 1,575.4 |  | Digest |
| 2018 | 1,944.2 |  |  | 1,473.7 |  | Digest |
| 2019 | 2,042.2 |  |  | 1,695.4 |  | Digest |
| 2020 | 2,186.4 | 10.5 (0.9 kToe) | 19.8 (1.7 kToe) | 1,817.4 | 381.5 (32.8 kToe) | Digest |
| 2021 | 2,177.6 (EGENCO scope) |  |  | 1,784.7 (sales) |  | NSO |
| 2022 | 1,759.5 |  |  | 1,671.5 (sales) |  | NSO |

The 2020 kToe values are converted with the Digest's own factor, 1 GWh = 0.08598 kToe.

### 4.4 Trade (GWh), `MWI_trade.csv`

| Period | Partner | Imports | Exports | Type | Source |
|---|---|---|---|---|---|
| ESCOM years 2011-2023 | TOTAL |  | 19.08, 21.1, 23.82, 23.62, 21.85, 24.43, 20.43, 19.3, 19.9, 18.94, 15.29, 20.87, 11.3 | national | AER Table 7.1 |
| 2020 | TOTAL | 10.5 | 19.8 | national | Digest Table 2.1 (imports compiled from Comtrade and Zambia ERB) |
| 2023 | Mozambique | 3.118 | 1.033 | mirror | MIREME 2022-2023 |
| 2024 | Mozambique | 73.435 | 1.626 | mirror | MIREME 2024 |

No national source publishes imports by year or any partner split. The Zambia side is known only qualitatively (ESCOM supplies Lundazi and Chama; the Ministry of Energy cites 20 MW of import capacity from Zambia).

**MOMA.** The 218 km, 400 kV line from Matambo (Tete, Mozambique) to Phombeya (Balaka, Malawi) was meant to bring 50 MW (ESCOM, 9 December 2025, target February 2026). The Secretary for Energy, Elvis Thodi, said the line "was successfully hot-commissioned and energized on August 8, 2026", with a symbolic 5 MW import to test metering (Nyasa Times via AllAfrica, 1 September 2026, https://allafrica.com/stories/202609010017.html). Commercial trade awaited tariff talks. I found no ESCOM or Ministry release and no published volumes after that. This is outside the 2015-2025 window anyway.

### 4.5 Peak (MW), `MWI_peak.csv`

| Year | 2011 | 2012 | 2013 | 2014 | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MW | 277.75 | 277.88 | 279.73 | 323.91 | 335.26 | 328.26 | 322.56 | 317 | 299.6 | 348.53 | 329.65 | 368.02 | 375.69 |

Source: ESCOM in AER Table 7.1 (2011-2014 from AER 2024; same values for 2015-2022 in both editions). Suppressed by load shedding. Not used as peaks, for lack of a definition: ESCOM's July 2025 statement that "the current total demand for power is between 400 and 500 MW of which on average EGENCO supplies 350", and press reports of daily evening peaks forecast by ESCOM (about 390-415 MW in late 2025).

### 4.6 Tariffs (MWK/kWh), `MWI_tariffs.csv`

The 2023-2027 base tariff (MERA, 1 September 2023) raises the average tariff in four tranches: 18% (1 September 2023), 16%, 12% and 9%. MERA also raised tariffs by 40.92% under the Automatic Tariff Adjustment Formula in December 2023, after the 9 November 2023 devaluation; "Government directed that all domestic customers be exempted" (AER 2025, PDF p.113). The 16% tranche, due 1 September 2024, took effect on 1 February 2025 "across all customer categories", moving the average from 173.70 to 201.49 MWK/kWh. The 12% tranche took effect on 19 January 2026.

| Category | Until 31 Jan 2025 | 1 Feb 2025 to 18 Jan 2026 | From 19 Jan 2026 |
|---|---|---|---|
| **ET1 Domestic, prepaid, single phase: first 50 kWh** | 61.50 | **71.35** | 79.90 |
| **ET1: above 50 kWh** | 94.00 | **109.05** | 122.25 |
| ET1 fixed charge | nil | nil | nil |
| ET2 Domestic, postpaid: first 50 / above 50 kWh | 54.40 / 89.00 | 63.10 / 103.25 | 70.70 / 115.65 |
| ET2 fixed charge (left out), MWK/month | 6,900 | 8,000 | 8,960 |
| **ET10 Maximum demand, medium voltage (11 or 33 kV): standard** | 96.55 | **112.00** | 125.45 |
| ET10 on-peak / off-peak | 237.45 / 70.20 | 275.45 / 81.45 | 308.50 / 91.20 |
| ET10 capacity charge / demand charge (left out), MWK/kVA/month | 6,300 / 17,192.25 | 7,300 / 19,950 | 8,176 / 22,344 |

A household using 300 kWh a month is billed in successive blocks: 50 kWh at the first rate and 250 kWh at the second. From 1 February 2025 that is 30,830 MWK, or 102.77 MWK/kWh (0.0587 USD/kWh at 1,750.21). In January 2025 it was 88.58 MWK/kWh (0.0506 USD). Most domestic customers are prepaid (MERA: about 95% of customers migrated to prepaid meters). For industry, ET10 has no single energy rate: standard hours are 12:00-17:00 on weekdays, on-peak 05:00-12:00 and 17:00-21:00 on weekdays, off-peak the rest. The standard rate was 112.00 MWK/kWh (0.0640 USD) from 1 February 2025. Levies are inside these rates. VAT (16.5% in 2025) is charged on sales, but the schedule does not say whether the rates include it. See `MWI_fx_tax.md`.

## 5. Comparison with the explorer

### 5.1 Generation (Ember, `public/data/supply/MWI.json`, refresh of 22 December 2026)

| Year | Official total | Basis | Ember total | Ember vs official | Official hydro / Ember hydro | Official diesel / Ember oil | Ember solar | Ember bioenergy |
|---|---|---|---|---|---|---|---|---|
| 2015 | 1,952.3 | MAP | 2,170 | +11% | 1,952.3 / 1,960 | none / 130 | 30 | 50 |
| 2016 | 1,856.2 | MAP | 2,150 | +16% | 1,850.6 / 1,940 | 5.6 / 130 | 30 | 50 |
| 2017 | 1,976.3 | MAP | 1,910 | -3% | 1,807.3 / 1,820 | 169.0 / 0 | 40 | 50 |
| 2018 | 1,829.0 | MAP | 1,810 | -1% | 1,666.6 / 1,420 | 162.4 / 330 | 10 | 50 |
| 2019 | 1,953.2 | MAP | 1,807 | -7% | 1,756.2 / 1,670 | 197.0 / 70 | 17 | 50 |
| 2020 | 2,060.3 | MAP | 1,790 | -13% | 1,862.0 / 1,680 | 198.2 / 10 | 50 (official 0.2) | 50 |
| 2021 | 2,177.7 | EGENCO only | 1,936 | (-11%) | 2,166.5 / 1,690 | 9.8 / 80 | 116 | 50 |
| 2022 | 1,734.0 | EGENCO only | 2,022 | (+17%) | 1,722.1 / 1,690 | 10.4 / 80 | 202 | 50 |
| 2023 | 2,001.3 | EGENCO only | 2,053 | (+3%) | 1,987.2 / 1,690 | 12.9 / 80 | 233 | 50 |
| 2024 | 2,160.9 | EGENCO only | 2,057 | (-5%) | 2,150.3 / 1,690 | 9.6 / 80 | 237 | 50 |

What the differences come from, where the sources allow:

- **Hydro.** Ember matches the official hydro within 1% in 2015 and 2017. It is 5% high in 2016, and 5-15% low in 2018-2020. From 2021 it holds 1,690 GWh flat, while EGENCO alone produced 1,722-2,166 GWh. Ember also misses the 2022 Kapichira outage and the 2023-2024 recovery.
- **Oil.** Ember's oil bears no relation to the official diesel. The Digest shows about 160-200 GWh a year in 2017-2020, mostly the Aggreko rental plant. Ember shows 0 in 2017 and 10 in 2020, but 130 in 2015-2016 when the Digest shows no MAP diesel. From 2021 Ember shows 80 GWh a year. EGENCO's diesel was 9.6-12.9 GWh; Aggreko's output in 2021 and early 2022 is not published.
- **Solar and bioenergy.** Ember's 10-50 GWh of solar in 2015-2020 has no official counterpart: the Digest has 0.2 GWh of grid solar in 2020 and 0.1 GWh of autoproducer solar. Ember's 2021-2024 solar is plausible for JCM, Golomoti and Serengeti (about 100 MW), but no official figure exists. Ember's bioenergy (50 GWh every year) is below the Digest's own estimates for sugar-mill bagasse (72-140 GWh in 2015-2020), which are autoproducers' own use.
- **Demand.** Ember's demand is its generation minus exactly 20 GWh every year. ESCOM's exports were 11-24 GWh, and imports existed (10.5 GWh in 2020 per the Digest; 73.4 GWh from Mozambique in 2024 per Mozambique). So Ember's demand errors are its generation errors.

### 5.2 Capacity (official / Ember, MW)

| Year | Hydro | Oil | Solar | Bioenergy | Note |
|---|---|---|---|---|---|
| 2015-2019 | 351 (ESCOM) / 370 | not published / 30-130 | 0 / 0 | not published / 20 | Aggreko 78 MW from 2017 (Digest) |
| 2020 | 369 / 370 | not published / 130 |  / 0 | / 20 | EGENCO island solar 1.3 MW from 2020 (Digest) |
| 2021 | 401.85 / 390 | / 130 | / 60 | / 20 | JCM Salima 60 MW (Digest: 2021) |
| 2022 | 401.4 / 390 | 53.3 / 130 | 81.3 / 100 | 18.0 + 17.0 mixed / 20 | Digest; Aggreko ended March 2022 |
| 2023 | 390.15 EGENCO only / 390 | 51.4 / 130 | / 100 |  / 20 | SOE report, Sept 2023 |
| 2024 | 398 / 390 | 52 / 130 | 101 / 100 | 0 / 20 | Energy Compact |

Ember keeps about 78 MW of oil (the Aggreko plant) after its contract ended in March 2022. Ember's 2022 solar (100 MW) is 19 MW above the Digest's 81.3 MW for plants operating in 2022; Serengeti (21 MW) is not in the Digest table.

### 5.3 Trade (Comtrade)

- The explorer has no trade file for Malawi.
- The explorer's Mozambique file (`public/data/trade/MOZ.json`, Comtrade, Mozambique as reporter) shows imports from Malawi of 181.6 GWh in 2021 and 3.8 GWh in 2022. ESCOM's total exports were 15.29 GWh (FY 2021/22) and 20.87 GWh (FY 2022/23). Mozambique's own statistics show imports from Malawi of 1.033 GWh (2023) and 1.626 GWh (2024). The 2021 Comtrade value is about 12 times Malawi's total exports. Its declared value (USD 245,317 for 181.55 GWh, about USD 0.0014/kWh) also points to a unit error. It should not be shown.
- Malawi's own Comtrade declarations (raw files `data-source/raw/COMTRADE/MWI_*.json`, not in the explorer) give exports of 18.07 GWh in 2015 (Zambia 11.21, Mozambique 6.86) and 9.33 GWh in 2018 (Zambia), and imports of 54.99 GWh in 2019 (Zambia 49.28, Mozambique 5.72). ESCOM's exports were 21.85 (2015) and 19.3 GWh (2018).
- Mozambique's exports to Malawi jump from 3.118 GWh (2023) to 73.435 GWh (2024) in the MIREME tables. The 2024 value is about 8 MW on average, close to the "7MW" of Mozambique cross-border supply on the Ministry of Energy page; the 2023 value looks low. Not explained.

### 5.4 Tariffs

The explorer shows 0.072 USD/kWh (residential) and 0.06 (industrial), unsourced. The official 2025 values are 0.0587 USD/kWh for a 300 kWh prepaid household (from 1 February; 0.0684 if 16.5% VAT is added) and 0.0640 USD/kWh for the ET10 standard rate.

## 6. Open doubts

1. **No national generation total after 2020.** EGENCO's station data cover 2021-2024, but IPP output (JCM Salima, Golomoti, Serengeti solar; Mulanje and Cedar hydro) and Aggreko's last months are not published by any source I found. The ESCOM "Energy generation" row in AER Table 7.1 (2,171.3, 2,240.5 and 2,342.53 GWh for the 2021-2023 columns) may be energy bought from all producers by financial year, but the AER does not say so.
2. **AER Table 7.1 is internally inconsistent.** "Energy demand" is exactly 620 GWh in six years. "Total consumption" equals the sum of its parts (within 0.6 GWh) in 2011-2015, 2017 and 2021, but not in 2016, 2018-2020, 2022 and 2023 (2016: 1,854.82 printed against a sum of 1,528.13). Installed hydro jumps to "467,05" MW in 2023. The year basis of the columns before 2021 is not stated.
3. **Fiscal versus calendar.** ESCOM's sales of 1,739 GWh are called FY 2021/22 in the AER, but ESCOM's FY 2021/22 was a nine-month period (July 2021 to March 2022). NSO's calendar sales were 1,784.7 GWh in 2021 and 1,671.5 in 2022.
4. **NSO 2022 production** (1,759.5 GWh) is 25.5 GWh above EGENCO's AER total (1,734.0). NSO 2021 equals EGENCO exactly. The cause is not stated.
5. **Nkula A 2020** is 124,424,800 kWh in AER 2025 and 123,424,800 in AER 2024. I used AER 2025. **Nkula A 2017** is 9.1 GWh in both editions and in the Digest, far below other years; not explained.
6. **Autoproducers.** The Digest's sugar-mill and other autoproducer generation (72-148 GWh a year) are Ministry estimates. I left them out of the CSV. If the explorer wants a national total including own use, only the Digest's overall total exists (2012-2020).
7. **Imports.** The only national import figure (2020, 0.9 kToe) was compiled by the Ministry from UN Comtrade and Zambia ERB data. ESCOM's accounts confirm imports from Zambia and Mozambique every year but give only costs.
8. **Mozambique mirror 2024.** 73.4 GWh of exports to Malawi in 2024 against 3.1 GWh in 2023. Plausible for 7 MW of cross-border supply, but the jump is not explained.
9. **Peak.** The ESCOM series has no definition and is suppressed by load shedding. The year basis is unknown.
10. **Tariff start date before February 2025.** The February 2025 schedule gives the "Old Rate" without its start date. The domestic rates (61.50/94.00) probably date from 1 September 2023, since domestic customers were exempted from the December 2023 ATAF increase; I could not confirm this with a dated schedule.
11. **VAT.** Neither ESCOM's schedules nor MERA's determination say whether the unit rates include VAT.
12. **MOMA energisation** (8 August 2026) and the 5 MW test import rest on a press report quoting the Secretary for Energy. No official release found.

## 7. Sources tried without result

- **EGENCO annual reports.** egenco.mw publishes no annual report or statistics; its resources page has only laws and policies.
- **ESCOM annual reports after 2015.** The annual reports page lists audited financial statements only (2020-2025), with no operating statistics. The 2015 annual report and 2016 statements links return 404. Four of the six statements are scans without text.
- **MERA statistics or annual reports.** mera.mw has news posts only; its media library holds two PDFs (the Energy Regulation Act and a service charter).
- **Ministry of Energy downloads.** The 2022 Integrated Resource Plan link returns 404 and has no Internet Archive copy. No Digest after the 2020 edition was found. The Internet Archive CDX index did not respond for a listing of other files.
- **NSO.** The Statistical Yearbook 2023 has electricity sales to 2019 only. The latest Quarterly Statistical Bulletin online is September 2023 (data to March 2023). cms.nsomalawi.mw returned 502; the main site worked.
- **SOE consolidated reports 2022/23 and 2023/24** (finance.gov.mw): HTTP 403.
- **VAT Act consolidated text** (malawilii.org): HTTP 403; media.malawilii.org did not resolve.
- **Malawi Revenue Authority** (mra.mw): pages render by script; no VAT document retrieved.
- **UN Statistics Division energy data** (data.un.org): now a script-driven application; no download obtained. Not pursued further, since national data exist for most blocks.
- **Ministry of Energy or ESCOM release on MOMA energisation**: none on escom.mw (news posts to 15 December 2026) or energy.gov.mw.

## Exchange rate and taxes (tariff)


All sources accessed 2026-12-22. Saved copies are under `data-source/raw/MWI/` in the repo.

## 1. Exchange rate, calendar 2025

**1,750.21 MWK per USD** (mid rate), simple average of the twelve 2025 monthly averages published by the Reserve Bank of Malawi (RBM). Buy 1,749.49, sell 1,750.93.

- Source: Reserve Bank of Malawi, "Financial and Economic Review", Volume 60, Number 4 (2025), Table 3.4 "Selected Monthly Average Foreign Exchange Rates", columns "US dollar Buy" and "US dollar Sell", rows 2025 Jan to Dec. PDF p.58 (printed 57). Footnote: "Averages of daily rates quoted by commercial banks".
- URL: https://www.rbm.mw/Home/GetContentFile/?ContentID=63349 (listed on https://www.rbm.mw/Publications/EconomicReviews/). Saved as `RBM/Financial and Economic Review Vol 60 Issue Number 4 .pdf`.
- The RBM publishes no 2025 annual average in this table, so I computed the mean of the twelve monthly averages (buy, sell, and their midpoint). This is an unweighted mean of published figures.

| 2025 | Buy | Sell |
|---|---|---|
| Jan | 1,748.729 | 1,750.797 |
| Feb | 1,748.768 | 1,750.937 |
| Mar | 1,749.528 | 1,750.914 |
| Apr | 1,749.945 | 1,750.940 |
| May | 1,750.261 | 1,750.955 |
| Jun | 1,749.962 | 1,750.957 |
| Jul | 1,750.525 | 1,750.988 |
| Aug | 1,749.716 | 1,750.922 |
| Sep | 1,749.202 | 1,750.969 |
| Oct | 1,749.503 | 1,750.919 |
| Nov | 1,748.518 | 1,750.935 |
| Dec | 1,749.234 | 1,750.980 |
| Mean | 1,749.491 | 1,750.934 |

Cross-checks:

- RBM "December 2025 Monthly Economic Review" (https://www.rbm.mw/Home/GetContentFile/?ContentID=63423, saved as `RBM/December 2025 Monthly Economic Review.pdf`), section 3.3, PDF p.9: the kwacha "remained generally stable against the US dollar, closing the month at K1,749.00 per US dollar".
- The official rate stayed near 1,750 all year. It followed the devaluation of 9 November 2023 (Annual Economic Report 2025, section 7.1.4). This is the official (commercial bank) rate, not a market rate outside the banks.

## 2. Taxes and levies on electricity in 2025

**The ESCOM tariff schedules do not say whether VAT is included.**

- The schedules "with effect from 1st February 2025" and "with effect from 19th January 2026" (`ESCOM/Copy-of-Revised-Tariff-Schedules-February-2025-WEB-002.pdf`, `ESCOM/REVISED-ELECTRICITY-TARIFF-SCHEDULE_COPY-JANUARY-2026.pdf`) list unit, fixed, capacity and demand charges. They say nothing about VAT or levies.
- ESCOM's audited accounts state that electricity revenue "represents the sales value derived from the distribution of energy to both prepaid and post-paid customers excluding value added tax, Malawi Energy Regulatory Authority (MERA) and Malawi Rural Electrification Programme (MAREP) levies" (ESCOM, Financial Statements for the year ended 31 March 2024, note 5.2.4, PDF p.33; https://www.escom.mw/wp-content/uploads/2026/12/2024%20Audited%20Financial%20Statements.pdf, saved as `ESCOM/2024 Audited Financial Statements.pdf`). So VAT is charged on electricity sales, prepaid included.
- My reading: the published unit rates are before VAT, and the two levies are inside them (see below). This is not a published statement.

**VAT: 16.5% in 2025; 17.5% from 30 December 2025.**

- Value Added Tax Act (Cap. 42:02), section 9: standard rate 16.5% during 2025. The rate in force is shown by the amending Act below, which replaces "16.5" in section 9.
- Value Added Tax (Amendment) (No. 2) Act, 2025 (Act No. 37 of 2025), section 2: "The Value Added Tax Act is amended, in section 9, by deleting the word '16.5' and substituting therefor the word '17.5'". Passed 2 December 2025, assented 20 December 2025, published 30 December 2025. The Act has no commencement clause. Copy from the Malawi Revenue Appeals Tribunal e-library: https://elibrary.rat.gov.mw/server/api/core/bitstreams/b0ea0034-2169-45bd-9afe-c7321fb17337/content, saved as `LAW/VAT_Amendment_No2_Act_2025_No37_RAT_elibrary.pdf`.
- I could not open the consolidated VAT Act or its schedules (malawilii.org returned 403; media.malawilii.org did not resolve). I found no official text exempting or zero-rating electricity, and ESCOM's accounts confirm VAT is charged.

**Levies inside the tariff: 5.5% in total.**

- Rural electrification (MAREP) levy, 4.5% of retail energy sales: Energy Regulation Act 2004 (Cap. 73:01), section 25(1)-(2): "every licensee shall pay to the Authority a rural electrification levy which levy shall be part of the tariffs or prices of energy payable by energy customers"; "(2) The rural electrification levy ... shall be 4.5 per cent of retail energy sales". PDF p.10. Copy from EGENCO's resources page, https://www.egenco.mw/download/69/resources/3965/energy-regulation-act-2004.pdf, saved as `LAW/Energy-Regulation-Act-2004.pdf` (the same file is on MERA's site, saved as `LAW/energy_regulation_act_2004.pdf`).
- Energy regulation (MERA) levy, 1% of basic income on electricity sales: Energy Regulation (Levy Payable by Energy Licence Holder under the Energy Laws) By-laws, G.N. 5/2009, First Schedule item (1): "One per centum (1%) of basic income on electricity sales". Same PDF, p.46. By-law 8 requires bills to show the levies separately from the basic tariff.
- MERA's "2023-2027 Electricity Base Tariff Determination" (1 September 2023), section 5.8 "Levies and Tariff", PDF p.8, and the summary table, PDF p.11, row "Levies MK/kWh" inside "Total End User Tariff": the MAREP levy (4.5%) and MERA levy (1.0%) are built into the end-user tariff ("Levies (5.5%)"). Internet Archive copy of ESCOM's link: https://web.archive.org/web/20231203031937/https://www.escom.mw/documents/Detailed%202023-2027%20Electricity%20Base%20Tariff%20Determination%20Final%20%201%20September%2023%20a1.pdf, saved as `MERA/wayback_20231203_Detailed_2023-2027_Electricity_Base_Tariff_Determination_Final_1_September_23_a1.pdf`.

## 3. Summary for the explorer

- Tariffs: the ESCOM unit rates in MWK/kWh, with the levies inside.
- VAT: 16.5% for 2025 (VAT Act Cap. 42:02, s.9), 17.5% from 30 December 2025 (Act No. 37 of 2025). Whether the published rates include VAT is not stated.
- Exchange rate: 1,750.21 MWK/USD (mean of RBM monthly averages, 2025).
- Household 300 kWh/month on ET1 (prepaid), from 1 February 2025: 50 kWh at 71.35 and 250 kWh at 109.05 = 30,830 MWK, or 102.77 MWK/kWh, or 0.0587 USD/kWh before any VAT (0.0684 with 16.5% VAT if the rates exclude it). In January 2025: 88.58 MWK/kWh, 0.0506 USD/kWh.
- Industry ET10 (maximum demand, medium voltage), from 1 February 2025: standard 112.00 MWK/kWh (0.0640 USD), on-peak 275.45 (0.1574 USD), off-peak 81.45 (0.0465 USD). In January 2025: standard 96.55 (0.0552 USD).
