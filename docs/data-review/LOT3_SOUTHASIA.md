# Lot 3: South Asia (20 December 2026)

Seven countries: Pakistan, Bangladesh, Sri Lanka, Nepal, Bhutan, Afghanistan, Maldives (India
was the pilot). Rules and decisions: [README.md](README.md). Pipeline:
`tools/pipelines/southasia_national.py`, with peaks for Bangladesh, Sri Lanka and Bhutan in
`europe_peaks.py`, run by `tools/build_all.py`. National tables: `data-source/raw/<ISO3>/`.
Source inventories with every page and link: [sources/PAK.md](sources/PAK.md),
[sources/BGD.md](sources/BGD.md), [sources/LKA.md](sources/LKA.md), [sources/NPL.md](sources/NPL.md),
[sources/BTN.md](sources/BTN.md), [sources/AFG.md](sources/AFG.md), [sources/MDV.md](sources/MDV.md).

## Fiscal years

Pakistan and Bangladesh publish by fiscal year (July to June), Nepal by its own (mid-July to
mid-July). Decision 2 of the review applies: a series becomes calendar years only where monthly
figures exist for all of it; otherwise it stays by fiscal year, labelled "2024-25", and is never
mixed with calendar years or added to other countries' calendar years. The explorer now shows
fiscal-year supply, peak and trade series with their labels (axes, tooltips, the Load tab's
figures, CSV downloads), keeps them out of region totals (the region caption says so), and the
AI assistant receives the labels. Ember had relabelled fiscal years as calendar years for
Bangladesh and Nepal.

Region charts: members under 1% of a region's generation or capacity (here the Maldives and
Afghanistan) no longer narrow the region's common window; they count for the years they have
and the caption lists the years they lack. Net trade by country shows every year at least half
the members report, each member's missing years listed.

## What changed

| Country | Before | Now |
|---|---|---|
| Pakistan | Ember; Comtrade trade with Iran (1,140 GWh in 2016, 180 in 2017) | Ember kept, its solar flagged; NEPRA grid demand, NTDC peak and NEPRA imports from Iran by fiscal year; NEPRA tariff |
| Bangladesh | Ember (fiscal years labelled as calendar, captive gas estimated); no trade file | BPDB generation and capacity by fiscal year from 2015-16 (grid only); PGCB imports and peaks by calendar year; 2024 tariff order |
| Sri Lanka | Ember (2025 estimate; capacity from an older release) | CEB gross generation 2015-2024, capacity 2015-2025 with rooftop solar, peaks; PUCSL tariffs |
| Nepal | Ember (fiscal years labelled as calendar; 2023 repeated 2022); no trade file | NEA generation, demand, trade, capacity and peak by fiscal year; ERC tariff |
| Bhutan | Ember (demand 11.6-12.5 TWh from 2021: exports no longer subtracted); no trade file | NSB generation and trade with India by calendar year, BPC peaks, ERA tariffs; Ember capacity kept |
| Afghanistan | Ember (coal that does not exist, off-grid solar); no trade file | NSIA generation and imports by partner, 2015-2021; Ember capacity kept; unsourced tariff removed |
| Maldives | Ember (resorts left out, 80 MW of gas that does not exist) | URA's national study, 2018-2022, resorts included; URA tariff |

## Pakistan

**Generation: Ember kept.** It is by calendar year and matches NEPRA's monthly data within 1%
for every fuel but solar in 2022-2024. Ember's solar (7.7, 11.5, 20.2 and 36.2 TWh in
2022-2025) is its own estimate of rooftop and off-grid solar; NEPRA's metered grid solar is
about 1.1-1.4 TWh. Ember's +12.8% in 2025 is that solar (+16.1 TWh); the national grid's
generation rose 2.5%. The caption says so. NEPRA's national series exists by calendar year only
for 2022-2024 (monthly tables), too short to replace Ember.

**Beside it, by fiscal year 2014-15 to 2024-25:**
- Grid demand: NEPRA's national generation (K-Electric included, captive use and rooftop
  self-consumption not) plus imports from Iran: 108.9 TWh in 2014-15, 135.1 TWh in 2024-25.
- Peak: recorded maximum demand served by the national grid, supply to K-Electric included but
  not K-Electric's own plants (16,233 to 24,564 MW): NTDC's Power System Statistics to 2021-22,
  NEPRA's State of Industry Reports from 2022-23 (2023-24: 24,485 MW in the 2025 report, 25,516
  in the 2024 one). No national peak is published.
- Grid demand 2024-25 leaves out 1.4 TWh of net-metered exports that 2023-24 counts: on the same
  basis the change is -0.4%, not -1.5% (said in the note).
- Trade: imports from Iran, 378-555 GWh a year (Comtrade had 1,140 GWh in 2016 and 180 in 2017).

Capacity stays Ember: NEPRA counts contracted capacity (its 2025 drop of 4,767 MW is terminated
contracts, not closures).

## Bangladesh

**Generation, demand and capacity: BPDB by fiscal year (July to June), grid only.** Ember's year
Y is BPDB's fiscal year ending in June of Y, and its gas is 13-24 TWh above BPDB's every year
(captive plants, which no official source publishes). Its 2024 and 2025 imports (10.0 and 14.7
TWh) leave out most of the Godda plant. BPDB: gas, oil, coal, hydro, solar (with wind until
2022-23), imports; demand = grid generation plus imports, 52.2 TWh in 2015-16 to 101.2 TWh in
2024-25. 2014-15 is left out: BPDB's figures for it exclude rural electrification (45.8 TWh with
it, 43.7 without, and no fuel split on the wider basis). Captive and off-grid generation are not
shown (not published). A calendar series by
fuel was possible only from PGCB's operational reports, which count BPDB's plants gross and
miss 9.4 TWh (likely the S.S. Power coal plant) between August 2023 and July 2024: not used.
Capacity: BPDB on 30 June from 2015-16 (2017-18's printed total is 300 MW above its parts).

**Imports by calendar year: PGCB's monthly reports** (summed by fiscal year they equal BPDB's
totals, except imports in 2017-18, 14 GWh lower, and 2018-19, 170 GWh lower), 3.6 TWh in 2015 to
17.2 TWh in 2025, all across the Indian border (Godda and, from
November 2024, Nepal's sales through India). India's CERC figures for Bangladesh match PGCB's
imports without Godda within -3.6% to +1.0%: CERC leaves Godda out (`trade/IND.json` note
corrected).

**Peak: PGCB's monthly maximum generation** (imports included), calendar year, 8,177 MW in
2015 to 16,794 MW on 23 July 2025 at 21:00. The monthly maxima reproduce BPDB's 11 fiscal-year
peaks to the MW.

## Sri Lanka

**Generation: CEB gross generation 2015-2024** (Sales and Generation Data Books), calendar year,
fuel by fuel. Ember was CEB's figure rounded until 2023; its 2024 wind is 170 GWh low and its
2025 (18.6 TWh) is an estimate: CEB's gross 2025 is not out yet (only the net 17.8 TWh), so the
series ends in 2024. Rooftop solar is counted from 2018, and only what is fed into CEB's network.

**Capacity: CEB Statistical Digests 2015-2025,** rooftop solar on CEB's network included in
solar (1,935 MW in 2025), so generation and capacity cover the same plants from 2018; the 2015
IPP solar and bioenergy line is not split and is shown as solar. Ember's current
release has no Sri Lankan capacity by fuel, and the older one had 490 MW of oil every year
against CEB's 924-1,309 MW.

**Peak: CEB night maximum demand,** 2,283 MW (2015) to 2,896 MW on 30 October 2025.

## Nepal

**NEA by fiscal year (mid-July to mid-July), 2014-15 to 2025-26** (2025-26 provisional).
Ember's year t is NEA's fiscal year starting in July of t; it adds 322 GWh of solar and 10 GWh
of wind NEA does not report, repeats 2022 in 2023 and is 19% low in 2024. Generation is not
split by fuel: private solar output is not published apart, so hydro includes it (NEA's own
solar, 33-34 GWh, is shown). Demand = generation plus imports minus exports. Nepal has been a
net exporter since 2023-24 (3,965 GWh of exports in 2025-26, 148 GWh of it sold to Bangladesh
through India). Capacity at the end of each fiscal year (the 2015-16 and 2024-25 reports were not
found); private solar is inside hydro until 2020-21 and bagasse until 2021-22.
Peak: the Load Dispatch Centre's national demand, exports excluded, from 2018-19 (load shedding
ended in May 2018): 1,320 MW to 2,479 MW (28 June 2026).

## Bhutan

**NSB statistical yearbooks, calendar year** (every Bhutanese publisher reports January to
December). Ember's demand stopped subtracting exports to India from 2021 (11.6-12.5 TWh);
generation plus imports minus exports from NSB's tables gives 2.8 TWh (2021) to 9.3 TWh (2025), the rise being heavy industry and data
centres. Generation 15.9 TWh in 2025 with Punatsangchhu-II. Trade: exports to and imports from
India; Grid-India's 2025 net import from Bhutan (6,760 GWh) is within 3% of NSB's 6,591.
Capacity stays Ember (within 0.5% of the national figures, which miss 2023). Peak: BPC's
national coincidental peak, 337 MW (2015) to 1,477 MW (8 November 2025).

## Afghanistan

**NSIA statistical yearbooks, 2015-2021.** NSIA's fiscal years 1394-1400 run from late
December to late December and NSIA equates them with calendar years (fiscal year 1395 is "the
calendar year 2016"); Uzbekistan's calendar-year exports match NSIA's imports from it within
0.6 GWh in 2018 and 2019. From 1401 NSIA uses solar years (March to March) without monthly data:
not shown. NSIA's 1401 edition restates 2021 at 1,061 GWh without stating the basis; the fiscal-
year figure (1,298 GWh) is kept, and the note says so. Generation: hydro, gas (the Mazar and
Bayat plants, Sheberghan gas), oil (Kabul's
diesel plants and diesel sets), solar. Ember's coal does not exist in any official table. Imports
by partner (Uzbekistan, Tajikistan, Turkmenistan, Iran) to 2020, total only in 2021: 3.8 TWh
(2015) to 5.3 TWh (2021), four fifths of demand. Capacity stays Ember (no official series). The
unsourced tariff entry is removed.

## Maldives

**URA's Energy Supply and Demand Study 2018-2022** (August 2025), the only national figures:
all inhabited islands, the airport and resorts (787 GWh of the 1,886 GWh in 2022); industrial
islands are not covered. Ember (790-855 GWh) leaves resorts out and has 80 MW of gas capacity
that does not exist. Capacity covers the utilities only (STELCO, FENAKA). No peak is published.

## Tariffs (2025, USD/kWh)

Households: the price for a household using 300 kWh a month where the tariff's blocks are
stated to apply to successive slices of use (Sri Lanka, Nepal, Bhutan, as for Azerbaijan in
lot 2), otherwise the rate of the band containing 300 kWh; taxes the household pays included. Industry:
a named category's energy rate without VAT. Fixed and demand charges are left out except Sri
Lanka's monthly fixed charge. A tariff that changed during 2025 is weighted by days in force.

| Country | Households | Industry | Source |
|---|---|---|---|
| Pakistan | 0.140 (201-300 kWh, unprotected, three tariffs by days, 18% sales tax) | 0.110 (B2(a)) | NEPRA uniform tariff, SROs 1039 and 590; SBP rate |
| Bangladesh | 0.065 (201-300 kWh, 5% VAT) | 0.089 (MT-3, 11 kV) | S.R.O. 43-Law/2024; Bangladesh Bank rate |
| Sri Lanka | 0.149 (300 kWh, three tariffs, 2.5% SSCL levy) | 0.048 (I-2, day rate) | PUCSL; CBSL rate |
| Nepal | 0.066 (15 A, 300 kWh, blocks) | 0.059 (132 kV) | ERC order 2078; IMF rate |
| Bhutan | 0.025 (urban, 300 kWh, two blocks) | 0.020 (HV industry; January-June rate from BPC's report) | ERA; RMA rate (from the IMF) |
| Maldives | 0.115 (201-300 kWh, cut on 1 June; fuel surcharge or discount left out) | none (no industrial tariff) | URA; MMA rate |

The old values (0.045-0.16, unsourced) are replaced; Afghanistan's is removed.

## Open

- Pakistan: a national calendar-year series before 2022; NTDC's 48th and 49th statistics.
- Bangladesh: captive and off-grid generation (not published); imports by route by month.
- Sri Lanka: CEB's gross generation for 2025 (Data Book 2025).
- Nepal: calendar-year energy (daily dispatch reports are on a blocked site).
- Afghanistan: 2022 onwards (solar years without monthly data), capacity, peak, tariff.
- Maldives: 2015-2017 and 2023-2025.
- Country notes: realign the figures that changed (`docs/NOTES_QA.md`).

## Verification

A second, independent pass (20 December 2026) re-read every published value and peak date in
the documents themselves (scanned pages as images, spreadsheets with pandas), not in the curated
tables: **639 values and 41 dates, no transcription error**, no sampling. It confirmed that
CERC's Bangladesh figure leaves out Godda (PGCB's other routes, summed April to March, are within
-3.6% to +1.0% of CERC).

Corrected after the check:
- Rounding: demand is now built from the unrounded fuels (11 values moved by 0.1 GWh), and values
  ending in 5 round up (5 values).
- Afghanistan's 2021 partners are empty, not zero (only the total is published); Sri Lanka's
  capacity no longer carries zeros for a category CEB stops printing after 2015.
- Bangladesh starts in 2015-16 (2014-15 excludes rural electrification).
- Tariffs: Pakistan weighted by days over its three 2025 tariffs (the April relief is SRO 590);
  Nepal by blocks (ERC order and NEA's billing method); Sri Lanka with the 2.5% SSCL levy.
- Notes: Pakistan's peak source (NEPRA from 2022-23) and grid-demand break, Nepal's capacity and
  provisional 2025-26, Afghanistan's restated 2021, Sri Lanka's rooftop solar from 2018, the
  Maldives' rate citation and fuel surcharge, Bhutan's urban household.
- Source inventories: corrections listed at the top of each file.

The whole chain (Ember refresh, national sources, peaks), run twice, gives identical files.

## Rebuild

```bash
python tools/pipelines/reconcile_supply.py --only=PAK,BGD,LKA,NPL,BTN,AFG,MDV   # Ember refresh
python tools/pipelines/southasia_national.py
python tools/pipelines/europe_peaks.py
```
