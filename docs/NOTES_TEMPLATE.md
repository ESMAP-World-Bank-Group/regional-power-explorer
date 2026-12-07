# Briefing note template

The standard for the country briefing notes in `public/data/notes/<ISO3>.html`.
The reference note for code is `KAZ.html`: copy its `<head>`, CSS, header,
KPI row, disclosure line, footer and chart code, and keep every class name,
since `tools/check_notes.py` finds the blocks by class. Do not copy KAZ's
prose: it is too long and full of the turns of phrase listed under "Plain
style". For length and tone, follow `NPL.html`.

Check a note after writing it:

    python tools/check_notes.py NPL

With country codes it checks those notes and changes nothing. Without
arguments it checks every note and rewrites `docs/NOTES_QA.md`.

## Outline

Five numbered sections, in this order. Subsections are numbered too (2.1, 2.2).

| Section | Must contain |
|---|---|
| **1. Energy context** | One paragraph of four to six sentences: the economy and energy resources, how the power sector got where it is, what is changing now. |
| **2. The electricity system** | 2.1 Generation mix: capacity and generation doughnuts, then one line per main source (share, main plants). 2.2 Demand: trend chart, two or three sentences on what drives it, tariffs in a one- or two-line callout. 2.3 Grid and interconnections: one or two sentences and one table. 2.4 Cross-border trade: the trade box, two or three sentences per item. |
| **3. Sector organisation and actors** | 3.1 Market structure: three to five sentences. 3.2 Key actors (table: actor, role, ownership). 3.3 Actor map (SVG). |
| **4. Key issues and dynamics** | Two or three numbered subsections on what makes this country different (a crisis, a flagship project, a reform, a financing problem), one paragraph each. This is where the old note's specific topics go. |
| **5. Key points** | Five numbered points in the `five-pts` block, one sentence each. |

Then the `sources` block and the `doc-footer`.

## Required blocks

`tools/check_notes.py` reports a note that lacks any of these.

- **Header**: `doc-header` with label "Sector Briefing Note", title "The <adjective> electricity<br>sector", sub "Structure, actors and key dynamics · <Month Year>".
- **KPI row**: exactly four `kpi` boxes. Each label names its year, for example "Installed capacity (2024)".
- **Disclosure line**, word for word, right after the KPI row: "Produced with AI assistance. It is recommended to double-check figures and sources before use."
- **At least four charts** (`<canvas>`), each under a `chart-title` and followed by a `fig-caption` that names source and year:
  1. Installed capacity by source (doughnut).
  2. Generation by source (doughnut).
  3. Generation or demand over time (line or stacked bar).
  4. One chart specific to the country: trade flows, access rates, tariffs, a capacity pipeline.
- **Two tables at least**: interconnections (2.3) and key actors (3.2).
- **Trade box** (`trade-box` with two or three `trade-item`s).
- **Actor map**: an inline SVG inside `actor-map-wrap`, built like KAZ's: policy and regulator on the top row, the power chain (generators, market or single buyer, TSO, distribution, consumers) on the middle row, specific players below, solid arrows for power and money, dashed arrows for ownership and mandate, a colour legend. Colours: ministry `#4A5568`, regulator `#5B3FA0`, grid and market `#2E75B6` / `#1B3A5C`, generation `#0F7B72`, distribution `#C0392B`.
- **Five key points** (`five-pts`, five `pt` items), one sentence each.
- **Sources** (`sources` block), at least six entries.
- **Footer**: "Pilot · unofficial, AI-drafted, not fact-checked · Not for citation" and the month.

## Data

- **Capacity and generation come from the explorer's own data first**: `public/data/supply/<ISO3>.json` (Ember yearly data, by fuel and year, MW and GWh). Use its latest year for the two doughnuts and its full series for the trend chart, so the note agrees with the country page. Caption: "Source: Ember Yearly Electricity Data (<year>), as shown in this explorer."
- **When a national source is better** (Ember misses diesel, off-grid or a recent plant), use it, name the source and year in the caption, and say in one sentence why it differs from Ember. Never mix the two in one chart.
- **Electricity access** comes from `public/data/access.json` (World Bank WDI, which counts off-grid solar). A grid-connection rate from the utility is a different measure: label it as such.
- **KPI figures for capacity, generation and access** must be within 15% of the explorer's data, or their label must name the other scope, source or year. `check_notes.py` compares them.
- **The latest data available**: 2024 or 2025 where it exists. Every figure has a year.
- **Fuel colours** are the explorer's (`src/constants.js`): Solar `#FFD700`, Wind `#44DAEC`, Hydro `#1E9AF5`, Gas `#9A7040`, Coal `#808890`, Nuclear `#C8A8F0`, Oil and diesel (Ember "Oil & Other Fossil") `#7A7068`, Bioenergy `#52C860`, Geothermal and other renewables `#D4A820`, Imports `#B0B8C4`.

## Sources

- Primary sources first: the utility's and regulator's annual reports, ministry plans, Ember, IEA, IRENA, World Bank and other development bank project documents, power pool reports. Recent news from established outlets is fine for events.
- No Wikipedia, no CIA World Factbook, no content farms or AI-generated pages.
- Each entry: publisher, title, year. Every chart caption names its source.

## Voice and wording

- Short: 700 to 1,200 words of prose. Tables, the actor map, captions, chart
  titles, KPIs, headings and sources do not count; `check_notes.py` counts the
  rest. What a chart or a table shows is not repeated in the text.
- Describe and explain. Do not recommend. No "the World Bank should", "donors must", "the government needs to". Options and trade-offs are fine when stated as such ("the choice is between...").
- World Bank projects are described as facts (name, amount, year, what it finances), like any other financier's.
- World Bank country names (Türkiye, Côte d'Ivoire, West Bank and Gaza, Kosovo, Russian Federation, Kyrgyz Republic, Democratic Republic of Congo, Republic of Congo, Lao PDR). Source titles keep their own wording. No position on disputed borders.
- British spelling, as in the existing notes.
- No em dashes. Use a colon, a comma or a new sentence.

## Plain style

The notes must read like a desk officer's brief, not like generated text.
Write plain sentences that carry a fact: a number, a date, a name, a source.

- No punchlines or aphorisms ("India is both market and gatekeeper", "Its one
  large resource is water"), no rhetorical set-ups ("Two constraints pull the
  other way:", "The answer lies in"), no closing sentence that restates the
  paragraph.
- Headings and trade-box titles are plain labels: "Seasonal surplus and winter
  imports", not "The seasonal paradox"; "Russian Federation", not "Russian
  Federation: the uncomfortable lifeline".
- Numbers rather than adjectives: "losses of 23%", not "significant losses".
- No bold lead-in on every list item or paragraph.
- None of these words or phrases, which `check_notes.py` flags: landscape,
  pivotal, crucial, vital, robust, significant, notably, importantly,
  underscore, showcase, leverage, harness, unlock, foster, bolster, navigate,
  journey, paradox, testament, cornerstone, linchpin, lifeline, game changer,
  double-edged, crossroads, delve, tapestry, seamless, holistic, multifaceted,
  nuanced, remarkable, striking, stark, moreover, furthermore, in summary,
  in short, not only, "plays a ... role", worth noting, and "Overall,",
  "Ultimately," or "In essence," at the start of a sentence.

## Islands and other special cases

- **Small island states** have no cross-border grid. 2.3 describes the island grids (one table: island or grid, capacity, main plants). The trade box covers fuel imports and their cost (supply contracts, fuel surcharge, exposure to oil prices), plus any interconnection study.
- **Countries in conflict**: describe who controls what as reported by the sources, without taking sides.
- **EU members**: the trade box covers market coupling and the main interconnectors. The actor map shows the TSO, regulator, power exchange and the EU layer (ENTSO-E, ACER).
