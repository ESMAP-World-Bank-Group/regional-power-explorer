# Pakistan (PAK): official electricity statistics, 2015-2025

**Second check (20 December 2026), corrections to the text below:**

- Page numbers given as "p." are PDF pages.
- The 2022-23 to 2024-25 peaks come from NEPRA's State of Industry Reports, not NTDC.


Lot 3, Regional Power Explorer data review. All sources accessed 2026-12-20. Units: GWh = million kWh, MW = 1,000 kW.

Every number in the CSVs was copied from an official document listed in section 6. Nothing is estimated, interpolated or extrapolated. Three kinds of values are computed, and each is flagged `DERIVED` in its source field:
- calendar-year totals, which are sums of 12 published monthly values;
- a few category sums, for example Gas = indigenous gas + RLNG;
- "total excluding the Iran import", which is a subtraction inside one table.


Files:
- `PAK_generation.csv`
- `PAK_capacity.csv`
- `PAK_trade.csv`
- `PAK_peak.csv`
- `PAK_tariffs.csv` and `PAK_fx_tax.md`, from the tariff sub-task, summarised in section 5.

## 1. What to use, in short

- **Generation by fuel, fiscal years.** Use the FY series (July-June) from NEPRA's State of Industry Report (SIR). It covers 2014-15 to 2024-25 and the whole country, including K-Electric (KE).
- **Generation by fuel, calendar years.** A national CY series (CPPA-G system plus KE) exists only for 2022, 2023 and 2024. It sums the monthly tables in SIR 2022-2025.
  - CY2021 is incomplete: the KE purchase table has no May 2021 column.
  - CY2025 has no KE data for July-December 2025. SIR 2026 is not out yet.
  - A CPPA-G-only CY series exists for 2021-2025.
  - FY and CY values must not be mixed in one series. If the explorer stays calendar-based, official values can fill 2022-2024 only.
- **Trade.** Pakistan reports only imports, all from Iran (Tavanir), into the CPPA-G system (Makran coast and border areas of Balochistan). No exports are reported. Official FY imports are 378-555 GWh a year; CY imports for 2021-2025 are 351-553 GWh. The UN Comtrade figures in the explorer disagree strongly: 1,140 GWh in 2016, 180 in 2017, 713 in 2022. Replace them.
- **Peak.** The only definition consistent across 2014-15 to 2024-25 is NTDC/NGC "recorded maximum demand" (served, including supply to KE), by FY. KE's own recorded peak is a separate series. A CY series (2020-2024) exists only for ISMO's "monthly system peak demand", which is a different and less clear definition (section 4.4).
- **Capacity.** NEPRA publishes capacity by type (hydro, thermal, nuclear, wind, solar, bagasse) at 30 June each year. Thermal is split by fuel only for 30 June 2025 (a chart). NEPRA's 2025 figure is contracted capacity: it drops 4,767 MW because six PPAs were terminated, even though most of those plants still physically exist.
- **Ember 2024-2025 jump.** Ember's +12.8% (151,271 to 170,656 GWh) is almost all solar (+16,051 GWh), which Ember estimates for rooftop and off-grid systems that no Pakistani utility meters. Grid generation in the CPPA-G system rose 2.5% in CY2025. Ember's non-solar fuels match NEPRA's monthly data within about 1-2% (section 3).

## 2. Definitions and coverage

**Systems.**
- **CPPA-G system:** the national grid operated by NTDC, now NGC and ISMO. It serves the ten ex-WAPDA distribution companies and supplies part of KE's needs.
- **KE system:** K-Electric's vertically integrated system in Karachi, with its own plants, IPPs and small power producers (SPPs), plus purchases from CPPA-G.
- National generation = CPPA-G system + KE system, without counting KE's purchases from CPPA-G twice. NEPRA's "Total Electricity Generation of the Country" (SIR Table 7) is built this way.

**What NEPRA's totals include:**
- All utility plants: WAPDA and IPP hydro, GENCOs, IPPs, nuclear, wind, solar and bagasse.
- Captive and small producers (SPPs, CPPs, N-CPPs) **only for the energy they sell to the grid**. Captive generation used on site, such as gas engines in textile mills, is not included anywhere.
- Rooftop solar: only **net-metering exports to the grid**, and only in some years:
  - FY2023-24: 438.46 GWh (CPPA-G) and 77.00 GWh (KE) are inside "Solar".
  - FY2024-25: 139.46 GWh (KE) is included, but 1,430.77 GWh of CPPA-G net-metering exports is reported in a footnote and **left out** of the total (SIR 2025 p.42).
  - Before FY2023-24 net-metering is not identified.
  - Self-consumed rooftop and off-grid solar is never included.
- **Import from Iran** is part of NEPRA's published "total generation". All files here report it separately. The `Total generation excl. Iran import` rows remove it.

**Net or gross.** SIR 2020 and SIR 2021 mark FY2017-18 onwards as "Net Electricity Generation". From SIR 2023 the tables are titled "(Net)". FY2014-15 to FY2016-17 carry no net mark, so they are probably gross (or mixed) and form a slight break in the series.

**Fiscal year.** The year runs 1 July to 30 June: 2024-25 = July 2024 to June 2025. Capacity is "as on 30th June". All NEPRA, NTDC and PSS annual tables are fiscal-year only.

**Monthly tables used for the CY sums:**
- CPPA-G: SIR Table 11 "Monthly Source-wise Actual and Projected Generation". It is the CPPA-G data behind the monthly fuel charges adjustment (FCA). The "Actual" columns were used. Sources are Hydel, Coal (local, imported), HSD, RFO/FO, Gas, RLNG, Nuclear, Import Iran, Mixed, Wind, Bagasse and Solar.
- KE: "K-Electric (Fuel-wise Own Generation and Fuel Costs)" and "K-Electric (Fuel-wise Power Purchases and Fuel Costs)". The CPPA-G line is excluded from the purchases.
- July-December 2025 CPPA-G: NEPRA's monthly FCA decisions (Annex-II, whole GWh). NEPRA's June 2025 FCA decision matches SIR Table 11 for June 2025 to within 0.5 GWh on every line, so the two are the same data.

**Mapping to explorer fuels:**
- Coal = local + imported coal.
- Gas = indigenous gas + RLNG + "Mixed" captive SPPs/CPPs. SIR Table 17 itself puts CPPA-G SPP/CPP generation under gas (its footnote 1).
- Oil & Other Fossil = RFO (furnace oil) + HSD (diesel).
- Bioenergy = bagasse.
- Other Renewables: none reported.

## 3. Key series

### 3.1 Generation by fuel, fiscal years (GWh, whole country incl. KE)

| FY | Coal | Gas | Oil & Other Fossil | Nuclear | Hydro | Wind | Solar | Bioenergy | Wind+Solar+Bio not split | Total excl. Iran | Iran import |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2014-15 | 102.27 | 31,214.94 | 38,402.36 | 5,349.00 | 32,594.00 | . | . | . | 811.15 | 108,473.72 | 443.00 |
| 2015-16 | 148.16 | 37,562.42 | 35,961.75 | 4,216.00 | 34,554.33 | 691.00 | 225.00 | 271.00 | . | 113,629.66 | 463.00 |
| 2016-17 | 1,059.14 | 38,946.52 | 38,812.74 | 6,278.00 | 32,079.29 | 1,387.00 | 635.00 | 928.00 | . | 120,125.69 | 496.00 |
| 2017-18 | 12,224.99 | 50,835.78 | 28,947.36 | 9,050.73 | 28,069.43 | 2,145.07 | 702.17 | 1,059.88 | . | 133,032.91 | 554.74 |
| 2018-19 | 16,725.52 | 58,343.41 | 13,521.83 | 9,135.67 | 33,095.89 | 3,231.64 | 771.44 | 894.43 | . | 135,719.83 | 486.80 |
| 2019-20 | 25,966.25 | 46,950.35 | 7,909.35 | 9,898.02 | 38,698.59 | 2,882.48 | 858.25 | 564.46 | . | 133,727.75 | 513.74 |
| 2020-21 | 28,000.78 | 49,678.48 | 10,998.17 | 11,090.05 | 38,800.54 | 2,899.94 | 911.19 | 710.56 | . | 143,089.71 | 498.37 |
| 2021-22 | 27,060.21 | 47,487.22 | 18,722.70 | 18,293.55 | 35,546.28 | 4,584.17 | 1,021.63 | 826.06 | . | 153,541.82 | 514.36 |
| 2022-23 | 21,320.16 | 41,992.18 | 8,110.13 | 24,054.56 | 36,262.31 | 4,086.05 | 1,390.06 | 845.36 | . | 138,060.38 | 478.62 |
| 2023-24 | 20,542.45 | 43,236.13 | 3,464.96 | 23,154.81 | 39,902.34 | 3,941.07 | 1,731.74 | 726.85 | . | 136,700.42 | 377.58 |
| 2024-25 | 24,891.59 | 40,467.85 | 811.40 | 22,452.08 | 39,972.98 | 3,843.36 | 1,514.91 | 670.37 | . | 134,624.62 | 453.92 |

- **Source edition.** Each year comes from the latest SIR edition that contains it:
  - 2014-15: SIR 2018 Table 7, with thermal by fuel from SIR 2019. NEPRA never split wind, solar and bagasse for this year.
  - 2015-16: SIR 2020.
  - 2016-17: SIR 2021.
  - 2017-18: SIR 2022.
  - 2018-19: SIR 2023.
  - 2019-20: SIR 2024.
  - 2020-21 to 2024-25: SIR 2025.
- **Wind/solar/bagasse split for 2016-17 to 2018-19.** These editions give only the CPPA-G renewable total, so the split comes from SIR 2020 Table 7. Its renewable totals are identical: 2,950.00, 3,907.12 and 4,840.59.
- **Thermal sub-fuels.** `PAK_generation.csv` also has indigenous gas, RLNG, RFO and HSD as separate rows.
- **Fuel sums vs the published thermal total.** The thermal-by-fuel table (Table 17) differs from the Table 7 thermal total by 2.50 GWh in 2017-18, 0.43 in 2022-23 and -0.08 in 2023-24 and 2024-25. The fuel rows are as published in Table 17; the total row is Table 7.
- **Revisions between editions are common:**
  - KE own generation 2018-19: 10,727.68 in SIR 2022, 9,928.92 in SIR 2023.
  - FY2023-24 total: 137,196.07 in SIR 2024, 137,078.00 in SIR 2025.
  - KE solar 2023-24: 382.45 in SIR 2024, 264.38 in SIR 2025.

### 3.2 Generation by fuel, calendar years (GWh)

**National (CPPA-G system + KE), sums of 12 published monthly values (DERIVED):**

| CY | Coal | Gas | Oil & Other Fossil | Nuclear | Hydro | Wind | Solar | Bioenergy | Total excl. Iran |
|---|---|---|---|---|---|---|---|---|---|
| 2022 | 24,101 | 42,970 | 15,967 | 22,227 | 35,130 | 4,642 | 1,099 | 897 | 147,033 |
| 2023 | 23,002 | 44,157 | 4,541 | 22,373 | 38,433 | 4,381 | 1,232 | 798 | 139,015 |
| 2024 | 20,911 | 42,956 | 1,910 | 22,795 | 38,979 | 3,476 | 1,443 | 797 | 133,281 |

The CY2023 total includes 99.35 GWh, and CY2024 14.04 GWh, of "Previous Adjustment in NEO" from the CPPA-G table. No source is stated for it, so it is in the total but in no fuel.

**CPPA-G system only (excludes KE's own plants and KE's IPPs):**

| CY | Coal | Gas | Oil & Other Fossil | Nuclear | Hydro | Wind | Solar | Bioenergy | Total excl. Iran |
|---|---|---|---|---|---|---|---|---|---|
| 2021 | 27,284 | 40,769 | 9,949 | 15,540 | 37,690 | 3,433 | 718 | 702 | 136,085 |
| 2022 | 23,705 | 38,065 | 11,249 | 22,227 | 35,130 | 4,642 | 908 | 897 | 136,823 |
| 2023 | 22,679 | 36,602 | 3,189 | 22,373 | 38,433 | 4,381 | 992 | 798 | 129,545 |
| 2024 | 20,585 | 35,233 | 1,329 | 22,795 | 38,979 | 3,476 | 1,161 | 797 | 124,369 |
| 2025 | 25,127 | 32,199 | 712 | 23,637 | 39,964 | 3,988 | 1,205 | 653 | 127,486 |

- **Precision.** January-June 2021 comes from SIR 2021, which prints whole GWh. July-December 2025 comes from the FCA decisions, also in whole GWh.
- **November 2025.** The FCA annex is an unreadable scan, so this month uses the hearing table in the same decision, printed in bkWh to 2 decimals. Its precision is about ±5 GWh per fuel.
- **Monthly rows.** `PAK_generation.csv` has all monthly rows (July 2020 to December 2025), split by system: CPPA-G, KE own plants and KE purchases.

**Reconciliation, FY sums of the monthly tables vs Table 7:**

| FY | Monthly tables (excl. Iran) | Table 7 (excl. Iran) | Difference |
|---|---|---|---|
| 2020-21 | 142,764 | 143,090 | -326 (KE purchases without May 2021) |
| 2021-22 | 153,446 | 153,542 | -96 |
| 2022-23 | 138,413 | 138,060 | +353 |
| 2023-24 | 136,018 | 136,700 | -682 |
| 2024-25 | 134,352 | 134,625 | -273 |

The 2023-24 and 2024-25 gaps match captive SPP/CPP sales and the CPPA-G net-metering exports. Table 7 includes them; the monthly source-wise table does not.

### 3.3 Imports (Iran) and exports

| Period | Imports from Iran (GWh) | Comtrade (explorer today) |
|---|---|---|
| FY2014-15 | 443.00 | |
| FY2015-16 | 463.00 | |
| FY2016-17 | 496.00 | 2016: 1,139.6 |
| FY2017-18 | 554.74 | 2017: 180.4 |
| FY2018-19 | 486.80 | 2018: 432.2 |
| FY2019-20 | 513.74 | 2019: 441.9 |
| FY2020-21 | 498.37 | 2020: 538.3 |
| FY2021-22 | 514.36 | |
| FY2022-23 | 478.62 | |
| FY2023-24 | 377.58 | |
| FY2024-25 | 453.92 | |
| CY2021 | 491.17 | 615.2 |
| CY2022 | 552.70 | 713.1 |
| CY2023 | 351.27 | 184.6 |
| CY2024 | 453.59 | |
| CY2025 | 406.15 | |

- **Supply route.** All imports are bought by CPPA-G from Tavanir under the 2002 contract (about 104 MW). They supply Gwadar, Makran and other border areas of Balochistan (QESCO service area); none goes to KE.
- **CY2025.** July-December uses NEPRA's 3-decimal figures, for example "CPPA-G has purchased energy of 35.999 GWh from Tavanir Iran" in July 2025.
- **Exports.** No NEPRA or NTDC table has an export line, so exports are left empty rather than set to 0. The explorer can treat them as nil, with that note.
- **Other partners.** CASA-1000 with Tajikistan and the Kyrgyz Republic was not operating in 2015-2025, and there is no recorded trade with India, Afghanistan or China.

### 3.4 Installed capacity, as on 30 June (MW)

| 30 June | Hydro | Thermal fossil (not split) | Nuclear | Wind | Solar | Bagasse | RE not split | Total |
|---|---|---|---|---|---|---|---|---|
| 2015 | 7,116 | 16,619 | 787 | . | . | . | 439 | 24,961 |
| 2016 | 7,116 | 16,701 | 752 | 306 | 400 | 146 | . | 25,421 |
| 2017 | 7,116 | 18,989 | 1,142 | 785 | 400 | 280 | . | 28,712 |
| 2018 | 8,713 | 24,020 | 1,467 | 1,048 | 430 | 301 | . | 35,979 |
| 2019 | 9,761 | 25,670 | 1,467 | 1,248 | 480 | 369 | . | 38,995 |
| 2020 | 9,861 | 25,244 | 1,467 | 1,248 | 530 | 369 | . | 38,719 |
| 2021 | 9,915 | 25,098 | 2,612 | 1,248 | 530 | 369 | . | 39,772 |
| 2022 | 10,635 | 26,683 | 3,620 | 1,838 | 630 | 369 | . | 43,775 |
| 2023 | 10,635 | 28,766 | 3,620 | 1,838 | 630 | 249 | . | 45,738 |
| 2024 | 10,635 | 28,766 | 3,620 | 1,838 | 780 | 249 | . | 45,888 |
| 2025 | 11,500 | 23,134 | 3,620 | 1,838 | 780 | 249 | . | 41,121 |

- **Notes on the table.** Solar = CPPA-G solar + KE solar. Each year comes from the latest SIR edition that contains it (2015: SIR 2018).
- **Thermal by fuel, 30 June 2025 only** (SIR 2025 p.45 chart): RLNG 9,182; imported coal 4,672; RFO 3,766; local coal 2,640; gas 2,506; "Mix" 340. These sum to 23,106, 28 MW below Table 4's 23,134.
- **Contracted, not physical, capacity.** NEPRA counts capacity under contract to CPPA-G or KE:
  - The 2025 fall reflects the expiry of Old Guddu (1,015 MW) and the termination of six IPP PPAs (2,829 MW: Lalpir, Pakgen, HUBCO, Atlas, Rousch, Saba).
  - KAPCO's 1,600 MW PPA expired in October 2022, but the plant stayed in the table until 2024. It shows 498 MW in 2025 after 550 MW was reinstated.
  - Two KE units (BQPS-1, 420 MW) expired.
- **KE solar revisions.** SIR 2024 gave 302 MW (2023) and 433 MW (2024); SIR 2025 revised both to 100 MW.

### 3.5 Peak load (MW)

| FY | NTDC/NGC recorded max demand, incl. supply to KE | NTDC computed peak (served + load shed), incl. KE export | KE recorded max demand |
|---|---|---|---|
| 2014-15 | 16,233 | 21,701 | 3,056 |
| 2015-16 | 17,261 | 23,199 | 3,195 |
| 2016-17 | 19,020 | 25,717 | 3,270 |
| 2017-18 | 20,795 | 26,741 | 3,257 |
| 2018-19 | 21,736 | 26,267 | 3,530 |
| 2019-20 | 22,696 | 26,252 | 3,604 |
| 2020-21 | 23,792 | 28,253 | 3,604 |
| 2021-22 | 24,564 | 31,271 | 3,670 |
| 2022-23 | 23,679 | . | 3,654 |
| 2023-24 | 24,485 | . | 3,568 |
| 2024-25 | 23,848 | . | 3,707 |

- **Sources by period:**
  - 2014-15 to 2021-22: NTDC Power System Statistics (PSS) 47th edition, Table 1.9 and Table C. KE 2014-15 and 2015-16 come from the PSS 45th edition.
  - 2022-23 to 2024-25: SIR 2023 and SIR 2025.
- **Overlap.** SIR 2023 gives 24,564 for 2021-22, identical to PSS, so it uses the same definition.
- **Coverage.** The NTDC series covers the national grid including what it supplies to KE. It does not include KE's own generation, so it is not a national coincident peak. No official national coincident peak is published.
- **Dated value.** SIR 2025 (pdf p.22) and the June 2025 FCA decision give a served peak of 24,699 MW at 24:00 on 20 June 2025. That is 851 MW above the 23,848 in the SIR 2025 power-balance table.
- **Calendar years.** ISMO "Monthly System Peak Demand", maximum of the 12 months:
  - 2020: 26,781 (August)
  - 2021: 28,650 (July)
  - 2022: 30,231 (June)
  - 2023: 29,441 (August)
  - 2024: 28,306 (July)

  These are the "absolute maximum" of each month and look like computed demand. June 2022 equals the 30,231 that SIR 2022 calls demand during system peak, against a generation capability of 27,748. See section 8.

## 4. Ember comparison

### 4.1 Totals by calendar year (GWh)

| CY | Ember total | NEPRA total | Difference | Ember solar | NEPRA solar | Ember excl. solar | NEPRA excl. solar | Difference excl. solar |
|---|---|---|---|---|---|---|---|---|
| 2021 | 148,247 | 136,085 (CPPA-G only) | +8.9% | 5,717 | 718 | 142,530 | 135,368 | +5.3% (KE missing) |
| 2022 | 152,025 | 147,033 | +3.4% | 7,735 | 1,099 | 144,290 | 145,934 | -1.1% |
| 2023 | 148,179 | 139,015 | +6.6% | 11,482 | 1,232 | 136,697 | 137,783 | -0.8% |
| 2024 | 151,271 | 133,281 | +13.5% | 20,171 | 1,443 | 131,100 | 131,838 | -0.6% |
| 2025 | 170,656 | 127,486 (CPPA-G only) | +33.9% | 36,222 | 1,205 | 134,434 | 126,280 | +6.5% (KE missing, about 8-9 TWh a year in 2022-2024) |

### 4.2 By fuel

Differences over 5% are listed below. NEPRA's CY figures are the CPPA-G + KE monthly sums.

- **Solar:**
  - Ember: 7.7 TWh (2022), 11.5 TWh (2023), 20.2 TWh (2024), 36.2 TWh (2025).
  - NEPRA: 1.1-1.4 TWh, metered grid-connected plants plus some net-metering exports.
  - The gap is Ember's estimate of distributed (rooftop, commercial and off-grid) solar, based on panel imports. No official Pakistani statistic measures it. For scale, NEPRA reports net-metering exports to the CPPA-G grid of 1,430.77 GWh in FY2024-25 (SIR 2025 p.42).
- **Oil:** Ember is +71% in 2024 (3,270 vs 1,910 GWh), +12.8% in 2023 and -16.9% in 2022. Ember may count some captive or KE oil differently. The official RFO+HSD totals are small after 2023, so the gap is small in absolute terms.
- **Wind:** Ember is 6-10% lower than NEPRA in 2022-2024, for example 3,145 vs 3,476 GWh in 2024.
- **Bioenergy:** Ember is 6-11% lower than NEPRA.
- **Gas:** Ember is +5.4% in 2022. Gas is within 2% in 2023-2024.
- **Coal, nuclear and hydro:** within 1.2-3.4% every year.

### 4.3 The 2025 jump

- **Ember's total rises 19,385 GWh from 2024 to 2025.** The change by fuel is solar +16,051, coal +4,546, gas -2,921, hydro +1,099, nuclear +834, wind +598, oil -673 and bioenergy -149.
- **NEPRA's CPPA-G monthly data show nearly the same changes for every non-solar fuel:** coal +4,542, gas -3,034, hydro +985, nuclear +842, wind +512 and oil -616.
- **So Ember follows the official monthly grid data for conventional fuels and adds its own solar estimate.** The 12.8% rise is almost all estimated distributed solar. Grid generation in the CPPA-G system grew 2.5% (124,369 to 127,486 GWh).
- **The fiscal-year data agree.** NEPRA's FY total fell from 137,078 (2023-24) to 135,079 (2024-25), and NEPRA attributes this to self-generation and rooftop solar (SIR 2025 p.42).

### 4.4 2015-2019

For these years only FY data exist. They cannot be compared exactly with Ember's calendar years. FY totals excluding Iran are 108,474 (2014-15), 113,630, 120,126, 133,033, 135,720 and 133,728 (2019-20). Ember's CY totals are 112,790 (2015), 122,900, 130,360, 129,020 and 134,931 (2019). The two move in the same range. Ember splits oil and gas differently from NEPRA in 2015-2016: Ember oil 35,360 vs NEPRA FY RFO+HSD of about 36,000-38,400. They are broadly consistent.

## 5. Tariffs, exchange rate, sales tax

Full detail is in `PAK_tariffs.csv` (102 rows) and `PAK_fx_tax.md`, both from the tariff sub-task. In summary:
- **Tariff periods.** The uniform NEPRA-determined, GoP-applicable tariff for the ex-WAPDA DISCOs changed twice in 2025:
  - 1 January to 31 March: SRO 1039(I)/2024.
  - 1 July to 31 December: SROs 1157-1167(I)/2025, for example IESCO SRO 1158(I)/2025.
- **Taxes.** All rates exclude GST, electricity duty, the PTV fee, FCA, quarterly adjustments and surcharges.
- **Residential, recommended:** unprotected, 201-300 kWh/month: 33.10 PKR/kWh (July-December 2025). The other periods are 34.26 (January-March) and 32.55 (April-June).
- **Industrial, recommended:** B2(a), 25-500 kW: 30.73 PKR/kWh plus 1,250 PKR/kW/month (July-December 2025); 31.88 in January-March. Time-of-use B2/B3 rates are in the CSV.
- **Exchange rate (SBP):**
  - FY2024-25 average: 279.35 PKR/USD, published (Monthly Statistical Bulletin, December 2025, Table 4.2).
  - CY2025 average: 281.18, computed as the mean of SBP's 12 monthly averages, the same method SBP uses for its annual figures.
- **Sales tax:** 18% GST under section 3(1) of the Sales Tax Act 1990, charged on the whole bill. Further and extra taxes apply to unregistered users.

## 6. Sources

### 6.1 NEPRA State of Industry Reports

URL pattern: `https://www.nepra.org.pk/publications/State%20of%20Industry%20Reports/State%20of%20Industry%20Report%20YYYY.pdf`. All were downloaded directly, without blocking. Printed page numbers are given where readable; otherwise PDF pages.

| Edition (FY covered) | Used for | Tables and pages |
|---|---|---|
| SIR 2025 (FY2024-25) | FY generation 2020-21 to 2024-25 | Table 7, p.136 (pdf 148); Table 17, p.152 (pdf 164) |
| | Section 3.4 table with net-metering | p.42 (pdf 54) |
| | Monthly CPPA-G generation | Table 11, p.143 (pdf 155) |
| | Monthly KE generation | Tables 33-34, pp.174-175 (pdf 186-187) |
| | Capacity | Table 4, p.132 (pdf 144) |
| | Thermal capacity by fuel | Chart, p.45 (pdf 57) |
| | Peak | Table 55, p.193 (pdf 205); Table 57, p.194 (pdf 206); section 4.5, p.54 (pdf 66); KE section 4.15, p.64 (pdf 76); narrative pdf p.22 |
| SIR 2024 (FY2023-24) | FY generation 2019-20 | Table 7, pdf 143; Table 17, pdf 162 |
| | Monthly 2023-24 | Table 11, pdf 150-152; KE fuel-wise tables, pdf 186-187 |
| | Capacity 2020 | Table 4, pdf 138 |
| | ISMO monthly peak, January-June 2020 | pdf 208 |
| | Recorded peak 2024 (25,516) | p.204 |
| SIR 2023 (FY2022-23) | FY generation 2018-19 | Table 7, p.121; Table 17, p.140 |
| | Monthly 2022-23 | Table 11, pp.129-130; KE tables, pp.161-162 |
| | Capacity 2019 | Table 4, p.116 |
| | Recorded peak 2022-23 | p.175 |
| SIR 2022 (FY2021-22) | FY generation 2017-18 | Table 7, p.121; Table 17, pp.127-128 (pdf 138-139) |
| | Monthly 2021-22 | Table 11, pp.129-130; KE tables, pp.159-160 |
| | Capacity 2018 | Table 4, p.117 |
| SIR 2021 (FY2020-21) | FY generation 2016-17 | Table 7, p.113; Table 17, p.132 |
| | Monthly 2020-21 | Source-wise table, pp.121-122; KE tables, pp.152-153 |
| | Capacity 2017 | Table 4, p.107 |
| SIR 2020 (FY2019-20) | FY generation 2015-16 | Table 7, p.89 (pdf 98); Table 15, p.108 (pdf 117) |
| | Wind/solar/bagasse split for 2016-17 to 2018-19 | Table 7, p.89 (pdf 98) |
| | Capacity 2016 | Table 4, p.84 (pdf 93) |
| SIR 2019 (FY2018-19) | Thermal by fuel 2014-15 | p.128 (pdf 145) |
| SIR 2018 (FY2017-18) | FY generation 2014-15 | Table 7, p.109 (pdf 118) |
| | Capacity 2015 | Table 4, pdf 112 |
| SIR 2017 | Cross-check only (same 2015 capacity) | |

### 6.2 NTDC Power System Statistics

The NTDC website (ntdc.gov.pk) now redirects to the National Grid Company site, and the PSS files are no longer served. Internet Archive copies were used:
- **47th Edition, "Updated Version" (May 2023), data to 30 June 2022.** Table 1.9 Maximum Demand & Load Factor (NTDC), p.34 (pdf 44). Table C, p.9 (pdf 19). Table B and Tables 1.4 and 1.6 were used as cross-checks only.
  - https://web.archive.org/web/20240412022520/https://ntdc.gov.pk/ntdc/public/uploads/services/planning/power%20system%20statistics/Updated%20Version%20of%20Power%20System%20Statistics-May%202023.pdf
- **45th Edition.** Table C, p.10 of 80 (pdf 21), KE recorded maximum demand 2014-15 and 2015-16.
  - https://web.archive.org/web/20210609213447/http://ntdc.gov.pk/ntdc/public/uploads/services/planning/power%20system%20statistics/Power%20System%20Statistics%2045th%20Edition.pdf
- **48th and 49th editions (FY2022-23, FY2023-24).** These exist, but the Internet Archive holds only 403 error captures, and the live URLs redirect. Not obtained.
- **ISMO.** ISMO now hosts planning documents through a token-protected web API, which I did not use.

### 6.3 NEPRA monthly fuel charges adjustment decisions (ex-WAPDA DISCOs)

Used for July-December 2025 CPPA-G generation by source, and for Iran purchases. June 2025 is a cross-check only.

| Month | URL | Page |
|---|---|---|
| June 2025 | https://www.nepra.org.pk/tariff/Tariff/Ex-WAPDA%20DISCOS/2025/TRF-100%20XWDISCOS%20FCA%20JUN%202025%2007-08-2025%2012350-66.pdf | Annex-II, p.14 |
| July 2025 | https://nepra.org.pk/tariff/Tariff/Ex-WAPDA%20DISCOS/2025/TRF-100%20XWDSICSOs%20FCA%20July-2025%2009-09-2025%2014230-47.pdf | p.16 |
| August 2025 | https://www.nepra.org.pk/tariff/Tariff/Ex-WAPDA%20DISCOS/2025/TRF-100%20MFPA%20FCA%20MONTH%20OF%20AUGUST%202025%20EX-WAPDA%20DISCOS%2014-10-2025%2016389-16406.PDF | p.14 |
| September 2025 | https://www.nepra.org.pk/tariff/Tariff/Ex-WAPDA%20DISCOS/2025/TRF-100%20XWDISCOS%20MFPA%20Sepetember-2025%2007-11-2025%2019301-18.PDF | p.13 |
| October 2025 | https://nepra.org.pk/tariff/Tariff/Ex-WAPDA%20DISCOS/2025/TRF-100%20MFPA%20FCA%20FOR%20OCT-2025%2009-12-2025%2020862-79.pdf | p.15 |
| November 2025 | https://nepra.org.pk/tariff/Tariff/Ex-WAPDA%20DISCOS/2026/TRF-100%20MFPA%20CHARGES%20ADJ%20FOR%20MONTH%20OF%20NOV%202025%20FOR%20EX-WAPDA%20DISCOs%2007-01-2026%20400-17.PDF | para 7 table, p.3; Iran in para 19, p.6 |
| December 2025 | https://www.nepra.org.pk/tariff/Tariff/Ex-WAPDA%20DISCOS/2026/TRF-100%20MFPA%20XWDISCOS%20FCA%20DEC-2025%2006-02-2026%202698-15.pdf | p.13 |

### 6.4 Tariff, exchange-rate and tax sources

These are listed with URLs and pages in `PAK_fx_tax.md` and in the source column of `PAK_tariffs.csv`.

### 6.5 Saved documents and documents not used

All documents relied on are saved in `data-source\raw\PAK\` under their original file names. Some documents were downloaded but not used:
- SIR 2015 and SIR 2016;
- the PSS 47th "Final Version", identical to the updated version for Table 1.9;
- Power Division Year Books 2022-23 and 2023-24, which have no national statistics tables.


## 7. Checks run

- **FY identity.** For every FY, Table 7 adds up: hydro + thermal + nuclear + Iran + CPPA-G renewables + KE solar = published total. The largest difference is 0.01 GWh.
- **Thermal fuels.** The thermal-by-fuel rows add to the Table 7 thermal total, except for the small gaps listed under 3.1.
- **Text check.** Every FY and capacity number was found in the text extracted from its edition. The SIR 2025 statistical annex is a scanned print with OCR, so its pages were also read as images, and the monthly SIR 2025 tables were typed from the images.
- **Monthly rows.** The monthly source rows add up to the printed monthly totals:
  - SIR 2022 to SIR 2025: within 0.25 GWh, except 0.17 GWh in March 2022 as printed.
  - SIR 2021 (whole GWh): within 3 GWh.
  - The FCA months: within 3 GWh.
- **Typo.** SIR 2022 prints the October 2021 CPPA-G total as "11.296.23"; it was read as 11,296.23, which matches the sum of the sources.
- **KE FY totals.** The 2024-25 KE monthly tables add up to their printed FY totals.
- **FCA and SIR agree.** The June 2025 FCA decision and SIR 2025 Table 11 for June 2025 agree to within 0.5 GWh on every source.

## 8. Open doubts

- **CY2025 national.** The value is missing because KE's July-December 2025 generation is not yet published. NEPRA's monthly FCA decisions have covered KE under the uniform FCA since 2023 and no longer show KE's fuel mix. SIR 2026, expected around January 2027, will close the gap.
- **CY2021 national.** The value is missing because the KE purchase table in SIR 2021 has no May 2021 column. KE's plant-wise monthly table (SIR 2021 Table 13) may fill it, but it was not checked.
- **Net-metering is treated inconsistently** (section 2). FY2023-24 solar includes 515 GWh of net-metering exports; FY2024-25 includes 139 GWh (KE) and leaves out 1,431 GWh (CPPA-G). The monthly CPPA-G tables exclude net-metering in every year.
- **Gross vs net break.** FY2014-15 to 2016-17 are probably gross; later years are net.
- **Capacity:**
  - The thermal fuel split exists only for 2025.
  - NEPRA figures are contracted capacity, so the explorer's capacity for 2025 will drop 4,767 MW without any physical retirement of most of those plants.
  - Older SIR editions show different KE solar and thermal figures from later ones.
- **Peak:**
  - SIR 2024 gives 25,516 MW for 2023-24 recorded demand; SIR 2025 gives 24,485 (used).
  - The SIR 2025 narrative gives 24,699 MW on 20 June 2025 against 23,848 in its own table.
  - ISMO monthly peaks for FY2023-24 were revised by up to 1 GW between SIR 2024 and SIR 2025 (July 2023: 29,890 to 28,843).
  - SIR 2025 Table 56 shows 28,837 MW at 00:00 on 22 July 2024, while Table 57 shows 28,306 for July 2024.
  - Computed (load-shed-inclusive) peaks are available only to 2021-22.
  - Recommendation: use the recorded NTDC FY series, label it "national grid incl. supply to KE", and show KE separately.
- **November 2025 precision.** CPPA-G generation for November 2025 is known only to ±5 GWh per fuel. Hydro (3,150 GWh) is above October's 2,705; that is as printed, with a mix of 39.2% stated alongside.
- **Captive generation.** Generation used on site, which is large in Pakistan's textile and fertiliser industries, and self-consumed rooftop solar are not in any official series. Ember's solar includes an estimate of the latter.
