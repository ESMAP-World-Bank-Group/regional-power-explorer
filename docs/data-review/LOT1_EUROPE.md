# Lot 1: Europe (18 December 2026)

37 countries: the EU (Bulgaria and Romania excepted, lot 2), the Western Balkans, and the
rest of ENTSO-E (Switzerland, Norway, Iceland, United Kingdom, Moldova, Ukraine).
Rules and decisions: [README.md](README.md). Pipelines: `tools/pipelines/eurostat_supply.py`,
`eurostat_trade.py`, `eurostat_tariffs.py`, `europe_national.py`, `europe_peaks.py`, run by
`tools/build_all.py` after `reconcile_supply.py`. National tables: `data-source/raw/<ISO3>/`.

## What changed

| Item | Before | Now |
|---|---|---|
| Ember release | Downloaded file stuck at an older release; 2025 values provisional (Belgium "oil and other fossil" 0.4 TWh) | Current release for the 37 countries (Belgium 5.2 TWh). Ember moved its yearly file; `ember_capacity_pipeline.py` reads the new one |
| Generation | Ember everywhere; Albania had none; Kosovo and Malta had no file | Eurostat for the 33 countries it covers (2025 for EU members, published 17 December 2026; others to 2024); DESNZ for the United Kingdom; Ember for Switzerland, Moldova (both banks) and Ukraine |
| Capacity | Ember; Albania from ENTSO-E (a quarter missing); Iceland without geothermal | Eurostat for Iceland and Albania; DERK for Bosnia and Herzegovina; ERO for Kosovo (2024-2025); Ember elsewhere |
| Trade | ENTSO-E physical flows, wrong for many countries (below); no file for Moldova, Ukraine, Iceland; Kosovo and Luxembourg "reported jointly" | Eurostat by partner for 30 countries; national sources for Switzerland, United Kingdom, Germany, Moldova, Ukraine, Kosovo |
| Peak demand | None | Published by the grid operator or regulator for 34 countries, each with its definition |
| Tariffs | Approximate, unsourced, for the six Western Balkan countries only | Eurostat 2025 for 34 countries (Kosovo 2024), ElCom for Switzerland, DESNZ for the United Kingdom |

## Supply

**Method.** Every country's explorer series against Eurostat (`nrg_bal_peh` gross production by
fuel, `nrg_cb_e` imports and exports, `nrg_inf_epc` capacity), which carries the figures each
statistics office reports. Ember's fuels map onto Eurostat's as follows: coal = solid fossil
fuels; oil and other fossil = oil, manufactured gases, peat, oil shale, non-renewable waste,
other; hydro = `RA100` without pumped-storage output (a separate code); bioenergy = renewables
(`RA000`) minus hydro, wind, solar, geothermal and tide. Eurostat's own bioenergy aggregate
(`BIOE`) is larger than its renewables total allows in Denmark, the Netherlands, Italy and
Germany (by up to 0.9% of generation), so it is not used; with this mapping every country's
fuels add up to Eurostat's total within 0.1%.

**Generation and demand, Ember (current release) against Eurostat.** Largest gap over
2015-2024, in % of Eurostat:

| Country | Generation | Demand | | Country | Generation | Demand |
|---|---|---|---|---|---|---|
| ALB | +4.5% (2024) | +4.3% (2024) | | LTU | -4.4% (2022) | -1.4% (2022) |
| AUT | -0.6% | -0.6% | | LUX | +4.5% (2024) | +1.0% |
| BEL | -0.3% | -0.3% | | LVA | +0.3% | +0.2% |
| BIH | -2.3% (2024) | -2.7% (2024) | | MDA | +546% | +44% |
| CYP | +0.2% | +0.2% | | MKD | +1.8% (2024) | +1.7% |
| CZE | -0.2% | -0.2% | | MLT | +0.5% | +0.5% |
| DEU | -2.0% (2023) | -2.0% (2023) | | MNE | -0.4% | -0.4% |
| DNK | -0.7% | -0.6% | | NLD | -1.3% | -1.4% |
| ESP | -0.3% | -0.3% | | NOR | -0.3% | -0.3% |
| EST | -1.9% (2024) | -1.3% | | POL | +0.4% | +0.4% |
| FIN | -0.8% | -0.7% | | PRT | -0.4% | -0.4% |
| FRA | -0.3% | -0.4% | | SRB | +0.4% | +0.4% |
| GBR | +1.2% (2015-2019 only) | +1.1% | | SVK | -0.2% | -0.2% |
| GRC | -1.6% (2022) | -1.5% | | SVN | -0.2% | -0.2% |
| HRV | +0.5% | +0.4% | | SWE | -0.1% | -0.1% |
| HUN | -0.1% | -0.1% | | UKR | +0.3% (2015-2020 only) | +0.3% |
| IRL | -0.2% | -0.2% | | ISL | -2.8% (2024) | -2.8% |
| ITA | -0.7% | -0.6% | | | | |

Switzerland is not in Eurostat; Kosovo had no explorer file. Fuel by fuel, Ember's "oil and
other fossil" is 0.6-2.0 TWh below Eurostat's in Italy, the Netherlands, Germany and Greece,
the main reason its totals there run 1-2% low.

**2025, Ember's estimate against Eurostat** (published 17 December 2026, EU members only).
Ember's latest year is an estimate built from monthly data:

| Country | Ember against Eurostat | | Country | Ember against Eurostat |
|---|---|---|---|---|
| LTU | -6.5% | | HRV | +2.8% |
| AUT | +6.0% (hydro +4.9 TWh in a dry year) | | LVA | -2.8% |
| DEU | -3.8% (497 against 517 TWh; gas -13.8 TWh) | | CYP | -2.1% |
| GRC | -3.4% | | SVN, ESP | +1.5%, -1.4% |
| ITA | -3.2% | | the other 14 | within 1% |
| LUX | -3.1% | | | |

**Eurostat for every country it covers (33).** Ember copies Eurostat for past years, so
Eurostat is the primary source. Its 2025 is the reported figure, not an estimate; its fuels add
up to its total; and its net imports equal the trade files within 1 GWh. A series has the years Eurostat has published:
2015-2025 for the 25 EU members, 2015-2024 for Norway, Iceland, Serbia, Montenegro, Albania,
Kosovo, North Macedonia, and Bosnia and Herzegovina, whose 2025 comes later. The pipeline adds
it on its next run. No year is filled in from Ember. Change of the 29 newly switched series
against Ember: 2015-2024 within 2% except Lithuania 2022 (+4.6%), Luxembourg 2024 (-4.3%),
Iceland 2024 (+2.9%) and Germany 2023 (+2.1%); 2025 as in the table above. Germany's demand
comes from its energy balance (physical flows); its trade file (Destatis, scheduled exchanges
from 2023) differs from it by up to 2.5 TWh (2023).

**Kept on Ember (Switzerland, Moldova, Ukraine).** Two looked at further:
- Switzerland (SFOE electricity statistics): totals within 4.3%. SFOE counts pumped-storage
  output in hydro and does not publish it apart; Ember's nuclear is 4.5% above SFOE's net
  figure (gross). Ember repeats its 2023 thermal values in 2024 and 2025 (gas 266 GWh against
  SFOE's 237 and 194), too small to change the total.
- Moldova: Ember covers both banks of the Dniester, the MGRES plant in the Transnistrian
  region included (about 4-5 TWh of gas). The statistics office, the regulator ANRE and
  Eurostat cover the right bank only and count purchases from MGRES as imports. Kept on Ember
  and labelled "both banks"; ENTSO-E's Moldovan area and the explorer's load profile also
  cover both banks. Ember's wind (238 GWh in 2025 against ANRE's 361, all on the right bank)
  and "other fossil" (220 GWh carried from 2024 to 2025) are probably low; left as Ember's.

**Replaced:**
- **United Kingdom, generation: DESNZ Energy Trends table 5.1** (all generating companies;
  Ember's own source). Ember adds pumped-storage and battery output to "oil and other fossil"
  (1.7-3.7 TWh a year, 20-64% of that fuel), and lags DESNZ's revisions for 2022-2025 (solar
  -6.8% in 2023, 0.3 TWh of coal in 2025 where DESNZ has none). Storage output is left out, as
  for every country. 2025 is provisional.
- **United Kingdom, demand:** DESNZ generation plus DESNZ net imports. Ember's net imports come
  from Eurostat to 2019 (equal to DESNZ) and from another route since: 4-12 TWh too low
  (2024: 22.3 against 33.4 TWh), so demand was 1-4% off (4% low in 2024).
- **Albania, generation: Eurostat 2015-2024.** INSTAT equals Eurostat exactly in 2018-2022.
  Ember adds 0.5 TWh of hydro in 2024 and gives 8.1 TWh of hydro for 2025, a dry year, against
  INSTAT's 6.5 TWh (+25%).
- **Kosovo, generation: Eurostat 2015-2024** (new file). Ember repeats 2021 in 2022 for every
  fuel (wind 130 against 363 GWh). The regulator ERO's gross figures agree with Eurostat within
  0.8% in 2022-2024.
- **North Macedonia, generation: Eurostat 2015-2024.** Ember's solar is 12-37% above the
  national figure in 2022-2024.
- **Bosnia and Herzegovina, generation: Eurostat 2015-2024.** Ember's 2024 solar is 0.4 TWh
  against 0.6, and its 2025 wind and solar 41% below the regulator DERK's.
- **Malta:** new file (Ember equals Eurostat within 0.5%).
- **Ukraine:** Ember to 2022 (2022 an estimate that includes occupied areas; Ukraine has
  published no detailed statistics since, per the IEA). Ember's 2022 capacity is a copy of
  2021 and is dropped. The regulator NEURC gives a 2023 total (105.8 TWh) without a fuel split:
  not added.
- **Moldova, demand:** Ember generation plus the commercial net imports of the new trade file
  (below). Equal to Ember within 60 GWh in 2015-2021 and 2023; 0.11 TWh above in 2022, 0.33 TWh
  (+5.2%) in 2024 and 0.39 TWh (+6.6%) in 2025, years where Ember's net imports are low.

**Capacity.** Ember's nuclear, hydro (pumped storage excluded), wind and solar match Eurostat
almost exactly. Fossil capacity differs by definition (Eurostat counts reserve and industrial
plants: Germany 100 against 84 GW, Denmark 7.5 against 4.7 GW; Ember is higher in France and
Italy) and Eurostat's multi-fuel groups do not split into coal, gas and oil: Ember kept.
Replaced where Ember misses a whole fuel or is wrong:
- Iceland: Eurostat (Ember has no geothermal capacity, 790 MW).
- Albania: Eurostat 2015-2024 (was an ENTSO-E block, 2,495 against 3,484 MW in 2024).
- Bosnia and Herzegovina: DERK, annual reports annex D, 2015-2025 (Ember 0.2-0.3 GW short of
  solar and wind in 2024-2025). The 420 MW Čapljina pumped-storage plant is left out.
- Kosovo: ERO 2024-2025 (Ember gives 1,330 MW of coal every year and nothing else; ERO 1,593
  MW in 2025, of which hydro 132, wind 137, solar 36).

## Trade

**Why the ENTSO-E files went.** Net imports, TWh (negative: net exports):

| Country | 2017 before | 2017 now | 2024 before | 2024 now | What was wrong |
|---|---|---|---|---|---|
| NOR | +17.8 | -15.2 | +13.4 | -18.4 | One bidding zone queried |
| SWE | +2.4 | -19.0 | +6.4 | -33.4 | One bidding zone |
| DNK | +0.3 | +4.6 | +0.2 | +3.7 | One bidding zone |
| AUT | -6.3 | +6.5 | -5.1 | -6.8 | Germany border zero before the October 2018 zone split |
| CZE | -24.2 | -13.0 | -6.4 | -6.7 | Austria repeated as Germany before 2018 |
| SVN | +10.4 | -0.5 | -2.4 | -2.4 | Austria repeated as Germany before 2018 |
| CHE | +12.2 | +5.5 | -12.5 | -14.4 | Exports to Italy doubled in 2015-2016; 9-21% low since 2019 |
| MNE | +1.1 | +1.1 | +3.1 | -0.2 | No Italy or Kosovo border |
| GRC | +7.5 | +6.2 | +1.8 | -0.3 | No Italy border from 2019 |
| ITA | +35.6 | +37.8 | +44.8 | +51.0 | Physical flows below Terna's commercial balance |
| IRL | -0.8 | -0.7 | +2.7 | +5.1 | Northern Ireland border missing |
| ESP | +15.0 | +9.2 | -7.5 | -10.2 | No Morocco or Andorra |
| FRA | -40.7 | -40.1 | -82.5 | -90.0 | Physical, not the national balance |
| MKD | +1.8 | +2.0 | -0.3 | +0.7 | No Kosovo border |
| KOS, LUX | | +0.4, +6.2 | | +0.5, +5.2 | Shown as "reported jointly" |
| DEU | | -52.9 | +29.2 | +28.3 | No 2015-2017, part of 2018, no Luxembourg |

**Eurostat, 30 countries** (`nrg_ti_eh`, `nrg_te_eh`): each country's own figures, the same as
in its energy balance, so for every year the file's net imports equal demand minus generation
in the supply file (checked for all countries and years). 2025 is included where
Eurostat already has it (Belgium, Spain, Ireland, Luxembourg, Malta, Netherlands, Portugal,
Slovenia; equal to Ember's 2025 net imports). Countries report by their own convention
(physical, scheduled, transit counted or not), so the two sides of a border can differ, for
example in 2024: Finland exports to Sweden 1.6 TWh in Finland's figures, Sweden's imports from
Finland 3.1 TWh. A partner breakdown short of the total goes to "Other or not specified".
Adjustments:
- Serbia reports its flows with Kosovo as "not specified": from 2021, when Kosovo got its own
  control area, they match Kosovo's figures (imports within 1.3 GWh in 2021-2023, exports
  50-62 GWh apart) and the "UNMIK" border on the grid operator EMS's map (2024), and are
  labelled Kosovo.
- Albania's own split is unusable (2015-2019 all "not specified", 2024 all Greece). For
  2021-2024 its neighbours' reports are used (Greece and Montenegro in Eurostat, Kosovo from
  ERO); they add up to Albania's totals within 1 GWh. In 2016-2018 Albania's own figures are
  netted (2016 shows no imports, 2017 no exports); the net, hence demand, is unaffected.
- Montenegro: 2025 from the grid operator CGES, which equals Eurostat border by border in 2024.

**National sources:**
- **Switzerland:** SFOE, physical imports and exports by country (pubdb 9333), 2015-2025,
  Liechtenstein included. Destatis's exports to Switzerland are within 1-4% of SFOE's imports
  from Germany in 2015-2022.
- **United Kingdom:** DESNZ Energy Trends table 5.6, physical flows at the UK boundary,
  2015-2025: Ireland covers the North-South tie and the Ireland-Wales links; Moyle (Great
  Britain to Northern Ireland) is internal to the UK.
- **Germany:** Destatis foreign trade statistics (CN 2716), through Eurostat Comext DS-045409,
  2015-2025, all 11 neighbours. Physical flows to 2022; from 2023 Destatis records scheduled
  commercial exchanges (method change of November 2026). Eurostat's energy statistics have
  complete totals but omit Belgium, Switzerland, Denmark, Norway and Sweden as partners. The
  file's 2024 net imports (28.3 TWh, scheduled) differ from the supply file's (26.3, physical).
  Destatis's 2022 Austria values (9.1 TWh in, 17.4 out) are well above Eurostat's (5.8, 14.1):
  not explained.
- **Moldova:** commercial exchanges with Ukraine and Romania: Eurostat 2015-2017 and for
  Ukraine in 2022 (Moldelectrica's 2022 import row is already net of exports, for which it
  prints no row), the grid operator Moldelectrica's technical-economic indicators for the
  other years to 2025 (sum of quarters; equal to Eurostat within 0.5 GWh in 2018-2021 and to
  ENTSO-E scheduled exchanges within 1% in 2024).
  Purchases from MGRES are internal on a both-bank view. Physical flows are not used: they are
  mostly Romania-to-Ukraine transit (2023: 2.3 TWh in from Romania against 0.3 TWh bought).
  Moldelectrica's 2025 annual column prints 17.2 GWh of exports to Ukraine; its quarters add up
  to 117.2.
- **Ukraine:** ENTSO-E scheduled commercial exchanges by border, 2023-2025, whose totals equal
  NEURC's annual reports within 1 GWh (2024: 4,441 GWh in, 367 out). Not published by partner
  for 2021-2022; Eurostat stops in 2020.
- **Kosovo:** KOSTT's metered flows: Eurostat for 2015-2021 and 2023 (totals only before
  2021, when Kosovo was in Serbia's control area), ERO's annual reports by border for 2022,
  2024 and 2025 (equal to Eurostat in 2021, 2023 and 2024). In 2022 Eurostat's imports are
  311 GWh above the sum of ERO's borders, which ERO gives twice; Kosovo's demand therefore
  uses the trade file's net imports (2022: 7,243 instead of 7,546 GWh).
- **Cyprus, Iceland:** no interconnection (Eurostat reports none).

## Peak demand

ENTSO-E's hourly load statistics were tried first (monthly hourly load values, 2015-2025) and
not used: they hold isolated bad hours (Switzerland 15,866 MW on 30 April 2025, Estonia 1,607
MW, Bosnia and Herzegovina 16,591 MW in 2021, Denmark 9,618 MW in 2020), cover only part of
national load in some countries (Italy 89%, Luxembourg 75%) and leave out plants' own use where
operators include it. Each series below is the operator's or regulator's, one definition per
country, transcribed in `data-source/raw/<ISO3>/<iso3>_peak.csv` with document and page.

| Country | Source | Definition | Years | Latest | ENTSO-E 2025, highest hour |
|---|---|---|---|---|---|
| ALB | ERE, annual report | Hourly (December peak) | 2025 | 1,910 MW (2025) | 1,910 |
| AUT | E-Control | Public grid, pumping excluded | 2015-2025 | 10,346 MW (2025) | 10,402 |
| BEL | Elia open data, total load | Quarter-hour, highest in Elia's data | 2015-2025 | 13,221 MW (2025) | 13,031 |
| BIH | DERK and NOS BiH | Hourly | 2015-2025 | 2,209 MW (2025) | 2,209 |
| CHE | Swissgrid | Quarter-hour, losses and pumping included | 2015-2025 | 10,421 MW (2025) | 10,330 |
| CYP | TSO Cyprus, annual reports | With an estimate of rooftop solar | 2015-2024 | 1,289 MW (2024) | 1,244 |
| CZE | ERÚ | Gross (plants' own use included), quarter-hour | 2015-2025 | 11,720 MW (2025) | 10,794 |
| DEU | Bundesnetzagentur | General-supply grid, losses included | 2020-2025 | 74,800 MW (2025) | 75,635 |
| DNK | Danish Energy Agency, from Energinet data | Both price zones together | 2018-2024 | 6,251 MW (2024) | 6,252 |
| ESP | REE | Peninsula only, hourly | 2015-2025 | 39,957 MW (2025) | 39,696 |
| EST | Elering, hourly consumption data | Highest hour of the year | 2015-2025 | 1,438 MW (2025) | 1,438 |
| FIN | Fingrid | Peak of the winter season, filed under the year it fell in | 2015-2025 (no 2022) | 13,272 MW (2025) | 13,560 |
| FRA | RTE | Gross consumption | 2015-2025 | 88,000 MW (2025) | 86,646 |
| GBR | NESO | Great Britain, national demand, half-hourly | 2015-2025 | 45,924 MW (2025) | |
| GRC | IPTO (ADMIE) | Hourly, interconnected system | 2015-2025 | 10,845 MW (2025) | 10,370 |
| HRV | HOPS | Hourly | 2015-2025 | 3,150 MW (2025) | 3,150 |
| HUN | MEKH and MAVIR | Gross, quarter-hour | 2015-2025 | 7,663 MW (2025) | 7,395 |
| IRL | EirGrid | Ireland only, quarter-hour | 2015-2025 | 6,012 MW (2025) | 5,947 |
| ISL | Landsnet | Transmission grid infeed | 2022-2023 | 2,459 MW (2023) | |
| ITA | Terna | Hourly | 2015-2025 | 55,450 MW (2025) | 49,618 |
| KOS | ERO, from KOSTT data | Hourly | 2015-2025 | 1,624 MW (2025) | |
| LTU | Litgrid | Hourly | 2015-2025 | 2,168 MW (2025) | 2,141 |
| LUX | ILR | Quarter-hour, Creos and Sotel grids | 2015-2025 | 1,091 MW (2025) | 813 |
| LVA | AST | Hourly | 2015-2025 | 1,208 MW (2025) | 1,208 |
| MDA | Moldelectrica | Maximum load reported by the operator | 2018-2025 (no 2021-2022) | 1,126 MW (2025) | 1,110 |
| MLT | REWS, from Enemalta | System demand | 2015-2025 | 637 MW (2025) | |
| MNE | CGES | Hourly | 2024-2025 | 652 MW (2025) | 702 (a one-hour spike) |
| NOR | ENTSO-E power statistics (Statnett data) | Highest hour of the year | 2016-2025 | 23,414 MW (2025) | 23,414 |
| POL | PSE | Gross, working days | 2015-2025 | 27,550 MW (2025) | 26,049 |
| PRT | REN | Mainland, public grid | 2015-2025 | 9,395 MW (2025) | 9,358 |
| SRB | EMS | Hourly, without Kosovo | 2024-2025 | 5,766 MW (2025) | 5,766 |
| SVK | SEPS | Gross, hourly | 2015-2025 | 4,171 MW (2025) | 4,157 |
| SVN | ELES | Hourly offtake from the transmission grid | 2015-2025 | 2,081 MW (2025) | 2,249 |
| SWE | Svenska kraftnät | Peak of the winter season, filed under the year it fell in | 2016-2025 (no 2020, 2023) | 22,470 MW (2025) | 23,187 |

Notes:
- Norway is the one series taken from ENTSO-E: it equals every peak Statnett has published
  (24,485 MW in 2016, 25,230 in 2021, 24,930 in 2024).
- Finland and Sweden publish winter peaks; each is filed under the year it fell in, so a
  winter that peaked in December leaves the next year empty, and a year's value can be below
  its calendar maximum (Finland 2023: winter peak 12,192 MW on 9 March; the November 2023
  peak, 13,335 MW per Finnish Energy, belongs to the next winter, which peaked at 14,993 MW
  in January 2024).
- Times are local, at the start of the hour or quarter-hour. Croatia, Slovenia and Greece
  (from 2022) print the end of the hour and are moved back one hour; Latvia, Kosovo and
  Albania keep the date only, as their convention is not stated.
- Gross figures (Czechia, Hungary, Poland, Slovakia) include plants' own use. The net figures
  of Czechia, Hungary and Poland equal ENTSO-E's within 1.3%.
- Germany: the four grid operators' figures for 2016-2018 use another definition and are not
  joined to the Bundesnetzagentur's.
- Lithuania 2024: Litgrid's current table gives 2,267 MW for the same hour where an earlier
  version gave 2,116; the revision is not explained.
- France 2024: RTE's open data give 85.6 GW (used, as for every year), its annual report 86.0.
- No published peak: Netherlands (TenneT, CBS and ACM publish none; ENTSO-E's Dutch load jumps
  13% in 2023 without explanation), North Macedonia (MEPSO publishes none), Ukraine (nothing
  since February 2022).

## Tariffs

Eurostat 2025 (`eurostat_tariffs.py`, the pilot's definitions) for 34 countries, Kosovo 2024.
The previous Western Balkan values were unsourced and 30-45% low (Albania households 0.092
against 0.132 USD/kWh). Switzerland: ElCom median tariffs 2025, household profile H4 (4,500 kWh)
with 8.1% VAT added (ElCom publishes them without VAT), large business C7 (7,500 MWh) without
VAT: 0.378 and 0.251 USD/kWh. United Kingdom: DESNZ Quarterly Energy Prices 2025, average
household bill for 3,400 kWh with VAT and standing charge (31.45 p/kWh) and the Medium
non-domestic band with the Climate Change Levy, without VAT (25.91 p/kWh): 0.415 and 0.342
USD/kWh. Currencies at the ECB's 2025 averages. Ukraine removed: Eurostat's latest is 2020.
Doubt: Albania's household tariff was cut to 8.5 lek/kWh in February 2025, and ERE's 2025
household average is 8.84 lek/kWh, but Eurostat's 2025 value seems to keep the old 9.5 lek.

## Map layers

Global Energy Monitor's operating capacity (`public/data/ai/plants/<ISO3>.json`) against the
explorer's capacity, latest year: 36-101% of the total, Luxembourg 137%. The gaps are known limits of a plant database, not errors to fix here:
rooftop and small solar is missing (Germany 38 against 106 GW, Italy 5 against 41 GW);
pumped storage is counted as hydro (Luxembourg's Vianden, Belgium's Coo, Lithuania's Kruonis);
plant status lags (Belgium 4.1 GW of nuclear "operating" against 2.1 GW in service in 2025;
Ukraine's coal 3.5 against Ember's 21.5 GW for 2022). Nothing changed.

## Load profiles

Done on 17 December 2026 ([sources/HOURLY_LOAD.md](sources/HOURLY_LOAD.md)). In 2025, the profile's
highest hour equals the published peak in Albania (1,910 MW), Croatia, Latvia, Serbia, Bosnia
and Herzegovina and Estonia, which confirms both.

## Open

- Rerun `eurostat_supply.py` when Eurostat publishes 2025 for Norway, Iceland, Serbia,
  Montenegro, Albania, Kosovo, North Macedonia, and Bosnia and Herzegovina (delete their
  cached responses in `data-source/raw/EUROSTAT/` first).
- Moldova: Ember's wind and "other fossil" (above).
- Netherlands and North Macedonia: no published peak.
- Germany: Destatis's 2022 Austria values; the 2023 change from physical to scheduled flows.
- Countries outside lot 1 still carry the older Ember release: refresh with each lot.
- Bulgaria and Romania trade (ENTSO-E): lot 2.
- Country notes: realign the figures that changed (`docs/NOTES_QA.md`).

## Verification

A second, independent pass (18 December 2026) re-read every changed figure from the primary
sources, fetching Eurostat, Comext, the ECB, SFOE, ElCom, Elia, Elering, NESO, REE and ENTSO-E
again rather than reusing the pipelines' copies:

- Trade: 2,491 partner values and 620 totals for the 30 Eurostat countries, and every value of
  the national files (Switzerland 132, United Kingdom 154, Germany 264, Moldova 44, Ukraine 30,
  Kosovo 32): all equal to the sources, except Moldova 2022 (below).
- Supply: the Eurostat blocks (520 values), the United Kingdom (110), the DERK and ERO
  capacity tables: all equal. The fuel mapping was checked.
- Tariffs: all 35 Eurostat entries, Switzerland and the United Kingdom: all equal.
- Peaks: the 34 series against the operators' documents or data (every year for most
  countries, at least four years for Cyprus, Estonia, Italy and Malta): all values equal. No
  series splices two measures.

Corrected after the check:
- Moldova 2022: Moldelectrica's import row from Ukraine (474.3 GWh) is already net of
  exports; Eurostat's gross row (567.0 in, 94.0 out) is used. Net imports 954 instead of 861
  GWh, demand 6,285 instead of 6,192 GWh.
- Kosovo 2022: demand now uses the trade file's net imports (above).
- Trade series that round to zero (under 0.05 GWh) dropped.
- Spain's 2025 peak is on 16 January, not 15 (39,957 MWh in the hour from 20:00).
- Hour convention (Croatia, Slovenia, Greece from 2022; Latvia, Kosovo, Albania), Denmark and
  Cyprus definitions, Luxembourg and Poland citations, Albania's source text.

Switch to Eurostat generation for 33 countries (19 December 2026), checked with a second
decoder against a separate multi-country query: 355 country-years, every total and demand
within 0.1% and every fuel but bioenergy within 1 GWh (bioenergy differs by construction,
above). Net imports equal the trade files within 1 GWh, Germany excepted (above). The whole
chain, rerun from the Ember refresh, gives identical files.

Left as published, with the reason in this file: Albania's own 2016-2018 flows are netted
(demand unaffected); Montenegro's own split names commercial counterparts (Denmark, Czech
Republic, Switzerland, Slovenia) in some years; Germany's 2023-2024 totals are scheduled
exchanges, 5-13% below Eurostat's physical totals.

## Rebuild

```bash
python tools/pipelines/reconcile_supply.py --only=<lot 1 countries>   # Ember refresh
python tools/pipelines/eurostat_supply.py
python tools/pipelines/eurostat_trade.py
python tools/pipelines/europe_national.py   # after eurostat_trade.py
python tools/pipelines/europe_peaks.py
python tools/pipelines/eurostat_tariffs.py --countries ALB AUT BEL ...
```

`tools/build_all.py` runs all of them except `eurostat_tariffs.py`, in this order. The peak
tables `data-source/raw/<ISO3>/<iso3>_peak.csv` are the transcriptions themselves (edited by
hand, with the corrections above); a new year is added as a row, with its document and page.
