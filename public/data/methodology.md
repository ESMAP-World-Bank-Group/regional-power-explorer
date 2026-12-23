# Regional Power Explorer: data methodology

What each figure in the explorer means, where it comes from, and its limits. The AI assistant
reads this file through its `methodology` tool, so answers about sources and definitions match
what is written here. Each `##` section is one topic; the assistant looks topics up by the
id in brackets.

All figures are national (or regional) unless a section says otherwise. Sub-national figures
(provinces, districts) are not published yet.

## Source principles [principles]

- **Annual national figures come from national official statistics,** as compiled by Ember,
  for every country where Ember has them. Where checked, Ember matches the national figures
  within 1%: net imports for Norway (Statistics Norway), Spain (Red Eléctrica), Kenya (KNBS)
  and Switzerland, and Norway's generation.
- **A national source replaces Ember where the explorer was built on it on purpose:** Türkiye
  (TEİAŞ).
- **Black Sea (reviewed December 2026):** Eurostat for Romania, Bulgaria and Georgia (Georgia
  reports as an Energy Community member; its 2025 from the grid operator GSE, equal to
  Eurostat in 2024). Armenia from ArmStat (Ember's 2022 hydro repeats the nuclear figure, its
  2025 is 14% low), Azerbaijan from the State Statistical Committee. Georgia's capacity from
  the regulator GNERC, Armenia's and Azerbaijan's from their statistics offices.
- **South Asia (reviewed December 2026):** national figures for Bangladesh (BPDB), Nepal
  (NEA), Bhutan (NSB), Sri Lanka (CEB), Afghanistan (NSIA, 2015-2021) and the Maldives (URA,
  2018-2022, resorts included). Ember had labelled Bangladesh's and Nepal's fiscal years as
  calendar years, stopped subtracting Bhutan's exports from 2021 and left out the Maldives'
  resorts. Pakistan keeps Ember (equal to NEPRA within 1% except solar, where Ember adds its
  own estimate of rooftop solar), with NEPRA's grid demand and NTDC's peak beside it.
- **Central Asia (reviewed December 2026):** national statistics for all five: Kazakhstan's
  BNS (capacity, trade and peak from the system operator KEGOC), the Kyrgyz Republic's NSC,
  TajStat, Uzbekistan's Statistics Agency (SIAT, hydro and gross trade from the UN
  Statistics Division) and, for Turkmenistan, which publishes almost nothing, the UN
  Statistics Division (2015-2024, 2023 left empty). No office in the region splits its
  thermal plants' output by fuel: shown as "Thermal" (coal, gas and oil together), not
  estimated. Ember's coal and gas split for Kazakhstan was its own.
- **Eastern Africa and Madagascar (reviewed December 2026):** national figures for all
  fourteen. Egypt (EEHC) and Ethiopia (ministry and EEP) by fiscal year (Ember had filed
  their fiscal years as calendar years). Libya (GECOL, 2015-2018 and 2022-2024), Sudan (central bank,
  2015-2021), Djibouti (EDD), Kenya (KNBS), Tanzania (Economic Survey), Uganda (ERA), Rwanda
  (RURA), Burundi (REGIDESO), DR Congo (SNEL and Busanga), Madagascar (JIRAMA). For South Sudan
  and Somalia, which publish nothing, the UN Statistics Division (estimates left out).
  Own-use plants (rooftop solar, mines) are not counted. Shares of the shared Ruzizi II and
  Rusumo plants are imports. Ember's solar for Kenya, Tanzania and Djibouti (its own
  estimates) and for DR Congo (a unit error in the regulator's report) is not kept.
- **Southern Africa (reviewed December 2026):** national figures for Zambia (ERB, energy sent
  out), Zimbabwe (ZERA, 2018-2025), Mozambique (MIREME, 2018-2024), Botswana (Statistics
  Botswana, split by fuel for 2025 only), Namibia (the regulator ECB, 2020-2025), Lesotho (LHDA
  and the Bureau of Statistics), Malawi (Ministry of Energy, 2015-2020) and Eswatini (ESERA, by
  fiscal year). Ember had filed Botswana's and Namibia's utility years as calendar years and
  carried pre-drought hydro into 2023-2024. South Africa keeps Ember (its total is Stats SA's;
  Ember adds its own estimate of rooftop solar), with Stats SA's grid demand and NTCSA's peak
  beside it. Angola keeps Ember: official figures stop in 2017 and disagree.
- **Fiscal years:** a series published by fiscal year (Pakistan, Bangladesh, Egypt: July to
  June; Nepal: mid-July to mid-July; Ethiopia: 8 July to 7 July; India and Eswatini: April to March) is converted to calendar years only when
  monthly figures cover all of it. Otherwise it is shown by fiscal year, labelled ("2024-25"),
  and never added to other countries' calendar years: region charts leave it out and say so.
- **Region charts:** the sum of the members' calendar-year figures. Years run from the first
  to the last year at least half of the members above 1% of the region report. A year one of
  them did not report is drawn pale and the member named, so a gap does not read as a fall.
- **Europe (reviewed December 2026):** generation and demand come from Eurostat (the
  national statistics each country reports) for the 33 countries it covers. Ember copies
  Eurostat for past years, but its latest year is an estimate: up to 6.5% off Eurostat's
  2025. EU members have 2025; Norway, Iceland and the Western Balkans end in 2024 until
  Eurostat publishes their 2025. DESNZ for the United Kingdom (Ember adds storage output to
  fossil generation and its net imports are 4-12 TWh low from 2020). Ember stays for
  Switzerland, Ukraine and Moldova, which covers both banks of the Dniester (national
  statistics cover the right bank only). Capacity stays Ember (equal to Eurostat for wind,
  solar, hydro and nuclear), except Eurostat for Iceland and Albania and the regulators'
  figures for Bosnia and Herzegovina and Kosovo.
- **ENTSO-E** (the European grid operators' platform) is official too, but measures something
  narrower: generation metered on the grid, mostly net of the plants' own use, without some
  small and embedded generators. Its totals run 4–15% below national statistics, more for some
  countries (Switzerland, Ireland, Austria). The explorer uses ENTSO-E for hourly load and
  for the finer fuel split, not for annual totals; European trade comes from Eurostat and
  national sources since December 2026.
- **Plant-level data** (capacity by plant, the pipeline of new plants) comes from plant
  databases (GEM, GPPD, OpenStreetMap). They count plants differently from national statistics,
  so their totals differ from the national capacity figures. Never mix or average them.
- **Every figure carries its source and year.** A figure the explorer does not publish is
  reported as not published, not estimated.

## Definitions [definitions]

- **Installed capacity (MW, GW):** the maximum output of power plants. A stock, not a flow.
- **Generation (GWh, TWh):** electricity produced over a year. 1 TWh = 1,000 GWh.
- **Demand:** generation plus net imports (Ember's definition), in GWh, calendar year (fiscal
  year where the country publishes only that, labelled). It
  includes industry's own plants and grid losses, so it is higher than the grid demand a
  system operator reports. TEİAŞ's gross demand (Türkiye) has the same definition.
- **Peak demand:** the highest load of the year as published by the system operator or
  regulator, with its own source, date and definition (TEİAŞ for Türkiye: instantaneous peak
  of the interconnected system; 36 European operators and Georgia's regulator: hourly or
  quarter-hour, gross or net of plants' own use, as each publishes it; in South Asia PGCB,
  CEB and BPC by calendar year, NTDC and NEA by fiscal year; KEGOC for Kazakhstan). None is
  published for Armenia, Azerbaijan, Afghanistan, the Maldives, the Kyrgyz Republic,
  Tajikistan, Turkmenistan and Uzbekistan. Definitions differ, so peaks are compared
  between countries with care. Shown only where published, never estimated from annual
  demand.
- **Daily load profile:** measured hourly load of a full year, local time: average weekday or
  weekend day, the peak day, the lowest day or any date, for the year or one month. The
  hourly data can be downloaded. Shown where at least 90% of the year's hours are
  published. Sources: ENTSO-E (34 European countries), NESO (Great Britain),
  EIA-930 (United States, Lower 48), EPİAŞ (Türkiye) and Grid-India (India).
- **Net imports:** imports minus exports. Negative means a net exporter.
- **Gross vs net flows:** gross counts each direction separately; net is the balance. Gross
  cross-border flows differ between sources by definition (how simultaneous flows on different
  lines are counted); net balances agree across sources. Prefer net balances.
- **Operating / under construction / planned:** plant status in GEM. Planned projects are
  announcements at various stages, not commitments.
- **Capacity factor:** actual or modelled generation as a share of what the capacity could
  produce running all year (MW × 8,760 h).
- **Access:** % of the population with access to electricity (World Bank WDI), including
  off-grid solar. Grid-connection rates quoted elsewhere are lower by definition.

## Generation, capacity and demand by country [supply]

- **Source:** Ember Yearly Electricity Data (CC BY 4.0), compiled from national statistics;
  Eurostat for generation and demand in 36 European and Black Sea countries; national sources
  for Türkiye, Armenia, Azerbaijan, Uzbekistan, the United Kingdom, Bangladesh, Nepal, Bhutan,
  Sri Lanka, Afghanistan and the Maldives (see [principles]).
- **Coverage:** 175 countries. Years 2015 to 2024 or 2025, depending on the country.
- **Fuels:** coal, gas, oil & other fossil, nuclear, hydro, solar, wind, bioenergy, other
  renewables (mostly geothermal). National sources use their own categories.
- **Processing:** `tools/pipelines/reconcile_supply.py` checks every country against Ember
  each build and records what it did in `docs/SUPPLY_QA.md`. A fuel that is not reported for a
  year is left empty, not 0.
- **Caveats:** small island states may be approximate (Ember's own caution). For 12
  countries the capacity series stays on an earlier Ember release, because the current one
  drops a fuel, mostly geothermal (Kenya, Indonesia, the Philippines and others).
  Micronesia and Tuvalu are not in Ember.

## Plant databases: capacity by plant and region [plants]

- **GEM:** Global Energy Monitor, Global Integrated Power Tracker (2026 release; CC BY 4.0).
  Operating, under-construction and planned units; unit-level for most fuels. The source for
  the pipeline of new plants.
- **GPPD:** WRI Global Power Plant Database v1.3 (CC BY 4.0). No longer updated since 2021; the
  source of fleet age.
- **OSM:** OpenStreetMap power plants (ODbL); coverage depends on volunteer mapping.
- **Processing:** region capacity sums by country and fuel; `tools/prepare_ai.py` summarises
  plant counts, MW by status and fuel, and the largest plants per country.
- **Caveats:** the three databases count plants differently and differ from national
  capacity statistics; name the database with every figure. Some plant locations are
  approximate (placed at a town rather than the site).

## Transmission grid [grid]

- **Source:** OpenStreetMap lines and substations (ODbL).
- **Processing:** line length is measured from the mapped geometry and grouped by voltage
  class; region totals only (lines are not split by country).
- **Caveats:** OSM coverage and voltage tagging vary by country; untagged lines are
  "unknown". Lengths count each mapped circuit and are indicative.

## Cross-border trade [trade]

- **Sources:** Eurostat imports and exports by partner (32 European countries, 2015-2024
  and 2025 where published), national sources (Switzerland SFOE, United Kingdom DESNZ,
  Germany Destatis, Moldova Moldelectrica, Ukraine ENTSO-E scheduled exchanges matching
  the regulator's totals, Kosovo KOSTT, Türkiye, Georgia GSE with transit, Armenia ArmStat,
  Azerbaijan SSC totals with the Ministry of Energy's partners, India CERC and Pakistan NEPRA
  by fiscal year, Bangladesh PGCB, Nepal NEA by fiscal year, Bhutan NSB, Afghanistan NSIA;
  in Central Asia the national balances' totals, by partner from KEGOC, the regional
  dispatch centre CDC Energiya and Afghanistan's import records where they fit within the
  totals; in Eastern Africa the national totals, by partner from the utilities and
  regulators or from EAPP's quarterly bulletins where they fit; in Southern Africa the
  national totals by contract partner, power often crossing a third country, with
  neighbours' records where they fit, and South Africa by Eskom's fiscal year), UN Comtrade customs
  declarations. Other countries carry a status note (e.g. no interconnection).
- **Europe:** each country's own figures, by its convention (physical or scheduled flows), so
  the two sides of a border can differ. Net imports equal the national energy balance.
  Germany: physical flows to 2022, scheduled exchanges from 2023 (Destatis method change).
- **Known problems (`docs/TRADE_AUDIT.md`):**
  - ENTSO-E physical flows: some borders are counted too low. Treat volumes as indicative;
    the direction of the net balance is more reliable than the size.
  - Comtrade: whole years of declarations are often missing and read as zero; partner
    declarations disagree.
  - EAPP bulletins: gross flows by line from member utilities; 2023 is not published in
    full, and borders with countries outside the pool are not covered.
- **Reference for net imports:** national statistics (via Ember) where a figure must be
  exact.

## Access and tariffs [indicators]

- **Access:** World Bank WDI (EG.ELC.ACCS.ZS) / SE4All; total, urban and rural; each country
  carries its own reference year.
- **Tariffs:** residential and industrial prices in USD/kWh. A country entry with its own
  year and source is sourced: Türkiye and 37 European and Black Sea countries from Eurostat (households
  2,500-4,999 kWh a year, all taxes; non-households 2,000-19,999 MWh a year, excluding VAT
  and recoverable taxes; mean of the two semesters, ECB annual USD/EUR rate), Switzerland
  from ElCom (median tariffs H4 with VAT, C7 without), the United Kingdom from DESNZ
  (average household bill, Medium non-domestic band), Armenia from the regulator PSRC and
  Azerbaijan from the Tariff Council, the South Asian regulators (NEPRA, Bangladesh's
  Power Division, PUCSL, ERC, ERA, URA) and the Central Asian tariff acts (Almaty's supplier,
  Kyrgyz Cabinet, Tajik and Uzbek governments, Turkmenistan's 2017 decree) and the Eastern
  African regulators and utilities (EgyptERA, EPRA, EWURA, ERA, RURA, EEU, EDD, SNEL,
  JIRAMA and others) and the Southern African ones (City of Tshwane, ZETDC, ERB, BPC, EDM,
  ESCOM, City of Windhoek, LEWA, EEC, IRSEA): households with VAT where the rule is stated,
  industry without, none where industry pays time-of-use rates only, central bank rate
  (docs/data-review/LOT3_SOUTHASIA.md, LOT4_CENTRALASIA.md, LOT5_EAPP.md, LOT6_SAPP.md). The other entries are approximate
  (World Bank, GlobalPetrolPrices, IRENA, mostly 2022-2024) and are being replaced country
  by country; treat them as indicative.

## Wholesale market [market]

- **Source:** EPİAŞ Transparency Platform (Türkiye only), updated daily.
- **Series:** day-ahead price (TL/MWh, also USD and EUR), intraday price, balancing market
  price, and matched volumes; yearly mean/min/max and monthly means. A yearly mean is the
  mean of the year's daily means; the current year is year to date, and 2017 (November and
  December only) has no yearly figure.

## Planning-model zones [zones]

- **Source:** zones of the EPM planning model runs for each country (zone shapes and which
  zones connect). Plants per zone are counted from OpenStreetMap plants falling inside each
  zone.
- **Caveats:** zones are modelling constructs, not administrative units.

## Load centres [load_centres]

- Main cities with population, Black Sea region only. The source of the file is not
  recorded in the repository; treat the figures as indicative.

## Renewable resources [re_resources]

- **Solar:** Global Solar Atlas country statistics (ESMAP / Solargis, CC BY 4.0, published
  2020): GHI, DNI, PV output (PVOUT); mean, median, p10, p90 over every ~250 m cell. PV
  capacity factor = PVOUT ÷ 8,760 h. None above 60°N (Finland, Iceland).
- **Wind:** Global Wind Atlas v4 at 100 m (DTU / ESMAP, CC BY 4.0): mean wind speed, power
  density, capacity factor of an IEC class 2 turbine; averaged over the World Bank country
  outline, weighted by cell area.
- **Monthly profiles:** NASA POWER climatology; only the seasonal shape, scaled to the
  annual figures.
- **Caveats:** whole-country averages, not limited to buildable land. "Best 10%" (p90) is the
  value the best tenth of the country reaches. Modelled wind capacity factors exceed real
  fleet averages. Full method: `docs/RE_RESOURCES_METHOD.md`.

## ENTSO-E fuel detail [fuel_detail]

- **Source:** ENTSO-E's harmonised monthly statistics ("monthly domestic values"), summed by
  year: generation split into hydro run-of-river / reservoir / pumped storage, lignite / hard
  coal, onshore / offshore wind, and more.
- **Use:** the split within a fuel. Totals are ENTSO-E's grid-metered net generation and run
  below national statistics (see [principles]); take totals from [supply].

## Country briefing notes [notes]

- 181 written briefings (sector structure, actors, issues), drafted with AI assistance and
  **not fact-checked**; most dated June 2026.
- Use them for context. Their figures can differ from the explorer's data (listed in
  `docs/NOTES_QA.md`); the data takes precedence.
