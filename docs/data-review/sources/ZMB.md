# Zambia: official electricity statistics 2015-2025

**Decisions in the explorer (22 December 2026), where they differ from the text below:**

- 2024 and 2025 from ERB's 2025 edition, with the Dangote plant. Capacity 2022 is a gap (total only).
- Trade totals: ZESCO, plus CEC's imports in 2015-2018 and 2025 (686.67 GWh, as ERB's trade section and Figure 3-6 count them; the CEC section's 1,077.95 is not used), CEC's and the traders' exports from 2024 (GreenCo's 2025 market sales, 14.33 GWh, included). Partners: Zimbabwe's records (ZESCO's sales to Zimplats, ZPC's sales to ZESCO; ZPC's sales to CEC exceed CEC's imports and are not used), Tanzania's Economic Survey, CEC's exports to DR Congo. ZESCO's 2024 partner shares are not converted to GWh.
- Peak: 2017-2022 and 2024-2025; the 2015 figure is not used.
- Tariff: residential at 300 kWh with VAT and excise (added, 19%), days-weighted (USD 0.0508); MD2 energy charge without taxes (USD 0.0910).


All sources accessed 2026-12-22. Saved copies are under `data-source/raw/ZMB/` in the repo. Values are in GWh unless stated.

## 1. Summary

| Block | Coverage | Source | Status |
|---|---|---|---|
| Generation by fuel, calendar | 2015-2025 | Energy Regulation Board (ERB), Energy Sector Report (ESR): 2021 edition for 2015-2021, 2023 edition for 2022-2023, 2025 edition for 2024-2025 | Complete. Sent out, grid plants of ZESCO and IPPs. Fuel totals are sums of plant rows |
| Capacity by fuel | year-end 2015-2025 | ERB ESR appendices and tables | 2015 partial (no total), 2022 total only |
| Balance | 2015-2025 | ERB ESR | Generation, ZESCO trade, consumption. Losses in percent only |
| Trade by partner | totals 2015-2025; partner shares 2024 | ERB ESR; mirror from ZERA (Zimbabwe) and Tanzania | Partner GWh not published by any Zambian source. ZESCO only up to 2023 |
| Peak | 2015, 2017-2022, 2024-2025 | ZESCO Integrated Reports, ERB ESR | 2016 and 2023 not found. Load shedding in most years |
| Tariffs 2025 | full year, two periods | ERB decisions of 10 Oct 2024 (with three extensions) and 31 Oct 2025 | Complete. Rates exclude VAT 16% and excise 3% |
| FX and taxes | 2025 | ERB ESR 2025 (Bank of Zambia rates), checked on the BoZ daily series | See `ZMB_fx_tax.md` |

**Main findings.**

- **Ember 2024 is 46% too high.** ERB gives 13,566.5 GWh sent out in 2024. The explorer shows 19,843 GWh (Ember). The gap is hydro: ERB 10,714 GWh, Ember 17,000. The lead from the earlier pass is confirmed. Ember's 2024 hydro is close to 2023 (17,090), but 2024 was the drought year: Kariba North Bank fell from 2,955 to 1,731 GWh and Kafue Gorge from 7,498 to 4,784.
- **Ember did not repeat 2023 for 2023 itself.** Ember 2022 and 2023 hydro (17,090 both) are right: ERB gives 17,088.9 and 17,090.6. The two years happen to be nearly equal.
- **2015-2023: Ember follows ERB closely.** Totals are within 2% every year. Ember adds 70-80 GWh of bioenergy that ERB does not count (sugar estates' own plants). Ember's 2019 coal (1,670 against 1,887), 2019 oil (600 against 704) and 2020 oil (320 against 600) are low.
- **ERB reports energy sent out**, not gross generation. The 2025 edition defines national generation as "the total energy sent out by grid-connected power stations operated by the public utility, ZESCO, and Independent Power Producers". Earlier editions say "generation sent out" in every table.
- **2025 is now available:** 14,560.2 GWh sent out (hydro 11,835, coal 2,282, oil 196, solar 248). Installed capacity 4,107.86 MW at the end of 2025.
- **Comtrade misses most of Zambia's trade.** Comtrade has flows only in 2015, 2020, 2021 and 2023. ERB gives ZESCO exports of 2,150 GWh in 2021 and 3,661 GWh in 2023, against 21 and 504 GWh in Comtrade. No Zambian source publishes GWh by partner; ERB gives shares for 2024.

## 2. Definitions and scope

**Generation (ERB).** "Generation sent out" by plant, in GWh, from licensees' returns. The tables cover:

- ZESCO's large hydro stations (Kafue Gorge Upper, Kariba North Bank, Victoria Falls; KNBE and Kafue Gorge Lower are filed under "major stations" in ESR 2022-2023 and under IPPs in ESR 2024-2025);
- ZESCO's mini-hydro stations (Lunzua, Lusiwasi Lower and Upper, Chishimba, Musonda, Shiwang'andu);
- ZESCO's isolated diesel stations;
- the IPPs selling to ZESCO: Itezhi-Tezhi (ITPC), Lunsemfwa Hydro (LHPC, which includes Mulungushi), Maamba (coal), Ndola Energy (HFO, converted to diesel in 2024), Kafue Gorge Lower (from 2021), Bangweulu and Ngonye (solar, from 2019), and from 2025 KNBE Chisamba solar and Solarcentury (Mailo) solar.

Changes of scope:

- **2024-2025 (ESR 2025).** Adds Dangote Cement's 30 MW captive coal plant (242.14 GWh in 2024, 197.35 in 2025), CEC's emergency diesel generators, ZESCO "market generators" and, in 2025, United Capital Fertilizer's captive coal plant. ESR 2025 footnote 14 (PDF p.25) says the 2024 total "restated from 13,318GWh to include Dangote figures not reported". ESR 2024 itself printed 13,324.38.
- **Not included in any year:** CEC's standby gas turbines up to 2023 (5.96 to 13.84 GWh a year, reported separately in the CEC section), CEC Renewables' solar plants (Riverside, Itimpi), Zambia Sugar and other own-use plants, mini-grids and rooftop solar. ESR 2019 (footnote 11, PDF p.19) says "Other Independent Generators such as Zambia Sugar and Dangote are not included in the installed capacity".
- ERB's renewable chapter gives a wider solar total: "total net electricity sent out from the renewable energy generation plants was 515.36 GWh in 2025, compared to 203.14 GWh in 2024" (ESR 2025 PDF p.25). Table 3-6 has 247.6 and 129.4 GWh. The difference is mainly CEC Renewables' plants.

**Fuel labels.** Hydro: all the stations listed above as hydro. Coal: Maamba, Dangote, UCF. Oil & Other Fossil: Ndola Energy (HFO, then diesel), ZESCO diesel stations, CEC emergency generators, ZESCO market generators (ERB's "LSGO" group). Solar: Bangweulu, Ngonye, KNBE Chisamba, Solarcentury. No bioenergy, wind or gas.

**Capacity.** ERB's national list at year end, grid and off-grid. It includes CEC's 80 MW standby gas turbines (filed under diesel) and, from 2020, Dangote's 30 MW. ERB splits "Diesel" and "Heavy Fuel Oil"; the CSV adds them as Oil & Other Fossil.

**Imports and exports.** ZESCO's trade through the SAPP markets and bilateral contracts. Partners are contract counterparties (NamPower, BPC, SNEL, EDM, Eskom, ZPC), not physical borders. Physically, power from Mozambique and South Africa reaches Zambia through Zimbabwe (ESR and ZERA tables show EDM and Eskom contracts). Exports to NamPower use the Caprivi Link; exports to BPC cross Zimbabwe or Namibia. Up to 2023 only ZESCO's trade is reported; CEC's imports appear in its own table (2015-2018) and its DRC exports from 2024. Licensed traders (GreenCo, Kanona) appear from 2024.

**Consumption.** "National Demand less losses": sales by economic sector, including mining customers supplied by CEC (Table 3-7 of ESR 2025, "Mining (Transmission)"). Losses are not published in GWh.

**Peak.** ZESCO's "maximum demand for the year" on its grid, and ERB's "all-time peak demand" or "peak national system demand". No source says whether these are gross or net, or whether they include exports. In years of load shedding (2015-2016, 2019-2020, 2022-2025) recorded peaks are suppressed.

**Calendar years.** ERB, ZESCO (integrated reports) and the Bank of Zambia all use calendar years. No conversion was needed.

## 3. Sources

### 3.1 Energy Regulation Board, Energy Sector Report (annual, calendar year)

All listed on https://www.erb.org.zm/statistics. URL pattern `https://www.erb.org.zm/wp-content/uploads/files/esr<year>.pdf`. Saved as `ERB/esr2015.pdf` to `ERB/esr2025.pdf`.

| Edition | Used |
|---|---|
| ESR 2015 | Section 1, PDF p.15 (printed p.1): peak demand 2,616 MW; section 2.1 PDF p.17 (p.3): capacity; Figure 2-2 PDF p.18 (p.4): total sent out 13,299 / 14,453 / 13,440 GWh (2013-2015); section 2.7 PDF p.22 (p.8): ZESCO imports 785.2, exports 1,175.9; Table 2-1 PDF pp.22-23 (pp.8-9): consumption 11,449.9 |
| ESR 2016 | PDF p.18 (p.4): sent out 11,696; Figure 2-7 PDF p.23 (p.9): trade; Table 2-1 PDF p.23: consumption 10,857.5; Appendix 1 PDF p.71 (p.57): capacity |
| ESR 2017 | Figure 3-2 PDF p.46 (p.31): sent out 15,195; PDF p.51: trade and consumption 12,192.0; Appendix 4 PDF p.78 (p.63): capacity |
| ESR 2018 | Figure 3-7 data table PDF p.54 (p.38): ZESCO trade 2011-2018; consumption 13,080.1; Appendix 5 PDF p.81 (p.65): capacity at 31 Dec 2018 |
| ESR 2019 | PDF p.19 (p.3): sent out 16,189 (2018) and 15,040 (2019); Figure 3-10 data table PDF p.63 (p.47): ZESCO trade 2011-2019; PDF p.64 (p.48): consumption 12,526; Table 3-6 PDF p.67 (p.51): CEC 2015-2019; Appendix 4 PDF p.94 (p.78): capacity |
| ESR 2020 | Section 3.3 PDF p.55 (p.36): sent out 15,159; section 3.4.2 PDF p.59 (p.40): trade; Table 3-3 PDF p.60 (p.41): consumption 11,481; Table 3-7 PDF p.64 (p.45): CEC; Appendix 4 PDF p.97 (p.78): capacity |
| ESR 2021 | Table 3-1 PDF p.57 (p.37): capacity 2020-2021; PDF p.60 (p.40): sent out 17,636; **Tables 3-3 to 3-6, PDF pp.61-63 (pp.41-43): generation by plant 2010-2021**; PDF p.65: trade, consumption; Tables 3-11, 3-12 PDF p.71: CEC; PDF p.79 (p.59): maximum demand |
| ESR 2022 | PDF p.21 (p.3): sent out 19,399.12; section 3.1 PDF p.55 (p.37): capacity 3,777.3 MW; Figure 3-15 PDF p.66 (p.48): ZESCO trade 2011-2022 (chart labels); Table 3-4 PDF p.67 (p.49): consumption; Table 3-22 PDF p.82 (p.64): peaks 2021-2022 |
| ESR 2023 | Summary PDF p.21 (p.3): imports 294, exports 3,661; **Tables 3-2 to 3-6, PDF pp.31-33 (pp.13-15): generation 2022-2023**; Figure 3-4 PDF p.34 (p.16): monthly ZESCO trade; Table 3-8 PDF p.35 (p.17): consumption |
| ESR 2024 | Table 4.1 PDF p.56 (p.37): capacity 2023-2024; Tables 4.4-4.8 PDF pp.57-58 (pp.38-39): generation 2023-2024; section 4.4 PDF pp.59-60 (pp.40-41): trade with shares; Table 4.10 PDF p.61 (p.42): consumption |
| ESR 2025 | PDF pp.22-23 (pp.1-2): exchange rate; PDF p.25: renewable sent out and footnote 14; PDF p.55 (p.34): tariff decision; Table 3-5 PDF p.62 (p.41): capacity; **Table 3-6 PDF p.63 (p.42): generation 2024-2025**; PDF p.64 (p.43): trade; Table 3-7 and peak PDF p.65 (p.44); CEC PDF p.66 (p.45); GreenCo Tables 3-9, 3-10 PDF p.70; Table 3-11 PDF p.73 (p.52); Appendix 20 PDF p.115 (p.94): tariffs |

ERB also publishes a "Statistical Bulletin" (statBullet2013_2014 to statBullet2025) on the same page. Not used: the ESR tables were sufficient.

### 3.2 ERB tariff decisions (saved under `ERB_tariffs/`)

URL pattern `https://www.erb.org.zm/wp-content/uploads/PressStatements/<file>`.

- `2023-04-21_BOARDS-DECISION-ON-ZESCOS-APPLICATION-TO-ADJUST-ELECTRICITY-TARIFFS-FOR-RETAIL-CUSTOMERS-FOR-THE-PERIOD-2023-TO-2027.pdf`: multi-year tariff schedule 2023-2027, PDF pp.5-6 (scanned; read from the page images). Note on taxes, PDF p.6.
- `ZESCO-2024-EmergencyTariffPublicConsultationPaper-August2024.pdf` (under `/wp-content/uploads/files/`): ZESCO's proposal. Context only.
- `BOARDs-DECISION-ON-ZESCO-LIMITED-EMERGENCY-TARIFF_2024-10-10.pdf`: decision of 10 October 2024, effective 1 November 2024. Text pp.1-3 scanned; Appendix 1, PDF p.4, has the rates.
- `Press-Statement-ERB-Board-Decision-ZESCO-Tariff-Application.pdf`: image only. Not used.
- `PRESS-STATEMENT-EXTENSION-OF-ZESCO-LIMITED-EMERGENCY-TARIFF.pdf` (31 January 2025, Table 1), `Extention_of_Emergency_Period_Tariffs_May_to_July_2025.pdf` (30 April 2025), `PressStatement-Extention-of-Emergency-Period-Tariffs-31-07-2025.pdf` (31 July 2025): extensions to 31 October 2025.
- `Press-Statement_ZESCO_2025-10-31.pdf`: decision of 31 October 2025, tariffs from 1 November 2025, Appendix I PDF p.3.
- `END-OF-YEAR-PRESS-STATEMENT-BY-THE-ERB-DG-24-DECEMBER-2025.pdf`: confirms the dates. Context only.
- ZESCO's tariff page (https://www.zesco.co.zm/tariff.php) gives the same 1 November 2025 rates and the pre-approved 2026/27 rates. Read online; Python could not save it (certificate name mismatch).

### 3.3 ZESCO Integrated Reports (saved under `ZESCO/`)

Listed on https://www.zesco.co.zm/investments.php. URL pattern `https://www.zesco.co.zm/cms-file.php?path=posts%2Ffiles%2F<file>`. Files for 2015 to 2025, original names. Used for maximum demand only:

- 2017, PDF p.31: "The Maximum Demand for the Year was 2,195MWh which occurred on the 18th July 2017 at 18:58hours. This is the Highest demand ever recorded on the Zambian grid."
- 2018, PDF p.66: "The system maximum demand for the year was at 2,236.98 which occurred in June."
- 2019, PDF p.58: 2,146.11 MW on 25 March 2019 at 19:02.
- 2020, PDF p.60: 1,977 MW on 23 December 2020 at 19:29. The 2021 and 2022 reports repeat this 2020 paragraph word for word.
- 2025, PDF p.20: "Peak Demand: 2,203.80 MW (a decrease of 4.14% from 2024)"; average demand 1,643.49 MW.

### 3.4 Bank of Zambia (saved under `BOZ/`)

See `ZMB_fx_tax.md`. `BOZ_AVERAGE_FXRATES_2026-12-22.xlsx` (daily series from 2006), `boz_usd_daily_2025.csv` and `boz_usd_daily_2024.csv` (extracts), `boz_historical_average_exchange_rate.json` and `boz_zmw_usd_daily_latest.json` (site index files).

### 3.5 Zambezi River Authority (saved under `ZRA/`)

Annual Reports 2023, 2024 and 2025, https://www.zambezira.org/media-centre/publications. They give Kariba water allocations, not GWh:

- 2023: 30 billion m3, 15 to each utility, 29.88 used (AR 2023, PDF p.7).
- 2024: 16 billion m3; "ZESCO exceeded its allocation by 16%" while ZPC stayed within 5% (AR 2024, PDF p.36).
- 2025: 27 billion m3, raised to 28 in September 2025 (AR 2025, PDF pp.32-33).

Cross-check: Kariba North Bank plus KNBE produced 3,482.7 GWh in 2023 (ERB) and Kariba South 3,496.9 GWh (ZERA, Zimbabwe) on the same water. In 2024, with ZESCO over its allocation, the north bank produced 2,180.6 GWh and the south bank 1,967.2. The two national series are consistent with the water data.

### 3.6 Mirror data from other countries

- Zimbabwe Energy Regulatory Authority (ZERA), annual reports 2019-2025, energy-delivered tables (see `ZIMBABWE.md`, saved under `data-source/raw/ZWE/ZERA/`).
- Tanzania: imports from Zambia, Economic Survey 2021-2025, as compiled in the lot 5 review (`docs/data-review/sources/TZA.md`, section 4.5).

## 4. The series

### 4.1 Generation, sent out (GWh), `ZMB_generation.csv`

| Year | Hydro | Coal | Oil & Other Fossil | Solar | Total (sum) | Total printed by ERB | Edition |
|---|---|---|---|---|---|---|---|
| 2015 | 13,035.0 | 0 | 394.3 | | 13,429.3 | 13,440 | ESR 2021 tables |
| 2016 | 11,023.2 | 326.4 | 336.8 | | 11,686.4 | 11,696 | ESR 2021 tables |
| 2017 | 12,473.6 | 1,279.4 | 705.6 | | 14,458.6 | 15,195 | ESR 2021 tables |
| 2018 | 13,693.5 | 2,041.5 | 455.5 | | 16,190.5 | 16,189 | ESR 2021 tables |
| 2019 | 12,332.4 | 1,886.9 | 703.8 | 117.6 | 15,040.7 | 15,040 | ESR 2021 tables |
| 2020 | 12,852.1 | 1,895.6 | 599.9 | 150.2 | 15,497.8 | 15,159 | ESR 2021 tables |
| 2021 | 16,072.1 | 1,296.6 | 118.7 | 147.7 | 17,635.1 | 17,636 | ESR 2021 tables |
| 2022 | 17,088.9 | 2,164.7 | 2.5 | 143.1 | 19,399.1 | 19,399.11 | ESR 2023 |
| 2023 | 17,090.6 | 2,126.3 | 8.7 | 147.3 | 19,372.9 | 19,372.92 | ESR 2023 |
| 2024 | 10,714.3 | 2,375.6 | 347.3 | 129.4 | 13,566.5 | 13,566.52 | ESR 2025 (incl. Dangote) |
| 2025 | 11,834.9 | 2,282.2 | 195.6 | 247.6 | 14,560.2 | 14,560.23 | ESR 2025 |

- 2015-2021 come from one edition (ESR 2021, plant tables 2010-2021), so the series is consistent. The printed totals of ESR 2017 (15,195) and ESR 2020 (15,159) do not equal the sum of their own plant figures; see doubts.
- 2024 on the ESR 2024 scope (without Dangote): coal 2,133.45, total 13,324.38. Both are in the CSV.
- Main plants, 2023 / 2024 / 2025: Kafue Gorge 7,498 / 4,784 / 4,275; Kariba North Bank 2,955 / 1,731 / 3,423; Kafue Gorge Lower 4,039 / 2,337 / 1,963; Maamba 2,126 / 2,133 / 2,079.

### 4.2 Capacity, installed at year end (MW), `ZMB_capacity.csv`

| Year | Hydro | Coal | Oil (diesel + HFO) | Solar | Total |
|---|---|---|---|---|---|
| 2015 | 2,269 | | 142 | 0.06 | not printed |
| 2016 | 2,388.25 | 300 | 138.60 | 0.06 | 2,826.91 |
| 2017 | 2,398.55 | 300 | 198.60 | 0.06 | 2,897.21 |
| 2018 | 2,398.25 | 300 | 198.88 | 1.1 | 2,898.23 |
| 2019 | 2,398.50 | 300 | 193.60 | 89.13 | 2,981.23 |
| 2020 | 2,398.50 | 330 | 193.60 | 89.13 | 3,011.23 |
| 2021 | 2,704.50 | 330 | 194.8 | 89.13 | 3,318.43 |
| 2022 | | | | | 3,777.3 |
| 2023 | 3,164.14 | 330 | 194.80 | 123.12 | 3,812.06 |
| 2024 | 3,164.14 | 330 | 208.60 | 183.12 | 3,885.86 |
| 2025 | 3,176.14 | 415 | 208.60 | 308.12 | 4,107.86 |

ESR 2022 gives 2022 only as a total and percentages (hydro 83.8%, thermal 8.7%, HFO 2.9%, solar 2.4%, diesel 2.2%).

### 4.3 Balance (GWh), `ZMB_balance.csv`

| Year | Generation (sent out) | Imports | Exports | Consumption (demand less losses) | Trade scope |
|---|---|---|---|---|---|
| 2015 | 13,440 | 785.2 | 1,175.9 | 11,449.9 | ZESCO (CEC also imported 116.4) |
| 2016 | 11,696 | 2,184.9 | 794.2 | 10,857.5 | ZESCO (CEC 302.8) |
| 2017 | 15,195 | 752.9 | 1,062.9 | 12,192.0 | ZESCO (CEC 340.9) |
| 2018 | 16,189 | 152.2 | 1,250.4 | 13,080.1 | ZESCO (CEC 82.4) |
| 2019 | 15,040 | 198.2 | 975.6 | 12,526 | ZESCO |
| 2020 | 15,159 | 129.9 | 1,339.5 | 11,481 | ZESCO |
| 2021 | 17,636 | 18 | 2,150 | 12,831.4 | ZESCO |
| 2022 | 19,399.1 | 18 | 2,923 | 13,777.9 | ZESCO |
| 2023 | 19,372.9 | 294 | 3,661 | 14,642.2 | ZESCO |
| 2024 | 13,566.5 | 2,467.0 | 3,057.5 | 10,436.3 | ZESCO imports; exports ZESCO + CEC + GreenCo |
| 2025 | 14,560.2 | 3,570.8 | 3,110.1 | 15,470.6 | ZESCO + CEC + Kanona + GreenCo (sums of parts) |

Losses: transmission 6.4% and distribution 11.8% in 2025 (ERB). ZESCO transmission losses 5.13% (2018), 4.62% (2019), 5% or 795,494 MWh (2020).

### 4.4 Trade (GWh), `ZMB_trade.csv`

ZESCO totals are in 4.3. Partner detail published:

- **2024, ZESCO imports 2,467 GWh:** EDM (Mozambique) 45%, Eskom 41%, SAPP Day Ahead Market 9%, ZPC (Zimbabwe) 5%. **Exports 2,555 GWh:** NamPower 37%, BPC 22%, buyers in the DRC through SNEL 21%, "Zimbabwe Platinum mines in Zimbabwe through ZPC" 14%. The rest (6%) is not allocated; the text also names the SAPP market, Tanzania, Mozambique and Malawi. GWh are not published. For orientation only, the shares give about 1,110 (EDM), 1,011 (Eskom), 945 (NamPower), 562 (BPC), 537 (DRC) and 358 GWh (Zimbabwe); the CSV leaves these cells empty.
- **CEC:** imports from the SAPP 116.4 (2015), 302.8 (2016), 340.9 (2017), 82.4 (2018), none in 2019-2020; exports to its DRC customers 484.50 (2024) and 1,419.09 (2025); imports 1,077.95 in 2025 (686.67 in Figure 3-6).
- **Traders, 2025:** Kanona 485.63, GreenCo 278.76 GWh of imports. GreenCo exported 17.97 GWh on the SAPP spot market in 2024.
- **Average import capacity, 2025** (ESR 2025 PDF p.73): EDM 101.31 MW, Eskom 64.91, ZESA 20.94, CEC 67.53, EDM firm off-peak 34.25, Day Ahead Market 19.27 MW.

Mirror data:

| Year | Zambia to Zimbabwe (ZESCO to Zimplats) | Zimbabwe to Zambia (ZPC to ZESCO) | Zimbabwe to Zambia (ZPC to CEC) | Zambia to Tanzania |
|---|---|---|---|---|
| 2019 | 1.1 | | | |
| 2021 | 0 | | | 44.11 |
| 2022 | 354.19 | | | 40.03 |
| 2023 | 317.18 | | | 55.65 |
| 2024 | 369.0 | 117.1 | 305.0 | 64.64 |
| 2025 | 196.7 | 166.3 | 858.9 | 74.21 |

The 2024 Zimbabwe figures agree with ERB's shares: 14% of 2,555 is about 358 (ZERA: 369) and 5% of 2,467 is about 123 (ZERA: 117.1).

### 4.5 Peak (MW), `ZMB_peak.csv`

| Year | MW | Date and time | Definition, source |
|---|---|---|---|
| 2015 | 2,616 | | "peak demand", used to size the 2015 deficit (ERB ESR 2015) |
| 2017 | 2,195 | 18 Jul 2017, 18:58 | ZESCO "Maximum Demand for the Year", "highest demand ever recorded" |
| 2018 | 2,236.98 | June 2018 | ZESCO system maximum demand |
| 2019 | 2,146.11 | 25 Mar 2019, 19:02 | ZESCO |
| 2020 | 1,977 | 23 Dec 2020, 19:29 | ZESCO |
| 2021 | 2,238.0 | 17 Nov 2021, 19:50 | ERB "all-time peak demand" |
| 2022 | 2,374.5 | 14 Jun 2022, 18:30 | ERB "all-time peak demand" |
| 2024 | 2,299 | | ERB "peak national system demand" |
| 2025 | 2,204 | | ERB; ZESCO 2,203.80 |

### 4.6 Tariffs 2025 (ZESCO, ERB-approved, ZMW/kWh before VAT and excise), `ZMB_tariffs.csv`

| Category | 1 Jan - 31 Oct 2025 (emergency tariff) | 1 Nov - 31 Dec 2025 |
|---|---|---|
| R1, first 100 kWh | 0.35 | 0.35 |
| R2, 100-200 kWh | 1.00 | 1.00 |
| R3 | 1.78 (200-300 kWh) | 2.42 (200-400 kWh) |
| R4 | 2.87 (300-400 kWh) | 3.45 (above 400 kWh) |
| R5 | 3.21 (400-500 kWh) | |
| R6 | 6.39 (above 500 kWh) | |
| **Household using 300 kWh/month** | **313 ZMW = 1.04 ZMW/kWh** | **377 ZMW = 1.26 ZMW/kWh** |
| **Industry: MD2 (301-2,000 kVA), energy** | **2.30** (all-energy, no capacity charge) | **2.30** (demand charge abolished) |
| MD1 (16-300 kVA) | 2.25 (31 Jan 2025 table); 2.20 in the Oct 2025 table | 2.20 |
| MD3 (2,001-5,000 kVA) | 2.50 | 2.50 |
| Fixed charges (left out) | distribution customers: MD charge 254 ZMW/kVA/month | none |

- Residential blocks apply to successive slices. The 31 October 2025 decision speaks of maintaining "the cost of the first 200 units per month for Residential customers".
- Dates: the emergency tariff took effect on 1 November 2024 for three months. It was extended on 31 January (to 30 April), 30 April (to 31 July) and 31 July 2025 (to 31 October). The new tariffs took effect on 1 November 2025 and stay in force to 31 October 2026.
- In US dollars: the 300 kWh household paid about 0.040 USD/kWh before taxes in January-October (at 25.8 ZMW/USD) and 0.055 USD/kWh in November-December (at 22.8). MD2: 0.091 USD/kWh at the annual 25.28. With VAT and excise, add about 19%.

## 5. Comparison with the explorer

### 5.1 Generation (explorer = Ember, refreshed 22 December 2026)

| Year | ERB total | Ember total | Ember vs ERB | ERB hydro | Ember hydro | ERB coal | Ember coal | ERB oil | Ember oil | ERB solar | Ember solar | Ember bioenergy |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2015 | 13,429 | 13,510 | +1% | 13,035 | 13,040 | 0 | 0 | 394 | 400 | | 0 | 70 |
| 2016 | 11,686 | 11,771 | +1% | 11,023 | 11,020 | 326 | 330 | 337 | 340 | | 1 | 80 |
| 2017 | 14,459 | 14,562 | +1% | 12,474 | 12,490 | 1,279 | 1,280 | 706 | 710 | | 2 | 80 |
| 2018 | 16,190 | 16,284 | +1% | 13,693 | 13,710 | 2,041 | 2,040 | 456 | 460 | | 4 | 70 |
| 2019 | 15,041 | 14,759 | -2% | 12,332 | 12,330 | 1,887 | 1,670 | 704 | 600 | 118 | 89 | 70 |
| 2020 | 15,498 | 15,249 | -2% | 12,852 | 12,790 | 1,896 | 1,890 | 600 | 320 | 150 | 169 | 80 |
| 2021 | 17,635 | 17,739 | +1% | 16,072 | 16,070 | 1,297 | 1,300 | 119 | 120 | 148 | 169 | 80 |
| 2022 | 19,399 | 19,500 | +1% | 17,089 | 17,090 | 2,165 | 2,160 | 2 | 0 | 143 | 170 | 80 |
| 2023 | 19,373 | 19,513 | +1% | 17,091 | 17,090 | 2,126 | 2,130 | 9 | 10 | 147 | 203 | 80 |
| 2024 | 13,567 | 19,843 | +46% | 10,714 | 17,000 | 2,376 | 2,130 | 347 | 340 | 129 | 293 | 80 |
| 2025 | 14,560 | none | | 11,835 | | 2,282 | | 196 | | 248 | | |

What the differences come from:

- **2015-2023.** Ember clearly uses the ERB plant data. Hydro matches within 0.5% every year (2020: -0.5%). Coal matches except 2019. Ember adds 70-80 GWh of bioenergy a year that ERB does not report (sugar estates' own plants), which explains most of the +1%.
- **2019 and 2020.** Ember's coal (1,670) and oil (600) in 2019 and its oil (320) in 2020 are lower than ERB's Maamba (1,887) and Ndola Energy (699 and 596). No ERB edition I read gives Ember's numbers.
- **Solar.** Ember is above Table 3-6 every year from 2020 (169 against 150 in 2020; 293 against 129 in 2024). Ember probably counts CEC Renewables' plants and rooftop solar, which ERB reports only in its renewable chapter (203.14 GWh in 2024).
- **2024.** Ember's hydro (17,000) is 59% above ERB (10,714). This is the drought year: Kariba's 2024 water allocation was cut to 16 billion m3 from 30 (ZRA). Ember's figure looks like a carry-over of 2023. Ember's coal (2,130) also equals Maamba alone and omits Dangote, which ESR 2025 now counts.
- **Demand.** Ember's demand line (generation plus net imports) is 16,723 GWh for 2024. The ERB figures give 13,567 + 2,467 - 3,057 = 12,976 GWh, and consumption (demand less losses) of 10,436 GWh. The explorer's 2024 demand is about 29% too high.

### 5.2 Capacity (MW, ERB / Ember)

| Year | Hydro | Coal | Oil | Solar | Bioenergy (Ember only) | Total |
|---|---|---|---|---|---|---|
| 2016 | 2,388 / 2,390 | 300 / 330 | 139 / 140 | 0 / 0 | 40 | 2,827 / 2,900 |
| 2019 | 2,399 / 2,400 | 300 / 330 | 194 / 190 | 89 / 90 | 40 | 2,981 / 3,050 |
| 2021 | 2,705 / 2,710 | 330 / 330 | 195 / 190 | 89 / 90 | 40 | 3,318 / 3,360 |
| 2023 | 3,164 / 3,170 | 330 / 330 | 195 / 190 | 123 / 130 | 40 | 3,812 / 3,860 |
| 2024 | 3,164 / 3,170 | 330 / 330 | 209 / 210 | 183 / 190 | 40 | 3,886 / 3,940 |

Ember's capacity is close to ERB. Ember's coal is 30 MW above ERB in 2016-2019, probably Dangote's plant, which ERB lists only from 2020. Ember also has 40 MW of bioenergy that ERB does not list.

### 5.3 Trade (Comtrade, HS 2716, in the explorer)

| Year | Comtrade imports | ZESCO imports (ERB) | Comtrade exports | ZESCO exports (ERB) |
|---|---|---|---|---|
| 2015 | 549.1 (Mozambique 171.8, South Africa 158.8, United Kingdom 218.5) | 785.2 (+ CEC 116.4) | 1,113.6 (DRC 692.6, Namibia 378.9, Botswana 38.2, Zimbabwe 3.9) | 1,175.9 |
| 2016-2019 | 0 | 2,184.9 / 752.9 / 152.2 / 198.2 | 0 | 794.2 / 1,062.9 / 1,250.4 / 975.6 |
| 2020 | 0 | 129.9 | 1,284.6 | 1,339.5 |
| 2021 | 0 | 18 | 21.3 | 2,150 |
| 2022 | 0 | 18 | 0 | 2,923 |
| 2023 | 0.6 | 294 | 504.3 (Zimbabwe 422.1) | 3,661 |

- The zeros in Comtrade are missing reports, not zero trade. Zambia traded every year.
- 2015 and 2020 Comtrade exports are close to ZESCO's totals. 2021 and 2023 are far below.
- The 2015 "United Kingdom" import (218.5 GWh) cannot be a physical flow. It is probably a contract with a UK-registered trader.
- Comtrade's 2023 export to Zimbabwe (422.1) is of the same order as ZERA's 317.2 GWh (ZESCO to Zimplats).

### 5.4 Tariffs

The explorer's `tariffs.json` (labelled 2023, "approximate") gives Zambia 0.045 USD/kWh residential and 0.038 industrial. The official 2025 values are about 0.040 (January-October) and 0.055 USD/kWh (November-December) for a 300 kWh household, and 0.091 USD/kWh for MD2 industry, all before VAT and excise. The industrial value in the explorer is less than half the 2025 rate, which rose with the emergency all-energy tariff of November 2024.

## 6. Open doubts

1. **Printed totals that do not add up.** ESR 2017 prints 15,195 GWh for 2017; its own plant figures add up to 14,461.6, and ESR 2021's to 14,458.6. ESR 2020 prints 15,159 GWh for 2020 (repeated in ESR 2021); the plant tables add up to 15,497.8. I used the sums of the plant tables in the CSV and kept the printed totals in the source text. ESR 2021 also says hydro was 14,210.71 GWh in 2020; its own tables give 12,852.1.
2. **Victoria Falls and KNBE in 2021.** ESR 2021 Table 3-3 and ESR 2022 give Victoria Falls 1,570.62 GWh and KNBE 731.40 GWh in 2021. A 108 MW station cannot produce 1,571 GWh (its maximum is about 946). The two values are probably swapped. The hydro total is not affected.
3. **2024 scope change.** ESR 2025 adds Dangote's captive coal plant (242 GWh) to 2024. ESR 2024 did not count it, and footnote 14 says the earlier figure was 13,318 GWh while ESR 2024 printed 13,324.38. Earlier years do not include Dangote (about 200-240 GWh a year, partly sold to CEC). The 2024-2025 series is therefore about 1.5% wider than 2015-2023.
4. **CEC imports in 2025.** ESR 2025 Figure 3-6 gives 686.67 GWh; the CEC section gives 1,077.95 GWh "from the SAPP". I used 686.67 in the balance sum and kept both in the trade CSV.
5. **2025 consumption.** "National demand less losses" jumps from 10,436 GWh (2024) to 15,471 GWh (2025), mainly "Mining (Transmission)" from 4,589 to 9,713 GWh. Generation plus net imports is only about 15,000 GWh in 2025. The 2025 mining figure may include CEC's sales or imports by mines through traders. Not explained.
6. **ERB 2025 peak and average demand.** ERB gives a 2025 peak of 2,204 MW and an average demand of 2,217.52 MW (with average generation of 1,488.93 MW). An average cannot exceed the peak, so the two use different bases: the peak is probably served load, the average an estimate of unconstrained demand. The same may apply to 2,299 MW in 2024.
7. **Residential bands.** The 2023 multi-year schedule sets R1 to 100 kWh, R2 100-300, R3 300-500 and R4 above 500. The 31 October 2025 decision, ESR 2025 Appendix 20 and ZESCO's page print R2 100-200, R3 200-400 and R4 above 400. I used the October 2025 bands. The same October 2025 table shows "current emergency" rates of 2.46 (R3) and 4.80 (R4) that are not the six-band emergency tariff in force; I used the six-band rates of the October 2024 decision and the January 2025 extension.
8. **MD1 emergency rate.** 2.25 ZMW/kWh in the October 2024 and January 2025 decisions, 2.20 in the "current emergency" column of the October 2025 table.
9. **Taxes in 2025.** The "exclusive of VAT and excise" note is in the 2023 schedule only. The later decisions do not mention taxes.
10. **Peaks.** No peak found for 2016 and 2023. The 2015 figure (2,616 MW) is quoted in a paragraph on the deficit; it may be an estimate of unconstrained demand. ZESCO's 2018 figure has no unit printed.
11. **ZESCO trade 2018.** ESR 2019 gives 1,250.4 GWh; the ESR 2018 text gives 1,225.5 GWh of exports "in the SAPP market". ESR 2020 wrongly quotes 1,250.4 as the 2019 value.

## 7. Sources tried without result

- **Partner GWh for ZESCO trade.** Not in any ESR or ZESCO Integrated Report I read; ZESCO reports give export revenue, not volumes by customer.
- **ZamStats.** The ERB report cites ZamStats "The Monthly" for the exchange rate. I did not find an electricity balance from ZamStats.
- **Ministry of Energy.** No statistical publication found on electricity volumes.
- **ZESCO Integrated Reports 2015, 2016, 2021-2024** for the maximum demand of 2015, 2016, 2021-2024: 2015 and 2016 give none; 2021 and 2022 repeat the 2020 paragraph; 2023 and 2024 give none.
- **Customs and Excise Act and VAT Act texts.** Not retrieved; ZambiaLII search did not give the schedules.
- **ZESCO tariff page** (zesco.co.zm/tariff.php): read online, could not be saved (TLS certificate name mismatch).
- **ERB Statistical Bulletins** (2013-2025): available, not needed.

## Exchange rate and taxes (tariff)


All sources accessed 2026-12-22. Saved copies are under `data-source/raw/ZMB/` in the repo.

## 1. Exchange rate, calendar 2025

**25.28 ZMW per USD**, average of the monthly interbank mid-rates for 2025.

- Source: Energy Regulation Board (ERB), "Energy Sector Report 2025", chapter 1, PDF pp.22-23 (printed pp.1-2): "The monthly interbank Kwacha to US$ mid-exchange rate averaged K25.28/US$ in 2025, compared to K26.17/US$ in 2024". The paragraph credits the Bank of Zambia; its footnote 4 points to ZamStats "The Monthly", January 2026 (Vol. 274).
- URL: https://www.erb.org.zm/wp-content/uploads/files/esr2025.pdf. Saved as `ERB/esr2025.pdf`.

Check against the Bank of Zambia's own data:

- The Bank of Zambia website gives no annual average. Its "historical average exchange rates" file is a daily series of buying and selling rates from January 2006.
- File: "HISTORICAL AVERAGE EXCHANGE RATES SERIES 22 12 26", https://www.boz.zm/sites/default/files/2026-12/AVERAGE_FXRATES_14.xlsx (found through the site's JSON interface, https://www.boz.zm/jsonapi/node/historical_average_exchange_rate). Saved as `BOZ/BOZ_AVERAGE_FXRATES_2026-12-22.xlsx`. The 2025 rows are extracted to `BOZ/boz_usd_daily_2025.csv` (249 trading days, US dollar buy and sell).
- From that series (my computation, not a published figure):
  - mean of the 12 monthly means of the daily mid-rate: **25.28** (the same as the ERB figure);
  - mean of the 249 daily mid-rates: 25.22;
  - 2024, same method: 26.17 (mean of monthly means), the same as the ERB figure.
- Monthly means of the mid-rate, 2025: Jan 27.93, Feb 28.21, Mar 28.69, Apr 28.16, May 26.95, Jun 24.55, Jul 23.39, Aug 23.25, Sep 23.78, Oct 22.85, Nov 22.72, Dec 22.84.
- The bar labels of ERB Figure 2-4 (PDF p.40, printed p.19) do not match these monthly means and look misplaced. I did not use them.

**Tariff periods.** The kwacha moved a lot in 2025. The emergency tariff applied from January to October, when the monthly means average 25.8 ZMW/USD (my computation). The new tariff applied in November and December, at about 22.8. Converting with the annual 25.28 understates the dollar value of the November-December tariffs by about 10% and overstates the January-October ones by about 2%.

## 2. Taxes on electricity in 2025

**The ERB tariffs exclude VAT and excise duty.**

- The note to the approved multi-year tariff schedule says: "The above tariffs are: (a) Exclusive of 3% Government excise duty; (b) Exclusive of 16% Value Added Tax (VAT)".
- Source: ERB, "Board's decision on ZESCO's application to adjust electricity tariffs for retail customers for the period 2023 to 2027", 21 April 2023, tariff schedule, PDF p.6 (printed p.6; scanned image, read from the page). URL: https://www.erb.org.zm/wp-content/uploads/PressStatements/2023-04-21_BOARDS-DECISION-ON-ZESCOS-APPLICATION-TO-ADJUST-ELECTRICITY-TARIFFS-FOR-RETAIL-CUSTOMERS-FOR-THE-PERIOD-2023-TO-2027.pdf. Saved under `ERB_tariffs/`.
- The 2024 emergency tariff decision and the 31 October 2025 decision do not repeat the note. They do not say that the treatment changed. I assume the rates in force in 2025 also exclude both taxes.

**VAT: 16%.**

- Legal basis: Value Added Tax Act, Chapter 331 of the Laws of Zambia. Not retrieved; the rate is the one stated by the ERB tariff note above. The ERB also lists "Value Added Tax (VAT at 16%)" in its 2025 petroleum price build-up (ESR 2025, PDF p.37, printed p.16).
- I found no official statement that residential electricity is zero-rated or exempt. The ERB note applies to all customer categories in the schedule, including residential.

**Excise duty on electricity: 3%.**

- Legal basis: Customs and Excise Act, Chapter 322 of the Laws of Zambia, which sets excise on electrical energy. I did not retrieve the schedule of the Act.
- The rate is the one in the ERB note above. A Lusaka Times report of 23 March 2007 says a parliamentary committee welcomed "the reduction of excise duty on electricity from 5 percent to 3 percent" in that year's Customs and Excise (Amendment) Bill. That is press, not the law.

**Levies.** No other levy on household bills appears in the ERB documents.

## 3. Summary for the explorer

- Rate: 25.28 ZMW/USD (2025 average, ERB, from Bank of Zambia monthly interbank mid-rates).
- Tariffs: as approved by ERB, excluding VAT and excise duty.
- Taxes: VAT 16% and excise duty 3%. Together they add 19% to 19.5% to the bill, depending on whether VAT is charged on the excise (not stated).
