# Lot 6: Southern African Power Pool (22 December 2026)

Ten countries: South Africa, Zimbabwe, Zambia, Botswana, Mozambique, Malawi, Namibia, Lesotho,
Eswatini and Angola. Tanzania and DR Congo, also SAPP members, were reviewed in lot 5. Rules and
decisions: [README.md](README.md).

- **Pipeline:** `tools/pipelines/sapp_national.py`, run by `tools/build_all.py` after
  `eapp_national.py`. The calendar-year peaks (South Africa, Mozambique, Zambia) are written by
  `europe_peaks.py`; the fiscal-year peaks (Lesotho, Eswatini, Botswana, Namibia) by
  `sapp_national.py`.
- **National tables:** `data-source/raw/<ISO3>/`. Registry: `data-source/sources/SAPP.yaml`.
- **Source inventories,** with every page and link: `sources/<ISO3>.md` for each country, and
  [sources/SAPP.md](sources/SAPP.md) for the pool's and RERA's publications.

## What Ember gets wrong here

- **Fiscal years filed as calendar years.** Botswana's (April to March) and Namibia's (July to
  June) utility years appear under calendar labels: Ember's net imports for Botswana equal BPC's
  fiscal-year purchases minus its market sales within 1% in 2016-2022. In South Africa, Ember's
  nuclear, hydro and oil for 2015-2021 are Eskom's April-March years; its coal is the rest of
  Stats SA's calendar total, so the total is right.
- **The 2023-2024 drought carried over.** Zambia 2024: 19.8 TWh in Ember, 13.6 TWh sent out
  (ERB), hydro 17.0 against 10.7 TWh. Zimbabwe: Kariba 3.5 and 2.0 TWh in 2023-2024 (ZERA)
  against 5.5 and 5.7 in Ember, and Ember misses Hwange units 7 and 8 (4.9 TWh in 2024). Malawi:
  2021 repeated for 2022-2024. Lesotho: no hydro at all in 2023-2024 in Ember, while 'Muela
  produced 471 and 383 GWh.
- **Solar estimates.** Mozambique's solar is 2 to 7 times the ministry's (424 against 61 GWh
  in 2024); Botswana's 2024 solar (67 GWh, 70 MW) predates its first large plant (February 2025).
  South Africa's includes Ember's estimate of rooftop solar (about 13 TWh in 2025), which no
  official source publishes.

## Customs records miss most of the trade

Comtrade's zeros are years not reported, not zero trade. Mozambique reports exports for 2023
only; Zambia shows 504 GWh of exports in 2023 against 3,661 for ZESCO; Botswana nothing before
2023; Eswatini's totals swing from 368 to 2,128 GWh against steady national imports. Trade now
comes from national sources for eight countries; Malawi has no trade file (border-town supplies
only, not published by calendar year) and Angola keeps its status note.

**Partners are contract counterparties.** Power from ZESCO, EDM or NamPower often crosses a
third country: Botswana and Lesotho have no border with Mozambique, Zimbabwe's sales to Namibia
cross Zambia. Each trade note says so. Market trades (SAPP day-ahead and short-term markets) have
no country and stay under "Other or not specified". Transit is left out where the source
separates it (Eskom's wheeling, the Mozal smelter's supply across Eswatini).

## What changed

| Country | Before | Now |
|---|---|---|
| South Africa | Ember; Comtrade trade (unreported partners in 2015 and 2021-2022); no peak; unsourced tariff | Ember kept, with two notes (rooftop solar estimate; fiscal-year fuels to 2021); Stats SA grid demand 2015-2025; NTCSA peak 2016-2025 with dates; Eskom's sales by partner, fiscal years 2015-16 to 2025-26; Tshwane tariff |
| Zimbabwe | Ember (2023 25% high, 2024 hydro three times ZERA's); Comtrade trade | ZERA 2018-2025, energy delivered by plant; trade by counterparty; Ember capacity kept; ZETDC tariff |
| Zambia | Ember (2024 46% high); Comtrade trade (four years) | ERB 2015-2025, sent out; ERB capacity; trade totals with partners from Zimbabwe's and Tanzania's records and CEC's exports to DR Congo; peaks 2017-2025; ERB tariff |
| Botswana | Ember (fiscal years as calendar; 2024 solar); Comtrade (nothing before 2023) | Statistics Botswana 2015-2025, by fuel for 2025; imports by supplier from 2021; BPC capacity and peak by fiscal year; BPC tariff |
| Mozambique | Ember (solar 2-7 times); Comtrade (one direction a year at most) | MIREME 2018-2024; MIREME capacity; INE trade by partner 2020-2024; EDM peak 2015-2022; EDM tariff |
| Malawi | Ember (2021 repeated for 2022-2024; oil split wrong) | Energy Statistics Digest 2015-2020 (grid producers); nothing after 2020 (independent producers not published); Ember capacity kept with a note; ESCOM tariff |
| Namibia | Ember (NamPower's fiscal years; 2024 hydro and solar wrong); no trade file | ECB monthly profiles 2021-2025 by fuel, NSA total for 2020; trade with suppliers; NamPower peak by fiscal year; Windhoek tariff |
| Lesotho | Ember (no hydro in 2023-2024: demand half the real one); Comtrade (2017-2020 only) | LHDA and Bureau of Statistics 2015-2024; trade by partner from 2022; LEWA peak by fiscal year; LEWA tariff |
| Eswatini | Ember (sugar mills partly; coal with no source); Comtrade | ESERA by fiscal year 2016-17 to 2025-26, sugar mills included; imports by partner; EEC peak by fiscal year; EEC tariff |
| Angola | Ember; status note on trade; unsourced tariff | Ember kept (official figures stop in 2017 and disagree); trade note now names Namibia's border supplies; IRSEA tariff |

## Countries

**South Africa.** Stats SA's monthly P4141 series gives gross generation of all producers by
calendar year, 2015-2025, without a split by fuel. Ember's total is within 0.5% of it to 2021;
from 2022 Ember adds its rooftop solar estimate (+4.2 to +11.8 TWh). Coal, nuclear and hydro by
calendar year are published nowhere, so Ember stays (rule 1: the national series does not
measure the same thing), with its two limits in the note.
- **Grid demand:** Stats SA's electricity available for distribution, 204.6 TWh in 2025.
- **Peak:** NTCSA's RSA contracted demand, 31,902 MW on 7 July 2025 (35,769 MW in May 2017);
  hour not published.
- **Trade:** Eskom's international sales by contract partner (Mozambique includes the Mozal
  smelter, about 8 TWh a year); imports are published as a total only (mostly Cahora Bassa).
  Calendar border totals exist (Stats SA) but without partners.

**Zimbabwe.** ZERA's annual reports give energy delivered to the grid by each plant, 2018-2025,
and imports and exports by counterparty. ZimStat's digest has 2014-2022 by station group, but
its 2018 split between Hwange and Kariba differs from ZERA's and it has no trade for 2015-2017,
so the series starts in 2018. Exports are ZPC's own sales (to NamPower, CEC and ZESCO). No
measured annual peak is published. Capacity stays Ember (2,960 MW, the government's 2,962).

**Zambia.** ERB's energy sector reports, energy sent out by ZESCO's and the independent
producers' plants, 2015-2025. 2017 and 2020 use the sums of ERB's plant tables (its printed
totals do not add up). From 2024 the Dangote cement plant's captive coal unit is counted (242 GWh).
Trade totals: ZESCO every year, CEC's imports in 2015-2018 and 2025 (686.67 GWh in 2025, as ERB's
trade section and figure count them; its CEC section says 1,077.95), and the exports of CEC and
the traders from 2024. 2024 imports are ZESCO's only: CEC's are not published, and the traders'
purchases mix imports with supplies routed through ZESCO. Partner volumes are not published in
Zambia (ERB gives ZESCO's 2024 shares only); Zimbabwe's records (ZESCO's sales to the Zimplats
mines, ZPC's sales to ZESCO) and Tanzania's Economic Survey give part of them. ZPC's sales to CEC
(858.9 GWh in 2025, ZERA) exceed CEC's imports as ERB counts them and are not used. Peaks 2017-2025 (2016 and 2023 not found), held down by load shedding in most years.

**Botswana.** Statistics Botswana's quarterly briefs (BPC data), generation sent out, every
month of 2015-2025. Split by fuel only for 2025 (coal 2,377, diesel 24, solar 114 GWh); earlier
years are totals, shown as "Other". Imports by supplier from 2021 (2022: total only, the fourth
quarter repeats the third). Exports (BPC's market sales, up to 221 GWh a year) are published by
fiscal year only, so demand is generation plus imports. Capacity: BPC's plants at 31 March
(Morupule A and B, Orapa, Matshelagabedi) in the years its reports list them all.

**Mozambique.** MIREME's energy balance, 2018-2024, all plants including Cahora Bassa (80% of
the total). No national total exists for 2015-2017 (Cahora Bassa alone is published) or yet for
2025. Trade by partner from INE's 2024 yearbook (MIREME data): exports to South Africa are Cahora
Bassa's sales to Eskom; imports from South Africa (7.6 to 8.4 TWh) are mostly the Mozal smelter's
supply (Eskom says its sales to Mozambique include Mozal). INE's 2020 market import of "125" is
125 MWh (MIREME); partner-years INE prints as nil are zero. Peak: EDM's integrated peak, 863 MW
(2015) to 1,044 MW (2022); 2023 has two values in the same plan and is left out.

**Malawi.** The Ministry of Energy's Digest gives grid producers (EGENCO, independent producers,
the rental diesel plant) by calendar year to 2020. After 2020 only EGENCO's own plants are
published (1,734 to 2,178 GWh in 2021-2024); the solar plants of independent producers (about
100 MW) are not, so the series stops in 2020 rather than showing a partial total. Sugar mills'
figures are the ministry's estimates and are left out. Trade was limited to border towns until
the Mozambique line was energised in August 2026.

**Namibia.** The regulator's monthly energy profiles give grid generation by fuel for every month
of 2021-2025; NSA gives the 2020 total. NamPower's July-June years go back to 2014-15 but cannot
be spliced in. Ruacana's output swings with the rains (458 GWh in 2021, 2,143 in 2025). Imports
are 47-79% of supply: Eskom, ZESCO, ZPC and the SAPP markets. Peak: NamPower's maximum hourly
demand without the Skorpion mine, 672 MW on 4 June 2024.

**Lesotho.** 'Muela (LHDA's monthly table) and, from November 2023, the Ha Ramarothole solar
plant. 'Muela was shut from October 2024 for tunnel maintenance. Imports from Eskom and EDM
(EDM's power crosses South Africa), split by partner from 2022; exports are 'Muela's surplus sold
to Eskom. Peak: LEWA's maximum demand by fiscal year (153 to 245 MW); LEC's own figures are lower
and no definition is published.

**Eswatini.** ESERA's national generation by fiscal year (April to March), 2016-17 to 2025-26:
EEC's hydro and solar and the sugar mills' bagasse plants (273-351 GWh a year, mostly for their
own use). No calendar series exists, so Eswatini is left out of region totals. Imports by
partner: Eskom (Eskom's own sales for 2024-25 and 2025-26, equal to EEC's figures from 2018-19),
EDM, BPC and the SAPP market. Peak: EEC's system maximum demand, 248 MW in 2025-26, held down by
load shedding in 2023-24 and 2025-26.

**Angola.** The only official generation figures are PRODEL's own plants for 2015-2017 and the
energy ministry's totals for 2017 and, as a chart label, 2019 (its 2018 repeats 2017). For 2017
they differ by 34% (9.7 against 13.1 TWh). Ember stays, with a note. No cross-border flow of the
national grid is published; Namibia's regulator reports small sales to supply points in Angola.

## Tariffs (2025, USD/kWh)

| Country | Households | Industry | Basis |
|---|---|---|---|
| South Africa | 0.2035 | none | Tshwane (Pretoria), 300 kWh in two blocks, with VAT; new rates on 1 July; Eskom's Megaflex is time-of-use only |
| Zimbabwe | 0.1678 | none | Stepped prepaid tariff in US dollars with the 6% rural electrification levy; no VAT on domestic supply; 11 kV industry is time-of-use only |
| Zambia | 0.0508 | 0.0910 | Residential blocks with VAT and excise; emergency tariff to 31 October; MD2 energy charge without taxes |
| Botswana | 0.0926 | 0.0707 | 300 kWh with VAT: every unit at the upper rate to 30 June (BERA's FAQ), two blocks from 1 July (BPC's band averages); large business without VAT; both with the 10 thebe levy |
| Mozambique | 0.1037 | 0.0712 | Domestic first band (0-300 kWh), with VAT; medium voltage without; tariffs of March 2019 |
| Malawi | 0.0580 | none | Prepaid domestic, two blocks, levies included, VAT treatment not stated; 16% increase on 1 February; medium-voltage industry is time-of-use only |
| Namibia | 0.1397 | none | Windhoek prepaid with surcharge and levies; residential supply zero-rated; industry is time-of-use only |
| Lesotho | 0.1077 | 0.0186 | Lifeline 30 kWh then domestic rate; high-voltage industry energy charge; levies included, VAT not; new rates on 1 April |
| Eswatini | 0.1368 | none | Domestic single rate with the 2.5% levy; household supply VAT-exempt; industry is time-of-use only |
| Angola | 0.0140 | 0.0124 | Single-phase domestic and medium-voltage industry energy charges; new tariffs on 4 June; VAT not mentioned |

Where industry pays only time-of-use rates, no single figure exists and none is shown (rule 7).
The previous entries (approximate, 2022-2024) are replaced.

## Region charts

SAPP generation shows 2015-2025. Zimbabwe and Mozambique start in 2018, so 2015-2017 are drawn
pale; 2025 is pale for Mozambique and Angola. Eswatini (generation) and Botswana (capacity, by
fiscal year) are left out of the region totals and named in the caption. The Eastern and
Southern Africa chart follows the same rule.

## Second check

Two agents re-read every value of the curated tables in the saved documents (PDF pages, spreadsheet
cells, rendered images and chart labels): 1,371 values. **No transcription error was found.** Both
rebuilt every series, demand, trade split and tariff from the tables and matched the published
files (560 comparisons for five countries, a full replay for the other five).

Changes made after the check:

- **Botswana tariff.** The household figure assumed successive blocks all year. BERA's 2020 FAQ
  charges every unit at the upper band's rate (300 kWh = 300 x the rate above 200 kWh), and BPC's
  band averages for 2025/26 fit blocks: the first half of 2025 now uses the first rule, the second
  half the second (USD 0.0926, was 0.0833). Both documents are cited in the tariff table.
- **Zambia trade.** CEC's 2025 imports now follow ERB's trade section (686.67 GWh, not the CEC
  section's 1,077.95); ZPC's sales to CEC are no longer counted as imports from Zimbabwe; GreenCo's
  2025 market sales (14.33 GWh) are added to exports, as ERB counts its 2024 sales. The note says
  ERB publishes ZESCO's 2024 partners as shares only.
- **Mozambique.** Partner-years INE prints as nil are zero, not unknown. The oil note names the
  balance's diesel row; the Mozal wording follows Eskom's statement; the peak note no longer says
  Mozal is excluded (EDM does not state it).
- **Wording.** Angola's note and trade status, Zimbabwe's coal (the ZZEE plant), South Africa's
  peak definition (load shedding not stated), Eswatini's generation scope and its "Other" imports
  (EDM in 2024-25 and 2025-26), Botswana's export figure, Lesotho's small plants, Malawi's 2020
  border trade, Zambia's missing peak years.
- **Citations.** Zimbabwe's 2018-2019 rows cite ZERA 2019's Table .25 (PDF p.55).

Kept as they are, with the conflict noted in the inventories: Namibia's 2024-25 peak (NamPower 670
MW; the regulator's monthly profile shows 758 MW in January 2025, far above its other months);
Botswana's 2017-18 peak (549 MW in the report's text, 610 in its key statistics); Eswatini's
2017-18 Eskom purchases (EEC's 818.5 GWh, consistent with the national total, against ESERA's
838.8 and Eskom's 839).

## Open items

- **Angola:** no official series after 2017; PRODEL's 2021 and 2024 reports are listed on its
  site but the links are broken.
- **Malawi:** national generation after 2020 (independent producers); trade by calendar year;
  a defined peak.
- **Mozambique:** 2015-2017 and 2025 national totals; the 2024 export total (three published
  values); 2023 peak.
- **Zimbabwe:** peak; capacity series; 2015-2017 on ZERA's basis.
- **Zambia:** partner volumes (shares only, 2024); CEC's imports in 2021-2024 and the traders' in
  2024; CEC's 2025 imports (two figures in ERB's report); 2016 and 2023 peaks.
- **Botswana:** exports by calendar year; generation by fuel before 2025; the 2017-18 peak (549 or
  610 MW); BERA's own tariff decisions for 2025.
- **Namibia:** export partners; capacity series; 2015-2019 by calendar year; the 2024-25 peak
  (NamPower 670 MW against the regulator's 758 MW).
- **South Africa:** generation by fuel by calendar year; imports by partner; peak hour.
- **Lesotho and Eswatini:** VAT on electricity in Lesotho (official text); Eswatini's 2025-26
  tariff increase (three published figures) and its start date; Eswatini's 2017-18 Eskom purchases.
- **Country notes:** Namibia's note now differs by more than 15% from the reviewed 2024
  generation (`docs/NOTES_QA.md`).
