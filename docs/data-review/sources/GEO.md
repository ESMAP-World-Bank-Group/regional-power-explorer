# Georgia: official electricity data for lot 2

Access date for every web source: 2026-12-19. Local copies of every document relied on are in
`data-source/raw/GEO/` under their original file names (mapping below).

## 1. Sources

| Id | Document | URL | Local file | Used for |
|---|---|---|---|---|
| GSE-B{year} | GSE, "Electricity Balance of Georgia {year}" (actual, monthly, Mln.kWh), one page, listed on the GSE page "Actual Balance" (1995-2026) https://www.gse.com.ge/for-customers/data-from-the-power-system/actual-balance (file list served by https://admin.gse.com.ge/api/en/menu/actual-balance-125) | 2015 `.../content_files/01KN7097PZ2SX901SR52W0AV8J.pdf`, 2016 `01KN70A79PBAZFNB5AZFG69NXG`, 2017 `01KN70B1YSN0ME52DTV2QATNEY`, 2018 `01KN70C02C3PBV6P6KRW0RR8ZC`, 2019 `01KN70CQQVD8W44YMEDQ8F8F9Q`, 2020 `01KN70DG3KAAC2TT3TVCMV3SV9`, 2021 `01KN70E3B1J5RTY0Y5PBATEP34`, 2022 `01KN70ETD05KKSNTG66GHMWZ1W`, 2023 `01KN70FTQPAPHSSDM09PP7WJ2C`, 2024 `01KN70GCQYVVZDDW8TQ3M6MD9H`, 2025 `01KN70H1NBQP8DGVEAMPBFH8TX` (prefix https://admin.gse.com.ge/storage/uploads/content_files/) | same ULID names `.pdf`; `actual-balance-125.json` (file list) | generation 2024-2025, trade 2015-2025 |
| GSE-KF | GSE page "Key Figures 2010-2026" (dispatched, transmitted, transit, export, import, GWh) https://www.gse.com.ge/for-customers/data-from-the-power-system/key-figures-2010-2026 (API https://admin.gse.com.ge/api/en/menu/key-figures-2010-2026-126) | | `key-figures-2010-2026-126.json` | trade totals cross-check, 2016 transit total |
| ESCO-B{year} | ESCO (Electricity System Commercial Operator), "Electricity Balance of Georgia {year}" https://esco.ge/files/data/Balance/energobalans_{year}_eng.pdf (index https://esco.ge/en/energy-balance/by-year-1) | | `energobalans_2015_eng.pdf`, `energobalans_2016_eng.pdf`, `energobalans_2025_eng.pdf`; 2017-2024 are byte-identical to the existing `esco_energobalans_{year}.pdf` | 2016 transit split, hydro seasonal split, cross-checks |
| GSE-AR{year} | GSE Annual Reports (English), category "Annual Reports" https://admin.gse.com.ge/api/en/publications?category_id=3 | 2015 https://admin.gse.com.ge/storage/files/shares/publication_files/01KVFP4JMCE157KY2CK63B88BD.pdf ; 2016 `01KVFP2REYY4KXA6PGBGXQK3TP.pdf`; 2017 `01KVFNWNY9MSDJGG68W2A5JD98.pdf`; 2019/2020 `01KVFNT6VHKJG9W7XNKCNNAGBM.pdf`; 2021/2022 `01KVFNQJ0F1A9ET8Z8B8763C0G.pdf`; 2022 `01KVFNN7124NM8QXJVYSQAVXBG.pdf`; 2023 `01KVFNHQ16CPETNRW6J00Z97AC.pdf` (same prefix) | same names | peak dates |
| GNERC-AR25 | GNERC, "Activity Report of 2025" (English) https://gnerc.org/files/Annual%20Reports/Reports%20English/Annual%20Report%202025%20ENG%20final.pdf (index https://gnerc.org/en/our-commission/commission-reports/tsliuri-angarishebi) | | `Annual Report 2025 ENG final.pdf` | peaks (Annex 4 p.133, Fig. 3.13 p.47), tariffs (Annex 7 p.135, p.17), net metering (p.61), 2025 additions (p.6, p.42) |
| GNERC-AR24 | GNERC, Annual Report 2024 (English) https://gnerc.org/files/Annual%20Reports/Reports%20English/Annual%20Report%202024%20ENG%20Final.pdf | | `Annual Report 2024 ENG Final.pdf` | end-2024 capacity cross-check (p.8), net metering (p.53), peaks (Annex 3 p.169, Fig. 2.14 p.25), tariffs (Annex 5 p.170) |
| GNERC-AR{year} (2015-2023) | GNERC annual reports in English, index https://gnerc.org/en/our-commission/commission-reports/tsliuri-angarishebi (page 2 for 2014-2018): `https://gnerc.org/files/Annual%20Reports/Reports%20English/` + `2015%20En.pdf`, `2016%20En.pdf`, `2017%20En.pdf`, `2018%20En.pdf`, `2019%20En.pdf`, `2020%20En.pdf`, `Annual%20Report%20-%202021.Eng.pdf`, `2022%20Activity%20Report%20-%20Eng.pdf`, `Annual%20Report.%202023%20ENG.pdf` | | same names (`2015 En.pdf` ... `Annual Report. 2023 ENG.pdf`) | capacity series 2015-2024 (`GEO_capacity.csv`) |
| GSE-CAP | GSE page "Data from the Power System", text "Currently, total installed capacity of Georgian system is ..." https://www.gse.com.ge/for-customers/data-from-the-power-system ; Wayback snapshots https://web.archive.org/web/20250116020746/https://www.gse.com.ge/for-customers/data-from-the-power-system and https://web.archive.org/web/20260119021915/https://www.gse.com.ge/for-customers/data-from-the-power-system ; current text via https://admin.gse.com.ge/api/en/menu/data-from-the-power-system-224 | | `data-from-the-power-system_wayback_20250116020746.html`, `data-from-the-power-system_wayback_20260119021915.html`, `data-from-the-power-system-224.json` | capacity end-2024 and end-2025 |
| GNERC-TAR | GNERC "End User Tariffs" page, Wayback snapshot of 2025-11-01 https://web.archive.org/web/20251101085226/https://gnerc.org/en/tariffs/tariffs2 (live page https://gnerc.org/en/tariffs/tariffs2 now shows the 01.07.2026-01.01.2027 tariffs) | | `tariffs2_wayback_20251101085226.html` | tariffs incl. VAT |
| GNERC-R18, R21 | GNERC Resolutions No 18 and No 21 of 27 June 2025 amending Resolution No 33 of 4 Dec 2008 "On electricity tariffs" (universal service supply tariffs, 01.07.2025-01.01.2026) https://matsne.gov.ge/ka/document/view/6546213 (No 18, Tbilisi Electricity Supply Company) and https://matsne.gov.ge/ka/document/view/6546074 (No 21, EP Georgia Supply) | | `matsne-6546213-0.pdf`, `matsne-6546074-0.pdf` | tariff decision numbers |
| ESTAT-P | Eurostat nrg_pc_204 and nrg_pc_205, geo=GE (data updated 2026-10-19) https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/nrg_pc_204?format=JSON&lang=EN&geo=GE and `.../nrg_pc_205?...` | | `nrg_pc_204_GE.json`, `nrg_pc_205_GE.json` | Eurostat price check |

## 2. Generation 2024 and 2025 (`GEO_generation_2024_2025.csv`)

Source: GSE-B2024 and GSE-B2025, column "Total". ESCO-B2024 and ESCO-B2025 give the same totals.

| GWh | 2024 | 2025 |
|---|---|---|
| Total generation | 14,234.14 | 13,837.7 |
| Hydro, all HPPs | 11,344.38 | 10,986.6 |
| of which regulating (reservoir) HPPs | 5,454.16 | 5,238.2 |
| of which seasonal HPPs (ESCO row "Including the Seasonal") | 4,750.6 | 4,675.6 |
| of which small deregulated HPPs | 1,139.63 | 1,072.9 |
| Thermal (all gas-fired units; Tkibuli coal TPP row = 0) | 2,812.20 | 2,767.1 |
| Wind (Kartli) | 77.57 | 79.4 |
| Solar | 0 (no row) | 4.6 |
| Other | none listed | none listed |

- Match with Eurostat: GSE-B2024 total 14,234.14 GWh equals Eurostat 2024 gross production 14,234.1 GWh.
- Gross or net: gross. Both balances list "Total Generation" before a separate row "Plant Losses and Self-consumption" (ESCO-B2025 p.3: 269.9 GWh in 2025; 252.0 GWh in 2024 in the same row of ESCO-B2024).
- GSE's row "Including Seasonal PPs" (5,890.23 in 2024; 5,748.473 in 2025) includes the deregulated small HPPs; ESCO's "Including the Seasonal" excludes them. Parts add up: 5,238.2 + 4,675.6 + 1,072.9 = 10,986.7 (rounding).
- Scope: plant-by-plant wholesale balance. Small deregulated HPPs are included (86 rows under "Including the Small power" in ESCO-B2025). Enguri HPP and Vardnili HPP (Abkhazia) are included, and Abkhazia's consumption is in the demand side (ESCO-B2025: 2,485.8 GWh supplied to Abkhazia). Net-metering micro plants (320.9 MW at end 2025, see section 4) and autoproducers are not listed in the balance; their output is not shown.
- Thermal plants 2025: Gardabani TPP 1,188.8; Gardabani TPP-2 883.2; Gardabani block IX (Mtkvari) 603.2; Tbilsresi blocks III-IV 49.7; G-Power 42.2; Tkibuli TPP 0.0.

## 3. Imports, exports and transit by partner 2015-2025 (`GEO_trade.csv`)

Source: GSE-B{year}, rows "Net Import/Export <country>: - Import / - Export" and "From X to Y" (transit), column "Total". Exception: GSE-B2016 has no transit rows, so the 2016 route split comes from ESCO-B2016 ("Total transit": To Turkey 813.2, To Armenia 36.4; on the supply side "From Azerbaijan" 813.2 and "From Russia" 36.4); its total 849.6 equals GSE-KF 2016 (849.59).

Definitions: the balances give commercial (metered and settled) cross-border volumes per neighbouring system, in Mln.kWh = GWh. Transit volumes are listed separately and are not in the country import/export rows. In the CSV each transit route is one row with `transit_flag=1` and the same volume in `imports_gwh` (entering Georgia from the origin) and `exports_gwh` (leaving to the destination). "Russia" imports include supplies from Russia to Abkhazia: ESCO shows a sub-row "Incl. Abkhazia" under "From Russia" (GWh: 2019 69.5, 2020 285.2, 2021 992.7, 2022 896.1, 2023 776.4, 2024 659.3, 2025 724.1).

Check against the Eurostat totals you gave (national rows + transit):

| Year | national imp | national exp | transit | imp + transit | exp + transit | Eurostat imp / exp |
|---|---|---|---|---|---|---|
| 2015 | 699.2 | 660.0 | 0 | 699.2 | 660.0 | 699 / 660 |
| 2016 | 479.0 | 559.0 | 849.6 | 1,328.6 | 1,408.6 | 1,329 / 1,409 |
| 2017 | 1,497.2 | 685.6 | 254.0 | 1,751.2 | 939.6 | 1,751 / 940 |
| 2018 | 1,508.8 | 588.6 | 13.4 | 1,522.2 | 602.0 | 1,522 / 602 |
| 2019 | 1,626.5 | 243.4 | 136.2 | 1,762.7 | 379.6 | 1,763 / 380 |
| 2020 | 1,610.0 | 153.8 | 101.8 | 1,711.8 | 255.6 | 1,712 / 256 |
| 2021 | 2,006.2 | 391.0 | 1,183.7 | 3,189.9 | 1,574.7 | 3,190 / 1,575 |
| 2022 | 1,533.2 | 971.1 | 3,160.3 | 4,693.5 | 4,131.4 | 4,693 / 4,131 |
| 2023 | 789.8 | 1,468.4 | 3,444.5 | 4,234.3 | 4,912.9 | 4,234 / 4,913 |
| 2024 | 1,227.52 | 1,047.37 | 1,074.32 | 2,301.8 | 2,121.7 | 2,302 / 2,122 |
| 2025 | 1,557.5 | 511.1 | 870.2 | 2,427.7 | 1,381.3 | n/a |

All years 2015-2024 match Eurostat within rounding, so Eurostat's Georgia totals are the GSE balance totals with transit counted on both sides. Route sums differ from the printed transit total by 0.1 in 2022 and 2025 (rounding in the source).

2025 by partner (GWh): Russia 971.2 imp / 7.18 exp; Azerbaijan 417.3 / 50.16; Armenia 128.5 / 52.4; Türkiye 40.5 / 401.4; transit Azerbaijan to Türkiye 594.1, Russia to Türkiye 231.1, Armenia to Türkiye 44.9 (total 870.2).
2024 by partner: Russia 968.84 / 1.79; Azerbaijan 185.97 / 43.24; Armenia 72.70 / 137.43; Türkiye 0.01 / 864.91; transit Azerbaijan to Türkiye 1,014.69, Russia to Türkiye 59.63 (total 1,074.32).

## 4. Installed capacity end 2024 and end 2025 (`GEO_capacity_2024_2025.csv`)

No dated official table of end-2025 capacity by type was found (GNERC-AR25 gives only the 2025 additions). The values come from the GSE page GSE-CAP, which states the capacity "currently" installed, read from Internet Archive snapshots taken just after each year end:

| MW | end 2024 (snapshot 2025-01-16; same text 2024-12-12) | end 2025 (snapshot 2026-01-19; same text 2025-10-14 to 2026-02-16) |
|---|---|---|
| Total | 4,598.3 | 4,715.9 |
| Hydro | 3,396.2 (reservoir 1,993.1; seasonal 1,098.3; small <15 MW 304.8) | 3,513.8 (reservoir 1,993.1; "seasonal" 1,520.7 which here includes small <15 MW 307.6) |
| Thermal | 1,181.4 (steam turbines 572.0, CCGT 486.2, gas turbine 110.0, coal 13.2) | 1,181.4 (same) |
| Gas (steam + CCGT + GT) | 1,168.2 | 1,168.2 |
| Wind | 20.7 | 20.7 |
| Solar | none listed | none listed (see doubts) |

Behind-the-meter net-metering micro plants (all technologies, mostly solar, not in the GSE total): 143,853 kW at end 2024 (1,683 plants; GNERC-AR24 p.53) and 320,942 kW at 31 Dec 2025 (2,497 plants; GNERC-AR25 p.61).

## 4b. Installed capacity 2015-2025 from one publisher, GNERC (`GEO_capacity.csv`)

Each GNERC annual report states the total installed capacity of power plants at year end, split into hydro, thermal and wind (summary bullets near the start of each report; PDF page numbers in the CSV, which differ from printed page numbers in the 2017 report). Only the 2015 report gives MW for large and medium versus small HPPs (Figure 1.10). The 2016 report gives the total (3,868.76 MW) but only percentage shares by type, so 2016 by type is empty. The 2025 report gives no total, only the 2025 additions (4 HPPs and 6 solar plants, 87 MW together), so 2025 is empty in this series; the GSE page values in `GEO_capacity_2024_2025.csv` (end 2025: 4,715.9 MW) are another publisher. GNERC never splits regulating/seasonal hydro, and never separates coal (Tkibuli, 13.2 MW) from gas: thermal drops from 1,156.4 (2020) to 1,143.2 (2021), exactly 13.2 MW. No solar appears in any total up to 2024.

Small HPPs are included: the 2015 figure lists them (160.8 MW) inside the total, and the 2017-2019 reports describe the total's growth as "small power plants" plus "large and medium HPPs". Net-metering micro plants are not included: every report gives them in a separate bullet (kW: 739.75 end 2018, 2,158 end 2019, 3,849 end 2020, 17,710 end 2021, 35,676.3 end 2022, 67,552 end 2023, 143,853 end 2024, 320,942 end 2025), and the 2024 total (4,591.53) is close to the GSE grid list (4,598.3) that has no micro plants. These are in the CSV as `net_metering_micro` rows (MW).

Comparison with Eurostat nrg_inf_epc (MW):

| Year | GNERC hydro | Eurostat hydro | gap | GNERC thermal | Eurostat gas | gap | GNERC wind | Eurostat wind |
|---|---|---|---|---|---|---|---|---|
| 2015 | 2,804.96 (large+medium 2,644.16, small 160.8) | 2,378 | 427.0 | 913.2 | 615 | 298.2 | 0 | 0 |
| 2016 | n/a (total 3,868.76) | 2,430 | | n/a | 849 | | n/a | 20 |
| 2017 | 3,165.17 | 2,723 | 442.2 | 926.4 | 849 | 77.4 | 20.7 | 20 |
| 2018 | 3,232.2 | 2,695 | 537.2 | 926.4 | 876 | 50.4 | 20.7 | 20 |
| 2019 | 3,284.75 | 2,583 | 701.8 | 924.4 | 1,108 | -183.6 | 20.7 | 20 |
| 2020 | 3,331.81 | 2,727 | 604.8 | 1,156.4 | 990 | 166.4 | 20.7 | 20 |
| 2021 | 3,380.2 | 2,967 | 413.2 | 1,143.2 | 1,001 | 142.2 | 20.7 | 20 |
| 2022 | 3,343.78 | 3,042 | 301.8 | 1,143.2 | 1,126 | 17.2 | 20.7 | 20 |
| 2023 | 3,386.19 | 3,097 | 289.2 | 1,143.2 | 1,116 | 27.2 | 20.7 | 20 |
| 2024 | 3,427.63 | 3,103 | 324.6 | 1,143.2 | 1,116 | 27.2 | 20.7 | 20 |

Reading: for 2022-2024 the hydro gap (289 to 325 MW) is about the size of the small HPP fleet (GSE: 304.8 MW of HPPs under 15 MW at end 2024; GNERC 2024 hydro minus that is 3,122.8 against Eurostat 3,103), which fits the idea that Eurostat leaves small HPPs out. Earlier years do not fit: in 2015 GNERC's large and medium HPPs alone (2,644.16) exceed Eurostat's hydro by 266 MW, and the gap reaches 702 MW in 2019 when Eurostat hydro falls while GNERC's rises. Eurostat reports net maximum capacity, GNERC installed capacity, so part of the gap may be a definition difference; neither source explains it. Thermal: Eurostat jumps by 232 MW in 2019, GNERC adds the 230 MW Gardabani TPP-2 in 2020 (GNERC 2020 report PDF p.8), so the two place this plant in different years.

## 5. Annual peak load 2015-2025 (`GEO_peak.csv`)

One series: GNERC "System Peak Load" (GNERC-AR25 Annex 4, p.133, chart with data labels 2013-2025; identical values 2013-2024 in GNERC-AR24 Annex 3, p.169). MW: 2015 1,869; 2016 2,056; 2017 2,018; 2018 2,098; 2019 2,062; 2020 2,099; 2021 2,338; 2022 2,383; 2023 2,228; 2024 2,287; 2025 2,535.

Dates come from GSE annual reports where they give the same MW: 1,869.0 on 31 Dec 2015 (GSE-AR2015 p.16); 2,056 on 16 Dec 2016 (GSE-AR2016 p.13); 2,018 on 20 Dec 2017 (GSE-AR2017 p.13); 2,338 on 25 Dec 2021 (GSE-AR2021/2022 p.24); 2,383 on 21 Jan 2022 (GSE-AR2022 p.21); 9 Jan 2023 (GSE-AR2023 p.16, see doubts). No time of day is published. 2024 and 2025 were summer peaks (GNERC-AR25 p.47: Georgia "became a summer peak country" in 2024, trend continued in 2025); no date is published.

Definition: neither GNERC nor GSE defines the figure (hourly or instantaneous, treatment of exports, pumping, own use, Abkhazia not stated). GSE dispatches one system that includes supply to Abkhazia.

## 6. Retail tariffs 2025 (`GEO_tariffs.csv`)

Final consumer tariff = supply + transmission (3.298) + distribution tariffs, all set by GNERC (GNERC-AR25 p.18). VAT is 18%: every incl-VAT value in GNERC-TAR equals the GNERC-AR25 Annex 7 value x 1.18 (checked for all 14 pairs in the table below).

| tetri/kWh | Tbilisi (Telmico, Tbilisi Electricity Supply Co.) incl. VAT / excl. | Regions (EP Georgia Supply) incl. VAT / excl. |
|---|---|---|
| Household 220/380 V, 0-101 kWh/month | 15.041 / 12.747 | 14.731 / 12.484 |
| Household 101-301 kWh/month | 19.053 / 16.147 | 18.708 / 15.854 |
| Household above 301 kWh/month | 23.537 / 19.947 | 23.227 / 19.684 |
| Household 3.3-6-10 kV | 26.647 / 22.582 | 27.880 / 23.627 |
| Non-household public service 35-110 kV | 24.371 / 20.653 | 25.267 / 21.413 |
| Non-household public service 3.3-6-10 kV | 26.647 / 22.582 | 27.880 / 23.627 |
| Non-household 220/380 V (and small enterprises) | 29.932 / 25.366 | 28.961 / 24.543 |

Period: GNERC-TAR shows these for 01.07.2025-01.01.2026. GNERC-AR25 p.17 says the supply tariffs for H2 2025 were kept at the H1 2025 level (Resolutions No 18-23 of 27 June 2025), and the final tariffs in GNERC-AR24 Annex 5 (p.170) are identical, so the values apply to all of 2025. Decision numbers for the supply component: Resolution No 18 (Tbilisi Electricity Supply Company: 1.590 / 4.990 / 8.790) and No 21 (EP Georgia Supply: 1.068 / 2.438 / 4.424), 27 June 2025. The final tariff is not set in one single decision. The live GNERC page now shows higher tariffs for 01.07.2026-01.01.2027 (Telmico 0-101 kWh: 20.261 incl. VAT).

Large industry: "direct consumers" (61 in 2025) are not on a regulated tariff; they buy on the wholesale market (GNERC-AR25 p.47-48: weighted average purchase price under bilateral contracts about 10.6 tetri/kWh, energy only). The highest-voltage regulated tariff is the public service 35-110 kV non-household tariff above.

Eurostat (ESTAT-P): Georgia is present for 2025-S1 and 2025-S2.
- nrg_pc_204, band DC: 0.2294 / 0.2307 GEL/kWh all taxes (0.0756 / 0.0731 EUR); excl. VAT 0.1944 / 0.1955 GEL. All bands, all taxes: 0.2171 / 0.2207 GEL.
- nrg_pc_205, band ID: 0.2981 / 0.2971 GEL/kWh all taxes (0.0982 / 0.0941 EUR); excl. VAT 0.2526 / 0.2518 GEL (0.0833 / 0.0798 EUR). All bands excl. VAT 0.262 / 0.2654 GEL. Bands IE, IF and IG are published as 0.0 without a flag (no regulated consumers in those bands, so not a real price).

## 7. Open doubts

1. Peak 2019 and 2020 conflict inside GNERC-AR25: Annex 4 gives 2,062 (2019) and 2,099 (2020), Figure 3.13 (winter/summer peaks) gives 2,035 / 1,935 (2019) and 2,112 / 1,787 (2020). GSE-AR2019/2020 p.13 gives 2,035 MW on 19 Dec 2019. The CSV keeps the Annex series and leaves those dates empty. GNERC's own 2023 report, Figure 2.13 "Maximum Seasonal Peak load" (PDF p.25), also gives winter peaks 2,035 (2019) and 2,112 (2020), so two GNERC charts and GSE agree on 2,035 for 2019 against the Annex.
2. Peak 2023: GSE-AR2023 p.16 text says 2,328 MW on 9 Jan 2023, its highlights table says 2,228; GNERC gives 2,228. The published series leaves the 2023 date out, since the MW in GSE's text does not match.
3. No GSE annual report for 2018 or after 2023 is online, so 2018, 2019, 2020, 2024 and 2025 have no peak date. A GSE presentation at CIGRE SEERC 2025 mentions a 2024 peak of 2.3 GW in August (not downloaded, not used).
4. Capacity end 2025: the GSE text is undated ("currently") and taken from web archive snapshots. It shows no solar, although GNERC-AR25 (p.6, p.42) says 6 solar plants and 4 HPPs (87 MW together, largest 53 MW) were commissioned in 2025 and the balance shows 4.6 GWh of solar from August 2025. The live GSE page (Dec 2026) shows 4,779.7 MW incl. solar 10.8 and wind 39.5 (Zemo Wind 18.75 MW registered 18.04.2026), undated. Solar end 2025 is left empty.
5. Capacity end 2024 differs between publishers: GNERC-AR24 p.8 gives 4,591.53 MW (hydro 3,427.63, thermal 1,143.20, wind 20.7) against GSE 4,598.3 (hydro 3,396.2, thermal 1,181.4, wind 20.7). Compare with Eurostat 2024 before choosing.
6. GSE hydro split changes meaning between the two snapshots ("seasonal" excludes small HPPs at end 2024, includes them at end 2025, while the seasonal total jumps from 1,098.3 to 1,520.7 minus 307.6 = 1,213.1). Only the hydro total, reservoir and small rows are put in the CSV for 2025.
7. ESCO balances differ from GSE in some partner rows, and GSE matches Eurostat: 2019 imports (ESCO total 1,514.3 vs GSE 1,626.5), 2020 (ESCO total 1,681.0, its rows do not add up), 2022 Armenia import (ESCO 2.6, its total implies 138.5 as in GSE), 2023 (ESCO Türkiye 0.9 + Azerbaijan 2.4, GSE Azerbaijan 3.3), 2025 Armenia import (ESCO row 81.7 misses a February value of 46.8 that its total includes; GSE 128.5). The repo copy `esco_energobalans_2025.pdf` is an older version without the September 2025 transit (204.8 GWh); the current file is `energobalans_2025_eng.pdf`.
8. GSE-KF (Key Figures page) differs from the GSE balances for 2021 imports (1,970.88 vs 2,006.2) and exports (355.62 vs 391.0) and 2023 imports (709.24 vs 789.8). The balances match Eurostat, Key Figures do not.
9. GNERC-AR25 Annex 7 shows Tbilisi supply 2.030 + distribution 7.419, while Resolution No 18 sets supply 1.590 and GNERC-AR24 Annex 5 shows distribution 7.859. The final tariff is 12.747 excl. VAT in all of them; only the split is unclear.
10. A Wayback copy of the GNERC tariff page from 2025-03-24 still listed older tariffs by distribution company (Telasi 0-101 kWh 18.041 incl. VAT), 3 tetri above the 2025 values. It looks stale (the 2024 annual report already shows the lower tariffs) and was not used.
11. The Ten-Year Network Development Plan was not found: the new GSE site has no TYNDP category, the old URL https://www.gse.com.ge/communication/Publications/Ten-Year-Network-Development-Plan-of-Georgia now opens the single-page app, and candidate.gse.com.ge has an expired TLS certificate and returns 404.
13. Capacity series (`GEO_capacity.csv`): small internal inconsistencies in GNERC reports. 2017 summary 4,112.27 MW vs 4,112.59 in the text (PDF p.20); 2020 summary 4,508.91 vs "4,514,247 MW" in the text (PDF p.25); 2022 hydro (3,343.78) is lower than 2021 (3,380.2) although 7 small plants were added in 2022. The summary bullets are used throughout. Hydro 2015 (2,804.96) is the sum of the two values in Figure 1.10.
