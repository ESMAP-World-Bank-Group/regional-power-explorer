# Egypt: official electricity statistics, fiscal years 2014/15 to 2024/25

**Decisions in the explorer (21 December 2026), where they differ from the text below:**

- Egypt stays by fiscal year (July to June): the monthly series in the central bank's bulletin is complete only from March 2021, at total level. Region totals leave Egypt out.
- Flows between members are those of sources/EAPP.md (the pool's bulletins, 2024 rebuilt from four quarters); the EAPP figures quoted below for 2023-2024 are the explorer's old values.
- Tariff: households at 300 kWh (two blocks), industry at the medium-voltage rate, at the mean of the central bank's daily rates (49.21).
- 2019-20 exports: 982 GWh with in-kind energy (97 under other), as later reports chart them. 2023-24 exports to Libya and Sudan (446 and 532, the 2022-23 figures repeated) are not used; they stay under other.


Lot 5 of the Regional Power Explorer data review. All sources accessed 2026-12-20. Units: GWh, MW.

Egypt's electricity statistics run on the fiscal year **1 July to 30 June**. In the CSVs, `year` is the year the fiscal year starts (2024 = FY 2024/25, July 2024 to June 2025) and `basis` says `FY Jul-Jun (2024-25)`. No fiscal year is relabelled as a calendar year.


## 1. Summary

| Block | Coverage | Source | Status |
|---|---|---|---|
| Generation | FY 2014/15 to 2024/25 | EEHC annual reports, table "Generated and Purchased Energy, by generation type" | Complete. Thermal not split by fuel. Fiscal years only |
| Capacity | 30 June 2015 to 30 June 2025 | EEHC annual reports | Complete (grid-connected; isolated units listed apart) |
| Balance | FY 2014/15 to 2024/25 | EEHC (generation, interconnection, energy sold) | Losses in GWh not published; loss rate only for 2013/14 and 2014/15 |
| Trade by partner | FY 2014/15 to 2024/25 | EEHC interconnection tables (Libya, Jordan; Sudan from 2019/20) | Complete. In-kind energy not split by partner from 2021/22. EAPP calendar flows 2020-2024 added |
| Peak load | FY 2014/15 to 2024/25 | EEHC, with dates read from chart labels | Complete. Two dates conflict between editions |
| Tariffs 2025 | 1 Jan to 31 Dec 2025 | EgyptERA, tariff from August 2024 consumption (Ministerial Decree 146 of 2024) | Complete. One tariff all year |
| FX and taxes | 2025 | CBE daily rates (mean computed); VAT law; EgyptERA stamps | See `EGY_fx_tax.md` |

**Main findings**

- EEHC fiscal-year generation is close to Ember's calendar totals. EEHC gives 229,284 GWh in FY 2023/24 and 240,091 GWh in FY 2024/25. Ember gives 237,624 GWh for 2024.
- **Ember's Egyptian trade figures look like EEHC fiscal years relabelled as calendar years.** Ember's net imports for calendar year Y equal EEHC's net imports for the fiscal year starting in July of Y, to within 1 GWh, for 2015-2020. For example, Ember 2018 gives -570 GWh and EEHC FY 2018/19 gives -571 GWh.
- EEHC "Solar" includes the whole output of the 140 MW Kuriemat integrated solar combined-cycle plant. Only 20 MW of that plant is solar; the rest burns gas. This makes EEHC solar higher than true solar output in 2015/16-2020/21.
- EEHC does not split thermal output between gas and oil. Ember does: in 2024 it gives 23,982 GWh of "Oil & Other Fossil". No national figure exists to check that split.

## 2. Definitions

**Generation.** EEHC "Generated and Purchased Energy" on the country level, in GWh. The table "By Generation Type" gives:

- Total Thermal: steam, gas turbine and combined-cycle plants of the six production companies and of EEHC's own plants (Siemens plants at Burullus, Beni Suef and New Capital). It includes private BOOT steam plants and commissioning tests. This is `Thermal` in the CSV.
- Hydro: High Dam, Aswan I and II, Esna, Naga Hamadi and Assiut.
- New and Renewable, Wind; and New and Renewable, Solar (called "Solar/Thermal" until 2016/17). Both are grid-connected. Solar includes the Kuriemat solar/thermal plant (140 MW, 20 MW solar). In 2014/15 that plant's output sits in thermal: the solar row is 0.
- Isolated units and reserve (called "Non-connected & reserved" from 2021/22): diesel and small solar units not connected to the unified grid.
- Purchased from IPPs (called "Purchased from industrial enterprises" from 2021/22): the surplus of industrial self-generation. The fuel is not stated.
- Grand Total: the sum of all of the above.

In the CSV, `Other` is the sum of the two published rows "isolated units" and "purchased from IPPs". It is 156 to 276 GWh a year. The split is in the `source` text.

**Basis.** The source does not say gross or net. The plant table "Variant Statistics of Power Plants" (for example the 2020/21 report, PDF p.25-27) shows that the Grand Total is gross generation: it gives a total gross of 204,794 GWh against a net of 198,099 GWh in 2020/21.

**Capacity.** Installed capacity connected to the unified grid at 30 June, in MW, by technology:

- gas turbines, steam, combined cycle, hydro, wind, solar.
- `Thermal` in the CSV is gas + steam + combined cycle (a sum of published rows).
- Isolated and reserve units are excluded from the total. The reports give them in a note: 246 MW (2015), 261 (2016), 215 (2017), 226 (2018), 205 (2019), 209.3 (2020), 217.2 (2021), 216.2 (2022), 156.4 (2024) and 149.3 MW (2025).

**Imports and exports.** EEHC "Outgoing & Sold Energy" and "Incoming & Purchased Energy" by interconnected country. The treatment of in-kind (swap) energy changes between editions, as the table below shows.

| Editions | Treatment of in-kind energy |
|---|---|
| 2015/16 to 2017/18 | Included ("Including in-kind exchange") |
| 2014/15, 2018/19 | No footnote |
| 2019/20 | Excluded ("Excluding energy tangible exchange") |
| 2020/21 | Included |
| 2021/22 onward | Given apart as one figure, not split by country (about 85-96 GWh each way a year) |

The partner for in-kind energy is not stated. It is probably Jordan, since the swap figures are almost equal in both directions, but the reports do not say so.

**Consumption.** Total energy sold by the distribution companies and EETC on all voltages. It **includes** sales to interconnection countries, to BOOT plants and in-kind exports. Examples: 1,292 + 814 GWh in 2023/24, and 614 + 1,164 GWh in 2024/25. So it is not domestic consumption. Losses are not published in GWh. The 2014/15 report gives a total transmission and distribution loss rate of 12.88% (11.71% in 2013/14).

**Peak.** "Peak Load (MW)" of the unified grid as published, with the date of the peak-load day read from the chart label. EEHC does not say gross or net, or whether exports are included.

2023/24 was affected by load shedding. The note under the chart says the peak-load day curve "does not reflect the 24 hour load profile due to the load reduction plan".

## 3. Sources

### 3.1 EEHC annual reports (English), Ministry of Electricity and Renewable Energy site

All are listed on http://www.moee.gov.eg/english_new/report.aspx. The links are set in http://www.moee.gov.eg/english_new/JScript/JSreport_1.js (saved as `MOEE/JSreport_1.js.txt`). Files are saved under `EEHC/` with the original names. URL = http://www.moee.gov.eg/english_new/EEHC_Rep/ + file name.

| Report | File | Format | Pages used (PDF) |
|---|---|---|---|
| 2014/2015 | `2014-2015en.pdf` | text | p.9 summary; p.10 peak; p.19 capacity; p.20 generation by type; p.36 interconnection; p.54 sold energy |
| 2015/2016 | `2015-2016en.pdf` | text | p.13 summary; p.14 peak; p.20 capacity; p.21 generation; p.38 interconnection |
| 2016/2017 | `2016-2017en.pdf` (not linked on the page, same folder) | text, two-page spreads | p.10 summary; p.12 capacity; p.14 generation; p.43 interconnection |
| 2017/2018 | `2017-2018en.pdf` | text | p.11 summary; p.15 peak; p.16-17 capacity; p.21 generation; p.46 interconnection |
| 2018/2019 | `2018-2019en.pdf` | text | p.13 summary; p.17 peak; p.18-19 capacity; p.22 generation; p.45 interconnection; p.85 sold energy 2014/15-2018/19 |
| 2019/2020 | `finalaEN19-20.pdf` | image only | p.45 interconnection (read from the image) |
| 2020/2021 | `REP2021-2022en.pdf` (cover and pages say 2020/2021; the site labels it 2020/2021) | text | p.13 summary; p.17 peak; p.18-19 capacity; p.23 generation; p.42 interconnection |
| 2021/2022 | `REP2021-2022-AR-En.pdf` | image only, Arabic first | p.47 (printed 46) interconnection |
| 2022/2023 | `REP2022-2023en.pdf` | image only, Arabic first | p.12 (printed 11) summary; p.16 (printed 15) peak; p.22 (printed 21) generation; p.45 (printed 44) interconnection |
| 2023/2024 | `AnnualReport2024En.pdf` | text, two-page spreads | p.6 (printed 11) summary; p.8 (printed 15) peak; p.9 (printed 16-17) capacity; p.11 (printed 20-21) generation; p.22-23 (printed 42-45) transmission and interconnection; p.48-49 (printed 94-97) tariffs and sold energy |
| 2024/2025 | `report2025en.pdf` | image only | p.11 indicators; p.14 peak; p.16 capacity; p.20 generation; p.43 interconnection; p.97 repricing history; p.98 tariff; p.99 sold energy |


### 3.2 Other sources

- **MOEE statistics pages** (cross-check only): peak load, installed capacity, power generation, energy consumption and energy sold by purpose. FY 1981/82-2022/23, with gaps. URLs http://www.moee.gov.eg/english_new/ST_load.aspx, ST_capacity.aspx, ST_energy.aspx, ST_taka.aspx, ST_energy2.aspx, ST_fuel.aspx. Saved in `MOEE/`. MOEE "Thermal" includes isolated units and IPP purchases, unlike the EEHC "Total Thermal" row.
- **EgyptERA tariffs.**
  - https://egyptera.org/ar/TarrifAug2024.aspx ("تعريفة أغسطس 2024 وحتى إبريل 2026") and https://egyptera.org/en/TarrifAug2024.aspx ("Electricity Tariff Starting From 1/9/2024"). Saved in `EgyptERA/`.
  - Household price sheet https://egyptera.org/ar/downloads/AwarenessPublication/Tariff2021.pdf (`EgyptERA/Tariff2021.pdf`, p.1-2).
  - Decree 207 of 2023 (`EgyptERA/Tarrifdesision.pdf`).
- **Central Bank of Egypt** monthly statistical bulletins 335-347 and 354. See `EGY_fx_tax.md`.
- **Egyptian Tax Authority**, VAT Law 67/2016, English text. See `EGY_fx_tax.md`.
- **EAPP flows**: `data-source/raw/EAPP/eapp_interconnections.csv`, as used by the explorer.

## 4. The series

### 4.1 Generation (GWh, fiscal year July-June)

| FY | Thermal | Hydro | Wind | Solar | Other | Total |
|---|---|---|---|---|---|---|
| 2014/15 | 159,333 | 13,822 | 1,444 | 0 | 276 | 174,875 |
| 2015/16 | 170,363 | 13,545 | 2,058 | 168 | 186 | 186,320 |
| 2016/17 | 173,762 | 12,850 | 2,200 | 580 | 158 | 189,550 |
| 2017/18 | 181,006 | 12,726 | 2,334 | 537 | 157 | 196,760 |
| 2018/19 | 181,994 | 13,121 | 3,018 | 1,525 | 185 | 199,843 |
| 2019/20 | 173,500 | 15,038 | 4,233 | 4,430 | 156 | 197,357 |
| 2020/21 | 179,666 | 14,769 | 5,257 | 4,945 | 157 | 204,794 |
| 2021/22 | 188,867 | 14,646 | 5,784 | 4,753 | 170 | 214,220 |
| 2022/23 | 189,977 | 15,458 | 5,665 | 4,977 | 175 | 216,252 |
| 2023/24 | 202,401 | 15,056 | 6,338 | 5,293 | 196 | 229,284 |
| 2024/25 | 208,202 | 16,438 | 8,417 | 6,832 | 203 | 240,091 |

Solar includes Kuriemat ISCC output, for example 733 GWh in 2018/19 and 479 GWh in 2020/21. The 2018/19 report gives Benban PV 792 GWh that year.

Natural gas was 83.67% of fuel (including BOOT) in 2023/24 and 79.06% in 2024/25. In 2020/21 it was 98.2%. Fuel oil makes up most of the rest.

### 4.2 Installed capacity (MW, 30 June)

| 30 June of | Thermal | Hydro | Wind | Solar | Total |
|---|---|---|---|---|---|
| 2015 | 31,734 | 2,800 | 547 | 140 | 35,220 |
| 2016 | 35,170 | 2,800 | 747 | 140 | 38,857 |
| 2017 | 41,321 | 2,800 | 747 | 140 | 45,008 |
| 2018 | 51,224 | 2,832 | 967 | 190 | 55,213 |
| 2019 | 53,274 | 2,832 | 1,127 | 1,120 | 58,353 |
| 2020 | 53,682 | 2,832 | 1,385 | 1,631 | 59,530 |
| 2021 | 52,970 | 2,832 | 1,385 | 1,631 | 58,818 |
| 2022 | 53,769 | 2,832 | 1,633 | 1,631 | 59,866 |
| 2023 | 53,304 | 2,832 | 1,632 | 1,674 | 59,442 |
| 2024 | 53,304 | 2,832 | 1,884 | 1,674 | 59,694 |
| 2025 | 52,729 | 2,832 | 2,884 | 2,374 | 60,819 |

Solar includes the 140 MW Kuriemat plant every year. In the CSV the `year` column is the fiscal year start (2014 = 30 June 2015).

### 4.3 Balance (GWh, fiscal year)

| FY | Generation | Imports | Exports | Energy sold (incl. exports) |
|---|---|---|---|---|
| 2014/15 | 174,875 | 51 | 730 | 146,906 |
| 2015/16 | 186,320 | 54 | 747 | 156,300 |
| 2016/17 | 189,550 | 65 | 333 | 151,606 |
| 2017/18 | 196,760 | 81 | 425 | 157,610 |
| 2018/19 | 199,843 | 70 | 641 | 151,908 |
| 2019/20 | 197,357 | 95 | 885 | 148,517 |
| 2020/21 | 204,794 | 170 | 1,591 | 154,176 |
| 2021/22 | 214,220 | 95 | 1,589 | 163,985 |
| 2022/23 | 216,252 | 94 | 1,437 | 169,580 |
| 2023/24 | 229,284 | 84 | 1,415 | 179,192 |
| 2024/25 | 240,091 | 89.9 | 704 | 188,776 |

### 4.4 Trade by partner (GWh, fiscal year; exports = Egypt outgoing and sold)

| FY | Libya exp / imp | Jordan exp / imp | Sudan exp | In-kind out / in (partner not stated) |
|---|---|---|---|---|
| 2014/15 | 46.7 / 4 | 683.3 / 47 | | |
| 2015/16 | 292 / 16.0 | 454.7 / 37.8 | | |
| 2016/17 | 104.6 / 0.1 | 228.8 / 65.3 | | |
| 2017/18 | 255 / 0 | 170 / 81 | | |
| 2018/19 | 327 / 0.3 | 314 / 69.7 | | |
| 2019/20 | 482 / 0 | 278 / 95 | 125 | excluded (982 GWh total out in the 2023/24 report) |
| 2020/21 | 610 / 0 | 492 / 170 | 489 | included |
| 2021/22 | 597 / 0 | 391 / 0 | 505 | 96 / 95 |
| 2022/23 | 446 / 0 | 364 / 0 | 532 | 95 / 94 |
| 2023/24 | 446 / 0 | 349.7 / 0 | 532 | 87 / 84 |
| 2024/25 | 99.2 / 0 | 298.8 / 0 | 216.2 | 89.9 / 89.9 |

Syria and Lebanon (via Jordan) are printed as "-" in every year. No flows with Saudi Arabia appear up to June 2025. The 2023/24 report says the Egypt-Saudi project is "being implemented".

### 4.5 Peak load (MW)

| FY | MW | Date (chart label) |
|---|---|---|
| 2014/15 | 28,015 | 12/8/2014 (13/8/2014 in the 2015/16 report) |
| 2015/16 | 29,200 | 16/8/2015 |
| 2016/17 | 29,400 | 16/8/2016 |
| 2017/18 | 30,800 | 13/8/2017 |
| 2018/19 | 31,400 | 25/7/2018 |
| 2019/20 | 32,000 | 17/7/2019 |
| 2020/21 | 31,900 | 29/6/2021 |
| 2021/22 | 33,800 | 7/8/2021 |
| 2022/23 | 34,200 | 24/8/2022 (24/8/2023 in the 2023/24 report) |
| 2023/24 | 36,800 | 24/6/2024 (load reduction plan in force) |
| 2024/25 | 38,000 | 22/7/2024 |

### 4.6 Tariffs 2025

One tariff applied all year: Ministerial Decree No. 146 of 2024, from August 2024 consumption. EgyptERA labels it "August 2024 until April 2026". Prices exclude stamps.

**Households, 300 kWh a month.** The blocks apply to successive slices within the 101-650 kWh regime:

| Slice | Rate |
|---|---|
| First 200 kWh | 95 piasters (EGP 0.95) |
| 201-350 kWh | 155 piasters (EGP 1.55) |
| Customer service charge, 201-350 bracket (left out) | EGP 11 a month |

The energy bill for 300 kWh is 200 x 0.95 + 100 x 1.55 = EGP 345, or EGP 1.15/kWh on average.

**Other households.**

| Monthly consumption | Rate |
|---|---|
| Up to 100 kWh | 68 and 78 piasters (0-50 and 51-100 kWh) |
| 651-1,000 kWh | 210 piasters on every kWh from zero |
| Above 1,000 kWh | 223 piasters on every kWh from zero |

**Industry.** There is no industrial category. Rates are by voltage, "other subscribers":

| Voltage | Rate |
|---|---|
| Medium voltage, 22-11 kV (main reference) | 194 piasters/kWh |
| High voltage, 66-33 kV | 174 piasters/kWh |
| Extra-high voltage, 220-132 kV | 160 piasters/kWh |

The customer service charge for these voltages is EGP 35 a month (left out).

**FX.** 49.21 EGP/USD (2025 mean of CBE daily rates). This gives about USD 0.0234/kWh for households at 300 kWh, and USD 0.039/kWh for MV industry.

## 5. Comparison with the explorer

### 5.1 Generation (GWh). Ember calendar year Y; EEHC fiscal years

| Y | Ember total | Ember gas + oil | EEHC FY (Y-1)/Y total | EEHC FY Y/(Y+1) total | EEHC thermal FY Y/(Y+1) | Ember hydro | EEHC hydro FY Y/(Y+1) | Ember wind | EEHC wind | Ember solar | EEHC solar |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2015 | 181,837 | 166,217 | 174,875 | 186,320 | 170,363 | 13,683 | 13,545 | 1,895 | 2,058 | 42 | 168 |
| 2016 | 188,216 | 172,364 | 186,320 | 189,550 | 173,762 | 13,198 | 12,850 | 2,397 | 2,200 | 257 | 580 |
| 2017 | 193,267 | 177,711 | 189,550 | 196,760 | 181,006 | 12,788 | 12,726 | 2,110 | 2,334 | 658 | 537 |
| 2018 | 199,935 | 182,935 | 196,760 | 199,843 | 181,994 | 12,923 | 13,121 | 2,987 | 3,018 | 1,090 | 1,525 |
| 2019 | 200,835 | 180,974 | 199,843 | 197,357 | 173,500 | 13,121 | 15,038 | 4,980 | 4,233 | 1,760 | 4,430 |
| 2020 | 199,676 | 174,846 | 197,357 | 204,794 | 179,666 | 14,080 | 14,769 | 5,232 | 5,257 | 5,518 | 4,945 |
| 2021 | 210,468 | 184,294 | 204,794 | 214,220 | 188,867 | 14,904 | 14,646 | 5,486 | 5,784 | 5,784 | 4,753 |
| 2022 | 217,651 | 191,103 | 214,220 | 216,252 | 189,977 | 14,708 | 15,458 | 5,897 | 5,665 | 5,943 | 4,977 |
| 2023 | 223,189 | 195,945 | 216,252 | 229,284 | 202,401 | 15,052 | 15,056 | 5,939 | 6,338 | 6,253 | 5,293 |
| 2024 | 237,624 | 209,119 | 229,284 | 240,091 | 208,202 | 15,458 | 16,438 | 6,177 | 8,417 | 6,870 | 6,832 |
| 2025 | 241,613 | 208,318 | 240,091 | | | 14,840 | | 9,928 | | 8,527 | |

**Totals.** Ember's calendar totals lie between the two overlapping EEHC fiscal years in 2015-2017, 2020, 2021, 2023 and 2024. They are above both in 2018 (+92 GWh), 2019 (+992 GWh) and 2022 (+1,399 GWh).

**Lagged year labels.** Ember's year labels do not line up consistently with EEHC's:

- Ember 2024 hydro (15,458 GWh) equals EEHC FY 2022/23 hydro.
- Ember 2023 hydro (15,052) is within 4 GWh of EEHC FY 2023/24.
- Ember 2025 hydro (14,840) has no EEHC match yet.

**Solar.** Ember solar is lower than EEHC's next fiscal year in 2015, 2016, 2018 and 2019, when EEHC counts the gas-fired Kuriemat output as solar. Ember is higher in 2017 and in 2020-2023, and about equal in 2024 (6,870 vs 6,832). Ember probably counts distributed and private solar that EEHC does not count.

**Wind.** The ranking flips. Ember 2024 wind (6,177) is below EEHC FY 2024/25 (8,417). Ember 2025 (9,928) is above it. This is consistent with fast growth across the fiscal year.

**Gas and oil.** The EEHC data cannot check Ember's gas/oil split. They only give thermal in total and fuel use by type.

### 5.2 Capacity (MW). Ember end of year Y; EEHC 30 June

| Y | Ember total | EEHC 30 Jun Y | EEHC 30 Jun Y+1 | Ember gas + oil | EEHC thermal 30 Jun Y+1 | Ember wind | EEHC wind (Jun Y / Jun Y+1) | Ember solar | EEHC solar (Jun Y / Jun Y+1) | Ember bioenergy |
|---|---|---|---|---|---|---|---|---|---|---|
| 2015 | 33,840 | 35,220 | 38,857 | 30,180 | 35,170 | 750 | 547 / 747 | 40 | 140 / 140 | 70 |
| 2016 | 34,490 | 38,857 | 45,008 | 30,810 | 41,321 | 750 | 747 / 747 | 60 | 140 / 140 | 70 |
| 2017 | 38,180 | 45,008 | 55,213 | 34,380 | 51,224 | 750 | 747 / 967 | 180 | 140 / 190 | 70 |
| 2018 | 54,820 | 55,213 | 58,353 | 50,030 | 53,274 | 1,130 | 967 / 1,127 | 760 | 190 / 1,120 | 70 |
| 2019 | 58,690 | 58,353 | 59,530 | 53,000 | 53,682 | 1,130 | 1,127 / 1,385 | 1,650 | 1,120 / 1,631 | 80 |
| 2020 | 59,680 | 59,530 | 58,818 | 53,750 | 52,970 | 1,380 | 1,385 / 1,385 | 1,640 | 1,631 / 1,631 | 80 |
| 2021 | 61,030 | 58,818 | 59,866 | 54,780 | 53,769 | 1,640 | 1,385 / 1,633 | 1,660 | 1,631 / 1,631 | 120 |
| 2022 | 60,890 | 59,866 | 59,442 | 54,610 | 53,304 | 1,640 | 1,633 / 1,632 | 1,690 | 1,631 / 1,674 | 120 |
| 2023 | 60,890 | 59,442 | 59,694 | 54,220 | 53,304 | 1,890 | 1,632 / 1,884 | 1,820 | 1,674 / 1,674 | 130 |
| 2024 | 61,930 | 59,694 | 60,819 | 54,220 | 52,729 | 2,200 | 1,884 / 2,884 | 2,550 | 1,674 / 2,374 | 130 |
| 2025 | 63,480 | 60,819 | | 54,220 | | 3,030 | 2,884 / | 3,270 | 2,374 / | 130 |

**2015-2018.** Ember is below EEHC: by 1.4 to 5.0 GW in 2015, 4.4 to 10.5 GW in 2016, 6.8 to 17.0 GW in 2017, and 0.4 to 3.5 GW in 2018. Ember adds the 2016-2018 fast-track and Siemens plants later than EEHC.

**From 2020.** Ember is 0.2 to 2.7 GW above EEHC. The gaps:

- Ember thermal (gas + oil, 54.2 GW) is above EEHC thermal (52.7-53.3 GW). EEHC leaves out isolated units (149-156 MW). From 2024 it also notes gas units leased out to a private operator (288 MW at Hurghada, two units at Sharm El Sheikh, 14 gas turbines of 660 MW in total).
- Ember solar (3,270 MW in 2025) is above EEHC's grid solar (2,374 MW at June 2025).
- Ember has 130 MW of bioenergy, which EEHC does not report.

The gap is not fully explained.

### 5.3 Demand and trade (GWh)

| Y | Ember demand | Ember net imports | EEHC FY Y/(Y+1) gen + imp - exp | EEHC FY Y/(Y+1) net imports |
|---|---|---|---|---|
| 2015 | 181,143 | -694 | 185,627 | -693 |
| 2016 | 187,947 | -269 | 189,282 | -268 |
| 2017 | 192,922 | -345 | 196,416 | -344 |
| 2018 | 199,365 | -570 | 199,272 | -571 |
| 2019 | 200,044 | -791 | 196,567 | -790 |
| 2020 | 198,255 | -1,421 | 203,373 | -1,421 |
| 2021 | 209,001 | -1,467 | 212,726 | -1,494 |
| 2022 | 216,085 | -1,566 | 214,909 | -1,343 |
| 2023 | 221,796 | -1,393 | 227,953 | -1,331 |
| 2024 | 236,225 | -1,399 | 239,477 | -614 |
| 2025 | 240,213 | -1,400 | | |

**Net imports.** From 2015 to 2020, Ember's net imports for year Y equal EEHC's for the fiscal year July Y to June Y+1, within 1 GWh. Ember, or its source, has relabelled Egyptian fiscal years as calendar years for trade. From 2021 the match breaks.

Ember 2024 and 2025 (-1,399 and -1,400) do not reflect the fall to -614 GWh in FY 2024/25.

**Explorer trade file.** The explorer's trade file (EAPP net flows) has only Libya and Sudan. It misses Jordan, which was 299 to 683 GWh of exports a year in EEHC, and the in-kind energy.

| Calendar year | EAPP EGY->LBY | EEHC FY Y-1/Y | EEHC FY Y/Y+1 | EAPP EGY->SDN | EEHC FY Y-1/Y | EEHC FY Y/Y+1 |
|---|---|---|---|---|---|---|
| 2020 | 683.9 | 482 | 610 | 373.9 | 125 | 489 |
| 2021 | 512.2 | 610 | 597 | 492.2 | 489 | 505 |
| 2022 | 530.8 | 597 | 446 | 506.7 | 505 | 532 |
| 2023 | 660.0 | 446 | 446 | 483.0 | 532 | 532 |
| 2024 | 573.6 | 446 | 99.2 | 259.6 | 532 | 216.2 |

**EAPP 2024 to Libya is too high.** The EAPP 2024 flow to Libya (573.6 GWh) is more than EEHC's Libya exports over the 24 months from July 2023 to June 2025 (446 + 99.2 = 545.2 GWh). It fits only if most of the unallocated in-kind energy (87 + 89.9 GWh) went to Libya.

Libya's own statistics (GECOL, see LIBYA.md) give total imports of 660.5 GWh in 2023, equal to the EAPP 2023 figure, and 472.2 GWh in 2024.

## 6. Open doubts

1. **Fiscal years only, except 2022-2025.** EEHC monthly totals (CBE bulletin) are complete only from March 2021. They allow calendar totals for 2022-2025, but not by fuel and not for 2015-2021 (see section 8).
2. **Kuriemat ISCC counted as solar.** EEHC books the whole 140 MW plant and its output under solar (except in 2014/15). Most of that energy is gas-fired.
3. **Peak dates.** FY 2022/23 is dated 24/8/2022 in its own report and 24/8/2023 in the next one. The 2023 date falls outside the fiscal year, so the CSV uses 24/8/2022. FY 2014/15 is dated 12/8/2014 or 13/8/2014. The Arab Union of Electricity bulletin dates the 30,800 MW peak 13 Aug 2018, a year later than EEHC (13/8/2017).
4. **FY 2023/24 exports.** Exports to Libya (446) and Sudan (532) are identical to FY 2022/23. This could be a copy-over. Sudan's grid was disrupted by the war from April 2023.
5. **Trade basis changes.** The treatment of in-kind energy changes between editions (section 2). The 2019/20 total is 885 GWh without in-kind energy, or 982 GWh in the 2023/24 report.
6. **Revised capacities.** Capacity at 30/6/2017 is 45,008 MW in the 2016/17 report and 45,111 MW in the 2017/18 report (combined cycle 12,527 vs 12,630). The CSV keeps 45,008. The 2023/24 wind figure is printed as 1,844.32 in one table and 1,884.32 in another; the CSV keeps 1,884.32, which adds up to the total.
7. **Typo in the 2024/25 report.** Its generation-by-type table prints the 2023/24 Grand Total as 216,252 (the 2022/23 value). The company table and the 2023/24 report give 229,284. The CSV uses 229,284.
8. **Thermal fuel split.** Thermal output is not split by fuel. Ember's gas/oil split cannot be checked against national data.
9. **Consumption and losses.** "Energy sold" includes exports, BOOT and in-kind sales. Losses in GWh are not published.
10. **FX rate.** The rate is a computed mean of the CBE daily rates. No published calendar-year average was found.
11. **Values read from images.** The 2019/20, 2021/22, 2022/23 and 2024/25 reports are image-only, and some 2023/24 pages were also read from images. All their values were checked against printed totals where possible. The 2021/22 total grid (214,051.157) is 1.2 GWh above the sum of its parts.

## 7. Sources tried without result

- **CAPMAS.** Its electricity bulletin and energy balance are fiscal-year based. The CAPMAS metadata portal (censusinfo.capmas.gov.eg), with monthly informatics bulletins, does not resolve from the World Bank network. The Internet Archive has its catalogue pages, but I did not search them for an electricity table.
- **CBE historical exchange-rate form.** It is JavaScript-driven and returned no data to a scripted request. I used the monthly bulletins instead.
- **EEHC portal (eehc.gov.eg).** The current site has no annual reports or statistics. The reports are on moee.gov.eg.
- **OCR.** Tesseract or Windows OCR was not available. Image pages were read visually.

## 8. Follow-up: monthly and calendar-year data (added 2026-12-20)

### 8.1 What exists

**Monthly EEHC data are printed in the Central Bank of Egypt (CBE) Monthly Statistical Bulletin.**

- Table 49 (table 51 in 2015) is "Total Production and Consumption of Electricity", in million kWh. Its source line is "Egyptian Electricity Holding Company".
- Each issue gives five fiscal-year columns and the latest six or seven months.
- Items:
  - total generated and purchased power;
  - generated power (EEHC thermal and hydro, not split);
  - purchased power: wind and solar together; BOOT plants and interconnection countries together; industrial surplus;
  - in-kind energy in and out (from April 2025);
  - total uses, split into industrial, business, household and other;
  - energy sold to interconnection countries (to BOOT plants and interconnection countries together until September 2023).
- There is no split of thermal from hydro, or of wind from solar. There is no import or export figure by partner.

**What I could reach:**

- Excel files for issues No. 300 to 354 (URL pattern https://www.cbe.org.eg/-/media/project/cbe/listing/monthly-statistical-bulletin/real/real-sector-NNN.xlsx). Older numbers are not served under that pattern. The site's listing API is blocked by its firewall.
- PDF issues from the Internet Archive: Nov and Dec 2014, Dec 2015, Dec 2016, Dec 2019, Mar 2020, Dec 2020, Jan 2021, Mar 2021 and Oct 2021.
- Saved in `data-source/raw/EGY/CBE/real/` and `data-source/raw/EGY/CBE/bulletin_pdf/`.

**Monthly coverage:**

- **Complete, March 2021 to March 2026: 61 months, no gap.**
  - March to July 2021 were read from the image of the October 2021 PDF (issue 295, PDF p.78). The rest is parsed from the Excel files.
  - Overlapping issues give identical values: no revisions.
- Before March 2021 there are gaps:
  - 2015: February to August only.
  - 2016: February to August only (by the same pattern; not checked month by month).
  - 2017 and 2018: none.
  - 2019: March to December.
  - 2020: June to December.
  - 2021: January (February missing).
- So a monthly series from January 2015 is **not available** in the documents I could reach.

**Consistency check.** The 12 months July-June add up exactly to the bulletin's own fiscal-year column. Against the EEHC annual reports, the bulletin's fiscal-year totals are slightly different:

| FY | CBE monthly sum | EEHC annual report | Difference |
|---|---|---|---|
| 2021/22 | 213,182 | 214,220 | -0.5% |
| 2022/23 | 215,996 | 216,252 | -0.1% |
| 2023/24 | 229,062 | 229,284 | -0.1% |
| 2024/25 | 240,208 | 240,091 | +0.05% |

The bulletin series is a separate vintage, probably preliminary monthly data.

### 8.2 Calendar years from the monthly data (`EGY_generation_calendar.csv`)

| Calendar year | Total generated and purchased (GWh) | EEHC plants (thermal + hydro) | Wind + solar | BOOT + interconnection | Ember total | Ember vs monthly sum |
|---|---|---|---|---|---|---|
| 2022 | 216,045 | 197,859 | 10,791 | 7,377 | 217,651 | +0.7% |
| 2023 | 221,657 | 208,822 | 10,812 | 2,010 | 223,189 | +0.7% |
| 2024 | 236,852 | 224,171 | 12,303 | 363 | 237,624 | +0.3% |
| 2025 | 244,723 | 227,320 | 17,301 | 13 | 241,613 | -1.3% |

- **Basis.** Gross, the same concept as the EEHC "Grand Total" (generated plus purchased). It includes small purchases from interconnection countries, so it is not strictly domestic generation.
- **Exports.** Energy sold to interconnection countries is complete for 2024 (1,328 GWh) and 2025 (798 GWh). From April 2025 in-kind energy is reported separately.

### 8.3 Other candidates

- **EgyptERA "Electricity Observatory" monthly reports** (مرصد الكهرباء), January 2016 to May 2023. https://egyptera.org/ar/ElectricityObservatory.aspx. Samples saved in `EgyptERA/observatory/`.
  - The image-only summary page gives the monthly peak (MW, with date), the average daily energy (GWh/day) and source shares in %. It gives no monthly totals.
  - The April 2018 and April 2023 links point to the same file name, so one of those months is not retrievable.
- **UNSD Energy Statistics Database** (UNdata, "Electricity - Gross production", Egypt; page saved in `UNSD/`). It is **not a calendar series**:
  - 2020-2024 equal the EEHC fiscal year ending in that year. For example, 2024 = 229,284 = FY 2023/24, and 2021 = 204,637 = FY 2020/21 total grid.
  - 2012-2013 equal the fiscal year starting in that year.
  - 2014-2019 match neither.
- **Arab Union of Electricity.** Egypt's values are EEHC fiscal years labelled with the end year: the 2018 bulletin carries FY 2017/18.
- **Ember** labels the fiscal year starting in July of Y as Y (trade, 2015-2020). So the three compilers use three different labelling conventions for the same fiscal data.
- **CAPMAS.** The site is a JavaScript application and returns no documents to scripts. censusinfo.capmas.gov.eg does not resolve from the World Bank network. Not checked.
- **IEA Monthly Electricity Statistics.** Not checked.

### 8.4 Recommendation

- **Keep 2015-2021 fiscal.** The rule (monthly data covering the whole series) is not met: no complete monthly data exist for 2015-2020 in the reachable documents.
- **Calendar 2022-2025 is possible.** If a partial calendar series is acceptable, the CBE/EEHC monthly data support calendar totals for 2022-2025. They are only at the level of total, EEHC plants (thermal + hydro), and wind + solar.
- **Full conversion would need the missing issues.** It would take the CBE monthly bulletins of 2015-2021 (issues about 214 to 294), which the CBE site holds but blocks from this network.

## Exchange rate and taxes (tariff)


All sources accessed 2026-12-20. Saved copies are under `data-source/raw/EGY/`.

## 1. Exchange rate, calendar 2025

**49.21 EGP per USD** (mid rate), average of the Central Bank of Egypt (CBE) daily US dollar rates for 2025. Buying 49.156, selling 49.256.

This is a computed mean. The CBE does not publish a calendar-year average that I could find. Its annual report and balance of payments tables use fiscal years (July-June).

- Source: CBE, Monthly Statistical Bulletin, "Financial and Monetary Sector" Excel file, table 16 "Daily Exchange Rates for [month] (In LE per Foreign Currency Unit)", row "US dollar", columns Buy and Sell for every business day.
- Bulletins No. 335 (January 2025) to No. 346 (December 2025). URL pattern: https://www.cbe.org.eg/-/media/project/cbe/listing/monthly-statistical-bulletin/financial/financial-and-monetary-sector-NNN.xlsx, listed on https://www.cbe.org.eg/en/economic-research/economic-reports/monthly-statistical-bulletin (the listing shows only the latest issues; older numbers are still served).
- Saved as `CBE/financial-and-monetary-sector-335.xlsx` to `-347.xlsx` (and `-354.xlsx`, `external-sector-354.xlsx`).
- Monthly means (mid): Jan 50.42, Feb 50.49, Mar 50.61, Apr 51.07, May 50.21, Jun 50.03, Jul 49.25, Aug 48.48, Sep 48.22, Oct 47.58, Nov 47.40, Dec 47.57.
- The table note says the figures are "Average foreign exchange rates, according to CBE data".
- The CBE web page "Exchange Rates - Historical Data" (https://www.cbe.org.eg/en/economic-research/statistics/exchange-rates/historical-data) gives the same daily series through a form; it could not be queried by script.

## 2. Taxes on electricity in 2025

**VAT: electricity is exempt.**

- Value Added Tax Law No. 67 of 2016, "List of Goods and Services Exempted from VAT", item 22: "Electric current production, selling or supply".
- Source: Egyptian Tax Authority English translation, https://eta.gov.eg/sites/default/files/2024-02/Law-english-no.67-2016.pdf.pdf, PDF p.41. Saved as `ETA/Law-english-no.67-2016.pdf`. Later amendments (2023, 2025) were not checked article by article.

**Stamp duties (published by EgyptERA with the tariff):**

- Source: EgyptERA tariff page "Electricity Tariff Starting From 1/9/2024", table "Stamp value", https://egyptera.org/en/TarrifAug2024.aspx (saved as `EgyptERA/en_TarrifAug2024.aspx.html`). Legal basis given there: Law No. 111 of 1980, art. 96(a), as amended by Laws 104/1987, 224/1989 and 2/1993.
- Supply stamp: EGP 3 a year, all consumers (on contracting and each January).
- Consumption stamp: 3 piasters/kWh for commercial and lighting uses ("all consumers except residential and industrialists").
- Consumption stamp for industrial consumers: 0.6 piaster per 10 kWh (non-lighting uses).
- Households pay no consumption stamp.

**The published tariffs exclude these stamps.** The EgyptERA household price sheet is titled "أسعار بيع الكهرباء للاستخدامات المنزلية بدون دمغات" (household electricity prices without stamps); saved as `EgyptERA/Tariff2021.pdf`, p.2.

**Not covered.** Electricity bills in Egypt also collect other charges for third parties (for example a local cleaning fee). They are not electricity taxes and are not listed on the EgyptERA tariff page. I did not research them.

**Tariff basis.** The tariff page states that prices apply at a power factor of 0.92, and that the tariff is set on the CBE exchange rate and is reviewed if that rate changes.
