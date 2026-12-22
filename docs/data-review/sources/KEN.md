# Kenya: official electricity statistics 2015-2025

**Decisions in the explorer (21 December 2026), where they differ from the text below:**

- Industry tariff: CI2 energy charge plus the monthly pass-through charges, without VAT and levies (USD 0.1338), not EPRA's all-in figure. Households: EPRA's all-in DC3 tariff, July-December (USD 0.2176).
- Trade partners: Uganda from Uganda's records (ERA, 2015-2024), Ethiopia from the EAPP bulletins; 2025 exports unsplit and 2025 imports from Uganda unknown (EAPP's first quarter of 2025 does not fit EPRA's figures).




## 1. Summary

| Block | Coverage | Source | Status |
|---|---|---|---|
| Generation by source | 2015-2025, calendar | KNBS Economic Survey, latest edition for each year (2020 to 2026 editions). Checked against Statistical Abstract 2026. | Complete. Ready to replace Ember. 2025 is provisional. |
| Balance (generation, imports, exports, sales, losses) | 2015-2025, calendar | KNBS Economic Survey, "Electricity Demand and Supply" tables | Complete. Every year adds up. |
| Capacity | 2015-2025, installed and effective at 31 December. Grid and captive split at 30 June 2024, 30 June 2025, 31 December 2025 and 30 June 2026. | KNBS Economic Survey. EPRA statistics reports for the captive split. | Complete. Fills the explorer's missing 2024-2025. |
| Trade | Calendar totals 2015-2025. Partner split by financial year (July-June), FY2015/16 to FY2025/26. | KNBS (totals). KPLC annual reports, five-year tables, with an EPRA cross-check (partners). | No partner split by calendar year is published. The explorer's Kenya-Uganda direction is wrong. |
| Peak demand | FY2015/16 to FY2025/26. Calendar 2018-2025. | KPLC annual reports (FY). EPRA reports (dates and calendar years). | Complete from 2018 for calendar years. 2015-2017 by FY only. |
| Tariffs 2025 | Domestic DC1-DC3, industrial CI1 and CI2, monthly pass-through charges, EPRA's all-in tariff for July-December 2025 | EPRA statistics reports; Schedule of Tariffs 2018 for tax rules | Usable. The 2023 tariff gazette could not be read. Levy rates come from older documents. |
| Exchange rate 2025 | Annual average | KNBS Economic Survey 2026, Table 6.19, source CBK | KES 129.30 per USD (provisional) |

## 2. Definitions

- **Calendar years.** KNBS publishes calendar years (January-December). KPLC and EPRA publish financial years (July-June). In the CSVs, a financial year has basis `FY Jul-Jun (2024-25)` and `year` is the year it starts. No financial year is relabelled as a calendar year.
- **Generation (KNBS).** Energy supplied by KenGen, independent power producers and the public off-grid stations run by KPLC and REREC. KNBS calls it "local generation".
  - The basis is net of the plants' own use. EPRA defines energy generated as "the net output of the power plants excluding their auxiliary loads", delivered "to the national grid and the publicly owned off-grid networks at the respective designated points of delivery" (EPRA FY2024/25 report, p.13; Jul-Dec 2025 report, p.11).
  - Captive plants (generation for own use by firms, 604 MW at June 2025) are not included. No official series of captive generation exists.
- **KNBS calendar figures are KPLC's monthly records added up.** For 2025 the check is exact. EPRA's report for FY2024/25 minus its July-December 2024 report, plus its July-December 2025 report, gives:

  | 2025 | Built from EPRA reports | KNBS |
  |---|---|---|
  | Geothermal | 5,981.60 | 5,981.6 |
  | Hydro | 3,462.25 | 3,462.3 |
  | Wind | 1,949.10 | 1,949.1 |
  | Imports | 1,721.12 | 1,721.1 |
  | Total generation and imports (12 monthly values) | 15,067.69 | 15,067.7 |

  - EPRA's interconnected thermal (1,386.0) is 94 GWh below KNBS thermal (1,480.2). KNBS thermal includes off-grid diesel, which KPLC puts at 88-90 GWh a year.
  - For hydro the EPRA half-years give 3,039.9 (2022), 2,648.8 (2023) and 3,630.5 (2024), against KNBS 3,039.9, 2,666.7 and 3,630.7.
- **Fuel names.**
  - KNBS "Thermal oil" is mapped to **Oil & Other Fossil**. These are diesel and heavy fuel oil engines, and gas turbines run on kerosene. EPRA: thermal generation is "primarily generated from heavy fuel oil and kerosene", Jul-Dec 2025 report, p.13. Kenya has no coal or gas plant on the grid.
  - "Co-generation" is mapped to **Bioenergy**. It was bagasse at Mumias until 2019 and the 2 MW Biojoule biogas plant after that. The KNBS energy balance labels it "Biofuel: Bagasse (Cogeneration)".
  - Geothermal is **Geothermal**. Ember files it under "Other Renewables".
- **Imports and exports.** These are gross purchases and sales by KPLC, not net flows.
  - Imports come from UETCL (Uganda), EEP (the Ethiopia 500 kV HVDC line, from November 2022), EEU (a small cross-border supply at Moyale, Ethiopia) and TANESCO (Tanzania, 400 kV line from 13 December 2024).
  - Exports are KPLC sales to Uganda and Tanzania.
- **Demand in the explorer's sense.** Generation plus imports minus exports. KNBS does not print this sum, so it is computed in the tables below.
  - KNBS prints "Total domestic demand", meaning sales to KPLC and rural electrification customers.
  - It also prints "Transmission and distribution losses", which are technical and non-technical losses.
- **Capacity (KNBS).** Installed and effective capacity at 31 December. It covers grid plants and public off-grid plants, and excludes captive plants.
  - From 2022 the KNBS total includes 200 MW labelled "Ethiopia HVDC". This is the contracted import capacity, not a Kenyan plant. The CSV gives it under the fuel `Imports`, with a computed total that leaves it out.
- **Peak.**
  - KPLC, by financial year: "System Peak Demand", the simultaneous maximum of the whole system. KPLC notes that "the peak demand shown includes export to Uganda".
  - EPRA: the highest load on the interconnected system. It occurs between 19:00 and 21:00.
  - Neither says whether the figure is gross or net of station use, or whether suppressed demand is included.

## 3. Sources

### KNBS (Kenya National Bureau of Statistics)

Downloaded directly from knbs.or.ke and saved in `KNBS/`. WebFetch failed on knbs.or.ke with a certificate error; Python with the system certificate store worked.

| Document | URL | Tables and pages used | Years taken |
|---|---|---|---|
| Economic Survey 2026 | https://www.knbs.or.ke/wp-content/uploads/2026/04/2026-Economic-Survey.pdf | T9.7 capacity, PDF p.270 (printed p.231). T9.8 generation, PDF p.271 (p.232). T9.10 demand and supply, PDF p.273 (p.234). T9.12(b) electricity balance, PDF p.275 (p.236). T6.19 exchange rates, PDF p.200 (p.161). | 2021-2025 |
| Economic Survey 2025 | https://www.knbs.or.ke/wp-content/uploads/2025/05/2025-Economic-Survey.pdf, and xlsx https://www.knbs.or.ke/wp-content/uploads/2025/05/Chapter-9-Energy.xlsx | T9.7, PDF p.289 (p.249). T9.8, PDF p.290 (p.250). T9.10, PDF p.292 (p.252). | 2020 |
| Economic Survey 2024 | https://www.knbs.or.ke/wp-content/uploads/2024/05/2024-Economic-Survey.pdf | T9.7, PDF p.269 (p.244). T9.8, PDF p.270 (p.245). T9.10, PDF p.272 (p.247). | 2019 |
| Economic Survey 2023 | https://www.knbs.or.ke/wp-content/uploads/2023/09/2023-Economic-Survey.pdf, and xlsx https://www.knbs.or.ke/wp-content/uploads/2024/04/2023-Economic-Survey-Kenya-Energy.xlsx | T9.7 and T9.8, PDF p.255 (p.219). T9.10, PDF p.258 (p.222). | 2018 |
| Economic Survey 2022 | https://www.knbs.or.ke/wp-content/uploads/2023/09/2022-Economic-Survey.pdf | T9.7(a) and T9.7(b), PDF p.239 (p.205). T9.8, PDF p.242 (p.208). | 2017 |
| Economic Survey 2021 | https://www.knbs.or.ke/wp-content/uploads/2024/07/Economic-Survey-2021.pdf | T9.7a and T9.7b, PDF p.202 (p.176). T9.8, PDF p.203 (p.177). | 2016 |
| Economic Survey 2020 | https://www.knbs.or.ke/wp-content/uploads/2023/09/2020-Economic-Survey.pdf | T9.6a, PDF p.188 (p.161). T9.6b, PDF p.189 (p.162). T9.7, PDF p.190 (p.163). | 2015 |
| Statistical Abstract 2026 | https://www.knbs.or.ke/wp-content/uploads/2026/12/2026-Statistical-Abstract.pdf | T9.1 capacity, T9.2 generation and imports, T9.3 sales by area, all PDF p.221 (p.218) | 2016-2025, used as a check |
| Chapter 9 Energy tables (xlsx, posted January 2026, the Statistical Abstract 2025 series) | https://www.knbs.or.ke/wp-content/uploads/2026/01/Chapter-9-Energy.xlsx | Sheet "TAB 9.1 9.2 & 9.3" | 2015-2024, used as a check, and for the 2015 solar zero |

Also saved but not needed for the series: `2026-Facts-and-Figures.pdf` and `Energy_2025-02.xlsx` (the Statistical Abstract 2024 series).


- The Statistical Abstracts round 2016-2018 to whole GWh. Apart from that rounding, they equal the Economic Survey values.
- The only real difference is 2018 cogeneration: 3.0 in the Statistical Abstract, 2.5 in the Economic Survey.
- Every year's balance adds up: generation plus imports equals domestic demand plus exports plus losses, within 0.1 GWh.

### EPRA (Energy and Petroleum Regulatory Authority)

epra.go.ke timed out. Every EPRA document was taken from the Internet Archive and is saved in `EPRA/`. Captures are cited as https://web.archive.org/web/CAPTURE/ORIGINAL-URL.

| Document (period) | Original URL | Capture | Used for |
|---|---|---|---|
| Statistics report, year ended 30 June 2026 | https://www.epra.go.ke/sites/default/files/2026-09/Energy%20&%20Petroleum%20Statistics%20Report%202026.pdf | 20261012065000 | T2.1 capacity (p.13). Imports by partner (p.15). Peak 2,514.28 MW on 29 June 2026 and FY trend (p.16). T2.4 base tariffs 2025/26 (p.26). T2.5 pass-through charges (p.27). Monthly imports (p.39). |
| Statistics report, FY ended 30 June 2025 | https://www.epra.go.ke/sites/default/files/2025-09/Statistics-Report-June-2025-Web.pdf | 20251118104123 | T2.1 capacity (p.13). Monthly generation (p.14). Generation by source and imports by partner (p.15). Peak 2,316.2 MW on 12 February 2025 and monthly peaks (p.16). T2.4 and T2.5 tariffs (p.27). Monthly imports (p.42). |
| Biannual report, July-December 2025 | https://epra.go.ke/sites/default/files/2026-03/Biannual%20Statistics%20Report%202025-2026.pdf | 20260922163041 | T2.1 capacity at 31 December 2025 (p.11). Half-year generation (pp.11-12). Imports, wheeling to Tanzania, peak 2,439.06 MW on 3 December 2025 (p.13). T2.3 base tariff (p.20). T2.4 all-in retail tariff (p.21). T2.7 purchases by producer (p.24). |
| Biannual report, July-December 2024 | https://www.epra.go.ke/sites/default/files/2025-03/Bi-Annual%20Energy%20%26%20Petroleum%20Statistics%20Report%202024_2025.pdf | 20250327074119 | Half-year generation (p.14). Peak 2,288.35 MW on 29 October 2024 (p.15). Hydro by half-year 2022-2024 (p.32). |
| Biannual report, July-December 2023 (file named "January - December 2023") | https://epra.go.ke/sites/default/files/2025-02/EPRA%20Statistics%20Report%20-%20January%20-%20December%202023.pdf | 20250516074047 | Peak 2,170.56 MW (p.10). Monthly peaks (p.13). Ethiopian imports in full commercial operation from 1 December 2023 (p.9). |
| Statistics report, FY ended 30 June 2024 | https://www.epra.go.ke/sites/default/files/2024-10/EPRA%20Energy%20and%20Petroleum%20Statistics%20Report%20FY%202023-2024_2.pdf | 20250526173838 | T2.1 capacity at 30 June 2024 (PDF p.12, printed p.10). Peak 2,177.13 MW on 21 February 2024 and Fig. 2.4 FY peaks 2014/15-2023/24 (PDF p.14, printed p.12). An earlier capture (20241109085717) is cut at 1 MB. |
| Statistics report, FY ended 30 June 2023 | https://www.epra.go.ke/wp-content/uploads/2023/12/Energy-and-Petroleum-Stats-Report-2023.pdf | 20240814092053 | Fig. 1.0 calendar-year peaks 2018-2022 (p.9). FY peak 2,149 MW on 14 December 2022 (p.11). The same report was re-uploaded as `2025-02/Energy and Petroleum Stats Report 2022.pdf` (capture 20250516073234, also saved). |
| Biannual report, July-December 2022 | https://www.epra.go.ke/wp-content/uploads/2023/04/new-biannual-report.pdf | 20231206121545 | Peak 2,149 MW on 14 December 2022 (p.10). HVDC line commissioned November 2022 (p.18). |
| Statistics report, FY ended 30 June 2022 | https://www.epra.go.ke/wp-content/uploads/2023/01/Energy-and-Petroleum-Statistics-Report.pdf | 20231212045113 | Peak 2,056.67 MW on 14 June 2022 (pp.5, 9) |
| Statistics report 2021 (FY2020/21) | https://epra.go.ke/sites/default/files/2025-02/Energy%20%20Petroleum%20Statistics%20Report-2021.pdf | 20250516082659 | Peak 1,994 MW on 8 June 2021. Monthly peaks January 2020 to June 2021 (p.12). |
| Biannual report, July-December 2020 | https://www.epra.go.ke/wp-content/uploads/2021/08/Bi-Annual-Energy-and-Petroleum-Statistics-Report-July-December-2020.pdf | 20240610231544 | Peak 1,976 MW on 10 December 2020 (p.8). An earlier capture is cut at 1 MB. |
| Energy Statistics Report 2020 (January 2019 to June 2020) | https://epra.go.ke/sites/default/files/2025-02/Energy%20Statistics%20Report%202020.pdf | 20250516074345 | 1,912 MW in October 2019. 1,926 MW on 19 February 2020 (p.11). |
| Energy and Petroleum Statistics Report 2019 | https://www.epra.go.ke/wp-content/uploads/2020/09/Energy-and-Petroleum-Statistics-Report-2019.pdf | 20220201063439 | 1,859 MW in November 2018 (pp.2, 11) |
| Integrated Annual Report 2022-2023 | https://www.epra.go.ke/sites/default/files/2026-08/EPRA%20Annual%20Report%202022-%202023.pdf | 20261017153404 | T5.2, "ERC Levy" 0.03 KES/kWh in each month (PDF p.43, printed p.41) |
| Integrated Annual Report 2023-2024 | https://www.epra.go.ke/sites/default/files/2026-08/EPRA%20Annual%20Report%202023%20-%202024.pdf | 20261017153412 | Electricity levy revenue (note 7, PDF p.90) |
| Retail Electricity Tariffs Setting Guidelines 2022; KPLC abridged tariff application 2023 | https://www.epra.go.ke/wp-content/uploads/2023/01/Retail-electricity-Tariffs-Setting-Guidelines-2022_by-RO-06-Dec-2022.pdf; https://www.epra.go.ke/wp-content/uploads/2023/01/ABRIDGED-KPLC-TARIFF-2023.pdf | 20240808025841; 20230921121339 | Background only: tariff structure, and the proposal to cut the lifeline band from 100 to 30 kWh |

### KPLC (Kenya Power and Lighting Company)

Saved in `KPLC/`. www.kplc.co.ke fails the TLS handshake, but kplc.co.ke works.

| Document | URL | Pages used |
|---|---|---|
| Integrated Annual Report 2026 (FY2025/26) | https://kplc.co.ke/storage/01M94TXN8T4AP201S406H41VXE.pdf | Table 1 "Power System Operation Statistics for 5 Years", FY2021/22 to FY2025/26: imports by source, exports, peak, losses (PDF pp.257-259). Table 8-7 sales (PDF p.104). Note 8 imports by source (PDF p.244). |
| Integrated Annual Report 2025 (FY2024/25) | https://kplc.co.ke/storage/01KB4JTB49DXJ81DG79JVEE0M3.pdf | Table 1, FY2020/21 to FY2024/25 (PDF p.259). Note 8(vi) imports: UETCL 226, EEP 1,268, EEU 6, TANESCO 34 GWh (PDF p.171). Unit sales incl. exports (PDF p.167). REP levy payable (PDF p.206). |
| Integrated Annual Report 2024 (FY2023/24) | https://kplc.co.ke/storage/01JDRPZS8NZ473CWE2XCSQ1REJ.pdf | Cross-check of imports by source |
| Annual Report 2023 (FY2022/23) | https://kplc.co.ke/storage/01J1AF61SZX223MXPQ13RNFBKY.pdf | Table 1, FY2018/19 to FY2022/23 (PDF pp.224-225) |
| Annual Report 2022 (FY2021/22) | https://kplc.co.ke/storage/01J199X5D4WQQ1XEK07HM6WJYZ.pdf | Cross-check |
| Annual Report 2020-2021 | Internet Archive 20230330235533 of https://www.kplc.co.ke/img/full/KPLC%20ANNUAL%20REPORT%202020-2021.pdf | Table 1, FY2015/16 to FY2020/21 (PDF p.178, printed p.176). This table leaves out the "export to Uganda" row. |
| Annual Report 2016/2017 | Internet Archive 20210102201344 of https://kplc.co.ke/img/full/GytMwKxeRgrt_KPLC%202016%20-%202017%20Annual%20Report%20Website.pdf | Table 1 (rotated), FY2012/13 to FY2016/17: export to Uganda (PDF pp.183-184). Table 2 regional maximum demand (PDF p.185). |
| Annual Report 2015 (FY2014/15) | Internet Archive 20160327152625 of http://kplc.co.ke:80/img/full/jSsYVq47rObE_KENYA%20POWER%20ANNUAL%20REPORT%202015%20-%20FOR%20WEB.pdf | Not used in the CSVs (before 2015) |
| Schedule of Tariffs 2018 (scanned) | Internet Archive 20180826201638 of http://kplc.co.ke:80/img/full/2BpGlohlLUd7_Schedule%20of%20Tariffs%20-%202018.pdf | Part II "Method DC-Ordinary" (p.3). Part III para 6 "Taxes and Levies" (p.17). Read from page images: no OCR is installed. |
| Tariff FAQ page | https://kplc.co.ke/faq/tariff (saved `kplc_faq_tariff_page_2026-12-20.html`) | A customer moves to the lifeline category when average use over three months falls below 30 units |

### Law and tax (`LAW/`)

- Energy Act 2019, EPRA copy, Internet Archive 20250526172257 of https://www.epra.go.ke/sites/default/files/Documents/Energy-Act-2019.pdf:
  - s.20(1)(a), EPRA levies (PDF p.35);
  - s.144, electricity sales levy of up to 5% (PDF p.108).
- KRA "Value Added Tax" page: https://www.kra.go.ke/individual/filing-paying/types-of-taxes/value-added-tax (16% general rate).
- Secondary, not cited for values: an EPRA/KPLC infographic on the April 2023 tariffs (`OTHER/`). It shows the domestic bands as customer groups with customer counts.

## 4. The series

### Generation by source (GWh, calendar year, KNBS)

Total = domestic generation. Imports are printed beside generation by KNBS.

| Year | Geothermal | Hydro | Wind | Solar | Oil & Other Fossil | Bioenergy | Total | Imports |
|---|---|---|---|---|---|---|---|---|
| 2015 | 4,520.7 | 3,463.3 | 59.7 | 0.0 | 1,412.1 | 0.0 | 9,455.8 | 58.8 |
| 2016 | 4,484.2 | 3,959.9 | 56.4 | 0.0 | 1,470.9 | 0.1 | 9,971.4 | 86.3 |
| 2017 | 4,756.3 | 2,776.8 | 61.3 | 0.0 | 2,534.1 | 1.9 | 10,130.3 | 229.6 |
| 2018 | 5,127.8 | 3,986.4 | 375.6 | 13.7 | 1,545.8 | 2.5 | 11,051.7 | 130.3 |
| 2019 | 5,234.7 | 3,205.3 | 1,562.7 | 92.3 | 1,313.3 | 0.3 | 11,408.6 | 212.0 |
| 2020 | 5,059.8 | 4,232.7 | 1,331.4 | 88.4 | 754.5 | 0.2 | 11,466.9 | 136.7 |
| 2021 | 5,037.0 | 3,675.0 | 1,984.8 | 167.4 | 1,262.0 | 0.5 | 12,126.7 | 288.0 |
| 2022 | 5,517.5 | 3,039.9 | 2,143.0 | 383.7 | 1,584.9 | 0.3 | 12,669.4 | 316.0 |
| 2023 | 6,032.1 | 2,666.7 | 2,008.1 | 491.5 | 1,305.7 | 0.2 | 12,504.3 | 919.3 |
| 2024 | 5,551.0 | 3,630.7 | 1,797.7 | 460.4 | 1,129.5 | 0.0 | 12,569.3 | 1,532.6 |
| 2025* | 5,981.6 | 3,462.3 | 1,949.1 | 473.4 | 1,480.2 | 0.0 | 13,346.6 | 1,721.1 |

Notes:

- \* 2025 is provisional in both the Economic Survey 2026 and the Statistical Abstract 2026.
- The Economic Survey prints "-" ("Negligible") for solar in 2015-2017. The Statistical Abstracts print 0.
- In 2015-2016 thermal includes emergency power producers (Aggreko): 64.5 and 26.2 GWh.
- For 2025, Table 9.10 of the Economic Survey 2026 prints "Local generation" 13,343.9. That is 2.7 GWh below the sum of its own Table 9.8, and below total supply minus imports. The CSV uses 13,346.6, as in the Statistical Abstract 2026.

### Balance (GWh, calendar year, KNBS)

| Year | Generation | Imports | Exports | Domestic demand (sales) | T&D losses | Losses, % of supply (computed) | Demand = gen + imp - exp (computed) |
|---|---|---|---|---|---|---|---|
| 2015 | 9,455.8 | 58.8 | 46.7 | 7,826.4 | 1,641.5 | 17.3% | 9,467.9 |
| 2016 | 9,971.4 | 86.3 | 39.1 | 8,053.2 | 1,965.4 | 19.5% | 10,018.6 |
| 2017 | 10,130.3 | 229.6 | 12.3 | 8,410.1 | 1,937.5 | 18.7% | 10,347.6 |
| 2018 | 11,051.7 | 130.3 | 35.2 | 8,702.3 | 2,444.5 | 21.9% | 11,146.8 |
| 2019 | 11,408.6 | 212.0 | 16.2 | 8,854.0 | 2,750.5 | 23.7% | 11,604.4 |
| 2020 | 11,466.9 | 136.7 | 16.5 | 8,796.4 | 2,790.7 | 24.1% | 11,587.1 |
| 2021 | 12,126.7 | 288.0 | 18.2 | 9,565.4 | 2,831.0 | 22.8% | 12,396.5 |
| 2022 | 12,669.4 | 316.0 | 21.3 | 10,008.4 | 2,955.7 | 22.8% | 12,964.1 |
| 2023 | 12,504.3 | 919.3 | 33.8 | 10,320.6 | 3,069.2 | 22.9% | 13,389.8 |
| 2024 | 12,569.3 | 1,532.6 | 42.8 | 10,751.7 | 3,307.4 | 23.5% | 14,059.1 |
| 2025* | 13,346.6 | 1,721.1 | 200.3 | 11,783.5 | 3,083.9 | 20.5% | 14,867.4 |

### Installed capacity at 31 December (MW, KNBS)

Grid and public off-grid plants; captive plants are excluded. Effective capacity is in the CSV.

| Year | Geothermal | Hydro | Oil & Other Fossil | Wind | Solar | Bioenergy | Imports (Ethiopia HVDC) | Total as printed | Total excl. imports (computed) |
|---|---|---|---|---|---|---|---|---|---|
| 2015 | 627.0 | 820.4 | 833.6 | 26.1 | 0.6 | 26.0 | | 2,333.7 | 2,333.7 |
| 2016 | 652.0 | 818.7 | 801.6 | 26.1 | 0.6 | 28.0 | | 2,327.0 | 2,327.0 |
| 2017 | 652.0 | 826.2 | 806.9 | 26.1 | 0.7 | 28.0 | | 2,339.9 | 2,339.9 |
| 2018 | 663.0 | 826.2 | 807.7 | 336.1 | 50.7 | 28.0 | | 2,711.7 | 2,711.7 |
| 2019 | 828.4 | 826.2 | 749.3 | 336.1 | 51.0 | 28.0 | | 2,818.9 | 2,818.9 |
| 2020 | 863.1 | 834.0 | 749.1 | 336.1 | 52.5 | 2.0 | | 2,836.7 | 2,836.7 |
| 2021 | 863.1 | 838.1 | 677.8 | 436.1 | 172.5 | 2.0 | | 2,989.6 | 2,989.6 |
| 2022 | 950.0 | 838.9 | 681.9 | 436.1 | 212.5 | 2.0 | 200.0 | 3,321.3 | 3,121.3 |
| 2023 | 940.0 | 839.3 | 613.8 | 436.1 | 212.5 | 2.0 | 200.0 | 3,243.6 | 3,043.6 |
| 2024 | 940.0 | 838.7 | 605.8 | 436.1 | 212.5 | 2.0 | 200.0 | 3,235.1 | 3,035.1 |
| 2025* | 940.0 | 839.7 | 606.8 | 436.1 | 212.5 | 2.0 | 200.0 | 3,237.0 | 3,037.0 |

**Captive and off-grid capacity (EPRA).** At 30 June 2025, EPRA counts:

- 3,192.0 MW interconnected (including the 200 MW import);
- 603.8 MW captive: solar 300.5, bioenergy 161.8, waste heat 83.5, hydro 33.0, thermal 21.3, geothermal 3.7;
- 45.0 MW off-grid.

Captive solar grew from 229.2 MW (June 2024) to 300.5 MW (June 2025), 326.7 MW (December 2025) and 373.3 MW (June 2026). Interconnected geothermal reached 1,010 MW in June 2026, after two 35 MW Menengai plants. All these rows are in `KEN_capacity.csv`.

### Trade

**Calendar years (KNBS, all partners together).** In GWh:

| | 2015 | 2016 | 2017 | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Imports | 58.8 | 86.3 | 229.6 | 130.3 | 212.0 | 136.7 | 288.0 | 316.0 | 919.3 | 1,532.6 | 1,721.1 |
| Exports | 46.7 | 39.1 | 12.3 | 35.2 | 16.2 | 16.5 | 18.2 | 21.3 | 33.8 | 42.8 | 200.3 |

**Financial years (KPLC energy purchased and export sales, GWh).**

| FY | Uganda imp. | Uganda exp. | Ethiopia imp. (EEP + EEU Moyale) | Tanzania imp. | Tanzania exp. | Total imp. |
|---|---|---|---|---|---|---|
| 2015/16 | 65 | 43 | 2.6 | 0 | 2 | 67 |
| 2016/17 | 180 | 20 | 3.4 | 0 | 2 | 184 |
| 2017/18 | 168 | 22 (computed) | 3.0 | 0 | 2 | 171 |
| 2018/19 | 168 | 27 | 1.8 | 0 | 0.01 | 170 |
| 2019/20 | 156 | 18 | 4.5 | 0 | 0 | 161 |
| 2020/21 | 192 | 17 | 4.8 | 0 | 0 | 197 |
| 2021/22 | 332 | 16 | 5.5 | 0 | 0 | 338 |
| 2022/23 | 275 | 27 | 364 + 5.5 | 0 | 0 | 644 |
| 2023/24 | 217 | 43 | 977 + 5.5 | 0 | 0 | 1,199 |
| 2024/25 | 226 | 42 | 1,268 + 6.5 | 33.8 | 30.16 | 1,534 |
| 2025/26 | 322 | 28 | 1,578 + 7.4 | 7 | 305 | 1,914 |

EPRA prints the same split in its reports. For FY2024/25: Ethiopia 1,274.42, Uganda 225.64, Tanzania 33.79, total 1,533.85. For FY2025/26: EEP 1,577.66, EEU 7.4, Uganda 322.06, Tanzania 6.53, total 1,913.66.

No partner split by calendar year is published. EPRA's half-year reports give totals, and one table of energy bought by producer for July-December 2025: EEP 766.48 GWh, UETCL 163.67 GWh. They do not give the matching January-June splits.

### Peak demand (MW)

| Period | KPLC FY peak | Date (EPRA) | Calendar-year peak (EPRA) | Date |
|---|---|---|---|---|
| 2015 / FY2015/16 | 1,586 | | not published | |
| 2016 / FY2016/17 | 1,656 | | not published | |
| 2017 / FY2017/18 | 1,802 | | not published | |
| 2018 / FY2018/19 | 1,882 | | 1,859 | November 2018 |
| 2019 / FY2019/20 | 1,926 | 19 February 2020 | 1,912 | October 2019 |
| 2020 / FY2020/21 | 1,993.5 | 8 June 2021 (EPRA: 1,994) | 1,976 | 10 December 2020 |
| 2021 / FY2021/22 | 2,057 | 14 June 2022 (EPRA: 2,056.67) | 2,035 | not given |
| 2022 / FY2022/23 | 2,149 | 14 December 2022 | 2,149 | 14 December 2022 |
| 2023 / FY2023/24 | 2,177 | 21 February 2024 (EPRA: 2,177.13) | 2,170.56 | December 2023 |
| 2024 / FY2024/25 | 2,316 | 12 February 2025 (EPRA: 2,316.2) | 2,288.35 | 29 October 2024 |
| 2025 / FY2025/26 | 2,514 | 29 June 2026 (EPRA: 2,514.28) | 2,439.06 | 3 December 2025 |

How the calendar figures were obtained:

- **2018-2022** are printed by EPRA as calendar-year values, as chart labels in the FY2022/23 report, Fig. 1.0.
- **2023-2025** follow from two published half-year maxima. Each first half lies inside a financial year whose published peak is lower than the second-half peak.

### Tariffs 2025 (KES/kWh, before VAT and levies unless stated)

**Base energy charges.**

| Category | Jan-Jun 2025 (FY2024/25 rate) | Jul-Dec 2025 (FY2025/26 rate) |
|---|---|---|
| DC1 Lifeline, 0-30 kWh/month | 12.23 | 12.14 |
| DC2 Ordinary, >30-100 kWh/month | 16.54 | 16.50 |
| DC3 Ordinary, >100-15,000 kWh/month (includes 300 kWh) | 19.08 | 18.57 |
| CI2 Commercial Industrial, 11 kV (energy) | 12.44 | 12.16 |
| CI1 Commercial Industrial, 415 V >15,000 kWh (energy) | 13.74 | 13.44 |

- **How the bands apply.** A household is placed in one category by its consumption. It pays that category's rate on every kWh; the bands are not successive slices.
- **Fixed and demand charges.** Domestic customers pay none. The demand charges are KES 700/kVA (CI2) and KES 1,100/kVA (CI1); they are left out of the comparison.

**Pass-through charges, 2025** (EPRA Table 2.5, KES/kWh, before VAT):

| | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Fuel energy cost | 3.55 | 3.36 | 3.49 | 4.14 | 3.67 | 3.80 | 3.02 | 2.99 | 3.60 | 3.69 | 3.81 | 3.42 |
| Forex adjustment | 0.8308 | 0.6964 | 0.807 | 1.007 | 1.2818 | 0.7015 | 1.7742 | 1.2249 | 0.8067 | 1.5382 | 0.9589 | 0.6809 |
| Inflation adjustment | 0.40 | 0.40 | 0.40 | 0.40 | 0.40 | 0.40 | 0.44 | 0.44 | 0.44 | 0.44 | 0.44 | 0.44 |
| WRA levy | 0.0145 | 0.0138 | 0.0128 | 0.0134 | 0.0146 | 0.0163 | 0.014 | 0.0147 | 0.0134 | 0.01243 | 0.0129 | 0.0128 |

**Taxes and levies.**

- VAT 16%, charged on the energy charge, fuel cost, forex and inflation adjustments and the demand charge.
- REP levy 5% of revenue from unit sales.
- ERC/EPRA levy, 3 Kenya cents per kWh until at least June 2023.
- See `KEN_fx_tax.md` for the sources and the limits.

**What a household using 300 kWh a month pays.** EPRA publishes an "overall retail tariff", which includes pass-through costs, taxes and levies, for July-December 2025 only. For DC3:

| | Jul | Aug | Sep | Oct | Nov | Dec |
|---|---|---|---|---|---|---|
| DC3 all-in tariff, KES/kWh | 28.28 | 27.70 | 27.99 | 28.82 | 28.38 | 27.65 |
| 300 kWh bill, KES/month (computed) | 8,484 | 8,310 | 8,397 | 8,646 | 8,514 | 8,295 |

- **Average.** The six-month average is KES 28.14/kWh. That is KES 8,441 a month, or USD 65.28 at 129.30 (USD 0.218/kWh).
- **January-June 2025.** No all-in figure is published for these months.
- **Base rate in dollars.** The DC3 base energy charge alone is USD 0.148/kWh (January-June) and USD 0.144/kWh (July-December).

**Industry (CI2, 11 kV).** The all-in tariff for July-December 2025 is 21.41, 20.83, 21.12, 21.95, 21.51 and 20.78 KES/kWh (average 21.27, or USD 0.164/kWh). These exclude the demand charge. The energy charge alone is USD 0.096/kWh (January-June) and USD 0.094/kWh (July-December).

## 5. Comparison with the explorer

### Generation (KNBS against the current Ember file, GWh)

| Year | Hydro KNBS / Ember | Geothermal KNBS / Ember ("Other Renewables") | Oil KNBS / Ember | Bioenergy KNBS / Ember | Wind KNBS / Ember | Solar KNBS / Ember | Total KNBS / Ember |
|---|---|---|---|---|---|---|---|
| 2015 | 3,463 / 3,750 | 4,521 / 4,480 | 1,412 / 1,000 | 0 / 470 | 60 / 60 | 0 / 50 | 9,456 / 9,810 |
| 2016 | 3,960 / 3,310 | 4,484 / 4,690 | 1,471 / 1,040 | 0 / 520 | 56 / 60 | 0 / 60 | 9,971 / 9,680 |
| 2017 | 2,777 / 3,170 | 4,756 / 4,760 | 2,534 / 2,070 | 2 / 700 | 61 / 60 | 0 / 70 | 10,130 / 10,830 |
| 2018 | 3,986 / 3,990 | 5,128 / 5,130 | 1,546 / 1,550 | 2 / 160 | 376 / 380 | 14 / 90 | 11,052 / 11,300 |
| 2019 | 3,205 / 3,210 | 5,235 / 5,240 | 1,313 / 1,310 | 0 / 150 | 1,563 / 1,560 | 92 / 339 | 11,409 / 11,809 |
| 2020 | 4,233 / 4,230 | 5,060 / 5,060 | 754 / 750 | 0 / 220 | 1,331 / 1,330 | 88 / 484 | 11,467 / 12,074 |
| 2021 | 3,675 / 3,670 | 5,037 / 5,040 | 1,262 / 1,260 | 0 / 250 | 1,985 / 1,990 | 167 / 688 | 12,127 / 12,898 |
| 2022 | 3,040 / 3,040 | 5,518 / 5,520 | 1,585 / 1,580 | 0 / 260 | 2,143 / 2,140 | 384 / 1,029 | 12,669 / 13,569 |
| 2023 | 2,667 / 2,670 | 6,032 / 6,030 | 1,306 / 1,310 | 0 / 200 | 2,008 / 2,010 | 492 / 1,334 | 12,504 / 13,554 |
| 2024 | 3,631 / 3,100 | 5,551 / 6,000 | 1,130 / 1,130 | 0 / 200 | 1,798 / 2,170 | 460 / 1,529 | 12,569 / 14,129 |
| 2025 | 3,462 / 2,932 | 5,982 / 6,442 | 1,480 / 1,398 | 0 / 283 | 1,949 / 2,321 | 473 / 1,928 | 13,347 / 15,304 |

What the sources allow us to say:

- **2018-2023: Ember is KNBS rounded, plus two things KNBS leaves out.** Hydro, geothermal, thermal and wind agree within 5 GWh, which is Ember's rounding. The two additions are bioenergy and extra solar.
- **Bioenergy.** Ember has 150-700 GWh a year; grid cogeneration is 0-2.5 GWh.
  - The likely source is sugar-mill bagasse used on site: EPRA counts 161.8 MW of captive bioenergy.
  - No Kenyan source publishes that generation, so Ember's figure cannot be checked.
- **Solar.**
  - KNBS (grid and public off-grid) reaches 473 GWh in 2025.
  - The Ember release loaded on 20 December 2026 has 1,928 GWh; the release shown before had 650.
  - The extra solar must be rooftop and captive solar (373 MW captive at June 2026, EPRA). No official generation figure exists for it.
  - The 2019-2025 rise in the explorer's solar is therefore an Ember estimate, not national data.
- **2015-2017: the sum is close but the split differs.**
  - Ember's hydro is 287 higher, then 650 lower, then 393 higher than KNBS. Over the three years hydro differs by only 30 GWh.
  - Ember's oil plus bioenergy is 58-236 GWh above KNBS thermal.
  - The pattern looks like a different year basis (perhaps financial years) for hydro, and thermal plant output split between oil and bagasse. The sources do not allow a firmer statement.
- **2024-2025: Ember departs from the national data.**
  - Ember has hydro 531 GWh lower, geothermal 449-460 higher and wind 372 higher than KNBS.
  - The 2025 KNBS figures equal the sums of EPRA's half-year reports exactly, so the national series is internally consistent.
  - Ember's 2024 and 2025 values match neither the calendar data nor EPRA's financial-year data. EPRA FY2024/25: hydro 3,503, geothermal 5,718, wind 1,908.
  - Ember's 2025 thermal (1,398) is close to EPRA's interconnected thermal (1,386). It leaves out the off-grid diesel that KNBS counts.
- **Totals.** Ember's domestic generation is 0.8-2.0 TWh above KNBS in 2021-2025. Part of the 2024-2025 gap comes from the differences above, which are not explained by any published figure.

### Demand

**Net imports agree.** Ember's demand minus Ember's generation gives net imports that match KNBS imports minus exports within 6 GWh in every year: for example 1,490 against 1,489.8 in 2024, and 1,524 against 1,520.8 in 2025.

**Demand does not.** The gap is entirely the generation difference.

| Year | KNBS gen + imp - exp | Ember demand now | Ember demand before the refresh |
|---|---|---|---|
| 2019 | 11,604 | 12,009 | 11,760 |
| 2021 | 12,397 | 13,168 | 12,650 |
| 2023 | 13,390 | 14,444 | 13,690 |
| 2024 | 14,059 | 15,619 | 14,750 |
| 2025 | 14,867 | 16,828 | 15,580 |

### Capacity (MW, KNBS against Ember)

- **Ember stops in 2023.** KNBS gives 2024 (3,035.1 MW excluding the import line) and 2025 (3,037.0 MW).
- **Ember is higher in 2023.** Its total is 3,320 MW against 3,043.6 MW from KNBS. The differences by source:
  - solar 370 against 212.5;
  - bioenergy 100 against 2;
  - geothermal 980 against 940;
  - hydro 860 against 839.3;
  - thermal 570 against 613.8.
- **Why.** Ember's solar and bioenergy include captive plants. KNBS's thermal includes off-grid diesel; EPRA counts 41-43 MW of off-grid thermal.
- **Geothermal lag.** In 2019 Ember has 680 MW of geothermal against 828.4 MW in KNBS. Ember misses Olkaria V (2019) until 2020.

### Trade (explorer EAPP file against Kenyan data, GWh)

| Year | Explorer: imports from Ethiopia | Explorer: exports to Uganda | Explorer net | KNBS imports | KNBS exports | KNBS net |
|---|---|---|---|---|---|---|
| 2020 | 0.0 | 8.5 | -8.5 | 136.7 | 16.5 | +120.2 |
| 2021 | 0.0 | 292.5 | -292.5 | 288.0 | 18.2 | +269.8 |
| 2022 | 7.5 | 324.8 | -317.3 | 316.0 | 21.3 | +294.7 |
| 2023 | 674.0 | 255.0 | +419.0 | 919.3 | 33.8 | +885.5 |
| 2024 | 1,320.3 | 218.8 | +1,101.6 | 1,532.6 | 42.8 | +1,489.8 |

- **The Kenya-Uganda direction is reversed.** Kenyan sources show Kenya buying from Uganda: KPLC purchases from UETCL were 156-332 GWh a year in FY2019/20 to FY2025/26. Exports to Uganda were small, 16-43 GWh.
  - The explorer's values for 2021-2024 (292.5, 324.8, 255.0, 218.8) match Kenya's imports from Uganda: KNBS total imports were 288.0 in 2021, when nothing came from Ethiopia except about 5 GWh at Moyale.
  - The EAPP review (`sources/EAPP.md`) finds the same in the EAPP bulletins, which print Uganda-to-Kenya as the main flow.
  - The explorer shows Kenya as a net exporter in 2020-2022. It was a net importer in every year.
- **2020: 8.5 GWh matches nothing.** KNBS imports were 136.7 GWh. KPLC bought 156 GWh (FY2019/20) and 192 GWh (FY2020/21) from Uganda.
- **Ethiopia.** The explorer's 2024 figure (1,320.3) is of the same size as KPLC's FY figures (977 in FY2023/24, 1,268 in FY2024/25). The EAPP review computes 1,308.2 GWh from the four 2024 quarterly bulletins.
  - Kenya publishes no calendar split by partner.
  - The Ethiopia line was commissioned in November 2022 (EPRA Jul-Dec 2022 report, p.18). Imports reached full commercial operation on 1 December 2023 (EPRA Jul-Dec 2023 report, p.9). KPLC already bought 364 GWh on it in FY2022/23.
- **Tanzania is missing in the explorer.**
  - The 400 kV link was energised on 13 December 2024. KPLC sold 30.16 GWh to TANESCO in FY2024/25 and 305 GWh in FY2025/26. KNBS 2025 exports jumped to 200.3 GWh.
  - Part of this is Ethiopian power wheeled through Kenya. EPRA reports a "net export of 136.55 GWh to Tanzania as part of the Ethiopia-Kenya-Tanzania wheeling arrangement" in July-December 2025. So "imports from Ethiopia" now include energy that passes through to Tanzania.

### Peak and tariffs

- **Peak.** The explorer has none. The series above is ready.
- **Tariffs.** The explorer's tariff entry (res 0.155, ind 0.122 USD/kWh) is unsourced. The sourced 2025 values in USD/kWh at 129.30:

  | | Energy charge only | All-in, Jul-Dec 2025 average |
  |---|---|---|
  | Households (DC3, 300 kWh) | 0.148 (Jan-Jun), 0.144 (Jul-Dec) | 0.218 |
  | Industry (CI2, 11 kV, excl. demand charge) | 0.096 (Jan-Jun), 0.094 (Jul-Dec) | 0.164 |

## 6. Open doubts

1. **2025 is provisional.** Both KNBS publications mark it so. Table 9.10 of the Economic Survey 2026 prints local generation 13,343.9 against 13,346.6 in Table 9.8 (2.7 GWh).
2. **Small differences between KNBS editions and EPRA.**
   - 2018 cogeneration: 2.5 in the Economic Survey against 3.0 in the Statistical Abstract.
   - 2023 hydro: 2,666.7 at KNBS against 2,648.8 from EPRA's half-years.
   - 2024 total: 14,101.9 at KNBS against 14,090 from EPRA's monthly chart labels.
3. **Trade partners by calendar year are not published.** The FY split is national. A calendar split could only be built by combining financial-year and half-year reports, which give purchases (not always imports) for some half-years only, so none is given.
   - KNBS labels 2015-2016 imports "from Uganda and Tanzania". KPLC shows no purchases from TANESCO before December 2024, but 2-5 GWh a year from Ethiopia at Moyale.
4. **Wheeling.** Imports from Ethiopia include power wheeled to Tanzania since January 2025. A partner chart would show both legs.
5. **EPRA internal inconsistencies.**
   - The FY2025/26 report gives imports as 1,913.66 GWh (p.15, and the monthly chart) and 1,931.72 GWh (p.39).
   - The same report copies the previous year's July and January monthly values into its text (p.39).
   - The Jul-Dec 2025 report quotes the H2 2024 peak as 2,288.38 against 2,288.35 in the H2 2024 report.
   - Its WRA levy text (highest 0.0134 in September) conflicts with the FY table (0.0147 in August).
6. **Tariff rules for 2025 are not fully confirmed.**
   - The 2023 schedule (Gazette Notice No. 3899 of 2023) was not obtained. VAT base and levy rates come from the 2018 schedule and EPRA's 2022-23 annual report.
   - EPRA's electricity levy revenue doubled in FY2023/24, which suggests a higher EPRA levy after April 2023. No rate is published in the documents read.
   - EPRA's all-in tariff cannot be rebuilt from the published components with the 2018 VAT rule: month-to-month changes follow the pass-through costs at about 1.0, not 1.16. It is therefore cited as published, not recomputed.
   - The CI1 row of EPRA's all-in table equals the Small Commercial 2 row in all six months, which looks like a copy error.
   - No all-in tariff is published for January-June 2025.
7. **The FY2024/25 to FY2025/26 base tariff change.** EPRA gives the FY2025/26 rates as "approved electricity retail tariffs for the year 2025/26". The Jul-Dec 2025 report shows them "as at December 2025". The exact start date (presumably 1 July 2025) is not stated.
8. **Peak definitions.**
   - KPLC's FY peak includes exports to Uganda. EPRA's figures are for the interconnected system.
   - Calendar peaks for 2023-2025 rest on combining half-year reports.
   - The 2023 date is the month only, from chart labels.
9. **Captive generation.** Ember's added solar and bioenergy cannot be checked against any official generation series. EPRA publishes only captive capacity.

## 7. Sources tried without result

- **epra.go.ke.** Connection timeout. All EPRA documents were taken from the Internet Archive. Several captures were cut at exactly 1 MB, and complete captures were found with the archive's capture index.
- **Central Bank of Kenya (centralbank.go.ke).** HTTP 307 redirect loop for Python and WebFetch. The rate is cited through KNBS.
- **Schedule of Tariffs 2023 (Gazette Notice No. 3899 of 2023).**
  - new.kenyalaw.org serves gazettes through scripts (empty pages to Python and WebFetch).
  - kenyalaw.org returned HTTP 403.
  - gazettes.africa has closed.
  - The Internet Archive has no capture of the March 2023 issues.
  - EPRA's site has only the 2022 guidelines and KPLC's application.
- **www.kplc.co.ke.** TLS handshake failure. kplc.co.ke without "www" works.
- **KPLC annual reports FY2017/18 to FY2019/20.** Not on the current site or in the archive index. Their years are covered by the five-year tables of the 2020-21 and 2022-23 reports.
- **KNBS Economic Surveys 2016-2019.** Not needed: 2015 is in the 2020 edition.
- **Monthly imports by partner.** Not published by EPRA or KPLC. Only totals by month, and partners by financial year.
- **OCR.** Not installed. The scanned 2018 tariff schedule was read from page images.
- **Uganda's side of the trade (mirror).** Not pursued here. See the Uganda review and `sources/EAPP.md`.

## Output files


- `KEN_generation.csv`: 88 rows;
- `KEN_balance.csv`: 11 rows;
- `KEN_capacity.csv`: 318 rows (KNBS installed and effective, plus the EPRA grid, captive and off-grid tables);
- `KEN_trade.csv`: 63 rows;
- `KEN_peak.csv`: 19 rows;
- `KEN_tariffs.csv`: 103 rows;
- `KEN_fx_tax.md`;
- this report.

## Exchange rate and taxes (tariff)


Accessed 2026-12-20. Saved copies are under `regional-power-explorer/data-source/raw/KEN/`.

## Exchange rate

**2025 average: KES 129.30 per US dollar (provisional).**

- Source: KNBS, Economic Survey 2026, Table 6.19 "Foreign Exchange Rates of the Kenya Shilling against Selected Currencies, 2021-2025", row "1 US Dollar", column 2025*, PDF p.200 (printed p.161).
- The table states "Source: Central Bank of Kenya" and note 1 "Annual average". 2025 is marked provisional.
- URL: https://www.knbs.or.ke/wp-content/uploads/2026/04/2026-Economic-Survey.pdf (saved `KNBS/2026-Economic-Survey.pdf`).
- Earlier years in the same row: 2021 109.65; 2022 117.87; 2023 139.85; 2024 134.82.
- The Central Bank of Kenya site (centralbank.go.ke) answers automated requests with a redirect loop (HTTP 307), from Python and from the WebFetch service. The CBK figure is therefore cited through KNBS, which prints it with CBK as source.
- Check: EPRA's report for the year ended June 2026 (Figure 1.1, PDF p.11, source CBK) gives monthly means of 129.20 to 129.89 for July 2025 to June 2026. This is consistent with 129.30.

## Value added tax

- **Rate: 16%** (general rate). Kenya Revenue Authority, "Value Added Tax" page: "16% (General rate) - this rate applies to all taxable goods and taxable services other than zero-rated supplies". https://www.kra.go.ke/individual/filing-paying/types-of-taxes/value-added-tax (saved `LAW/KRA_VAT_page_2026-12-20.html`). Legal basis: VAT Act 2013, section 5(2).
- **What is taxed.** The last tariff schedule whose full text I could read is the Schedule of Tariffs 2018 (Part III, para 6 "Taxes and Levies", PDF p.17). It applies VAT at 16% to:
  - the demand charge;
  - the foreign exchange rate fluctuation adjustment;
  - the inflation adjustment;
  - the fuel energy cost;
  - the non-fuel energy cost (the energy charge).
  - The WRA (water) levy and the two levies below are not in that list.
  - Source: Internet Archive copy https://web.archive.org/web/20180826201638/http://kplc.co.ke:80/img/full/2BpGlohlLUd7_Schedule%20of%20Tariffs%20-%202018.pdf (scanned; saved `KPLC/2BpGlohlLUd7_Schedule of Tariffs - 2018.pdf`).
- **EPRA's tariff tables are before VAT.** The base energy charges (Table 2.4) and pass-through charges (Table 2.5) in EPRA's statistics reports exclude VAT and levies. EPRA's "overall retail tariff" (biannual Jul-Dec 2025 report, Table 2.4, PDF p.21) includes "pass-through costs and applicable taxes and levies".

## Levies

- **Rural Electrification Programme (REP) levy: 5% of revenue from unit sales.** Source: 2018 schedule, Part III para 6(ii). The Energy Act 2019, s.144, allows the Cabinet Secretary to "impose a levy of up to five percent on all electricity consumed in the country" for the Rural Electrification Programme Fund (EPRA copy of the Act, PDF p.108; https://web.archive.org/web/20250526172257/https://www.epra.go.ke/sites/default/files/Documents/Energy-Act-2019.pdf; saved `LAW/Energy-Act-2019.pdf`). KPLC's accounts show a "Rural Electrification Authority Levy" payable of KES 10.4 billion at 30 June 2025 (KPLC Integrated Annual Report 2025, note on trade and other payables, PDF p.206; https://kplc.co.ke/storage/01KB4JTB49DXJ81DG79JVEE0M3.pdf). This shows the levy is still collected, not its rate.
- **ERC levy, now EPRA levy: 3 Kenya cents per kWh** in the 2018 schedule (para 6(iii)).
  - EPRA's Integrated Annual Report 2022-2023 still prints "ERC Levy (KSh/kWh) 0.03" for every month from July 2022 to June 2023 (Table 5.2, PDF p.43, printed p.41). https://web.archive.org/web/20261017153404/https://www.epra.go.ke/sites/default/files/2026-08/EPRA%20Annual%20Report%202022-%202023.pdf (saved `EPRA/EPRA Annual Report 2022- 2023.pdf`).
  - The Energy Act 2019, s.20(1)(a), funds EPRA from "levies not exceeding one half of a percent on the sales of electricity and petroleum products" (PDF p.35).
  - EPRA's electricity levy revenue rose from KES 406 million (FY2022/23) to KES 830 million (FY2023/24), with sales growing only about 3% (EPRA Annual Report 2023-2024, note 7, PDF p.90). This suggests a higher per-kWh rate after the April 2023 schedule. No document I could read states that rate, so none is given here.
- **Water Resources Authority (WRA) levy.** A monthly pass-through in KES/kWh, published by EPRA (0.0121 to 0.0163 in 2025). It is "prescribed in the Water Resource Management Rules, 2007 at 5 Cents/kWh for generation derived from hydro sources of 1MW and above" (EPRA biannual Jul-Dec 2025, PDF p.20).

## What could not be checked

- **The 2023 schedule itself.** The schedule in force in 2025 is "Schedule of Tariffs 2023", Kenya Gazette Notice No. 3899 of 2023, effective 1 April 2023. EPRA's reports call this the "fourth Tariff Control Period spanning from 2022/23 to 2025/26".
  - Kenya Law (new.kenyalaw.org) serves gazette pages through scripts and returned empty pages to automated requests.
  - kenyalaw.org returned HTTP 403, gazettes.africa has closed, and the Internet Archive holds no copy of the issue.
  - Its VAT base and levy rates are therefore taken from the 2018 schedule and EPRA's 2022-23 annual report.
- **The billing rule.** In the 2018 schedule each domestic customer was billed for all units at the rate of its consumption category ("Method DC-Ordinary ... whose consumption is greater than 10 units but does not exceed 15,000 Units ... Energy charges of KSh.15.80 per Unit for Units consumed", PDF p.3). Two sources show the 2023 categories (DC1 0-30, DC2 >30-100, DC3 >100-15,000 kWh) work the same way:
  - KPLC's tariff FAQ (https://kplc.co.ke/faq/tariff, saved `KPLC/kplc_faq_tariff_page_2026-12-20.html`): a customer moves to "domestic lifeline" once the "average usage falls below this threshold" of 30 units over three months.
  - EPRA's tables label them as customer categories ("DC 3 Ordinary (100-15000 kWh)").
  - A household using 300 kWh a month is therefore a DC3 customer and pays the DC3 rate on all 300 kWh. The 2023 gazette text was not seen.
