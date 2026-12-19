# Azerbaijan: official electricity statistics 2015-2025

Compiled 2026-12-19 for the Regional Power Explorer data review (lot 2). Every value in the CSVs comes from a
published official document listed in "Sources". All documents were accessed on 2026-12-19 and a copy of each is
saved under `data-source/raw/AZE/` (file names below). Nothing was estimated, interpolated or extrapolated.

Files in this folder:

- `AZE_generation.csv` (year, fuel, gwh, source): SSC table 5.4, 2015-2025.
- `AZE_capacity.csv` (year, fuel, mw, source): SSC table 5.3, end of year, 2015-2025.
- `AZE_balance.csv` (year, generation, imports, exports, own_use, losses, final_consumption, source): SSC table 3.1.18, 2015-2025.
- `AZE_trade.csv` (year, partner, imports_gwh, exports_gwh, basis, source): three bases, see "Trade".
- `AZE_peak.csv` (year, mw, when_local, source): one published value (2025).
- `AZE_tariffs.csv` (customer, band, value, unit, vat, period, source): Tariff Council decision No 19, in force 2025.

## 1. Main findings

1. **SSC has published 2025.** The State Statistical Committee (SSC) energy page now carries the 2007-2025 energy
   balance, tables 5.3 and 5.4 with 2025, the 2025 energy accounts and the yearbook "Energy of Azerbaijan 2026".
   Values for 2015-2024 in tables 5.3 and 5.4 are identical to the copies already in the repo
   (`ssc_005_3_capacity.xls`, `ssc_005_4_generation.xls`); only the 2025 row is new.
2. **The explorer's demand series is SSC "final consumption", not generation + net imports.** In 2015, generation
   24,688.4 GWh, final consumption 17,619.1 GWh. The 7,069 GWh gap is own use of the energy industries (3,935.7),
   network losses (2,868.6), statistical difference (107.5) and net exports (157.5). See section 5.
3. **The 1,200 MW "Gas CHP+industrial (est.)" block and the constant 3,461 MW "Gas CCGT" have no source.** SSC
   publishes one thermal figure ("fuel-fired electricity and CHP plants - total"): 6,652.8 MW in 2015,
   5,698.5 MW in 2024, 6,857.04 MW in 2025. The explorer's hydro, solar and wind capacities already match SSC.
4. **No official source shows any electricity trade with Armenia** in 2015-2025. The customs tables list only
   Russia, Iran, Georgia, Türkiye (plus 0.1 GWh "other countries" imports in 2015); the Ministry of Energy splits
   list only Iran, Russia, Georgia, Türkiye. The "imports from Armenia" row must go.
5. **Two official trade bases exist and they differ.** The energy balance totals (SSC) match the Ministry of Energy
   annual reports, which also give a partner split for 2018-2025. SSC's foreign trade (customs) yearbooks give a
   partner split for every year but different totals (exports 2023: 4,319.9 customs vs 3,245.7 balance).
6. **Peak load:** only one annual figure is published: the record of 4,871 MW at 15:00 on 6 August 2025
   (AzerEnerji). The explorer's `peak_demand` series (4,812 MW in 2015 to 5,333 MW in 2024) is not supported by
   any official source and contradicts AzerEnerji, which says the summer 2018 peak was 3,625 MW and that 4,871 MW
   in 2025 was an all-time record.
7. **Eurostat mirror is empty:** Georgia reports all its electricity trade with partner "Not specified" since 2014,
   so the series with partner AZ are 0 for 2014-2024 (a reporting artefact, not real zeros). The Georgian TSO's
   own monthly balances do work as a mirror: from 2018 they match the Ministry of Energy's Georgia + Türkiye
   exports and Georgia imports to within 0.1 GWh in most years. See section 7.

## 2. Definitions and coverage

- **Unit.** SSC tables are in million kWh (= GWh) and MW.
- **Gross generation.** SSC "Production" (table 5.4 and line "Production" of table 3.1.18) is reported before the
  energy sector's own consumption: the balance deducts "Energy industries own use" separately, and the Ministry of
  Energy's "electricity delivered to the grid" (22,164.2 GWh in 2016, report on 2016, table) is below SSC production
  (24,952.9 GWh). SSC states the balance follows the UN "International Recommendations for Energy Statistics"
  (IRES), which use gross production. SSC does not write the word "gross" in table 5.4, so this is a reading of the
  tables, not a quoted definition.
- **Thermal split.** Table 5.4 splits fuel-fired output into "fuel-fired electricity and CHP plants" (public
  plants: Azerenerji, Nakhchivan, independent producers) and "avtoproducers (working with fuel)" (industrial
  self-generation, mainly in oil and gas). A third column "by generator" is nil in 2015-2025.
- **Fuel of thermal plants.** SSC does not split thermal generation by fuel. Fuel inputs to electricity and heat
  production (tables 2.53-2.55) show natural gas dominant, with fuel oil at about 7% of thermal fuel input energy
  in 2015, 11% in 2016, 6% in 2017, 2% in 2021 and close to nil in other years (computed from table 2.55, TJ).
  The CSV therefore uses `thermal_public_plants` and `thermal_autoproducers`, not "gas".
- **Waste and biomass.** "Electricity generated from wastes incineration" is the Balakhani municipal solid waste
  plant (capacity 37 MW in 2015-2016, 42 in 2017, 44 in 2018-2023, 32 in 2024-2025 per table 5.3). Biomass is below 0.001 GWh.
- **Nil values.** SSC writes "-" for nil; the CSVs write 0. Biomass "0" in 2019, 2020 and 2023 is SSC's rounded zero.
- **Nakhchivan is included.** National totals include the Nakhchivan Autonomous Republic: the Ministry of Energy
  reports split national production into Azerenerji, Nakhchivan State Energy Service (431.4 GWh in 2018, 451.0 in
  2021, 474.8 in 2022, 481.0 in 2023, 490.3 in 2024), Azerishiq wind and independent plants, and these add up to
  the national figure; SSC table 5.8 lists the "Nakhchivan economic region" inside the "Republic of Azerbaijan"
  household total (128.0 GWh of 7,937.9 GWh in 2015).
- **Capacity.** Table 5.3 is "Plant capacity as of the end of the year". It has no autoproducer column, so it is
  not known whether industrial autoproducer capacity is inside "fuel-fired electricity and CHP plants".
- **Imports and exports in the energy balance** follow the SSC rule that energy products in transit are excluded
  from imports and exports, **except electricity** ("Energy of Azerbaijan 2026", methodology, lines 1.2-1.3, pdf
  pages 147-148). Electricity transit through Azerbaijan is therefore inside the balance totals.
- **Own use** ("Energy industries own use", line 5): energy consumed by fuel-energy enterprises for their own
  activities, not transformed into other products (same yearbook, pdf page 149). It covers power plant
  auxiliaries but also oil and gas extraction and refineries (section 5).
- **Losses** (line 6): transmission and distribution network losses, including transformer losses. Table 3.1.18
  splits them into transmission and distribution.
- **Final consumption** (line 7): deliveries to final users (industry, transport, other sectors, households);
  it excludes own use and losses.

## 3. Generation (GWh), SSC table 5.4

| year | thermal public plants | thermal autoproducers | hydro | wind | solar | waste | biomass | total |
|---|---|---|---|---|---|---|---|---|
| 2015 | 20904.6 | 1955.3 | 1637.5 | 4.6 | 4.6 | 181.8 | 0.0005 | 24688.4 |
| 2016 | 20699 | 2062 | 1959.3 | 22.8 | 35.3 | 174.5 | 0.0002 | 24952.9 |
| 2017 | 20445.4 | 1899.5 | 1746.4 | 22.1 | 37.2 | 170.3 | 0.0004 | 24320.9 |
| 2018 | 21242.9 | 1934.1 | 1768 | 82.7 | 39.3 | 162.2 | 0.0006 | 25229.2 |
| 2019 | 22289.7 | 1872.9 | 1564.8 | 105.4 | 44.2 | 195.9 | 0 | 26072.9 |
| 2020 | 22471.3 | 1954.6 | 1069.5 | 96.1 | 47 | 200.6 | 0 | 25839.1 |
| 2021 | 24308.8 | 1961.9 | 1277.3 | 91.4 | 55.2 | 193.2 | 0 | 27887.8 |
| 2022 | 25137.4 | 1957.2 | 1595.7 | 83.3 | 60.9 | 205.3 | 0 | 29039.8 |
| 2023 | 25237.9 | 1945.5 | 1763.4 | 55.4 | 80.7 | 223 | 0 | 29305.9 |
| 2024 | 22683.2 | 1881.3 | 3008.3 | 50.9 | 556.4 | 232.5 | 0 | 28412.6 |
| 2025 | 22878.3 | 1967.4 | 2842.5 | 172.3 | 600.4 | 222.1 | 0 | 28683 |

Table 3.1.18 gives the same total production every year (it splits it into "electricity plants" and "CHP plants"
instead). The explorer's current generation block matches these values for 2015-2024 (labels aside: its
"Gas CCGT (public)" is in fact all public fuel-fired plants, not only CCGTs).

## 4. Installed capacity (MW, end of year), SSC table 5.3

| year | thermal | hydro | wind | solar | waste (MSW) | biogas | total |
|---|---|---|---|---|---|---|---|
| 2015 | 6652.8 | 1103.4 | 7.7 | 4.8 | 37 | 1 | 7806.7 |
| 2016 | 6726.8 | 1105 | 15.7 | 24.9 | 37 | 1 | 7910.4 |
| 2017 | 6748 | 1106.4 | 15.7 | 28.4 | 42 | 1 | 7941.5 |
| 2018 | 6552.2 | 1130.8 | 66 | 34.9 | 44 | 1 | 7828.9 |
| 2019 | 6350.3 | 1144.8 | 66.1 | 35.4 | 44 | 1 | 7641.6 |
| 2020 | 6326.1 | 1149.4 | 66 | 35.1 | 44 | 1 | 7621.6 |
| 2021 | 6649.4 | 1157.2 | 66 | 47.9 | 44 | 0.7 | 7965.2 |
| 2022 | 6652.3 | 1164.7 | 64 | 51.2 | 44 | 0.7 | 7976.9 |
| 2023 | 6323.1 | 1209.4 | 64 | 266.2 | 44 | 0.7 | 7907.4 |
| 2024 | 5698.5 | 1062.3 | 64 | 257.6 | 32 | 0.7 | 7115.1 |
| 2025 | 6857.04 | 1118.56 | 303.8 | 255.64 | 32 | 0 | 8567.04 |

Thermal is "fuel-fired electricity and CHP plants - total". Note the 2024 dip (thermal -625 MW, hydro -147 MW)
and 2025 jump (thermal +1,159 MW, wind +240 MW); see doubts. The Ministry of Energy publishes different, higher
"installed capacity" totals: 8,320.8 MW in 2023, 8,415.6 MW in 2024 (thermal 6,623.0, hydro 1,406.6, wind 63.62,
solar 278.0, bioenergy 37, hybrid 7.4) and 9,732.5 MW in 2025 (thermal 7,903, hydro 1,443.5, wind 63.5, solar
278.2, MSW 37, hybrid 7.3). The CSV keeps SSC as published, as requested.

## 5. Balance and the 7 TWh gap

SSC table 3.1.18 (million kWh). Statistical difference is shown so that the rows close:
generation + imports - exports = total supply = statistical difference + own use + losses + final consumption.

| year | generation | imports | exports | total supply | stat. diff. | own use | losses | final consumption | generation - final |
|---|---|---|---|---|---|---|---|---|---|
| 2015 | 24688.4 | 107.5 | 265.0 | 24530.9 | 107.5 | 3935.7 | 2868.6 | 17619.1 | 7069.3 |
| 2016 | 24952.9 | 114.4 | 1095.5 | 23971.8 | 43.2 | 3960.4 | 2350.2 | 17618.0 | 7334.9 |
| 2017 | 24320.9 | 107.8 | 1282.5 | 23146.2 | 31.2 | 3779.4 | 2250.6 | 17085.0 | 7235.9 |
| 2018 | 25229.2 | 131.2 | 1445.2 | 23915.2 | 22.5 | 3861.4 | 2219.8 | 17811.5 | 7417.7 |
| 2019 | 26072.9 | 136.9 | 1490.9 | 24718.9 | 28.9 | 3798.2 | 2225.6 | 18666.2 | 7406.7 |
| 2020 | 25839.1 | 136.5 | 1150.7 | 24824.9 | 23.0 | 3740.5 | 2042.2 | 19019.2 | 6819.9 |
| 2021 | 27887.8 | 151.6 | 1673.4 | 26366.0 | 25.1 | 3807.8 | 2146.9 | 20386.2 | 7501.6 |
| 2022 | 29039.8 | 137.1 | 2997.4 | 26179.5 | 15.8 | 3719.4 | 2185.6 | 20258.7 | 8781.1 |
| 2023 | 29305.9 | 212.0 | 3245.7 | 26272.2 | 11.5 | 3864.7 | 2238.0 | 20158.0 | 9147.9 |
| 2024 | 28412.6 | 170.7 | 1396.2 | 27187.1 | 11.7 | 3530.1 | 2253.5 | 21391.8 | 7020.8 |
| 2025 | 28683.0 | 177.4 | 1148.1 | 27712.3 | 10.8 | 3906.8 | 2275.1 | 21519.6 | 7163.4 |

**Why demand is 7 TWh below generation.** The explorer's `demand` (17,619 GWh in 2015, 21,392 GWh in 2024) is
exactly SSC "Final consumption". It is not generation + imports - exports, which is SSC "Total supply"
(24,530.9 GWh in 2015). For 2015 the difference of 7,069.3 GWh between generation and final consumption is:

- own use of the energy industries: 3,935.7 GWh (16% of generation);
- network losses: 2,868.6 GWh (transmission 514.0, distribution 2,354.6);
- statistical difference: 107.5 GWh;
- net exports: 157.5 GWh (265.0 exported, 107.5 imported).

Own use is large because it is not only power plant auxiliaries. SSC's energy accounts (tables 007_YYYY, "Use of
energy products", electricity row, TJ) allocate electricity use by industry; subtracting the final consumption of
the same industries (table 3.3.18) splits own use exactly (to 0.1 TJ) into:

| year | own use | oil and gas extraction (ISIC B) | electricity, gas, steam supply (ISIC D) | manufacturing, mainly refining (ISIC C) |
|---|---|---|---|---|
| 2015 | 3935.7 | 2410.9 | 1117.1 | 407.7 |
| 2024 | 3530.1 | 2228.4 | 773.2 | 528.5 |
| 2025 | 3906.8 | 2338.4 | 978.8 | 589.6 |

(GWh; derived by subtraction from published SSC figures, script `own_use_split.py`.) So about 60% of own use is
electricity used in oil and gas extraction, which is also where the industrial autoproducers (about 1.9-2.1 TWh a
year) sit. If the explorer wants "demand" as generation + net imports it should use SSC total supply; if it wants
final consumption it should label it so. Either way the 2015 value 17,619 GWh is a correct SSC figure under the
wrong label.

## 6. Trade

`AZE_trade.csv` holds three bases, distinguished by the `basis` column. Partner "TOTAL" with basis
`energy balance` is the SSC balance total (as asked). Do not add rows across bases.

1. **`energy balance`** (TOTAL only, 2015-2025): SSC table 3.1.18. Includes electricity in transit (section 2).
   The Ministry of Energy quotes the same totals as final figures for the previous year (e.g. report on 2016,
   table: 2015 imports 107.5, exports 265.0; report on 2017: 2016 imports 114.4, exports 1,095.5).
2. **`operational, by contract partner`** (2018-2025): Ministry of Energy annual reports. The partner figures add
   up to the Ministry's totals, which equal the SSC balance to within 0.1 GWh, except 2018 exports (1,447.7 vs
   1,445.2).
   The 2021 report says the figures are "compiled from operational data". Partners are commercial counterparts:
   "Türkiye" volumes physically pass through the Georgian grid (the 2018 report calls them "Türkiye-Georgia
   transit", 13.45 GWh). No partner split is given for 2015-2017 (the reports give totals only: operational
   exports 260.6, 1,084.2, 1,282.5 GWh; imports 107.4, 113.3, 107.8 GWh). Imports are listed only from Iran,
   Russia and Georgia; the CSV leaves Türkiye imports empty.
3. **`customs`** (2015-2025): SSC "Foreign Trade of Azerbaijan" yearbooks, tables "Imports / Exports of main
   commodities by countries", item "Electrical energy, mln. kWh" (HS 2716; customs declarations, commercial,
   by country of destination or origin). For each year the latest machine-readable edition is used (editions
   overlap and agree, except 2021 exports, revised from 1,588.4 to 1,639.3 GWh with Iran from 210.7 to 261.5 GWh
   in later editions; the 2024 edition is a scanned PDF and was not used).

Exports by basis (GWh):

| year | balance total | MinEnergy Georgia | MinEnergy Türkiye | MinEnergy Russia | MinEnergy Iran | customs total | customs Georgia | customs Türkiye | customs Russia | customs Iran |
|---|---|---|---|---|---|---|---|---|---|---|
| 2015 | 265.0 | | | | | 293.8 | 101.7 | | 131.0 | 61.1 |
| 2016 | 1095.5 | | | | | 646.8 | 68.5 | 426.5 | 98.6 | 53.2 |
| 2017 | 1282.5 | | | | | 1160.2 | 891.0 | 101.5 | 124.4 | 43.3 |
| 2018 | 1445.2 | 1232.4 | 13.45 | 121.5 | 80.3 | 1397.3 | 756.0 | 469.7 | 90.9 | 80.7 |
| 2019 | 1490.9 | 1139.8 | 98.3 | 218.6 | 34.2 | 1770.6 | 1500.9 | 71.7 | 165.6 | 32.4 |
| 2020 | 1150.7 | 726.3 | 101.8 | 118.5 | 204.1 | 1323.5 | 779.0 | 143.3 | 199.7 | 201.5 |
| 2021 | 1673.4 | 600.1 | 720.6 | 95.2 | 257.5 | 1639.3 | 757.2 | 517.0 | 103.6 | 261.5 |
| 2022 | 2997.4 | 1262.2 | 1531.7 | 100.1 | 103.5 | 1711.4 | 551.9 | 964.5 | 91.4 | 103.6 |
| 2023 | 3245.7 | 1533.2 | 1575.4 | 103.8 | 33.3 | 4319.9 | 2072.5 | 2102.5 | 111.6 | 33.3 |
| 2024 | 1396.2 | 1024.4 | 176.4 | 158.8 | 36.6 | 1753.0 | 1137.9 | 420.2 | 158.6 | 36.3 |
| 2025 | 1148.1 | 416.4 | 595.0 | 99.5 | 37.2 | 1230.5 | 500.8 | 594.2 | 98.3 | 37.2 |

Imports by basis (GWh):

| year | balance total | MinEnergy Russia | MinEnergy Iran | MinEnergy Georgia | customs total | customs Russia | customs Iran | customs Georgia | customs other |
|---|---|---|---|---|---|---|---|---|---|
| 2015 | 107.5 | | | | 113.6 | 55.5 | 58.0 | | 0.1 |
| 2016 | 114.4 | | | | 110.8 | 56.3 | 49.0 | 5.5 | |
| 2017 | 107.8 | | | | 108.4 | 64.3 | 42.3 | 1.8 | |
| 2018 | 131.2 | 76.0 | 32.0 | 23.1 | 115.9 | 68.1 | 32.7 | 15.1 | |
| 2019 | 136.9 | 90.8 | 34.0 | 12.1 | 150.4 | 97.9 | 32.3 | 20.2 | |
| 2020 | 136.5 | 88.8 | 29.7 | 17.9 | 128.9 | 84.1 | 26.9 | 17.9 | |
| 2021 | 151.6 | 95.1 | 31.9 | 24.6 | 164.6 | 103.7 | 36.2 | 24.7 | |
| 2022 | 137.1 | 96.4 | 32.0 | 8.8 | 134.5 | 96.1 | 29.6 | 8.8 | |
| 2023 | 212.0 | 92.9 | 32.7 | 86.3 | 214.1 | 92.6 | 35.1 | 86.4 | |
| 2024 | 170.7 | 92.2 | 35.3 | 43.2 | 165.0 | 86.8 | 35.0 | 43.2 | |
| 2025 | 177.4 | 93.0 | 34.3 | 50.2 | 177.7 | 93.1 | 34.5 | 50.1 | |

Imports agree closely across bases; exports do not (customs below the balance in 2016-2017 and 2022, above in
2015, 2019-2020 and 2023-2024). The customs year follows declaration dates and contract counterparts, the balance
follows metered/operational flows; the documents do not explain the gaps further.

**Recommendation for the explorer:** totals from the energy balance (2015-2025); partner split from the Ministry
of Energy (2018-2025), which is consistent with those totals and with Georgia's metered balance (section 7); for
2015-2017 either leave the split empty or show the customs split explicitly labelled as customs data (its totals
differ from the balance). Exports labelled "Türkiye" physically cross Georgia; Georgia books them as transit. The current trade file
(news sites, Galt & Taggart, estimates, Armenia row) should be replaced entirely.

**Armenia.** No electricity trade with Armenia appears in any official source consulted: none of the customs
partner lists (2015-2025), none of the Ministry of Energy partner splits (2018-2025). The explorer's Armenia
imports (32, 25, 20 GWh in 2023-2025) have no official basis.

## 7. Eurostat mirror (Georgia)

Fetched on 2026-12-19:

- https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/nrg_ti_eh?format=JSON&lang=EN&geo=GE&partner=AZ&siec=E7000&unit=GWH
- https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/nrg_te_eh?format=JSON&lang=EN&geo=GE&partner=AZ&siec=E7000&unit=GWH
- the same two datasets with all partners (`&sinceTimePeriod=2014`, partner omitted), dataset updated 2026-12-17.

Result: Georgia's imports from AZ are 24 GWh in 2013 and 0.0 in every year 2014-2024; exports to AZ are 74 GWh in
2013 and 0.0 in 2014-2024; 2025 is not available. The all-partner query shows why: since 2014 Georgia reports its
entire trade under partner "NSP" (not specified), equal to its TOTAL:

| year | GE imports, all partners (NSP) | GE exports, all partners (NSP) | GE imports from AZ | GE exports to AZ | AZ exports to GE: MinEnergy / customs | AZ imports from GE: MinEnergy / customs |
|---|---|---|---|---|---|---|
| 2015 | 699.0 | 660.0 | 0.0 | 0.0 | n.a. / 101.7 | n.a. / not listed |
| 2016 | 1329.0 | 1409.0 | 0.0 | 0.0 | n.a. / 68.5 | n.a. / 5.5 |
| 2017 | 1751.2 | 939.7 | 0.0 | 0.0 | n.a. / 891.0 | n.a. / 1.8 |
| 2018 | 1522.2 | 602.0 | 0.0 | 0.0 | 1232.4 / 756.0 | 23.1 / 15.1 |
| 2019 | 1762.7 | 379.6 | 0.0 | 0.0 | 1139.8 / 1500.9 | 12.1 / 20.2 |
| 2020 | 1711.9 | 255.6 | 0.0 | 0.0 | 726.3 / 779.0 | 17.9 / 17.9 |
| 2021 | 3189.9 | 1574.7 | 0.0 | 0.0 | 600.1 / 757.2 | 24.6 / 24.7 |
| 2022 | 4693.4 | 4131.3 | 0.0 | 0.0 | 1262.2 / 551.9 | 8.8 / 8.8 |
| 2023 | 4234.331 | 4912.85 | 0.0 | 0.0 | 1533.2 / 2072.5 | 86.3 / 86.4 |
| 2024 | 2301.842 | 2121.697 | 0.0 | 0.0 | 1024.4 / 1137.9 | 43.2 / 43.2 |

The partner-AZ zeros are a reporting artefact (all trade is "not specified"), so Eurostat cannot confirm or
contradict Azerbaijan's partner figures.

**Georgian TSO mirror (GSE / ESCO monthly balances).** The Georgia review in this lot saved the official
"Electricity balance of Georgia" (GSE, actual) PDFs in `data-source/raw/GEO/`; I re-read the Azerbaijan rows
myself. Georgia books Azerbaijani power sold to Türkiye as transit ("From Azerbaijan to Turkey"), separate from
its imports from Azerbaijan. Adding the two gives the whole Azerbaijan-to-Georgia border flow (GWh):

| year | GSE import from AZ | GSE transit AZ to TR | GSE total AZ to GE border | MinEnergy Georgia + Türkiye | customs Georgia + Türkiye | GSE export to AZ | MinEnergy import from GE | customs import from GE |
|---|---|---|---|---|---|---|---|---|
| 2015 | 101.7 | 0.0 | 101.7 | n.a. | 101.7 | 0.0 | n.a. | not listed |
| 2016 | 109.8 | 813.2 (ESCO) | 923.0 | n.a. | 495.0 | 5.4 | n.a. | 5.5 |
| 2017 | 917.6 | 205.1 | 1122.7 | n.a. | 992.5 | 1.7 | n.a. | 1.8 |
| 2018 | 1230.1 | 13.4 | 1243.5 | 1245.85 | 1225.7 | 23.1144 | 23.1 | 15.1 |
| 2019 | 1102.0 | 136.2 | 1238.2 | 1238.1 | 1572.6 | 12.1055 | 12.1 | 20.2 |
| 2020 | 726.3 | 101.8 | 828.1 | 828.1 | 922.3 | 17.9454 | 17.9 | 17.9 |
| 2021 | 600.1 | 720.6 | 1320.7 | 1320.7 | 1274.2 | 24.5962 | 24.6 | 24.7 |
| 2022 | 129.5 | 2664.3 | 2793.8 | 2793.9 | 1516.4 | 8.7821 | 8.8 | 8.8 |
| 2023 | 3.3 | 3105.3 | 3108.6 | 3108.6 | 4175.0 | 86.3295 | 86.3 | 86.4 |
| 2024 | 185.97 | 1014.69 | 1200.66 | 1200.8 | 1558.1 | 43.24 | 43.2 | 43.2 |
| 2025 | 417.3 | 594.1 | 1011.4 | 1011.4 | 1095.0 | 50.1594 | 50.2 | 50.1 |

From 2018 the Ministry of Energy figures for the Georgian border (Georgia + Türkiye) match Georgia's metered
balance to within 2.4 GWh every year and to 0.2 GWh from 2019, and Georgia's exports to Azerbaijan match the
Ministry's imports from Georgia to 0.1 GWh. The Ministry split is therefore metered border flow, allocated to
Georgia or Türkiye by contract. The allocation itself does not always agree with Georgia's transit booking:
it agrees exactly in 2018, 2020, 2021 and 2025, but not in 2019, 2022, 2023 and 2024 (in 2024 the Ministry has
1,024.4 GWh for Georgia and 176.4 GWh for Türkiye, GSE has 186.0 GWh import and 1,014.7 GWh transit to Türkiye).
Customs figures match Georgia only in some years (2015 exactly; imports from Georgia from 2020).
Sources (GSE, "Electricity Balance of Georgia YYYY (actual)", rows "Net Import/Export Azerbaijan" and "From
Azerbaijan to Turkey"): 2015 https://admin.gse.com.ge/storage/uploads/content_files/01KN7097PZ2SX901SR52W0AV8J.pdf,
2016 .../01KN70A79PBAZFNB5AZFG69NXG.pdf, 2017 .../01KN70B1YSN0ME52DTV2QATNEY.pdf,
2018 .../01KN70C02C3PBV6P6KRW0RR8ZC.pdf, 2019 .../01KN70CQQVD8W44YMEDQ8F8F9Q.pdf,
2020 .../01KN70DG3KAAC2TT3TVCMV3SV9.pdf, 2021 .../01KN70E3B1J5RTY0Y5PBATEP34.pdf,
2022 .../01KN70ETD05KKSNTG66GHMWZ1W.pdf, 2023 .../01KN70FTQPAPHSSDM09PP7WJ2C.pdf,
2024 .../01KN70GCQYVVZDDW8TQ3M6MD9H.pdf, 2025 .../01KN70H1NBQP8DGVEAMPBFH8TX.pdf (same folder
https://admin.gse.com.ge/storage/uploads/content_files/); 2016 transit from ESCO
https://esco.ge/files/data/Balance/energobalans_2016_eng.pdf ("Total transit, From Azerbaijan / To Turkey",
page 3). Copies: `data-source/raw/GEO/` (same file names; saved by the Georgia review).

## 8. Peak load

`AZE_peak.csv` has one row: **2025, 4,871 MW, 6 August 2025 15:00 (Baku time)**. Source: AzerEnerji news item
"Elektrik enerjisinə tələbat tarixi sərhədi aşdı" of 8 August 2025 (https://azerenerji.gov.az/xeberler/1931):
"on 6 August at 15:00 the country's demand for electricity reached a record level of 4,871 megawatts in the
hour; daily consumption rose to 100 million kWh" (translation). Definition as published: national hourly demand ("ölkə üzrə elektrik
enerjisinə tələbat"), described as a record (all-time high). The same item says peak demand in summer 2018 was
3,625 MW; that is a summer peak, not stated to be the 2018 annual maximum, so it is not in the CSV.

All other years are empty. Searched: AzerEnerji news (all 1,852 items via the site's public news API), the
Ministry of Energy annual reports 2015-2025, the Tariff Council and SSC. The Ministry's report on 2017 says the
"required maximum peak power is around 3,750-3,900 MW" (an approximate range, not a measured annual peak; not used).

## 9. Retail tariffs 2025

Tariff (Price) Council decision No 19 of 29 December 2024, "On regulation of domestic electricity tariffs", in
force 2 January 2025 (1 January 2025 was billed at the previous tariffs of decision No 14 of 16 October 2021).
All values qəpik per kWh **including VAT** (table heading "ƏDV ilə"). 100 qəpik = 1 manat.

| customer | band | qəpik/kWh |
|---|---|---|
| households | first 200 kWh per month | 8.4 |
| households | 200-300 kWh per month (part above 200) | 10.0 |
| households | above 300 kWh per month (part above 300) | 15.0 |
| non-household: industry and agriculture | all | 10.6 |
| non-household: other (incl. EV charging stations) | all | 12.5 |
| aluminium and ferrosilicon on 35/110 kV, at least 5 million kWh/month | day 08:00-22:00 | 7.0 |
| same | night 22:00-08:00 | 3.4 |
| wholesale from producers: small hydro / wind / solar and other RE / conventional / Azerenerji | | 7.1 / 7.3 / 8.5 / 6.2 / 6.2 |
| transmission | | 1.3 |

"Monthly consumption" means consumption over 30 consecutive calendar days (decision, item 5). Electricity made
from gas bought under item 5 of gas decision No 18 is sold at free prices (item 6).
Previous tariffs for comparison (decision No 14 of 16.10.2021): households 8.0 / 9.0 / 13.0; non-household
commerce and services 11.0, others 10.0.
Later change: decision No 9 of 30 December 2025 adds a fixed charge of 1.0 manat/month (households and
single-phase non-household) and 3.0 manat/month (three-phase non-household) from **1 January 2026**; it does not
apply to 2025 and is not in the CSV.

## 10. Sources (all accessed 2026-12-19)

State Statistical Committee (SSC), energy statistics page https://stat.gov.az/source/balance_fuel/?lang=en

| document | URL | used for | saved as |
|---|---|---|---|
| Table 5.4 Production of electricity, million kWh | https://stat.gov.az/source/balance_fuel/en/005_4en.xls | generation | `005_4en.xls` |
| Table 5.3 Plant capacity, MW | https://stat.gov.az/source/balance_fuel/en/005_3en.xls | capacity | `005_3en.xls` |
| Table 3.1.18 Electricity (commodity balance; 3.2.18 ktoe, 3.3.18 TJ) | https://stat.gov.az/source/balance_fuel/en/003_1.18en.xls | balance, trade totals | `003_1.18en.xls` |
| Tables 2.53-2.55 Consumption of energy products in electricity and heat production | https://stat.gov.az/source/balance_fuel/en/002_53-55en.xls | fuel of thermal plants | `002_53-55en.xls` |
| Table 5.8 Electricity consumed by the population by regions | https://stat.gov.az/source/balance_fuel/en/005_8en.xls | Nakhchivan coverage | `005_8en.xls` |
| Energy accounts 2015, 2024, 2025 (use of energy products) | https://stat.gov.az/source/balance_fuel/en/007_2015en.xls, .../007_2024en.xls, .../007_2025en.xls | own-use split | `007_2015en.xls`, `007_2024en.xls`, `007_2025en.xls` |
| Yearbook "Energy of Azerbaijan 2026" (2021-2025) | https://stat.gov.az/menu/6/statistical_yearbooks/source/energy_2026.pdf | definitions (pdf pp.147-149), 2025 summary (p.15) | `energy_2026.pdf` |
| Brief methodological guidelines for energy balances | https://stat.gov.az/source/balance_fuel/en/metodoloji-gosterish-balans-en.doc | definitions | `metodoloji-gosterish-balans-en.doc` |
| Foreign Trade of Azerbaijan 2026 (2021-2025) | https://stat.gov.az/menu/6/statistical_yearbooks/source/f_trade_2026.pdf | customs 2021-2025: tables 10.1/10.2 to 14.1/14.2, pdf pp.111/123, 133-134/146, 155/168, 177/190, 199/212; totals table 9.1/9.2 pp.91, 96, 99, 101 | `f_trade_2026.pdf` |
| Foreign Trade of Azerbaijan 2025 (2020-2024) | https://stat.gov.az/menu/6/statistical_yearbooks/source/f_trade_2025.pdf | customs 2020: tables 10.1/10.2, pdf pp.97/110 | `f_trade_2025.pdf` |
| Foreign Trade of Azerbaijan 2023 (2018-2022), zip with "Azerbaycanin xarici ticareti_sayt.pdf" | https://stat.gov.az/menu/6/statistical_yearbooks/source/f_trade_2023.zip | customs 2018-2019: tables 11.1/11.2 pdf pp.98/110, 12.1/12.2 pp.121/134 | `f_trade_2023.zip` |
| Foreign Trade of Azerbaijan 2022 (2017-2021), zip with "XariciTicaret2022-st.pdf" | https://stat.gov.az/menu/6/statistical_yearbooks/source/f_trade_2022.zip | customs 2017: tables 11.1/11.2, pdf pp.95/106 | `f_trade_2022.zip` |
| Foreign Trade of Azerbaijan 2021 (2016-2020), zip with "Az_rbaycan_n xarici ticaret_2021.pdf" | https://stat.gov.az/menu/6/statistical_yearbooks/source/f_trade_2021.zip | customs 2016: tables 10.1/10.2, pdf pp.92/108 | `f_trade_2021.zip` |
| Foreign Trade of Azerbaijan 2020 (2015-2019), zip with "XT_2020_1.pdf" | https://stat.gov.az/menu/6/statistical_yearbooks/source/f_trade_2020.zip | customs 2015: tables 10.1/10.2, pdf pp.93/109 | `f_trade_2020.zip` |

Ministry of Energy annual reports, list at https://minenergy.gov.az/az/hesabatlar/illik-hesabatlar

| report | URL | used for | saved as |
|---|---|---|---|
| on 2015 | https://minenergy.gov.az/uploads/Hesabatlar/illik/8.pdf | operational trade totals 2015 | `8.pdf` |
| on 2016 | https://minenergy.gov.az/uploads/Hesabatlar/illik/9.pdf | 2016 operational totals; 2015 final totals (table); grid injection | `9.pdf` |
| on 2017 | https://minenergy.gov.az/uploads/Hesabatlar/illik/10.pdf | 2017 totals; 2016 final totals; "3,750-3,900 MW" statement | `10.pdf` |
| on 2018 | https://minenergy.gov.az/uploads/Hesabatlar/illik/3.pdf | partner split 2018, Nakhchivan share | `3.pdf` |
| on 2019 | https://minenergy.gov.az/uploads/Hesabatlar/illik/EN-2019.pdf | partner split 2019 | `EN-2019.pdf` |
| on 2020 | https://minenergy.gov.az/uploads/Hesabatlar/nazirlik_2020.pdf | partner split 2020 | `nazirlik_2020.pdf` |
| on 2021 | https://minenergy.gov.az/uploads/Hesabatlar/illik/Hesabat_2021.pdf | partner split 2021, "operational data" footnote | `Hesabat_2021.pdf` |
| on 2022 | https://minenergy.gov.az/uploads/Hesabatlar/son%20son-Hesabat%20NK%202022_v7.pdf | partner split 2022 | `son son-Hesabat NK 2022_v7.pdf` |
| on 2023 | https://minenergy.gov.az/uploads/Hesabatlar/Hesabat%20NK%202023_son-20.02.2024.pdf | partner split 2023, capacity | `Hesabat NK 2023_son-20.02.2024.pdf` |
| on 2024 | https://minenergy.gov.az/uploads/Hesabatlar/Hesabat%20NK%202024_v4-1.pdf | partner split 2024, capacity | `Hesabat NK 2024_v4-1.pdf` |
| on 2025 | https://minenergy.gov.az/uploads/Hesabatlar/SON-yeni-Energetika%20Nazirliyi%20hesabat%202025%20Z.%C6%8F..pdf | partner split 2025, capacity | `SON-yeni-Energetika Nazirliyi hesabat 2025 Z.Ə..pdf` |

The partner split is on page 1 or 2 of each report, in the paragraph beginning "...ildə elektrik enerjisinin
ixracı".

Other

| document | URL | used for | saved as |
|---|---|---|---|
| AzerEnerji news 1931, 8 Aug 2025 | https://azerenerji.gov.az/xeberler/1931 (page is rendered by script; text read from the site's API https://azerenerji.gov.az/api/v1/news?search=tələbat&category_id=1) | peak 2025 | `azerenerji_api_v1_news_search_telebat_page1.json` |
| Tariff Council, electricity tariff decisions list | https://tariff.gov.az/tarifler/kommunal-odenisler | decision list | `tariff_gov_az_tarifler_kommunal-odenisler.html` |
| Tariff Council decision No 19 of 29.12.2024 (with annex) | https://tariff.gov.az/ckfinder/userfiles/files/Q%C9%99rarlar%20file%202024-davam%C4%B1-3/Elektrik%20(29_12_2024).pdf | tariffs 2025 | `Elektrik (29_12_2024).pdf` |
| Tariff Council decision No 9 of 30.12.2025, text | https://tariff.gov.az/post/elektrik-enerjisinin-olkedaxili-tariflerinin-tenzimlenmesi-barede-azerbaycan-respublikasi-tarif-qiymet-surasinin-2024-cu-il-29-dekabr-tarixli-19-nomreli-qerarinda-deyisiklik-edilmesi-haqqinda | fixed charge from 2026 | `tariff_gov_az_post_qerar9_30122025.html` |
| Tariff Council decision No 9 annex (consolidated tariff table) | https://tariff.gov.az/ckfinder/userfiles/files/30.12.2025-File/Q%C9%99rar%20Elektrik%20(30_12_2025)-%C6%8Flav%C9%99(1).pdf | cross-check of 2025 values | `Qərar Elektrik (30_12_2025)-Əlavə(1).pdf` |
| Eurostat nrg_ti_eh / nrg_te_eh, GE, partner AZ and all partners | URLs in section 7 | mirror | `eurostat_nrg_ti_eh_GE_AZ.json`, `eurostat_nrg_te_eh_GE_AZ.json`, `eurostat_nrg_ti_eh_GE_all.json`, `eurostat_nrg_te_eh_GE_all.json` |

Access notes: stat.gov.az timed out once and resolved after a retry; ir.azerenerji.gov.az (investor relations)
did not respond. The Foreign Trade 2024 edition (f_trade_2024.zip, 95 MB) is a scanned PDF without text and was
not used. The Tariff Council PDFs contain stray hidden link text unrelated to the tariffs (a web address printed
in the page text layer); the tariff tables themselves are unaffected, but those links should not be followed.


## 11. Open doubts

1. **Peak load 2015-2024 is missing.** No annual maximum is published by AzerEnerji, Azerishiq or the Ministry for
   those years. The 2025 value is a record set in August; AzerEnerji has not said whether a higher hour occurred
   later in 2025. It is also not stated whether the figure covers Nakhchivan, whose grid is not connected to the
   main Azerbaijani system (it is linked to Iran and Türkiye). A possible lead is the CIS Electric Power Council
   statistics, which carry member systems' annual maxima; not checked, and not one of the sources named in the brief.
2. **Capacity: SSC vs Ministry.** SSC's 2024 thermal capacity drops by 625 MW and hydro by 147 MW, then 2025
   thermal rises by 1,159 MW. The Ministry's report on 2025 says the new "8 Noyabr" power plant was commissioned
   on 24 June 2025 (it prints 1,880 MW; the report on 2024 describes the same project as 1,280 MW). The Ministry's
   installed capacity is 1,300 MW higher than SSC in 2024 and 1,165 MW higher in 2025. Its 2025 wind figure
   (63.5 MW, 5 plants) does not include the 240 MW Khizi-Absheron wind farm, which the same report describes as
   completed in 2025; SSC's 303.8 MW appears to include it. The SSC definition ("plant capacity as of the end of
   the year") is not explained further; it may exclude retired or mothballed units. The CSV follows SSC as
   requested.
3. **Autoproducer capacity.** Table 5.3 has no autoproducer column; autoproducers generate about 1.9-2.1 TWh a
   year (table 5.4). Whether their capacity is in "fuel-fired" capacity is not stated.
4. **Two trade bases.** Exports differ by up to 1,286 GWh between the energy balance and customs (2022). The
   Ministry split adds up to the balance; whether it is metered at the border or contractual is not stated beyond
   "operational data". For 2015-2017 the only partner split is customs.
5. **Gross generation** is inferred from the balance structure and IRES, not from an explicit SSC statement.
6. **Karabakh.** Before late 2020 statistics did not cover territories then under occupation; coverage changes
   after 2020 (e.g. Khankendi appears in table 5.8 from 2023). The effect on the electricity series is not quantified.
7. **Nakhchivan tariffs.** Decision No 19 is national; whether Nakhchivan applied the same retail tariffs in 2025
   was not checked.
8. **Own-use split** in section 5 is derived arithmetic from SSC accounts (exact closure), not a published table.
