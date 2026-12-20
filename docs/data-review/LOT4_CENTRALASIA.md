# Lot 4: Central Asia (20 December 2026)

Five countries: Kazakhstan, Kyrgyz Republic, Tajikistan, Turkmenistan, Uzbekistan. Rules and
decisions: [README.md](README.md). Pipeline: `tools/pipelines/centralasia_national.py`, with
Kazakhstan's peak in `europe_peaks.py`, run by `tools/build_all.py`. National tables:
`data-source/raw/<ISO3>/`. Source inventories with every page and link:
[sources/KAZ.md](sources/KAZ.md), [sources/KGZ.md](sources/KGZ.md), [sources/TJK.md](sources/TJK.md),
[sources/TKM.md](sources/TKM.md), [sources/UZB.md](sources/UZB.md), and
[sources/CAPS.md](sources/CAPS.md) for the regional dispatch centre's flows.

## Thermal plants not split by fuel

No statistics office in the region publishes electricity output by fuel for its thermal
plants (Kazakhstan's BNS and the Kyrgyz NSC print fuel inputs only). Ember's coal, gas and oil
split is therefore its own: for Kazakhstan it has 0.8 to 5.7 TWh less coal and 0.5 to 5.8 TWh
more gas than the system operator KEGOC in the five years KEGOC publishes a split. The explorer
shows these plants as one category, "Thermal", with a note; it does not estimate a split.
Turkmenistan's UNSD "combustible fuels" are shown the same way (its plants are gas-fired, some
turbines able to run on diesel).

## UN Comtrade replaced

Customs records miss most of the region's flows: Kyrgyz imports from 2016 (zero or a unit
error), Tajik exports to Afghanistan in 2015-2017, Kazakh exports to Russia in 2017-2022, and
every Turkmen export (Turkmenistan does not report). Trade now comes from the national
balances (totals) and, by partner, from the system operator (Kazakhstan), the regional
dispatch centre CDC Energiya in Tashkent, and Afghanistan's import records. A partner split is
kept only where it matches the national total within 0.5% (so a split total can be up to 0.5%
above the national one, as for Kyrgyz imports in 2021-2022); where the dispatch centre's flows
add up to more, the year is shown unsplit. A partner not named in a
year is shown empty, not zero, while part of the total is unassigned.
`comtrade_pipeline.py` and `owid_pipeline.py` no longer cover these five countries, and the
old SIAT enrichment for Uzbekistan (`uzb_pipeline.py`) is retired.

## What changed

| Country | Before | Now |
|---|---|---|
| Kazakhstan | Ember (coal and gas split its own; 2019 demand 2.6 TWh low in the release shown; 2025 0.9 TWh above BNS); Ember capacity; Comtrade trade | BNS generation 2015-2025 by plant type and balance; KEGOC capacity 2020-2025, trade by partner 2016-2025 and peak 2017-2025; Almaty tariff |
| Kyrgyz Republic | Ember (2024 hydro 1.1 TWh high; the current release has 2025 at 12.9 TWh, 16% low); Comtrade trade with most imports missing | NSC generation, capacity and balance 2015-2025; partners from CDC Energiya where they fit; NESK and Cabinet tariff |
| Tajikistan | Ember (gas that TajStat does not show in 2019-2021, round hydro in 2023-2024, 2025 demand 2.6 TWh low); Comtrade trade without Afghanistan | TajStat generation and balance 2015-2025, capacity 2015-2024; partners from CDC Energiya and Afghanistan's records; tariff resolutions |
| Turkmenistan | Ember (2016 repeats 2015, 2023 repeats 2022, 2024 from another source, solar without an official basis); no trade file | UNSD generation 2015-2024 (2023 empty), exports 2015-2018 and 2020-2021 by partner from the importers; 2017 business tariff, no household price |
| Uzbekistan | OWID and Ember to 2023, SIAT's solar and wind spliced in; SIAT capacity to 2023; Comtrade trade (zero in 2015-2016) | SIAT generation, supply and capacity 2015-2025 (2025 preliminary), hydro from UNSD; UNSD and stat.uz gross trade; Resolution No. 204 tariff |

## Kazakhstan

**Generation: Bureau of National Statistics (BNS), 2015-2025,** main producers and
autoproducers together: thermal (coal, gas and oil, one figure), hydro, wind, solar and
biogas. For 2015-2020 BNS prints the thermal figure; from 2021 it is the energy balance's total
output minus the renewables, which BNS prints. The plant types add up to the energy balance,
which in 2018, 2022, 2024 and 2025 is 47 to 307 GWh above BNS's industrial production series;
both are BNS's, neither revision is explained, and the chart keeps the balance. Biogas is not
printed for 2019 and sits inside thermal in 2021. Demand = generation plus BNS's imports minus
exports: 91.6 TWh in 2015, 125.4 TWh in 2025.

Ember's thermal total equals BNS's within 3 GWh in 2015-2021 and 40 GWh in 2022-2024 and is
909 GWh above in 2025; its solar is 25-195 GWh above BNS in 2019-2024. The Ember release the
explorer showed had 2019 demand at 103.4 TWh against 106.0 TWh from BNS's balance (Ember's
current release has 106.0).

**Capacity: KEGOC, 2020-2025,** installed capacity on 31 December by type (coal, gas, hydro,
wind, solar, biogas): 23.6 GW in 2020, 26.8 GW in 2025. Ember was 1.4 to 2.5 GW lower. Gas
includes steam units that can also burn fuel oil (not published apart).

**Trade: KEGOC annual reports and market analyses, 2016-2025,** physical flows on its network:
Russia every year, the Kyrgyz Republic, Uzbekistan and Tajikistan in the years KEGOC names
them, the rest of Central Asia unassigned. For 2024 and 2025 KEGOC prints sales to the Kyrgyz
Republic apart from the transit from Russia to the Kyrgyz Republic (364 and 335 GWh); the two
are added, as in 2023 and the other years' physical flows. In 2018 KEGOC counts all Central
Asian flows as Kyrgyz (CDC Energiya puts 12.1 GWh each way with Tajikistan). Each country's
file follows its own sources, so the two sides of a border can differ (KEGOC's exports to
Uzbekistan in 2019-2020 are inside Uzbekistan's unsplit totals). Net exports of 4.5 TWh in 2017 turned into net imports of 2.2 TWh in
2023, almost all from Russia. KEGOC's net imports differ from BNS's balance (used for demand)
by up to 1.4 TWh (2022: +0.1 against +1.5 TWh); the note says so.

**Peak: KEGOC,** maximum consumption of the unified power system, 14,194 MW (2017) to 17,724
MW (18 December 2025, 17:55). 2019 (15,182 MW, 26 November) is the Ministry of Energy's. 2024
is KEGOC's 17,091 MW (8 December, 18:00; the government briefing of May 2025 gives 17,203 for
that day). 2017, 2018, 2020 and 2021 are the printed labels of KEGOC's peak chart,
each tied to its year by the chart's drawing (checked on the four dated years and the Ministry's
2019). 2021 and 2022 were reached with crypto mining curtailed (676 MW in 2022). 2015 and 2016
are not published.

## Kyrgyz Republic

**National Statistical Committee (NSC), 2015-2025:** generation by plant type (hydro, thermal,
and from 2025 "other" plants, 17 GWh, type not stated), electricity balance, installed
capacity. Generation 13.0 TWh (2015) to 15.4 TWh (2025, +4.6%, confirmed in the NSC's industry
yearbook). Demand = generation plus imports minus exports, equal to NSC's consumption with
losses: 13.6 TWh to 19.1 TWh. Imports rose from 15 GWh (2017) to 4.0 TWh (2025).

Ember matched NSC within about 2% until 2023. Its 2024 hydro (14,000 GWh, a round figure) is
1,064 GWh above NSC; its current release puts 2025 at 12.9 TWh (fossil 839 GWh against NSC's
thermal 2,033), a fall that no national figure supports. Capacity: thermal 632 MW to 2020 and 924 MW
from 2021, hydro falling from 3,674 to 2,780 MW in 2021 then back to 3,455 MW, all as NSC
publishes them without explanation (Ember shows the same hydro drop).

**Trade: totals from the NSC balance** (imports include transit). By partner, CDC
Energiya's figures where they match these totals within 0.5%: 2016 and 2018 imports, and 2021-2024
(imports from Kazakhstan, Turkmenistan through Uzbekistan's grid, and Uzbekistan; exports to
Uzbekistan). CDC's 2015-2018 exports are above NSC's (CDC counts flows NSC does not, possibly
transit), so those years are unsplit; 2019, 2020 and 2025 have no partner figures. Comtrade, which the
explorer used, had no Kyrgyz imports in 2016-2019 and 2023.

## Tajikistan

**TajStat, 2015-2025:** generation (total and hydro; thermal = total minus hydro, which
includes a little solar until 2024), electricity balance, capacity 2015-2024. 2025 by plant
type from TajStat's January-December report (thermal 1,641 GWh, hydro 22,347, solar 1.9;
total 23,990 GWh; "Tajikistan in figures 2026" gives a final 23,983). Demand = generation plus
imports minus exports: 15.8 TWh (2015) to 21.3 TWh (2025; 21,324 GWh in TajStat's balance, the
6.9 GWh being that difference). Capacity: 5.7 to 6.6 GW; TajStat prints
5,000 MW of hydro for 2017 (5,858 in 2016, 5,479 in 2018) in three publications, kept as
published.

Ember matched within 1% in 2015-2018 and 2022, but added 280-400 GWh of gas in 2019-2021 that
TajStat does not show, used round hydro figures in 2023 (20,000) and 2024 (21,000), and in its
current release puts 2025 demand 2.5 TWh below TajStat (it misses most of the 2.7 TWh of
imports).

**Trade: totals from TajStat's balance.** By partner: Afghanistan from its own import records
(2015-2020, Afghan years as in lot 3) and CDC Energiya (2021-2024); Uzbekistan from CDC (2018,
2021-2024); the Kyrgyz Republic and Kazakhstan from CDC's 2015-2018 matrices. The rest is
unassigned. TajStat's foreign-trade yearbook gives customs quantities by country (2024:
exports 2,166 GWh, 1,510 of them to Afghanistan; imports 516 GWh, 502 from Uzbekistan), far
below its own balance (3,907 and 1,618 GWh): customs data, like Comtrade, not used. Comtrade,
which the explorer used, had no exports to Afghanistan in 2015-2017.

## Turkmenistan

Turkmenistan publishes almost no absolute figures: its statistics yearbook is print only and
government reports give growth rates. **Generation: UN Statistics Division (UNSD), 2015-2024**
(combustible fuels, shown as thermal, and hydro; 2023 left empty because every UNSD item for
2023 repeats 2022). UNSD's totals are round in 2019, 2021 and 2022, and 2024 (38.6 TWh, 18%
above 2022) is a new balance whose source UNSD does not state; the note says so. Ember repeated
2015 in 2016 and 2022 in 2023, took 2024 (33.0 TWh) from another source, had 10 GWh of hydro
against UNSD's 3 to 6, and solar with no official basis.

**Exports: 2015-2018 and 2021 from UNSD, 2020 from the Minister of Energy** (5.5 TWh, rounded,
reported by the state news agency; UNSD has 4.4 TWh, source not stated). UNSD's 2019 total is
below two importers' records and its 2022-2024 totals repeat the 2022 plan (9.0 TWh): not
used. By
partner, from the importers: Afghanistan's records (2015-2020) and CDC Energiya (Uzbekistan
2018 and 2021, the Kyrgyz Republic 2021); the rest, Iran included, unassigned (Iran's records
stop in 2017). No imports are reported. Demand = generation minus exports, for the six years
with both.

Capacity stays Ember (4.7 to 7.1 GW, close to the official 6,511 and 6,943 MW). No peak is
published.

## Uzbekistan

**Generation: Statistics Agency (SIAT), 2015-2025** (2025 preliminary): total, solar and wind.
Hydro comes from UNSD's Energy Statistics Database (the national questionnaire, no estimate
flag; 4,999 GWh in 2020 as in stat.uz's balance; 8.2 TWh in 2024)
and, for 2025, from the Ministry of Energy (6.5 TWh, rounded; the Statistics Agency's 2025
balance implies 7.05 TWh). Thermal is the total minus hydro, solar and wind: gas, coal and
oil plants, plus 0.4 to 1.8 TWh a year that UNSD lists as "other sources" (2019-2024). UNSD's
own gross production is not used: from 2020 it adds an estimated layer of autoproducers (1.3
to 4.2 TWh) that SIAT does not count. Solar reached 7.3 TWh and wind 4.2 TWh in 2025 (the
Ministry gives 10.5 TWh for the two; whether SIAT counts rooftop solar is not stated). Demand
is SIAT's electricity supply (generation plus imports minus exports): 56.4 TWh (2015) to 87.2
TWh (2025). The explorer had OWID and Ember to 2023 with SIAT's solar and wind spliced in;
Ember's 2023-2025 repeat the same coal, oil and net imports.

**Capacity: SIAT, 2015-2025:** total, thermal and hydro, "other" being the total minus the
two (solar, wind and small plants: 3.8 GW in 2025). SIAT's hydro (3.8 GW in 2023, 3.1 GW in
2024) is above the Ministry's 2.4 GW, and its 2024 total was revised from 21.5 to 19.8 GW; kept
as published, with a note. The Ministry's status on 1 January 2026 (25.8 GW: thermal 17.6,
hydro 2.4, solar 3.9, wind 1.7, block stations 0.2) is the only official split of solar and
wind; it is not mixed into SIAT's series.

**Trade: gross imports and exports from UNSD, 2015-2024** (imports minus exports equal SIAT's
net imports within 1 GWh every year; 2020 equal to stat.uz's balance), and stat.uz's 2025
pilot balance (4,130 and 3,874 GWh). The 2015-2017 gross flows (imports 5.3 to 6.9 TWh,
exports 6.8 to 7.6 TWh) are far above any partner's records and likely include transit
through the Central Asian grid; the net is right. Partners: Afghanistan's import records
(2015-2020) and CDC Energiya (2015-2018, 2021). In 2022-2024 the dispatch centre's flows
(with Turkmen supplies to dedicated units on the Uzbek grid) exceed UNSD's totals, so those
years are unsplit; 2025 has no dispatch-centre figures. Uzbekistan has been a net importer since
2019 (2.3 to 3.6 TWh in 2020-2023, 0.3
TWh in 2025). Comtrade, used before, had zero trade in 2015-2016 and net imports of 0.5 TWh in
2021 against 3.6.

## Peaks

Kazakhstan only (above). No annual peak is published for the Kyrgyz Republic, Tajikistan or
Turkmenistan. Uzbekistan's Ministry of Energy announced a record of 13.3 GW on 21 July 2025,
but not as the year's maximum: not shown.

## Tariffs (USD/kWh)

Same convention as lot 3: households at 300 kWh a month (blocks on successive slices where
the tariff says so), taxes the household pays included; industry a named category without VAT;
a tariff that changed during the year weighted by days in force; central bank average rate.

| Country | Households | Industry | Source |
|---|---|---|---|
| Kazakhstan | 0.0608 (Almaty, flat tariff, three tariffs by days, 12% VAT) | 0.0621 (Almaty, business and industry, group 2) | Energosbyt Almaty notices; National Bank rate 521.59 |
| Kyrgyz Republic | 0.0147 (first block, up to 700 kWh; no tax; raised on 1 May) | 0.0376 (industry, without 12% VAT and 1% sales tax) | NESK page and Cabinet Resolution No. 227; NSC/NBKR rate 87.36 |
| Tajikistan | 0.0342 (raised on 1 April; rates from press reports of the resolutions) | 0.0782 (industrial and non-industrial) | Resolutions No. 546 and No. 165; NBT rate 10.01. VAT treatment not stated in the resolutions: both as set |
| Turkmenistan | none (the 2017 rate applied above a free allowance, abolished in 2019; household prices since then not published) | 0.0179 (business, without VAT; 2017) | Presidential decree of October 2017, the latest found; official rate 3.5 (unchanged since 2015) |
| Uzbekistan | 0.0513 (base norm 200 kWh and next slice, new blocks from 1 May, 12% VAT) | 0.0687 (legal entities, flat rate, without VAT) | Resolution No. 204 as amended by No. 194; CBU rate 12,575 |

The old values (0.010-0.040, unsourced) are replaced.

## Open

- Kazakhstan: peaks for 2015-2016; the KEGOC coal and gas split for the years it exists could
  be shown beside BNS.
- Kyrgyz Republic: partners for 2019, 2020 and 2025; the 2025 "other" plants; the 2021
  capacity break.
- Tajikistan: 2025 capacity; partner quantities on the balance's basis; VAT treatment of the
  tariffs.
- Turkmenistan: any official figure after 2022; exports for 2019 and 2022-2025; household
  prices since 2019 and any tariff after 2017.
- Region: CDC Energiya's figures are a dispatch centre's presentation numbers (metered or
  scheduled is not stated).
- Country notes: realign the figures that changed (`docs/NOTES_QA.md`).

## Verification

A second, independent pass (20 December 2026, two agents) re-read every published value and
peak date in the documents themselves (spreadsheet cells, PDF pages, scanned tables as images,
saved web pages), not in the curated tables, and rebuilt each series with the lot's rules:
**803 values, 9 peak dates and every tariff period, no transcription, rounding or derivation
error.** It confirmed Ember's coal and gas gap with KEGOC (0.85 to 5.65 TWh of coal, 0.52 to
5.76 TWh of gas), the year of each KEGOC chart label (each within 4 MW of its year once the
chart is fitted to the dated years; 2019 within 2 MW of the Ministry's figure), that the
Kyrgyz and Tajik files agree wherever they show the same flow, and that Turkmenistan's 4,209.9
GWh to Uzbekistan in 2021 is consistent with Uzbekistan's imports in UNSD.

Corrected after the check:
- Kazakhstan: exports to the Kyrgyz Republic in 2024-2025 include the transit from Russia, as
  in 2023 (1,603.2 and 1,782.5 GWh); the 2024 peak is KEGOC's own 17,091 MW (the government
  briefing's 17,203 was used); imports and exports 2015-2019 come from BNS's printed balances
  instead of the IEA-format sheets marked unofficial (within 1 GWh); citations for the 2022 peak
  date, the 2025 Kyrgyz export and the 2017 balance pages.
- Turkmenistan: the household tariff is removed (the 2017 rate applied above a free allowance,
  abolished in 2019); combustible fuels are shown as thermal; the trade note says UNSD's 2019
  and 2022-2024 totals exist but are not used.
- Notes: "fossil-fuel plants" for the Kyrgyz Republic and Tajikistan (the sources do not name
  the fuels); Kyrgyz capacity not said to be at year end; transit only in Kyrgyz imports;
  partners "within 0.5%"; Tajikistan's 2025 totals; Uzbekistan's Ministry hydro dated (start
  of 2026); Kazakhstan's biogas years.
- This document: Ember's 2025 Kyrgyz fossil (839 GWh), Turkmenistan's 2020 exports, TajStat's
  customs quantities, Uzbekistan's net imports (2.3 to 3.6 TWh), the Ember release behind
  Kazakhstan's 2019 demand, and several ranges.
- Source inventories: corrections listed at the top of each file.

The whole chain (Ember refresh for the five, national sources, peaks), run twice, gives
identical files.

## Rebuild

```bash
python tools/pipelines/reconcile_supply.py --only=KAZ,KGZ,TJK,TKM,UZB   # Ember refresh (Turkmen capacity)
python tools/pipelines/centralasia_national.py
python tools/pipelines/europe_peaks.py
```
