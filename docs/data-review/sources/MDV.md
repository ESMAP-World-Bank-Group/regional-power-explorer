# Maldives (MDV): official electricity statistics, 2015-2025

**Second check (20 December 2026), corrections to the text below:**

- The sources do not say whether household blocks apply to successive slices of use; the explorer uses the 201-300 kWh band rate.


Lot 3, Regional Power Explorer data review. All sources accessed 2026-12-20. Units: GWh = million kWh, MW = 1,000 kW, MWp = solar peak capacity.

## 1. What a "national" figure means in the Maldives

There is no national grid. Every inhabited island, resort and industrial island runs its own mini grid, almost all diesel, with growing solar. Generation is split between:

- **STELCO** (State Electric Company): Greater Male' region (Male', Hulhumale', Villimale', Hulhule', Thilafushi, Gulhifalhu, interconnected by a 132 kV cable) plus island powerhouses in Kaafu, Alif Alif, Alif Dhaal and Vaavu atolls: 34 islands in 2018-2022 (ESDS Table 4-7 note), 35 powerhouses in 2020 (STELCO AR 2020 p.73).
- **FENAKA** Corporation: the other inhabited islands, 154 islands with 149 powerhouses (ESDS Table 4-9 note), 156 islands in 2022-2023 (FENAKA AR 2022 p.67, AR 2023 p.7).
- **Male' International Airport** (own diesel plant), **desalination plants**, and **resorts** (captive generation, about 787 GWh in 2022).
- Industrial islands and other self-generators (fish processing, private users) are not listed separately in any source found.

The only official source that adds these up is the **Energy Supply and Demand Study for the Maldives 2018-2022** (ESDS), published by the Utility Regulatory Authority (URA) in August 2025. Its Table 4-4 covers utilities, the airport, desalination plants and resorts. That is the "national" coverage used in `MDV_generation.csv`. It covers 2018-2022 only.

## 2. Key series

### Generation (GWh), national coverage as defined above. File `MDV_generation.csv`

| Year | Diesel (Oil & Other Fossil) | Solar | Total | of which resorts (diesel + solar) | Ember total (explorer) |
|---|---|---|---|---|---|
| 2018 | 1,238.3 | 3.9 | 1,242.1 | 464.4 | 790 |
| 2019 | 1,414.5 | 8.1 | 1,422.6 | 538.0 | 812 |
| 2020 | 1,232.4 | 10.4 | 1,242.7 | 308.1 | 828 |
| 2021 | 1,594.1 | 68.1 | 1,662.2 | 643.3 (586.8 + 56.5) | 846 |
| 2022 | 1,810.2 | 76.3 | 1,886.5 | 787.5 (732.3 + 55.2) | 855 |

Source: ESDS Table 4-5 "Electricity Generation Resource", p.43 (fuels) and Table 4-4 "Electricity Generation by Point of Generation", p.43 (breakdown). Fuels add up to the published totals (checked). Table 4-4 breakdown (also in `MDV_generation_detail.csv`):

| Point of generation (GWh) | 2018 | 2019 | 2020 | 2021 | 2022 |
|---|---|---|---|---|---|
| Thermal power (diesel), utilities | 699.8 | 790.5 | 845.5 | 912.1 | 983.6 |
| Renewable (solar), utilities | 3.9 | 8.1 | 10.4 | 11.6 | 21.1 |
| Male International Airport (diesel) | 33.0 | 38.0 | 28.2 | 42.3 | 36.7 |
| Desalination plants (diesel) | 41.0 | 47.9 | 50.6 | 52.9 | 57.6 |
| Resorts thermal power (diesel) | 464.4 | 538.0 | 308.1 | 586.8 | 732.3 |
| Resorts renewable power (solar) | 0.0 (not reported) | 0.0 (not reported) | 0.0 (not reported) | 56.5 | 55.2 |
| Total | 1,242.1 | 1,422.6 | 1,242.7 | 1,662.2 | 1,886.5 |

Demand in the explorer = generation + imports - exports = generation (no interconnection; ESDS section 3.2, p.37: importing electricity "is also not possible"). For comparison, ESDS Table 6-1 (p.59) gives final electricity use of 1,159.9 / 1,337.6 / 1,150.8 / 1,548.3 / 1,779.2 GWh for 2018-2022.

Years 2015-2017 and 2023-2025: **no official national figure found**. Left empty.

Utility-level series (in `MDV_generation_detail.csv`):

| GWh | 2018 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 |
|---|---|---|---|---|---|---|---|
| STELCO diesel (ESDS T4-7) | 489 | 547 | 552 | 595 | 651 | . | . |
| STELCO solar (ESDS T4-7) | 4 | 4 | 4 | 4 | 10 | . | . |
| FENAKA diesel (ESDS T4-9) | 251 | 292 | 344 | 370 | 390 | . | . |
| FENAKA solar (ESDS T4-9) | . | 4 | 6 | 7 | 11 | . | . |
| FENAKA production, own annual reports | 251.49 | 291.99 (or 291.57) | 344.40 | 369.59 | 390.65 (diesel) | 450.59 | . |
| FENAKA solar, own annual reports | 2.58 | 4.02 | 6.12 | 7.15 | 7.17 | 8.00 | 6.59 |

STELCO diesel plus FENAKA diesel exceeds the ESDS "utilities thermal" row by almost exactly the desalination row (40.2 vs 41.0 in 2018, 57.4 vs 57.6 in 2022). So ESDS appears to have moved desalination plant generation out of the utility row; the national total does not double count it.

### Installed capacity (MW). File `MDV_capacity.csv`: utilities only

| Year | Diesel, STELCO + FENAKA | Solar, utilities (MWp) | Total | Solar incl. net-metering (T4-2, MWp) | Ember oil / gas / solar |
|---|---|---|---|---|---|
| 2018 | 247 | 7 | 253 | 6.8 | 530 / 0 / 20 |
| 2019 | 332 | 8 | 341 | 8.4 | 530 / 80 / 30 |
| 2020 | 369 | 13 | 381 | 12.6 | 530 / 80 / 40 |
| 2021 | 342 | 14 | 356 | 13.9 | 530 / 80 / 40 |
| 2022 | 386 | 20 | 406 | 20.4 | 530 / 80 / 50 |

Source: ESDS Table 4-1 "Installed Generation Capacity", p.39, with the note "only the capacities of electricity utilities are included". Resort and industrial capacity is excluded "owing to the lack of data" (p.40). The only resort figure is "nearly 144 MW of combined capacity" (p.47, no year), so a national capacity total cannot be built. Split by utility (Tables 4-8 and 4-10, pp.45-46), solar by installation type (Table 4-2, p.41), STELCO's own 2020 figures (177.8 MW total, 160.0 MW in Greater Male', 3.1 MWp solar, STELCO AR 2020 p.73) and FENAKA's own diesel capacities are in `MDV_capacity_detail.csv`.

### Peak load. File `MDV_peak.csv`: empty (header only)

No official national or Greater Male' annual peak with a value was found. ESDS has a chart only (Figure 5-7 "Male' Peak Demand Growth from 1991 - 2021", p.55, no numbers). STELCO AR 2020 gives only Hulhumale' (average peak 13,184 kW, p.84). FENAKA reports the largest single-island load (S. Hithadhoo: 10,750 kW on 25 Apr 2022 at 17:00, AR 2022 p.12; 11,060 in 2023; 11,740 in 2024), which is not a system peak. Press reports quoting STELCO give a Greater Male' peak of about 102 MW in 2023 and 112 or 113 MW in 2024, and 92.3 MW at 18:00 on a Ramadan day in March 2025. They are not used because they are not official publications and they disagree.

### Retail tariffs 2025. File `MDV_tariffs.csv`

Rates in MVR per kWh ("unit"), monthly (30-day) blocks, each block charged at its own rate. No fixed charge. GST exempt. Same domestic schedule for Greater Male' (STELCO) and all other islands (STELCO island powerhouses and FENAKA) since the 2019 harmonisation.

| Domestic block (kWh/month) | 1 Jan to 31 May 2025 | from 1 Jun 2025 | USD/kWh before / after (derived at 15.4157) |
|---|---|---|---|
| 0-100 | 1.50 | 1.25 | 0.0973 / 0.0811 |
| 101-200 | 1.70 | 1.50 | 0.1103 / 0.0973 |
| 201-300 | 2.15 | 1.50 | 0.1395 / 0.0973 |
| 301-400 | 2.50 | 1.50 | 0.1622 / 0.0973 |
| 401-500 | 2.95 | 2.66 | 0.1914 / 0.1726 |
| 501-600 | 3.55 | 3.20 | 0.2303 / 0.2076 |
| above 600 | 4.25 | 3.83 | 0.2757 / 0.2484 |

Commercial (business) rates did not change in 2025. There is no industrial category; commercial is the closest.

| Commercial block (kWh/month) | Greater Male' (STELCO) | Other islands (STELCO islands and FENAKA) |
|---|---|---|
| 0-100 | 3.30 | 3.25 |
| 101-200 | 3.35 | 3.75 |
| 201-300 | 3.35 | 4.75 |
| 301-400 | 3.65 | 6.00 |
| 401-500 | 3.65 | 6.00 |
| 501-600 | 4.00 | 6.00 |
| 601-3,000 | 4.35 | 6.00 (above 600) |
| 3,001-10,000 | 5.75 | . |
| above 10,000 | 6.65 | . |

Government and institutions have their own schedule (Greater Male' 3.30 to 4.35; outer islands 4.50 to 7.75 depending on the atoll group, URA page). Not in the CSV.

Decision and dates: the President's Office announced the domestic cut on 30 May 2025 (press release 2025-490) and 31 May 2025 (2025-494), effective 1 June 2025, with URA to oversee implementation. No URA decision number or gazette notice was found. STELCO and FENAKA applied the new rates to the May 2025 bills (Atoll Times and The Standard, both 2 June 2025). The press releases do not list the rates. The rates come from STELCO's tariff page (Internet Archive copies of 6 Jan 2024 for the old schedule and 6 Dec 2026 for the new one), from URA's current tariff page and from the band-by-band list in Atoll Times. The old schedule is also printed in ESDS Tables 5-1 and 5-2 (pp.57-58) and in FENAKA AR 2024 (p.8). There were also temporary bill discounts in 2025 (Ramadan, extended to April 2025, President's Office 2025-490). They are not shown.

FX and taxes: see `MDV_fx_tax.md` (2025 average 15.4157 MVR per USD, MMA Table 16; GST exempt under GST Act s.20(a)).

## 3. Sources

| # | Document | URL | Used for | Saved as (`data-source/raw/MDV/`) |
|---|---|---|---|---|
| S1 | URA (2025), Energy Supply and Demand Study for the Maldives 2018-2022, CBIT Maldives project (Ministry of Tourism and Environment, GEF, UNEP), consultants SLEMA and EPOCH Associates, August 2025. Tables 4-1 p.39, 4-2 p.41, 4-4 and 4-5 p.43, 4-7 to 4-9 p.45, 4-10 p.46, 4-13 p.47, 5-1 p.57, 5-2 p.58, 6-1 p.59 | https://www.ura.gov.mv/uploads/Maldives_Energy_Supply_and_Demand_Study_2018_2022_1_31f22fa8aa.pdf | generation, capacity, pre-June 2025 tariffs | `ura/Maldives_Energy_Supply_and_Demand_Study_2018_2022_1_31f22fa8aa.pdf` |
| S2 | FENAKA Corporation, Annual Reports 2019-2024 (listing ids 848-853 at https://fenaka.mv/publications-reports/<id>) | 2019 https://fenaka.mv/download/QXtv8kHJu0fHpuWuT8TJOksWnNVKNsGveZXAjmBf.pdf ; 2020 .../CXmgA2HdtsRrYMDZxBp8TWy9aU2pktBZ2tiWFjEy.pdf ; 2021 .../qkgEWovHs6aIVhtlXZixZkG4APs70kw45or2P8wx.pdf ; 2022 .../bsw1KtBOFN1q2l4NANBx01wAxTi4BwMlCgGvPkSf.pdf ; 2023 .../tahBPsyVm0EzWf2lQD6hi8IzpetDakeKcNkKxc73.pdf ; 2024 .../kv0MlUXjOPA5dCxgZEqklnNR7aX8RMwyWyQGTkEQ.pdf | FENAKA generation and capacity (detail files), 2024 tariff table | `fenaka/<same file names>` |
| S3 | STELCO, Annual Report 2020 (Internet Archive copy, 6 Mar 2024), p.73 and p.84 | https://web.archive.org/web/20240306071722/https://stelco.com.mv/download/annual-report-2020-state-electric-company-limited?wpdmdl=8522&refresh=653a3efc737b21698316028&ind=1689477031722&filename=ANNUAL%20REPORT%202020%20STELCO.pdf | STELCO capacity 2020 | `stelco/ANNUAL REPORT 2020 STELCO.pdf` |
| S4 | STELCO, Tariff Rates page, Internet Archive copies of 6 Jan 2024 and 6 Dec 2026 (also 29 Sep 2023) | https://web.archive.org/web/20240106183039/https://stelco.com.mv/tariff-rates ; https://web.archive.org/web/20261206153721/https://stelco.com.mv/tariff-rates | tariffs before and after 1 Jun 2025 | `stelco/stelco_tariff-rates_wayback_*.html` |
| S5 | URA, Electricity Tariffs page (English and Dhivehi) | https://www.ura.gov.mv/en/electricity-tariffs | current domestic, business and government rates by region | `ura/ura_electricity-tariffs_en_2026-12-20.html`, `..._dv_...` |
| S6 | President's Office, press releases 2025-490 (30 May 2025) and 2025-494 (31 May 2025) | https://presidency.gov.mv/Press/Article/33877 ; https://presidency.gov.mv/Press/Article/33885 | decision and effective date | `presidency/` |
| S7 | Atoll Times, "STELCO to revise May electricity bills under low tariff rates", 2 Jun 2025; The Standard, 2 Jun 2025 | https://atolltimes.mv/post/news/12532 ; https://standard.mv/may-bills-reflect-new-tariffs-as-stelco-acts-swiftly-on-president-muizzus-order/ | band-by-band old and new rates, May re-billing (press, corroboration only) | `news/` |
| S8 | MMA, Monthly Statistics Table 16 (latest) and Monthly Statistics Dec 2025; MMA Annual Report 2024 | https://database.mma.gov.mv/mosac/latest/16.pdf ; https://www.mma.gov.mv/documents/Monthly%20Statistics/2025/MS-Dec-2025.pdf ; https://mma.gov.mv/documents/Annual%20Report/2024/AR2024%20%28English%29.pdf | FX | `mma/` |
| S9 | MIRA, GST Act (consolidated 19 Nov 2026) s.20(a); Exempt Goods and Services page | https://mira.gov.mv/Legislations/View/Goods-And-Services-Act-consolidated ; https://mira.gov.mv/Pages/View/gstexempt | GST | `mira/` |
| S10 | Maldives Bureau of Statistics, Statistical Yearbook 2025, Tables 12.1, 12.2, 12.3, 12.5 | https://statisticsmaldives.gov.mv/yearbook/2025/ (files under https://statisticsmaldives.gov.mv/yearbook/2016/wp-content/uploads/sites/2/2025/07/) | checked, not used (see section 5) | `yearbook2025/` |

Also checked and not used: MBS Statistical Pocketbook 2024 (`mbs/`, Male' utilisation only); URA Annual Reports 2022, 2023, 2024 and 2025 (`ura/`, in Dhivehi, no electricity statistics table found by text search; the 2025 report has sections on tariff scenarios and utility statistics that a Dhivehi reader could check); STELCO Annual Report 2018 (`stelco/Annual-Report-2018.pdf`, figures are images; one chart of Male' peak load with unlabelled series).

Access problems: stelco.com.mv returns HTTP 403 to automated access (Cloudflare), so STELCO pages and reports were taken from the Internet Archive. The archived STELCO Annual Report 2019 and 2017 are truncated at 1 MiB and could not be read; no copy of STELCO reports 2021-2024 was found. The Ministry of Finance SOE gateway (soegateway.finance.gov.mv, now soegateway.pcb.gov.mv), which hosts SOE annual reports, returns HTTP 403. The Maldives National University repository (saruna.mnu.edu.mv), which lists the Ministry's "Island Electricity Data Book 2017", failed TLS verification and its API returned 404. psmnews.mv returns 403. environment.gov.mv download pages returned 404.

## 4. Ember comparison

- **Generation.** Ember (explorer) totals 790 to 855 GWh in 2018-2022, against 1,242 to 1,887 GWh in ESDS: ESDS is 1.5 to 2.2 times Ember. The gap is mainly resorts (464 to 788 GWh a year), which Ember appears to omit. ESDS without resorts (utilities, airport, desalination) is 777.7 / 884.6 / 934.6 / 1,018.9 / 1,099.0 GWh, closer to Ember in 2018 (790) but growing much faster. Ember's oil series is flat at 790 GWh from 2021 to 2024, which looks like a carried-forward estimate.
- **Solar.** Ember 30 / 32 / 48 / 56 / 65 GWh for 2018-2022, against ESDS 3.9 / 8.1 / 10.4 / 68.1 / 76.3. Ember is far higher in 2018-2020, when ESDS has no resort solar data, and lower in 2021-2022.
- **Capacity.** Ember shows 530 MW of oil from 2018, 80 MW of gas from 2019 and 20 to 50 MW of solar. ESDS has no gas: the country "does not have facilities to use coal or natural gas" (section 3.2, p.37). Ember's gas capacity is unsupported. Utility diesel capacity was 247 to 386 MW; adding the undated 144 MW of resorts to the 2022 utility figure gives 530 MW, Ember's value, but that sum mixes years and is not published, so it is not used. Ember solar (20 to 50 MW) is 2.5 to 3.75 times the utility solar in ESDS (7 to 20 MWp); the gap would be resort and other private solar, for which no capacity series exists.
- **Recommendation.** Replace the Ember generation with ESDS for 2018-2022 and keep the series empty for other years, or keep Ember and flag that it excludes resort generation. Capacity: utility-only ESDS figures are official but not national; the label must say "utilities only".

## 5. Open doubts

1. **Year basis.** ESDS does not say "calendar year" explicitly. Its sources (utility annual reports, STELCO financial year ended 31 December) are calendar years, so `CY` is used.
2. **ESDS internal inconsistencies.** The executive summary (p.7) gives 71.4 GWh of solar in 2022, Table 4-5 gives 76.3. The summary says STELCO's share of capacity rose from 43% to 55% while FENAKA's fell to 45%; Tables 4-8 and 4-10 give the opposite for 2022 (STELCO 176 MW, FENAKA 230 MW). The tables were used.
3. **Resort solar 2018-2020** is shown as 0.0 in Table 4-4 but "-" (not reported) in Table 4-13 (p.47). The national solar for those years therefore understates the real total. Left as published in the national file; the 0.0 rows are omitted in the detail file.
4. **Capacity dip in 2021** (369 to 342 MW) comes from STELCO (195 to 171 MW). FENAKA's own AR 2021 gives 104,734 kW of diesel at end-2021, against 171 MW in ESDS Table 4-10.
5. **FENAKA annual reports are inconsistent**: 2019 production 291,990,616.92 kWh in the text (p.23) and 291,567,590.92 in the table (p.21); 2020 production 344,399,921.32 kWh in AR 2020 and 344,997,619.18 in AR 2021; AR 2022 gives 390,653,572 kWh of diesel generation (p.12) and 397,535,076.74 kWh "generated" (p.67); AR 2024 gives 250,386,738.14 kWh of diesel generation against 449,220,360 kWh of customer consumption, which is impossible, so it is not used. Whether "production" includes solar is never stated.
6. **MBS Yearbook 2025 Table 12.2** (STELCO monthly production by island, 2024) is headed "(In '000 kWh)" but the values (K. Male' 345,461,531.5) are evidently kWh, and about 60 FENAKA islands are listed with 0 (not available). Not used.
7. **Tariff period boundary.** The cut was announced as effective 1 June 2025, but both utilities applied it to May 2025 bills. Whether "May bills" means May consumption is not stated. The CSV keeps 1 June as the official change date and notes the May re-billing.
8. **New rates 1 Jun to 31 Dec 2025** are taken from the STELCO page captured on 6 Dec 2026 and the undated URA page read on 20 Dec 2026. No change between June 2025 and December 2026 was found, and the press list of new rates from 2 June 2025 matches them band by band; but no capture of the tariff pages from mid or late 2025 exists.
9. **Fuel surcharge or discount** actually applied in 2025 is not published; the CSV gives the band rates only.
