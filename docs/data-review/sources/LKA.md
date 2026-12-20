# Sri Lanka (LKA): official electricity statistics, 2015-2025

**Second check (20 December 2026), corrections to the text below:**

- Generation counts rooftop solar from 2018 only; capacity includes rooftop solar in every year.


Lot 3, Regional Power Explorer data review. All sources accessed 2026-12-20. Units: GWh = million kWh; MW.

**Year basis.** Every series is a calendar year (CY). CEB publishes by calendar year, so no conversion is needed.

**No trade.** Sri Lanka has no interconnection, so demand = generation.

- that each value appears in the text layer of the page it cites: 493 values;
- that components add up to the published totals.

Some values come from scanned pages with no text layer, and the script cannot check them against the page:
- CEB Statistical Digest 2016, p.3 (all of 2015);
- CEB Statistical Digest 2023, pp.2-3 (2022);
- CEB Sales and Generation Data Book 2015, pp.70 and 79.

These 60 values were read from page images and checked by sums only. They are marked `[VISUAL]` in the CSVs. Where possible they were also cross-checked against another edition: 2022 against Statistical Digest 2022, 2015 against Statistical Digest 2015 and the Historical Data Book.

Nothing is estimated, interpolated or extrapolated. Explorer fuels are sums of rows printed in the same table. Each `source` cell lists the rows that were added.

## 1. Key series

### 1a. Generation, gross (recommended for 2015-2024): `LKA_generation.csv`

Source: CEB Sales and Generation Data Book, table "Gross Generation" (from 2018; "Monthly Electricity Generation by Source & Sectors" in 2015-2017), row TOTAL. Each year comes from that year's edition.
- CEB plants are reported gross, before station use.
- Private plants (IPPs, mini hydro, other renewables, rooftop) are reported as energy purchased by CEB.
- This is CEB's own definition of gross generation. It matches the Historical Data Book 1969-2020 (Table 4) and the explorer's convention in lots 1 and 2.

| Year | Coal | Oil & Other Fossil | Hydro | Wind | Solar | Bioenergy | Total |
|---|---|---|---|---|---|---|---|
| 2015 | 4,457.2 | 2,310.3 | 5,988.7 | 343.2 | 1.9 | 57.3 | 13,158.6 |
| 2016 | 5,066.9 | 4,523.9 | 4,237.6 | 344.9 | 4.3 | 72.0 | 14,249.5 |
| 2017 | 5,120.6 | 5,112.8 | 4,020.7 | 366.8 | 85.2 | 67.0 | 14,773.1 |
| 2018 | 5,299.3 | 3,685.7 | 6,400.7 | 326.3 | 186.3 | 87.1 | 15,985.5 |
| 2019 | 5,916.9 | 5,076.7 | 4,811.8 | 348.2 | 284.8 | 117.5 | 16,555.9 |
| 2020 | 6,364.9 | 4,232.0 | 4,976.4 | 332.1 | 387.0 | 99.8 | 16,392.3 |
| 2021 | 6,110.9 | 2,679.2 | 7,226.6 | 653.3 | 545.5 | 162.9 | 17,378.5 |
| 2022 | 5,729.7 | 2,511.9 | 6,759.5 | 737.8 | 719.9 | 117.2 | 16,576.0 |
| 2023 | 5,150.8 | 3,200.6 | 5,970.3 | 824.2 | 859.4 | 166.7 | 16,172.0 |
| 2024 | 6,058.8 | 2,395.4 | 6,918.7 | 797.0 | 1,123.1 | 167.1 | 17,460.1 |

Mapping, using the printed columns:
- **Coal** = CEB coal (Lakvijaya).
- **Oil & Other Fossil** = CEB thermal oil + CEB small islands (diesel; a separate column only in 2018-2020) + IPP thermal oil.
- **Hydro** = CEB major hydro + private mini hydro.
- **Wind** = CEB wind (Hambantota 3 MW until 2018, Mannar from 2020) + private wind.
- **Solar** = private grid-connected solar + rooftop solar bought by CEB. In 2018 rooftop has two columns, retail 48.193 and bulk 39.906.
- **Bioenergy** = dendro + biomass + municipal solid waste. The municipal waste plant (Kerawalapitiya, 10 MW) runs from December 2020: 2.1 GWh in 2020, about 70 GWh a year after.
- There is no nuclear or gas.

All published components are in `LKA_generation_components.csv`, with definition `gross`.

**2025 gross is not yet published.** The Sales and Generation Data Book 2025 was not on the CEB site on 2026-12-20; the latest is the 2024 edition, published November 2025.

### 1b. Generation, net (the only official 2025 figure): `LKA_generation_net.csv`

Source: CEB Statistical Digest, "Generation Statistics", table "Net Generation (GWh)". For each year I used the latest edition that contains it: year Y comes from the Y+1 edition, and 2024 and 2025 come from the 2025 edition.
- Statistical Digest 2023 states: "All generation figures indicated above refer to net generation".
- CEB plants are net of station use. IPP and rooftop rows are purchases, so they equal the gross table.
- Values are printed in whole GWh.

| Year | Coal | Oil & Other Fossil | Hydro | Wind | Solar | Solar + Bioenergy (not split) | Bioenergy | Total |
|---|---|---|---|---|---|---|---|---|
| 2015 | 4,443 | 2,275 | 5,969 | 343 | . | 59 | . | 13,090 |
| 2016 | 5,047 | 4,461 | 4,220 | 345 | . | 76 | . | 14,148 |
| 2017 | 5,103 | 5,045 | 4,004 | 367 | . | 152 | . | 14,671 |
| 2018 | 4,764 | 3,628 | 6,381 | 326 | 88 | 185 | . | 15,374 |
| 2019 | 5,361 | 5,016 | 4,795 | 348 | 182 | 220 | . | 15,922 |
| 2020 | 5,754 | 4,182 | 4,958 | 332 | 387 | . | 100 | 15,714 |
| 2021 | 5,519 | 2,634 | 7,208 | 645 | 545 | . | 163 | 16,716 |
| 2022 | 5,174 | 2,468 | 6,741 | 723 | 720 | . | 117 | 15,942 |
| 2023 | 4,646 | 3,135 | 5,951 | 818 | 859 | . | 167 | 15,576 |
| 2024 | 5,482 | 2,339 | 6,899 | 792 | 1,124 | . | 167 | 16,802 |
| 2025 | 4,870 | 2,216 | 7,731 | 774 | 2,017 | . | 203 | 17,812 |

- **2015-2019:** the Digest prints one row "ORE (Other)" for grid-connected solar, dendro and biomass together. The 2018-2019 "Solar" column is rooftop only.
  - The same purchases are split in the gross tables (1a), because IPP rows are identical in both tables. For example, 2019: solar 102.615 + dendro 94.970 + biomass 22.560 = 220.145, against the Digest's 220.
- **Main gross-to-net gap:** station use at the coal plant, which is about 9% of its output (6,058.8 gross against 5,482 net in 2024).

**Recommendation for the explorer.** Two options; do not mix bases within one series.
- **Gross 2015-2024 (1a), with 2025 left empty** until the 2025 Data Book appears. This is consistent with Ember and with lots 1 and 2.
- **Net 2015-2025 (1b) for every year.** This is complete, but solar and bioenergy are not split for 2015-2019.

**Demand.** With no trade, demand = generation on the chosen basis.

### 1c. Installed capacity (MW, end of year): `LKA_capacity.csv`

Source: CEB Statistical Digest, "Generation Statistics", "Installed Capacity (MW)", latest edition containing the year. Restated values were used where the Digest marks them: 2017 in SD2018, 2023 in SD2024, 2024 in SD2025.

| Year | Coal | Oil & Other Fossil | Hydro | Wind | Solar (grid) | Bioenergy | Solar + Bio (not split) | Total (no rooftop) | Rooftop solar (CEB network) |
|---|---|---|---|---|---|---|---|---|---|
| 2015 | 900 | 1,115 | 1,684 | 127 | . | . | 21 | 3,847 | 21.5 |
| 2016 | 900 | 1,215 | 1,726 | 131 | 21.4 | 24.1 | . | 4,018 | 32.9 |
| 2017 | 900 | 1,206 | 1,745 | 131 | 51.4 | 26.1 | . | 4,060 | 70.4 |
| 2018 | 900 | 1,137 | 1,793 | 128 | 51.4 | 37.1 | . | 4,046 | 124.4 |
| 2019 | 900 | 1,282 | 1,809 | 128 | 57.4 | 40.1 | . | 4,217 | 217.3 |
| 2020 | 900 | 1,268 | 1,793 | 179 | 75 | 50 | . | 4,265 | 275 |
| 2021 | 900 | 1,087 | 1,797 | 252 | 100 | 50 | . | 4,186 | 415 |
| 2022 | 900 | 924 | 1,827 | 252 | 130 | 50 | . | 4,084 | 535 |
| 2023 | 900 | 1,188 | 1,841 | 267 | 139 | 54 | . | 4,390 | 652 |
| 2024 | 900 | 1,283 | 1,965 | 267 | 173 | 63 | . | 4,651 | 1,141 |
| 2025 | 900 | 1,309 | 1,967 | 267 | 307 | 64 | . | 4,814 | 1,935 |

- **Oil & Other Fossil** = CEB thermal oil + IPP thermal oil.
  - Statistical Digest 2018 notes that the 27 MW Northern Power plant was unavailable from 18 January 2015 because of a court order. Its restated 2017 IPP oil is 602 MW, against 629 MW in SD2017.
- **Bioenergy from 2020** = the Digest's row "NCRE (Other)" (dendro, biomass, municipal waste).
- **Solar and bioenergy 2016-2019** come from the Sales and Generation Data Book of each year: totals of the private plant list, which add up to the Digest's "ORE (Other)" (e.g. 2019: 57.360 + 27.010 + 13.080 = 97.45, against 97). 2015 stays not split (21 MW).
- **Rooftop solar** is not in CEB's installed-capacity total. SD2020 note: "Rooftop Solar not included in installed capacity".
  - Values come from the Digest's summary page and cover the CEB network only. SD2024 and SD2025 say "CEB Rooftop Solar PV".
  - 2015 is net-metering capacity only (21,548 kW).
  - 2017-2019 and 2025 are marked "(a)" in the source (estimated or provisional).
- **Explorer solar** = grid solar + rooftop. In 2025 that is 307 + 1,935 = 2,242 MW.

### 1d. Annual peak: `LKA_peak.csv`

CEB "Night Maximum Demand" (MW). The night peak is the annual system maximum; day maximum demand is lower every year. Each value comes from the latest Statistical Digest containing the year.

| Year | MW | Date |
|---|---|---|
| 2015 | 2,283.4 | Tue 22 Sep 2015 |
| 2016 | 2,452.9 | Mon 25 Apr 2016 |
| 2017 | 2,523.2 | Wed 17 May 2017 |
| 2018 | 2,616.1 | Tue 1 May 2018 |
| 2019 | 2,668.7 | 28 May 2019 |
| 2020 | 2,717.5 | 11 Mar 2020 |
| 2021 | 2,801.6 | 6 Apr 2021 |
| 2022 | 2,708.1 | 31 Jan 2022 |
| 2023 | 2,414.8 | 29 Mar 2023 |
| 2024 | 2,673.0 | 26 Sep 2024 |
| 2025 | **2,895.9** | 30 Oct 2025 |

- **No time of day is published.** The Digest, the Data Book table "Monthly System Peak Demand & Load Factor" and PUCSL's daily generation report give only the date. PUCSL's report for 26 Sep 2024 gives a night peak of 2,675 MW "excluding contribution from roof top solar, non telemetered solar and mini hydro plants". I checked it but did not use it.
- The Data Book 2024 peak table (PDF p.103) has a footnote: "Excluding the demand of CPS, Small Diesel Generators & Wind power plants". It also gives 2024 to two decimals: 2,673.03 MW, Thursday 26 September.

### 1e. Retail tariffs 2025: `LKA_tariffs.csv`

The same PUCSL-approved tariff applies to CEB and LECO consumers. Rates are for a 30-day billing cycle, before SSCL; electricity is exempt from VAT (see `LKA_fx_tax.md`). There were three periods in 2025:

| Period | Decision |
|---|---|
| 1 Jan to 17 Jan 2025 | Tariff in force before the January 2025 decision. Source: the January decision's own Annex 2, column "Tariff effective until 17th January 2025". |
| 18 Jan to 11 Jun 2025 | PUCSL Decision on Electricity Tariffs, January 2025, decided 17 Jan 2025, effective 18 Jan 2025. About 20% average cut; domestic -19.82%, industrial -29.97% (Table 20). |
| 12 Jun to 31 Dec 2025 | PUCSL Decision, June 2025, effective 12 Jun 2025. 15% average increase (Table 18). The October 2025 decision (13 Oct, effective 15 Oct 2025) kept the same table: "continue with the existing electricity tariffs" (section 9.2, p.18; Annex 2 shows identical columns). |

The brief mentions a January revision effective 17 January. The official decision says effective 18 January 2025 (p.5 and Annex 2); press reports said "from midnight".

Domestic tariff (LKR/kWh; fixed charge in LKR/month set by the block the total monthly use falls in):

| Block | 1-17 Jan | 18 Jan-11 Jun | 12 Jun-31 Dec |
|---|---|---|---|
| Use 0-60 kWh: 0-30 kWh (fixed) | 6.00 (100) | 4.00 (75) | 4.50 (80) |
| Use 0-60 kWh: 31-60 kWh (fixed) | 9.00 (250) | 6.00 (200) | 8.00 (210) |
| Use above 60 kWh: first 60 kWh | 15.00 | 11.00 | 12.75 |
| 61-90 kWh (fixed) | 18.00 (400) | 14.00 (400) | 18.50 (400) |
| 91-120 kWh (fixed) | 30.00 (1,000) | 20.00 (1,000) | 24.00 (1,000) |
| 121-180 kWh (fixed) | 42.00 (1,500) | 33.00 (1,500) | 41.00 (1,500) |
| Above 180 kWh (fixed) | 65.00 (2,000) | 52.00 (2,000) | 61.00 (2,100) |

Industrial tariffs:
- **I-2:** 400/230 V supply, contract demand above 42 kVA.
- **I-3:** supply at 11 kV and above.
- Energy charges in LKR/kWh: peak 18:30-22:30, day 05:30-18:30, off-peak 22:30-05:30. Demand charge in LKR/kVA per month. Fixed charge 5,000 LKR/month in all three periods.

| Item | 1-17 Jan | 18 Jan-11 Jun | 12 Jun-31 Dec |
|---|---|---|---|
| I-2 peak / day / off-peak | 30.50 / 20.50 / 18.00 | 23.00 / 13.00 / 11.00 | 28.00 / 15.00 / 12.00 |
| I-2 demand charge | 1,500 | 1,300 | 1,400 |
| I-3 peak / day / off-peak | 29.50 / 19.50 / 17.00 | 22.00 / 12.00 / 10.00 | 27.00 / 14.00 / 11.00 |
| I-3 demand charge | 1,400 | 1,250 | 1,350 |

The CSV also has I-1 (small industry) and the optional domestic time-of-use tariff.

**Exchange rate.** 2025 average: 300.95 LKR per USD (CBSL; see `LKA_fx_tax.md`).

## 2. Definitions and coverage

- **Gross generation (CEB definition):** CEB plants at generator terminals plus private power purchases, including rooftop solar energy bought by CEB.
- **Net generation (CEB definition):** CEB plants net of station consumption plus the same purchases.
- **Rooftop solar:** CEB counts only the energy **exported to the CEB network** under its net metering, net accounting, net plus and net plus plus schemes. This leaves out:
  - energy consumed on site;
  - rooftop systems on the LECO network. CBSL Annual Economic Review 2025, PDF p.49, footnote 1 to the chart "Expansion in Solar Power Generation": "Does not include rooftop solar connected to Lanka Electricity Company".

  Rooftop exported: 88 GWh in 2018, 867 GWh in 2024, 1,674 GWh in 2025 (SD2025 p.4, by scheme). The Digest's chart shows 17 GWh (2016) and 23 GWh (2017), but those years are not in the generation tables.
- **Small islands:** CEB diesel plants on islands not connected to the grid, about 2.4-4.5 GWh a year. They are in CEB thermal (oil). The Data Book 2024 summary calls this "Thermal + small diesel gen.". Mapped to Oil & Other Fossil.
- **Off-grid generation** outside CEB (captive plants, off-grid renewables) is not included. SLSEA reports 18.8 GWh of off-grid renewables in 2015 and none from 2020 (Energy Balance 2023, Table 4.12).

## 3. Sources

All CEB documents come from the CEB "Annual reports / publications" page, https://www.ceb.lk/publication-media/annual-reports/en. File names are kept as published.

| Code | Document | URL | Used for |
|---|---|---|---|
| SD2015-SD2025 | CEB Statistical Digest 2015 ... 2025 | `https://www.ceb.lk/front_img/img_reports/` + `1531991486CEB_Statistical_Digest_Report_2015.pdf`, `1531991309CEB_Statistical_Digest_Report_2016.pdf`, `1536209909CEB_Statistical_Digest_2017_-_Web.pdf`, `1567487133Statistical_Digest_2018.pdf`, `1601877736Statistical_Digest_2019_Web_Version.pdf`, `1626946210CEB-Statistical_Digest-Form-2020-Web_Version.pdf`, `1656311266CEB-Statistical-Digest-2021-cover.pdf` (despite its name, the full digest), `1687251830Statistical_Digest_2022.pdf`, `1719383943Statistical_Digest_2023_n.pdf`, `1751344405Statistical_Digest_2024.pdf`, `1783569007SD-2025-Finalized-(Web-Edition).pdf` | Net generation, capacity, peak: PDF p.3 ("Generation Statistics"). Rooftop capacity: PDF p.2 (summary). Rooftop by scheme: PDF p.4 (2024, 2025). 2025 tariff table: SD2025 p.11. LKR/USD: SD2025 p.9 |
| SGDB2015-SGDB2024 | CEB Sales and Generation Data Book 2015 ... 2024 | same folder: `1532063565Sales_Generation_Data_Book_2015.pdf`, `1532062746Sales_Generation_Data_Book_2016.pdf`, `1546506487Sales_and_Generation_Data_Book_2017.pdf`, `1581009281Sales_and_Generation_Data_Book_2018.pdf`, `1637771317Sales_and_Generation_Data_Book_2019.pdf`, `1642757328Sales_and_Generation_Data_Book_2020.pdf`, `1664784123Sales_and_Generation_Data_Book_2021.pdf`, `1696388777Sales_and_Generation_Data_Book_2022.pdf`, `1727249407Sales_and_Generation_Data_Book_2023.pdf`, `1763693550Sales_and_Generation_Data_Book_2024.pdf` | Gross generation by source, row TOTAL: 2015 p.70 (+ NCRE split p.79), 2016 p.71, 2017 p.71, 2018-2021 p.67, 2022-2024 p.77 (PDF pages). Private plant capacity by type, 2016-2019. 2024 summary (p.73), peak table (p.103) |
| HDB | CEB Historical Data Book 1969-2020 | `https://www.ceb.lk/front_img/img_reports/1646997209Historical_Data_Book_1969-2020_Readable.pdf` | Cross-check of gross totals 2015-2020 (Table 4, PDF p.11) and capacity (Table 1, PDF p.7) |
| PUCSL-01 | PUCSL, Decision on Electricity Tariffs, January 2025 | https://www.pucsl.gov.lk/wp-content/uploads/2025/01/Final-Decision-Document-Electricity-Tariff-Revision-January-2025.pdf | Tariffs to 17 Jan and from 18 Jan (Annex 2, PDF p.17); effective date (p.5); category impact (Table 20, p.13) |
| PUCSL-06 | PUCSL, Decision on Electricity Tariffs, June 2025 | https://www.pucsl.gov.lk/wp-content/uploads/2025/06/Complete-Decision-on-Electricity-Tariffs-June-2025-2.pdf | Tariffs from 12 Jun (Annex 2, PDF p.17); 15% (section 9.2, p.14) |
| PUCSL-10 | PUCSL, Decision on Electricity Tariffs, October 2025 | https://www.pucsl.gov.lk/wp-content/uploads/2025/10/Full-Document_Decision-on-Electricity-Tariffs-October-2025.pdf | No change from 15 Oct (section 9.2, p.18; Annex 2, p.22) |
| PUCSL-PR | PUCSL press release 26 Oct 2022 on SSCL | https://www.pucsl.gov.lk/?p=8621 | SSCL charged on CEB electricity bills |
| CBSL | CBSL Annual Economic Review 2025: Key Economic Indicators; Full Text | https://www.cbsl.gov.lk/sites/default/files/cbslweb_documents/publications/aer/2025/en/04_KEI.pdf ; .../Full_Text.pdf | LKR/USD (KEI p.2); rooftop coverage footnote (Full Text, PDF p.49) |
| IRD-VAT | IRD, consolidated VAT Act No. 14 of 2002 (to 2025) | https://www.ird.gov.lk/en/publications/Value%20Added%20Tax_Acts/VAT_Act_No_14%5BE%5D_2002_(Consolidation_2025).pdf | VAT exemption for electricity (First Schedule, Part III (b)(iii), PDF p.162) |
| IRD-SSCL | IRD, consolidated SSCL Act No. 25 of 2022 (to 2024) | https://www.ird.gov.lk/en/publications/Acts_SSCL/SSCL_Cons_Act_-_2024_Changes.pdf | 2.5% rate (s 3(1), PDF p.8); electricity exemption with CEB / licensee carve-out (Second Schedule Part II item 1, PDF pp.42-43) |
| SLSEA | Sri Lanka Sustainable Energy Authority, Sri Lanka Energy Balance 2023 | https://energy.gov.lk/images/energy-balance/energy-balance-2023.pdf | Comparison only (Tables 4.7 and 4.12, PDF pp.56 and 64; rooftop estimate p.31) |

Not found or not published:
- Sales and Generation Data Book 2025.
- SLSEA Energy Balance 2024: `energy-balance-2024.pdf` returns 404.
- CEB Annual Reports after 2020 are not on the CEB publication page.

## 4. Comparison with Ember

This compares against the current explorer file `public/data/supply/LKA.json`. Its 2024 and 2025 values changed on 2026-12-20 at 00:20, against the copy in `lot3/before/`. Full table: `lka/ember_compare.md`.

- **2015-2023: Ember matches CEB gross generation closely.**
  - Coal within 5 GWh, hydro within 15 GWh, wind within 5 GWh.
  - Oil within 80 GWh (CEB lower in most years).
  - Ember total is 51-218 GWh above CEB gross, almost all of it solar.
  - So Ember's source is CEB gross generation, rounded, plus extra solar.
- **Solar: Ember is higher every year.** 2023: Ember 1,000 against CEB 859; 2024: 1,403 against 1,123; 2025: 2,459 against net 2,017.
  - CEB counts only rooftop energy exported on the CEB network. Ember probably adds an estimate of on-site and LECO-network rooftop output.
  - SLSEA (Energy Balance 2023) estimates 945.3 GWh of rooftop output in 2023 from typical yields, against CEB's 632.0 GWh exported. That estimate is modelled, not metered, so I did not use it.
- **Bioenergy and "Other Renewables":** Ember puts 30-40 GWh a year in "Other Renewables" from 2021 and less in Bioenergy. CEB has dendro + biomass + municipal waste = 117-167 GWh. Ember seems to place part of the waste-to-energy output in Other Renewables. Here, municipal waste is mapped to Bioenergy.
- **2024 (current Ember file):**
  - Ember coal 5,986, against CEB gross 6,059 and net 5,482.
  - Ember wind 626, against CEB 797 (gross) or 792 (net). That is 171 GWh lower, so Ember's 2024 wind looks too low.
  - Ember total 17,542, against gross 17,460.
- **2025 (current Ember file; CEB net only):**
  - Ember total 18,570, against CEB net 17,812.
  - Ember wind 448, against CEB 774.
  - Ember hydro 7,713, against CEB 7,731.
  - The snapshot in `lot3/before/` had different 2025 values (total 17,250). Ember's 2025 numbers are moving between releases.
- **Capacity (`lka/ember_compare_capacity.md`):**
  - Ember oil is 490 MW in every year. CEB oil (CEB + IPP) is 924-1,309 MW, and 1,309 MW in 2025. The explorer's oil capacity is about 1.9 to 2.7 times too low.
  - Hydro (1,970 against 1,967), coal (900) and wind (270 against 267) agree.
  - Ember solar 2025 is 2,510 MW, against CEB 2,242 (grid 307 + rooftop on the CEB network 1,935).

## 5. Open doubts

1. **Restated 2022-2024 totals ("adjusted rooftop solar").** The Data Book 2024 summary page (PDF p.73, note "* Adjusted rooftop solar generation & sales considered here") gives totals below the monthly gross tables. The gap is in the private renewables (NCRE) line, so most likely the rooftop figure.

   | Year | Summary gross | Summary net | Monthly gross table | Statistical Digest net |
   |---|---|---|---|---|
   | 2022 | 16,496.638 | 15,862.837 | 16,576.037 | 15,942 |
   | 2023 | 16,075.072 | 15,478.684 | 16,172.023 | 15,576 |
   | 2024 | 17,309.552 | 16,651.114 | 17,460.066 | 16,802 |

   No fuel split is given for the adjusted figures, and the Statistical Digest 2025 (published later, July 2026) still prints 867 GWh rooftop and 16,802 net for 2024. I used the unadjusted tables, which have a full fuel split, and flag this.
2. **Small integers on the Digest pages.** These are verified by searching the page text. A wrong value of the same magnitude could match another number on the page. Every row was also read directly from the page, and the sum checks hold to rounding.
3. **Capacity 2016, solar.** The Data Book 2016 plant list gives 21.360 MW grid solar, which matches the Digest total. Its monthly plant table shows 41.360 MW, probably including two 10 MW plants commissioned in February 2017. I used 21.360.
4. **2015 solar and bioenergy capacity** is not split (21 MW together).
5. **Gross 2025** is missing until CEB publishes the 2025 Data Book.

## 6. Files

- `LKA_generation.csv`: gross 2015-2024, explorer fuels + Total.
- `LKA_generation_net.csv`: net 2015-2025.
- `LKA_generation_components.csv`: every published row, gross and net.
- `LKA_capacity.csv`; `LKA_capacity_components.csv`.
- `LKA_peak.csv`.
- `LKA_tariffs.csv`.
- `LKA_fx_tax.md`.
- `lka/ember_compare.md`; `lka/ember_compare_capacity.md`.
- Documents: `data-source/raw/LKA/`, 31 files.
