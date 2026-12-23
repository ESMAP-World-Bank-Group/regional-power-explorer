# Data review, region by region

Started December 2026. Every dataset the explorer shows is checked country by country
against the best national, regional or transparency-platform source, and replaced,
completed, labelled or removed where that source is better. This folder holds the rules,
the decisions and the evidence.

## What is reviewed

Annual generation and capacity by fuel, annual demand, peak demand and daily load profile,
cross-border trade by partner, market prices, plants and grid (map layers), access,
tariffs, and the country notes (realigned last). Renewable resource atlases (Global Solar
Atlas, Global Wind Atlas, NASA POWER) and planning-model zones are out of scope.

## Rules

1. **Source order:** official national source (statistics office, ministry, regulator, grid
   operator), then regional body (ENTSO-E, power pools, AUPTDE, OLADE, ASEAN Centre for
   Energy), then compilations (Ember, UN, IEA, IRENA, EIA). A national source replaces Ember
   only if it is more complete, more recent or fixes a proven error, **and** measures the
   same thing.
2. **One definition per series, written down:** generation of all plants, own-use
   (captive) plants included, calendar year; demand = generation + net imports.
3. **A series is replaced whole,** never one year; a gap is filled only with a documented
   overlap between the two sources.
4. **Every corrected value is cited** (source, table or page, link, access date) in a file
   under `data-source/raw/<ISO3>/` with its entry in `data-source/sources/<ISO3>.yaml`, and
   applied by a pipeline, so an Ember refresh does not overwrite it.
5. **Second, independent check** of every changed figure against the primary source before
   publication.
6. **Review thresholds:** more than 5% on a total or 10% on a fuel, a copied or missing
   year, a physically impossible capacity factor, or trade that the two sides of a border
   report differently.
7. **No source, no figure:** no peak estimated from annual demand, no unsourced tariff.
   Where nothing better than Ember exists, Ember stays and that is said.

## Decisions (16 December 2026)

1. **Demand** stays generation + net imports for every country. Grid demand and the grid
   operator's peak are shown beside it, labelled, never merged into it.
2. **Fiscal years** (India, Pakistan, Bangladesh, Nepal, Egypt, Kenya, Ethiopia...): converted
   to calendar years from monthly data when it exists; otherwise kept as fiscal years,
   labelled, and never spliced into a calendar series or summed with other countries'
   calendar years.
3. **Market prices** outside Türkiye: second phase, after the data review.

## Lots and status

| Lot | Countries | Status |
|---|---|---|
| 0. Pilot | Türkiye, India | **Done**, deployed 16 December 2026, see [PILOT_TUR_IND.md](PILOT_TUR_IND.md) |
| 1. Europe | EU, Western Balkans, rest of ENTSO-E (37) | **Done**, deployed 19 December 2026, see [LOT1_EUROPE.md](LOT1_EUROPE.md) |
| 2. Black Sea | Romania, Bulgaria, Georgia, Armenia, Azerbaijan | **Done**, deployed 19 December 2026, see [LOT2_BLACKSEA.md](LOT2_BLACKSEA.md) |
| 3. South Asia | Pakistan, Bangladesh, Sri Lanka, Nepal, Bhutan, Afghanistan, Maldives | **Done** 20 December 2026, see [LOT3_SOUTHASIA.md](LOT3_SOUTHASIA.md) |
| 4. Central Asia | Kazakhstan, Kyrgyz Republic, Tajikistan, Turkmenistan, Uzbekistan | **Done** 20 December 2026, see [LOT4_CENTRALASIA.md](LOT4_CENTRALASIA.md) |
| 5. EAPP | 13 countries and Madagascar | **Done**, deployed 22 December 2026, see [LOT5_EAPP.md](LOT5_EAPP.md) |
| 6. SAPP | 10 countries | **Done**, deployed 23 December 2026, see [LOT6_SAPP.md](LOT6_SAPP.md) |
| 7. WAPP and CAPP | 21 countries | To do |
| 8. Pan-Arab | 15 countries and Mauritania | To do |
| 9. ASEAN | 10 countries | To do |
| 10. Americas | 19 countries | To do |
| 11. Small island states | 33 countries | To do |

## Files

- `NOTES_FINDINGS.md`: leads found while the country notes were rewritten (December 2026),
  to check during each lot. Not verified corrections.
- `sources/<ISO3>.md`: the source inventory written for each country, with links, tables
  and open doubts.
- `PILOT_TUR_IND.md`: what the pilot changed and why.
- `LOT1_EUROPE.md`: lot 1 (37 European countries): Ember against Eurostat, trade from Eurostat
  and national sources, grid operators' peaks, tariffs, the second check.
- `LOT2_BLACKSEA.md`: lot 2 (Romania, Bulgaria, Georgia, Armenia, Azerbaijan): Eurostat, GSE,
  ArmStat, SSC, peaks, tariffs, the second check. Source inventories: `sources/GEO.md`,
  `sources/ARM.md`, `sources/AZE.md`, `sources/PEAKS_ROU_BGR.md`.
- `LOT3_SOUTHASIA.md`: lot 3 (Pakistan, Bangladesh, Sri Lanka, Nepal, Bhutan, Afghanistan,
  Maldives): fiscal years, national sources, peaks, tariffs, the second check. Source
  inventories: `sources/<ISO3>.md`.
- `LOT4_CENTRALASIA.md`: lot 4 (Kazakhstan, Kyrgyz Republic, Tajikistan, Turkmenistan,
  Uzbekistan): national statistics, thermal plants not split by fuel, Comtrade replaced,
  peaks, tariffs, the second check. Source inventories: `sources/<ISO3>.md` and
  `sources/CAPS.md` (the regional dispatch centre's flows).
- `LOT5_EAPP.md`: lot 5 (13 Eastern African countries and Madagascar): fiscal years for
  Egypt and Ethiopia, the pool's bulletins for flows between members, shared plants,
  national sources, peaks, tariffs, the second check. Source inventories:
  `sources/<ISO3>.md` and `sources/EAPP.md`.
- `LOT6_SAPP.md`: lot 6 (10 Southern African countries): Ember's fiscal years and drought
  carry-overs, customs records replaced, contract partners and wheeling, national sources,
  peaks, tariffs, the second check. Source inventories: `sources/<ISO3>.md` and
  `sources/SAPP.md`.
- `sources/HOURLY_LOAD.md`: hourly load 2025 for 38 countries (ENTSO-E, NESO, EIA, EPİAŞ,
  Grid-India): method, cleaning, checks, countries left out. Done 17 December 2026.
