# Djibouti: official electricity statistics 2015-2025

**Decisions in the explorer (21 December 2026), where they differ from the text below:**

- Local generation is shown as oil-fired (diesel plants) to 2022 and as "Other" (diesel and wind, not split) from 2023. Ember's capacity is removed; no annual series is published. 2019 demand is EDD's supply (605 GWh).


Lot 5 of the Regional Power Explorer data review. All sources accessed 2026-12-20.

- Units: GWh and MW. Calendar years.
- Saved documents are in `data-source/raw/DJI/`, in the subfolders INSTAD, BCD, PRESIDENCE, EDD and JO.

## 1. Summary

| Block | Coverage | Source | Status |
|---|---|---|---|
| Supply (local generation + imports) | 2015-2025 | INSTAD statistical yearbooks and BCD annual reports, both citing EDD | Complete except 2019 imports. Local generation is computed (supply minus imports) |
| Generation by source (diesel, wind, imports) | 2021-2024 | EDD audited accounts, as summarised in the Council of Ministers communiqués | Kept apart: these totals do not agree with INSTAD/BCD |
| Capacity | 2018 (thermal), 2023 (wind), 2025 (village solar) | EDD web page; Council of Ministers communiqués | No annual series |
| Balance | 2015-2025 | INSTAD and BCD | Consumption = energy billed. Losses not published |
| Imports | 2015-2025 (not 2019) | INSTAD/BCD; EDD accounts 2021-2024; EAPP bulletins; EEP (Ethiopia's side) | Four bases, all in `DJI_trade.csv` |
| Peak | none for 2015-2025 | | Header only. EDD's site gives 65.5 MW for 2010 |
| Tariffs 2025 | full year | EDD tariff grid "en vigueur à compter du mois de juillet 2020" (Arrêté n° 2020-71/PR/MERN) | No change found since 2020 |
| FX and taxes | 2025 | BCD (fixed 177.721); CGI | See `DJI_fx_tax.md` |

**Main findings.**

1. **The explorer's demand before the Ember refresh was right until 2019, and too low afterwards.**
   - The explorer's demand was 490-800 GWh. EDD's total supply ("Production", which includes imports) was 492 GWh in 2015 and 811 GWh in 2024.
   - The two match closely for 2015-2020. From 2021, Ember held demand flat at 710 GWh, while EDD's supply kept growing to 727 GWh (2023) and 811 GWh (2024).
2. **Local generation was 50-180 GWh until 2022, then rose with the wind farm.**
   - EDD's own plants produced 178 GWh in 2015 and 55 GWh in 2018. The explorer's 180 and 50 GWh were right.
   - Local generation then rose: 160 GWh (2023), 296 GWh (2024), 323 GWh (2025). The rise comes from the 60 MW Ghoubet wind farm, in service from 10 September 2023.
   - The explorer's flat 200 GWh for 2021-2024 is wrong in both directions: too high in 2022 (74 GWh), too low in 2024.
3. **The refreshed Ember data now in the working copy is worse.**
   - It adds 157-259 GWh a year of solar for 2021-2024. No national source shows any grid solar. The first solar plant reported is a 330 kWp village plant inaugurated on 26 December 2025. The 25 MW Grand Bara plant had its contracts approved in August 2024.
   - It shows 70 GWh of wind in 2021 and 2022, before the wind farm existed.
   - Its demand reaches 1,059 GWh in 2024, against EDD's 811 GWh.
4. **Imports in 2024.**
   - EDD (INSTAD/BCD): 515.2 GWh.
   - EAPP bulletins, sum of four quarters: 504.9 GWh.
   - Explorer's EAPP file: 588.74 GWh. That figure is the outlier; the lot 5 EAPP review found the 2024 column was built wrongly.
   - EDD's audited accounts: 438.5 GWh, lower again.
5. **Tariffs.** Households on the main domestic tariff pay 48 FDJ/kWh for 300 kWh. That is USD 0.270, against USD 0.175 in the explorer.

## 2. Definitions

**"Production en MWH" (EDD, via INSTAD and BCD).** The energy put into EDD's network: EDD's own plants plus the energy imported from Ethiopia.

- INSTAD prints the imports as a sub-row: "dont Energie importée" (of which imported energy).
- BCD's text treats imports as part of production. Example from the 2016 report: "La part de l'énergie importée a représenté 83,6% de l'énergie totale produite en 2016".
- **Local generation = Production minus imports.** It is computed here as a total minus a published part. The source does not split it by fuel.
- Before September 2023, EDD's own plants were all thermal. The EDD site lists the Boulaos and Marabout power stations and regional diesel systems. The audited accounts for 2021 and 2022 list only "groupes diesel". Even so, the CSV labels local generation "Other", because the INSTAD table does not name a fuel.
- **Production is the explorer's demand.** Djibouti has no exports, so generation plus imports equals Production.

**"Consommation en MWH".** Energy billed to customers. BCD's "taux de rendement commercial" is consumption divided by production: 83% in 2024 and 88% in 2025. The gap between production and consumption is network losses plus unbilled energy. No losses figure is published.

**Audited accounts (Council of Ministers).**

- When the Council approves EDD's accounts, its communiqué gives "La production d'énergie électrique", split between "l'interconnexion", "les groupes diesel" and, from 2023, "l'énergie éolienne".
- These totals are lower than INSTAD/BCD's Production in every year: 2021-2024.
- The communiqués do not explain the difference: metering point, billed or delivered.

**Capacity.** EDD gives installed power ("Puissance totale installée") by system, marked "* Chiffres 2018". The wind farm's capacity comes from the Council's statements.

**Tariffs.**

- Low-voltage domestic tariffs have two tranches. The first tranche covers a fixed number of kWh per month and the surplus pays the second price. These are successive slices.
- EDD bills every two months. The 2020 reform raised the first tranche from 400 to 600 kWh per two months, which is the 300 kWh per month printed on the grid.

## 3. Sources

### 3.1 INSTAD, statistical yearbook ("Annuaire Statistique")

Table 3.1.6 "Production et consommation d'électricité", "Source : EDD".

- File list from https://www.instad.dj/fichiers. The site loads it from https://api.instad.dj/fichiers/filter; the list is saved as `INSTAD/instad_fichiers_all.json`.
- The files sit on the INSTAD S3 store: https://instad-uploads-prod-358707788918-eu-west-3-an.s3.eu-west-3.amazonaws.com/Annuaire%20statistique/...

| Edition | Years in table | Page | File (URL suffix after `Annuaire%20statistique/`) | Saved as |
|---|---|---|---|---|
| 2025 | 2020-2024 | PDF p.57 (printed p.55) | `2025/Annuaire%20Statistique%202025.pdf` | `INSTAD/Annuaire Statistique 2025.pdf` |
| 2024 | 2019-2023 | PDF p.59 (printed p.56) | `2024/Annuaire_Statistique_E2024_VF.pdf` | `INSTAD/Annuaire_Statistique_E2024_VF.pdf` |
| 2023 | 2018-2022 | PDF p.63 (printed p.60) | `2023/Annuaire_Statistique_2023.pdf` | `INSTAD/Annuaire_Statistique_2023.pdf` |
| 2022 | 2017-2021 | PDF p.63 (printed p.60) | `2022/Annuaire_Statistique_2022.pdf` | `INSTAD/Annuaire_Statistique_2022.pdf` |
| 2018 | 2013-2017 | PDF p.63 (printed p.61) | `2018/Annuaire_Statistique_2018.pdf` | `INSTAD/Annuaire_Statistique_2018.pdf` |
| 2017 | 2012-2016 | PDF p.66 (printed p.66) | `2017/Annuaire_Statistique_2017.pdf` | `INSTAD/Annuaire_Statistique_2017.pdf` |

- The file in the "2021" folder is the 2022 edition again (byte-identical).
- The 2020 folder's file returns 403.
- The 2019 import cell is blank in every edition. Checked on the page image of the 2022 edition.

### 3.2 Banque Centrale de Djibouti (BCD), annual reports

Section "L'énergie électrique", table "Production et consommation d'électricité", "Source : EDD". Listed on https://banque-centrale.dj/rapports-annuel-de-la-banque/ and saved in `BCD/`.

| Report | File | Page | Used for |
|---|---|---|---|
| 2015 | `Rapport_annuel_2015_BCD_.pdf` | PDF p.26 | 2011-2015 production and consumption |
| 2016 | `Rapport_Annuel_2016.pdf` | PDF p.23 | imports 2015 (314,322 MWh) and 2016 (449,510 MWh), in the text |
| 2017 | `BCD_Rapport_Annuel_2017.pdf` | PDF p.12 | imports 2017 (508,198 MWh) |
| 2018 | `BCD-Rapport-Annuel-2018.pdf` | PDF p.23-24 | check |
| 2019 | `BCD-Rapport-Annuel-2019.pdf` | PDF p.13-14 | check |
| 2020 | `BCD-Rapport-annuel-2020.pdf` | PDF p.27 | check |
| 2021 | `Rapport-annuel-2021-BCD.pdf` | PDF p.25 | check |
| 2022 | `Rapport-annuel-2022.pdf` | PDF p.28-29 | 2022 consumption 584,847 MWh; imports 2021-2022 in the text |
| 2023 | `Rapport-Annuel_2023.pdf` | PDF p.28 | imports 2022-2023 |
| 2025 | `Rapport-annuel-2025.pdf` (same file as `RA-a-publier.pdf`) | PDF p.26 (printed p.15) | 2021-2025 table; imports 2024 (515,172 MWh) and 2025 (476,546 MWh) |

- URL pattern: https://banque-centrale.dj/wp-content/uploads/YYYY/MM/<file>. The exact URLs are in the CSV source fields.
- No 2024 annual report is online.
- `bcd_homepage_2026-12-20.html` holds the exchange-rate statement.

### 3.3 Présidence de la République, Council of Ministers communiqués

https://www.presidence.dj/conseil-des-ministres/YYYY-MM-DD. All 311 sessions are saved in `PRESIDENCE/cm_sessions/`, with the electricity extracts in `hits.txt` and `../wind_hits.txt`.

| Session | Content used |
|---|---|
| 2023-12-19 | EDD accounts 2021 (and 2017-2020 "pour régularisation", with no figures): 622,593 MWh = interconnection 512,537 + diesel 110,056 |
| 2024-09-10 | EDD accounts 2022: 544,588 MWh = interconnection 508,199 + diesel 36,389 |
| 2026-01-20 | EDD accounts 2023: 712,594 MWh = interconnection 538,959 + diesel 92,178 + wind 81,456 (parts add up to 712,593) |
| 2026-06-09 | EDD accounts 2024: 763,851 MWh = interconnection 438,529 + diesel 118,783 + wind 206,539 |
| 2023-01-10 | Ghoubet wind farm "d'une capacité de 59,6 Mégawatts", to be in service "les prochains mois" |
| 2023-10-24 | "parc éolien de Ghoubet d'une capacité de 60 Mégawatts ... inauguré le 10 septembre 2023" |
| 2025-12-30 | 330 kWp solar plant with 1.29 MWh of storage, village of Omar Jagga, inaugurated on 26 December 2025 |
| 2024-08-27 | Approval of the Grand Bara Solar contracts (25 MW plus 5 MWh of storage, AMEA Power) |
| 2020-06-23 | Tariff change: new "tarif domestique social 3"; first tranche raised from 400 to 600 kWh per two months |
| 2014-03-18 and 2016-03-15 | Earlier tariff cuts (Arrêtés 2014-285 and 2016-199) |
| 2022-12-06, 2023-11-21, 2024-12-17, 2025-12-16 | EDD budgets for 2023-2026 (forecasts, not used as data) |

### 3.4 Électricité de Djibouti (EDD)

**Tariff grid**: "TARIFS EN VIGUEUR A COMPTER DU MOIS DE JUILLET 2020, Arrêté n° 2020-71/PR/MERN", one page.

- https://www.edd.dj/assets/upload-docs/tarifs.pdf, linked as "Tarifs d'électricité" from https://www.edd.dj/. Saved as `EDD/tarifs.pdf`.
- Python and PowerShell could not open the site (TLS errors), so the file was fetched with WebFetch.
- It is byte-identical to the Internet Archive capture of 20 February 2025, saved as `EDD/tarifs_wayback_20250220112801.pdf`.

**Page "Découvrez EDD"**: https://www.edd.dj/edd.html.

- Gives installed power by system ("* Chiffres 2018"), the import line ("depuis Mai 2011") and a 2010 peak of 65,500 kW.
- Read with WebFetch. Saved from the Internet Archive capture of 24 January 2026 as `EDD/edd_decouvrez_wayback_20260124091520.html`.

### 3.5 Journal Officiel (legal texts for taxes)

API https://www.journalofficiel.dj/wp-json/wp/v2/texte-juridique/<id>. Saved in `JO/`:

- `jo_texte_60355.json`: Loi 43/AN/08 creating the VAT.
- `jo_texte_79019.json`: Loi 42/AN/08, the Code Général des Impôts (CGI).
- `jo_texte_61935.json`: 2015 budget law, which set VAT at 10%.
- `jo_texte_191825.json`: 2025 budget law.
- `jo_texte_62244.json`: entry for Arrêté 2016-199.

The Journal Officiel online has the tariff arrêtés of 2009, 2010, 2012, 2014 and 2016, but not Arrêté 2020-71.

## 4. The series

### 4.1 Supply and local generation (GWh), `DJI_generation.csv` and `DJI_balance.csv`

| Year | Production incl. imports (EDD) | Imports | Local generation (computed) | Consumption billed |
|---|---|---|---|---|
| 2015 | 492.088 | 314.322 | 177.766 | 396.754 |
| 2016 | 537.340 | 449.510 | 87.830 | 422.808 |
| 2017 | 566.859 | 508.198 | 58.661 | 461.141 |
| 2018 | 580.856 | 526.034 | 54.822 | 469.358 |
| 2019 | 605.150 | n/p | n/p | 502.244 |
| 2020 | 627.111 | 501.759 | 125.352 | 517.035 |
| 2021 | 654.062 | 528.464 | 125.598 | 540.675 |
| 2022 | 690.211 | 616.199 | 74.012 | 584.847 |
| 2023 | 726.957 | 566.789 | 160.168 | 627.618 |
| 2024 | 811.396 | 515.172 | 296.224 | 673.893 |
| 2025 | 799.544 | 476.546 | 322.998 | 705.121 |

INSTAD and BCD agree on production and imports in every year where both print them. Consumption in 2022 is printed four ways:

- 584,847 MWh: BCD 2022 and 2023 reports. Used here.
- 586,679 MWh: INSTAD 2025 edition. This is exactly 85% of production, so it looks back-calculated from the rounded "taux de rendement".
- 528,464 MWh: INSTAD 2023 and 2024 editions. This is the 2021 import figure repeated.
- 884,847 MWh: BCD 2025 report, a misprint.

The 2014 figures differ between BCD (446,171) and INSTAD (445,318). That year is outside the range and not used.

### 4.2 Source split from EDD's audited accounts (GWh), `DJI_generation_edd_accounts.csv`

| Year | Interconnection | Diesel | Wind | Total in communiqué | INSTAD/BCD production | Difference |
|---|---|---|---|---|---|---|
| 2021 | 512.537 | 110.056 | | 622.593 | 654.062 | -31.5 |
| 2022 | 508.199 | 36.389 | | 544.588 | 690.211 | -145.6 |
| 2023 | 538.959 | 92.178 | 81.456 | 712.594 | 726.957 | -14.4 |
| 2024 | 438.529 | 118.783 | 206.539 | 763.851 | 811.396 | -47.5 |

- The 2023 communiqué says production rose 6.8%. Measured from 2022's 544,588 MWh, the rise would be 30.9%. Measured from INSTAD's 690,211 MWh, it would be 5.3%. So the 2022 accounts figure is probably wrong or on another basis.
- The 2024 communiqué's +7.2% is consistent with 2023's 712,594 MWh.

### 4.3 Capacity (MW), `DJI_capacity.csv`

| Year | Thermal | Wind | Solar | Note |
|---|---|---|---|---|
| 2018 | 113 (Djibouti-ville: Boulaos, Marabout) + 10 (regional systems) = 123 | | | EDD page, "Chiffres 2018" |
| 2023 | | 60 (Ghoubet, from 10 Sep 2023) | | Council 24 Oct 2023; 59.6 MW in the 10 Jan 2023 communiqué |
| 2025 | | | 0.33 (Omar Jagga village plant) | Council 30 Dec 2025 |

- The import line's capacity is printed by EDD as "Puissance totale importée : 315 MW". This is not a plant and is not in the CSV.
- No thermal capacity after 2018 was found. The 100 MW Damerjog plant appears as a project in communiqués from 2016 to 2026, including the EDD budgets for 2023-2026.

### 4.4 Imports from Ethiopia, all bases (GWh), `DJI_trade.csv`

| Year | EDD (INSTAD/BCD) | EDD accounts | EAPP bulletins | Explorer (EAPP file) | EEP sales, FY starting that year | EEP sales, FY ending that year |
|---|---|---|---|---|---|---|
| 2015 | 314.3 | | | | | |
| 2016 | 449.5 | | | | | |
| 2017 | 508.2 | | | | | |
| 2018 | 526.0 | | | | 461.7 | |
| 2019 | n/p | | | | 559.56 | 461.7 |
| 2020 | 501.8 | | 456 | 456.0 | 527.45 | 559.56 |
| 2021 | 528.5 | 512.5 | 563 (555 in issue 3) | 554.1 | 612.47 | 527.45 |
| 2022 | 616.2 | 508.2 | 643 | 643.2 | 649.47 | 612.47 |
| 2023 | 566.8 | 539.0 | Q1-Q3 only (495.2) | 601.0 | 527.80 | 649.47 |
| 2024 | 515.2 | 438.5 | 504.9 | 588.74 | 471.41 | 527.80 |
| 2025 | 476.5 | | 491.8 | | 552.35 | 471.41 |

- Ethiopia is Djibouti's only interconnection: one line, in service since May 2011. The BCD texts for 2015-2017 call the imports "énergie importée de l'Ethiopie".
- The EAPP Q1-Q3 2023 total is computed from the bulletin quarters in `EAPP_flows.csv`: 138.0 + 175.5 + 181.7.

### 4.5 Tariffs 2025 (FDJ per kWh), `DJI_tariffs.csv`

| Customer | First tranche | Second tranche | Fixed charge per month |
|---|---|---|---|
| Domestique (code 2), 9-21 kVA | 48 for 0-300 kWh/month | 55 above | 1,308 FDJ |
| Social 3 (3 kVA) | 35 for 0-300 kWh | 50 above | 951 FDJ |
| Social 2 (code 17), 6 kVA | 40 for 0-300 kWh | 55 above | 1,069 FDJ |
| Social 1 (code 1), 1 kVA | 27 for 0-200 kWh | 55 above | 544 FDJ |
| Industriel II (code 15), medium voltage, at least 1,000 kVA | 33 on all kWh | | 610 FDJ per kVA |

- **At 300 kWh**, the main domestic tariff costs 48 FDJ/kWh, which is USD 0.2701 at 177.721.
  - Social 3: USD 0.197.
  - Social 2: USD 0.225.
- **Industriel II**: 33 FDJ = USD 0.1857.
- **Other industrial categories:**
  - Industriel I (at most 700 kVA): 37 and 41 FDJ.
  - Industriel III (at least 2,500 kVA): 30 FDJ.
  - High voltage: 29 FDJ.
  - Small and medium industry (low voltage): 45 FDJ.
- **Period:** in force since July 2020. The communiqués for 2020-2026 contain no later tariff change, and EDD still publishes the same grid. So it applies to all of 2025.
- BCD's average sale price fell from 50 FDJ/kWh (2024) to 46.4 FDJ/kWh (2025). No tariff decision explains this; it may be a change in customer mix.

## 5. Comparison with the explorer

### 5.1 Generation and demand (GWh)

| Year | Ember gen., before refresh | Ember gen., current | EDD local generation | EDD accounts (diesel + wind) | Ember demand, before | Ember demand, current | EDD production incl. imports |
|---|---|---|---|---|---|---|---|
| 2015 | 180 | 180 | 177.8 | | 490 | 490 | 492.1 |
| 2016 | 90 | 90 | 87.8 | | 540 | 540 | 537.3 |
| 2017 | 60 | 61 | 58.7 | | 570 | 571 | 566.9 |
| 2018 | 50 | 51 | 54.8 | | 580 | 581 | 580.9 |
| 2019 | 90 | 108 | n/p | | 600 | 618 | 605.2 |
| 2020 | 130 | 200 | 125.4 | | 630 | 700 | 627.1 |
| 2021 | 200 | 357 | 125.6 | 110.1 | 710 | 867 | 654.1 |
| 2022 | 200 | 431 | 74.0 | 36.4 | 710 | 941 | 690.2 |
| 2023 | 200 | 454 | 160.2 | 173.6 | 710 | 964 | 727.0 |
| 2024 | 200 | 459 | 296.2 | 325.3 | 800 | 1,059 | 811.4 |
| 2025 | | | 323.0 | | | | 799.5 |

**2015-2020: Ember before the refresh matches EDD.** Generation and demand are within 1-5 GWh, except 2020 generation (130 against 125.4). Ember probably takes EDD's figures through the UN energy statistics.

**2021-2024: Ember before the refresh is a carried-forward estimate.**

- Generation stays at 200 GWh: 130 oil + 70 wind.
- Demand stays at 710 GWh, then 800 GWh.
- Ember's 70 GWh of wind in 2021 and 2022 cannot be right: the Ghoubet farm was inaugurated on 10 September 2023, and the accounts show no wind before 2023.
- Its oil (130 GWh) is near EDD's diesel only in 2021 (110 GWh). In 2022 diesel was 36 GWh in the accounts, or 74 GWh local generation in INSTAD/BCD.

**Current Ember is further off.**

- Solar (18 GWh in 2019, 259 GWh in 2024) has no national support. EDD's own budgets for 2023-2026 list only wind, imports and thermal.
- Current demand (1,059 GWh in 2024) is 31% above EDD's total supply. It cannot be correct for a system whose whole supply EDD reports.

**For the explorer:**

- Total: EDD Production (INSTAD/BCD) for 2015-2025.
- Imports: INSTAD/BCD.
- Local generation: computed as Production minus imports.
- Fuel split: EDD's audited accounts give it for 2021-2024 (diesel and wind), but their totals differ from INSTAD/BCD. If a split is needed, use the accounts' shares and state the basis. Before 2023 all local generation was thermal (diesel and fuel oil).

### 5.2 Imports: explorer (EAPP file) against the sources

- **2020-2022:** the explorer's values (456.0, 554.1, 643.2) are the EAPP bulletin values. They differ from EDD's figures by -9% (2020) to +7% (2021):
  - 2020: EDD 501.8, EAPP 456.
  - 2021: EDD 528.5, EAPP 554 to 563.
  - 2022: EDD 616.2, EAPP 643.
  - EAPP's figures are "reported by member utilities", without a metering basis. They may come from the Ethiopian, sending side.
- **2023:** 601.0 in the explorer. EAPP has no fourth quarter for 2023. EDD: 566.8.
- **2024:** 588.74 in the explorer, against 504.9 in the EAPP bulletins and 515.2 at EDD. The explorer's value is not supported. The lot 5 EAPP review traces it to a wrongly built column.
- **EEP's fiscal-year sales** are consistent with EDD's calendar figures:
  - 2022 (EDD 616.2): EEP's two overlapping fiscal years are 612.5 and 649.5.
  - 2024 (EDD 515.2): EEP's two overlapping fiscal years are 527.8 and 471.4.
- **Recommendation:** EDD (INSTAD/BCD) as the national series, and EAPP bulletins for comparison. Correct 2024 to 504.9 if the EAPP basis is kept.

### 5.3 Capacity

- Ember thermal: 120-130 MW, against EDD's 123 MW (2018). Consistent.
- Ember wind: 20 MW (2021-2022) and 80 MW (2023-2024), against 0 MW and 60 MW. Ember is wrong on both timing and size.

### 5.4 Tariffs

- Explorer: households USD 0.175/kWh, industry USD 0.14/kWh.
- Official 2025: USD 0.270 for a household on the main domestic tariff at 300 kWh (USD 0.197-0.225 on the social tariffs), and USD 0.186 for Industriel II.
- Both explorer values are too low. Their origin is not documented in the explorer, so the cause of the gap was not traced.

## 6. Open doubts

1. **Two EDD series that do not reconcile.** INSTAD/BCD gives production 2021-2024 of 654-811 GWh. The audited accounts give 545-764 GWh. The 2022 gap is 146 GWh, and the accounts' own growth rate contradicts their 2022 figure. No EDD annual report was found to explain the basis.
2. **2019 imports** are blank in every INSTAD edition, and BCD's 2019 report gives no import figure.
3. **The fuel of "local generation"** in INSTAD/BCD is not stated. It is diesel and fuel oil before September 2023 (EDD site, accounts), and diesel plus wind after.
4. **No peak demand** is published for 2015-2025. EDD's web page gives 65,500 kW, the peak for 2010. EAPP's lot 5 files have no Djibouti peak.
5. **Capacity has no series.** Thermal is 123 MW in 2018 only. It is unknown whether units were retired or added since.
6. **VAT on tariffs.** The grid is marked neither HT nor TTC. The VAT exemption for "la tranche domestique sociale" is not defined. See `DJI_fx_tax.md`.
7. **BCD's 2025 average price drop** (50 to 46.4 FDJ/kWh) has no tariff decision behind it in the communiqués.
8. **EAPP Kenya and Sudan data** are out of scope here. Djibouti has only the Ethiopia link.

## 7. Sources tried without result

- **EDD annual reports or statistics** ("rapport d'activité"): none on www.edd.dj, whose "Médias" page is empty. Python and PowerShell could not reach www.edd.dj (TLS "record layer failure", time-out); WebFetch and the Internet Archive worked.
- **BCD Annual Report 2024**: not on the BCD list. The 2025 report covers 2021-2025.
- **INSTAD yearbook in the "2020" folder** (`Annuaire_Statistique_2021.pdf`): HTTP 403.
- **Journal Officiel**: Arrêté n° 2020-71/PR/MERN and any 2021-2025 tariff arrêté. Not found through the API search.
- **Council of Ministers communiqués 2013-2026**: searched in full for "pointe" (peak) and "puissance installée". Nothing for 2015-2025.
- **Ministry of Energy (MERN) and the energy regulator**: no website with statistics found. The Agence Djiboutienne de Maîtrise de l'Energie is mentioned in communiqués but publishes no data online.
- **Web search** for a 2025 tariff change: only an undated article about a "Tuesday 18 March" decision. 18 March was a Tuesday in 2014 and in 2025. The Council session of 18 March 2014 matches it (Arrêté 2014-285). presidence.dj lists no session on 18 March 2025.

## Exchange rate and taxes (tariff)


All sources accessed 2026-12-20. Saved copies are under `data-source/raw/DJI/` in the repo.

## 1. Exchange rate, 2025

**177.721 DJF per USD**, fixed. The 2025 average equals the peg.

- Banque Centrale de Djibouti (BCD), home page https://banque-centrale.dj/, block "Indicateurs clés":
  - "Taux de change 1 USD = 177.721 DJF".
  - "Djibouti a un régime de caisse d'émission. Le franc Djibouti est rattaché au dollar US par une parité fixe de 177.721 francs Djibouti pour 1 dollar US."
  - Saved as `BCD/bcd_homepage_2026-12-20.html`.
- BCD, "Rapport annuel 2025", chapter 2, PDF p.44 (printed p.33): "la convertibilité du FDJ au taux fixe de 177,72 FDJ pour un dollar américain". Saved as `BCD/Rapport-annuel-2025.pdf`.

## 2. Taxes on electricity

**VAT normal rate: 10%.**

- Code Général des Impôts (CGI), art. 187-1, as amended by Loi n° 82/AN/14/7ème L portant budget initial de l'Etat pour l'exercice 2015, art. 26: "Art.187a1. 1- Les taux de la TVA sont les suivants : 1) Le taux normal de 10 % est applicable à toutes les opérations taxables."
- Journal Officiel, https://www.journalofficiel.dj/texte-juridique/loi-n82-an-14-7eme-l-portant-budget-initial-de-letat-pour-lexercice-2015/. API copy saved as `JO/jo_texte_61935.json`.
- The 2008 VAT law had set 7%: Loi n° 43/AN/08/6ème L, art. 19, saved as `JO/jo_texte_60355.json`.

**Electricity supply is taxable, but the social domestic tranche is exempt.**

- Taxable: the 2008 VAT law lists "la fourniture d'eau, d'électricité, de téléphone et d'énergie thermique" among taxable operations.
- Exempt: CGI art. 176, item 14 (Loi n° 42/AN/08/6ème L portant refonte du Code Général des Impôts): "La tranche domestique sociale de consommation d'électricité à l'exclusion de tout autre frais."
  - Journal Officiel, https://www.journalofficiel.dj/texte-juridique/loi-n42-an-08-6emel-portant-refonte-du-code-generale-des-impots/. Saved as `JO/jo_texte_79019.json`.
  - The 2025 budget law (Loi n° 150/AN/24/9ème L, `JO/jo_texte_191825.json`) amends art. 176-2 (bank operations) but not item 14.
- **Open points:**
  - Neither the law nor EDD defines "la tranche domestique sociale". It could mean the social tariffs (Social 1, 2, 3), or the first tranche of each domestic tariff.
  - The EDD tariff grid does not say whether its prices include VAT: it is marked neither HT nor TTC.
  - No EDD bill or bill example was found to settle this.

No other levy on electricity bills was found.
