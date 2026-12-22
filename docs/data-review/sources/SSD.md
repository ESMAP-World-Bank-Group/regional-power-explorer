# South Sudan (SSD): data review, lot 5

**Decisions in the explorer (21 December 2026), where they differ from the text below:**

- Generation: UNSD 2015-2022, oil-field own-use plants included. Capacity removed: the national snapshots conflict and Ember's shows solar before the first grid plant. The trade file is removed: the Renk link exists but no flow is published.
- Tariff: JEDCO's rate for households above 100 kWh and its industrial rate, April-December 2025 weighted by days.


Access date for every link: 2026-12-20. All saved files are under `data-source/raw/SSD/` in the repo (gitignored).

## 1. Summary

| Block | Coverage | Source | Status |
|---|---|---|---|
| Generation | 2015-2024, calendar years, Thermal and Solar | UN Statistics Division energy database (international compilation, tier 3) | No national or EAPP series exists. UNSD is the last resort. A few 2023-2024 parts are flagged as UNSD estimates. |
| Capacity | Q4 2023 (EAPP), early 2023 (World Bank), year end 2024 solar (UNSD) | EAPP country return as shown on the EAPP website (regional); World Bank appraisal document (other); UNSD | Snapshots only, and they conflict. No series. All other UNSD capacity values are estimates and are not used. |
| Balance | 2015-2024: generation, final consumption, losses | UNSD | No imports or exports reported anywhere. UNSD 2024 consumption exceeds supply. |
| Trade | None | None | No published flow. A 220 kV line from Sudan supplies Renk. The explorer's "no interconnection" note is wrong. Header-only CSV. |
| Peak | None | None | No peak published by an operator. Header-only CSV. |
| Tariffs | 2025: April to October, and from 1 November | Press reports of JEDCO notices and of the Republican Order of 26 Sep 2025 | No tariff schedule is published by JEDCO or the ministry. Rates for January to March 2025 not found. |
| Exchange rate | Q1 2025 only | Bank of South Sudan | No 2025 annual average published. Tariffs are in USD, so not needed. |
| Taxes | 2025 | Taxation (Amendment) Act 2012; Draft Finance Bill FY2025/26; SSRA statements | No VAT in 2025. Sales tax does not list electricity. Whether bills carry any tax is not stated. |

## 2. Definitions

- **Generation (UNSD).** "Electricity - Gross production". It covers all plants, including autoproducers such as the oil-field plants (Paloch). It is not the Juba grid only.
- **Thermal.** UNSD reports "From combustible fuels" without a fuel split. South Sudan's plants burn diesel, HFO or crude oil, but the source does not say so. So the CSV uses Thermal, not Oil & Other Fossil.
- **Main activity and autoproducer.** UNSD splits each fuel into "Main activity" (public supply) and "Autoproducer" (own use, for example oil fields). The CSV gives their sum and names both parts in the source text.
- **Consumption (UNSD).** "Electricity - Final energy consumption". Losses are "Electricity - Losses". Own use of plants is in the source text.
- **Capacity.** UNSD: net installed capacity at year end. EAPP: "installed = effective" as reported by the country for 2023. World Bank: "installed", with an operational subset.
- **Explorer demand.** Generation plus imports minus exports. No source reports imports, so it cannot be completed.
- **Tariffs.** JEDCO (Juba Electricity Distribution Company) serves Juba only. Its rates are in US dollars per kWh. The household tariff has two blocks: up to 100 kWh a month and above 100 kWh a month. No source says if the blocks apply to successive slices or to the whole bill.

## 3. Sources

### Used for values

1. **UN Statistics Division, Energy Statistics Database (UNdata EDATA), South Sudan.**
   - Electricity balance: https://data.un.org/Data.aspx?d=EDATA&f=cmID%3aEL%3bcrID%3a728
   - Capacity: https://data.un.org/Data.aspx?d=EDATA&f=cmID%3aEC%3bcrID%3a728
   - Footnote "1" means "Estimate".
   - Saved: `UNdata/UNdata_EDATA_EL_SSD.csv`, `UNdata/UNdata_EDATA_EC_SSD.csv` and the HTML pages.
2. **EAPP General Secretariat, country page "South Sudan Electricity System and Utilities"** (site built 19 Dec 2026). Table "Installed capacity", row "259 MW, EAPP return: 213.3 thermal + 46 PV (installed = effective), 2023". It cites "EAPP total Energy and Peak Demand for 2023 (country returns workbook)", sheet "Intalled & Effective Gen. Capac", rows 83-90. The workbook is not published as a file. The page shows peak demand as "- MW".
   - https://eappool.org/members/country.php?c=ssd
   - Saved: `EAPP/EAPP_country_ssd.html` (also `EAPP_utility_jedco.html`, `EAPP_utility_ssec.html`).
3. **EAPP, Quarterly Bulletin Issue #5 (June 2023)**, Annex 1 "EAPP Region - Existing Interconnection Lines", Table 5, PDF p.18 (printed "Page 18 of 19"), row 14: "Sudan-South Sudan, 12 MW, 2011, AC, 220 kV".
   - https://eappool.org/library/files/bulletin-05.pdf
   - Saved by the Sudan review: `data-source/raw/SDN/EAPP/EAPP_bulletin-05.pdf`.
4. **EAPP, Power Balance Statement 2023** (base year 2023, published March 2025). Table 1 "Existing and planned cross-border transmission capacity within EAPP", PDF p.6-7 (printed p.6-7), row 30 "SDN SSD 200" MW for every year 2024-2030, and row 33 "UGA SSD 600" for 2029-2030. Page 4 says South Sudan is not included in the balance for lack of information. Page 31 says South Sudan has a weakly interconnected grid.
   - https://eappool.org/library/files/pbs-2023.pdf
   - Saved by the Sudan review: `data-source/raw/SDN/EAPP/EAPP_pbs-2023.pdf`.
5. **World Bank, Project Appraisal Document PAD5214, South Sudan Energy Sector Access and Institutional Strengthening Project (P178891), 3 April 2023.**
   - Para. 12, PDF p.19 (printed p.13): installed capacity about 103 MW, all thermal; about 76.5 MW operational; about 34.5 MW for the public; 42 MW captive at the Paloch oil field. Imports "a small amount" from Sudan "through a 32 MW/220 kV interconnector in Upper Nile State" to the Renk substation.
   - Para. 14, PDF p.20 (printed p.14): "Peak demand in the Juba grid dropped from 30 MW to a low of around 20 MW in May 2022 (but slightly recovered to around 25 MW since then)." Average tariff US¢40 per kWh.
   - https://documents1.worldbank.org/curated/en/099040523172534919/pdf/BOSIB13c065209016192d21eff384787700.pdf
   - Saved: `WB/WB_P178891_PAD_2023-04.pdf`.
6. **Press reports of JEDCO notices and of the Republican Order** (no official text online):
   - Eye Radio, "JEDCO announces trial tariff reduction across customer categories", 1 Apr 2025. https://www.eyeradio.org/jedco-announces-trial-tariff-reduction-across-customer-categories/ (`news/eyeradio_jedco_trial_tariff_reduction.html`)
   - Sudans Post, "JEDCO announces 13% electricity tariff reduction", 9 Apr 2025 (rates after the cut). https://www.sudanspost.com/jedco-announces-13-electricity-tariff-reduction/ (`news/sudanspost_jedco_13pct_reduction.html`)
   - Sudans Post, "Ezra Group reduces electricity tariff by 13 percent", 14 Apr 2025 (the cut is a discount on Ezra's thermal tariff to JEDCO). https://www.sudanspost.com/ezra-group-reduces-electricity-tariff-by-13-percent/ (`news/sudanspost_ezra_13pct_2025-04-14.html`)
   - Radio Tamazuj, "Kiir orders cut to Juba's electricity tariffs", 26 Sep 2025. https://www.radiotamazuj.org/en/news/article/south-sudans-kiir-orders-cut-to-jubas-electricity-tariffs (`news/radiotamazuj_kiir_orders_tariff_cut.html`)
   - Sudans Post, "Kiir slashes JEDCO tariffs, orders restructuring to make power affordable", 27 Sep 2025 (full list of rates and fees). https://www.sudanspost.com/kiir-slashes-jedco-tariffs-orders-restructuring-to-make-power-affordable/ (`news/sudanspost_kiir_slashes_jedco_tariffs.html`)
   - Eye Radio, "What Kiir's order means for your electricity costs in Juba", 27 Sep 2025 (table of old and new rates). https://www.eyeradio.org/what-kiirs-order-means-for-your-electricity-costs-in-juba/ (`news/eyeradio_what_kiirs_order_means.html`)
   - Sudans Post, "Kiir faces pushback from Ezra on power tariffs", 2 Oct 2025 (quotes the order). https://www.sudanspost.com/kiir-faces-pushback-from-ezra-on-power-tariffs/ (`news/sudanspost_kiir_pushback_ezra.html`)
   - Eye Radio, "Ezra bows to Presidential Order, power rates to drop November 1", 3 Oct 2025. https://www.eyeradio.org/ezra-bows-to-presidential-order-power-rates-to-drop-november-1/ (`news/eyeradio_ezra_bows_nov1.html`)
   - Eye Radio, "JEDCO's scheduled tariff reduction date takes effect", 1 Nov 2025. https://eyeradio.org/?p=156926 (`news/eyeradio_jedco_scheduled_reduction_takes_effect.html`)
   - One Citizen Daily, "JEDCO: Heeds to tariffs' reduction", 3 Nov 2025 (quotes JEDCO: "implementation of the Electricity tariff Reduction, effective November 1, 2025"). https://www.onecitizendaily.com/?p=40904 (`news/onecitizendaily_jedco_heeds_tariff_reduction_2025-11-03.html`)
   - Eye Radio, "Energy Minister: Power tariff cuts underway following presidential directive", 26 May 2026. https://www.eyeradio.org/energy-minister-power-tariff-cuts-underway-following-presidential-directive/ (`news/eyeradio_minister_tariff_cuts_underway.html`)
7. **Ministry of Finance and Planning, Draft Finance Bill FY 2025/2026** (posted December 2025). Schedule 14 "South Sudan Electricity Authority (SSEA)", PDF p.96 (printed p.95). Sales tax rates, PDF p.40 (printed p.39). Chapter 24, PDF p.26 (printed p.25).
   - https://mofp.gov.ss/wp-content/uploads/2025/12/Draft-Finance-Bill-2025-2026.pdf (ministry site timed out; read through web.archive.org)
   - Saved: `MoFP/Draft-Finance-Bill-2025-2026.pdf`.
8. **Tax law and FX documents** listed in `SSD_fx_tax.md`: Taxation (Amendment) Act 2012, Taxation Act 2009, KPMG alert on the Financial Act 2024/25, BoSS Macroeconomic Review Report Q1 2025, IMF exchange rate series, NBS foreign exchange page, SSRA statements on VAT. Saved under `MoFP/`, `FX/` and `news/`.

### Used for context only (no value in the CSVs)

9. **World Bank, South Sudan Electricity Sector Diagnostic, DRAFT, December 2021** (ESMAP RISE library). https://rise.esmap.org/data/files/library/south-sudan/Electricity%20Access/South%20Sudan_Electricity%20Sector%20Diagnostic_2021.pdf (direct link refused; read through web.archive.org). Saved: `WB/ESMAP_SouthSudan_Electricity_Sector_Diagnostic_2021.pdf`.
   - Table 4.1, PDF p.20 (printed p.12), from a 2018 "South Sudan Electric Power Development" presentation: Juba (Ezra) diesel 33 MW (2019); Renk interconnector substation 32 MW (2007); Paloch diesel 42 MW (2006); Bor 1.5 MW; other town plants non-operational. Total installed 141 MW, operational 108.5 MW, serving the public 66.5 MW. Note that this total counts the Renk interconnector as capacity.
   - Section 4.1, PDF p.20 (printed p.12): "A substation in Renk (220/11/0.415kV) which receives 32MW of power from an interconnector with Sudan". SSEC is in arrears on payments to Sudan. Section 3.1, PDF p.12 (printed p.4): the only operational SSEC facility is "the 30MW substation at Renk".
   - Table 4.4, PDF p.22-23 (printed p.14-15): "Rabak (Sudan) - Renk (South Sudan) - Malakal, 220kV, 320km ... Operational since 2007 to Renk".
   - PDF p.27 (printed p.19): "In 2020, 115 GWh were generated at the Ezra plant". JEDCO losses 6% (Table 4.8, 2021).
   - Table 4.6, PDF p.25 (printed p.17): about 700 SSEC customers in Renk.
   - Table 5.1, PDF p.30 (printed p.22): national production 2013-2018 taken from the IEA, not from a national source.
10. **Ezra Group press release**, "Ezra Group powers ahead with renewable energy in South Sudan", Zawya, 27 Jan 2025: 20 MW solar plant and 14 MWh battery launched at Gondokoro; it supplies 19% of the energy JEDCO distributes. https://www.zawya.com/en/press-release/companies-news/ezra-group-powers-ahead-with-renewable-energy-in-south-sudan-fejllcj9 (`news/zawya_ezra_group_solar_press_release.html`)
11. **Eye Radio, "S.Sudan makes strides in green energy as govt solar-powers Juba", 19 Jan 2025.** The Minister of Energy and Dams called it "the first grid-type solar PV plant". https://www.eyeradio.org/s-sudan-makes-strides-in-green-energy-as-govt-solar-powers-juba/ (`news/eyeradio_govt_solar_powers_juba.html`)
12. **Eye Radio, "Energy minister urges EZRA to expand power supply in Juba", 23 Jan 2026**, and **Sudans Post, "Juba power outages to end 'soon'...", 24 Jan 2026**: the Ezra facility "is currently generating 79 megawatts", 21 MW more planned. https://www.eyeradio.org/energy-minister-urges-ezra-to-expand-power-supply-in-juba/ and https://www.sudanspost.com/juba-power-outages-to-end-soon-says-energy-minister-after-ezra-group-inspection/ (`news/eyeradio_minister_urges_ezra_79MW.html`, `news/sudanspost_ezra_inspection_79MW.html`)
13. **Renk supply reports (Eye Radio):** "Renk restores Sudan-supplied power after two-week blackout", 23 Jan 2025; "Renk reports second power blackout in one month", 20 Feb 2025 (Renk pays "an annual electricity consumption fee of $7,000" to Sudan); "Electricity restored to Renk's Al-Ma'sara after year-long outage", 22 Mar 2026 (Renk is "the only town in South Sudan connected to the public power grid from the Sudan Ad-Damazin electrification project"). Saved as `news/eyeradio_renk_*.html`.
14. **Nile Basin Initiative (NELSAP-CU), South Sudan-Uganda Power Interconnection Project briefs**, v.4 (July 2025) and Final (June 2026), p.2: 400 kV double circuit, 300.5 km (149 km in South Sudan), designed for up to 2,000 MW. https://nilebasin.org/sites/default/files/2026-06/SUPIP%20Project%20Brief%20Final.pdf (`NBI/`)
15. **National Bureau of Statistics, trade data 2022, 2023, 2024** (monthly customs records by HS code and partner). https://www.nbs.gov.ss/statistics/Trade_Statistics.php . No HS 2716 (electrical energy) line in any year. Saved: `NBS/SS_Trade_Data_01_12_2022.xlsx` (and 2023, 2024).
16. **JEDCO website**, home and FAQ pages, and its WordPress page list: no tariff page. https://www.jedcopower.com/ (`JEDCO/`)
17. **I-TRACK Foundation, Country Assessment Report South Sudan (2025)**: 258 MW (212 thermal, 46 solar), an estimate citing the IEA and AFSIA. Not official; not used. https://www.trackingstandard.org/wp-content/uploads/ITSF_CountryAssessmentReport_South-Sudan_EPP_2025_PUBLIC.pdf (`other/`)
18. **One Citizen Daily, "Traders urges gov't to revise power tariffs", 5 Oct 2024**: a ministry director says current tariffs were "passed by the National Parliament back in 2018". https://www.onecitizendaily.com/?p=29334 (`news/onecitizendaily_traders_urge_tariff_revision_2024-10-05.html`)

## 4. The series

### Generation, GWh, calendar year (UNSD, tier 3)

| Year | Thermal (main + auto) | Solar (main + auto) | Total gross production | Flags |
|---|---|---|---|---|
| 2015 | 576 (245 + 331) | 2 (1 + 1) | 578 | none |
| 2016 | 519 (220 + 299) | 2 (1 + 1) | 521 | none |
| 2017 | 539 (502 + 37) | 3 (1 + 2) | 542 | none |
| 2018 | 538 (495 + 43) | 10 (5 + 5) | 548 | none |
| 2019 | 546 (503 + 43) | 11 (5 + 6) | 557 | none |
| 2020 | 547 (503 + 44) | 11 (5 + 6) | 558 | none |
| 2021 | 549 (503 + 46) | 17 (8 + 9) | 566 | none |
| 2022 | 503 (458 + 45) | 35 (11 + 24) | 538 | none |
| 2023 | 691 (623 + 68) | not given (main 9; autoproducer 20 is an estimate) | 719 | autoproducer solar estimated |
| 2024 | not given (main 575; autoproducer 68 is an estimate) | not given (main 28; autoproducer 20 is an estimate) | 692 | autoproducer thermal and solar estimated |

Thermal and Solar are sums computed here from the published parts. The total is published. Parts may not add exactly to the total because of rounding. Where one part is flagged as an estimate, the sum is not given and the CSV has no row (2023 solar, 2024 thermal and solar). The 2023 and 2024 totals are not flagged by UNSD, but they contain the estimated parts.

The main/autoproducer split jumps in 2017: autoproducer thermal falls from 299 to 37 GWh and main activity rises from 220 to 502 GWh. The series is consistent in its total, not in its split.

### Balance, GWh (UNSD)

| Year | Generation | Imports | Exports | Final consumption | Losses | Own use |
|---|---|---|---|---|---|---|
| 2015 | 578 | not reported | not reported | 529 | 27 | 18 |
| 2016 | 521 | not reported | not reported | 477 | 24 | 16 |
| 2017 | 542 | not reported | not reported | 498 | 24 | 15 |
| 2018 | 548 | not reported | not reported | 517 | 22 | 15 |
| 2019 | 557 | not reported | not reported | 521 | 22 | 15 |
| 2020 | 558 | not reported | not reported | 507 | 22 | 15 |
| 2021 | 566 | not reported | not reported | 524 | 23 | 16 |
| 2022 | 538 | not reported | not reported | 514 | 22 | 15 |
| 2023 | 719 | not reported | not reported | 679 | 29 | 6 |
| 2024 | 692 | not reported | not reported | 695 | (29, estimate, not used) | (6, estimate) |

### Capacity, MW

| Reference | Thermal | Solar | Total | Source |
|---|---|---|---|---|
| Early 2023 | 103 installed (76.5 operational; 42 captive at Paloch) | 0 in service (two 20 MW plants under construction) | 103 | World Bank PAD, para. 12 (other) |
| Q4 2023 | 213.3 | 46 | 259 | EAPP country return, via the EAPP website (regional) |
| End 2024 | not used (UNSD estimates only) | 41 (public 27; self-producers 14e) | not used | UNSD (tier 3) |

All other UNSD capacity values for 2015-2024 are flagged as estimates. They are not used. For the record: combustible 80, 80, 120, 120, 120, 120, 120, 121, 121, 126 MW; solar 1, 1, 8, 10, 10, 10, 12, 21, 21 MW (2015-2023).

Plant facts (not in the CSV):
- Ezra diesel plant, Juba: 33 MW since 2019 (World Bank 2021 and 2023). Its 2017 PPA provides for 100 MW in four phases. The minister said in January 2026 that it was "currently generating 79 megawatts", with 21 MW more planned. This is an output, not a rated capacity.
- Ezra solar, Gondokoro near Juba: 20 MW with 14 MWh of batteries, inaugurated on 19 January 2025. The minister called it the first grid solar plant.
- Nesitu solar (government): 20 MW with storage, contracted 2019. Not in service at the last reports we found (planned for June 2026).
- Rumbek 2.88 MW and Yambio plants (Egyptian support): reported for 2026, outside the review period.

### Interconnection with Sudan (Renk), capacity only

| Source | Capacity | Voltage | In service since |
|---|---|---|---|
| EAPP Quarterly Bulletin #5 (June 2023), Annex 1, Table 5 | 12 MW | 220 kV AC | 2011 |
| EAPP Power Balance Statement 2023, Table 1 | 200 MW (2024-2030) | not stated | listed for 2024 onward |
| World Bank PAD (April 2023), para. 12 | 32 MW | 220 kV | not stated |
| World Bank Diagnostic (draft, Dec 2021) | 32 MW line; 30 MW Renk substation (220/11/0.415 kV) | 220 kV | 2007 |

No source gives a flow in GWh. Local officials report outages in January and February 2025 and a one-year outage in one Renk district until March 2026.

### Tariffs, JEDCO (Juba), US dollars per kWh

| Category | 1 Jan to 31 Mar 2025 | 1 Apr to 31 Oct 2025 | From 1 Nov 2025 |
|---|---|---|---|
| Domestic, up to 100 kWh a month | not found | 0.303 | 0.273 |
| Domestic, above 100 kWh a month (contains 300 kWh) | not found | 0.316 | 0.285 |
| Industrial | not found | 0.348 | 0.320 |
| Commercial | not found | 0.348 | 0.320 |
| Government | not found | 0.328 (April report) or 0.336 (September order, "old" rate) | 0.316 |

Fixed charges (left out of the explorer value): single-phase monthly service charge USD 3.01, cancelled from 1 November 2025; three-phase service charge USD 5.01, then 2.00; high-current meter charge USD 12.53, then 5.00. Connection fees: direct single-phase USD 320.26, then 128.10; low-voltage extension USD 998.66, then 399; direct three-phase USD 631.33, then 252.50; three-phase low-voltage extension USD 1,309.73, then 523.90.

The April 2025 cut started as a trial on 1 April. JEDCO announced it formally on 8 April. The November 2025 rates follow the Republican Order of 26 September 2025. Ezra first told JEDCO not to apply them (letter of 1 October 2025), then agreed. JEDCO announced them effective 1 November 2025. In May 2026 the minister said "tariffs are now being reduced".

Statutory SSEC rates (not JEDCO): the Draft Finance Bill FY2025/26, Schedule 14, gives FY2024/25 rates of 25 SSP/kWh (domestic), 31 (commercial), 37 (industrial) and 37 (government). At 2025 exchange rates these are a fraction of a US cent. They may apply to SSEC areas such as Renk. They are not the Juba tariffs.

## 5. Comparison with the explorer

### Generation and demand, GWh

| Year | Ember oil | UNSD thermal | diff | Ember solar | UNSD solar | diff | Ember total | UNSD total | diff | Ember demand | UNSD final consumption | UNSD losses |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2015 | 580 | 576 | -4 | 0 | 2 | +2 | 580 | 578 | -2 | 580 | 529 | 27 |
| 2016 | 520 | 519 | -1 | 1 | 2 | +1 | 521 | 521 | 0 | 521 | 477 | 24 |
| 2017 | 540 | 539 | -1 | 2 | 3 | +1 | 542 | 542 | 0 | 542 | 498 | 24 |
| 2018 | 540 | 538 | -2 | 3 | 10 | +7 | 543 | 548 | +5 | 543 | 517 | 22 |
| 2019 | 550 | 546 | -4 | 3 | 11 | +8 | 553 | 557 | +4 | 553 | 521 | 22 |
| 2020 | 550 | 547 | -3 | 5 | 11 | +6 | 555 | 558 | +3 | 555 | 507 | 22 |
| 2021 | 560 | 549 | -11 | 7 | 17 | +10 | 567 | 566 | -1 | 567 | 524 | 23 |
| 2022 | 500 | 503 | +3 | 15 | 35 | +20 | 515 | 538 | +23 | 515 | 514 | 22 |
| 2023 | 550 | 691 | +141 | 33 | n/a (part estimated) | | 583 | 719 | +136 | 583 | 679 | 29 |
| 2024 | 550 | n/a (part estimated; main activity alone 575) | | 45 | n/a (part estimated; main activity alone 28) | | 595 | 692 | +97 | 595 | 695 | n/a (estimate) |

"diff" is UNSD minus Ember.

- 2015-2021: the totals agree within 5 GWh. Ember's oil values are rounded to 10 GWh. Ember appears to follow the same international data, rounded.
- 2018-2022: UNSD has more solar than Ember. Most of the gap is autoproducer solar (off-grid, own use).
- 2023-2024: UNSD thermal jumps to 691 GWh in 2023 (main activity 623 in 2023 and 575 in 2024). Ember stays at 550. No source explains the jump.
- UNSD main-activity thermal (about 500 GWh a year from 2017, 623 GWh in 2023) looks too high for public plants. The only working public plant in Juba was 33 MW from 2019, and it generated 115 GWh in 2020 (World Bank draft diagnostic). Before 2019 most public plants were out of service. The split between main activity and autoproducers is not reliable, even if the totals may be.
- Ember's 2023 solar (33 GWh) comes before the first grid solar plant (January 2025). It can only be off-grid or own-use solar.
- Demand: Ember sets demand equal to generation. UNSD reports no imports either. Renk does import from Sudan, but no volume is published. Neither series can be completed for imports.

### Capacity, MW

| Year | Ember oil | Other figures for thermal | Ember solar | Other figures for solar |
|---|---|---|---|---|
| 2023 | 200 | 213.3 (EAPP return, Q4 2023); 103 installed, 76.5 operational (World Bank, early 2023) | 20 | 46 (EAPP return, Q4 2023); 0 grid plants in service (World Bank, early 2023) |
| 2024 | 200 | none usable | 30 | 41 (UNSD, year end) |

- Ember's 200 MW of oil is close to the EAPP return (213.3 MW). Both are about twice the World Bank's 103 MW of early 2023. The gap may be the planned phases of the Ezra plant, oil-field plants, or non-operational town plants. No source breaks the EAPP figure down by plant.
- The minister's "79 MW" (January 2026) is the output of the Ezra plant in Juba, not national capacity.
- For solar, the EAPP return already shows 46 MW at the end of 2023, before the first grid plant opened. It may count plants under construction (Ezra 20 MW and Nesitu 20 MW) or captive solar. Ember's 20 MW (2023) and 30 MW (2024) match no published figure.

### Trade

- The explorer's trade file says status "none" and "no cross-border electricity interconnection". This is wrong. The EAPP lists an existing Sudan-South Sudan 220 kV line (Bulletin #5) and a 200 MW SDN-SSD link (PBS 2023). The World Bank describes a 32 MW, 220 kV line feeding Renk.
- The EAPP Secretariat net flow series used in the explorer has no SDN-SSD row. We found no flow volume from SSEC, the ministry, the EAPP or the NBS customs data.
- Suggested status: "interconnected (Renk, from Sudan), flows not published".

### Tariffs

| | Explorer | JEDCO, 2025 |
|---|---|---|
| Household | 0.15 USD/kWh (unsourced) | 0.316 (Apr-Oct 2025), 0.285 (from 1 Nov 2025), band above 100 kWh; 0.303 and 0.273 for the first band |
| Industry | 0.12 USD/kWh (unsourced) | 0.348 (Apr-Oct 2025), 0.320 (from 1 Nov 2025), Industrial category |

The explorer's values are about half the real ones.

## 6. Open doubts

1. **No official generation statistics.** South Sudan has no published national electricity statistics for 2015-2024. The NBS yearbooks stop at 2014. The UNSD series is the only full series. We do not know what UNSD's unflagged values are based on.
2. **UNSD 2023-2024 jump and split.** Thermal rises by about 190 GWh in 2023 with no known new plant. UNSD 2024 final consumption (695) exceeds gross production (692) with no imports, so the 2024 balance does not close. The main-activity versus autoproducer split (2017 break, about 500 GWh public thermal) does not match what is known of the plants.
3. **Capacity conflict.** 103 MW (World Bank, early 2023), 213.3 MW (EAPP return, 2023) and 200 MW (Ember) cannot be reconciled from published sources. The EAPP workbook is not public. Its 46 MW of solar at the end of 2023 predates the first grid solar plant.
4. **Interconnection capacity conflict.** 12 MW, 32 MW and 200 MW are all published for the same Sudan-Renk link. The year in service is 2007 (World Bank) or 2011 (EAPP).
5. **Tariff sources are press reports.** No JEDCO tariff schedule or text of the Republican Order is online. JEDCO posts notices on Facebook, which needs a login.
6. **Tariff details.** January to March 2025 rates were not found. The government rate before November 2025 is 0.328 or 0.336. Whether the household blocks are slices or bands is not stated. Ezra resisted the November cut; the minister said in May 2026 that cuts were being implemented, so full application from 1 November 2025 is likely but not certain.
7. **Taxes.** No source says whether the tariffs include tax. The sales tax law does not list electricity, and there was no VAT in 2025.
8. **Exchange rate.** No 2025 annual average is published. Only the Q1 2025 average (4,331.55 SSP per USD) is official.
9. **Peak.** The only figure is the World Bank's "around 25 MW" for the Juba grid (2023). It is approximate, from a donor document, and covers Juba only. It is not in the CSV.

## 7. Sources tried without result

- **Ministry of Energy and Dams**: moed.gov.ss shows "Under Construction".
- **South Sudan Electricity Corporation (SSEC)**: no website found (ssec.gov.ss does not resolve). EAPP's SSEC page links only to JEDCO.
- **JEDCO**: jedcopower.com has no tariff page. The FAQ mentions a "Tariffs & Rates" page that does not exist. The WordPress page and post lists have no tariff item.
- **National Bureau of Statistics**: statistical yearbooks for 2010 and 2014 only (nbs.gov.ss; ssnbss.org returns an error). The 2022-2024 trade data have no HS 2716 line.
- **Bank of South Sudan**: exchange-rate page embeds an external table that cannot be read; statistical bulletins online stop at October 2024; annual reports stop at 2020; only the Q1 2025 macroeconomic review is online.
- **World Bank WDI** (PA.NUS.FCRF): 2025 is empty. **IMF exchange rates**: monthly to May 2025 only.
- **UN Comtrade**: Sudan reports no HS 2716 exports to South Sudan for 2015-2024 (only 2018 records, with Egypt and Türkiye). South Sudan reports nothing.
- **EAPP**: Quarterly Bulletins #2-#18 have no Sudan-South Sudan flow; PBS 2023 excludes South Sudan; the country page shows no peak; the power balance and data platform pages have no South Sudan data.
- **Central Bank of Sudan annual reports** (2015-2019, 2023, 2024, saved by the Sudan review): no mention of electricity exports to South Sudan.
- **South Sudan Revenue Authority** (nra.gov.ss): JavaScript only, no text. **Ministry of Justice** (mojca.gov.ss, Taxation Act): does not resolve; ICNL copy used instead. **Ministry of Finance** site: timed out; Wayback copy used. The enacted Financial Act 2024/25 was not found online.
- **World Bank P178891 aide memoires** (January and October 2024): no generation, peak or tariff data.

## Exchange rate and taxes (tariff)


Access date for all links: 2026-12-20.

## Exchange rate

JEDCO sets its tariffs in US dollars. No conversion is needed for the explorer's USD tariff layer.

No 2025 annual average SSP per USD rate from the Bank of South Sudan (BoSS) could be found.

What exists:

| Period | SSP per USD | Basis | Source |
|---|---|---|---|
| Q1 2025 (Jan-Mar) | 4,331.55 | official ("indicative") rate, quarterly average, selling | BoSS, *Macroeconomic Review Report Q1 2025*, section 2.4.2 and Table 15 "Exchange Rate Dynamics", PDF p.32 (printed p.24). https://boss.gov.ss/wp-content/uploads/2026/10/Bank-of-South-Sudan-Macroeconomic-Review-Report-Q1-2025.pdf |
| Q1 2025 (Jan-Mar) | 5,589.34 | parallel market rate, quarterly average | same table |
| Jan 2025 to May 2025 | 4,137.73; 4,394.58; 4,462.33; 4,482.31; 4,496.54 | monthly averages, official rate | IMF, Exchange Rates dataset (IMF.STA:ER), series SSD.XDC_USD.PA_RT.M (international compilation of BoSS data). https://api.imf.org/external/sdmx/3.0/data/dataflow/IMF.STA/ER/+/SSD.XDC_USD.PA_RT.M . The series stops at May 2025. |
| 19 Dec 2025 | 4,548.8566 (middle); buying 4,480.6238; selling 4,617.0894 | BoSS official daily rate, one day | National Bureau of Statistics, Foreign Exchange page, "Date: December 19, 2025, Source: Bank of South Sudan". https://www.nbs.gov.ss/statistics/Foreign_Exchange.php |

Checks:
- The IMF monthly values for January to March 2025 average 4,331.55, the same as the BoSS Q1 figure. So the IMF series is the BoSS official rate.
- World Bank WDI, indicator PA.NUS.FCRF (official exchange rate, period average): 2024 = 2,163.10; 2025 = empty (WDI last updated 2026-12-16). https://api.worldbank.org/v2/country/SSD/indicator/PA.NUS.FCRF?format=json
- The BoSS exchange rate page (https://boss.gov.ss/exchange-rates/) only embeds a third-party table that cannot be read without a browser. BoSS statistical bulletins online stop at October 2024.

Conclusion: a full-year 2025 average is not published in any source we could reach. The latest official figure is the Q1 2025 average, 4,331.55 SSP per USD.

Saved: data-source/raw/SSD/FX/ (BoSS_Macroeconomic_Review_Report_Q1_2025.pdf, IMF_ER_SSD_XDC_USD_PA_RT_M.json, IMF_ER_SSD_XDC_USD_PA_RT_A.json, NBS_Foreign_Exchange_page.html, BoSS_exchange-rates_page.html, WDI_PA.NUS.FCRF_SSD.json).

## Taxes on electricity bills

No source says whether JEDCO's published rates include any tax or levy. The press reports of the April 2025 cut and of the September 2025 Republican Order give energy rates and service charges only.

### VAT

There was no VAT in force in 2025.
- The Commissioner General of the South Sudan Revenue Authority (SSRA) said on 5 November 2025 that South Sudan "is set to roll out VAT alongside the consumption tax". Eye Radio, "SSRA calls on businesses to clear withholding taxes ahead of VAT rollout", 6 Nov 2025. https://www.eyeradio.org/?p=157109
- In May 2026 the government and the IMF were still discussing draft VAT legislation. Eye Radio, "Govt, IMF discuss new Value-Added Tax law to increase revenue", 21 May 2026. https://www.eyeradio.org/govt-imf-discuss-new-value-added-tax-law-to-increase-revenue/
- These are press reports of official statements. We found no VAT Act text in force.

### Sales tax

- Legal basis: Taxation (Amendment) Act 2012, new Chapter XVI "Sales Tax", Section 106 "Object of Tax": sales tax applies to "(a) the production of goods in South Sudan; (b) the importation of goods into South Sudan, and (c) specified services". Section 105 defines only two services, "hotel service" and "restaurant and bar services". PDF p.7. Schedule IV (rates) covers goods and "Hotel, Restaurant and Bar Services", PDF p.15. https://docs.southsudanngoforum.org/sites/default/files/2016-06/01.A.1.3.%20Taxation%20Amendment%20Act%202012%20-%20South%20Sudan.pdf
- Current rates: Ministry of Finance and Planning, *Draft Finance Bill FY 2025/2026*, Schedule 1(A), item 6 "PIT/BPT, surtax and Sales Tax Rates", sub-item 2 "Sales Tax": imported goods 18%; locally manufactured goods 18%; hotel, bar and restaurant services 18%; telecommunication services 18%; commission, fee or charge for financial services, money transfer or travel and tour agency 18%. PDF p.40 (printed p.39). The schedule is marked "Awaits SSRA Submissions". https://mofp.gov.ss/wp-content/uploads/2025/12/Draft-Finance-Bill-2025-2026.pdf (read through web.archive.org because the ministry site timed out).
- Electricity supply is not among the listed services. The law does not say whether electricity counts as a "locally manufactured good". We found no ruling either way.
- The Financial Act 2024/2025 (in force from 2 December 2024 by SSRA circular RSS/SSRA/J/002/CG/GEN/VOL. II/005 of 27 November 2024) changed business profit tax, withholding tax, excise and customs rates. The KPMG summary of it mentions no change for electricity. KPMG Kenya, "The Enactment of the South Sudan Financial Act" (2025), p.1. https://assets.kpmg.com/content/dam/kpmg/ke/pdf/tax/2025/KPMG%20Tax%20Alert%20-%20The%20Enactment%20of%20the%20South%20Sudan%20Financial%20Act.pdf . We could not obtain the enacted Act itself.

### Excise

The Taxation Act 2009, Chapter XV "Excise Tax" and its schedule tax air transport and telecommunication services (10%), among others. Electricity is not named. ICNL copy of the Act, schedule on PDF p.53. https://www.icnl.org/wp-content/uploads/South-Sudan_TaxationAct2009.pdf

### Electricity-specific fees in the finance law

Draft Finance Bill FY 2025/2026, Chapter 24 "Fees relating to provision of electricity", Section 36, PDF p.26 (printed p.25): fees are set in Schedule 14 and assessed by the "South Sudan Electricity Authority" (SSEC). Schedule 14, PDF p.96 (printed p.95), gives statutory SSEC rates in SSP for FY2024/25 (same proposed for FY2025/26): domestic 25 SSP/kWh, commercial 31, industrial 37, government 37; network fees 4,200 SSP (1st and 2nd class) and 2,700 SSP (3rd class) per household. These are not JEDCO's tariffs.

### Unexplained claim

The chair of the National Chamber of Commerce said in 2023 that when a customer buys electricity worth SSP 10,000, "the company makes deductions of 2,500 in charges" (quoted in One Citizen Daily, 5 Oct 2024, https://www.onecitizendaily.com/?p=29334). The nature of these deductions (service charge, arrears or levy) is not stated. We do not use it.

Saved: data-source/raw/SSD/MoFP/ (Draft-Finance-Bill-2025-2026.pdf, Taxation_Amendment_Act_2012_SouthSudan.pdf, ICNL_South-Sudan_TaxationAct2009.pdf, KPMG_TaxAlert_SouthSudan_FinancialAct_2024-2025.pdf); data-source/raw/SSD/news/ (eyeradio_ssra_vat_rollout_2025-11-06.html, eyeradio_govt_imf_vat_law_2026-05-21.html).
