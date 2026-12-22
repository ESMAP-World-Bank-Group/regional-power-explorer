# Madagascar (MDG): official electricity statistics 2015-2025

**Decisions in the explorer (21 December 2026), where they differ from the text below:**

- No industry tariff is shown (time-of-use rates only). Capacity stays Ember's, with a note on Ambatovy's coal plant. The Antananarivo peaks are not shown (one grid only). 2025 from INSTAT's dashboard no. 62.


Lot 5 of the Regional Power Explorer data review. All sources accessed 2026-12-20. Units: GWh = million kWh, MW = thousand kW, calendar years.

- Saved documents: `data-source/raw/MDG/` (subfolders `INSTAT`, `ORE`, `JIRAMA`, `COMPACT`, `TAX`, `FX`, `UNSD`, `OTHER`).
  - `MDG_generation.csv`, `MDG_capacity.csv`, `MDG_balance.csv`, `MDG_trade.csv`, `MDG_peak.csv`, `MDG_tariffs.csv`, `MDG_fx_tax.md`;
  - `MDG_unsd_comparison.csv` (UN data, for comparison only).

## 1. Summary

| Block | Coverage | Source | Status |
|---|---|---|---|
| Generation | 2015-2025, every year | JIRAMA via ORE (2015-2017) and INSTAT (2018-2025) | Complete for the JIRAMA grids. Hydro split every year. Non-hydro is one "Thermique" figure (HFO and diesel, plus solar purchases from about 2018). Solar GWh not published nationally after 2017 |
| Coverage of the national total | none | none | No official source covers self-producers, private mini-grids or off-grid solar |
| Capacity | 2023, 2024, 2025 (fragments) | Pacte énergétique national (2024 total 828 MW on JIRAMA grids); JIRAMA recovery plan and semester report (renewable MW) | Partial. No official thermal capacity by year; definitions differ between documents |
| Balance | 2015-2025 | Same as generation; consumption = JIRAMA billed sales | Complete. Losses computed as production minus sales (27 to 34 %) |
| Trade | none | Pacte énergétique: regional integration "Non applicable à Madagascar" | Confirmed: no interconnection |
| Peak | 2016, 2017 | ORE statistics, RIA (Antananarivo grid) only | RIA only; later years are in ORE files that could not be reached |
| Tariffs 2025 | full year | ORE tariff page (JIRAMA grid of 4 June 2021; OPTIMA Business grid of November 2024); JIRAMA recovery plan and semester report for dates in force | Households unchanged all of 2025; industry +16 % from October 2025 |
| FX and taxes | 2025 | IMF ER (BFM daily rates); Code des impôts LFI 2025 | 4,529.75 MGA/USD; VAT 20 %; see `MDG_fx_tax.md` |
| Coal (Ember) | n/a | Ambatovy (company), GEM | A 120 MW captive coal plant exists at the Ambatovy nickel operation (located by GEM at the processing plant near Toamasina). It is outside the JIRAMA statistics; no official generation figure |

**In short.** Ember's hydro matches JIRAMA's to within 8 GWh in every year except 2024. Ember's total is 229 to 832 GWh higher than JIRAMA's. The gap comes from three items:

- Ember's coal (Ambatovy's captive plant, 80 to 510 GWh);
- more oil and solar than JIRAMA reports (97 to 295 GWh);
- bioenergy (20 to 30 GWh).

None of these three items appears in any official Malagasy statistic found. The explorer's "demand" for Madagascar (equal to Ember's generation) is therefore 15 to 30 % above what the national utility produces.

## 2. Definitions

**Coverage: JIRAMA grids only.**

- JIRAMA (Jiro sy Rano Malagasy) is the state water and power utility. It runs the three interconnected grids, plus 115 isolated grids (Pacte énergétique, PDF p.18):
  - RIA, Antananarivo, about 60 % of national consumption (Pacte PDF p.20);
  - RIT, Toamasina;
  - RIF, Fianarantsoa.
- "Production" in the INSTAT table is "somme des productions en électricité de tous les centres d'exploitation d'électricité de la JIRAMA" (TBE n°62, notes, PDF p.41).
  - It includes energy bought from independent producers and from rented gensets. ORE's 2016-2017 files list "PRIVEE - location", "PRIVEE - achat" and "JIRAMA" production separately, and their sum is the total.
  - Checks: the INSTAT monthly totals equal the ORE monthly totals for 2015 and 2017. Each month of 2017 is identical, for example December 2017: 149,163 MWh in both.
- Outside this coverage:
  - self-producers: Ambatovy's coal plant, other mines and industries, sugar mills;
  - more than 200 private mini-grids under ADER (Pacte PDF p.18);
  - off-grid solar.
- I found no official national total that adds these.

**Period.** All series are calendar years. JIRAMA reports by calendar year, and each INSTAT "Cumul jan-déc" row covers all 12 months.

**Generation.** Gross production ("Production brute"), kWh or MWh.

| Source label | CSV fuel | Years |
|---|---|---|
| PRODUCTION HYDRAULIQUE; Production Hydraulique JIRAMA + PRIVEE achat; INSTAT "Hydraulique" | Hydro | 2015-2025 |
| PRODUCTION THERMIQUE; Production Thermique PRIVEE location + PRIVEE achat + JIRAMA | Thermal | 2015-2017 |
| Production Système solaire JIRAMA | Solar | 2016-2017 (under 0.002 GWh) |
| INSTAT "Thermique" | Thermal and other (not split) | 2018-2025 |

- **Thermal is oil.** JIRAMA thermal plants burn heavy fuel oil (HFO) and gas oil (diesel). JIRAMA's 2022 mix shows only "Thermal (HFO) 33 %" and "Thermal (Gasoil) 22 %" besides renewables (Pacte énergétique, Figure 4, PDF p.18, "Source: JIRAMA (2023)"). The sources do not split thermal GWh by fuel, so the CSV keeps "Thermal"; mapping it to "Oil & Other Fossil" is safe.
- **INSTAT "Thermique" includes solar purchases.**
  - INSTAT prints only Total, Hydraulique and Thermique, and Total = Hydraulique + Thermique in every year.
  - Evidence:
    - In 2022 JIRAMA reports hydro 42 % and solar 3 % (Pacte Fig. 4), while INSTAT has hydro 42.5 % and Thermique 57.5 %.
    - In 2025 JIRAMA reports a renewable share of 52.7 % (semester report, PDF p.13) against an INSTAT hydro share of 48.2 %.
    - UNSD's "Solar - main activity" plus "Combustible fuels - main activity" equals INSTAT's Thermique to the GWh in 2021-2025. For example, 2023: 57 + 914 = 971.
  - The solar GWh themselves are not published by a national source found. So the CSV keeps "Thermal and other (not split)".

**Balance.**

- `generation` = JIRAMA production.
- `imports` and `exports` = 0 (no interconnection).
- `consumption` = electricity billed to JIRAMA customers: ORE "TOTAL DES VENTES" and INSTAT "Consommation d'électricité, Total" (households + industries and services + public lighting).
- `losses` = production minus billed consumption, computed here. It includes plant own use, technical losses, theft and unbilled energy.
  - JIRAMA itself publishes "Pertes globales Electricité" of 29 % (2023) and 28 % (2024) (recovery plan, Tableau 2). The computed values are 29.5 % and 28.0 %.
- The explorer's demand (generation + imports - exports) equals generation here.

**Peak.**

- ORE "Pointe à la production", kW, by grid and month. For the RIA (RI TANA) the annual "Cumul" column equals the highest month.
- It is a supply-side maximum. Load shedding, frequent on the RIA, is not added back.
- The "ENSEMBLE JIRAMA" peak is not a coincident system peak: its annual value is above every monthly value. There is no national system.

**Capacity.** Each figure keeps its own definition (see section 4.3). No series is consistent across years.

## 3. Sources

### 3.1 INSTAT, Tableau de bord économique (TBE), Tableau "Evolution mensuelle des production et consommation d'électricité", "Source : JIRAMA"

The live site returns Cloudflare error 522; all files were taken from the Internet Archive and saved in `INSTAT/`. Each January issue gives the 12 months of the past year and a "Cumul jan-déc" row for that year and the year before.

| File | Issue | Table, location | Used for |
|---|---|---|---|
| INSTAT_TBE34_01-2019.pdf | n°34, janvier 2019 | Tableau 11, PDF p.16 | 2017 and 2018 cumul |
| INSTAT_TBE42_01-2021.xlsx | n°42, janvier 2021 | sheet Secteur_réel_3, rows 288-289 | 2019 (and 2020) cumul |
| INSTAT_TBE46_01-2022.xlsx | n°46, janvier 2022 | sheet JIRAMA, rows 30-31 | 2020 cumul |
| INSTAT_TBE50_04-2023.xlsx | n°50, avril 2023 | sheet JIRAMA, rows 30-31 | 2021 and 2022 cumul |
| INSTAT_TBE57_01-2025.xlsx | n°57, janvier 2025 | sheet SortieElec, rows 30-31 | 2023 cumul |
| INSTAT_TBE61_02-2026.xlsx and .pdf | n°61, janvier 2026 | sheet SortieElec, rows 30-31; PDF p.25 | 2024 and 2025 cumul |
| INSTAT_TBE62_04-2026.xlsx and .pdf | n°62, avril 2026 | sheet SortieElec; PDF p.25; notes p.41 | revisions of June-July 2025; definitions |
| INSTAT_TBE22, 26, 30 (PDF), TBE37, 39, 53 (xlsx) | 2016-2024 issues | same table | cross-checks of monthly data |

URL pattern: `https://www.instat.mg/documents/upload/main/INSTAT_TBEnn_mm-yyyy.pdf` (or `.xlsx`). Archived copies are at `https://web.archive.org/web/<timestamp>/` + that URL. The exact timestamps are in each CSV row.

### 3.2 ORE (Office de Régulation de l'Electricité, now ARELEC)

- Site: http://www.ore.mg. It times out from this network. All copies come from the Internet Archive and are saved in `ORE/`.
- "Statistiques d'exploitation par Société, JIRAMA" page (`ore_StatExpl_Jirama.html`). It lists annual PDFs Stat2008 to Stat2025 and "Evolution annuelle de 1987 à 2015". Only some are archived.
  - `JIRAMA-TZ.pdf`: "Evolution annuelle des productions, ventes et nombre d'abonnés", JIRAMA toutes zones, 1987-2015, PDF p.2 (2002-2015 columns). Used for 2015.
  - `Stat2016.pdf` ("2016 (provisoire)", edition April 2017) and `Stat2017.pdf` ("2017 (provisoire)", edition April 2018): "Statistiques de Ventes, Abonnés et Productions JIRAMA", JIRAMA DG/DPS, 116 pages. Monthly and annual production by type, sales and subscribers for "ENSEMBLE JIRAMA" (p.1), "RI TANA" (p.2) and each centre. Used for 2016-2017 generation and the RIA peak.
  - `Stat2014.pdf` (edition May 2015): RIA peak 2014, for reference.
- Tariff page `DonneesTechniques/Tarifs.html`:
  - snapshot of 13 Aug 2022 (`ore_Tarifs_20220813.html`): JIRAMA grid "Juin 2021, en vigueur à partir du 04 Juin 2021";
  - snapshots of 1 Jun 2023 and 16 Jan 2024: preferential tariff for strategic industries, April 2023;
  - snapshot of 17 May 2026 (`ore_Tarifs_20260517.html`): "Tarifs JIRAMA OPTIMA Business : en vigueur à partir de Novembre 2024", years 1 to 3.

### 3.3 JIRAMA (https://www.jirama.mg, reachable; saved in `JIRAMA/`)

- "Plan de redressement financier 2025-2028 JIRAMA", June 2025, signed by MEH, MEF and JIRAMA. `PLAN-DE-REDRESSEMENT-FINANCIER-2025-2028-JIRAMA.pdf`, https://www.jirama.mg/wp-content/uploads/2025/06/PLAN-DE-REDRESSEMENT-FINANCIER-2025-2028-JIRAMA.pdf.
  - Tableau 2, PDF p.12 (printed p.10): losses, renewable capacity.
  - §5.2, PDF p.19 (printed p.17): tariff history and plan.
  - §6.3.6, PDF p.29: hydro plants, 176.3 MW.
- "Rapport semestriel de suivi de la mise en oeuvre du Plan de redressement financier 2025-2028", 19 August 2026. https://www.jirama.mg/wp-content/uploads/2026/08/20260819-Rapport-semestriel-suivi-mise-en-oeuvre-plan-redressement-financier-2025-2028-JIRAMA.pdf.
  - PDF p.8: average tariff 659 Ar/kWh in 2025.
  - p.12: ARELEC and ADER levies.
  - p.13: 2025 production 2,013 GWh, renewable share and capacity.
  - p.16-17: solar MWc.
  - p.18: tariff adjustments in force.
- "FAQ JIRAMA", July 2025 (`FAQ-JIRAMA.pdf`), p.3: "une révision tarifaire pourrait être envisagée à l'avenir". This confirms there was no household increase as of mid-2025.
- Audit reports on the accounts, 2018 and 2020-2024 (`JIRAMA_CAC*.pdf`) and the 2019 financial statements. Financial only, no GWh. The 2023 report (PDF p.12) cites the VAT exemption below 100 kWh.
- "Statistiques de génération d'électricité et consommation de carburant des principaux sites fonctionnant au gasoil", monthly, Sept 2020 to Sept 2021 (`Stat-GO-et-Ey-*.xlsx`). Not used: it covers diesel sites only, and has an error (Sambava's annual thermal production repeats Nosy Be's).

### 3.4 Government of Madagascar

"Pacte énergétique national pour Madagascar" (Mission 300 National Energy Compact), January 2025. https://www.worldbank.org/content/dam/theworldbankgroupasset/document/2026/m300-energy-compacts/Madagascar-M300-AES-Compact.pdf. Saved as `COMPACT/Madagascar-M300-AES-Compact.pdf`; an identical copy came from pseau.org. Pages below are PDF pages; printed page = PDF page - 1.

- p.18: 828 MW installed in 2024, 241 JIRAMA and 587 private; 478 MW available; Figure 4 (2022 mix); 115 isolated grids.
- p.19: about 240 MW hydro; about 50 MWc grid-connected solar.
- p.20: three main grids, RIA about 60 %; "production d'énergie en 2023 ... environ 1 933 GWh".
- p.22: the 828 MW are "sur les réseaux de la JIRAMA".
- p.26: RIA-RIT interconnection project.
- p.30: "Pilier 2 : Intégration régionale (Non applicable à Madagascar)".

The Q1 2026 progress report (`madagascar_mission-300_compact-progress-report_q12026.pdf`) was saved but not used.

### 3.5 Taxes and FX

See `MDG_fx_tax.md`: Code des impôts suivant la LFI 2025 (`TAX/CDI_LFI_2025.pdf`); IMF ER dataset; BFM daily rates.

### 3.6 Coal check (`OTHER/`)

- Ambatovy, "Operations and Facilities" (https://ambatovy.com/en/?p=16388, redirects to /en/operations/operations-components/; `ambatovy_operations-and-facilities.html`): "A coal-fired, steam and electricity generating station, which includes three units rated at 40 megawatts each".
- Global Energy Monitor wiki, "Ambatovy Nickel power station" (`gem_wiki_Ambatovy_Nickel_power_station.html`), third-party:
  - 120 MW, three units, captive power for the nickel operation, imported coal;
  - "completed in 2011"; nickel production halted for a year for COVID-19;
  - "In July 2026 ... reportedly authorized JIRAMA ... to negotiate a power purchase agreement (PPA) with Ambatovy ... surplus energy ... 30-40 MW".

### 3.7 UN Statistics Division (comparison only)

UNdata Energy Statistics Database, electricity, Madagascar (https://data.un.org/Data.aspx?d=EDATA&f=cmID%3aEL%3bcrID%3a450). Saved as `UNSD/UNdata_EDATA_EL_MDG*.html/.csv`; extract in `MDG_unsd_comparison.csv`. Footnote 1 = "Estimate".

## 4. The series

### 4.1 Generation and balance (GWh)

| Year | Hydro | Thermal (2015-17) / Thermal and other (2018-25) | Total | Billed consumption | Losses (computed) | Loss % | Source |
|---|---|---|---|---|---|---|---|
| 2015 | 934.8 | 607.4 | 1,542.2 | 1,025.3 | 517.0 | 33.5 | ORE JIRAMA-TZ |
| 2016 | 885.8 | 765.2 (+ solar 0.002) | 1,651.0 | 1,108.0 | 543.0 | 32.9 | ORE Stat2016 (provisional) |
| 2017 | 783.8 | 917.9 (+ solar 0.0002) | 1,701.6 | 1,146.6 | 555.1 | 32.6 | ORE Stat2017 = INSTAT TBE n°34 |
| 2018 | 968.3 | 828.5 | 1,796.8 | 1,272.7 | 524.1 | 29.2 | INSTAT TBE n°34 |
| 2019 | 886.3 | 973.5 | 1,859.8 | 1,334.7 | 525.1 | 28.2 | INSTAT TBE n°42 |
| 2020 | 817.9 | 1,018.5 | 1,836.4 | 1,333.6 | 502.8 | 27.4 | INSTAT TBE n°46 |
| 2021 | 767.3 | 1,143.3 | 1,910.7 | 1,372.1 | 538.5 | 28.2 | INSTAT TBE n°50 |
| 2022 | 822.5 | 1,111.3 | 1,933.8 | 1,411.5 | 522.3 | 27.0 | INSTAT TBE n°50 |
| 2023 | 982.6 | 970.7 | 1,953.4 | 1,377.7 | 575.6 | 29.5 | INSTAT TBE n°57 |
| 2024 | 950.6 | 1,033.4 | 1,984.0 | 1,429.1 | 554.9 | 28.0 | INSTAT TBE n°61 |
| 2025 | 971.2 | 1,041.8 | 2,013.0 | 1,433.8 | 579.2 | 28.8 | INSTAT TBE n°61 |

The 2016 and 2017 ORE files split thermal and hydro production by who generates:

| Year | Thermal, private rented gensets | Thermal, bought from IPPs | Thermal, JIRAMA plants | Hydro, bought from IPPs | Hydro, JIRAMA plants |
|---|---|---|---|---|---|
| 2016 | 672.8 | 11.7 | 80.7 | 95.5 | 790.3 |
| 2017 | 825.0 | 35.9 | 56.9 | 75.8 | 707.9 |

Notes:

- 2015: hydro + thermal is 0.0015 GWh below the printed total. The 12 INSTAT monthly totals of 2015 (TBE n°26) add up to the same 1,542.2 GWh.
- 2016: the INSTAT monthly data revised later (TBE n°30) add up to 1,651.5 GWh, 0.4 GWh more. No INSTAT annual total for 2016 was found.
- 2018: TBE n°37 later revised 2018 consumption to 1,275.9 GWh, the sum of 12 months.
- 2025: TBE n°62 revised June and July 2025 production (+0.19 GWh). JIRAMA's semester report gives 2,013 GWh.
- The Pacte gives "environ 1 933 GWh" for 2023. That is 20 GWh below INSTAT's 1,953.4, and is probably a typo for INSTAT's 2022 figure (1,933.8). This is not resolved.

### 4.2 Peak, RIA only (MW)

| Year | MW | Month | Source |
|---|---|---|---|
| (2014) | 211.45 | June | ORE Stat2014, p.2, for reference |
| 2016 | 225.22 | September | ORE Stat2016, p.2, RI TANA, "Pointe à la production" |
| 2017 | 231.39 | June | ORE Stat2017, p.2 |

No day or hour is published. No official RIA peak was found for 2018-2025; it is probably in the unreachable ORE files Stat2018 to Stat2025.

### 4.3 Capacity (MW), as published

| Ref. | Item | MW | Source |
|---|---|---|---|
| 2023 | Renewable, private IPPs (hydro + solar) | 121 | Plan de redressement, Tableau 2 |
| 2023 | Renewable financed by the public sector, cumulative | 157 | same |
| 2024 | Renewable, private IPPs | 122 | same |
| 2024 | Renewable, public, cumulative | 157 | same |
| 2024 | Total installed on the JIRAMA grids ("estimée") | 828 (241 JIRAMA, 587 private) | Pacte p.18, p.22 |
| 2024 | Of which available | 478 | Pacte p.18, p.20 |
| 2024 | Hydro ("environ") | 240 | Pacte p.19 |
| 2024 | Grid-connected solar, JIRAMA and private ("environ") | 50 MWc | Pacte p.19 |
| mid-2025 | JIRAMA hydro, 9 plants | 176.3 (157 available) | Plan, PDF p.29 |
| end 2025 | Renewable, public, cumulative | 192.6 | Semester report, p.13 |
| end 2025 | Renewable, IPPs, cumulative | 124 | same |
| 31 Dec 2025 | Solar, IPPs | 60.1 MWc | Semester report, p.17 |

- The JIRAMA documents do not define "public" renewable capacity.
- It stays at 157 MW in 2023-2024, which equals the available JIRAMA hydro. It reaches 192.6 MW at end-2025. JIRAMA hydro (176.3) plus JIRAMA solar (18.5 MWc in mid-2026, report p.16) is 194.8, the mid-2026 value.
- No official thermal capacity by year was found.
- The only total is the 828 MW estimate of 2024, which covers the JIRAMA grids only.

### 4.4 Tariffs 2025

Details in `MDG_tariffs.csv` and `MDG_fx_tax.md`. In brief:

- **Households.** The JIRAMA grid in force from 4 June 2021 ("OPTIMA Résidentiel", applied July 2021) was unchanged throughout 2025. Its blocks, in MGA/kWh, pre-tax:
  - Social (Tarif 10, up to 2.2 kW): 130 up to 50 kWh, then 764.
  - Economique (Tarif 20): 340 / 560 / 764 for the blocks below 130, up to 300 and above 300 kWh.
  - Confort (Tarif 25): 370 / 600 / 909.
  - Super confort (Tarif 40): 440 / 600 / 909.
  - At 300 kWh a month, the energy charge averages 465 to 531 MGA/kWh for the Economique, Confort and Super confort categories. That is 0.103 to 0.117 USD/kWh. It is 658 MGA/kWh (0.145 USD) for Social.
  - The first increase announced is 10 % for Confort and Super confort in October 2026. JIRAMA's August 2026 report says it is still awaiting a date.
- **Industry.** OPTIMA Business grid published by ORE "en vigueur à partir de Novembre 2024", with three time-of-use rates.
  - Year 1 applies to consumption from October 2024 to September 2025. Year 2 (+16 %) applies from October 2025, and JIRAMA confirms it was implemented ("Mise en œuvre effective: Oui").
  - Medium voltage, 600 kW and above, Zone 1: peak / day / night 899 / 375 / 364 MGA/kWh until September 2025, then 1,044 / 436 / 423 MGA/kWh.
- **2025 political events.** The protests of September-October 2025 started over water and power cuts, and the government changed in October 2025. No official document found shows any tariff change linked to them. The October 2025 step for HV/MV customers went ahead as planned.

## 5. Comparison with the explorer (Ember) and trade

### 5.1 Generation (GWh)

The JIRAMA thermal figure includes solar purchases from 2018.

| Year | Ember total | Ember hydro | Ember oil | Ember solar | Ember coal | Ember bio | JIRAMA total | JIRAMA hydro | JIRAMA non-hydro | Ember - JIRAMA | Ember oil+solar - JIRAMA non-hydro | UNSD gross, all plants | UNSD autoproducers |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2015 | 1,771 | 930 | 740 | 1 | 80 | 20 | 1,542.2 | 934.8 | 607.4 | +229 | +134 | 1,787 | 229 (est.) |
| 2016 | 1,881 | 880 | 900 | 1 | 80 | 20 | 1,651.0 | 885.8 | 765.3 | +230 | +136 | 1,904 | 233 (est.) |
| 2017 | 1,962 | 780 | 1,030 | 2 | 120 | 30 | 1,701.6 | 783.8 | 917.9 | +260 | +114 | 1,983 | 260 |
| 2018 | 2,375 | 960 | 890 | 35 | 460 | 30 | 1,796.8 | 968.3 | 828.5 | +578 | +97 | 2,099 | 279 (est.) |
| 2019 | 2,514 | 890 | 1,040 | 84 | 480 | 20 | 1,859.8 | 886.3 | 973.5 | +654 | +150 | 2,178 | 285 (est.) |
| 2020 | 2,240 | 820 | 1,070 | 120 | 210 | 20 | 1,836.4 | 817.9 | 1,018.5 | +404 | +172 | 2,167 | 298 (est.) |
| 2021 | 2,642 | 770 | 1,220 | 152 | 470 | 30 | 1,910.7 | 767.3 | 1,143.3 | +731 | +229 | 2,245 | 334 (est.) |
| 2022 | 2,766 | 820 | 1,200 | 206 | 510 | 30 | 1,933.8 | 822.5 | 1,111.3 | +832 | +295 | 2,274 | 340 (est.) |
| 2023 | 2,684 | 980 | 880 | 284 | 510 | 30 | 1,953.4 | 982.6 | 970.7 | +731 | +193 | 2,299 | 345 (est.) |
| 2024 | 2,710 | 900 | 900 | 380 | 500 | 30 | 1,984.0 | 950.6 | 1,033.4 | +726 | +247 | 2,331 | 349 (est.) |
| 2025 | none | | | | | | 2,013.0 | 971.2 | 1,041.8 | | | 2,333 (est.) | 350 (est.) |

What the sources allow us to say:

- **Hydro.** Ember equals JIRAMA hydro within 8 GWh in 2015-2023, so Ember (or its source) uses JIRAMA data. In 2024 Ember has 900 against 950.6 (-51 GWh). UNSD has 948 for 2024, so Ember's 2024 value looks like an early or rounded estimate.
- **Coal (80 to 510 GWh).**
  - No coal appears in any JIRAMA, ORE or INSTAT series, nor in JIRAMA's 2022 mix.
  - The only coal plant found is Ambatovy's captive 120 MW plant. The company lists "a coal-fired, steam and electricity generating station, which includes three units rated at 40 megawatts each" among its industrial facilities. GEM places it at the processing plant near Toamasina and says it was completed in 2011.
  - Ember's coal tracks Ambatovy's activity: low in 2015-2017 during ramp-up, 460-510 GWh from 2018, 210 GWh in 2020 when Ambatovy stopped for COVID-19.
  - It is self-generation for the mine and is not counted in the national utility statistics. The Pacte's 828 MW is "on the JIRAMA grids" and so excludes it.
  - Whether part of its output reached JIRAMA in 2015-2025 is not documented. The only mention of a sale is a 2026 PPA negotiation (GEM, citing press).
  - No official figure for its generation was found.
- **Oil and solar.**
  - Ember's oil plus solar exceeds JIRAMA's non-hydro total by 97 to 295 GWh.
  - Ember's solar alone (284 GWh in 2023, 380 in 2024) is 5 to 7 times UNSD's main-activity solar (57 and 82 GWh). With about 50 MWc grid-connected in 2024 (Pacte), grid solar cannot reach 380 GWh. Ember's solar most likely includes off-grid and captive systems.
  - In 2023 Ember's oil (880) is below UNSD's main-activity combustible figure (914), while its solar is far above. The split between oil and solar in Ember does not match the utility's.
- **Bioenergy** (20-30 GWh): probably sugar mills' bagasse. No official source found.
- **Demand.** The explorer shows Ember demand = Ember generation (1,771 to 2,766 GWh). JIRAMA's production is 1,542 to 2,013 GWh, and its billed consumption is 1,025 to 1,434 GWh.
- **UNSD** sits between the two (2,299 GWh in 2023). It adds estimated autoproducer generation (229-350 GWh, flagged "Estimate") to a main-activity total close to JIRAMA's.

### 5.2 Capacity

- Ember shows 670 MW (2015) to 870 MW (2023-2024): coal 120, oil 390-500, hydro 160-190, solar 0-60.
- The Pacte's 828 MW (2024, JIRAMA grids) excludes Ambatovy's coal. Ember's non-coal total for 2024 is 750 MW.
- Ember's hydro (190 MW) is below the Pacte's "environ 240 MW". It is also below JIRAMA's own 176.3 MW plus the IPP hydro implied by the JIRAMA figures.
- Ember's solar (60 MW) is close to the Pacte's "environ 50 MWc".

### 5.3 Trade and EAPP

- Madagascar is not in the EAPP data and has no interconnection.
- The explorer's `trade/MDG.json` already says "status: none". Its source field reads "SAPP / national grid review". I suggest citing the Pacte énergétique (PDF p.30, regional integration "Non applicable à Madagascar") instead.
- Its description of the separate grids matches the Pacte. Even internally, RIA and RIT are not yet linked; PRIRTEM is a project.

### 5.4 Tariffs

The explorer shows res 0.13 and ind 0.105 USD/kWh (year 2023, unsourced). See `MDG_fx_tax.md` section 3 for the 2025 values in USD.

## 6. Open doubts

1. **The most detailed source is out of reach.**
   - ORE's annual files Stat2018 to Stat2025 are listed on its statistics page. They would give 2018-2025 production by type (rented, IPP, JIRAMA, solar) and the RIA peak.
   - ore.mg times out from the World Bank network. The Internet Archive holds only Stat2014, 2016, 2017 and JIRAMA-TZ. Archiving new captures requires a login.
   - Downloading them from another network, or asking ARELEC/ORE, would fill the solar split and the peak.
2. **Solar GWh 2018-2025** is inside INSTAT's "Thermique". UNSD has a split (main-activity solar 23 to 82 GWh) that adds up exactly with INSTAT for 2021-2025, but UNSD does not say where it comes from. For 2018-2020 UNSD's main-activity total exceeds JIRAMA's by the solar amount, which suggests a different treatment. Not resolved.
3. **No official national total.** Self-producers, mini-grids and off-grid solar are not covered by any official source found. Ambatovy's coal output is the largest missing item.
4. **ORE 2016 and 2017 are marked "provisoire".** INSTAT's later monthly data revise 2016 by +0.4 GWh. 2017 is identical.
5. **Capacity definitions.** "Public" renewable capacity is 157 MW in 2023-2024 and 192.6 MW at end-2025, but JIRAMA hydro is 176.3 MW installed (157 available). These may mix installed and available capacity. The Pacte's 828 MW is an estimate. No thermal capacity series exists.
6. **Peak** is supply-side and RIA only. During load shedding (RIA deficits of about 27 to 45 MW were reported in the press for late 2025) the true demand is higher.
7. **Tariffs.**
   - The ORE page does not say whether rates are pre-tax.
   - Zone definitions and time-of-use hours for OPTIMA Business are not given.
   - The ORE tariff list has an entry "Janvier 2023" whose content was never archived. The JIRAMA recovery plan lists only the July 2021 and July 2022 adjustments before October 2024, so it is unlikely to concern households, but this is not verified.
   - The VAT exemption "jusqu'à concurrence de 100Kwh" can be read as the first 100 kWh exempt or as households under 100 kWh exempt.
8. **FX.** BFM's site does not resolve from here. The IMF value (4,529.75) reproduces BFM's daily MID rates to 0.02 MGA, but it is not a BFM publication.
9. **Pacte 2023 production** "environ 1 933 GWh" vs INSTAT 1,953.4 GWh. The INSTAT figure is used.

## 7. Sources tried without result

- **ORE (ore.mg).**
  - The live site gives ECONNREFUSED on https and a timeout on http.
  - Internet Archive: no copies of Stat2015, Stat2018-Stat2025, RIA.pdf, or the TarifsAppliques pages Jirama2021Juin, Jirama2023Janvier, Jirama2023Avril and Jirama2024Novembre.
  - Save Page Now requires a login.
  - `SynoptiqueParcProduction.xlsm` (archived 2017) lists plants by region with no clear reference date. Saved, not used.
- **INSTAT live site** (instat.mg): Cloudflare 522. All issues were taken from the Internet Archive.
- **Banky Foiben'i Madagasikara** (www.banky-foibe.mg): DNS failure. banque-centrale.mg shows a default hosting page. Archived pages of the BFM site are JavaScript shells without data, except the rate endpoint.
- **DGI** (impots.mg): DNS failure. The Internet Archive copy was used.
- **Ministère de l'Energie et des Hydrocarbures**: no statistics or energy balance found online.
- **IMF Selected Issues Paper "The Electricity Sector and Jirama"** (SIPEA2025026, 2025): the PDF returns 403. Its figures are known only from search snippets: 1,953 GWh in 2023, 718 MW installed in 2023 (53 % fossil, 33 % hydro, 14 % solar), mix 54 % HFO and diesel in 2021. Not used.
- **ESMAP RISE library**, "Madagascar_Tarif_Jirama-06-2021.pdf": 403.
- **JIRAMA**: no annual activity report or statistical yearbook on jirama.mg. The audit reports are financial only.
- **Press** (L'Express de Madagascar, Midi Madagasikara via allAfrica): RIA evening peak need of 270 MW (October 2026) and supply deficits. Press is not an official source; not used for data.

## Exchange rate and taxes (tariff)


All sources accessed 2026-12-20. Saved copies are under `data-source/raw/MDG/` (subfolders `FX`, `TAX`, `ORE`, `JIRAMA`).

## 1. Exchange rate, calendar 2025

**4,529.75 MGA per USD**, average of 2025.

- Source used: IMF, Exchange Rates dataset (IMF.STA ER 4.0.1, the IFS exchange-rate series), series `MDG.XDC_USD.PA_RT.A` (national currency per US dollar, period average, annual), 2025.
  - URL: https://api.imf.org/external/sdmx/2.1/data/IMF.STA,ER,4.0.1/MDG.XDC_USD.PA_RT+EOP_RT.A+M?startPeriod=2024-01
  - Saved as `FX/IMF_ER_MDG_XDC_USD_2024-2025.xml`.
  - The file gives 2024 = 4,525.42 and 2025 = 4,529.75 (period average); end of 2025 = 4,575.39. It flags the values as derived (`DERIVATION_TYPE="R"`, reciprocal of the USD per MGA series).
- **The central bank's own page could not be read.** Banky Foiben'i Madagasikara (BFM) publishes its daily reference rates (MID) at www.banky-foibe.mg, but the domain does not resolve from this network. I found no BFM publication with an annual 2025 average.
- Cross-check against BFM's daily rates:
  - BFM's rate endpoint `https://www.banky-foibe.mg/admin/wp-json/bfm/cours_devises` (Internet Archive copy of 7 October 2025, saved as `FX/bfm_cours_devises_20251007_wayback.json`) gives the USD MID rate for 8 September to 7 October 2025, for example 4,464.88 on 8 September and 4,464.64 on 7 October.
  - A third-party mirror of the same BFM series (frankfurter.dev, `https://api.frankfurter.dev/v2/rates.csv?base=mga&providers=bfm&from=2025-01-01&to=2025-12-31`, saved as `FX/frankfurter_bfm_mga_2025_daily.csv`) has 246 BFM business days in 2025. It matches the archived BFM values to within 0.1 MGA.
  - Computed here from that mirror: mean of the 246 daily values = 4,529.48; mean of the 12 monthly means = 4,529.75. The 12 monthly means equal the IMF monthly averages to within 0.02 MGA (January 4,684.78, July 4,421.84, December 4,511.54). So the IMF annual figure is the average of BFM's daily MID rate.
- INSTAT's Tableau de bord économique also has a "TAUX DE CHANGE MOYEN, Parité Ariary/USD" row (Tableau 31, sheet `SortieMoney`). In the 2026 issues (n°61 and n°62) that table stops at October 2024, so it does not cover 2025.

## 2. Taxes on electricity in 2025

Legal source: Direction Générale des Impôts, "Code des impôts suivant la loi de finances 2025" (Loi n° 2024-025 portant loi de finances pour 2025). Copy: `https://www.impots.mg/explorer?path=/legislation/Codes%20et%20Manuels/CDI%20_%20LFI%202025.pdf`. impots.mg does not resolve from this network. I read the Internet Archive copy of 18 October 2025 (`https://web.archive.org/web/20251018123232/...CDI%20_%20LFI%202025.pdf`), saved as `TAX/CDI_LFI_2025.pdf`. The printed page numbers equal the PDF page numbers.

**VAT (TVA): 20 %.**

- Art. 06.01.12 (p.116): "Le taux normal de la Taxe sur la Valeur Ajoutée est fixé à 20p.100."
- Art. 06.01.06 6° (p.111-112). Exempt: "La consommation d'eau et d'électricité des particuliers pour leur usage domestique jusqu'à concurrence respectivement de 10m3 pour l'eau et 100Kwh pour l'électricité".
  - Read literally, the first 100 kWh a month of a household's domestic consumption are exempt.
  - JIRAMA's auditor reads it as exempting "consommation d'électricité moins de 100Kwh". Source: Mazars Fivoarana, report on JIRAMA's 2023 accounts, PDF p.12, `JIRAMA/JIRAMA_CAC_2023_RP_26mars25-signe.pdf`.
  - Under that reading, a household using 300 kWh would pay VAT on its whole bill. The Code does not settle which reading applies.

**Communal tax on electricity ("taxe sur l'eau et/ou l'électricité").** Livre II, Titre X, art. 10.10.01 to 10.10.05, p.160.

- It is levied for the commune's budget, on all subscribers of the water and electricity company.
- Base: "le montant hors taxe des consommations facturées".
- Rate: "10 p. 100 du tarif moyen hors taxe de la catégorie tarifaire considérée".
- Art. 10.10.01 "authorises" the tax. It applies where the commune levies it, and must appear as a separate line on the bill (art. 10.10.05).

**Do the published tariffs include taxes?**

- The ORE tariff tables do not say.
- INSTAT defines JIRAMA's average price as "prix moyen hors taxes des ventes" (TBE n°62, notes, PDF p.41).
- The Code treats VAT and the communal tax as separate amounts added to the pre-tax bill.
- So the tariffs in `MDG_tariffs.csv` are taken as pre-tax. This is not confirmed by the regulator's page.

**Other charges in the tariff itself** (not taxes): "Redevance" (MGA/month) for every category, and "Prime fixe" (MGA/kW/month) for all categories except Social.

- JIRAMA also pays an "ARELEC Redevance" and an "ADER Redevance" (3.67 and 6.96 billion MGA for 2025). Source: JIRAMA semester report of 19 August 2026, PDF p.12.
- No separate bill line for these two payments is documented.

No change to these tax rules during 2025 was found.

## 3. 2025 tariffs in USD (conversion only, 4,529.75 MGA/USD)

Pre-tax energy rates, fixed charges left out.

| Customer | Period in 2025 | MGA/kWh | USD/kWh |
|---|---|---|---|
| Household Social (Tarif 10), first 50 kWh / above 50 kWh | all year | 130 / 764 | 0.0287 / 0.1687 |
| Household Economique (Tarif 20), T1 / T2 / T3 | all year | 340 / 560 / 764 | 0.0751 / 0.1236 / 0.1687 |
| Household Confort (Tarif 25), T1 / T2 / T3 | all year | 370 / 600 / 909 | 0.0817 / 0.1325 / 0.2007 |
| Household Super confort (Tarif 40), T1 / T2 / T3 | all year | 440 / 600 / 909 | 0.0971 / 0.1325 / 0.2007 |
| Industry, OPTIMA Business MT PS >= 600 kW, Zone 1: peak / day / night | Jan-Sep (Année 1) | 899 / 375 / 364 | 0.1985 / 0.0828 / 0.0804 |
| same, Zone 1 | Oct-Dec (Année 2) | 1,044 / 436 / 423 | 0.2305 / 0.0963 / 0.0934 |
| same, Zone 2 | Jan-Sep (Année 1) | 1,011 / 589 / 660 | 0.2232 / 0.1300 / 0.1457 |
| same, Zone 2 | Oct-Dec (Année 2) | 1,174 / 684 / 767 | 0.2592 / 0.1510 / 0.1693 |
| Industry, OPTIMA Business Haute Tension | Jan-Sep (Année 1) | 898 / 336 / 273 | 0.1982 / 0.0742 / 0.0603 |
| same | Oct-Dec (Année 2) | 1,043 / 391 / 317 | 0.2303 / 0.0863 / 0.0700 |

A household using 300 kWh a month falls in the second block (T2, up to 300 kWh) of the Economique, Confort and Super confort categories. These are the energy-only charges, computed here from the published blocks, before taxes and without the fixed charges:

| Category | First block | Second block | Energy charge for 300 kWh (MGA) | MGA/kWh | USD/kWh |
|---|---|---|---|---|---|
| Social (Tarif 10, PS <= 2.2 kW) | 50 kWh x 130 | 250 kWh x 764 | 197,500 | 658.3 | 0.1453 |
| Economique (Tarif 20, PS <= 3.3 kW) | 130 kWh x 340 | 170 kWh x 560 | 139,400 | 464.7 | 0.1026 |
| Confort (Tarif 25, PS <= 6.6 kW) | 130 kWh x 370 | 170 kWh x 600 | 150,100 | 500.3 | 0.1105 |
| Super confort (Tarif 40, PS > 6.6 kW) | 130 kWh x 440 | 170 kWh x 600 | 159,200 | 530.7 | 0.1172 |

Notes on the table:

- The Economique first block is printed "T1 <130 kWh"; the other categories print "T1<=130kWh".
- Which category a household uses depends on its subscribed power (PS), not on its consumption.
- The time-of-use hours for the industrial peak, day and night rates are not given on the ORE page.

The explorer currently shows res 0.13 and ind 0.105 USD/kWh for Madagascar. Its year is 2023 and it has no source.

- 0.13 is close to the Confort and Super confort second-block rate (0.1325).
- 0.105 lies between the industrial day and night rates and the peak rate.
