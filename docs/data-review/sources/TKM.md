# Turkmenistan (TKM): official electricity statistics, 2015-2025

**Second check (20 December 2026), corrections to the text below:**

- UNSD's combustible fuels are shown as "Thermal", not gas (some turbines can also run on diesel).
- No household tariff is shown: the 2017 rate applied above a free allowance, abolished in 2019 for unpublished prices.
- UNSD's 2020 exports (4,444 GWh) are not contradicted by the importers' records (4,174 together); the Minister's 5.5 TWh is used.


Lot 4, Regional Power Explorer data review. All sources accessed 2026-12-20. Units: GWh = million kWh, MW = thousand kW.

## 1. Bottom line

- **Turkmenistan publishes almost no absolute annual electricity figures.** The State Committee on Statistics (stat.gov.tm) has no publications section online; its "Statistical Yearbook of Turkmenistan" (latest edition covers 2007-2023, announced 15.11.2024) is print only. Government reports usually give growth rates and plan fulfilment in percent. The Ministry of Energy site (minenergo.gov.tm) has no statistics.
- The only complete annual series is the **UN Energy Statistics Database (UNSD)**. Its Turkmenistan values carry no "estimate" footnote, but several are clearly placeholders (see section 6). It is labelled as UNSD in every row.
- Turkmen official absolute figures found (all from the State News Agency TDH quoting government sessions or leaders): production 2017, exports 2020, installed capacity in October 2020 and September 2022, plus partial-year figures for 2017 and January 2020.
- Exports by partner come only from importers (Iran, Afghanistan, Uzbekistan, Kyrgyzstan) and from the regional dispatcher CDC Energiya. Turkmenistan does not report trade to UN Comtrade.
- No official peak load. Tariffs: the latest official price decree is from October 2017; nothing confirms it for 2025.

## 2. Generation (TKM_generation.csv)

Definition: UNSD "Electricity - Gross production" (all producers, gross of own use). UNSD splits it into "From combustible fuels - Main activity" (UNSD files all of it under CHP plants) and "Hydro - Main activity". All Turkmen thermal plants burn natural gas (some gas turbines can also burn diesel), so combustible fuels are mapped to **Gas**. UNSD has no solar or wind rows for Turkmenistan.

| Year | UNSD gross production | UNSD gas | UNSD hydro | Turkmen official | Ember (explorer today) gas + hydro + solar | Status in CSV |
|---|---|---|---|---|---|---|
| 2015 | 22,534 | 22,531 | 3 | . | 22,530 + 0 + 0 | used |
| 2016 | 23,687 | 23,684 | 3 | . | 22,530 + 0 + 0 (copy of 2015) | used |
| 2017 | 23,897 | 23,893 | 3 | **23,848.595** (TDH) | 23,890 + 0 + 0 | both used, official as "Total (Turkmen official)" |
| 2018 | 25,364 | 25,361 | 3 | . | 25,360 + 0 + 0 | used |
| 2019 | 22,500 | 22,497 | 3 | . | 22,500 + 0 + 1 | used, DOUBT (round figure) |
| 2020 | 25,763 | 25,759 | 3 | . | 25,760 + 0 + 1 | used |
| 2021 | 28,400 | 28,394 | 6 | . | 28,390 + 10 + 1 | used |
| 2022 | 32,600 | 32,594 | 6 | . | 32,590 + 10 + 1 | used, DOUBT |
| 2023 | 32,600 | 32,594 | 6 | . | 32,590 + 10 + 6 (copy of 2022) | **not used**: every UNSD 2023 balance item equals 2022 |
| 2024 | 38,573 | 38,573 | not given | . | 33,000 + 10 + 14 | used (hydro empty) |
| 2025 | . | . | . | . | . | empty |

Gas + hydro differ from the total by 1 GWh in 2017 and 2020 (UNSD rounding).

Turkmen official figures (TDH), all verified in the saved pages:
- 2017 full year: "С января по декабрь 2017 года было выработано 23 миллиарда 848 миллионов 595 тысяч киловатт-часов электроэнергии при темпе роста 100,5 процента" (extended Cabinet session on 2017 results, TDH 27.01.2018, https://tdh.gov.tm/ru/post/11049/..., file `tdh_ru_post_11049.html`).
- Partial periods (not in the CSV): January-July 2017 14,169.949 GWh (growth 103.8%; TDH 04.08.2017 and 05.08.2017, files `tdh_ru_post_8340.html`, `tdh_en_post_8347.html`); January-August 2017 16,369.009 GWh (TDH 31.08.2017, `tdh_ru_post_8718.html`); January-October 2017 20,024.520 GWh (growth 102.7%; TDH 02.11.2017, `tdh_ru_post_9905.html`); January 2020 2,471.210 GWh (growth 115.1%; TDH 14.02.2020, `tdh_ru_post_21513.html`).
- Plans, not data (not in the CSV): 33 billion kWh by 2024, "27.2% more than in 2018" (2018-2024 programme, TDH 2017-2019); 37.5 billion kWh in 2028, "22.5% more than in 2022" (2022-2028 programme, TDH 03.09.2022). These percentages imply plan baselines of about 25.9 (2018) and 30.6 (2022) billion kWh; they are not used, but the second one is well below UNSD's 32,600 for 2022.

Solar and wind: a 10 MW hybrid solar-wind plant was built near Serdar (Balkan) under the Altyn Asyr lake concept (TDH 26.03.2026, `tdh_ru_post_48093.html`, says it "положило начало" green energy). No official generation figure exists for it. Ember's solar (1 to 14 GWh) has no official source and should be left empty.

## 3. Installed capacity (TKM_capacity.csv)

| Year | UNSD total | UNSD combustible (gas) | UNSD hydro | Turkmen official | Ember gas | Status |
|---|---|---|---|---|---|---|
| 2015 | 4,401 (footnote 1 "Estimate") | 4,400 (estimate) | 1 | . | 4,690 | not used (UNSD estimate) |
| 2016 | 4,675 | 4,674 | 1 | . | 4,940 | used |
| 2017 | 4,937 | 4,935 | 1 | . | 4,940 | used |
| 2018 | 6,511 | 6,510 | 1 | . | 6,520 | used |
| 2019 | 6,511 | 6,510 | 1 | 6,511.2 (Ministry page, undated, see below) | 6,520 | used (UNSD) |
| 2020 | 6,511 | 6,510 | 1 | **6,511.2** (TDH 28.10.2020) | 6,520 | official total; UNSD gas and hydro |
| 2021 | 6,511 | 6,510 | 1 | . | 6,950 | not used: contradicted (Lebap 432 MW added in 2021) |
| 2022 | 6,511 | 6,510 | 1 | **6,943.2** (TDH 03.09.2022) | 6,950 | official total only |
| 2023-2025 | 6,511 | 6,510 | 1 | . | 7,090 | not used (UNSD carried forward since 2018, contradicted) |

Official statements:
- "сегодня в системе Министерства энергетики Туркменистана функционируют 12 государственных электростанций суммарной мощностью 6511,2 МВт" (TDH 28.10.2020, "Промышленность, строительство, электроэнергетика: потенциал роста", https://tdh.gov.tm/ru/post/24862/promyshlennost-stroitelstvo-elektroenergetika:-potentsial-rosta, file `tdh_ru_post_24862.html`).
- "сегодня в стране действуют 12 электростанций мощностью 6943,2 мегаватта, где установлена 51 турбинная установка, из которых газовых турбин - 39, паровых - 12" (speech of the Chairman of the Halk Maslahaty at the State Energy Institute, Mary, TDH 03.09.2022, https://tdh.gov.tm/ru/post/32732/rabochaya-poezdka-predsedatelya-halk-maslahaty-milli-gengesha-v-maryjskij-velayat, file `tdh_ru_post_32732.html`). 6,943.2 = 6,511.2 + 432, matching the 432 MW gas turbine plant commissioned at Lebap in 2021 (TDH 26.03.2026, file `tdh_ru_post_48093.html`).
- Ministry of Energy, Türkmenenergo page (undated; the text says Hindiguş HPP, built 1913, is 106 years old, so written about 2019): "jemi bellenen kuwwatlylygy 6 511,2 MWt bolan 12 sany döwlet elektrik stansiýasy"; Hindiguş HPP has three 400 kW turbines, 1.2 MW in total, still generating (https://minenergo.gov.tm/karhanalar/turkmenenergo, file `minenergo.gov.tm_karhanalar_turkmenenergo.html`).
- Under construction: 1,574 MW combined-cycle plant near Turkmenbashy (Balkan), foundation stone November 2023 (TDH 03.11.2023 and later). Not in any capacity figure.

By fuel: everything except Hindiguş (1.2 MW) is gas-fired. UNSD splits 6,511 as 6,510 combustible + 1 hydro, so UNSD counts Hindiguş inside the 6,511.2. The 2022 statement lists 51 turbines, all gas or steam, which suggests the 6,943.2 MW may exclude Hindiguş. The CSV keeps the 2020 and 2022 official figures as **Total** only; Gas = Total or Total - 1.2 is left to the caller.

## 4. Trade (TKM_trade.csv)

Columns: `exports_gwh` = Turkmenistan's exports to the partner. `imports_gwh` is empty everywhere: Iran's export tables show 0 to Turkmenistan in 1395 and 1396 (and below 0.5 GWh in earlier editions, with inconsistent column placement), and no other source reports imports into Turkmenistan. UNSD has no import rows for Turkmenistan.

Basis labels:
- `Turkmen official`: Minister of Energy report quoted by TDH.
- `UNSD (country data, no estimate flag)`: UNSD "Electricity - exports".
- `regional dispatcher: CDC Energiya (CAPS)`: flows published by the Coordinating Dispatch Center of the Central Asian Power System (see CAPS.md).
- `mirror: <country> imports`: the importer's own statistics. Year label `SH13xx` = Iranian solar year (about 21 March to 20 March), `FY13xx` = Afghan fiscal year (about 22 December to 21 December). Calendar years otherwise.

### 4.1 Total exports

| Year | UNSD | Turkmen official | Used in CSV | Note |
|---|---|---|---|---|
| 2015 | 3,201 | . | UNSD | Iran SH1394 2,750.7 + Afghanistan FY1394 461.5 = 3,212.2 (close) |
| 2016 | 3,365 | . | UNSD | Iran SH1395 3,033.1 + Afghanistan FY1395 633.3 = 3,666.4 |
| 2017 | 3,395 | Jan-Nov 3,246.737 (TDH 09.12.2017) | UNSD | Jan-Jul 2,231.102 (growth 102.8%); Jan-Oct 3,099.572 (growth 100.1%) |
| 2018 | 3,603 | . | UNSD | |
| 2019 | 1,731 | . | **not used** | Uzbek (1,115.0) plus Afghan (688.4) import records alone exceed it, before Iran |
| 2020 | 4,444 | **5,500** ("5,5 миллиарда", Minister of Energy, Cabinet session, TDH 18.06.2021) | official | Uzbekistan 3,441.2 + Afghanistan 733.2 = 4,174.4 before Iran |
| 2021 | 6,479 | . | UNSD | CDC: Uzbekistan 4,209.9 + Kyrgyzstan 498.2 = 4,708.1 before Iran and Afghanistan |
| 2022-2024 | 9,000 each year | 2022 **plan** "до 9 миллиардов киловатт-часов" (TDH 03.09.2022) | **not used** | UNSD repeats the 2022 plan figure for three years |
| 2025 | . | . | empty | |

### 4.2 By partner

| Partner | Period | Exports (GWh) | Basis |
|---|---|---|---|
| Iran | SH1394 (21 Mar 2015 to 19 Mar 2016) | 2,750.694 | mirror: Tavanir 1395 edition (1394 edition had 2,736.802) |
| Iran | SH1395 (20 Mar 2016 to 20 Mar 2017) | 3,033.051 | mirror: Tavanir 1396 edition (1395 edition had 3,039.319) |
| Iran | SH1396 (21 Mar 2017 to 20 Mar 2018) | 2,388.185 | mirror: Tavanir 1396 edition |
| Afghanistan | FY1394 to FY1399 (about 2015 to 2020) | 461.5, 633.3, 658.82, 737.10, 688.42, 733.19 | mirror: NSIA yearbooks (from lot 3) |
| Uzbekistan | 2018 | 356 | CDC Energiya |
| Uzbekistan | 2019 to 2025 | 1,114.953; 3,441.157; 1,399.557; 3,903.637; 4,062.363; 3,028.950; 2,629.127 | mirror: Uzbekistan in UN Comtrade |
| Uzbekistan | 2021 to 2024 | 4,209.9; 4,529.4; 4,014.6; 3,087.8 | CDC Energiya |
| Kyrgyzstan | 2021, 2022 | 498.232; 264.117 | mirror: Kyrgyzstan in UN Comtrade |
| Kyrgyzstan | 2021 to 2024 | 498.2; 813.5; 1,770.7; 1,723.3 | CDC Energiya (transit through Uzbekistan) |
| Turkey (via Iran) | 2015-2025 | not separable | TEİAŞ publishes one border column "İRAN (TÜRKMENİSTAN)" (raw/TUR/teias_47_balance.xls, teias_48_balance.xlsx); the explorer's TUR.json already notes "Iran includes power from Turkmenistan" |

Findings:
- Uzbekistan: Comtrade and CDC agree within 2% in 2023 and 2024 but not in 2021 (1,399.6 vs 4,209.9) or 2022 (3,903.6 vs 4,529.4). CDC says Turkmen supplies to Uzbekistan come from "выделенными генераторами, подключенными к сетям энергосистемы Узбекистана" (isolated Turkmen units feeding the Uzbek grid), and part of the flow is transit to Kyrgyzstan. The Uzbek customs record for 2021 is probably incomplete. Comtrade has no Uzbek import from Turkmenistan in 2015-2018, while CDC shows 356 GWh in 2018.
- Kyrgyzstan: Comtrade matches CDC in 2021 (498.2) but is far lower in 2022 (264.1 vs 813.5) and empty in 2023-2025.
- Afghanistan after FY1399 and Iran after SH1396: no figure found (section 7).

## 5. Peak load (TKM_peak.csv)

No official figure for Turkmenistan's annual peak load was found. The Minister of Energy was quoted (CIET 2024 conference, Kazinform, not an official source and blocked to automated access) as saying domestic consumption is "about 3,000 MW"; that is not a defined peak and is not used. Turkmenistan does not run in parallel with the Central Asian Power System, and CDC Energiya's peak chart excludes it from 2004 ("с 2004 года без учета данных Туркм.ЭС", udc.uz). TKM_peak.csv is header only.

## 5b. Tariffs (TKM_tariffs.csv, TKM_fx_tax.md)

Latest official schedule found: presidential price decree reported 11.10.2017 (TDH post 9541; government portal post 9220). Citizens 2.50 TMT per 100 kWh VAT included (0.025 TMT/kWh, USD 0.0071 at the official 3.5 TMT/USD) above the then free allowance; budget organizations 3.31, businesses (state self-supporting and private entities, entrepreneurs) 6.28, foreign residents 2.17, diplomatic missions 3.31 TMT per 100 kWh, foreign legal entities USD 3.58 per 100 kWh, all VAT excluded (VAT 15%). Free supply to the population ended on 1 January 2019 (Halk Maslahaty resolution of 25.09.2018). No later electricity price act and no official document confirming these prices for 2025 were found, so the period column says so. There is no separate industrial tariff: industry pays the business rate.

## 6. Comparison with Ember and doubts

- Ember's generation equals UNSD rounded to 10 GWh, except 2016 (Ember repeats 2015: 22,530 vs UNSD 23,687) and 2024 (Ember 33,000 from another source vs UNSD 38,573). Ember's 2023 copy of 2022 mirrors UNSD's own carried-forward 2023 balance.
- Ember's hydro (10 GWh in 2021-2024) is higher than UNSD (3 GWh to 2020, 6 GWh 2021-2023). Hindiguş is 1.2 MW; 10 GWh would need a capacity factor near 95%. Ember's solar (1 to 14 GWh) has no official basis.
- Ember's implied net exports are 3,200 GWh every year 2015-2021 and 9,000 GWh 2022-2024. Official and UNSD figures vary from 3,201 to 6,479 (2015-2021), and 9,000 is the 2022 plan. **Ember demand for 2016-2024 should not be trusted.**
- UNSD doubts: (a) 2023 = 2022 for every item; (b) exports 9,000 in 2022-2024 equal the 2022 plan; (c) 2019 exports 1,731 are below two importers' records; (d) 2020 exports 4,444 vs the Minister's 5.5 billion; (e) capacity 6,511 frozen 2018-2025 despite +432 MW in 2021; (f) round production values 22,500 (2019), 28,400 (2021), 32,600 (2022). UNSD's notes for Turkmenistan say only "contains data from 1992"; they do not say whether the figures come from a questionnaire reply or from UNSD desk research.
- UNSD 2024 (38,573 GWh gross, 35,658 net, losses 4,112, final consumption 19,085) is a new, non-round balance, 18% above 2022, but its exports are still the carried 9,000. Provenance unknown; used with this warning.
- Official 2017 (23,848.6) is 48 GWh below UNSD (23,897). Both are in the CSV with distinct `fuel` labels.

## 7. Searched and not found

- stat.gov.tm: no publications, yearbook or tables online (English, Russian and Turkmen home pages checked); the SDG platform has no generation data. The Internet Archive CDX for stat.gov.tm returned HTTP 503 twice. The 2007-2023 yearbook (turkmenistan.gov.tm post 89538, 15.11.2024, file saved) is not online.
- Ministry of Energy (minenergo.gov.tm): news, laws, enterprise pages; no statistics. Türkmenenergo has no own site.
- CIS Electric Power Council (energo-cis.ru): Turkmenistan is not a member; no Turkmen data.
- Iran: Tavanir statistical site (amar.tavanir.org.ir) and Ministry of Energy portal (pep.moe.gov.ir) time out from the World Bank network. The Internet Archive holds the strategic editions only up to 1396 (stat96/rahbordi.pdf). Iran does not report HS 2716 imports to UN Comtrade (2015-2025 checked).
- Afghanistan: NSIA stopped publishing imports by partner after FY1399 (see lot 3).
- Turkey: TEİAŞ does not separate Turkmen-origin power from Iranian power.
- Tariffs after 2017, peak load, 2025 figures of any kind: not found.

## 8. Sources

UNSD
- U1 UNSD Energy Statistics Database via UNdata, last update 2026/12/11, record views filtered on Turkmenistan (crID 795): gross production https://data.un.org/Data.aspx?d=EDATA&f=cmID%3aEL%3bcrID%3a795%3btrID%3a01; combustible fuels main activity (trID 015C); hydro main activity (015HY); exports (04); imports (03, no rows); net production (019); gross demand (GA); losses (101); final consumption (12); solar (015S, no rows); wind (015W, no rows); capacity: total (cmID EC, trID 133 within the all-capacity view), main activity (CP), combustible fuels (1334), hydro (1332), solar (1336, no rows). Footnote legend on the pages: "1 - Estimate". Files `UNdata_EDATA_*.html`. Country notes: http://data.un.org/_Docs/Energy_Statistics_Database_notes_UNdata.pdf p.11 (file `Energy_Statistics_Database_notes_UNdata.pdf`). The UNdata CSV download handler returned HTTP 404, so the HTML record views were parsed.

Turkmen official (State News Agency TDH, tdh.gov.tm; government portal turkmenistan.gov.tm; Ministry of Energy)
- T1 TDH 27.01.2018, post 11049, 2017 production (file `tdh_ru_post_11049.html`).
- T2 TDH 18.06.2021, post 27765, Cabinet session: 2020 exports 5.5 billion kWh (file `tdh_ru_post_27765.html`).
- T3 TDH 28.10.2020, post 24862, 12 state power plants 6,511.2 MW (file `tdh_ru_post_24862.html`).
- T4 TDH 03.09.2022, post 32732, 12 plants 6,943.2 MW, 51 turbines; 2022 export plan 9 billion kWh; 2028 target (file `tdh_ru_post_32732.html`).
- T5 TDH 26.03.2026, post 48093, Lebap 432 MW commissioned 2021; 10 MW solar-wind plant (file `tdh_ru_post_48093.html`).
- T6 TDH 2017 partial-year results: posts 8311/8340/8347 (Jan-Jul), 8718 (Jan-Aug), 9905 (Jan-Oct), 10396/10399 (Jan-Nov exports); TDH 14.02.2020 post 21513 (January 2020).
- T7 TDH 11.10.2017, post 9541, price decree (file `tdh_en_post_9541.html`); government portal post 9220 (file `turkmenistan.gov.tm_en_post_9220.html`); Halk Maslahaty resolution of 25.09.2018 (policy.asiapacificenergy.org copy of parahat.info, file `Resolution of Khalk Maslakhaty of Turkmenistan of 2018 (RU).pdf`); government portal post 11369 (file `turkmenistan.gov.tm_en_post_11369.html`).
- T8 Ministry of Energy, Türkmenenergo page https://minenergo.gov.tm/karhanalar/turkmenenergo (file `minenergo.gov.tm_karhanalar_turkmenenergo.html`).
- T9 Government portal, "The Statistical Yearbook of Turkmenistan has been published", 15.11.2024, https://turkmenistan.gov.tm/en/post/89538/statistical-yearbook-turkmenistan-has-been-published (file saved).

Mirror and regional
- M1 Tavanir (Iran Ministry of Energy), "Detailed statistics of Iran electricity industry, strategic management edition" 1395 (PDF p.56, printed p.53) and 1396 (PDF p.62, printed p.59), table "واردات و تبادل انرژی برق با خارج از کشور" (imports and exchange with abroad), column ترکمنستان, row سال, MWh. Originals http://amar.tavanir.org.ir/pages/report/stat95/rahbordi95.pdf and http://amar.tavanir.org.ir/pages/report/stat96/rahbordi.pdf; Internet Archive copies https://web.archive.org/web/20171215142646/http://amar.tavanir.org.ir/pages/report/stat95/rahbordi95.pdf and https://web.archive.org/web/20180619131248/http://amar.tavanir.org.ir/pages/report/stat96/rahbordi.pdf. Files `stat95_rahbordi95.pdf`, `stat96_rahbordi.pdf` (and `stat94_rahbordi.pdf`, 1394 edition, PDF p.56: 1393 = 2,652,660 MWh, 1394 = 2,736,802 MWh). Column placement checked on page renders.
- M3 UN Comtrade HS 2716, importer-reported: Uzbekistan 2019-2023 and Kyrgyzstan 2021-2022 from the pipeline cache (saved 2026-06-12), Uzbekistan 2024-2025 from the public preview API (accessed 2026-12-20). Files in `raw/TKM/comtrade_mirror/`. Kyrgyzstan 2023-2025, Afghanistan, Iran, Tajikistan, Kazakhstan, Türkiye: no import record from Turkmenistan.
- M4 CDC Energiya decks (see CAPS.md): April 2019 (2018 matrix), November 2023 (2021-2022), April 2024 (2021-2023), May 2025 (2021-2024).
- M5 TEİAŞ annual statistics (lot 2 files `raw/TUR/teias_47_balance.xls`, `teias_48_balance.xlsx`), import column "İRAN (TÜRKMENİSTAN)".

## 9. Suggested use in the explorer

- Generation: UNSD 2015-2022 and 2024 (Gas + Hydro), with the 2017 official total shown in a note; leave 2023, 2025 and solar empty.
- Demand: only where both generation and total exports exist: 2015-2018 and 2021 (UNSD/UNSD), 2020 (UNSD generation, official exports). Imports are zero or negligible, but no source states them, so the caller should decide whether to treat them as 0.
- Trade: there is no single consistent partner series. Iran (SH) and Afghanistan (FY) are on non-calendar years; Uzbekistan and Kyrgyzstan have two sources each. Showing partners requires picking one basis per partner and labelling it.
- Capacity: 2016-2020 (UNSD, 2020 official total) and 2022 (official total); leave 2015, 2021, 2023-2025 empty.

## Exchange rate and taxes (tariff)


All sources accessed 2026-12-20. Files in `data-source/raw/TKM/`.

## Exchange rate

- Central Bank of Turkmenistan (CBT), official rate: **3.5000 TMT per USD** on 2 January 2025 and on 31 December 2025.
  - Daily rate lists "2025-nji ýylyň 2-nji ýanwaryndan güýje girýän pullaryň gatnaşyklarynyň sanawy", line "ABŞ-NYŇ DOLLARY 3,5000": https://www.cbt.tm/kurs/2025/02012025.html (file `cbt_kurs_2025_02012025.html`) and https://www.cbt.tm/kurs/2025/31122025.html (file `cbt_kurs_2025_31122025.html`). Archive index: https://www.cbt.tm/kurs/2025_en.html.
  - Current list "List of exchange rates valid December 21, 2026 ... USD DOLLAR 3,5000": https://www.cbt.tm/kurs/kurs_today_en.html (file `cbt_kurs_today_en.html`).
  - The same rate on the first and last day of 2025 means the 2025 average is 3.5000. No daily averaging was done.
- The official rate is administered. A parallel market rate exists but has no official source and is not used.

Conversions at 3.5 TMT/USD (arithmetic only):

| Customer | TMT per kWh | USD per kWh |
|---|---|---|
| Households, citizens | 0.0250 (VAT included) | 0.00714 |
| Households, foreign residents | 0.0217 (VAT excluded) | 0.00620 |
| Budget-funded organizations | 0.0331 (VAT excluded) | 0.00946 |
| Business (industry, commerce, entrepreneurs) | 0.0628 (VAT excluded) | 0.01794 |
| Foreign legal entities | set in USD: 0.0358 (VAT excluded) | 0.0358 |

## Taxes

- **VAT 15%.** Tax Code of Turkmenistan, Article 103 "Ставка налога на добавленную стоимость": "15 процентов - в отношении других налогооблагаемых операций" (0% for the operations of Article 105). The same article says that for goods and services sold at fixed state prices the tax is computed by the "calculation method" as rate/(100 + rate), that is 15/115 of a VAT-inclusive price. Source: FAOLEX copy of the consolidated Tax Code (amendments up to Law 212-VI of 30.11.2019), PDF p.96, https://faolex.fao.org/docs/pdf/tuk197671.pdf (file `tuk197671.pdf`). A consolidated text "as of 12.04.2025" exists on a private legal database (prg.kz) and was not used.
- The 2017 price decree states the citizens' electricity price **VAT inclusive** and all other electricity prices **VAT exclusive** ("The Decree also introduces the following VAT exclusive electricity rates"). Source: TDH, 11.10.2017 (file `tdh_en_post_9541.html`).
- Article 106 exempts "жилищно-коммунальные и эксплуатационные услуги, оказываемые населению" (housing and communal services to the population). Whether household electricity falls under this exemption is not stated; the decree text (VAT inclusive) is taken at face value. Open point.
- No other tax or levy on electricity bills was found.

## Tariff validity (read before using the 2025 tariff)

- The latest official electricity price schedule found is the presidential decree reported on 11 October 2017 (TDH and the government portal turkmenistan.gov.tm, post 9220). Gas prices in that decree apply "as from November 1, 2017"; the electricity part gives no separate date.
- From 1 January 2019 free electricity for the population was abolished (Halk Maslahaty resolution of 25 September 2018, "Neutral Turkmenistan" No. 243-244 of 26 September 2018; file `Resolution of Khalk Maslakhaty of Turkmenistan of 2018 (RU).pdf`; government portal post 11369, 25.09.2018). The resolution says electricity is supplied "на платной основе по льготным и доступным ценам" and asks the Cabinet to prepare the implementing acts. No implementing act with new electricity prices was found.
- No official document confirming the prices in force during 2025 was found. TKM_tariffs.csv therefore labels the period "from 2017-11 (latest official schedule found; 2025 not confirmed)".
