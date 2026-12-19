# Lot 2: Black Sea (19 December 2026)

Five countries: Romania, Bulgaria, Georgia, Armenia, Azerbaijan (Türkiye was the pilot).
Rules and decisions: [README.md](README.md). Pipelines: `tools/pipelines/eurostat_supply.py`,
`eurostat_trade.py`, `eurostat_tariffs.py` (Romania, Bulgaria, Georgia), `blacksea_national.py`
(Armenia, Azerbaijan, Georgia's trade and 2025), `europe_peaks.py`, run by `tools/build_all.py`.
The old `geo_pipeline.py`, `arm_pipeline.py` and `aze_pipeline.py` are removed. National tables:
`data-source/raw/<ISO3>/`. Source inventories with every page and link:
[sources/GEO.md](sources/GEO.md), [sources/ARM.md](sources/ARM.md), [sources/AZE.md](sources/AZE.md),
[sources/PEAKS_ROU_BGR.md](sources/PEAKS_ROU_BGR.md).

## What changed

| Item | Before | Now |
|---|---|---|
| Generation, demand | Ember (Romania, Bulgaria, Armenia); ESCO with its own fuel names (Georgia, from 2017); SSC with its own fuel names and final consumption as "demand" (Azerbaijan, to 2024) | Eurostat (Romania, Bulgaria 2015-2025; Georgia 2015-2024 plus GSE 2025); ArmStat (Armenia); SSC (Azerbaijan), 2015-2025, the explorer's fuel names |
| Capacity | Ember; Georgia from a 2022 planning file, 2022-2025 extrapolated; Azerbaijan with an added "estimated" 1,200 MW | Ember (Romania, Bulgaria); ArmStat; SSC; Georgia: see below |
| Trade | ENTSO-E physical flows (Romania, Bulgaria); Georgia without transit, from 2019; Armenia built on interpolated years and a press aggregator; Azerbaijan compiled from news sites, with an "imports from Armenia" row | Eurostat by partner (Romania, Bulgaria); GSE balances (Georgia); ArmStat and the energy ministry (Armenia); SSC totals and Ministry of Energy partners (Azerbaijan) |
| Peak demand | None | ESO (Bulgaria), Transelectrica (Romania), GNERC (Georgia); none published for Armenia and Azerbaijan |
| Tariffs | Approximate, unsourced | Eurostat 2025 (Romania, Bulgaria, Georgia), PSRC (Armenia), Tariff Council (Azerbaijan) |

## Romania and Bulgaria

**Supply: Eurostat,** as for lot 1. Ember is within 1.6% (Romania) and 0.4% (Bulgaria) over
2015-2024; its 2025 estimate is 3.4% low for Romania (49.8 against 51.5 TWh) and 5.1% low for
Bulgaria (38.0 against 39.9 TWh). Net imports equal the trade files within 0.1 GWh.

**Capacity: Ember kept.** Nuclear, hydro, wind and solar equal Eurostat; thermal is 1.5-2.5 GW
above Eurostat's in Romania (2020-2024) and Bulgaria (2016-2020), not proven wrong.

**Trade: Eurostat by partner,** replacing ENTSO-E physical flows. Net imports, TWh (ENTSO-E /
Eurostat): Bulgaria 2015 -7.5 / -10.6, Romania 2015-2017 -7.3 / -6.7, -5.8 / -5.0, -4.1 / -2.9;
other years within 0.2 TWh. The two sides of the Romania-Bulgaria border differ (Romania reports
5.9 TWh of imports from Bulgaria in 2024, Bulgaria 2.3 TWh of exports to Romania): each file
shows its own country's figures, as in lot 1.

**Peaks** ([sources/PEAKS_ROU_BGR.md](sources/PEAKS_ROU_BGR.md)):
- Bulgaria, ESO statistical pocketbooks: gross hourly peak with date and hour, 2015-2025
  (7,332 MW on 20 February 2025, 19:00). ENTSO-E's 2025 hourly load has 7,337 MW in the same hour.
- Romania, Transelectrica annual reports: net of plants' own use, hourly, month only (8,370 MW in
  February 2025). ENTSO-E's 2025 hourly load peaks 512 MW higher (8,882 MW on 19 February): its
  Romanian load has been 500-650 MW above the net figure every year since 2019, a definition
  difference. Transelectrica's grid plans give a gross peak for 2019, 2021 and 2023 only: not used.

**Tariffs:** Eurostat 2025: Romania 0.272 (households) and 0.189 USD/kWh (industry), Bulgaria
0.150 and 0.145. The old values (0.138 and 0.110 for households) were half of Romania's.

## Georgia

**Generation and demand: Eurostat 2015-2024,** which Georgia reports as an Energy Community
member, **plus 2025 from GSE's balance.** ESCO's balances equal Eurostat within 0.1% in 2017-2024
and GSE's 2024 total is Eurostat's to the MWh (14,234.1 GWh), so the 2025 figure (13,837.7 GWh)
extends the same statistics. Gross generation; Abkhazia's consumption is on the demand side.
The ESCO series used before started in 2017 and used fuel names the region charts did not add up
("Hydro Reservoir", "Hydro RoR").

**Trade: GSE's actual balances, 2015-2025.** Eurostat books all of Georgia's trade as "not
specified". Transit (Azerbaijan and Russia to Türkiye, Russia to Armenia, Armenia to Türkiye) is
counted as imports from its origin and exports to its destination, so the totals equal Eurostat's
in every year 2015-2024. The old file (GNERC, 2019-2025) left transit out and differed by 0.2-0.3
TWh of net imports in 2019-2021. Russia's imports include the supply of Abkhazia (724 of 971 GWh
in 2025). ESCO's partner rows are wrong or incomplete in 2019, 2020, 2022 and 2025 and are not
used. Mirror checks: Armenia's imports from Georgia and Azerbaijan's exports to Georgia and
Türkiye equal Georgia's figures (2024-2025: to the GWh).

**Capacity: GNERC annual reports, installed capacity at the end of 2017-2024** (2016 has a
total only, so the consecutive series starts in 2017; 2025 is not published yet). Eurostat's net maximum capacity is
290-700 MW lower in hydro, by a gap that moves from year to year (2019: Eurostat's hydro falls,
GNERC's rises) and is not explained by either source; GSE's list of plants (4,598 MW at the end
of 2024) is close to GNERC's 4,592. The old block came from a 2022 planning file, with 2022-2025
extrapolated. Thermal includes the 13 MW Tkibuli coal plant until 2020 and is shown as gas.
Net-metering micro plants (144 MW in 2024, 321 MW in 2025, mostly solar) are not included.

**Peak: GNERC activity report 2025, annex 4** (system peak load, 2013-2025): 2,535 MW in 2025,
a summer peak; ENTSO-E's 2025 hourly load peaks at 2,508 MW on 30 July. Dates from GSE's annual
reports where the value matches (2015-2017, 2021, 2022). GSE gives 2,035 MW for 2019 and GNERC's
own chart 2,112 MW for 2020, against 2,062 and 2,099 in the annex: the annex series is kept and
those dates are left out; 2023's date is left out too (GSE's text says 2,328 MW, its table 2,228).
The definition (hourly or instantaneous) is not published.

**Tariffs: Eurostat 2025** (Georgia reports retail prices): 0.084 USD/kWh for households, 0.092
for industry. GNERC's regulated household tariffs (12.7-19.9 tetri/kWh without VAT by band) are in
[sources/GEO.md](sources/GEO.md); large industry buys on the wholesale market.

## Armenia

**Generation, demand, capacity: ArmStat** (Statistical Yearbook, energy chapter, editions
2020-2026, each year from the latest edition that covers it). Gross generation; demand =
generation + imports - exports from the same balance.

| GWh | 2015 | 2018 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|
| Ember (before) | 7,550 | 7,590 | 7,720 | 9,880 | 8,650 | 9,030 | 8,620 |
| ArmStat (now) | 7,798 | 7,791 | 7,749 | 9,190 | 8,806 | 9,386 | 10,010 |

Ember's 2022 hydro (2,850 GWh) is ArmStat's nuclear figure (2,846); its 2025 is 13.9% low; its
nuclear is the plant's net delivery, 7-8% below the gross figure. From 2022 ArmStat's solar
includes the regulator's estimate of rooftop self-use (159-289 GWh a year), a series break.
Solar and wind are given together before 2018 (2-4 GWh, shown as other renewables). Capacity
3.5 GW (2015) to 4.7 GW (2025), rooftop solar of self-producers included from 2022.

**Trade: ArmStat totals,** partners from ArmStat (2021-2025) and the energy ministry's balances
(2018-2019); not published for 2015-2017 and 2020. Iran's 2018-2019 exports are the total minus
the other partners in the same document, which gives Iran's share as about 95%. Flows with
Nagorno-Karabakh in the ministry's balances (2018-2019, 2021-2022) are in "Other or not
specified". The old file had no imports for 2015-2020 (ArmStat: 174-320 GWh a year) and exports
200-580 GWh too low in 2016-2018 and 2020. Imports from Georgia include Russian electricity
transiting Georgia (141 GWh in 2021).

**Peak: none.** No annual peak is published by the regulator or the statistics office; the system
operator's site (epso.am) could not be reached.

**Tariffs: PSRC** (decision 478-N as amended, unchanged through 2025), AMD/kWh with VAT:
households 201-400 kWh a month 48.48 by day, 110 kV customers 41.98 by day (34.98 without VAT,
20%). At the Central Bank's 2025 average (387.01 AMD per USD): 0.125 and 0.090 USD/kWh.

## Azerbaijan

**Generation, demand, capacity: SSC** (State Statistical Committee, tables 5.4, 3.1.18, 5.3),
2015-2025, Nakhchivan included. 2015-2024 equal the tables used before; 2025 is new.

- **Demand was wrong by 6-7 TWh.** The old "demand" was SSC's final consumption (17.6 TWh in
  2015), not generation plus net imports (24.5 TWh). The gap is the energy sector's own use (3.9
  TWh, mostly oil and gas extraction) and grid losses (2.9 TWh). Demand is now 24.5 (2015) to
  27.7 TWh (2025).
- **Fuels:** gas = all thermal plants, public and autoproducers (thermal includes some fuel oil:
  about 7-11% of fuel input in 2015-2016); bioenergy = waste incineration.
- **Capacity: SSC as published,** 7.8 GW (2015) to 8.6 GW (2025). The old file's constant
  3,461 MW of "CCGT" and an "estimated" 1,200 MW had no source. The Ministry of Energy's totals
  are 1.2-1.3 GW higher than SSC's in 2024-2025, and SSC's thermal dips in 2024 (5.7 GW) and
  jumps in 2025 (6.9 GW), unexplained.

**Trade: SSC balance totals** (transit included), **partners from the Ministry of Energy's annual
reports** (2018-2025, by contract partner; they add up to the totals within 2.5 GWh). 2015-2017
only as totals ("Other or not specified"): the customs statistics have partners but other totals.
No official source has any trade with Armenia (the old file had an "imports from Armenia" row).
Exports to Türkiye cross Georgia. Mirror: Azerbaijan's exports to Georgia and Türkiye equal
Georgia's imports from Azerbaijan within 2.4 GWh from 2018 (1,011.4 GWh both sides in 2025).

**Peak: none.** AzerEnerji announced an all-time record of 4,871 MW on 6 August 2025 (15:00);
no annual series is published, and whether a later 2025 hour was higher is not stated, so it is
not shown. The old pipeline's peaks (4,812-5,333 MW, never published) came from a load factor.

**Tariffs: Tariff Council decision No 19 of 29 December 2024** (in force 2 January 2025), qəpik/kWh
with VAT: households 8.4 for the first 200 kWh a month, 10.0 for 200-300, 15.0 above; industry
and agriculture 10.6. At the Central Bank's 2025 average (1.7000 AZN per USD, the same every
month) and 18% VAT: households at 300 kWh a month pay 8.93 qəpik on average, 0.053 USD/kWh with
VAT; industry 0.053 USD/kWh without VAT. The 18% comes from the State Tax Service's current
extract of the Tax Code (article 173.1); the dated legal text could not be downloaded.

## Load profiles

Romania, Bulgaria and Georgia: ENTSO-E 2025, unchanged ([sources/HOURLY_LOAD.md](sources/HOURLY_LOAD.md)).
Armenia and Azerbaijan publish no hourly load.

## Map layers

GEM's operating capacity against the explorer: Romania 22.4 against 24.9 GW (GEM wind 5.5 GW
against 3.3, solar 3.6 against 6.2), Bulgaria 13.1 against 17.1 GW (solar 3.5 against 5.9),
Armenia 2.8 against 4.7 GW (no rooftop solar in GEM). Plant databases count differently;
nothing changed.

## Open

- Armenia: annual peak (system operator's reports), partners for 2015-2017 and 2020.
- Azerbaijan: annual peak series; the Ministry's and SSC's capacity disagree by 1.2-1.3 GW.
- Georgia: the TSO's Ten-Year Network Development Plan (historical peaks) could not be found.
- Romania and Bulgaria thermal capacity (Ember against Eurostat).
- Country notes: realign the figures that changed (`docs/NOTES_QA.md`).

## Verification

A second, independent pass (19 December 2026) re-read every published value from the documents
themselves (ArmStat PDFs, SSC tables, GSE balances, GNERC, MTAI and Ministry of Energy reports,
ESO and Transelectrica, tariff decisions, central bank tables), not from the curated tables, and
downloaded 12 documents again (byte-identical to the repo's copies): **630 of 630 values equal**,
no sampling. Georgia's trade totals equal Eurostat's within 0.4 GWh (2016, whole GWh in
Eurostat). Romania, Bulgaria and Georgia against Eurostat with a second decoder: 32 country-years
and 239 partner values equal.

Corrected after the check: Azerbaijan's bioenergy rounded to 0.1 GWh (a tiny biomass row left four
decimals) and its note names biomass; Georgia's trade note names the Armenia-to-Türkiye transit;
three sentences of the source inventories (Armenia's exports to Georgia, Georgia's 2023 peak date,
Azerbaijan's waste-plant capacity). Kept as published: the Ministry of Energy's split of
Azerbaijan's trade, 2.4 GWh above SSC's total in 2018 exports and within 0.1 GWh otherwise.

The whole chain (Ember refresh, Eurostat, national sources, peaks) run twice gives identical files.

## Rebuild

```bash
python tools/pipelines/eurostat_supply.py
python tools/pipelines/eurostat_trade.py
python tools/pipelines/europe_national.py
python tools/pipelines/blacksea_national.py   # after eurostat_supply.py
python tools/pipelines/europe_peaks.py
python tools/pipelines/eurostat_tariffs.py --countries BGR ROU GEO
```
