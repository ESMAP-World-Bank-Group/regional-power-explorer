# Lot 5: Eastern Africa Power Pool and Madagascar (21 December 2026)

Fourteen countries: Egypt, Libya, Sudan, South Sudan, Ethiopia, Djibouti, Kenya, Tanzania,
Somalia, Uganda, Rwanda, Burundi, DR Congo, and Madagascar. Rules and decisions:
[README.md](README.md).

- **Pipeline:** `tools/pipelines/eapp_national.py`, run by `tools/build_all.py`. The calendar-year peaks
  (Kenya, Tanzania, Uganda, Rwanda, Burundi, Libya, Sudan) are written by `europe_peaks.py`.
- **National tables:** `data-source/raw/<ISO3>/`.
- **Flows between members:** `data-source/raw/EAPP/eapp_flows.csv`.
- **Source inventories,** with every page and link: `sources/<ISO3>.md` for each country, and
  [sources/EAPP.md](sources/EAPP.md) for the pool's bulletins.

## Trade between members: the pool's bulletins replace the old net file

The explorer's EAPP trade came from `data-source/raw/EAPP/eapp_interconnections.csv`, one
value per border, cited as EAPP "Annual Interconnection Statistics". No publication of that
name exists. The file had four faults:

- **2024 built wrongly.** For five lines it was the first quarter counted twice plus the second and third; the
  fourth quarter was never used. Egypt to Libya, for example, showed 573.6 GWh against 368.4.
- **Kenya-Uganda reversed.** The flow is from Uganda to Kenya, and the 2021-2022 values were both directions
  added together.
- **2023 without a public source.** The bulletin for the fourth quarter of 2023 is not online.
- **Uganda to Rwanda in 2023 included Rwanda's share of the Ruzizi II plant.**

Flows between members now come from EAPP's Practitioner's Quarterly Bulletins (issues 2 to
18): gross energy per line and direction.
- 2020-2022 are taken as printed, from the latest edition.
- 2024 and 2025 are the sum of four published quarters. The 2024 total, 2,841.9 GWh, equals the pool's own website.
- 2023 is not rebuilt.

These flows split a country's national import and export totals by partner where they fit
within them (the rule of lot 4). They are never a country's total. `eapp_trade_pipeline.py`
and the old file are retired.

## Fiscal years: Egypt and Ethiopia

Egypt's EEHC publishes by fiscal year (July to June), and Ethiopia's ministry and EEP by
Ethiopian fiscal year (8 July to 7 July). Ember files these fiscal years as calendar years:
- **Egypt:** its net imports for year Y equal EEHC's fiscal year starting in July Y (2015-2020).
- **Ethiopia:** its hydro and net exports for 2015-2022 are the fiscal year starting in that year.

Egypt's central bank prints EEHC's monthly totals, but completely only from March 2021 and
without a split by plant type. So, under decision 2, both countries are shown by fiscal year,
labelled "2024-25", and left out of region totals. The captions of the EAPP, EA & SA and
Pan-Arab pages name them.

## Shared plants, grid scope

- **Ruzizi II and Rusumo.** SINELAC's Ruzizi II plant (Burundi, DR Congo, Rwanda) and Rusumo (Burundi, Rwanda,
  Tanzania, from 2023) are counted as imports, at each country's share, as Rwanda's REG and
  RURA, Burundi's REGIDESO and DR Congo's SNEL report them. Ember counted Ruzizi II as
  domestic hydro in Rwanda (and in Burundi, where REGIDESO also books it as an import).
  Tanzania's Economic Survey counts its share of Rusumo as domestic hydro, and the explorer
  keeps that.
- **Own-use plants not counted.** Kenya (KNBS) and Madagascar (JIRAMA) count grid plants; DR Congo counts SNEL's plants
  and the Busanga plant's deliveries. Own-use plants are not counted: rooftop solar, mining
  companies' plants, and the Ambatovy mine's coal plant. Ember adds its own estimates of some
  of these (Kenya's captive solar and sugar mills, Madagascar's Ambatovy coal); they are not
  kept, and each note says what is left out.

## What changed

| Country | Before | Now |
|---|---|---|
| Egypt | Ember (EEHC's fiscal years filed as calendar years); EAPP net file (Libya, Sudan; Jordan missing) | EEHC 2014-15 to 2024-25 by fiscal year, thermal not split by fuel; capacity on 30 June; peak; trade by partner with Jordan; EgyptERA tariff |
| Libya | Ember (18% to 31% below GECOL in 2022-2024; 472 and 944 GWh of solar on 10 MW); capacity 14.3 GW | GECOL through the Arab Union of Electricity 2015-2018 and the statistics bureau 2022-2024 (51.5 TWh in 2024); 2019-2021 not published; AUE capacity 2015-2018; GECOL trade totals with Egypt from EAPP; peaks; tariff |
| Sudan | Ember 2015-2024 (2018 thermal 0.8 TWh above the revised figure; 2022-2024 unverifiable); EAPP net file | Central bank tables 2015-2021, nothing published since; imports from Ethiopia and Egypt; capacity reported to EAPP for 2025; 2022 peak; no tariff |
| South Sudan | Ember (solar before the first grid plant); trade "no interconnection" | UNSD 2015-2022 (estimates left out); no trade file (Renk, fed from Sudan, unpublished); capacity removed; JEDCO tariff |
| Ethiopia | Ember (fiscal years filed as calendar years; solar, bioenergy and oil without a source); EAPP net file | Ministry of Water and Energy and EEP, 2014-15 to 2025-26 by fiscal year; capacity; National Bank export totals with EEP's partners; EEP peak; EEU tariff |
| Djibouti | Ember (flat 200 GWh 2021-2024; the new release adds 157-259 GWh of solar that did not exist); capacity with wind from 2021 | EDD's supply minus imports, 2015-2025 (2019 missing); imports from Ethiopia; capacity removed (no series published); EDD tariff |
| Kenya | Ember (0.8 to 2.0 TWh above KNBS in 2021-2025; geothermal as "other renewables"); capacity to 2023; EAPP net file with Uganda reversed | KNBS 2015-2025 with geothermal on its own; capacity 2015-2025; KNBS trade totals, Uganda from Uganda's records (2015-2024) and Ethiopia from EAPP; EPRA peak 2018-2025; EPRA tariff |
| Tanzania | Ember (2024 hydro misses Julius Nyerere: 20% low; solar without a source); no trade file | Economic Survey 2017-2025, NBS 2015-2016 (Mainland); capacity from 2017; imports by partner; peak; EWURA tariff |
| Somalia | Ember (flat about 350 GWh; capacity 60 MW) | UNSD 2015-2021, capacity 2015-2023; Mogadishu tariff |
| Uganda | Ember (2024 11% low, hydro flat 2022-2024); EAPP net file with Kenya reversed | ERA 2015-2025, capacity, trade by partner 2015-2024 (a net exporter), peak 2017-2024, tariff |
| Rwanda | Ember (2024 repeats 2023; Ruzizi II as domestic hydro); EAPP net file (Uganda only) | RURA and NISR 2015-2024 (2016 left out); REG capacity on 30 June; RURA flows by line with the shared plants; peak 2017-2023; RURA tariff |
| Burundi | Ember (Ruzizi plants as hydro and as imports: demand 110-190 GWh high); no trade file | REGIDESO 2015-2025; AREEN capacity 2021-2024; imports by source; 2016 peak; tariff |
| DR Congo | Ember (1.0 to 2.5 TWh of solar in 2021-2024 from a unit error in the regulator's 2022 report); no trade file | SNEL and Busanga 2016-2025; SNEL capacity; SNEL trade totals with neighbours' records by partner; SNEL tariff |
| Madagascar | Ember (229 to 832 GWh above JIRAMA: the Ambatovy mine's coal, solar 5 to 7 times UNSD's) | JIRAMA 2015-2025; Ember capacity kept; JIRAMA tariff (households) |

## Countries

**Egypt.** EEHC annual reports, fiscal years 2014-15 to 2024-25. "Generated and purchased"
energy, private plants included:
- Thermal: steam, gas-turbine and combined-cycle plants, which EEHC does not split by fuel.
- Solar: includes the whole 140 MW Kuriemat hybrid plant, of which 20 MW is solar.
- Other: isolated units and purchases from industry.

Further blocks:
- **Trade:** by partner: Libya and Jordan every year, Sudan from 2019-20. Jordan takes 299-683 GWh a year and was missing from the explorer. In-kind exchanges, partner not stated, are under other (exports in 2019-20, about 90 GWh each way from 2021-22); 2019-20 exports are 982 GWh with them, as later reports chart it.
- **2023-24 exports to Libya and Sudan:** EEHC prints its 2022-23 figures again (446 and 532), and EAPP's quarters contradict both, so they are left under other.
- **Peak:** 28,015 MW (2014-15) to 38,000 MW (2024-25), with dates. 2023-24 was served load under load shedding.

**Libya.** GECOL's website is unreachable and its reports are not online.
- **Sources:** GECOL's returns to the Arab Union of Electricity for 2015-2018, and GECOL's tables in the statistics bureau's 2023 and 2024 yearbooks for 2022-2024. Nothing is published for 2019-2021.
- **Generation:** all plants are thermal (gas and oil, not split).
- **Capacity:** installed capacity stops at 2018.
- **Trade:** GECOL totals; Egypt from EAPP's bulletins where it fits. Tunisia is not published. In 2024 exports exceed imports, as published.

**Sudan.** The Central Bank of Sudan's annual reports carry the Ministry of Water Resources
and Electricity's tables to 2021.
- **Gaps:** the bank could not complete its 2022 and 2023 reports, and its 2024 report has no electricity table.
- **Imports:** from Ethiopia (bank tables) to 2019 and from Egypt and Ethiopia (EAPP) from 2020. Egypt's line opened in 2019 with no calendar figure for that year, so 2019 imports and demand are left empty. Exports to South Sudan are not published.
- **Capacity:** 2025 only, as reported by Sudan to EAPP (3,928 MW installed, 2,202 MW available).
- **Tariff:** none. The 2025 schedule exists only in press reports, and the central bank publishes no 2025 average exchange rate.

**South Sudan and Somalia.** Neither publishes national statistics. Both use the UN
Statistics Division's figures, without the values UNSD marks as estimates:
- **South Sudan:** 2015-2022, all plants, the oil fields' own plants included. Its trade file is removed: the Renk area is supplied from Sudan's grid, but no flow is published, so the old "no interconnection" note was wrong. Ember's capacity is removed too: it shows solar before the first grid plant opened (January 2025).
- **Somalia:** public plants, 2015-2021, capacity 2015-2023. UNSD does not say which territory is covered (Somaliland is shown on its own in the explorer).

**Ethiopia.** Ministry of Water and Energy to 2020-21, EEP from 2021-22 (the two agree where
both exist), fiscal years 2014-15 to 2025-26.
- **Capacity:** the ministry's net installed capacity to 2021-22, then EEP's installed capacity of the interconnected system without the diesel plants being decommissioned.
- **Exports:** totals from the National Bank's annual reports to 2020-21 and from EEP after (the bank counts data mining as exports from 2024-25); partners from EEP.
- **Reppie:** the waste-to-energy plant (from 2019) is inside the ministry's thermal row in 2019-20 and 2020-21; its 25 MW is shown as bioenergy.
- **Peak:** EEP's interconnected system, suppressed by load shedding as EEP notes; no dates.

**Djibouti.** EDD's "production" (via INSTAD and the central bank) includes imports from
Ethiopia; local generation is production minus imports.
- **Generation:** diesel plants to 2022. From 2023 diesel and the Ghoubet wind farm (September 2023), not split. 2019 imports are not published; that year only EDD's supply (605 GWh) is shown, as demand.
- **Capacity:** no annual series is published, so Ember's, which has wind from 2021, is removed.

**Kenya.**
- **Generation:** KNBS Economic Surveys, 2015-2025 (2025 provisional), grid and public mini-grid plants, geothermal on its own. EPRA's half-year figures match KNBS for 2025.
- **Capacity:** on 31 December, without the 200 MW import line from Ethiopia.
- **Trade:** KNBS totals. By partner, Uganda comes from Uganda's own records (ERA, both directions, 2015-2024) and Ethiopia from EAPP's bulletins (2022, 2024-2025). KPLC's partners are by July-June year and are not used.
- **2025 exports:** left unsplit. EAPP's Kenya-Tanzania figure plus Uganda's recorded purchases from Kenya would exceed KNBS's total.
- **Peak:** EPRA, calendar 2018-2025; 2023-2025 are the higher of two half-year peaks.

**Tanzania.** Ministry of Finance Economic Surveys (Mainland), by plant type, 2017-2025; NBS
Statistical Abstract for 2015-2016 (thermal not split into gas and oil).
- **Generation:** "Other" is off-grid stations (in 2015-2016 also small producers). Zanzibar's supply is TANESCO's bulk sale to it. NBS's 2015 total is 41 GWh above the Survey's.
- **Capacity:** from 2017; the 2015-2016 tables count TANESCO's own plants only.
- **Trade:** imports only, by partner from the Survey from 2021 and from Uganda's records before. Exports are not published.
- **Peak:** main grid, 2017-2018 and 2020-2025. 2018 is the higher of two fiscal-year maxima, the later one dated 30 November 2018.

**Uganda.**
- **Generation and capacity:** ERA, 2015-2025.
- **Trade:** totals and partners from ERA, 2015-2024. Uganda is a net exporter, to Kenya, Tanzania, Rwanda and DR Congo. 2025 trade is not yet published, so 2025 demand is empty.
- **Peak:** maximum system demand, exports included, 2017-2025.
- **Bioenergy:** from 2024 some sugar mills' own use is included (182 GWh in 2024), as ERA publishes it.
- **2022 imports by partner:** from ERA's workbook (Kenya 21.3, Rwanda 6.8 GWh), as its annual report's appendix does not add up to its own total.

**Rwanda.** RURA's quarterly statistics, plant by plant (NISR's yearbook for 2021 and 2024).
- **Generation:** gas is Lake Kivu methane, coal is peat. 2016 is left out: its first quarter misses the KivuWatt plant.
- **Capacity:** REG on 30 June, labelled by fiscal year.
- **Trade:** RURA's flows by line: DR Congo (Ruzizi I and Goma), Uganda, and the shared Ruzizi II and Rusumo.
- **Peak:** the highest quarterly peak, 2017-2023.

**Burundi.**
- **Generation:** REGIDESO grid through AREEN's reports, and INSBU's monthly bulletin from 2023. The SOSUMO sugar mill's own output (4 to 7 GWh) is not counted.
- **Imports:** Ruzizi I (DR Congo), Ruzizi II and Rusumo; no exports.
- **Capacity:** AREEN, 2021-2024, all plants in Burundi (micro-hydro and SOSUMO included).
- **Peak:** a single figure, 53 MW in 2016.

**DR Congo.**
- **Generation:** SNEL's own plants and the Busanga plant's deliveries to SNEL (from 2021), 2016-2025. The regulator ARE's compilation is not used: its coverage changes every year as mining self-producers start reporting.
- **Trade:** SNEL totals. No Congolese source names partners: Burundi, Rwanda and Uganda come from their own records and Ruzizi II from SINELAC. Zambia, the main supplier, is in the rest.
- **Peak:** ARE's figure is not shown; its definition is not stated.

**Madagascar.**
- **Generation:** JIRAMA through the regulator ORE (2015-2017) and INSTAT's dashboard (2018-2025). From 2018, thermal plants and solar purchases are one figure ("Other").
- **Capacity:** only fragments are published, so Ember's capacity stays, with a note: it includes the Ambatovy mine's 120 MW coal plant.
- **Trade:** none (island system).

## Tariffs (2025, USD/kWh)

| Country | Households | Industry | Basis |
|---|---|---|---|
| Egypt | 0.0234 | 0.0394 | 300 kWh in two blocks; medium voltage (no industrial category); electricity exempt from VAT; mean of the central bank's daily rates |
| Libya | 0.0075 | 0.0085 | Cabinet Decision 92 of 2023, flat rates; IMF average of the official rate |
| Ethiopia | 0.0337 | 0.0155 | One rate on the whole month (201-300 kWh band) with 15% VAT and the 0.5% fee; medium-voltage industry; five steps, weighted by days |
| Djibouti | 0.2701 | 0.1857 | Domestic first tranche (to 300 kWh); Industriel II; VAT treatment not stated |
| Kenya | 0.2176 | 0.1338 | EPRA's all-in DC3 tariff, July-December (not published for January-June); CI2 energy charge plus monthly pass-through charges without VAT and levies |
| Tanzania | 0.1145 | 0.0616 | T1 single rate; T3-MV energy charge; VAT treatment not stated |
| Uganda | 0.1886 | 0.0869 | Domestic rate with the 81-150 kWh cooking block; large industry average energy charge; four quarters; VAT treatment not stated |
| Rwanda | 0.2179 | 0.0686 | Three blocks with 18% VAT; large industry without; new tariffs from 1 October |
| Burundi | 0.1302 | 0.0741 | Three blocks; medium voltage with subscribed power, single rate; VAT treatment not stated |
| DR Congo | 0.0391 | 0.0735 | SNEL's 2009 grid in dollars, three blocks; medium voltage 400 to 1,599 kW; VAT treatment not stated |
| Madagascar | 0.1026 | none | Economique, two blocks, before VAT (scope of the 100 kWh exemption not settled) and the 10% communal tax; industry pays time-of-use rates only |
| South Sudan | 0.3091 | 0.3418 | JEDCO (Juba), in dollars, April-December, as reported in the press; no VAT |
| Somalia | 0.4100 | 0.4100 | Mogadishu (BECO and Blue Sky), same rate for households and businesses, in dollars |
| Sudan | none | none | Schedule only in press reports; no 2025 average exchange rate |

The previous entries (World Bank and other approximate sources, 2022-2024) are replaced.

## Region charts

The region aggregator used to keep only the years every member above 1% of generation reports. In EAPP four constraints combine:
- Egypt and Ethiopia are left out (fiscal years).
- Libya has no figure for 2019-2021.
- Sudan stops in 2021.
- DR Congo starts in 2016.

With that rule the EAPP generation chart showed 2016-2018 only, and Pan-Arab 2015-2018. The rule
is now, for every region:
- The window runs from the first to the last year at least half of the members above 1% report.
- Every year inside is shown. A year one of those members did not report is drawn pale (bars and
  demand line). The tooltip names the member, and the CSV has a `not_reported` column.
- Smaller members count for the years they have, as before. Fiscal-year members stay out.

EAPP generation now shows 2015-2025: Libya 2019-2021 and 2025, Sudan 2022-2025 and DR Congo 2015
are pale. Pan-Arab shows 2015-2024. Regions whose members all report are unchanged.

## Second check

Two agents re-read every published value in the saved documents (PDF pages, spreadsheet cells,
rendered images), not in the curated tables, and rebuilt each series with the lot's rules:
about 1,900 values and the 28 rows of the EAPP flows table. **No transcription error was
found.** One demand figure was 0.1 GWh off from summing rounded inputs (now built from the
published totals).

Changes made after the check:

- **Kenya.** Uganda now comes from Uganda's own records (2015-2024), which fit KNBS's totals in every year. 2025 exports are left unsplit (EAPP's Tanzania figure plus Uganda's recorded purchases exceed the total). 2025 imports from Uganda are left unknown: EAPP's first quarter of 2025 comes from its website and does not fit EPRA's figures.
- **Egypt.** 2019-20 exports include in-kind energy (982 GWh, as later reports chart them). 2023-24 Libya and Sudan figures are not used.
- **Ethiopia.** The Reppie plant is empty, not zero, where the ministry's thermal row holds it, and its capacity is shown as bioenergy. The export totals and the peak note are reworded (EEP's totals from 2021-22; peaks suppressed).
- **Sudan.** 2019 Egypt imports and demand are left empty, not zero. The peak date is removed: the page gives an "as of" date.
- **South Sudan.** Ember's capacity is removed.
- **Djibouti.** 2019 demand comes from EDD's published supply.
- **Tanzania.** 2015-2016 capacity is removed (TANESCO's own plants only, a false jump in 2017). The 2018 peak is added, from two fiscal-year maxima.
- **Uganda.**
  - 2022 imports by partner from ERA's workbook (the report's appendix does not add up).
  - The 2018 peak date corrected and a 2025 peak added.
  - Sugar mills' own use from 2024 stated.
- **Burundi.** 2023 capacity added from AREEN's 2023 report.
- **DR Congo.** Household tariff on three successive blocks (0.0391). Neighbours' zero flows are kept as zero.
- **Madagascar.** 2025 from INSTAT's later edition. Thermal 2016 without the 1.7 MWh of solar. Capacity note on Ambatovy.
- **Wording.** About 30 notes and sources follow the checkers' wording.

Mirror flows were compared both ways:
- DR Congo with Burundi, Rwanda and Uganda agree exactly.
- Kenya's exports fit Uganda's purchases every year to 2024.
- The rest differ within the sources' own bases (Rwanda reports the Uganda line gross each way; Djibouti's imports differ from EAPP by -6% to +10%).


## Open items

- **Country notes:** 5 figures in lot 5 notes now differ by more than 15% from the reviewed data (Sudan, Somalia, DR Congo, Libya, Rwanda): `docs/NOTES_QA.md`.
- **Sudan:** nothing published since 2021; no tariff.
- **Libya:** 2019-2021 and capacity after 2018.
- **South Sudan and Somalia:** UNSD only. Somalia's territory is not stated.
- **EAPP:** 2023 flows (fourth-quarter bulletin) and the borders outside the pool (Egypt-Jordan is in Egypt's file).
- **Egypt:** monthly totals for 2022-2025 exist (central bank, Table 49), at total level only.
- **DR Congo:** peak definition; 2015.
- **Madagascar:** capacity series; industry tariff.
- **Kenya:** all-in tariff for January-June; 2025 imports from Uganda (EAPP's first-quarter figure).
- **Egypt:** 2023-24 exports to Libya and Sudan.
- **Djibouti:** peak and capacity.
