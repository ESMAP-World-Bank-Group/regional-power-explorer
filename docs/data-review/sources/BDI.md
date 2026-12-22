# Burundi: official electricity statistics 2015-2025

**Decisions in the explorer (21 December 2026), where they differ from the text below:**

- Industry tariff: medium voltage with subscribed power, single rate (218 BIF/kWh). Capacity as AREEN publishes it, SOSUMO's 4 MW included; 2023 from AREEN's 2023 report.



## 1. Summary

| Block | Coverage | Source | Status |
|---|---|---|---|
| Generation by fuel | 2015-2025 | REGIDESO data: annual report 2016; AREEN annual reports (quoting REGIDESO annual reports) for 2017-2022; INSBU monthly conjuncture bulletin (REGIDESO, BRB) for 2023-2025; INSBU annuaire for 2015 | Complete. REGIDESO grid only; SOSUMO bagasse given separately |
| Capacity by fuel | end 2021, end 2022, end 2024; 2016 total only | AREEN annual reports (quoting REGIDESO and ABER) | Three dates |
| Balance | 2015-2025 (losses to 2024) | same as generation; sales and losses from AREEN and INSBU | Complete |
| Trade by partner | 2015-2025 | same; SINELAC for Ruzizi II as cross-check | Complete. All imports; no exports recorded |
| Peak | 2016 only (53.388 MW, 17 Dec 2016, 20:00) | REGIDESO annual report 2016 | Nothing later found |
| Tariffs 2025 | full year | Ordonnance ministérielle of 14/09/2017, still in force (AREEN 2024; INSBU price survey to Dec 2025) | Complete; TVA treatment not confirmed |
| FX | 2025 | BRB | 2,943.14 BIF/USD |

**Main findings.**

- Ember's Burundi hydro is far above REGIDESO's domestic hydro (for example 2019: 260 vs 132 GWh). Ember's figure is close to domestic hydro plus the energy taken from Ruzizi I and Ruzizi II, which REGIDESO records as imports. Ember then also adds net imports to demand. Ember's demand is 110-190 GWh above REGIDESO's total supply every year from 2017 (2024: 598 vs 480 GWh).
- Ember's oil (120 GWh a year 2021-2024) is wrong for 2023-2024. REGIDESO thermal output fell to 62.4 GWh in 2023 and 1.2 GWh in 2024, when the 30 MW rented Interpetrol plant stopped. The lead "thermal 0.24% of 479 GWh" is confirmed for 2024: 1.17 GWh of 480.1 GWh total supply (the National Energy Compact gives 479,470.6 MWh and 0.24%).
- Imports reached 193.5 GWh in 2024 and 210.6 GWh in 2025, mostly from the shared Rusumo plant (102.5 and 137.4 GWh). Ember's net imports for 2024 are about 80 GWh.
- The 2023 plant-by-plant tables of AREEN and INSBU are scrambled (the same numbers are placed against different plants). The monthly bulletin is consistent and is used for 2023.

## 2. Definitions

**Domestic production ("production intérieure", "Total National").** Output of the plants feeding the REGIDESO grid in Burundi: REGIDESO hydro plants (Rwegura, Mugere, Nyemanga, Kayenzi, Gikonge, Ruvyironza, Nyamyotsi, Marangara, Buhiga; Ruzibazi from 2022; Kabu 16 from 2024), the Mubuga solar plant (Gigawatt Global, 7.5 MW, from 2022) and the thermal plants (REGIDESO 5 MW; a rented plant: 10 MW in 2015-2016, 30 MW Interpetrol from 2017). Gross or net is not stated.

**Imports ("importation", "production en provenance de Ruzizi et Rusumo").** Three lines:

- Ruzizi I: plant owned by SNEL (DR Congo); REGIDESO buys a contracted 3.5 MW.
- Ruzizi II: REGIDESO's share of the 36 MW plant owned by SINELAC for Burundi, DR Congo and Rwanda.
- Rusumo Falls: Burundi's share of the 80 MW plant owned by RPCL for Burundi, Rwanda and Tanzania. First energy in November 2023.

REGIDESO's "Production Totale" = domestic production + imports. There are no exports in the REGIDESO tables. SINELAC notes that REGIDESO sometimes supplied Uvira (DR Congo) when the Bukavu-Bujumbura line was down; this is settled inside the Ruzizi II sharing, not as an export.

**How the shared plants are counted here.** As imports, like REGIDESO. They are not in `BDI_generation.csv`. In `BDI_trade.csv` each has its own row.

**Not included in the REGIDESO figures.**

- SOSUMO sugar factory (bagasse, 4 MW), own use: 4.2-6.6 GWh a year (INSBU). Given in `BDI_generation.csv` with basis "autoproducer", not in the Total.
- ABER rural micro-hydro (about 1.3-1.5 MW): about 1.76 GWh a year in 2017-2021 (AREEN 2022, Annexe 6). Not in the CSV.
- Private micro-hydro (0.63 MW) and mini solar plants (0.19-1.05 MW): no output data.

**Consumption** (CSV column) = energy supplied = "Production Totale" (domestic + imports, no exports). It includes losses. **Losses** = REGIDESO "Pertes" = Production Totale minus sales (BT + MT).

**Fuel classes.** "Hydro" and "solaire" as in the source. REGIDESO "thermique" is shown as Oil & Other Fossil: the REGIDESO 2016 report describes the REGIDESO 5 MW and the rented thermal units as diesel engines (PDF p.12-13). The fuel of the 30 MW Interpetrol plant is not stated, but there is no coal or gas plant in Burundi's capacity tables.

## 3. Sources

1. **REGIDESO, "Rapport annuel 2016".** Tableau 1 "La production 2016 (en kWh)", monthly by plant (PDF p.11); text on 2015-2016 production (p.9-10); Tableau 2 and the evening peak (p.12); state of the plants (p.12-13); installed capacity text (p.6). URL https://rise.esmap.org/data/files/library/burundi/Electricity%20Access/Burundi_RAPPORT%20ANNUEL%202016%20REGIDESO.pdf (403 directly; copy from the Internet Archive). Saved as `REGIDESO/Burundi_RAPPORT_ANNUEL_2016_REGIDESO.pdf`.
2. **AREEN, "Rapport annuel, Exercice 2022".** Annexe 4 capacity (p.69-70, source REGIDESO and ABER annual reports 2021); Annexe 5 production by plant 2017-2021 (p.71, source REGIDESO annual report 2021); Annexe 6 ABER output. URL https://areen.bi/wp-content/uploads/2023/10/Rapport_Annuel_AREEN-final-1.pdf. Saved under `AREEN/`.
3. **AREEN, "Rapport annuel, Exercice 2023".** Annexe 9 capacity (p.73-75, source annual reports 2022); Annexe 10 production by plant 2018-2023 (p.76, source REGIDESO annual report 2023); Annexes 11-12 sales and losses 2018-2022 (p.76-77). URL https://www.areen.bi/wp-content/uploads/2024/07/Rapport-Annuel-AREEN-2023.pdf. Saved under `AREEN/`.
4. **AREEN, "Rapport annuel, Exercice 2024".** Tableau 9 capacity (p.56-57, source annual reports 2024); Tableau 10 production by plant 2018-2024 and Tableau 11 production, sales and losses 2018-2024 (p.58, source REGIDESO annual report 2024); tariff text and Tableau 3 (p.34-35). URL https://areen.bi/wp-content/uploads/2026/02/Rapport_Annuel_AREEN_2024-1-1.pdf (the earlier link .../2025/10/Rapport_Annuel_AREEN_2024-1.pdf gives 404). Saved under `AREEN/`.
5. **AREEN, "Grille tarifaire de l'eau et de l'électricité applicable sur tout le territoire national"** (scanned, 2 pages, uploaded 2021). URL https://areen.bi/wp-content/uploads/2021/10/Tarifs-eau-et-electricite.pdf. Saved under `AREEN/`.
6. **INSBU, "Annuaire statistique du Burundi", éditions 2023 and 2024.** Chapter 11 "Eau, énergie et mines": Tableau 11.01 production by plant, 11.02 imports, 11.07-11.09 production, consumption and losses, 11.10 SOSUMO (edition 2023, PDF p.190-192; edition 2024, PDF p.161-162). URLs https://api.insbu.bi/storage/documents/01KNPCP0MN52PZC2QD5B63CKF7.pdf (2023) and https://api.insbu.bi/storage/documents/01M0WF6F346CZ0KBK8A07YJVSP.pdf (2024), listed through the INSBU publications API (https://api.insbu.bi/api/publications). Editions 2018 and 2021 also saved (cross-checks). Saved under `INSBU/`.
7. **INSBU, "Bulletin de conjoncture du Burundi".** Monthly table "Production de l'électricité par la REGIDESO (en kwh)", source REGIDESO and BRB:
   - quatrième trimestre 2025, PDF p.23, July 2021-December 2025 (image; transcribed). Also p.36, monthly electricity prices in Bujumbura. https://api.insbu.bi/storage/documents/01KPRC3S1ZQAZ9D61K0GW5PV94.pdf
   - quatrième trimestre 2022, PDF p.30, July 2018-December 2022 (text layer). https://api.insbu.bi/storage/documents/01KNM1SRMY2TDZ3YE7TV6X0FJ2.pdf
   - premier trimestre 2021, PDF p.30, January 2018-March 2021 (text layer). https://api.insbu.bi/storage/documents/01KNM1DXFPDCDWFMWV20AEB6RK.pdf
   - Note de conjoncture T4 2025 (text on Q4 2025 production and imports, p.7). https://api.insbu.bi/storage/documents/01M4YTHB3SQ6WPESX5WVBD5HY9.pdf
8. **SINELAC annual reports 2023, 2024, 2025** (energy from Ruzizi II delivered to each utility). https://sinelac.org/wp-content/uploads/Rapport-Annuel-2023.pdf (p.6), https://sinelac.org/wp-content/uploads/RAPPORT-ANNUEL-DACTIVITES-DE-2024.pdf (section IV.4), https://sinelac.org/wp-content/uploads/RAPPORT-ANNUEL-DACTIVITES-DE-2025-APPROUVE.pdf (section IV.4). Saved under `SINELAC/`.
9. **BRB, table V.8 "Cours de change moyens des principales monnaies"**: see `BDI_fx_tax.md`.
10. **Government of Burundi, "Pacte national pour l'énergie" (Mission 300 compact, 2025)**, published by the World Bank: https://thedocs.worldbank.org/en/doc/e5a1420b6d05ee10b7c6a5c9e5f694e7-0010012025/original/Burundi-National-Energy-Compact-Mission-300.pdf (Annexe II p.38; p.28). Used only to check the leads. Saved under `OTHER/`.

## 4. The series

### 4.1 Generation (GWh, REGIDESO domestic plants)

| Year | Hydro | Oil & Other Fossil | Solar | Total | Source | Memo: SOSUMO bagasse |
|---|---|---|---|---|---|---|
| 2015 | 137.0 | 28.7 | | 165.7 | INSBU annuaire 2023, T11.01 | 5.8 |
| 2016 | 143.4 | 24.1 | | 167.5 | REGIDESO AR 2016, T1 | 6.6 |
| 2017 | 100.4 | 73.8 | | 174.2 | AREEN 2022, Annexe 5 | 6.6 |
| 2018 | 133.3 | 99.1 | | 232.4 | AREEN 2023, Annexe 10 | 5.7 |
| 2019 | 132.0 | 123.8 | | 255.8 | same | 5.4 |
| 2020 | 176.0 | 86.6 | | 262.6 | same | 5.5 |
| 2021 | 130.7 | 118.0 | 0.0 | 248.7 | same | 5.4 |
| 2022 | 168.2 | 108.0 | 13.0 | 289.2 | same | 4.3 |
| 2023 | 242.5 | 62.4 | 12.5 | 317.3 | INSBU bulletin T4 2025 (12 months) | 4.2 |
| 2024 | 274.0 | 1.2 | 11.5 | 286.6 | same (= AREEN 2024, T10) | |
| 2025 | 302.6 | 0.04 | 11.8 | 314.4 | same | |

Checks:

- 2015: domestic 165.68 + Ruzizi II 71.01 (Tableau 11.01 total 236.69) + Ruzizi I 20.68 = 257.37 GWh, the 2015 production in the REGIDESO 2016 report.
- 2016: the plant rows add up to the published 287,441,864 kWh with imports.
- 2017-2022: the plant rows add up to AREEN's "Production Totale" within 1 MWh.
- 2018-2021: the monthly bulletins give the same totals within 0.3 GWh, except 2020 hydro (monthly 177.5 vs annual 176.0) and 2021 thermal (monthly 121.8 vs annual 118.0).
- 2022: the monthly bulletin's hydro (123.1 GWh) leaves out Ruzibazi (45.1 GWh); the annual report includes it.
- 2023: domestic 317.30 + imports 121.39 = 438.69 GWh, equal to INSBU Tableau 11.08 (438,689 MWh) and AREEN Tableau 11 (438,701 MWh).
- 2024: equal to AREEN Tableau 10 (thermal 1,172; solar 11,452; "Total National" 286,597 MWh, which includes Kabu 16, 37.7 GWh).
- 2025 Q4: domestic 87.31 GWh and imports 47.07 GWh, as in the INSBU Note de conjoncture T4 2025.

### 4.2 Balance (GWh)

| Year | Generation | Imports | of which Ruzizi I | Ruzizi II | Rusumo | Exports | Supplied | Sales | Losses |
|---|---|---|---|---|---|---|---|---|---|
| 2015 | 165.7 | 91.7 | 20.7 | 71.0 | | none | 257.4 | 183.4 | 74.0 |
| 2016 | 167.5 | 119.9 | 25.6 | 94.4 | | none | 287.4 | 208.3 | 79.1 |
| 2017 | 174.2 | 85.2 | 21.9 | 63.4 | | none | 259.4 | 186.4 | 73.1 |
| 2018 | 232.4 | 83.7 | 21.0 | 62.7 | | none | 316.1 | 216.8 | 99.3 |
| 2019 | 255.8 | 82.0 | 17.0 | 65.0 | | none | 337.8 | 251.0 | 86.8 |
| 2020 | 262.6 | 83.8 | 16.6 | 67.1 | | none | 346.3 | 261.7 | 84.6 |
| 2021 | 248.7 | 94.3 | 18.7 | 75.6 | | none | 343.0 | 277.7 | 65.3 |
| 2022 | 289.2 | 89.3 | 20.2 | 69.2 | | none | 378.5 | 275.4 | 103.1 |
| 2023 | 317.3 | 121.4 | 23.9 | 81.1 | 16.4 | none | 438.7 | 344.1 | 94.6 |
| 2024 | 286.6 | 193.5 | 13.7 | 77.3 | 102.5 | none | 480.1 | 360.9 | 119.2 |
| 2025 | 314.4 | 210.6 | 8.3 | 64.9 | 137.4 | none | 525.0 | n/a | n/a |

Sales and losses: INSBU Tableau 11.08 for 2015-2017 (losses computed as supplied minus sales); AREEN 2024 Tableau 11 for 2018-2024 (as published).

SINELAC's own figures for the energy from Ruzizi II delivered to REGIDESO: 94.4 GWh (2016, REGIDESO report quoting SINELAC), 81.6 (2023), 77.8 (2024), 65.7 (2025). They are within 0.1-0.8 GWh of REGIDESO's.

### 4.3 Capacity (MW, AREEN tables, plants in Burundi)

| Date | Hydro | Solar | Oil & Other Fossil | Bioenergy (SOSUMO) | Total national | Not included: Ruzizi II share, Ruzizi I contract, Rusumo share |
|---|---|---|---|---|---|---|
| end 2016 | | | | | 43.34 (REGIDESO report, no split) | "importation estimée à 15 MW" |
| end 2021 | 35.15 | 7.73 | 35.0 | 4.0 | 81.88 | 12 + 3.5 |
| end 2022 | 50.08 | 8.54 | 35.0 | 4.0 | 97.62 | 12 + 3.5 + 26.7 (table total 139.82) |
| end 2024 | 70.26 | 8.55 | 35.0 | 4.0 | 117.81 | 12 + 3.5 + 26.7 (table total 160.01) |

Hydro includes ABER and private micro-hydro (1.9-2.1 MW). Oil = REGIDESO 5 MW + Interpetrol 30 MW (the 30 MW plant is still listed in 2024 although it produced nothing that year).

### 4.4 Peak

53.388 MW, evening peak of the interconnected grid, 17 December 2016 at 20:00 (REGIDESO 2016 report, PDF p.12). No later peak found. The National Energy Compact gives planned peaks only (169.3 MW in 2030).

### 4.5 Tariffs 2025

Ordonnance Ministérielle N°760/1333 du 14/09/2017, in force through 2025. Households: 82 BIF/kWh (0-50 kWh), 290 (51-150 kWh), 546 (151 kWh and more, with a fixed charge of 6,822 BIF/month). Medium voltage with subscribed power and peak metering: 281 BIF/kWh (peak) and 195 (off-peak); without peak metering 218; without subscribed power 319. A household using 300 kWh pays 115,000 BIF before the fixed charge (383.3 BIF/kWh), i.e. 0.130 USD/kWh at 2,943.14 BIF/USD (0.138 USD/kWh with the fixed charge). The explorer's tariff layer has 0.195 (households) and 0.16 (industry) USD/kWh, unsourced. Medium voltage at 2025 rates: 0.066-0.108 USD/kWh. Detail and tax note in `BDI_fx_tax.md`.

## 5. Comparison with the explorer

### 5.1 Generation and demand, Ember vs official (GWh)

| Year | Oil: Ember / REGIDESO | Hydro: Ember / REGIDESO | Domestic hydro + Ruzizi I + II | Solar | Bioenergy: Ember / SOSUMO | Total | Demand: Ember / supplied |
|---|---|---|---|---|---|---|---|
| 2015 | 30 / 29 | 140 / 137 | 229 | 0 / 0 | 10 / 6 | 180 / 166 | 280 / 257 |
| 2016 | 20 / 24 | 140 / 143 | 263 | 10 / 0 | 10 / 7 | 180 / 168 | 310 / 287 |
| 2017 | 70 / 74 | 190 / 100 | 186 | 10 / 0 | 10 / 7 | 280 / 174 | 370 / 259 |
| 2018 | 100 / 99 | 240 / 133 | 217 | 3 / 0 | 10 / 6 | 353 / 232 | 453 / 316 |
| 2019 | 120 / 124 | 260 / 132 | 214 | 5 / 0 | 10 / 5 | 395 / 256 | 495 / 338 |
| 2020 | 90 / 87 | 270 / 176 | 260 | 5 / 0 | 10 / 6 | 375 / 263 | 465 / 346 |
| 2021 | 120 / 118 | 260 / 131 | 225 | 16 / 0 | 10 / 5 | 406 / 249 | 506 / 343 |
| 2022 | 120 / 108 | 260 / 168 | 258 | 27 / 13 | 10 / 4 | 417 / 289 | 517 / 379 |
| 2023 | 120 / 62 | 370 / 242 | 347 (+16 Rusumo) | 27 / 12 | 10 / 4 | 527 / 317 | 627 / 439 |
| 2024 | 120 / 1 | 360 / 274 | 365 | 28 / 11 | 10 / n/a | 518 / 287 | 598 / 480 |

What explains the differences:

- **Hydro.** From 2017, Ember's hydro is close to REGIDESO's domestic hydro plus Ruzizi I and Ruzizi II (third column). REGIDESO counts those two as imports. In 2015-2016 Ember matches domestic hydro only.
- **Demand.** Ember's demand equals its generation plus about 80-100 GWh of net imports. With Ruzizi already in Ember's hydro, the imports seem to be counted twice. Ember's demand exceeds REGIDESO's total supply by 111-188 GWh a year in 2017-2023 and by 118 GWh in 2024.
- **Oil.** Ember is close in 2015-2022. It keeps 120 GWh in 2023-2024; REGIDESO has 62.4 and 1.2 GWh.
- **Solar.** Ember has 3-16 GWh before Mubuga started (2016-2021). REGIDESO has no grid solar output before 2022.
- **Bioenergy.** Ember's flat 10 GWh compares with 4-7 GWh of SOSUMO autoproduction.

### 5.2 Capacity, Ember vs AREEN (MW)

| | Hydro | Oil | Solar | Bioenergy | Total |
|---|---|---|---|---|---|
| Ember 2021 | 50 | 50 | 10 | | 110 |
| AREEN end 2021 | 35.15 | 35.0 | 7.73 | 4.0 | 81.88 |
| Ember 2024 | 60 | 50 | 10 | | 120 |
| AREEN end 2024 | 70.26 | 35.0 | 8.55 | 4.0 | 117.81 |

Ember's hydro is too high in 2021 (it probably includes the Ruzizi shares) and too low in 2024 (Kabu 16, 20 MW, is missing). Ember's oil (50 MW) is above the 35 MW listed. The leads "149 MW (2024)" and "205 MW (2025)" come from the National Energy Compact. They count imports and the shared plants (AREEN end 2024: 160.0 MW with them; 117.8 MW without).

### 5.3 Trade

The explorer has no trade file for Burundi, and the EAPP file (`data-source/raw/EAPP/eapp_interconnections.csv`) has no Burundi row. REGIDESO records imports only: 82-94 GWh a year in 2015-2022 (Ruzizi I and II), 121.4 GWh in 2023, 193.5 GWh in 2024 (the Compact gives 193,529.6 MWh, the "194 GWh" of the lead) and 210.6 GWh in 2025. No imports from Rwanda or Tanzania other than the Rusumo share appear in any source.

## 6. Open doubts

1. **2023 plant tables.** AREEN (Exercice 2023 and 2024) and INSBU (annuaires 2023 and 2024) place the 2023 values against different plants, some impossible (99.4 GWh for a 7.5 MW solar plant in AREEN; Rusumo 60.9 GWh in INSBU while Rwanda's share that year was 18.4 GWh). The monthly bulletin is used. It fits the grand total, the SINELAC figure for Ruzizi II and Rwanda's Rusumo data. Read in that light, INSBU's "Rusumo 60,875,980" is the 30 MW thermal plant's output and its "thermique 30MW 16,430,706" is Rusumo; this is an interpretation, not used directly.
2. **2021 thermal.** Annual report 118.0 GWh vs monthly bulletins 121.8 GWh. The annual figure is used.
3. **2021 solar.** INSBU annuaire: 9.45 GWh from Mubuga; REGIDESO (AREEN) and the monthly bulletin: 0. Zero is used.
4. **2025 Rusumo.** The monthly Rusumo column is shifted one row from March 2025; Rusumo is taken as total imports minus Ruzizi I and II (137.4 GWh). The December 2025 row total is 0.2 GWh higher than its parts suggest if the printed Rusumo value is right.
5. **Sales 2015.** INSBU gives 183.4 GWh of sales in 2015 against 228.7 GWh in 2014 (losses 28.7% against 13.5%). The sources do not explain the drop.
6. **Fuel of the Interpetrol plant** not stated in the sources (shown as Oil & Other Fossil).
7. **TVA** on electricity not confirmed (see `BDI_fx_tax.md`).
8. **Peak**: only 2016.
9. **Capacity dates.** AREEN tables carry "source: rapports annuels YYYY" but no date; read as end of that year. The end-2022 table already lists Rusumo (commissioned 2023).
10. **ABER and private plants** are outside the series (about 2 GWh a year).

## 7. Sources tried without result

- REGIDESO website (regideso.bi): no annual reports or statistics online; only notices.
- REGIDESO annual reports 2017-2024 themselves: not online; their tables are known only through AREEN.
- ISTEEBU's old WordPress site: replaced by an application (insbu.bi); documents found through the publications API instead.
- Ministère de l'Hydraulique, de l'Energie et des Mines statistical yearbook (the source cited by INSBU for chapter 11): not found online.
- Ordonnance Ministérielle N°760/1333 du 14/09/2017 (text): not found; the grid is known through AREEN.
- Loi TVA (Loi n°1/10 du 16 novembre 2020) and any electricity exemption: OBR pages and leaflets found do not cover electricity; the "Vulgarisation des lois fiscales" PDF gives 404.
- Peak demand after 2016: not in AREEN, INSBU, SINELAC or the Compact (only planned peaks).

## Exchange rate and taxes (tariff)


All sources accessed 2026-12-20. Saved copies are under `data-source/raw/BDI/`.

## 1. Exchange rate, calendar 2025

**2,943.14 BIF per USD** (2,943.137456681476), average for 2025.

- Source: Banque de la République du Burundi (BRB), statistical table V.8 "Cours de change moyens des principales monnaies (BIF par unité de monnaie étrangère)", sheet "Données_annuelles", row 2025, column "Dollar américain".
- URL: https://www.brb.bi/sites/default/files/2026-12/V8.%20Cours%20de%20Change%20moyens%20des%20principales%20monnaies_0.xls, listed on https://www.brb.bi/node/489 ("Cours de Change Moyens des Principales Monnaies"), from https://www.brb.bi/view-autres-statistiques.
- Saved as `BRB/V8. Cours de Change moyens des principales monnaies_0.xls`.
- Same file: monthly averages from 2,917.68 (January 2025) to 2,968.00 (December 2025). Annual average 2024: 2,885.25.
- This is the official rate. A French Treasury note mentions a parallel market rate about twice as high in late 2025; it is not used here.

## 2. Tariffs in force during 2025 (detail in `BDI_tariffs.csv`)

The grid is set by **Ordonnance Ministérielle N°760/1333 du 14/09/2017** "portant nouvelle grille tarifaire de l'eau potable et de l'électricité".

- AREEN, the regulator, says in its annual report for 2024 (PDF p.34) that this ordinance "est toujours en vigueur", and reproduces the grid (Tableau 3, PDF p.35).
- The INSBU consumer price survey (Bulletin de conjoncture T4 2025, PDF p.36, "Prix des autres produits de consommation courante à Bujumbura") records 82, 290 and 546 BIF/kWh for the three household blocks in every month from October 2023 to December 2025. So no change in 2025.
- The ordinance text itself was not found online.

| Customer | Band | BIF/kWh | Fixed charge (left out) |
|---|---|---|---|
| Households (BT ménages) | 0-50 kWh/month | 82 | none |
| Households | 51-150 kWh/month | 290 | none |
| Households | 151 kWh/month and more | 546 | 6,822 BIF/month |
| Medium voltage with subscribed power and peak metering | peak hours (first 150 hours) | 281 | 9,274 BIF/kW/month, surcharge 18,547 |
| Medium voltage with subscribed power and peak metering | off-peak hours (from hour 151) | 195 | same |
| Medium voltage with subscribed power, no peak metering | single rate | 218 | 16,283 BIF/kW/month, surcharge 16,283 |
| Medium voltage without subscribed power | single rate | 319 | none |

A household using 300 kWh a month, with blocks applied to successive slices: 50 x 82 + 100 x 290 + 150 x 546 = 115,000 BIF, i.e. 383.3 BIF/kWh on average, plus the 6,822 BIF fixed charge. This is computed here. The successive-slice reading is supported by press reports of the 2017 change (Iwacu: 50 kWh cost 4,100 BIF and 150 kWh 33,100 BIF, which is 50 x 82 + 100 x 290); the grid itself does not say it.

## 3. Taxes on electricity

**Not confirmed.**

- The grid does not say whether the rates include TVA.
- The standard TVA rate in Burundi is 18%. The current law is reported as Loi n°1/10 du 16 novembre 2020 portant révision de la loi sur la TVA. I did not obtain the law text, so I could not check whether electricity is exempt, taxed at a reduced rate, or taxed at 18%.
- The OBR leaflet "La Taxe sur la Valeur Ajoutée" (November 2016, saved as `OTHER/OBR_Depliant_TVA_FR_fin_site.pdf`) says that an invoice that does not show the tax or the word "exonérée" is deemed to include TVA ("le prix mentionné est réputé TVA comprise"). It says nothing specific about electricity.
- The INSBU price survey records the grid rates as the prices paid by households, which suggests that households pay 82/290/546 BIF/kWh in total, but this is an inference, not a published statement.
