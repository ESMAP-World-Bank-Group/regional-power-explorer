# Kazakhstan (KAZ): official electricity statistics 2015-2025

**Second check (20 December 2026), corrections to the text below:**

- Generation is BNS by plant type: thermal (coal, gas and oil) is not split by fuel, and Ember is not kept.
- The 2024 peak is KEGOC's 17,091 MW (8 December, 18:00); the text below uses the government briefing's 17,203.
- Exports to the Kyrgyz Republic in 2024 and 2025 include the transit from Russia, as in 2023: 1,603.2 and 1,782.5 GWh.
- Imports and exports 2015-2019 come from BNS's printed balances, not the IEA-format sheets marked unofficial (within 1 GWh).
- The 2022 peak date is cited to KEGOC's Annual Report 2022 (PDF p.5); the 2025 Kyrgyz export to the English market analysis, PDF p.21.


Lot 4 data review. Compiled 2026-12-20; every source was accessed on 2026-12-20. Calendar years. GWh = million kWh.


## 1. Recommendation in short

- **Primary source: KEGOC**, the national grid company and System Operator of the Unified Power System (UPS). Its annual reports and its yearly "Analysis of the wholesale electricity and capacity market" give one balance that closes: generation + imports - exports = consumption, to 0.1 GWh, in every year 2016-2025.
- **Generation by fuel with a coal / gas / oil split** is published only for **2020, 2021, 2023, 2024, 2025**. For 2015, 2016, 2019 and 2022 KEGOC splits by plant type only (steam thermal, gas turbine, hydro, wind, solar). Steam thermal plants burn coal, gas and fuel oil, so coal and gas cannot be separated for those years. For 2017 and 2018 only the total is published in GWh; types are given as percentages only. These fields stay empty.
- **Capacity by fuel**: 2020-2025 (KEGOC). 2015-2019: totals only.
- **Trade**: Russia every year; Kyrgyzstan, Uzbekistan and Tajikistan where KEGOC names them; Central Asia totals for 2020, 2021, 2024, 2025. National totals from KEGOC (2016-2025) and BNS (2015-2025).
- **Peak**: 2017-2025; 2015 and 2016 not found.
- **Tariffs 2025**: Almaty guaranteed supplier, three tariff periods in 2025, households (flat and three-level) and non-household; FX 521.59 KZT/USD; VAT 12 %.
- **Ember and UN Comtrade should be replaced.** Ember's total matches the national statistics office (BNS), but its coal/gas split does not match KEGOC: Ember has 0.8 to 5.7 TWh less coal and 0.5 to 5.8 TWh more gas than KEGOC in the five years with a KEGOC split (2020, 2021, 2023-2025). Comtrade misses most electricity trade in 2017-2022 (for example 2022: 636 GWh imports vs 2,234 KEGOC and 3,694 BNS).

## 2. Definitions

**Coverage (UPS vs BNS).** KEGOC figures cover the Unified Power System of Kazakhstan, all three zones (North, South and the West, which is not connected internally to the other two). The 2025 plant list (wholesale market analysis 2025, p.9-15) includes industrial autoproducer plants (Tengizchevroil gas turbines, Kashagan NCOC, KPO Karachaganak, Kazchrome, Qarmet), small hydro, and "net consumer" solar and hydro installations. So autoproducers and small plants connected to the UPS are included. The national statistics office (Bureau of National Statistics, BNS) total is 360 to 850 GWh higher than KEGOC each year (for example 2025: BNS 123,475.6 vs KEGOC 123,110.9). It covers all reporting enterprises, including plants not in the UPS balance. Neither source explains the gap.

**Generation.** Gross production ("выработка"), at generator terminals, including plant own use. KEGOC plant categories and the explorer fuels:

| KEGOC category | Explorer fuel |
|---|---|
| TPP on coal / steam turbines, pulverised coal | Coal |
| TPP on gas, and GTPP (gas turbine plants) on gas | Gas |
| TPP on fuel oil (2023-2025 only, 22-43 GWh) | Oil & Other Fossil |
| Steam turbines on gas and fuel oil (2020-2021, one figure) | Gas (fuel oil not separable; it was 0.02 to 0.04 % of generation in 2023-2025) |
| HPP (incl. small HPP) | Hydro |
| WPP / SPP | Wind / Solar |
| BGU, biogas plants | Bioenergy |
| TPP (steam, all fuels) in 2015, 2019, 2022 | `Fossil steam TPP (coal, gas, oil; no split)` row, not mappable |
| GTPP in 2015, 2016, 2019, 2022 | `Gas turbine GTPP (gas)` row. It is only part of Gas, because gas-fired steam plants are missing |

No nuclear, geothermal or other renewables. Within each year the CSV rows other than `Total` do not overlap and sum to `Total` (2015, 2019-2025 exactly; 2016-2018 partial).

**Capacity.** Installed capacity at year end (31 December or "as of 1 January" of the next year, as stated). "Gas" = steam turbines on gas and fuel oil + gas turbines; the oil-fired share of steam capacity is not published. Hydro includes small HPPs.

**Demand / consumption.** KEGOC "consumption of the Republic" (потребление) = generation + imports - exports. It includes network losses and plant own use.

**Losses.** KEGOC publishes national consumption but not national network losses, only its own grid's loss rate (4.8 % of output to its grid in 2025). Losses in `KAZ_balance.csv` therefore come from BNS rows only ("Losses during the technological process, transportation and distribution").

**Trade.** KEGOC interstate flows are the flows that close the UPS balance. From 2017 on, the reports say that exports and imports with Russia include balancing electricity. The English versions alternate between "net of" (2017, 2018, 2020, 2022) and "taking into account" (2019, 2021, 2023-2025) for the same Russian phrase. The arithmetic shows they are included, because the balance closes. The 2024 and 2025 market analyses show the parts: commercial deliveries, purchases and sales for imbalance settlement, and transit. The Russia-Kazakhstan-Kyrgyzstan transit (304.8 GWh in 2023, 363.6 in 2024, 335.1 in 2025) is counted both as an import from Russia and as an export to Central Asia. The Russia-Kazakhstan-Russia transit is not counted. BNS imports and exports (`basis` = BNS) are customs and enterprise-report figures and match Comtrade for 2015-2016 and 2023.

**Peak.** Annual maximum load (consumption) of the UPS, System Operator data, MW. 2023 and 2024 times are Astana time at UTC+6; Kazakhstan moved to a single UTC+5 zone on 1 March 2024, so the 2025 time is UTC+5.

## 3. Sources (all accessed 2026-12-20)

### KEGOC (System Operator)

Annual reports, English PDF, listed at https://www.kegoc.kz/en/for-investors-and-shareholders/raskrytie-informatsii/annual-reports/ (pages 1 and 2). PDF page numbers are cited (the printed page numbers differ).

| Report | URL | Saved as | Pages used |
|---|---|---|---|
| AR 2015 | https://www.kegoc.kz/upload/iblock/b0b/b0befb219c7303c564e26ee2f4062026.pdf | b0befb219c7303c564e26ee2f4062026.pdf | 15 capacity; 22 generation by type; 24 consumption; 26 flows |
| AR 2016 | https://www.kegoc.kz/upload/iblock/f70/f708e66f3d7a7aa9bbd99116de43f520.pdf | f708e66f3d7a7aa9bbd99116de43f520.pdf | 15 capacity; 17 generation, consumption; 18 flows |
| AR 2017 | https://www.kegoc.kz/upload/iblock/d1c/d1cb7398f1a1bb7c7e6d33bc2dcf974c.pdf | d1cb7398f1a1bb7c7e6d33bc2dcf974c.pdf | 12 capacity; 15 generation, flows |
| AR 2018 | https://www.kegoc.kz/upload/iblock/10f/10f585aad496df6b518249906a31bd60.pdf | 10f585aad496df6b518249906a31bd60.pdf | 14 capacity; 18 balance, flows, type shares |
| AR 2019 | https://www.kegoc.kz/upload/iblock/d0f/d0f5b8067144d803ae440488b575b072.pdf | d0f5b8067144d803ae440488b575b072.pdf | 39 capacity, type shares; 41 balance; 42 flows |
| AR 2020 | https://www.kegoc.kz/upload/iblock/6ad/6ad211ffd865c98f2f8b5b25417b40cf.pdf | 6ad211ffd865c98f2f8b5b25417b40cf.pdf | 46 capacity by type; 54 generation by type; 56 changes vs 2019, consumption; 59-60 flows (incl. 2019 Russia) |
| AR 2021 | https://www.kegoc.kz/upload/iblock/03f/rlhcthzy0nxlp27c7of9418e6v8ndv4j.pdf | rlhcthzy0nxlp27c7of9418e6v8ndv4j.pdf | 20 capacity by type; 23 generation by type; 24 consumption; 25 flows |
| AR 2022 | https://www.kegoc.kz/upload/iblock/a81/heek438rwj9jsig5fmodnhypsqphmsn4.pdf | heek438rwj9jsig5fmodnhypsqphmsn4.pdf | 12 capacity by type; 14 generation, changes; 15 RES, consumption; 16 flows |
| AR 2023 | https://www.kegoc.kz/upload/iblock/2dc/hvvq26n4xdmko8v7vphd3u3a62rx05tf.pdf | hvvq26n4xdmko8v7vphd3u3a62rx05tf.pdf | 9 capacity by type; 11-12 generation; 13 consumption, flows |
| AR 2024 | https://www.kegoc.kz/upload/iblock/edb/7fm375tqou52x4jlcx6o4ipxvw55d5c7.pdf | 7fm375tqou52x4jlcx6o4ipxvw55d5c7.pdf (pages 20-22 were already in `electricity-balance_en.pdf`) | 17 capacity by type; 20-21 generation, consumption; 22 flows; 27 exports to Kyrgyzstan |
| AR 2025 | https://www.kegoc.kz/upload/iblock/71b/lo5cwwhkennby06o4tvet4b7hu11qgt1.pdf | lo5cwwhkennby06o4tvet4b7hu11qgt1.pdf | 18 capacity by type; 23-24 generation, RES; 25 consumption, flows; 27 exports to Kyrgyzstan |

Wholesale electricity and capacity market analyses, listed at https://www.kegoc.kz/en/electric-power/ and https://www.kegoc.kz/ru/electric-power/ (only 2023, 2024, H1 2025 and 2025 are online; no earlier editions were found on the site or in the Internet Archive):

| Edition | URL | Saved as | Pages used |
|---|---|---|---|
| 2023 EN | https://www.kegoc.kz/upload/iblock/fdd/fof7uh0c0x7a1p90e4ra4xpp4hulo0ec.pdf | fof7uh0c0x7a1p90e4ra4xpp4hulo0ec.pdf | 11 peak; 15 generation by type |
| 2023 RU | https://www.kegoc.kz/upload/iblock/0d7/tgrsztaci3oypn9po5x1eoxnz448si2t.pdf | tgrsztaci3oypn9po5x1eoxnz448si2t.pdf | 11 peak; 13 plant totals; 15 generation by type; 17 consumption; 21 Central Asia flows by item |
| 2024 RU | https://www.kegoc.kz/upload/iblock/043/dmnzcdqeytu16s8mkznwgm6r3swakqhi.pdf | dmnzcdqeytu16s8mkznwgm6r3swakqhi.pdf | 8 peak; 13 generation by type; 17 flows by item |
| 2025 EN | https://www.kegoc.kz/upload/iblock/2f7/src02m3q3bpocorp840eeo19743ucy9p.pdf | src02m3q3bpocorp840eeo19743ucy9p.pdf | 8 peak chart; 10 plant totals; 17 generation by type; 19 consumption; 20-21 flows by item; 35 RES |
| 2025 RU | https://www.kegoc.kz/upload/iblock/22e/f3xcmpy5s8oixgi4qrubq6awcsaxwlzs.pdf | f3xcmpy5s8oixgi4qrubq6awcsaxwlzs.pdf | 8 peak; 17 generation by type; 30 export sales |

Also saved, used for context only: KEGOC forecast balance 2026-2032 (Ministry of Energy order), https://www.kegoc.kz/upload/iblock/ebf/40fc28zsn9os5asep5wv231rq6leyizg.pdf (`40fc28zsn9os5asep5wv231rq6leyizg.pdf`). It holds forecasts only.

### Bureau of National Statistics (BNS, stat.gov.kz)

| Document | URL | Saved as | Used for |
|---|---|---|---|
| Fuel and energy balance 2025 (T-05-02-G), table 1 | https://stat.gov.kz/api/iblock/element/411634/file/en/ | Т-05-02-Г (2025) eng.xlsx | 2025 imports, exports, losses |
| FEB 2024 | https://stat.gov.kz/api/iblock/element/411633/file/en/ | Т-05-02-Г (2024) англ.xlsx (identical to the copy already in the folder) | 2024 |
| FEB 2023 | https://stat.gov.kz/api/iblock/element/205511/file/en/ | Б-05-03-Г (2023) англ.xlsx (identical) | 2023 |
| FEB 2022 | https://stat.gov.kz/api/iblock/element/75937/file/en/ | Б-05-03-Г_(2022)-англ.xlsx (identical) | 2022 |
| FEB 2021 | https://stat.gov.kz/api/iblock/element/37685/file/en/ | Б-05-03-Г_(2021)-англ.xlsx (identical) | 2021 |
| FEB 2020 (RU/KZ, RAR) | https://stat.gov.kz/api/iblock/element/72057/file/ru/ | Б-05-03-Г (2020).rar (part 1 xls, sheet 2_4; sheet 5 for RES by type) | 2020 |
| Energy balance in the IEA format 2014-2023 (ktoe; sheets marked UNOFFICIAL) | https://stat.gov.kz/api/iblock/element/43865/file/en/ | Energy balance in the IEA format.xlsx (identical) | 2015-2019 imports, exports, losses |
| Production of industrial products 1990-2025, sheet электроэнергия | https://stat.gov.kz/api/iblock/element/5814/file/ru/ | Производство промышленной продукции в Республике Казахстан (1990-2025).xlsx | BNS generation totals 2015-2025 |
| Monthly supply section production Jan-Dec 2025 | https://stat.gov.kz/api/iblock/element/318628/file/ru/ | Снабжение электроэнергией газом паром горячей водой и кондицион воздухом в РК (январь -декабрь 2025г).xlsx | cross-check only (operational 2025: 123,595.9) |

Fuel and energy balances before 2020 are not on the current BNS site (publication lists start at 2020). No BNS table publishes electricity output by fuel. The FEB gives output by plant type (electricity plants and CHP, main activity and autoproducer) and renewable output by type. The B-05-01 file already in the folder is the 2022 household energy survey; it was not used.

### Government, Ministry of Energy, press

- Ministry of Energy, page "Электроэнергетика": https://www.gov.kz/memleket/entities/energo/activities/215?lang=ru (saved `gov.kz_energo_activities_215.html`). Gives the 2019 peak: "Годовой максимум нагрузок в ЕЭС Казахстана за прошедший ОЗП зафиксирован 26 ноября 2019 года и составил 15 182 МВт", and 22,936.6 MW installed on 1 January 2020.
- Government briefing for the meeting of 27 May 2025, KEGOC section: https://primeminister.kz/assets/media/ism-ot-27-maya.pdf (saved). Gives 17,203 MW on 8 December 2024, +577 MW vs the 2023-2024 winter, which implies 16,626 MW for that winter.
- Government briefing for the meeting of 5 May 2026: https://primeminister.kz/assets/media/zp-ot-5-maia-2026-g.pdf (saved). Gives 17,724 MW on 18 December 2025, +521 MW vs the 2024-2025 winter, and 2025 consumption of 124.6 TWh.
- NUR.KZ, 15 December 2022, citing the KEGOC press service: https://www.nur.kz/society/2001718-istoricheskogo-maksimuma-dostiglo-potreblenie-elektroenergii-v-kazahstane/ (saved `nur.kz_2001718_peak_2022.html`). Gives 16,459 MW on 7 December 2022 and generation of 15,203 MW. This is a secondary source, used for the date only.
- Ministry of Energy order of 2025 on guaranteed suppliers: https://www.gov.kz/uploads/2025/5/8/7cf96b1d722371b837bc6eb89ebc417d_original.413437.pdf (saved `7cf96b1d722371b837bc6eb89ebc417d_original.413437.pdf`). Names AO "Alatau Zharyq Kompaniyasy" as guaranteed supplier for Almaty city and AO "Astana-REC" for Astana.

### Tariffs, FX, VAT

- Almaty supplier notices (Filial AO "Alatau Zharyq Kompaniyasy" - "Energosbyt", https://esalmaty.kz): i4084 (tariffs from 15 Oct 2024, in force until 14 Jul 2025), i4109 (June 2025 draft, not adopted as such), i4113 (from 15 Jul 2025), i4126 (first October 2025 notice), i4130 (final October 2025 notice after DKREM conclusions of 01.10.2025), i4142 (from 1 Jan 2026, VAT 16 %), i4089 (explainer of the October 2024 change), and the tariff-plan page. URL pattern https://esalmaty.kz/ru/iNNNN, saved as `esalmaty_iNNNN.html` and `esalmaty_home-tariffs_almaty.html`.
- Rules for differentiating electricity tariffs by consumption volume of individuals (order No. 57-OD of 20.02.2009, as amended; register No. 5602): https://zakon.uchet.kz/rus/docs/V090005602_ (saved `zakon_uchet_V090005602_differentiation_rules.html`); official text at https://adilet.zan.kz/rus/docs/V090005602_ (the page loads by script, so it could not be read automatically).
- National Bank of Kazakhstan, average official rates 2025: https://nationalbank.kz/file/download/115791 (saved `2025 eng.xlsx`); see `KAZ_fx_tax.md`.
- Tax Code 2017, Art. 422: https://zakon.uchet.kz/rus/docs/K1700000120 (read, not saved: HTTP 429 on the second request); see `KAZ_fx_tax.md`.

## 4. Series notes

### Generation (`KAZ_generation.csv`)

- **2023, 2024, 2025**: market analyses, chart "Electricity generation by type of power plant". Coal, gas (TPP on gas + GTPP), fuel oil, hydro, wind, solar, biogas. The parts sum exactly to the annual report totals.
- **2020, 2021**: annual report tables. Steam turbines on pulverised coal = Coal; steam turbines on gas and fuel oil + gas turbines = Gas.
- **2015**: annual report, by plant type (TPP 74,091.8; GTPP 7,279.5; hydro, wind, solar). No coal split. No biogas line.
- **2016**: hydro 11,605.9 and GTPP 7,407.6 are published; TPP (79.4 %) and wind + solar (0.4 %) as shares only.
- **2017, 2018**: total only.
- **2019 (derived, flagged)**: AR 2019 gives only shares. The GWh values are the 2020 values (AR 2020 p.54) minus the 2019-2020 changes stated in AR 2020 p.56. They sum exactly to the published 2019 total (106,029.8) and reproduce the AR 2019 shares (81.1 % / 8.5 % / 9.4 % / 1.0 %).
- **2022 (derived, flagged)**: steam TPP 88,623.4 and GTPP 10,940.5 each come out identical from two independent statements (AR 2022 changes vs 2021, and AR 2023 changes vs 2022). Hydro 9,185.1 is the residual of the published total minus published parts. Wind, solar and bio are published (RES table).
- The `[derived ...]` tag in the source column marks all derived values. Drop them if only directly printed figures are wanted.
- **2023 revision**: AR 2023 gives 112,823.1 (equal to the sum of the fuel chart); the 2023 market analysis plant table and AR 2024 give 112,842.7. Consumption likewise 115,067.6 vs 115,087.2. The net import (2,244.5) is the same in both. The CSV uses the AR 2023 figures that match the fuel split.

### Capacity (`KAZ_capacity.csv`)

- 2020-2025 by type from the annual reports (table "Power plants / Installed capacity"). Gas includes oil-capable steam units.
- 2015-2019 totals only. AR 2017 dates 21,672.9 MW "as of 1 January 2017", but AR 2016 gives 22,055.5 MW for that same date. The KEGOC 2025 chart plots 21,672.9 at 2017, so it is treated as end-2017 and flagged.
- Gas turbine capacity is 2,059.7 MW at both end-2022 and end-2023. This is printed in both reports, possibly not updated.
- KEGOC also publishes "available capacity" (for example 20,081.0 MW on 1 January 2026), not used here.

### Trade (`KAZ_trade.csv`)

- `TOTAL` rows with the KEGOC basis are the sum of the partner rows. For each year 2016-2025 they reproduce the stated net balance exactly.
- 2015: only Russia is published as gross flows (imports 1,506.0, exports 1,034.6). Kyrgyzstan flows are described only in parts (sales December 2014 to April 2015, a swap of 249.5 received in July-August), so the 2015 KEGOC totals are left empty. The net import was 50.6.
- Central Asia by country: in 2016-2018 and 2022-2023 all flows were with Kyrgyzstan (stated; for 2018 implied, since the Kyrgyz flows equal the stated Central Asia net of 2.8). In 2019 and 2020 Uzbekistan received exports from Ekibastuz GRES-1, and Tajikistan exchanges are listed. 2021 gives the export split (Uzbekistan 637.7, Kyrgyzstan 686.8) but not the import split. 2024-2025 give only Central Asia totals, plus single-purchaser commercial exports to Kyrgyzstan (1,239.6 and 1,447.4, transit excluded). The single purchaser bought planned imports from Russia and Uzbekistan in 2024, and from Russia, Uzbekistan and Kyrgyzstan in 2025, but volumes by country are not published.
- 2020: the listed Central Asia items (Uzbekistan 810.5, Kyrgyzstan 53.6) leave 314.9 GWh of the 1,179.0 exports unassigned. That equals the Central Asia import (exports 1,179.0 minus net 864.1), so it is probably the return leg of the Kyrgyz and Tajik commodity exchange. This is not stated, so it is left unassigned.
- Mirror data from Kyrgyzstan and Uzbekistan were not collected. The lot 4 KGZ session was still running.

### Balance (`KAZ_balance.csv`)

Two rows per year: KEGOC (recommended; losses empty) and BNS. BNS generation is the industrial production series. Ember totals are within 10 GWh of it in 2015-2018, 30 to 190 GWh above it in 2019-2024, and 1.1 TWh above it in 2025. BNS imports, exports and losses come from the FEB for 2020-2025 and from the IEA-format balance for 2015-2019 (ktoe divided by 0.086). Caveats on the BNS losses:
- They jump between years (2024: 10,370; 2025: 18,350).
- The IEA-format sheets give different losses from the FEB for the same years (2022: 9,388 vs 12,440; 2023: 11,044 vs 14,987).
- The IEA-format sheets carry large statistical differences in electricity (2015: -11,668 GWh).

Use them with care.

### Peak (`KAZ_peak.csv`)

- 2019, 2022 (date), 2023, 2024, 2025: printed in text, with dates.
- 2017, 2018, 2020, 2021 (and the 2022 value): data labels of the max-load chart in the KEGOC 2025 market analysis (p.8). The same labels also appear in the 2023 and 2024 editions. The chart prints no year axis in the PDF text. I assigned each label to a year from the vector drawing: the max-load polyline has 36 points for 1990-2025, and its vertical scale was fitted to the four dated values 2022-2025. Each label then matches one point to within 10 MW. The 2020 (15,761) and 2021 (15,826) labels are 65 MW apart and sit in left-to-right order. On the same scale the unlabelled 2019 point reads 15,186 MW against the Ministry's 15,182 MW, which validates the method. The unlabelled 2015 and 2016 points read about 13,290 and 13,990 MW; they are chart readings, not published figures, so they are left empty.
- **2024 doubt**: the KEGOC market analysis 2024 gives 17,091 MW at 18:00 on 8 December 2024. The government briefings (27 May 2025, KEGOC section; and 5 May 2026: 17,724 - 521) give 17,203 MW for the same day. The CSV uses 17,203, the figure that the official year-on-year comparisons rest on, and lists 17,091 in the source. The 2025 figure is at 17:55, which suggests instantaneous values, while 17,091 is given at a full hour.
- The government and Ministry figures are winter-season maxima (autumn-winter period, "ОЗП"). All dated ones fall in November or December. Each winter's maximum is higher than the previous winter's, so it is also the calendar-year maximum: January and February belong to the previous winter, whose maximum was lower. This holds for 2023-2025, where both winters are known.
- KEGOC footnote: 2021 and 2022 maxima are "specified with the restrictions imposed on digital miners" of 330 MW and 676 MW. Read literally, actual demand would have been higher without the restrictions.

### Tariffs (`KAZ_tariffs.csv`)

- Supplier: since 1 January 2025 retail supply in Almaty is done by the regional grid company AO "Alatau Zharyq Kompaniyasy" through its branch "Energosbyt" (formerly TOO "AlmatyEnergoSbyt"). The supplier submits its limit price to the regional department of the Committee for Regulation of Natural Monopolies (DKREM) for review.
- Customer groups: group 1 households; group 2 consumers using electricity for non-household purposes (all business, including industry supplied at retail); group 3 budget-funded organisations; group 4 special economic zones and similar. Large industry on the wholesale market does not pay these tariffs. No published 2025 industrial wholesale tariff was found. The single purchaser's 2025 weighted monthly base sale prices ranged from 16.31 to 34.07 KZT/kWh excl. VAT (market analysis 2025, p.30-31); this is an energy-only price.
- 2025 had three periods. 1 January to 14 July: tariffs from the 15 October 2024 notice. 15 July: limit price 31.85 excl. VAT for all groups. 1 September (households, applied retroactively) and 1 October (other groups): final values after the DKREM additional conclusions of 1 October 2025, issued under a Deputy Prime Minister instruction to cut household tariffs. These final values supersede the first October notice, whose values are quoted in the source column.
- Households choose either the flat group-1 tariff or the three-level differentiated tariff ("Выбор тарифного плана ... осуществляется самостоятельно, путем подачи соответствующего заявления", notices i4126 and i4130). Levels are set per permanent resident, separately for homes with and without electric stoves.
- **Levels apply to successive slices.** The Rules (order 57-OD, paragraph 18) define V2 and V3 as "the consumption volume above which payment is charged at the second (third) level tariff". Appendix 1 computes the bill with the per-person level volumes (Wуст1, Wуст2) times the number of residents. Only the kWh above each threshold pay the higher rate. The formula itself is an image in the online text.
- Level thresholds in kWh per person per month for Almaty were not captured: they appear only as images on the supplier site.
- Astana (AO "Astana-REC") was not used: its sites did not respond (connection errors, an expired certificate on astanaenergosbyt.kz).

## 5. Comparison with the explorer today (Ember, UN Comtrade)

Generation, GWh (BNS = industrial production series):

| Year | KEGOC total | Ember total | BNS total | KEGOC coal | Ember coal | KEGOC gas | Ember gas | KEGOC hydro | Ember hydro | KEGOC wind | Ember wind | KEGOC solar | Ember solar |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2015 | 90,797 | 91,645 | 91,645 | | 64,521 | | 15,870 | 9,250 | 9,269 | 130 | 132 | 45 | 46 |
| 2016 | 94,076 | 94,642 | 94,642 | | 62,780 | | 17,319 | 11,606 | 11,621 | | 275 | | 88 |
| 2017 | 102,384 | 103,129 | 103,128 | | 70,571 | | 19,924 | | 11,210 | | 340 | | 93 |
| 2018 | 106,797 | 107,277 | 107,269 | | 75,758 | | 19,649 | | 10,376 | | 385 | | 150 |
| 2019 | 106,030 | 106,514 | 106,483 | | 75,002 | | 19,572 | 9,985 | 9,994 | | 707 | | 422 |
| 2020 | 108,086 | 108,706 | 108,628 | 74,498 | 73,651 | 21,693 | 22,209 | 9,546 | 9,660 | 1,093 | 1,029 | 1,252 | 1,314 |
| 2021 | 114,448 | 115,237 | 115,079 | 78,981 | 73,328 | 22,885 | 25,661 | 9,185 | 9,208 | 1,758 | 1,747 | 1,636 | 1,786 |
| 2022 | 112,866 | 113,606 | 113,453 | | 72,288 | | 27,196 | 9,185 | 9,201 | 2,362 | 2,312 | 1,755 | 1,926 |
| 2023 | 112,823 | 113,778 | 113,585 | 74,511 | 69,022 | 23,832 | 29,591 | 8,748 | 8,800 | 3,806 | 3,780 | 1,882 | 2,065 |
| 2024 | 117,915 | 118,859 | 118,670 | 74,469 | 69,398 | 25,798 | 31,136 | 11,223 | 11,285 | 4,498 | 4,450 | 1,896 | 2,076 |
| 2025 | 123,111 | 124,571 | 123,476 | 76,421 | 72,542 | 28,696 | 33,691 | 10,494 | 10,439 | 5,401 | 5,082 | 2,075 | 2,282 |

- Ember's totals and hydro track BNS closely (2025 excepted, see section 4). Its coal/gas split does not match KEGOC: Ember coal is 3.9 to 5.5 TWh lower and gas 5.0 to 5.8 TWh higher in 2023-2025; in 2021, 5.7 TWh less coal and 2.8 TWh more gas. Ember's oil (512-533 GWh in 2023-2025) compares with 22-43 GWh of fuel oil in KEGOC. The KEGOC series includes Tengiz, Kashagan and Karachaganak gas turbines, so the gap is not a coverage issue for gas.
- Ember solar is 150 to 210 GWh above KEGOC from 2021. The BNS FEB solar is closer to KEGOC (2024: BNS 1,890.4, KEGOC 1,895.6).

Capacity, MW:

| Year | KEGOC total | Ember total | KEGOC coal | Ember coal | KEGOC gas | Ember gas | KEGOC wind | Ember wind | KEGOC solar | Ember solar |
|---|---|---|---|---|---|---|---|---|---|---|
| 2015 | 21,307 | 19,320 | | 13,140 | | 3,370 | | 70 | | 60 |
| 2019 | 22,937 | 21,060 | | 13,400 | | 4,060 | | 280 | | 540 |
| 2020 | 23,622 | 21,650 | 13,407 | 13,400 | 6,012 | 4,060 | 509 | 490 | 958 | 910 |
| 2023 | 24,642 | 23,270 | 13,075 | 13,520 | 6,148 | 4,260 | 1,411 | 1,390 | 1,196 | 1,200 |
| 2025 | 26,807 | 24,260 | 13,679 | 13,250 | 6,847 | 4,920 | 2,071 | 1,910 | 1,353 | 1,330 |

Ember gas capacity is 1,900 to 1,950 MW below KEGOC's gas-and-oil steam plus gas turbines. Ember total is 1,370 to 2,550 MW lower.

Demand, GWh:

| Year | KEGOC | Ember | BNS (gen + imp - exp) |
|---|---|---|---|
| 2015 | 90,847 | 91,649 | 91,650 |
| 2018 | 103,228 | 103,796 | 103,789 |
| 2021 | 113,890 | 114,668 | 114,511 |
| 2022 | 112,945 | 115,058 | 114,904 |
| 2023 | 115,068 | 115,848 | 115,656 |
| 2024 | 119,996 | 121,269 | 121,057 |
| 2025 | 124,607 | 126,982 | 125,073 |

Trade, GWh (Comtrade = current explorer file):

| Year | KEGOC imp | KEGOC exp | BNS imp | BNS exp | Comtrade imp | Comtrade exp |
|---|---|---|---|---|---|---|
| 2015 | | | 1,618 | 1,614 | 1,618 | 1,614 |
| 2016 | 1,344 | 3,108 | 1,318 | 2,571 | 1,319 | 2,256 |
| 2017 | 1,269 | 5,796 | 1,327 | 5,691 | 1,014 | 2,356 |
| 2018 | 1,326 | 4,895 | 1,561 | 5,041 | 1,022 | 1,578 |
| 2019 | 1,698 | 2,534 | 1,935 | 2,418 | 1,073 | 888 |
| 2020 | 1,556 | 2,297 | 1,569 | 2,324 | 1,131 | 802 |
| 2021 | 2,094 | 2,651 | 2,071 | 2,639 | 1,188 | 522 |
| 2022 | 2,234 | 2,156 | 3,694 | 2,243 | 636 | 190 |
| 2023 | 5,063 | 2,818 | 4,781 | 2,710 | 4,764 | 2,523 |
| 2024 | 5,219 | 3,139 | 4,838 | 2,451 | | |
| 2025 | 5,440 | 3,944 | 5,144 | 3,547 | | |

Comtrade equals the BNS figures in 2015 and for 2016 imports, and is close to them in 2023. It misses large volumes in 2017-2022: for example Russia exports 2017 (KEGOC 5,788, Comtrade 2,353) and all of 2022 (Comtrade 636 / 190). The 2022 to 2023 jump in Comtrade imports (636 to 4,764) is an artefact; KEGOC shows 2,234 to 5,063, with the real step from Russia (1,930 to 4,994).

## 6. Open doubts

1. Coal and gas split missing for 2015-2019 and 2022. No official table was found (KEGOC annual reports, BNS FEB, BNS industrial production, Ministry pages). Earlier editions of the KEGOC market analysis (before 2023) may exist on paper or on request; they were not found online.
2. The 2019 and 2022 type values are derived (see 4). They are consistent across sources, but no single document prints them.
3. The KEGOC vs BNS generation gap of 360-850 GWh per year is unexplained. It probably comes from plants outside the UPS balance and from methodology.
4. 2024 peak: 17,091 MW (KEGOC market analysis) vs 17,203 MW (government / KEGOC winter review). The CSV uses 17,203.
5. Peaks for 2017, 2018, 2020 and 2021 rest on chart labels mapped to years by geometry (method in 4). The values are printed; the year assignment is mine.
6. BNS losses are erratic and differ between BNS's own FEB and its IEA-format tables.
7. 2015 trade totals and the 2020 assignment of 314.9 GWh of Central Asia exports are not published.
8. The capacity date for 2017 (AR 2017 typo) is inferred from the KEGOC chart.
9. Tariffs: Almaty only. Level thresholds were not captured. No published annual average household tariff exists; the CSV gives each period.
10. The interactive annual reports (ar20xx.kegoc.kz) were checked only for 2019; they repeat the PDF figures.

## 7. BNS generation by fuel (`KAZ_generation_bns.csv`, added on request)

**BNS publishes no split of fossil electricity into coal, gas and oil, in any year 2015-2025.** I checked these BNS products:
- the annual fuel and energy balances 2020-2025 (2021-2025 English table 1; 2020 RU/KZ bulletin, all sheets);
- the "Energy balance in the IEA format" 2014-2023;
- the yearly compilations "Fuel and energy balance of the Republic of Kazakhstan" for 2011-2015, 2012-2016, 2013-2017, 2014-2018 and 2015-2019;
- the industrial production table 1990-2025.

Every balance gives fuel inputs to power plants and CHP plants by fuel (thousand tons, million m3, TJ), never output by fuel. CHP inputs also produce heat, and BNS publishes no efficiency or allocation table. A coal/gas/oil output split would need assumptions, so none is made. The CSV row `Fossil fuels (coal, gas, oil; BNS gives no split)` is everything except hydro, wind, solar and biogas.

What BNS does publish, all in the CSV (main producers and autoproducers together):

| Year | Fossil (one figure) | Hydro, wind, solar, biogas | Source (BNS, all at stat.gov.kz) |
|---|---|---|---|
| 2015 | printed (82,198.0) | hydro, wind, solar | compilation 2011-2015, table 1.9, FEB 2015 in TJ, p.29-30 (TJ / 3.6) |
| 2016 | printed (82,658.2) | hydro, wind, solar | compilation 2012-2016 (С-37-Г-2017), table 1.11, FEB 2016 in TJ, p.29-30 |
| 2017 | printed (91,485.2) | hydro, wind, solar | compilation 2013-2017 (С-32-Г-2018), table 1.11, FEB 2017 in TJ, p.33-34 |
| 2018 | printed (96,363.1) | hydro, wind, solar, biogas | compilation 2014-2018 (С-32-Г-2018), FEB 2018 in thousand kWh, p.23-24 |
| 2019 | printed (95,386.2) | hydro, wind, solar (biogas: 0.03 GWh "other receipts" only, not counted) | compilation 2015-2019 (С-32-Г-2019), FEB 2019 in thousand kWh, p.23-25 |
| 2020 | printed (96,696.1) | hydro, wind, solar, biogas | FEB 2020 bulletin, part 1, sheets 2_4 and 2_5 |
| 2021-2025 | derived: total transformation output minus the renewable rows | hydro, wind, solar, biogas printed (2021 biogas only as fuel in TJ, so it sits in the residual) | FEB 2021-2025, sheet 1 |

The printed fossil figures for 2015-2019 also appear as "Производство (добыча)" in the multi-year electricity table 2.7 of the 2015-2019 compilation (p.31), which gives 82,198 / 82,658.2 / 91,485.2 / 96,363.1 / 95,386.2.

**Check against the BNS total** (industrial production series, the `Total` rows; same as the BNS rows of `KAZ_balance.csv`; each `Total` row's source states the sum and the difference):
- **Exact:** 2015 and 2016 (0.0), 2017 (+0.2), 2023 (0.0).
- **Within 5 GWh:** 2019 (-5.0), 2020 (+0.7), 2021 (-1.0).
- **Not within 5 GWh:** 2018 (+94.4), 2022 (+98.8), 2024 (+46.7), 2025 (+306.6). In 2022, 2024 and 2025 the balance's total output (113,552.1 / 118,716.6 / 123,782.2) is above the industrial production total (113,453.2 / 118,669.9 / 123,475.6). In 2018 the compilation's parts sum to 107,363.2 against 107,268.8.

BNS publishes both totals, and neither revision is explained. The CSV keeps the printed parts and the industrial production total; it does not force them to agree.

**The IEA-format sheets are not needed and should not be used for fuel detail.**
- Their "Solar" column equals solar + wind in 2021-2023 but not in 2015 (250.0 vs 177.9), 2019 (1,537.7 vs 1,098.3) or 2020 (2,518.6 vs 2,266.1).
- The compilations give the 2014-2016 balances only in whole ktoe.
- The sheets are marked UNOFFICIAL.

**What this says about Ember.**
- **Fossil:** Ember's coal + gas + oil equals the BNS fossil figure within 3 GWh in every year 2015-2021, and within 40 GWh in 2022-2024. In 2025 it is 909 GWh above (Ember's 2025 is its own estimate, as noted by the coordinator).
- **Hydro, wind, solar 2015-2017:** Ember equals BNS to 1 GWh.
- **2018:** Ember (hydro 10,376, wind 385, solar 150) does not match the 2014-2018 compilation (10,395.4 / 460.6 / 141.3).
- **2019-2024:** Ember's hydro and wind follow BNS, but its solar is 25-195 GWh above BNS. That explains why Ember's total sits above BNS's from 2019.
- **Coal / gas / oil:** Ember's split cannot come from BNS, which has none. It also differs from KEGOC's published split by up to 5.7 TWh of coal (section 5).

Options for the explorer if it must stay on BNS end to end:
- show one "Fossil (coal, gas, oil)" category plus hydro, wind, solar and bio from BNS; or
- take the coal/gas/oil split from KEGOC (2020, 2021, 2023-2025; UPS basis, slightly different totals) and leave other years combined.

Additional BNS sources (accessed 2026-12-20, saved in `data-source/raw/KAZ/` under their original names):

| Compilation | URL | Saved as |
|---|---|---|
| 2011-2015 (Astana 2016) | https://stat.gov.kz/api/iblock/element/21705/file/ru/ | `Топливно-энергетический баланс.rar` |
| 2012-2016 (Astana 2017; release calendar 17.11.2017) | https://stat.gov.kz/api/iblock/element/21704/file/ru/ | `С-37-Г-2017 (казрус).rar` |
| 2013-2017 (Astana 2018; release calendar 01.11.2018) | https://stat.gov.kz/api/iblock/element/18375/file/ru/ | `С-32-Г-2018 (каз-рус).rar` |
| 2014-2018 (Nur-Sultan 2019; release calendar 29.10.2019) | https://stat.gov.kz/api/iblock/element/18415/file/ru/ | `С-32-Г-2018 (каз-рус) (1).rar` |
| 2015-2019 (Nur-Sultan 2020; release calendar 29.10.2020) | https://stat.gov.kz/api/iblock/element/17301/file/ru/ | `С-32-Г-2019 (каз и рус).zip` |

Each archive holds the PDF that was read, plus a .doc copy that was not opened.

## Exchange rate and taxes (tariff)


Accessed 2026-12-20.

## Exchange rate

- **521.59 KZT per USD**, official rate of the National Bank of Kazakhstan, annual average 2025.
- Source: National Bank of Kazakhstan, "Official Foreign Exchange Rates on average for the period", file for 2025 (`2025 eng.xlsx`), sheet `2025`, row `1 US DOLLAR`, column `2025`.
  - Page: https://nationalbank.kz/en/news/oficialnye-kursy
  - File: https://nationalbank.kz/file/download/115791
  - Saved as `data-source/raw/KAZ/2025 eng.xlsx`.
- Method note in the file: "The average exchange rate for the period is calculated as the arithmetic average for the working days of the period."
- Monthly 2025 values in the same row run from 497.99 (March) to 540.74 (September). Quarterly: Q1 510.17, Q2 513.77, Q3 536.05, Q4 524.76.

## VAT on electricity

- **12 % in 2025.** Tax Code of the Republic of Kazakhstan of 25 December 2017 No. 120-VI, Article 422, paragraph 1: "Ставка налога на добавленную стоимость составляет 12 процентов и применяется к размеру облагаемого оборота и облагаемого импорта." I did not check the Code's exemption chapters; the supplier notices apply 12 % to every customer group, households included.
  - Text checked at https://zakon.uchet.kz/rus/docs/K1700000120 (official text: https://adilet.zan.kz/rus/docs/K1700000120). The saved copy failed because the site rate-limited the second request (HTTP 429), so no local copy exists.
  - Cross-check: every 2025 Almaty supplier notice quotes "with VAT" = "without VAT" x 1.12 (for example 31.85 -> 35.67 KZT/kWh, notice https://esalmaty.kz/ru/i4113). All 18 pairs in `KAZ_tariffs.csv` pass this check to the cent.
- **16 % from 1 January 2026** under the new Tax Code (Article 503). Source: supplier notice https://esalmaty.kz/ru/i4142: "с 1 января 2026 года базовая ставка налога на добавленную стоимость (НДС) увеличивается с 12% до 16% (статья 503 нового НК РК)". This does not affect 2025 values.
- The supplier notices quote only two figures per tariff: without VAT and with VAT. They list grid, capacity-market and renewables-support charges as reasons for price changes, not as separate lines on the bill.

## 2025 tariffs in USD (conversion only, 521.59 KZT/USD)

These are the Almaty values in `KAZ_tariffs.csv` divided by the 2025 average rate. They are not averages over the year. The tariff changed on 15 July, 1 September (households) and 1 October (non-household).

| Customer | Period | KZT/kWh incl. VAT | USD/kWh incl. VAT |
|---|---|---|---|
| Household, flat (group 1) | 1 Jan to 14 Jul | 30.90 | 0.0592 |
| Household, flat (group 1) | 15 Jul to 31 Aug | 35.67 | 0.0684 |
| Household, flat (group 1) | 1 Sep to 31 Dec | 31.53 | 0.0604 |
| Household, level 1 / 2 / 3 | 1 Sep to 31 Dec | 28.60 / 37.81 / 47.28 | 0.0548 / 0.0725 / 0.0906 |
| Non-household (group 2) | 1 Jan to 14 Jul | 33.69 | 0.0646 |
| Non-household (group 2) | 15 Jul to 30 Sep | 35.67 | 0.0684 |
| Non-household (group 2) | 1 Oct to 31 Dec | 42.28 | 0.0811 |

The explorer currently shows res 0.04 and ind 0.035 USD/kWh for Kazakhstan. Both are below every 2025 Almaty value above.
