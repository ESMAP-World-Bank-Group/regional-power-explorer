# Botswana: official electricity statistics 2014-2025

**Decisions in the explorer (22 December 2026), where they differ from the text below:**

- Generation: the calendar totals, shown as "Other" (not split) for 2015-2024, and by fuel for 2025. Demand is generation plus imports (exports by calendar year not published).
- Capacity: BPC's plants at 31 March, only in the years its reports list coal and diesel plants together. Peak: FY 2014-15 to 2023-24; the Energy Compact's "2024" value is not used.
- Tariff: 300 kWh with VAT and the 10 thebe levy (USD 0.0926): every unit at the upper band's rate to 30 June (BERA's 2020 FAQ prices 300 kWh that way), two successive blocks from 1 July (BPC's 2025/26 band averages); large business without VAT, with the levy (USD 0.0707). The 2017-18 peak follows the latest edition (549 MW); the 2018 report's key statistics print 610.


Lot 6 (SAPP) review. All sources accessed 2026-12-22. Saved documents are under `data-source/raw/BWA/` in the repo.

## 1. Summary

| Block | Coverage | Source | Status |
|---|---|---|---|
| Generation, calendar, total | 2014-2025, every month | Statistics Botswana (SB), quarterly "Electricity Generation and Distribution" stats briefs; data from BPC | Complete. Net basis: equals BPC "sent out" |
| Generation, calendar, by fuel | 2025 (full year); 2024 H2 only | SB briefs, Table 2 (from Q3 2024) | 2025 complete: coal 2,377.1, diesel 24.3, solar 113.9 GWh |
| Generation, fiscal (Apr-Mar), by plant | FY 2014/15 to 2023/24 | BPC Integrated Report 2023/24, Key Annual Statistics | Complete. Coal is gross, total is sent out. FY 2024/25 report not published |
| Capacity | FY-end 2015-2024; March and July 2025 | BPC reports; National Energy Compact for Botswana (government) | Installed. Coal 732 MW, diesel 160 MW, solar 1.3 MW to 2020, 5.3 MW utility + 10 MW rooftop at 31 March 2024, 74.6 MW RE in July 2025 |
| Balance | calendar 2014-2025 (generation, imports); FY 2014/15 to 2023/24 (all items) | SB briefs; BPC key statistics | Calendar: no exports, consumption or losses published |
| Trade by partner | calendar 2021, 2023, 2024, 2025 by supplier; totals 2014-2025; FY 2023/24 by supplier; exports FY 2016/17 to 2023/24 (SAPP market only) | SB quarterly tables; BPC IR 2023/24 Table 1 | 2022 has Q1-Q3 only (Q4 table missing). Partners are contract counterparties |
| Peak | FY 2014/15 to 2023/24; "2024" | BPC "System maximum demand"; Energy Compact | Definition not stated. No 2025 figure |
| Tariffs 2025 | full year, two periods | BPC tariff sheet "Electricity Tariff Adjustments 1st July 2025 VAT inclusive" | Old tariff to 30 June 2025, new from 1 July 2025. BERA's own decision notice not found |
| FX and taxes | 2025 | Bank of Botswana monthly averages; BURS VAT notices; levy regulations | 13.497 BWP/USD. See `BWA_fx_tax.md` |

**Main findings.**

- **Ember files BPC fiscal years as calendar years.**
  - For 2015-2017, 2020 and 2022, Ember's coal equals BPC's Morupule A + B gross output for the fiscal year ending 31 March of the same year, within 3%. In 2020 and 2022 it matches within 2 GWh. In 2021 it matches the figures in BPC's 2021 report, later revised.
  - Ember's net imports equal BPC's purchases minus SAPP sales for those fiscal years within 1% in all seven years 2016-2022.
  - The calendar figures differ widely: Ember is 21% above Statistics Botswana in 2015, 14% above in 2018-2019 and 19% below in 2022.
  - Ember's generation is gross, before station use of 265-488 GWh a year. Statistics Botswana's is net.
- **Calendar generation is published every month by Statistics Botswana.** The series is unchanged across all editions from 2016 to 2026. 2025 is available: 2,515 GWh, of which 113.9 GWh solar after the 50 MW Mmadinare plant came in.
- **Ember 2024 solar (67 GWh, 70 MW) is too high.** Official grid solar was 5.4 GWh in the second half of 2024 and 5.94 GWh of IPP purchases in FY 2023/24. Utility-scale capacity was 5.3 MW at 31 March 2024; Mmadinare (50 MW) was completed in February 2025.
- **Ember's oil capacity (70 MW) leaves out the 90 MW Orapa plant.** BPC reports 160 MW of diesel (Orapa 90 MW, Matshelagabedi 70 MW).
- **Comtrade misses most of Botswana's imports.**
  - Statistics Botswana records 1,092-1,864 GWh of imports a year in 2018-2025. Comtrade has Botswana importing nothing for 2015-2022 and 284 GWh in 2023.
  - Most imports come from ZESCO (Zambia), EDM (Mozambique) and NamPower (Namibia) through third countries. Comtrade's Zambian mirror shows 0-42 GWh a year against 305 GWh (2021) and 832 GWh (2023) of ZESCO purchases.
- **Trade partners are contract counterparties.** Botswana's high-voltage lines run only to South Africa and Zimbabwe. ZESCO, EDM and NamPower power is wheeled, and BPC paid P85.9 million in wheeling charges in FY 2023/24. Border villages supplied from Namibia and Zambia form a separate "cross-border" line.

## 2. Definitions and scope

**Statistics Botswana (calendar).**

- Preface of every brief: "Statistics Botswana compiles data on industrial production in Botswana, hence electricity indices in this report are only confined to electricity generated locally... The data used in this brief is sourced from the Botswana Power Corporation."
- "Electricity generation" is local generation. Its monthly sums equal BPC's "sent out" for each fiscal year within 2 GWh in FY 2016/17 to 2023/24, except FY 2021/22 (2,192 against 2,223). So it is **net of station use**.
  - It includes the emergency diesel plants (Orapa and Matshelagabedi) and, at least from Q3 2024, solar (Phakalane, Bobonong, Shakawe, and from 2025 Mmadinare).
  - The briefs do not mention mines' own generation, off-grid systems or rooftop solar. Since the data come from BPC, I assume they are not included.
- "Imported electricity" is all BPC purchases from abroad, including the "cross-border" supplies to border towns.
- "Electricity distribution" = generation + imports. Exports (BPC's SAPP sales) are **not** deducted. In the brief's words, it "does not take into account electricity used for auxiliary services, pumping, network losses".
- Fuel labels in Table 2 (from Q3 2024): Coal (Morupule A and B), Diesel (Orapa and Matshelagabedi emergency plants, "Oil & Other Fossil" in the CSV), Solar.

**BPC (fiscal year 1 April to 31 March).**

- "Morupule A" and "Morupule B" are **gross** generation. In FY 2023/24 the plant pages give Morupule A "Actual Generated Energy" 533,425.51 MWh and dispatch 463.31 GWh, and Morupule B 2,730,546 MWh and 2,405 GWh.
- "Station usage" is deducted. "Emergency Generation" is the diesel plants. "Sent out" = A + B - station usage + emergency generation (checked for every year, within 1 GWh).
- "Purchased" is all energy bought. It includes imports and, in FY 2023/24, 5.94 GWh from local solar IPPs. The imports table gives 1,773.71 GWh against 1,780 purchased.
- Sales are by sector (mining, commercial, domestic, government) plus "Southern African Power Pool", which are BPC's exports on the SAPP market.
- "Transmission and distribution losses" are given in GWh and as a percentage of units sent out and purchased.

**Generation CSV basis.**

- Calendar `Total` rows are Statistics Botswana's net figures.
- FY rows give Coal (gross, A + B), Oil & Other Fossil (emergency generation) and Total (sent out, net). The FY fuel rows do not add up to the FY total. The difference is station usage of 265-488 GWh a year.

**Capacity.** "Plant capacity" in BPC's key statistics is installed (nameplate) capacity at the fiscal year end.

- Morupule A is listed at 132 MW in every year, including FY 2014/15 to 2016/17, when it produced nothing during its refurbishment.
- BPC describes Morupule A's "refurbished gross availability factor of 85MW" (IR 2023/24 p.28), so its available capacity is lower.
- The National Energy Compact gives 892 MW "as of March 2025" (coal 732 + diesel 160) and 913 MW "in July 2025", including 74.6 MW of solar.

**Peak.** BPC's "System maximum demand (MW)" by fiscal year. The reports do not say whether it is gross or net, generated or sent out, or whether load shedding suppressed it.

- It is the demand on BPC's system, met by local plants and imports.
- BPC reported "0 days loadshedding" in FY 2023/24. Load shedding occurred in March 2025 (Energy Compact p.18).

**Trade partners.** The suppliers named by Statistics Botswana and BPC are contract counterparties, not physical borders.

- Botswana's interconnectors, per the Energy Compact (p.26): Francistown-Marvel (Zimbabwe) 220 kV; Segoditshane-Spitskop (South Africa) 3 x 132 kV; Phokoje-Insukamini (Zimbabwe) 400 kV; Phokoje-Matimba (South Africa) 400 kV.
- There is no high-voltage line to Zambia, Mozambique or Namibia. ZESCO, EDM and NamPower energy therefore crosses South Africa or Zimbabwe. The sources do not give the route.
- BPC's FY 2023/24 import table has a "Wheeling Charge" of P85,866,954 with no energy.
- "Cross-border" means "an arrangement whereby towns and villages situated along the national borders receive electricity directly from neighbouring countries such as Namibia and Zambia" (SB Q4 2025, p.5). Ghanzi and Shakawe were supplied from Namibia until the North-West Transmission Grid reached them (BPC IR 2023, p.43).
- "SAPP" is purchases on the SAPP markets. The seller is not named.

**Fiscal years.** BPC and BERA use 1 April to 31 March; the column "2024" is the year ended 31 March 2024. I label it `FY Apr-Mar (2023-24)` with year 2023. Statistics Botswana is calendar, monthly. I did not convert any fiscal figure to a calendar year.

## 3. Sources

### 3.1 Statistics Botswana, "Electricity Generation and Distribution" stats briefs (quarterly, calendar)

- Listed through the site search https://www.statsbots.org.bw/search/node?keys=Electricity+Generation+Distribution and the item pages. URL pattern: https://www.statsbots.org.bw/sites/default/files/publications/<file name>.
- 47 briefs saved under `StatsBots/` with original file names: Q1 2014 to Q3 2026, plus the Q2 2026 press release.
- Missing from the site: Q4 2015, Q1 2016, Q3 2018, Q1 2019 and Q1 2020 (the Q1 2020 link returns an empty file).

| Use | Brief (file name) | Tables, PDF page (printed) |
|---|---|---|
| Annual and monthly generation, imports, distribution 2014-2025 | `Electricity Generation and  Distribution Q4 2025.pdf` (Stats Brief, Fourth Quarter 2025, April 2026) | Table 3, p.11 (11); Table 7, p.12 (12); Table 11, p.14 (14); Table 14, p.15; Table 2 (generation by source Q4 2025), p.11; Table 10 (imports by source Q4 2025), p.13; text pp.4-6 |
| Generation by source, 2024 Q3 to 2025 Q3 | `Electricity Generation and Distribution,Third Quarter 2024.pdf`; `...Stats Brief,Fourth Quarter 2024.pdf`; `...Stats Brief,First Quarter 2025.pdf`; `...Stats Brief,Second Quarter 2025.pdf`; `...Stats Brief,Third Quarter 2025.pdf` | Table 2, p.10 (2024 briefs) or p.11 (2025 briefs) |
| Imports by source, 2021 Q1 to 2025 Q3 | the Q1 2021 to Q3 2025 briefs (file names in `BWA_trade.csv`) | Table 8 (2021 briefs), Table 9 (2022-Q2 2024), Table 10 (from Q3 2024); p.11 to p.13 |
| Check of revisions | Q4 briefs 2014, 2016-2024 | Annual totals identical in all editions for overlapping years |

### 3.2 Botswana Power Corporation (BPC), annual and integrated reports

All listed on https://www.bpc.bw/annual-reports/ and saved under `BPC/`. URL pattern: https://www.bpc.bw/wp-content/uploads/...

| Report (year ended 31 March) | File | Used |
|---|---|---|
| Integrated Report 2023/2024 (FY 2023/24) | `BPC-IR2024-2025-web.pdf` (https://www.bpc.bw/wp-content/uploads/2026/01/BPC-IR2024-2025-web.pdf) | Key Annual Statistics PDF p.13 (printed pp.22-23): generation, purchases, sales, losses, capacity, maximum demand for FY 2014/15 to 2023/24. Power imports Table 1 and solar IPPs, PDF p.21 (printed p.39). Value creation model, PDF p.10 (printed p.17): "732 MW Thermal", "160 MW Diesel". Chairman PDF p.16; CEO PDF pp.19-20 (Bobonong, Shakawe, Mmadinare). Morupule A and B, PDF pp.28-29 (printed pp.52-55). Emergency plants, PDF p.30 (printed p.56) |
| Integrated Report 2023 (FY 2022/23) | `BPC-Integrated-Report-2023.pdf` (.../2025/12/BPC-Integrated-Report-2023.pdf) | Key statistics PDF p.26 (printed p.24); import shares PDF p.47 (printed p.45); emergency plants and solar PDF p.64 (printed p.62); "160 MW Diesel" PDF p.20 |
| Annual Report 2022 (FY 2021/22) | `BPC-Annual-Report-2022-Website.pdf` (.../2025/08/...) | Key statistics PDF p.12; emergency plants PDF p.42 |
| Annual Report 2021 (FY 2020/21) | `2021-BPC-ANNUAL-REPORT.pdf` (.../2025/10/...) | Key statistics PDF p.13 (earlier plant split for FY 2020/21); Orapa and Matshelagabedi PDF p.20 |
| Annual Report 2020 (FY 2019/20) | `BPC-Annual-Report-2020.pdf` | "Generation Installed Capacity" box PDF p.10, including Phakalane 1.3 MW |
| Annual Report 2019 (FY 2018/19) | `BPC-Annual-Report-2019.pdf` | Key statistics PDF p.10 (older edition, 610 MW peaks); diesel and Phakalane PDF pp.42-43 |
| Annual Report 2018 (FY 2017/18) | `BPC-ANNUAL-REPORT-2018.pdf` | Peak 549 MW text, PDF p.17 (printed p.33) |
| Annual Report 2016 (FY 2015/16) | `2016-BPC-_-Annual-Report.pdf` | Diesel plants PDF p.32; import shares PDF p.14 (pie) |
| Tariff sheet, 1 July 2025 | `2025-BPC-TARIFF.jpg` (https://www.bpc.bw/wp-content/uploads/2025/07/2025-BPC-TARIFF.jpg, on https://www.bpc.bw/tariffs-information/) | Tariffs 2025 |
| Tariff sheet, 2026 | `BPC-TARIFF-2026.jpg` | Not used (2026) |

No FY 2016/17 or FY 2024/25 report is on the BPC site.

### 3.3 BERA (regulator), bera.co.bw

Saved under `BERA/`, from https://www.bera.co.bw/electricity.php, https://www.bera.co.bw/downloads.php and https://www.bera.co.bw/media.php.

- "2026-2027 BPC Electricity Tariff Application Consultation Paper" (15 December 2025): Table 1 average selling prices, PDF p.4; Table 2 projects (Mmadinare 50 MW "Completed" February 2025), PDF p.5; Table 4 tariffs 2025/26 by band, PDF pp.7-8; text "recently approved average tariff adjustment of 24%", PDF p.3.
- "Press Release - Electricity Tariff Adjustments For 2026_27 - signed" (13 July 2026): 9% from 1 August 2026; maximum demand to be charged in kVA "instead of kW".
- "2027-28 BPC Tariff Adjustment Application Public Consultation Document Rev1" and the 16 November 2026 public notice: context only.
- BERA Annual Report 2019/20 (`BERA ANNUAL REPORT 2020.pdf`, PDF p.5) and 2022/23 (`BERA ANNUAL REPORT 2024_web.pdf`, PDF pp.3-5): cross-checks.
- BERA press release of 29 March 2022 (`Press Release BPC Tariff.pdf`, scanned): no tariff adjustment for FY 2022/23.
- BERA press release of 25 March 2020 (`wayback_20240609_BERA-PRESS-STATEMENT-TARIFF-INCREASE.png`, Internet Archive): 22% from 1 April 2020.

### 3.4 Other

- **Government of Botswana, "National Energy Compact for Botswana"** (Mission 300; undated, refers to March and July 2025), https://thedocs.worldbank.org/en/doc/fa42d1c4be8b212f2371214408115fb5-0010012025/original/Botswana-National-Energy-Compact-Mission-300.pdf, saved as `OTHER/Botswana-National-Energy-Compact-Mission-300.pdf`.
  - Results table PDF p.10: 913 MW, 74.6 MW RE in July 2025.
  - PDF p.18 and p.23: 892 MW, peak 678 MW (2024); Morupule B 2,674 GWh in 2024/25.
  - PDF p.26: interconnectors; PDF p.28: tariff history.
- **Bank of Botswana**: "Botswana Economic and Financial Statistics", October 2026 (`BOB/`); Annual Report 2025.
- **BURS**: VAT notices of January and March 2023 (`BURS/`).
- **Other lot-6 reviews (mirror data)**: `ZAF_trade.csv` (Eskom international sales to Botswana, FY Apr-Mar 2015/16 to 2025/26), `MOZ_trade.csv` (INE and MIREME exports to Botswana, 2020-2024) and `NAM_trade.csv` (NamPower purchases from BPC). Their source columns cite the original documents.

## 4. The series

### 4.1 Generation, calendar (GWh), Statistics Botswana

| Year | Total (net) | Coal | Diesel | Solar |
|---|---|---|---|---|
| 2014 | 2,362.0 | | | |
| 2015 | 2,446.0 | | | |
| 2016 | 2,374.2 | | | |
| 2017 | 3,020.2 | | | |
| 2018 | 2,729.9 | | | |
| 2019 | 2,204.8 | | | |
| 2020 | 2,004.2 | | | |
| 2021 | 2,143.6 | | | |
| 2022 | 3,173.4 | | | |
| 2023 | 3,094.9 | | | |
| 2024 | 3,428.9 | H2 only: 1,799.1 | H2 only: 33.7 | H2 only: 5.4 |
| 2025 | 2,515.3 | 2,377.1 | 24.3 | 113.9 |

2025 by fuel is the sum of the four quarterly Table 2 values (MWh):

| Fuel | Q1 | Q2 | Q3 | Q4 |
|---|---|---|---|---|
| Coal | 493,947 | 598,417 | 568,171 | 716,520 |
| Diesel | 11,371 | 6,632 | 5,279 | 1,005 |
| Solar | 16,713 | 30,145 | 33,061 | 33,989 |

The four totals add up to the annual 2,515,250 MWh. 2024 Q3 and Q4 are in the report only; Q1 and Q2 2024 have no table.

### 4.2 Generation, fiscal year (GWh), BPC

| FY | Morupule A | Morupule B | Station usage | Emergency (diesel) | Sent out | Purchased | Total |
|---|---|---|---|---|---|---|---|
| 2014/15 | 0 | 2,795 | 410 | 64 | 2,449 | 1,575 | 4,024 |
| 2015/16 | 0 | 2,604 | 326 | 86 | 2,365 | 1,679 | 4,043 |
| 2016/17 | 0 | 2,994 | 374 | 11 | 2,631 | 1,297 | 3,928 |
| 2017/18 | 28 | 3,399 | 428 | 5 | 3,004 | 840 | 3,844 |
| 2018/19 | 27 | 3,200 | 403 | 0 | 2,824 | 1,101 | 3,925 |
| 2019/20 | 425 | 1,697 | 265 | 54 | 1,910 | 2,087 | 3,997 |
| 2020/21 | 672 | 1,637 | 291 | 94 | 2,112 | 1,662 | 3,774 |
| 2021/22 | 548 | 1,903 | 318 | 91 | 2,223 | 1,798 | 4,022 |
| 2022/23 | 552 | 3,328 | 488 | 33 | 3,426 | 1,000 | 4,425 |
| 2023/24 | 533 | 2,731 | 395 | 125 | 2,994 | 1,780 | 4,773 |

- Solar is not in this table. BPC bought 5.94 GWh from solar IPPs in FY 2023/24, inside "Purchased".
- The Energy Compact gives Morupule B at 2,674 GWh in 2024/25, a single plant only. That is all I found for FY 2024/25.

### 4.3 Capacity (MW, installed)

| Reference date | Coal (Morupule A + B) | Diesel (Orapa + Matshelagabedi) | Solar | Total | Source |
|---|---|---|---|---|---|
| 31 March 2015 to 31 March 2024 | 732 (132 + 600) | 160 (90 + 70), stated for 2016, 2018-2021, 2023, 2024 | 1.3 (Phakalane) stated at 31 March 2019 and 2020 | | BPC |
| 31 March 2024 | 732 | 160 | 5.3 utility (Phakalane 1.3, Bobonong 3, Shakawe 1) plus 10 rooftop | | BPC IR 2023/24 |
| March 2025 | 732 | 160 | | 892 | Energy Compact |
| July 2025 | | | 74.6 (50 Mmadinare, 4 small-scale, 18 rooftop) | 913 | Energy Compact |

Mmadinare phase 1 (50 MW) was "Completed" in February 2025. Phase 2 (50 MW) was "At Commissioning" in Q4 2025/26 (BPC's application to BERA, December 2025). The CSV does not list a 2025 utility total, because no source gives one for the end of 2025.

### 4.4 Balance (GWh)

Calendar, Statistics Botswana:

| Year | Generation (net) | Imports | Distribution (gen + imports) |
|---|---|---|---|
| 2014 | 2,362.0 | 1,627.9 | 3,989.9 |
| 2015 | 2,446.0 | 1,527.7 | 3,973.7 |
| 2016 | 2,374.2 | 1,554.5 | 3,928.7 |
| 2017 | 3,020.2 | 752.1 | 3,772.3 |
| 2018 | 2,729.9 | 1,189.5 | 3,919.3 |
| 2019 | 2,204.8 | 1,746.2 | 3,951.0 |
| 2020 | 2,004.2 | 1,837.7 | 3,841.9 |
| 2021 | 2,143.6 | 1,784.5 | 3,928.1 |
| 2022 | 3,173.4 | 1,091.8 | 4,265.2 |
| 2023 | 3,094.9 | 1,640.7 | 4,735.5 |
| 2024 | 3,428.9 | 1,384.5 | 4,813.5 |
| 2025 | 2,515.3 | 1,863.9 | 4,379.1 |

Exports, consumption and losses are not published by calendar year.

Fiscal, BPC:

| FY | Generation (sent out) | Purchased | Exports (SAPP sales) | Consumption (sales - SAPP) | Losses | Loss rate |
|---|---|---|---|---|---|---|
| 2014/15 | 2,449 | 1,575 | none printed | 3,495 | 529 | 14.64% |
| 2015/16 | 2,365 | 1,679 | none printed | 3,479 | 564 | 15.18% |
| 2016/17 | 2,631 | 1,297 | 70 | 3,279 | 579 | 16.29% |
| 2017/18 | 3,004 | 840 | 127 | 3,209 | 509 | 14.89% |
| 2018/19 | 2,824 | 1,101 | 86 | 3,208 | 632 | 14.00% |
| 2019/20 | 1,910 | 2,087 | 42 | 3,279 | 676 | 16.91% |
| 2020/21 | 2,112 | 1,662 | 2 | 3,199 | 573 | 15.18% |
| 2021/22 | 2,223 | 1,798 | 15 | 3,389 | 617 | 15.35% |
| 2022/23 | 3,426 | 1,000 | 218 | 3,565 | 642 | 14.51% |
| 2023/24 | 2,994 | 1,780 | 221 | 3,754 | 793 | 16.62% |

In FY 2023/24, consumption by sector was mining 882, commercial 1,269, domestic 1,304 and government 299 GWh.

### 4.5 Trade (GWh)

Imports by supplier, calendar (sum of four quarterly tables; Statistics Botswana):

| Supplier (counterparty) | 2021 | 2023 | 2024 | 2025 |
|---|---|---|---|---|
| Eskom (South Africa) | 946.2 | 181.1 | 522.7 | 1,130.0 |
| ZESCO (Zambia) | 305.1 | 832.4 | 549.9 | 278.1 |
| EDM (Mozambique) | 92.5 | 329.9 | 94.8 | 0.3 |
| NamPower (Namibia) | 62.1 | 129.4 | 97.0 | 270.2 |
| SAPP markets | 297.6 | 81.4 | 23.6 | 79.9 |
| Cross-border supplies | 81.0 | 86.4 | 96.5 | 105.3 |
| **Total** | **1,784.5** | **1,640.7** | **1,384.5** | **1,863.9** |

- **2022**: Q1-Q3 only.
  - Eskom 343.0, ZESCO 126.3, EDM 65.1, SAPP 196.2, cross-border 74.3, NamPower 10.5 GWh.
  - The Q4 2022 brief repeats the Q3 table, so no 2022 total by supplier exists. The annual total is 1,091.8 GWh.
- **2014-2020**: totals only (2020: 1,837.7 GWh).
- **FY 2023/24, BPC Table 1** (MWh):
  - Eskom scheduled 36,180 and Eskom emergency 143,224 (179.4 GWh together).
  - EDM 378,631; ZESCO 860,632; NamPower 191,649; SAPP markets 78,766; cross-border 84,628.
  - Total 1,773,710 at an average 206.95 thebe/kWh.
- **Supplier shares only**: FY 2015/16 (EDM 33%, Eskom 31%, Eskom emergency 32%, NamPower-SAPP 2%; BPC Annual Report 2016) and FY 2022/23 (Eskom scheduled 36%, SAPP 20%, ZESCO 23%, cross-border 10%, EDM 9%; IR 2023 p.47). I did not convert them to GWh.
- **Exports**: BPC sales to the SAPP market only, by fiscal year: 70 (2016/17), 127, 86, 42, 2, 15, 218, 221 GWh (2023/24). No buyer is named. Statistics Botswana gives no exports.

Mirror data (partner records):

| Partner record | Period | Value | Botswana's figure |
|---|---|---|---|
| Eskom international sales to Botswana (ZAF review) | FY 2023/24 | 179 | BPC: Eskom 179.4 (match) |
| same | FY 2021/22 to 2025/26 | 851, 370, 179, 771, 1,013 | SB calendar Eskom: 946.2 (2021), 181.1 (2023), 522.7 (2024), 1,130.0 (2025) |
| Mozambique MIREME, exports to Botswana | 2021, 2023, 2024 | 92.55, 329.921, 296.408 | SB EDM: 92.5, 329.921 (exact match), 94.8 |
| Mozambique INE yearbook | 2020-2024 | 13, 93, 130, 396, 100 | SB EDM 2024: 94.8 |
| NamPower purchases from BPC (Botswana export) | FY Jul-Jun 2022/23 | 0.4 | not in BPC's sales table |
| ZESCO exports (ERB Zambia, ZMB review) | 2024 | 22% of 2,555 GWh to BPC, no GWh printed | SB ZESCO 549.9 |

### 4.6 Peak (MW), BPC "System maximum demand"

| FY | MW |
|---|---|
| 2014/15 | 610 |
| 2015/16 | 595 |
| 2016/17 | 586 |
| 2017/18 | 549 |
| 2018/19 | 587 |
| 2019/20 | 561 |
| 2020/21 | 626 |
| 2021/22 | 627 |
| 2022/23 | 661 |
| 2023/24 | 661 |
| "2024" (Energy Compact) | 678 |

No date or time is given. FY 2017/18 is confirmed in the text of the 2018 report: "the recorded peak demand was 549MW against a forecast of 630MW, whereas the base load requirement remained at a level of 350MW".

### 4.7 Tariffs 2025 (BWP/kWh, VAT inclusive), `BWA_tariffs.csv`

| Category | 1 January to 30 June 2025 | 1 July to 31 December 2025 |
|---|---|---|
| **Domestic (TOU 4), first 200 kWh/month** | 0.9839 | 0.6887 |
| **Domestic (TOU 4), above 200 kWh/month** | 1.3663 | 1.4346 |
| Domestic fixed charge, BWP/month (left out) | 34.02 | 32.22 |
| **Large Business (TOU 8, at or above 11 kV), energy** | 0.8107 | 1.1350 |
| Large Business demand charge (left out) | 237.4521 | 332.4329 |
| Mining (TOU 8), energy | 0.8107 | 1.2161 |
| Medium Business (TOU 7), energy | 0.8992 | 1.2589 |
| Levy, all categories | 0.10 | 0.10 |

- The sheet's adjustments: domestic under 200 kWh -30%, over 200 kWh +5%, large business +40%, mining +50%.
- For a household using 300 kWh, I read the blocks as successive slices:
  - 1.1114 BWP/kWh before 1 July and 0.9373 after, including VAT and without the levy.
  - Days-weighted 2025: 1.0236 BWP/kWh including VAT, 0.8979 before VAT (0.0665 USD).
- Large Business, days-weighted, before VAT: 0.8545 BWP/kWh (0.0633 USD).
- Details in `BWA_fx_tax.md`.

## 5. Comparison with the explorer

The explorer's file is `public/data/supply/BWA.json` (Ember, refreshed 22 December 2026, 2015-2024).

### 5.1 Generation (GWh)

| Year | Ember total | Statistics Botswana, calendar (net) | Ember vs SB | BPC FY ending 31 March, gross (coal + diesel) | Ember vs BPC FY |
|---|---|---|---|---|---|
| 2015 | 2,970 | 2,446 | +21.4% | 2,859 (FY 2014/15) | +3.9% |
| 2016 | 2,690 | 2,374 | +13.3% | 2,690 (FY 2015/16) | 0.0% |
| 2017 | 3,020 | 3,020 | 0.0% | 3,005 (FY 2016/17) | +0.5% |
| 2018 | 3,110 | 2,730 | +13.9% | 3,432 (FY 2017/18) | -9.4% |
| 2019 | 2,509 | 2,205 | +13.8% | 3,227 (FY 2018/19) | -22.2% |
| 2020 | 2,180 | 2,004 | +8.8% | 2,176 (FY 2019/20) | +0.2% |
| 2021 | 2,491 | 2,144 | +16.2% | 2,403 (FY 2020/21) | +3.7% |
| 2022 | 2,561 | 3,173 | -19.3% | 2,542 (FY 2021/22) | +0.7% |
| 2023 | 3,241 | 3,095 | +4.7% | 3,913 (FY 2022/23) | -17.2% |
| 2024 | 3,487 | 3,429 | +1.7% | 3,389 (FY 2023/24) | +2.9% |
| 2025 | none | 2,515 | | | |

By component (GWh):

| Year | Ember coal | BPC FY ending March: Morupule A + B | Ember oil | BPC FY emergency diesel | Ember solar | Ember net imports | SB imports (calendar) | BPC FY purchased minus SAPP sales | Ember demand | SB distribution | BPC FY sent out + purchased - SAPP |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2015 | 2,860 | 2,795 | 110 | 64 | 0 | 1,470 | 1,528 | 1,575 | 4,440 | 3,974 | 4,024 |
| 2016 | 2,680 | 2,604 | 10 | 86 | 0 | 1,670 | 1,554 | 1,679 | 4,360 | 3,929 | 4,044 |
| 2017 | 3,010 | 2,994 | 10 | 11 | 0 | 1,220 | 752 | 1,227 | 4,240 | 3,772 | 3,858 |
| 2018 | 3,090 | 3,427 | 10 | 5 | 10 | 710 | 1,189 | 713 | 3,820 | 3,919 | 3,717 |
| 2019 | 2,500 | 3,227 | 0 | 0 | 9 | 1,010 | 1,746 | 1,015 | 3,519 | 3,951 | 3,839 |
| 2020 | 2,120 | 2,122 | 50 | 54 | 10 | 2,050 | 1,838 | 2,045 | 4,230 | 3,842 | 3,955 |
| 2021 | 2,390 | 2,309 | 90 | 94 | 11 | 1,660 | 1,785 | 1,660 | 4,151 | 3,928 | 3,772 |
| 2022 | 2,450 | 2,451 | 100 | 91 | 11 | 1,800 | 1,092 | 1,783 | 4,361 | 4,265 | 4,006 |
| 2023 | 3,190 | 3,880 | 30 | 33 | 21 | 1,510 | 1,641 | 782 | 4,751 | 4,736 | 4,208 |
| 2024 | 3,370 | 3,264 | 50 | 125 | 67 | 1,240 | 1,385 | 1,559 | 4,727 | 4,813 | 4,553 |

What the differences come from, where the sources allow:

- **Fiscal years labelled as calendar years.** In 2016-2022, Ember's net imports equal BPC's purchases minus SAPP sales for the fiscal year ending 31 March within 1% in every year.
  - Ember's coal matches Morupule A + B for the same fiscal year in 2016, 2017, 2020 and 2022 (within 3%).
  - In 2021 Ember's 2,390 equals the plant split printed in BPC's 2021 report (687 + 1,699 = 2,386), later revised to 672 + 1,637.
  - In 2015, Ember's 2,860 equals the 2019 edition's "Morupule B" of 2,859, which then included the emergency plants.
  - 2018 and 2019 do not match either basis. Their net imports still match the fiscal year.
- **Gross against net.** Ember's generation is gross: it includes BPC's station use, 265-488 GWh a year. So Ember's demand (gross generation plus net imports) is 3-12% above the official net figures in most years.
- **2022.** The calendar year saw Morupule B's recovery: Statistics Botswana gives 3,173 GWh. Ember shows 2,561, which is the year to March 2022, so the gap is -19%.
- **2023-2024.** Ember's totals are within 5% of Statistics Botswana's calendar figures. But its coal (3,190 and 3,370) matches neither the calendar total nor a fiscal year, and its 2024 oil (50) and solar (67) are not supported:
  - **Oil**: Statistics Botswana gives diesel of 33.7 GWh in the second half of 2024 alone. BPC gives 125 GWh (or 101.42 GWh in the text) for FY 2023/24.
  - **Solar**: Statistics Botswana gives 5.4 GWh in the second half of 2024, and BPC's IPP purchases were 5.94 GWh in FY 2023/24.
  - Ember's 2018-2023 solar (9-21 GWh) is well above what a 1.3 MW plant produces. It may be a rooftop estimate. BERA's 2022/23 annual report gives solar at 0.77% of generation in 2022/23, which is about 27 GWh on its own generation figure (3,497,397 MWh). The layout of that page is garbled, so I give it as a lead only.
- **2025** is available officially (2,515 GWh), not in Ember.

### 5.2 Capacity (MW)

| | Ember 2015-2023 | Ember 2024 | Official |
|---|---|---|---|
| Coal | 730 | 730 | 732 (Morupule A 132 + B 600), every year |
| Oil | 70 | 70 | 160 (Orapa 90 + Matshelagabedi 70) |
| Solar | 0 (2015-2018), 10 (2019-2023) | 70 | 1.3 to 2020; 5.3 utility + 10 rooftop at 31 March 2024; 50 MW Mmadinare completed February 2025; 74.6 in July 2025 |
| Total | 800-810 | 870 | 892 (March 2025), 913 (July 2025) |

- Ember's oil capacity leaves out Orapa, a 90 MW diesel-fired gas turbine plant.
- Ember's 2024 solar (70 MW) matches the July 2025 situation, not the end of 2024. Mmadinare was completed in February 2025.
- The SAPP utility table for FY 2014/15 (regional) gives BPC 892 MW installed and 460 MW net, which supports the 160 MW of diesel (SAPP review).

### 5.3 Trade: Comtrade against national data (GWh)

| Year | Comtrade: Botswana imports from South Africa (explorer) | Comtrade mirror: South Africa exports to Botswana | Comtrade mirror: Zambia exports to Botswana | SB total imports | SB Eskom | SB ZESCO | Eskom sales to Botswana, FY Apr-Mar starting that year |
|---|---|---|---|---|---|---|---|
| 2015 | 0 | 1,158.7 | 38.2 | 1,527.7 | | | 1,099 |
| 2016 | 0 | 1,237.7 | 0 | 1,554.5 | | | 984 |
| 2017 | 0 | 301.4 | 0 | 752.1 | | | 147 |
| 2018 | 0 | 146.1 | 0 | 1,189.5 | | | 247 |
| 2019 | 0 | 998.1 | 0 | 1,746.2 | | | 1,261 |
| 2020 | 0 | 942.2 | 42.4 | 1,837.7 | | | 785 |
| 2021 | 0 | 1,240.1 | 1.5 | 1,784.5 | 946.2 | 305.1 | 851 |
| 2022 | 0 | 528.0 | 0 | 1,091.8 | Q1-Q3: 343.0 | Q1-Q3: 126.3 | 370 |
| 2023 | 284.0 | 148.0 | 32.4 | 1,640.7 | 181.1 | 832.4 | 179 |
| 2024 | | | | 1,384.5 | 522.7 | 549.9 | 771 |
| 2025 | | | | 1,863.9 | 1,130.0 | 278.1 | 1,013 |

- **Botswana's own Comtrade record** shows no imports before 2023 and only 284 GWh in 2023, against 1,641 GWh in Statistics Botswana. The zeros mean no record, not no trade.
- **Comtrade's 2023 figure** for South Africa (284) is above both Statistics Botswana's Eskom line (181.1) and Eskom's own sales (179 in FY 2023/24).
- **Comtrade's South African mirror** is closer in level but not in detail: 1,240 GWh in 2021 against 946 GWh from Eskom.
  - The 2021 mirror is close to Eskom plus SAPP-market purchases (1,243.8 GWh). This may mean that South African customs also count market trades delivered through South Africa. I cannot confirm it.
- **Comtrade's Zambian mirror** (0-42 GWh) misses nearly all ZESCO supplies (305-832 GWh). They cross Zimbabwe or another third country, and Comtrade has no Zimbabwe-to-Botswana row.
- Comtrade has no record of EDM or NamPower supplies to Botswana.
- **The explorer has no exports for Botswana.** BPC's SAPP-market sales were 218-221 GWh a year in FY 2022/23 and 2023/24.
- **Regional (SAPP) tables** are not a good check. The SAPP utility statistics repeat 1,207 GWh of BPC net imports for 2014/15 to 2016/17 and 311.86 GWh for 2017/18 to 2020/21. They also repeat the old 610 MW peak (SAPP review, `sapp_flows.csv`, `sapp_peaks.csv`).

### 5.4 Peak and tariffs

- The explorer has no peak. BPC's series is above.
- BERA's annual report 2019/20 gives maximum demand of "600 MW in FY 18/19" and "610 MW in FY 19/20". BPC's revised series gives 587 and 561 MW.
- The explorer's tariffs (residential 0.095, industrial 0.078 USD/kWh; unsourced) compare with 0.0758 USD/kWh (household, 300 kWh, VAT included, days-weighted) and 0.0633 USD/kWh (large business, before VAT).

## 6. Open doubts

1. **Ember's basis.** The fiscal-year pattern is clear for net imports in 2016-2022 and for coal in most of those years. In 2018 and 2019 Ember's generation matches neither BPC's fiscal year nor Statistics Botswana's calendar year. 2023-2024 seem to follow another source.
2. **Revisions in BPC's plant split.**
   - BPC's 2021 report gave FY 2020/21 as Morupule A 687, B 1,699, station usage 369 GWh. Later editions give 672, 1,637 and 291. Sent out (2,112) is the same.
   - The 2016 report gave FY 2015/16 sent out as 2,057.3 GWh, which does not add up with its own purchases and total. Later editions give 2,365.
   - I used the latest edition (IR 2023/24) throughout.
3. **Emergency generation FY 2023/24.** The key statistics give 125 GWh. The text gives "57.69 GWh and 43.73 GWh ... a total of 101.42 GWh", "an increase of 33.26 GWh" over the previous year, which was 33.25 GWh. FY 2021/22 has the same kind of gap (91 in the table, 89 in the text).
4. **Statistics Botswana against BPC.**
   - Generation: the monthly sums match BPC's sent out within 2 GWh in FY 2016/17 to 2023/24, except FY 2021/22 (2,192 against 2,223). In FY 2014/15 and 2015/16 they differ by 115 and 6 GWh.
   - Imports: they match BPC's purchases within 5 GWh in FY 2017/18 to 2023/24. In FY 2014/15 to 2016/17 Statistics Botswana is 77-112 GWh lower.
5. **Statistics Botswana's quarterly tables.**
   - The Q4 2022 brief repeats the Q3 2022 import table.
   - The Q2 2022 table is headed "First Quarter 2022" but holds Q2 data.
   - The Q1 2026 import table is headed "Fourth Quarter 2025".
   - The Q4 2025 text gives solar as "3, 989 MWh" where the table gives 33,989.
   - Table 1 and Table 4 of the Q4 2025 brief give two different Q4 2025 indices (174.7 and 178.8).
   - None of this affects the annual totals.
6. **Cross-border line.** It is not split by country. It may include supplies from countries other than Namibia and Zambia ("such as").
7. **Peak definition.** BPC does not define "System maximum demand".
   - The 2018-2020 reports printed 610 MW for every year from FY 2015/16 to 2019/20; the 2021 edition revised them.
   - FY 2022/23 and 2023/24 are both 661 MW, which may also be a repeat.
   - The Energy Compact's 678 MW "(2024)" has no basis or date.
   - Ministers and the President quoted "about 700 MW" in 2025. That is not a measured annual maximum, and the speech could not be downloaded.
8. **Tariffs.**
   - BERA's own decision notice for the 1 July 2025 tariffs was not found online. The approval is confirmed only indirectly: BPC's December 2025 application to BERA refers to "the recently approved average tariff adjustment of 24%", and Mmegi (14 July 2026) dates BERA's award to March 2025.
   - The start date of the old tariff is not printed. BERA awarded no increase for FY 2022/23, and the increases asked for 2023 and 2024 "were rejected" (Energy Compact p.28). So the pre-VAT level probably dates from the 3% increase of FY 2021/22, and the VAT-inclusive figures from 1 April 2023, when VAT returned to 14%.
   - Whether the 200 kWh blocks are slices or apply to the whole consumption is not stated.
   - The unit of the demand charge is not printed. BERA's July 2026 statement says it was in kW until August 2026.
9. **Electrification levy.** The 10 thebe/kWh rate is shown by BPC. The amending regulations of 2022 were identified by title only and not read.
10. **Exchange rate.** The 2025 average is computed from the Bank of Botswana's monthly averages, as the Bank says it computes annual averages. It is not a published figure.

## 7. Sources tried without result

- **BPC FY 2016/17 and FY 2024/25 reports**: not on https://www.bpc.bw/annual-reports/. The Energy Compact notes that "as of March 2025, the 2024 report had not been published".
- **Statistics Botswana briefs for Q4 2015, Q1 2016, Q3 2018, Q1 2019, Q1 2020**: not listed. The Q1 2020 link gives an empty file. This does not matter for the totals: the later monthly tables cover every month.
- **Generation by source before Q3 2024**: the briefs give no fuel split before Table 2 appeared in the Q3 2024 brief.
- **BERA decision on the 2025/26 tariff**: not on bera.co.bw, and no Internet Archive copy. The site's download folders listed in the archive (2024-2026) hold only the 2026/27 and 2027/28 documents.
- **Electrification levy instruments**: S.I. 26 and 27 of 2010 and the 2022 amendment on testelaws.botswanalaws.com. The domain did not resolve. The Daily News article of February 2022 (dailynews.gov.bw/news-detail/65221) returns 404.
- **Ministry of Minerals and Energy, Committee of Supply speech, 4 March 2025** (botswanaspeaks.gov.bw): download failed.
- **Bank of Botswana annual average for 2025**: not in the Annual Report 2025 or in the statistics workbook (annual rows stop in 2021).

## Exchange rate and taxes (tariff)


All sources accessed 2026-12-22. Saved copies are under `data-source/raw/BWA/` in the repo.

## 1. Exchange rate, calendar 2025

**13.497 BWP per USD** (2025 average), computed by the Bank of Botswana's own method from its monthly averages. The Bank publishes no annual figure for 2025.

- Source: Bank of Botswana, "Botswana Economic and Financial Statistics", October 2026 edition (Excel workbook), Table 6.10 "Exchange Rates: Foreign Currency Per Pula - Averages", sheet "6.10", rows "2025 Jan" to "Dec" (rows 35 to 46), column "US dollar".
- URL: https://www.bankofbotswana.bw/sites/default/files/publications/Botswana%20Economic%20and%20Financial%20Statistics%20-%20October%202026%20%20.xlsx (listed on https://www.bankofbotswana.bw/botswana-economic-and-financial-statistics). Saved as `BOB/Botswana Economic and Financial Statistics - October 2026  .xlsx`.
- The table is in US dollars per pula. Annual rows stop in 2021; from 2024 it gives months only.
- Its note 1 says: "The monthly averages are calculated from the daily exchange rates. The quarterly and annual averages are calculated from the relevant monthly averages."

Monthly averages for 2025, USD per BWP as published, and the inverse:

| Month | USD per BWP | BWP per USD (inverse) |
|---|---|---|
| Jan | 0.071686 | 13.950 |
| Feb | 0.072212 | 13.848 |
| Mar | 0.073083 | 13.683 |
| Apr | 0.072298 | 13.832 |
| May | 0.073962 | 13.520 |
| Jun | 0.074714 | 13.384 |
| Jul | 0.074904 | 13.350 |
| Aug | 0.074735 | 13.381 |
| Sep | 0.075245 | 13.290 |
| Oct | 0.075286 | 13.283 |
| Nov | 0.075033 | 13.327 |
| Dec | 0.075904 | 13.175 |

How the annual figure is computed:

- The mean of the twelve monthly USD-per-BWP averages is 0.0740886. This follows the Bank's note.
- Its inverse is 13.497 BWP per USD.
- The mean of the twelve inverted monthly values is 13.502 BWP per USD. The two methods differ by 0.03%.

The Bank of Botswana Annual Report 2025 (`BOB/Annual Report 2025.pdf`) discusses the exchange rate but gives no annual USD average.

## 2. Taxes and levies on electricity in 2025

**The published BPC tariffs include VAT.** The BPC tariff sheet is titled "Electricity Tariff Adjustments 1st July 2025 VAT inclusive". It gives the "Old Tariff" and the "New Tariff" side by side, both on the same VAT-inclusive basis.

- Source: BPC, tariff sheet image, https://www.bpc.bw/wp-content/uploads/2025/07/2025-BPC-TARIFF.jpg, linked from https://www.bpc.bw/tariffs-information/. Saved as `BPC/2025-BPC-TARIFF.jpg`.

**VAT: 14% for the whole of 2025.**

- BURS, "Public Notice: Reverting to 14 per cent VAT rate" (March 2023): "with effect from 01 April 2023, all VAT registered persons will now be required by law to charge VAT at the rate of 14 per cent."
  - Internet Archive copy: https://web.archive.org/web/20230329182107/https://www.burs.org.bw/images/img/PUBLIC%20NOTICE_REVERTING%20TO%2014%20PER%20CENT%20VAT%20RATE_.pdf. Saved as `BURS/wayback_20230329_PUBLIC_NOTICE_REVERTING_TO_14_PER_CENT_VAT_RATE.pdf`.
- BURS, "Public Notice: Update on the VAT changes" (January 2023). It gives the legal basis: the reduced 12% rate applied "in terms of Section 7(1) of the VAT Act" through Statutory Instrument No. 5 of 2023, until 31 March 2023.
  - Internet Archive copy: https://web.archive.org/web/20230126215959/https://www.burs.org.bw/images/img/PUBLIC%20NOTICE_UPDATE%20ON%20THE%20VAT%20CHANGES.pdf. Saved as `BURS/wayback_20230126_PUBLIC_NOTICE_UPDATE_ON_THE_VAT_CHANGES.pdf`.
- **Legal source**: Value Added Tax Act, section 7(1), standard rate 14%. The rate rose from 12% to 14% on 1 April 2021, according to secondary sources (PwC tax summaries, VATCalc). It was cut to 12% from 3 August 2022 to 31 March 2023 and returned to 14% on 1 April 2023.
- BURS's website now links to a VAT Act "of 2026". It is not relevant to 2025.

**National electrification levy: 0.10 BWP (10 thebe) per kWh.**

- The BPC sheet shows a separate column "LEVY kWh" with 0.10 for every customer category, under both the old and the new tariff.
- **Legal source**: Control of Goods (National Electrification (Levy)) Regulations, S.I. No. 26 of 2010. It set the levy at 5 thebe per kWh sold, to be paid into the National Electrification Fund (National Electrification Fund Order, S.I. No. 27 of 2010).
  - The botswanalaws.com copies (testelaws.botswanalaws.com) did not resolve from this network. The S.I. texts were not saved.
- **Increase to 10 thebe in 2022**: the Botswana e-Laws list of 2022 statutory instruments names a "Control of Goods (National Electrification) (Levy) (Amendment) Regulations, 2022" (S.I. No. 2 of 2022). A Daily News report of February 2022 said the levy had risen from 5 to 10 thebe per kWh. I found both through a web search and could not open either (e-Laws unreachable; the Daily News link returns 404).
  - So the 10 thebe rate rests on the BPC tariff sheet. The amending instrument is identified by title only.
- The sheet does not say whether VAT is charged on the levy.

**BERA levies.** BERA collects regulatory fees from licensees (BERA Act, No. 13 of 2016, saved as `BERA/BERA_ACT_13_of_2016.pdf`; text layer almost empty). They are not shown as a separate line on the tariff sheet.

## 3. Summary for the explorer

- **Households, 300 kWh a month.** The two domestic blocks apply to the first 200 kWh and to consumption above 200 kWh. I read them as successive slices.
  - The sheet does not say so.
  - BPC's own band averages in its 2026/27 application support this reading. For example, 0.78 BWP/kWh for the 201-300 kWh band, apparently before VAT; if the whole consumption were billed at the upper rate it would be 1.26 (BERA consultation paper of 15 December 2025, Table 4).

  | Period | Days | BWP/kWh incl. VAT, without levy | BWP/kWh before VAT |
  |---|---|---|---|
  | 1 January to 30 June 2025 | 181 | (200 x 0.9839 + 100 x 1.3663) / 300 = 1.1114 | 0.9749 |
  | 1 July to 31 December 2025 | 184 | (200 x 0.6887 + 100 x 1.4346) / 300 = 0.9373 | 0.8222 |
  | Days-weighted 2025 | | 1.0236 (0.0758 USD) | 0.8979 (0.0665 USD) |

  Adding the 0.10 BWP/kWh levy gives 1.1236 BWP/kWh (0.0832 USD) including VAT.
- **Industry: Large Business, TOU 8** (business customers supplied at or above 11,000 V). Energy charge only; fixed and demand charges are left out.

  | Period | BWP/kWh incl. VAT | BWP/kWh before VAT |
  |---|---|---|
  | 1 January to 30 June 2025 | 0.8107 | 0.7111 |
  | 1 July to 31 December 2025 | 1.1350 | 0.9956 |
  | Days-weighted 2025 | | 0.8545 (0.0633 USD) |

  Mining (also TOU 8) rose to 1.2161 BWP/kWh from 1 July 2025.
- **Exchange rate**: 13.497 BWP per USD.
