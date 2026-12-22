# Ethiopia: official electricity statistics, fiscal years 2013/14 to 2025/26

**Decisions in the explorer (21 December 2026), where they differ from the text below:**

- Series start in 2014-15. Exports: the National Bank's totals to 2020-21, EEP's after, partners from EEP. Capacity: the ministry's to 2021-22 (its 25 MW of thermal that year is Reppie, shown as bioenergy), EEP's from 2022-23. Reppie's output is inside thermal in 2019-20 and 2020-21.
- Household tariff with 15% VAT and the 0.5% regulatory fee (USD 0.0337); industry without (USD 0.0155).


Lot 5 of the Regional Power Explorer data review. All sources accessed 2026-12-20.

- Units: GWh and MW.
- Years are Ethiopian fiscal years. EEP and NBE both define them as 8 July to 7 July. Example: 2025/26 = 8 July 2025 to 7 July 2026. In the CSVs, `year` is the year in which the fiscal year starts.
- Saved documents are in `data-source/raw/ETH/`, in the subfolders NBE, EEP, EEU, MOWE, EEA and other.

## 1. Summary

| Block | Coverage | Source | Status |
|---|---|---|---|
| Generation by source | FY2013/14 to FY2025/26 | MoWE "Energy Sector Brief 2026" (to FY2020/21) and EEP "Facts in Brief 2025/26" (FY2021/22 on). The two agree exactly on FY2021/22 to FY2023/24. | Complete, fiscal years only |
| Generation, second series | FY2014/15 to FY2024/25 | NBE annual reports (data from EEP) | Kept apart: differs from the main series in FY2017/18, 2018/19, 2020/21 and 2021/22 |
| Generation by quarter | FY2022/23 Q2 to FY2024/25 Q4 | NBE quarterly bulletins | No calendar years: the quarter boundaries are not stated, and 2025/26 quarters are not yet out |
| Capacity | FY2013/14 to FY2025/26 | MoWE (net installed, to FY2023/24); EEP (installed, ICS, FY2022/23 on) | Two bases, flagged |
| Balance | FY2013/14 to FY2025/26 | MoWE (full balance to FY2023/24); EEP (generation, exports, sales for FY2024/25 and FY2025/26) | Losses missing for the last two years |
| Exports by partner | FY2018/19 to FY2025/26 | EEP Facts in Brief | Complete. Totals from FY2014/15 (NBE) |
| Exports, EAPP and mirror | calendar 2020-2022, 2024, 2025 (EAPP); 2014-2025 (Djibouti side) | EAPP bulletins (lot 5 EAPP review); INSTAD and BCD | For comparison |
| Imports | none | | None published; Ethiopia does not import |
| Peak | FY2018/19 to FY2025/26; Q3 and Q4 2025 | EEP Facts in Brief, "ICS peak load"; EAPP country profile (reported by Ethiopia) | No time published; EAPP gives only a record date |
| Tariffs 2025 | full year, five periods | EEU official Telegram posts and EEU tariff image | Complete, before tax |
| FX and taxes | 2025 | NBE daily rates (mean computed); EEU | See `ETH_fx_tax.md` |

**Main findings.**

1. **Ember's series is fiscal-year data with calendar labels.** For 2015 to 2022, Ember's hydro and net exports match EEP fiscal-year figures, labelled with the year in which the fiscal year starts. Example: Ember 2019 hydro is 14,400 GWh; FY2019/20 is 14,404 GWh. In 2023 the alignment shifts: Ember 2023 (17,787 GWh) equals FY2022/23 (17,708 GWh).
2. **The jump to 25.2 TWh (2024) is real but too steep.**
   - GERD came online in steps, and FY2024/25 reached 29,468 GWh.
   - The four NBE quarters nearest to calendar 2024 add up to 24,486 GWh. Ember shows 25,238 GWh, 3% more.
   - The four quarters nearest to calendar 2023 add up to 18,755 GWh. Ember shows 17,787 GWh, 5% less.
   - So Ember's 2023 to 2024 growth is +42%. The quarters give +31%.
3. **2025 (33.4 TWh) is plausible but cannot be checked.** It lies between FY2024/25 (29,468 GWh) and FY2025/26 (35,671 GWh). The NBE quarters for July to December 2025 are not yet published.
4. **Ember adds plants that EEP does not count.**
   - Solar: 20 to 142 GWh of generation and 20 MW. EEP has no grid solar.
   - Bioenergy: 310 MW. EEP has the 25 MW Reppie waste-to-energy plant only.
   - Oil: 100 MW. EEP says six diesel plants of about 99.7 MW "are not included due to decommissioning".
5. **EAPP flows.**
   - The explorer's EAPP 2024 row is wrong for Djibouti and Sudan. The bulletin quarters add up to 504.9 GWh to Djibouti, against 588.74 in the explorer, and 126.5 GWh to Sudan, against 188.01. Kenya is close: 1,308.2 against 1,320.32.
   - EEP fiscal-year exports are consistent with the bulletin figures.

## 2. Definitions

**Fiscal year.**

- EEP Facts in Brief 2025/26, PDF p.6: "All data contained herein are based on the 2018 EFY (Ethiopian Fiscal Year) - the period from July 8, 2025 to July 7, 2026."
- The 2024/25, 2024 and 2022/23 editions give the same definition for their years.
- NBE quarterly bulletin (Fourth Quarter 2024/25, PDF p.143): "Fiscal Year: July 8th to July 7th".
- The fiscal year runs from Hamle 1 to Sene 30 of the Ethiopian calendar.

**Generation.**

- EEP reports "ICS energy production": energy produced by the power plants of the interconnected system (ICS). The self-contained system (SCS) has had no output since FY2018/19 (NBE Table 2.1).
- EEP does not say whether this is gross or net of station use.
- MoWE prints "Total public and self-producer" generation, then "Station use and station loss", then "Net production". So MoWE's generation is gross.
- MoWE's FY2021/22 to FY2023/24 totals equal EEP's ICS production. So EEP's figure is gross too.
- There are no private producers in the figures.
- MoWE's "Thermal" row holds the Reppie waste-to-energy plant in recent years. For example, FY2019/20 thermal is 179 GWh. NBE and EEP report the same 179.4 GWh as "Biomass" (EEP Facts in Brief 2022/23, PDF p.14).

**Exports.** EEP "energy wholesales" to the utilities of Djibouti, Sudan and Kenya. The metering point is not stated.

- NBE's export volumes (Table 5.4 of its annual reports, "Source: Ethiopian Customs Commission and Ethiopian Electric Power") are the same series up to FY2023/24.
- From FY2024/25, NBE counts sales to bitcoin miners as exports, because they are paid in foreign currency. NBE's 8,569.9 million kWh for 2024/25 is therefore not cross-border trade.

**Imports.** None are published, and MoWE's balance has no import row.

**Consumption.**

- MoWE, to FY2023/24: final consumption. MoWE's identity holds every year: net production minus exports minus "Losses in conversion and distrib." equals consumption.
- EEP, for FY2024/25 and FY2025/26: EEP wholesale sales to domestic customers (EEU, high-voltage industry, the Ethio-Djibouti railway, data mining). This includes EEU's distribution losses. It is not the same quantity as MoWE's consumption.

**Capacity.** Two bases.

- MoWE: "Net installed capacity" by hydro, wind and thermal, reference date not stated. MoWE's "Wind" equals EEP wind plus geothermal in FY2023/24 (404 + 7.3 = 411). This is not explained.
- EEP: "Installed capacity (MW) of ICS as of [fiscal year]", plant by plant, so at fiscal year end.
- The FY2023/24 totals agree: 5,656 MW for MoWE and 5,656.5 MW for EEP.

**Peak.**

- EEP "ICS Peak Load (MW)". Not stated: gross or net, whether exports are included, the date or the time.
- Facts in Brief 2022/23, PDF p.16: "The ICS peak load data is a suppressed peak load and it does not reflect the true value and also 2014 EFY peak load not including tekeze." The 2014 EFY is FY2021/22. Tekeze was cut off during the Tigray war.

**Tariffs.**

- EEU retail tariff, ETB per kWh, before tax.
- Households pay one rate on the whole month's consumption: the rate of the band the consumption reaches. EEU: "use 350 kWh and all 350 kWh are charged at the 301 - 400 kWh rate". The bands are not successive slices.
- A household using 300 kWh therefore pays the 201-300 kWh rate on all 300 kWh.

## 3. Sources

### 3.1 Ministry of Water and Energy (MoWE)

**"Ethiopian Energy Sector Brief 2026"**, section 5 "Energy Balance and Electricity Statistics".

- Table "Ethiopian Electricity Statistics for Years 2013/14 - 2023/24 (Years 2006 - 2016 EFY)", PDF p.44 (printed p.43).
- Columns are headed 2014 to 2024. Each is the Gregorian year in which the fiscal year ends. Checked: column 2024 = 20,596 GWh = FY2023/24 in EEP.
- Rows used: generation by hydro, wind and thermal; station use; net production; exports; losses; consumption; net installed capacity by type.
- URL: https://mowe.gov.et/sites/default/files/resource/Ethiopian%20Energy%20Sector%20Brief%202026.pdf
- Saved as `MOWE/Ethiopian Energy Sector Brief 2026.pdf`.
- Weaknesses:
  - Exports print 1,000 GWh in both FY2018/19 and FY2019/20, which look rounded.
  - FY2015/16 exports print 166 GWh, against 511.3 GWh in NBE.
  - The sector split of consumption does not add up in FY2015/16. Only totals are used here.

**"Ethiopia Final Energy Balance of 2018"** (Ethiopian Energy Authority, prepared with the Ministry of Water, Irrigation and Electricity).

- Table "Ethiopian Electricity Statistics for Years 2008/9 - 2017/18", PDF p.20.
- Hosted by ESMAP RISE: https://rise.esmap.org/data/files/library/ethiopia/Electricity%20Access/Ethiopia_Final%20Energy%20Balance%20of%202018%20final.pdf
- Saved as `EEA/Ethiopia_Final Energy Balance of 2018 final.pdf`.
- Same generation figures as MoWE 2026 for FY2013/14 to FY2017/18. The wind row is mislabelled "Geothermal" and the exports row is shifted by one column. Not used as a source; it only confirms the MoWE values.

### 3.2 Ethiopian Electric Power (EEP) "Facts in Brief"

All four editions are listed on https://www.eep.com.et/?page_id=17536 ("Magazine").

| Edition | URL | Saved as | Pages used |
|---|---|---|---|
| 2025/26 (2018 EFY) | https://www.eep.com.et/wp-content/uploads/2026/10/Facts-in-brif-2019.pdf | `EEP/Facts-in-brif-2019.pdf` | p.6 (fiscal year); p.9-10 (capacity); p.11 (production by plant); p.12 (five-year production); p.13 (peak); p.16-17 (sales and exports, five years) |
| 2024/25 (2017 EFY) | https://www.eep.com.et/wp-content/uploads/2025/10/fact-and-bierf-pdf.pdf | `EEP/fact-and-bierf-pdf.pdf` | p.6; p.8 (capacity text); p.10-11 (production); p.12 (peak chart); p.14-15 (sales) |
| 2024 (2016 EFY), English | https://www.eep.com.et/wp-content/uploads/2024/10/English-2024-EEP-Facts-and-Brief.pdf | `EEP/English-2024-EEP-Facts-and-Brief.pdf` | Image-only PDF, read from page images. PDF p.6 (printed p.5); p.11 (printed p.10) capacity table; p.16 (printed p.15) peak; p.21 (printed p.20) sales |
| 2022/23 (2015 EFY) | https://www.eep.com.et/wp-content/uploads/2025/02/Facts-in-brif-2016-2.pdf | `EEP/Facts-in-brif-2016-2.pdf` | p.6; p.9 and p.11 (capacity); p.13-14 (production); p.16 (peak chart, image); p.21 (sales) |

Other EEP files saved but not used for numbers:

- `EEP/Ametawu-metset.pdf`: 2017 EFY performance magazine, in Amharic.
- `EEP/BUletine-2016.pdf`, `EEP/2016-Main-plan-2.pdf`, `EEP/EEP_2019_EC_Fiscal_Year_Plan_Booklet.pdf`.

The EEP financial reports page (https://www.eep.com.et/?page_id=798) has audited statements to 7 July 2024. They give no volumes by partner and were not downloaded.

### 3.3 National Bank of Ethiopia (NBE)

**Annual reports.** Listed on https://nbe.gov.et/publications-statistics/statistics/annual-report and saved in `NBE/`. Generation is Table 2.1 in each report.

| Report | URL | Table 2.1 page | Export volume, Table 5.4 |
|---|---|---|---|
| 2016/17 | https://nbe.gov.et/wp-content/uploads/2024/05/Annual-Report-2016-2017.pdf | PDF p.35 (printed p.35) | PDF p.76 |
| 2018/19 | https://nbe.gov.et/wp-content/uploads/2024/05/Annual-Report-2018-2019.pdf | PDF p.37 (printed p.34) | PDF p.82 (printed p.79) |
| 2020/21 | https://nbe.gov.et/wp-content/uploads/2024/09/Annual-Report-2020-2021.pdf | PDF p.37 (printed p.22) | PDF p.73 (printed p.58) |
| 2022/23 | https://nbe.gov.et/wp-content/uploads/2026/07/Annual-Report-2022-23.pdf | PDF p.40 (printed p.23) | |
| 2023/24 | https://nbe.gov.et/wp-content/uploads/2026/07/Annual-Report-2023-24.pdf | PDF p.41 (printed p.24) | PDF p.82 (printed p.65) |
| 2024/25 | https://nbe.gov.et/wp-content/uploads/2026/07/Annual-Report-2024-2025.pdf | PDF p.31 (printed p.23) | PDF p.75 (printed p.68). Exchange rates: Table 5.10, PDF p.86 (printed p.79) |

Also saved:

- `Annual-Report-2019-2020n.pdf` and `Annual-Report-2021-22.pdf`: both are scanned, with no text layer. Not needed, because the overlapping editions cover their years.

**Quarterly bulletins**, Table 2.5 "Electricity Generation by Sources" ('000 kWh). Listed on https://nbe.gov.et/publications-statistics/statistics/quarterly-bulletin and saved in `NBE/`:

| Bulletin | PDF page |
|---|---|
| `2023-24-Second-Quarter-Report-1.pdf` | p.16 |
| `2023-24-Third-Quarter-Report.pdf` | p.23 |
| `Fourth-Quarter-Report-2023-2024.pdf` | p.22 |
| `First-Quarter-Report-2024-25.pdf` | p.21 |
| `Second-Quarter-Report-2024-25-1.pdf` | p.21 |
| `Third_Quarter_Report_2024-25.pdf` | p.18 |
| `Fourth_Quarter_Report_2024-25.pdf` | p.18 (printed p.10) |

The first-quarter 2023/24 bulletin (`2023-24-First-Quarter-Report.pdf`) is a scan without text. Its quarter is covered by the next bulletin.

**Daily exchange rates.** See `ETH_fx_tax.md`.

### 3.4 Ethiopian Electric Utility (EEU), tariffs

**Official Telegram channel.** EEU's site links to it as "t.me/eeuethiopia". The public web view at https://t.me/s/eeuethiopia was searched for ታሪፍ (tariff), ማባዣ (multiplier), ኪ.ዋ.ሰ (kWh) and "tariff". The pages are saved as `EEU/telegram/page_*.html` and the post texts as `EEU/telegram/posts_*.txt`.

| Post | Date | Content |
|---|---|---|
| 6375 | 4 Sep 2024 | Council of Ministers approved the revision on Sene 13, 2016 EC (20 June 2024). It applies from Meskerem 1, 2017 EC (11 September 2024), in 16 quarterly steps over four years. |
| 7315 | 5 Mar 2025 | Image attached to post 7316: the full 2017 EC table by quarter (Meskerem; Tikimt-Tahsas; Tir-Megabit; Miyazia-Sene) for all customer classes, with service charges. Saved as `EEU/telegram/post7315_tariff_Tir-Megabit_2017.jpg`. |
| 8260 | 24 Jun 2025 | Rates for Miyazia 1 to Sene 30, 2017 EC, to four decimals. |
| 9114 | 19 Aug 2025 | Rates for Hamle 1, 2017 to Meskerem 30, 2018 EC. |
| 9634 | 13 Oct 2025 | Rates for Tikimt 1 to Tahsas 30, 2018 EC. |
| 8460 and 10522 | 14 Jul and 27 Dec 2025 | Worked bill examples showing VAT, the regulatory fee and the TV licence. |

**EEU tariff page**: https://www.eeu.gov.et/en/tariffs, saved as `EEU/eeu_tariffs_page_2026-12-20.html`.

- It shows the rates from October 2026 and the billing rule.
- Its link "Approved schedule (PDF, Amharic)", https://www.eeu.gov.et/media/254/New-Tariff.pdf, returns 404.

Ethiopian calendar dates were converted to Gregorian with the rule used by both EEP and NBE: Hamle 1 = 8 July, and the year starts on 11 September in 2024 and 2025. Checks:

- The EEP 2018 EFY note ("July 8, 2025 to July 7, 2026") matches the rule.
- EEU's post 9114 gives the increments over the previous quarter. 3.8387 + 0.4596 = 4.2983. This confirms the order of the quarters.

### 3.5 Other

Energy for Growth Hub, "Ethiopia Tariff Memo V3", July 2026, appendix, PDF p.6.

- https://energyforgrowth.org/wp-content/uploads/2026/07/Ethiopia_Tariff_Memo_V3.pdf, saved as `other/Ethiopia_Tariff_Memo_V3.pdf`.
- Secondary; used only to understand the four-year schedule. Its "After Year-1" 201-300 kWh rate of 3.84 ETB matches EEU's Miyazia-Sene 2017 rate.

## 4. The series

### 4.1 Generation (GWh, fiscal years), `ETH_generation.csv`

MoWE values to FY2020/21. EEP Facts in Brief 2025/26 values from FY2021/22.

| FY | Hydro | Wind | Thermal (MoWE) / Biomass (EEP) | Total |
|---|---|---|---|---|
| 2013/14 | 8,500 | 192 | | 8,692 |
| 2014/15 | 9,013 | 499 | 3 | 9,515 |
| 2015/16 | 9,674 | 786 | 1 | 10,461 |
| 2016/17 | 11,753 | 782 | | 12,535 |
| 2017/18 | 12,681 | 533 | | 13,214 |
| 2018/19 | 13,655 | 848 | | 14,503 |
| 2019/20 | 14,404 | 609 | 179 | 15,192 |
| 2020/21 | 14,943 | 818 | 1 | 15,762 |
| 2021/22 | 14,882.49 | 560.56 | 29.15 | 15,472.20 |
| 2022/23 | 17,126.12 | 575.62 | 6.58 | 17,708.31 |
| 2023/24 | 19,870.45 | 684.81 | 41.12 | 20,596.38 |
| 2024/25 | 28,669.88 | 798.03 | | 29,467.90 |
| 2025/26 | 34,728.69 | 942.30 | | 35,670.98 |

Overlap check, MoWE against EEP:

- FY2021/22: 15,472 against 15,472.20.
- FY2022/23: 17,709 against 17,708.31.
- FY2023/24: 20,596 against 20,596.38.
- Hydro and wind also agree in all three years.

GERD's share: EEP gives GERD 9,805.6 GWh in FY2024/25 (33.28% of generation) and 18,360.7 GWh in FY2025/26 (51.47%). The plant tables are on PDF p.10 of the 2024/25 edition and PDF p.11 of the 2025/26 edition.

### 4.2 The NBE series (GWh), `ETH_generation_nbe.csv`

| FY | Hydro | Thermal | Wind | Biomass | Total | Main series | Difference |
|---|---|---|---|---|---|---|---|
| 2014/15 | 9,014.0 | 7.6 | 497.7 | | 9,519.3 | 9,515 | +4 |
| 2015/16 | 9,674.2 | 5.3 | 785.5 | | 10,464.9 | 10,461 | +4 |
| 2016/17 | 11,752.8 | 2.9 | 783.8 | | 12,539.5 | 12,535 | +5 |
| 2017/18 | 13,253.8 | 144.3 | 519.6 | | 13,917.8 | 13,214 | +704 |
| 2018/19 | 13,211.6 | | 584.7 | 43.3 | 13,839.6 | 14,503 | -663 |
| 2019/20 | 14,403.8 | | 609.0 | 179.4 | 15,192.2 | 15,192 | 0 |
| 2020/21 | 14,850.4 | | 608.2 | 73.5 | 15,532.1 | 15,762 | -230 |
| 2021/22 | 14,914.4 | | 560.6 | 29.1 | 15,504.1 | 15,472.2 | +32 |
| 2022/23 | 17,126.1 | | 575.6 | 6.6 | 17,708.3 | 17,708.3 | 0 |
| 2023/24 | 19,868.4 | | 684.7 | 41.1 | 20,594.2 | 20,596.4 | -2 |
| 2024/25 | 28,671.7 | | 797.8 | | 29,469.6 | 29,467.9 | +2 |

- Each NBE edition repeats the previous edition's figures for the years they share, so NBE is consistent within itself.
- EEP's own editions disagree for some years:
  - FY2018/19: Facts in Brief 2022/23 gives 13,838.61 GWh, the same as NBE.
  - FY2020/21: Facts in Brief 2022/23 gives 15,790.09 GWh, a third value.
  - FY2021/22: the 2022/23 edition gives 16,078.19 GWh; the 2025/26 edition gives 15,472.20.
- The 2025/26 edition is EEP's latest and agrees with MoWE, which is why it is the main series.

### 4.3 Quarters (GWh, NBE), `ETH_generation_quarterly.csv`

| FY quarter | Hydro | Wind | Biomass | Total |
|---|---|---|---|---|
| 2022/23 Q2 | 4,035.0 | 221.5 | | 4,256.5 |
| 2022/23 Q3 | 4,524.5 | 157.6 | 2.1 | 4,684.2 |
| 2022/23 Q4 | 4,422.6 | 88.0 | 4.5 | 4,515.1 |
| 2023/24 Q1 | 4,542.7 | 122.2 | 13.9 | 4,678.8 |
| 2023/24 Q2 | 4,633.4 | 224.4 | 19.2 | 4,876.9 |
| 2023/24 Q3 | 5,198.1 | 199.8 | 6.9 | 5,404.8 |
| 2023/24 Q4 | 5,422.5 | 138.3 | 1.1 | 5,562.0 |
| 2024/25 Q1 | 6,367.6 | 135.0 | | 6,502.7 |
| 2024/25 Q2 | 6,793.7 | 223.2 | | 7,016.9 |
| 2024/25 Q3 | 7,511.8 | 270.0 | | 7,781.8 |
| 2024/25 Q4 | 7,998.6 | 169.6 | | 8,168.2 |

- The 2024/25 quarters add up exactly to the annual 29,469.6 GWh.
- The 2023/24 quarters add up to 20,522.6 GWh, against 20,594.2 GWh in the annual report. Press reports of EEP's 2024 briefing quote 20,522 GWh, the quarterly sum.
- NBE does not state the quarter boundaries. If they follow Ethiopian months, Q3 starts on 9 January and Q2 ends on 8 January. So the sums of four quarters in section 5 are only close to calendar years. They are not used as calendar figures in the CSVs.

### 4.4 Capacity (MW), `ETH_capacity.csv`

| FY end | MoWE net installed: hydro / wind / thermal / total | EEP installed (ICS): hydro / wind / geothermal / biomass / diesel / total |
|---|---|---|
| 2013/14 | 1,940 / 171 / 112 / 2,223 | |
| 2014/15 | 1,940 / 171 / 112 / 2,223 | |
| 2015/16 | 3,813 / 324 / 40 / 4,177 | |
| 2016/17 | 3,816 / 324 / 87 / 4,227 | |
| 2017/18 | 3,815 / 324 / 87 / 4,226 | |
| 2018/19 | 3,816 / 324 / 87 / 4,227 | |
| 2019/20 | 3,816 / 332 / 87 / 4,235 | |
| 2020/21 | 4,070 / 338 / 40 / 4,448 | |
| 2021/22 | 4,820 / 331 / 25 / 5,176 | |
| 2022/23 | 4,821 / 371 / 25 / 5,217 | 4,820.2 / 404 / 7.3 / 25 / - / 5,256.5 |
| 2023/24 | 5,220 / 411 / 25 / 5,656 | 5,220.3 / 404 / 7.3 / 25 / - / 5,656.5 |
| 2024/25 | | 7,613.70 / 469.84 / 7.3 / 25 / - / 8,115.84 |
| 2025/26 | | 9,212.40 / 504.00 / 7.30 / 25.00 / 0.42 / 9,749.12 |

- GERD's installed capacity was 750 MW at the end of FY2022/23, 1,150 MW at the end of FY2023/24 and 5,150 MW at the end of FY2025/26.
- The 2025/26 text (PDF p.9) gives hydro 9,220.20 MW and wind 503.84 MW. The table (PDF p.10) gives 9,212.40 MW and 504.00 MW. The table is used.
- EEP's parts for FY2023/24 add up to 5,656.6 MW against a printed 5,656.5 MW (rounding).

### 4.5 Balance (GWh), `ETH_balance.csv`

| FY | Generation | Exports | Losses | Consumption | Source |
|---|---|---|---|---|---|
| 2013/14 | 8,692 | 740 | 2,317 | 5,635 | MoWE |
| 2014/15 | 9,515 | 712 | 2,143 | 6,650 | MoWE |
| 2015/16 | 10,461 | 166 | 2,085 | 8,172 | MoWE |
| 2016/17 | 12,535 | 1,303 | 2,597 | 8,585 | MoWE |
| 2017/18 | 13,214 | 1,432 | 2,945 | 8,816 | MoWE |
| 2018/19 | 14,503 | 1,000 | 3,171 | 10,291 | MoWE |
| 2019/20 | 15,192 | 1,000 | 3,208 | 10,933 | MoWE |
| 2020/21 | 15,762 | 1,637 | 3,051 | 11,016 | MoWE |
| 2021/22 | 15,472 | 1,671 | 3,514 | 10,232 | MoWE |
| 2022/23 | 17,709 | 1,725 | 3,733 | 12,191 | MoWE |
| 2023/24 | 20,596 | 1,671 | 4,819 | 14,043 | MoWE |
| 2024/25 | 29,467.90 | 1,813.54 | n/p | 24,380.33 (EEP domestic sales) | EEP |
| 2025/26 | 35,670.98 | 2,145.54 | n/p | 32,488.01 (EEP domestic sales) | EEP |

n/p = not published. MoWE also prints station use, which is in the CSV source text.

EEP's domestic sales include data mining:

| FY | Data mining sales (GWh) |
|---|---|
| 2023/24 | 796.29 |
| 2024/25 | 6,986.87 |
| 2025/26 | 10,672.85 |

In FY2025/26 data mining was 30.8% of all EEP sales.

### 4.6 Exports by partner (GWh, EEP), `ETH_trade.csv`

| FY | Djibouti | Sudan | Kenya | Total |
|---|---|---|---|---|
| 2014/15 | | | | 729.8 (NBE) |
| 2015/16 | | | | 511.3 (NBE) |
| 2016/17 | | | | 1,305.5 (NBE) |
| 2017/18 | | | | 1,438.4 (NBE) |
| 2018/19 | 461.7 | 501.7 | | 968.59 (NBE 2020/21; the 2018/19 report printed 928.0; the partner sum is 963.4) |
| 2019/20 | 559.56 | 585.99 | | 1,145.25 (NBE) |
| 2020/21 | 527.45 | 1,109.77 | | 1,637.22 (NBE) |
| 2021/22 | 612.47 | 1,052.70 | | 1,665.17 |
| 2022/23 | 649.47 | 690.17 | 373.51 (from Nov 2022) | 1,713.15 (NBE 2023/24 report: 1,749.96) |
| 2023/24 | 527.80 | 271.64 | 980.10 | 1,779.54 |
| 2024/25 | 471.41 | 17.49 | 1,324.64 | 1,813.54 |
| 2025/26 | 552.35 | 0 | 1,593.19 | 2,145.54 |

- Press reports on 2024/25 mention trial sales to Tanzania. EEP's tables do not show them.
- The Ethiopia-Somalia (Somaliland) interconnector project page exists on eep.com.et, but no flows are published.

### 4.7 Peak (MW, EEP "ICS peak load"), `ETH_peak.csv`

| FY | Peak (MW) |
|---|---|
| 2018/19 | 2,603.7 |
| 2019/20 | 2,776.69 |
| 2020/21 | 2,792.95 |
| 2021/22 | 2,781.27 (without Tekeze; "suppressed") |
| 2022/23 | 3,255.20 |
| 2023/24 | 3,714.15 |
| 2024/25 | 4,916.71 |
| 2025/26 | 5,453.23 |

Two calendar-quarter peaks reported by Ethiopia to the EAPP are added from the lot 5 EAPP review: 5,437.16 MW (Q3 2025) and 5,361.58 MW (Q4 2025). The EAPP country profile https://eappool.org/members/country.php?c=eth gives them "as of" 26 September and 20 November 2025. Those dates may be the dates of the peaks or of the records; the page does not say. Both values sit below EEP's 5,453.23 MW for FY2025/26, which includes later months.

### 4.8 Tariffs 2025 (ETB per kWh, before tax), `ETH_tariffs.csv`

| Period in force (Ethiopian dates) | Household, 201-300 kWh band | EEU medium-voltage industry |
|---|---|---|
| 1-8 Jan 2025 (Tikimt 1 - Tahsas 30, 2017 EC) | 2.92 | 1.61 |
| 9 Jan - 8 Apr 2025 (Tir 1 - Megabit 30, 2017 EC) | 3.38 | 1.83 |
| 9 Apr - 7 Jul 2025 (Miyazia 1 - Sene 30, 2017 EC) | 3.8387 | 2.0506 |
| 8 Jul - 10 Oct 2025 (Hamle 1, 2017 - Meskerem 30, 2018 EC) | 4.2983 | 2.2714 |
| 11 Oct 2025 - 8 Jan 2026 (Tikimt 1 - Tahsas 30, 2018 EC) | 4.7580 | 2.4927 |

- **Day-weighted 2025 means, computed here:**
  - Households: 4.0316 ETB/kWh, which is USD 0.0291 at 138.3554 ETB/USD.
  - Medium-voltage industry: 2.1433 ETB/kWh, which is USD 0.0155.
- **Pre-reform rates** (before 11 September 2024): 2.00 ETB for the 201-300 kWh band and 1.19 ETB for medium-voltage industry.
- **Demand and service charges** are listed in the CSV and left out:
  - medium-voltage demand charge: 270.13, 297.23 and 324.34 ETB/kW in the last three periods;
  - monthly service charges.
- **Industrial category chosen:** EEU's medium-voltage industry, supplied at 15, 33, 45 or 66 kV. EEU's low-voltage industry pays more: 2.02 to 3.0889 ETB/kWh in 2025. Large industries connected above 66 kV buy from EEP, and their tariff was not found.

## 5. Comparison with the explorer

### 5.1 Generation: Ember (calendar labels) against the national fiscal years (GWh)

| Year | Ember total, current | Ember total, before refresh | Ember hydro | FY starting that year: total (hydro) | FY ending that year: total (hydro) |
|---|---|---|---|---|---|
| 2015 | 10,390 | 10,390 | 9,580 | 10,461 (9,674) | 9,515 (9,013) |
| 2016 | 12,470 | 12,470 | 11,640 | 12,535 (11,753) | 10,461 (9,674) |
| 2017 | 13,120 | 13,120 | 12,550 | 13,214 (12,681) | 12,535 (11,753) |
| 2018 | 14,230 | 14,230 | 13,650 | 14,503 (13,655) | 13,214 (12,681) |
| 2019 | 15,315 | 15,310 | 14,400 | 15,192 (14,404) | 14,503 (13,655) |
| 2020 | 15,622 | 15,620 | 14,940 | 15,762 (14,943) | 15,192 (14,404) |
| 2021 | 15,789 | 15,780 | 14,910 | 15,472 (14,882) | 15,762 (14,943) |
| 2022 | 17,415 | 17,410 | 16,770 | 17,708 (17,126) | 15,472 (14,882) |
| 2023 | 17,787 | 17,770 | 17,130 | 20,596 (19,870) | 17,708 (17,126) |
| 2024 | 25,238 | 25,200 | 24,420 | 29,468 (28,670) | 20,596 (19,870) |
| 2025 | 33,472 | 33,370 | 32,190 | 35,671 (34,729) | 29,468 (28,670) |

**2015 to 2022.**

- Ember's hydro is the hydro of the fiscal year that starts in the labelled year. It is exact for 2018 to 2021, to within 0.2%.
- Ember's net exports (generation minus demand) are the same fiscal-year exports:

| Year | Ember net exports | FY exports (MoWE or NBE) |
|---|---|---|
| 2016 | 1,300 | 1,303 (FY2016/17) |
| 2017 | 1,430 | 1,432 (FY2017/18) |
| 2018 | 1,000 | 1,000 (FY2018/19) |
| 2020 | 1,640 | 1,637 (FY2020/21) |
| 2022 | 1,750 | 1,749.96 (NBE, FY2022/23) |
| 2023 | 1,780 | 1,779.5 (FY2023/24) |

- So Ember's Ethiopia series is EEP's fiscal-year series, shifted to calendar labels. It is not calendar data.
- A fiscal year that starts in July covers half of the labelled year and half of the next. Calling it the starting year moves the series about six months earlier.

**2023 and 2024.**

- Ember 2023 (17,787 GWh) is FY2022/23 (17,708 GWh): the fiscal year ending in the labelled year, not the one starting in it.
- Ember's 2022 hydro (16,770 GWh) matches no fiscal year.
- The four NBE quarters nearest to calendar 2023 (Q3 2022/23 to Q2 2023/24) add up to 18,755 GWh. Ember 2023 is 5.2% below that.
- The four quarters nearest to calendar 2024 add up to 24,486 GWh, with hydro 23,782 GWh. Ember 2024 (25,238 GWh; hydro 24,420 GWh) is 3.1% above.
- So part of Ember's jump from 2023 to 2024 comes from mixing bases. The quarters give +31%; Ember gives +42%.

**2025.**

- Ember (33,472 GWh) sits between FY2024/25 (29,468 GWh) and FY2025/26 (35,671 GWh). That is where a calendar 2025 figure should be.
- The NBE quarters for July to December 2025 are not yet published, so 2025 cannot be checked.
- The rise is real. GERD produced 18,361 GWh in FY2025/26, and its installed capacity reached 5,150 MW by July 2026 (EEP).

**Fuels Ember shows that EEP does not count.**

| Fuel | Ember generation | Ember capacity | EEP |
|---|---|---|---|
| Solar | 20-142 GWh | 10-20 MW | No grid solar. MoWE lists the 100 MW Metehara solar IPP with "Negotiation terminated" (MoWE brief, PDF p.23). Off-grid solar is not in EEP's figures. |
| Bioenergy | 10-30 GWh | 120-310 MW | Reppie 25 MW only. Ember probably counts sugar-factory cogeneration, which no national source in this review reports. |
| Oil | 10 GWh in 2019 and 2020 | 90-140 MW | No generation since FY2017/18 in NBE. "6 diesel power plants with installed capacity of around 99.7 MW are not included due to decommissioning". The 2025/26 edition lists 0.42 MW of standby diesel. |
| Other renewables | 30 GWh from 2022 | 30 MW | EEP: Aluto Langano geothermal, 7.3 MW, no production in any year. |

### 5.2 Capacity: Ember against EEP

| Year | Ember total (hydro) | EEP or MoWE |
|---|---|---|
| 2023 | 5,660 (4,880) | 5,656.5 (5,220.3) at July 2024 |
| 2024 | 6,080 (5,220) | 8,115.84 (7,613.70) at July 2025 |
| 2025 | 10,170 (9,210) | 9,749.12 (9,212.40) at July 2026 |

- Ember's 2025 hydro matches EEP's hydro at July 2026.
- Ember's 2025 total is 421 MW higher than EEP's. Ember's bioenergy (310 MW), oil (100 MW), solar (20 MW) and other (30 MW) explain more than the gap. Ember's wind (500 MW) is close to EEP's 504 MW.
- The EAPP country profile gives 10,028.3 MW installed at the end of Q4 2025, as reported by Ethiopia. Its split: hydro 9,365; wind 544; gas turbine 87; geothermal 7.3; other 25. This is in the lot 5 EAPP review, `EAPP_capacity.csv`. It is the only calendar year-end figure. It counts 87 MW of gas turbines that EEP leaves out.
- The explorer's capacity KPI for 2025 should be EEP's 9,749.12 MW (July 2026), or the EAPP figure of 10,028.3 MW (December 2025), with the date and source stated.

### 5.3 Exports: EAPP (explorer file), EAPP bulletins and EEP (GWh)

| Partner | Year | Explorer (EAPP file) | EAPP bulletins (lot 5 EAPP review) | EEP, FY starting that year | EEP, FY ending that year | Djibouti side (INSTAD/BCD) |
|---|---|---|---|---|---|---|
| Djibouti | 2020 | 456.0 | 456 | 527.45 | 559.56 | 501.8 |
| Djibouti | 2021 | 554.1 | 555 (issue 3), 563 (issue 5) | 612.47 | 527.45 | 528.5 |
| Djibouti | 2022 | 643.2 | 643 | 649.47 | 612.47 | 616.2 |
| Djibouti | 2023 | 601.0 | not complete (Q4 missing) | 527.80 | 649.47 | 566.8 |
| Djibouti | 2024 | 588.74 | 504.9 (sum of 4 quarters) | 471.41 | 527.80 | 515.2 |
| Djibouti | 2025 | | 491.8 (sum of 4 quarters) | 552.35 | 471.41 | 476.5 |
| Sudan | 2020 | 955.2 | 955 | 1,109.77 | 585.99 | |
| Sudan | 2021 | 1,144.7 | 1,101 / 1,104 | 1,052.70 | 1,109.77 | |
| Sudan | 2022 | 881.9 | 882 | 690.17 | 1,052.70 | |
| Sudan | 2023 | 485.0 | not complete | 271.64 | 690.17 | |
| Sudan | 2024 | 188.01 | 126.5 | 17.49 | 271.64 | |
| Sudan | 2025 | | 0.6 | 0 | 17.49 | |
| Kenya | 2022 | 7.5 | 7 | 373.51 | | |
| Kenya | 2023 | 674.0 | not complete | 980.10 | 373.51 | |
| Kenya | 2024 | 1,320.32 | 1,308.2 | 1,324.64 | 980.10 | |
| Kenya | 2025 | | 1,409.6 | 1,593.19 | 1,324.64 | |

- The explorer's 2024 figures for Djibouti (588.74) and Sudan (188.01) do not match the EAPP bulletins (504.9 and 126.5). The lot 5 EAPP review found that the 2024 column of `eapp_interconnections.csv` was built wrongly.
- The bulletin figures for 2024 sit, as calendar figures should, between the two EEP fiscal years that overlap 2024:
  - Djibouti 504.9: between 471.4 and 527.8.
  - Sudan 126.5: between 17.5 and 271.6.
  - Kenya 1,308.2: between 980.1 and 1,324.6.
- EEP fiscal-year exports and EAPP calendar flows are consistent. They cannot be compared year for year without monthly data.
- EEP's FY2025/26 exports (2,145.5 GWh) are the first year above 2 TWh, driven by Kenya (1,593.2 GWh).

### 5.4 Demand

The explorer's demand is generation minus net exports. The fiscal-year figures are:

| FY | Generation minus exports (GWh) |
|---|---|
| 2023/24 | 20,596 - 1,671 = 18,925 (MoWE) |
| 2024/25 | 29,468 - 1,814 = 27,654 (EEP) |
| 2025/26 | 35,671 - 2,146 = 33,525 (EEP) |

- Ember's demand is 16,007 GWh (2023), 23,478 GWh (2024) and 31,122 GWh (2025).
- About 7 to 11 TWh of the recent demand is EEP's sales to data miners (6,986.9 GWh in FY2024/25; 10,672.9 GWh in FY2025/26). This explains why demand rose as fast as generation.

### 5.5 Tariffs

- Explorer: households USD 0.025/kWh, industry USD 0.03/kWh.
- 2025 household rate at 300 kWh: USD 0.021 to 0.034/kWh over the year, day-weighted mean USD 0.0291/kWh.
- EEU medium-voltage industry: USD 0.0155/kWh, day-weighted. That is half the explorer's industry value.
- The explorer's industry value may stand for a different class. EEU low-voltage industry pays USD 0.015-0.022/kWh, and EEP's high-voltage tariff was not found.

## 6. Open doubts

1. **Which generation series for FY2017/18 to FY2020/21.** MoWE (2026) and NBE (EEP data) differ by up to 704 GWh. EEP's own editions disagree too. MoWE is used because it matches EEP's latest edition where both exist. The doubt remains for FY2017/18 and FY2018/19.
2. **Calendar years.** No official calendar-year electricity series was found. That covers the Ethiopian Statistical Service, MoWE, NBE and EEP. NBE quarters come close, but their boundaries are not stated.
3. **MoWE exports.** FY2015/16 is printed as 166 GWh, against 511.3 GWh in NBE. FY2018/19 and FY2019/20 are printed as 1,000 GWh, which looks rounded. The balance identity still holds, so MoWE's losses or consumption for those years carry the same error.
4. **MoWE capacity.** "Net installed capacity" is not defined. Wind seems to include geothermal (FY2023/24). Thermal (25 MW from FY2021/22) is the Reppie waste-to-energy plant.
5. **Peak.** Definition, date and time are not published. EEP calls the FY2022/23 data "suppressed".
6. **VAT.** The texts of Proclamation No. 1341/2024 and of the Ministry of Finance directive (200 kWh exemption) were not retrieved. The rates are as stated by EEU.
7. **EEP high-voltage industrial tariff** (above 66 kV, sold by EEP directly) was not found.
8. **Tanzania.** Press reports trial exports in 2024/25. EEP's tables do not show them.

## 7. Sources tried without result

- **Ethiopian Statistical Service** (ess.gov.et): no electricity statistics found in a web search, and no calendar-year series.
- **Ethiopian Energy Authority / Ethiopian Petroleum and Energy Authority** (eea.gov.et): the domain does not resolve. The 2018 energy balance was found on ESMAP RISE instead.
- **www.mowe.gov.et** does not resolve; mowe.gov.et without "www" works.
- **EEU** "Approved schedule (PDF, Amharic)": https://www.eeu.gov.et/media/254/New-Tariff.pdf returns 404. The Internet Archive CDX service returned errors (503).
- **eep.com.et** without "www" does not resolve. EEP's news pages give no peak date.
- **NBE quarterly bulletins for 2025/26** are not yet on the NBE site.
- **NBE Annual Reports 2019/20 and 2021/22**: scans without text. Not needed.
- **A web search for an EEP record peak with date** found no official figure.

## Exchange rate and taxes (tariff)


All sources accessed 2026-12-20. Saved copies are under `data-source/raw/ETH/` in the repo.

## 1. Exchange rate, calendar 2025

**138.3554 ETB per USD**: mean of the 254 daily "indicative" rates the National Bank of Ethiopia (NBE) published for 2025. Computed here.

- The birr has floated since 29 July 2024. NBE: "the shift to a market-based exchange rate regime, implemented on July 29, 2024" (Quarterly Bulletin, Fourth Quarter 2024/25, PDF p.68, printed p.60; `NBE/Fourth_Quarter_Report_2024-25.pdf`).
- **NBE does not publish a calendar-year average.** It publishes fiscal-year and quarterly averages (below). So the 2025 average was computed from the NBE daily series.
- Daily series:
  - Page: https://nbe.gov.et/exchange/indicatives-rates/. NBE's text: "The 'Indicative Daily Exchange Rate' reflects the weighted average exchange rate calculated from FX transactions conducted by banks in the previous day."
  - Data: the page loads its figures from the NBE API `https://api.nbe.gov.et/api/filter-exchange-rates?date=YYYY-MM-DD`, field `weighted_average`, currency `USD`.
  - The API has a rate for 254 days. It has none for weekends and 7 weekday public holidays: 7 Jan, 18 Apr, 1 May, 5 May, 6 Jun, 4 Sep and 11 Sep 2025.
  - First rate: 125.9288 (1 Jan 2025). Last rate: 154.8885 (31 Dec 2025).
- Monthly means of the daily rates, computed here:

| Month | Days | Mean | Month | Days | Mean |
|---|---|---|---|---|---|
| Jan | 22 | 126.1420 | Jul | 23 | 136.7356 |
| Feb | 20 | 126.5112 | Aug | 21 | 140.4040 |
| Mar | 21 | 129.1396 | Sep | 20 | 143.8295 |
| Apr | 21 | 130.6840 | Oct | 23 | 148.6482 |
| May | 20 | 132.8780 | Nov | 20 | 153.7726 |
| Jun | 20 | 134.7124 | Dec | 23 | 154.9763 |

Averages that NBE does publish (Annual Report 2024/25, Table 5.10 "Official Exchange Rates of Birr per USD", column "Average Weighted Rate", PDF p.86, printed p.79; `NBE/Annual-Report-2024-2025.pdf`):

- Fiscal year 2024/25 (8 July 2024 to 7 July 2025): 119.3053. This spans the float, so it is not a 2025 figure.
- Quarter III 2024/25: 127.3614. The mean of the daily rates for January to March 2025 is 127.26.
- Quarter IV 2024/25: 132.7634. The mean of the daily rates for April to June 2025 is 132.73.
- The two pairs agree to within 0.1%. This is a check that the daily series is the same rate NBE averages.

The NBE quarterly bulletins for 2025/26 (July to December 2025) were not yet online on 20 December 2026. The list on https://nbe.gov.et/publications-statistics/statistics/quarterly-bulletin stops at 2024/25.

## 2. Taxes on electricity in 2025

**Tariffs are published before tax.** The EEU tariff page (https://www.eeu.gov.et/en/tariffs, saved as `EEU/eeu_tariffs_page_2026-12-20.html`) says: "Your bill also adds VAT at 15% (homes using under 200 kWh a month are exempt), a 0.5% regulator's fee and, above 50 kWh, a 10 ETB TV licence fee."

EEU's worked bill examples show the same items:

- Telegram post 8460 of 14 July 2025 and post 10522 of 27 December 2025.
- Each example adds:
  - VAT of 15% on the energy charge;
  - the service charge, plus 15% VAT on it;
  - a 0.5% regulatory fee on (energy charge + service charge);
  - 10 ETB for the Ethiopian Broadcasting Corporation TV licence above 50 kWh.
- Text in `EEU/telegram/posts_kwh.txt`.

| Item | Rate | Legal source |
|---|---|---|
| VAT | 15% | Value Added Tax Proclamation No. 1341/2024 (replaced Proclamation No. 285/2002). Its text was not retrieved: the Federal Negarit Gazeta copy is not online. The 15% rate is the one EEU applies. |
| VAT exemption, households under 200 kWh/month | exempt | Ministry of Finance directive on VAT for water, electricity and transport, 2024. It is listed by the IEA policy database as "Directive No. 1021/2024", and press reports give 5 September 2024 as the start. The directive text was not retrieved; EEU states the exemption on its tariff page. |
| Regulatory fee | 0.5% | Stated by EEU; the regulation behind it was not found. The regulator is the Ethiopian Petroleum and Energy Authority. |
| TV licence | 10 ETB per month, above 50 kWh | Stated by EEU; the legal text was not found. |

For the explorer: the EEU energy rates in `ETH_tariffs.csv` exclude all four items.
