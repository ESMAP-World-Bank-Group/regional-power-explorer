# Kyrgyzstan: official electricity statistics 2015-2025

**Second check (20 December 2026), corrections to the text below:**

- UN Comtrade is not used: the 2019 Comtrade rows described below are not published.
- Partners are kept only where CDC Energiya's flows match NSC's totals within 0.5%; thermal plants are shown as "Thermal".



## 1. Summary

| Block | Coverage | Source | Status |
|---|---|---|---|
| Generation | 2015-2025 | NSC: hydro, thermal, "other" (2025 only) | Complete. Thermal fuel split not published |
| Capacity | 2015-2025 | NSC yearbook "Промышленность": hydro, thermal, other | Complete |
| Balance | 2015-2025 | NSC electricity balance | Complete |
| Trade totals | 2015-2025 | NSC electricity balance | Complete |
| Trade by partner | 2015-2018, 2021-2024 | CDC Energiya presentations; 2019 exports from UN Comtrade (last resort) | Gaps: 2019 imports, 2020, 2025 |
| Peak load | none | none found | Empty |
| Tariffs 2025 | full year | NESK page (Jan-Apr), Cabinet Resolution No. 227 (May-Dec) | Complete |
| FX and taxes | 2025 | NSC/NBKR; Tax Code | See `KGZ_fx_tax.md` |

**The NSC sharply contradicts Ember for 2024-2025.** NSC generation is 14,736 GWh in 2024 and 15,420 GWh in 2025. Ember shows 15,803 and 12,928. The NSC series is internally consistent: generation + imports - exports = consumption including losses, in every year. The 2025 NSC figure (+4.6% on 2024) is confirmed in the text of the NSC yearbook "Промышленность Кыргызской Республики 2021-2025", p.12: "В 2025 году выработано 15,4 млрд. киловатт-часов электроэнергии, что на 4,6 процента больше, чем в 2024 году".

## 2. Definitions

**Generation.** "Произведено электроэнергии": gross output of all power stations, million kWh. It is split by NSC into:

- hydro ("гидроэлектростанции");
- thermal ("тепловые электростанции");
- from 2025, "прочие электростанции" (17.1 GWh, 30 MW). NSC does not say what kind of plant "other" is. It is probably the new solar plants, but that is not stated, so it is kept as "Other".

NSC does not split thermal output by fuel (coal, gas, oil). The fuel-energy balance gives fuel inputs in tonnes of coal equivalent only. I did not split thermal output into fuels: no published split exists.

**Imports.** "Получено из-за пределов республики". The footnote says "фактически включая перетоки", i.e. actual physical receipts including transit flows.

**Exports.** "Отпущено за пределы республики".

**Consumption.** "Потреблено электроэнергии" includes the line "Потери в электросетях общего пользования". It equals generation + imports - exports, so it matches the explorer's demand definition.

**Capacity.** "Мощность, тыс. кВт", year-end installed capacity by plant type.

- The NSC thermal capacity jumps from 632 MW (2015-2020) to 924 MW (2021-2025).
- The NSC hydro capacity drops from 3,674 MW (2020) to 2,780 MW (2021), then recovers to 3,455 MW (2025).
- NSC gives no explanation for either change. They are probably reclassifications or units out of service (Toktogul rehabilitation). They are kept as published; Ember shows the same hydro drop.

## 3. Sources

### 3.1 National Statistical Committee (NSC), stat.gov.kg

The old domain stat.kg redirects to stat.gov.kg; its https certificate is for the new domain.

**(a) Generation: dynamic table 1.05.01.03** "Производство электроэнергии по электростанциям", sheet "1.05.01.03 (ГКЭД-3)", years 2011-2025.

- URL: https://stat.gov.kg/ru/statistics/download/dynamic/344/, listed on https://stat.gov.kg/ru/statistics/promyshlennost/.
- Saved as `NSC/1.05.01.03 Производство электроэнергии по электростанциям..XLS`.

**(b) Balance and trade totals: dynamic table 1.05.01.02** "Электробаланс отраслей экономики", sheet "1.05.01.02 (ГКЭД-3)", years 2011-2025.

- URL: https://stat.gov.kg/ru/statistics/download/dynamic/1248/.
- Saved as `NSC/1.05.01.02 Электробаланс отраслей экономики..XLS`.

**(c) Capacity: yearbook "Промышленность (в) Кыргызской Республике"**, Excel appendices, table "Мощность электростанций и производство электроэнергии".

All files are listed on https://stat.gov.kg/ru/publications/sbornik-promyshlennost-kyrgyzskoj-respubliki-2008-2012g/, saved under `NSC/` with the file names below.

| Years used | Edition | Table | File |
|---|---|---|---|
| 2015, 2016 | 2012-2016 | 23 | `6a7056cd-ef1e-4296-bb28-e168767cc1be.xls` |
| 2017 | 2017-2021 | 9.1 | `41511402-a0bf-4d83-b4ef-f1406d9fcf6e.xls` |
| 2018 | 2018-2022 | 9.1 | `edf779c0-ed83-42a5-8b89-d7d9bca3ed3e.xls` |
| 2019 | 2019-2023 | 9.1 | `50c0d252-3180-4b8f-9201-04e4c58e5ba9.xls` |
| 2020 | 2020-2024 | 8.1 | `2d03c14c-56a7-4510-9b48-03fab92bae23.xls` |
| 2021-2025 | 2021-2025 (released 06.11.2026) | 8.1, sheet "8 -8.2" | `90cf269b-5897-4b3f-9e81-68fe0d50de82.xls` |

The 2011-2015 edition (`ab043701-...xls`) is also saved and gives the same 2015 values. The build script checked every overlapping year across editions: there are no revisions. The 2021-2025 PDF is saved too (`e57dbcbb-fef2-44bc-b153-a8fa3067545b.pdf`); text p.12 confirms 15.4 billion kWh for 2025.

**(d) Fuel-energy balance 2024** "Топливно-энергетический баланс Кыргызской Республики", table 8 "Баланс электроэнергии" 1999-2024.

- URL: https://stat.gov.kg/media/publicationarchive/abf5982a-fb97-4996-ab6d-0f6c62d16fe9.xlsx, from https://stat.gov.kg/ru/publications/toplivno-energeticheskij-balans/.
- Used only as a cross-check (see section 7).

**(e) Exchange rate: dynamic table 4.02.00.01** (see `KGZ_fx_tax.md`).

Dynamic tables 1.12.01.01-1.12.01.04 (fuel-energy resources, thousand tce) are saved but not used.

### 3.2 CDC Energiya presentations (partner flows)

**2021-2024.** CDC "Energia" (Coordinating Dispatch Centre of the Central Asian power system, Tashkent), Chief Dispatcher A.T. Mirzaev.

- Title: "Трансграничная торговля электрической энергией в Центральной Азии и вопросы интеграции ВИЭ в регионе".
- Presented at the UNECE-ESCAP Regional Stakeholder Consultations on Financing Energy Connectivity in Central Asia, Astana, 28 May 2025. PDF dated 2025-06-02.
- Table "Экспорт/импорт" on slide 4, million kWh, 2021-2024.
- URL: https://www.unescap.org/sites/default/d8files/event-documents/Abdurashid%20Mirzaev%20CDC%20Energia_0.pdf. Saved as `CDC/Abdurashid Mirzaev CDC Energia_0.pdf`.

The rows used:

| Flow | 2021 | 2022 | 2023 | 2024 |
|---|---|---|---|---|
| Kazakhstan to Kyrgyzstan | 686.8 | 696.6 | 1,440.9 | 1,239.6 |
| Turkmenistan to Kyrgyzstan | 498.2 | 813.5 | 1,770.7 | 1,723.3 |
| Uzbekistan to Kyrgyzstan | 504.4 | 1,300.0 | 145.6 | 515.0 |
| Kyrgyzstan to Uzbekistan | 246.2 | 250.0 | 82.0 | 71.7 |

**2015-2018.** CDC export-by-import matrices from two presentations by Kh. Shamsiev:

- "The Interconnected Power Grid of Central Asia", CAREC ESCC, March 2018, p.6. Covers 2015 and 2016.
- "Современное состояние и перспективы развития ОЭС ЦА", April 2019, p.17. Covers 2017 and 2018.

### 3.3 Tariffs

**January-April 2025: NESK tariff page.** OJSC "Национальная электрическая сеть Кыргызстана" (NESK) page "Тарифы", in tyiyn/kWh.

- Internet Archive capture of 18 Feb 2025: https://web.archive.org/web/20250218004128/https://www.nesk.kg/ru/abonentam/tarif/. Saved as `NESK/nesk_tarif_wayback_20250218004128.html`.
- These tariffs come from the 2021-2025 medium-term tariff policy: Cabinet Resolution No. 192 of 30 Sep 2021, amended 11 times, last by No. 752 of 10 Dec 2024.
- I could not retrieve those repealed texts. The public search of cbd.minjust.gov.kg returns only acts in force.

**May-December 2025: Cabinet Resolution No. 227** of 24 April 2025, "Об утверждении Среднесрочной тарифной политики Кыргызской Республики на электрическую энергию на 2025-2030 годы".

- In force 1 May 2025. Published in "Эркин Тоо" No. 32 (3688) of 29 April 2025.
- Annex 1: tariffs "без учета налогов", column "2025 г.". Annex 4: application rules (paras 15, 16 and 22 for the 700 kWh block).
- Ministry of Justice database: https://cbd.minjust.gov.kg/7-40808/edition/30913/ru. JSON copies of the original and the 18.07.2025 editions are saved in `MINJUST/`. The 18.07.2025 edition (Resolution No. 427) only adds football institutions to a group; it changes no tariff value.
- NESK showed the same values on 18 Jun 2025 and 12 Oct 2025 (captures saved in `NESK/`). It showed the 2026 values (1.64 / 2.94) by 15 May 2026.

**Household blocks are successive slices.**

- The lower rate applies to a guaranteed monthly volume of 700 kWh (computed as 23.014 kWh per day).
- The excess is billed at the higher rate on a separate line (Annex 4, paras 15, 16, 22).
- Households in high-mountain and remote areas pay the lower rate on all consumption.

**Taxes.** Household electricity bears no VAT or sales tax. Non-household tariffs exclude VAT 12% and sales tax 1%. Details in `KGZ_fx_tax.md`.

### 3.4 Sources tried without result

**Peak load: none found.** No official annual peak load (MW) was found for any year. I searched:

- NSC tables and yearbooks;
- the NESK site (quarterly and annual reports, news);
- the Ministry of Energy site minenergo.gov.kg, which returns HTTP 403 to automated access; its Internet Archive file list shows no statistical report;
- the OJSC "Электрические станции" site (financial statements and project reports only);
- CDC Energiya's site udc.uz (no statistics);
- the SO UPS foreign TSO review.

Press reports quote daily consumption records in million kWh, not MW, and are not official documents. `KGZ_peak.csv` is therefore header-only.

**Trade by partner from national statistics: not published.**

- NSC published electricity (HS 2716) by country in its monthly trade bulletins only up to October 2023 (economist.kg, 20 Feb 2024). The annual trade yearbook has no electricity-by-country table.
- Those bulletins are customs data, the same base as UN Comtrade.

**KSE disclosure portal (oi.kse.kg): no use.** The quarterly prospectuses of "Электрические станции" contain no production data, and the API needs a login.

## 4. Series (from the CSVs)

| Year | Generation | Hydro | Thermal | Other | Imports | Exports | Consumption incl. losses | Losses | Capacity total | Hydro MW | Thermal MW |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2015 | 13,016.6 | 11,092.7 | 1,923.9 | | 745.8 | 182.2 | 13,580.2 | 2,431.8 | 4,309.1 | 3,676.5 | 632.6 |
| 2016 | 13,118.4 | 11,497.8 | 1,620.6 | | 385.1 | 198.0 | 13,305.5 | 2,308.4 | 4,309.3 | 3,676.8 | 632.5 |
| 2017 | 15,429.5 | 14,191.2 | 1,238.3 | | 15.2 | 1,213.2 | 14,231.5 | 2,372.7 | 4,321.1 | 3,688.6 | 632.5 |
| 2018 | 15,728.0 | 14,318.3 | 1,409.7 | | 14.9 | 752.8 | 14,990.1 | 2,434.6 | 4,305.6 | 3,673.1 | 632.5 |
| 2019 | 15,115.2 | 13,859.2 | 1,256.0 | | 269.2 | 269.4 | 15,115.0 | 2,337.6 | 4,305.4 | 3,673.1 | 632.3 |
| 2020 | 15,404.2 | 13,979.1 | 1,425.1 | | 352.6 | 300.1 | 15,456.7 | 2,414.9 | 4,305.9 | 3,673.6 | 632.3 |
| 2021 | 15,138.0 | 12,957.1 | 2,180.9 | | 1,682.8 | 546.2 | 16,274.6 | 2,427.6 | 3,704.5 | 2,780.4 | 924.1 |
| 2022 | 13,882.5 | 11,928.6 | 1,953.9 | | 2,806.4 | 550.0 | 16,138.9 | 2,388.5 | 4,068.0 | 3,144.0 | 924.0 |
| 2023 | 13,839.3 | 12,030.6 | 1,808.7 | | 3,488.8 | 138.4 | 17,189.7 | 2,538.3 | 4,067.3 | 3,143.3 | 924.0 |
| 2024 | 14,736.1 | 12,935.8 | 1,800.3 | | 3,841.5 | 158.2 | 18,419.5 | 2,762.3 | 4,237.7 | 3,313.7 | 924.0 |
| 2025 | 15,420.1 | 13,370.2 | 2,032.8 | 17.1 | 3,998.6 | 302.3 | 19,116.3 | 2,758.7 | 4,408.9 | 3,454.9 | 924.0 |

Other capacity in 2025: 30.0 MW.

## 5. Trade by partner (KGZ_trade.csv)

**Rows per year.** Each year has a `TOTAL` row from the NSC balance. Partner rows come from:

- 2015-2018: CDC matrices.
- 2019: Comtrade, exports only, last resort. Kyrgyz-reported exports to Kazakhstan, 271.1 GWh, against an NSC total of 269.4.
- 2021-2024: CDC Mirzaev 2025 slide.

**Gaps.** 2019 imports, 2020, and 2025 have no partner rows.

**Comtrade rule.** Comtrade rows are used only for years without CDC data, and only when the Comtrade reporter total is within 3% of the NSC total. The 2020 Comtrade totals (53 and 44 GWh) are far below NSC (353 and 300), so 2020 is left without partners.

**The CDC flows do not add up to the NSC totals.**

- 2015: CDC Kyrgyz exports are 353.9 GWh (337.5 of them to Kazakhstan) against NSC 182.2. CDC records physical flows that can include transit through the Kyrgyz grid between north and south Kazakhstan. That transit is not in the NSC export line.
- 2021-2024: CDC lists no Kyrgyz exports to Kazakhstan, so CDC exports (246, 250, 82, 72) are below NSC (546, 550, 138, 158).
- 2021-2024: CDC imports (1,689, 2,810, 3,357, 3,478) are close to NSC in 2021-2022. They fall short by 132 GWh in 2023 and 364 GWh in 2024. This is probably Russian supplies through Kazakhstan, which CDC mentions in the text without a figure.

**Turkmenistan.** CDC says Turkmen supplies come from dedicated units connected to the Uzbek grid, i.e. they transit Uzbekistan.

## 6. Comparison with Ember and UN Comtrade (current explorer data)

The comparison uses the working-tree `public/data/supply/KGZ.json`, which is the new Ember release. It is not modified here.

| Year | NSC total | Ember total | NSC hydro | Ember hydro | NSC thermal+other | Ember fossil+solar | NSC consumption | Ember demand |
|---|---|---|---|---|---|---|---|---|
| 2015 | 13,017 | 12,920 | 11,093 | 10,990 | 1,924 | 1,930 | 13,580 | 13,470 |
| 2016 | 13,118 | 13,150 | 11,498 | 11,380 | 1,621 | 1,770 | 13,306 | 13,280 |
| 2017 | 15,430 | 15,370 | 14,191 | 14,060 | 1,238 | 1,310 | 14,232 | 14,150 |
| 2018 | 15,728 | 15,430 | 14,318 | 14,170 | 1,410 | 1,260 | 14,990 | 14,680 |
| 2019 | 15,115 | 14,970 | 13,859 | 13,710 | 1,256 | 1,260 | 15,115 | 14,970 |
| 2020 | 15,404 | 15,401 | 13,979 | 13,980 | 1,425 | 1,421 | 15,457 | 15,451 |
| 2021 | 15,138 | 15,141 | 12,957 | 12,960 | 2,181 | 2,181 | 16,275 | 16,271 |
| 2022 | 13,882 | 13,821 | 11,929 | 11,900 | 1,954 | 1,921 | 16,139 | 16,171 |
| 2023 | 13,839 | 13,607 | 12,031 | 11,760 | 1,809 | 1,847 | 17,190 | 16,957 |
| 2024 | 14,736 | 15,803 | 12,936 | 14,000 | 1,800 | 1,803 | 18,420 | 19,283 |
| 2025 | 15,420 | 12,928 | 13,370 | 12,010 | 2,050 | 918 | 19,116 | 16,408 |

**2015-2023: close to NSC.** Ember is within about 2% of NSC, and identical for 2020-2021.

**2024: Ember hydro is too high.** Ember hydro is 14,000 GWh (a round number), 1,064 GWh above NSC.

**2025: Ember is well below NSC.** Ember thermal (918) is less than half of NSC thermal (2,033), and Ember hydro is 1,360 GWh below. The Ember 2025 drop to 12.9 TWh is not supported by any national figure: NSC, its yearbook text and the TEB all show growth. The older Ember release (git HEAD) had 15,770 GWh (2024) and 15,700 GWh (2025).

**Capacity.** Ember hydro equals NSC hydro, rounded, in every year; Ember appears to use the NSC series.

- Ember thermal: 660 MW until 2016, then 810 MW.
- NSC thermal: 632.5 MW until 2020, then 924 MW.
- 2025: Ember solar 100 MW, NSC "other" 30 MW.

**Comtrade (current explorer trade file).**

| Year | NSC imports | Comtrade imports | NSC exports | Comtrade exports |
|---|---|---|---|---|
| 2015 | 746 | 729 | 182 | 184 |
| 2016 | 385 | 0 | 198 | 588 |
| 2017 | 15 | 0 | 1,213 | 1,215 |
| 2018 | 15 | 0 | 753 | 755 |
| 2019 | 269 | 0 | 269 | 271 |
| 2020 | 353 | 53 | 300 | 44 |
| 2021 | 1,683 | 498 | 546 | 302 |
| 2022 | 2,806 | 326 | 550 | 0 |
| 2023 | 3,489 | 0 | 138 | 0 |

- Comtrade misses most imports from 2016 and most flows from 2020.
- The raw file `COMTRADE/KGZ_2016_M.json` holds 71,953,819 thousand kWh from Kazakhstan, a unit error that the explorer shows as 0.
- The zero years in the explorer reflect missing customs declarations, not zero trade.

## 7. Open doubts

1. **2015-2016 trade revised between two NSC tables.** The 2024 fuel-energy balance table 8 gives 2015 imports 729.3 and exports 183.8. That equals Comtrade, so it is customs-based. The dynamic table gives 745.8 and 182.2. For 2016 the TEB gives 330.7 and 199.1; the dynamic table gives 385.1 and 198.0. The CSVs use the dynamic table, the latest and consistent with consumption.
2. **2015 production also revised.** The TEB gives 13,029.5 and the dynamic table 13,016.6.
3. **Capacity breaks in 2021** (hydro -893 MW, thermal +292 MW). Published without explanation.
4. **The 2025 "other power stations" type is not named** (17.1 GWh, 30 MW).
5. **Thermal fuel split.** Not published. Mapping thermal output to Coal would be an assumption.
6. **Tariffs, January-April 2025.** These rest on the NESK page (Internet Archive capture), not on the legal text, which I could not retrieve.
7. **Peak load.** None published.
8. **CDC figures are a regional dispatch centre's presentation numbers.** They are not national statistics, and CDC does not say whether they are metered or scheduled.

## Exchange rate and taxes (tariff)


All sources accessed 2026-12-20. Saved copies are under `data-source/raw/KGZ/`.

## 1. Exchange rate, calendar 2025

**87.3598 KGS per USD**, average for 2025.

- Source: National Statistical Committee (NSC), dynamic table 4.02.00.01 "Номинальный курс отдельных валют", row "Доллар США / Средний за период", column 2025. The table footnote says the data are those of the National Bank of the Kyrgyz Republic (NBKR).
- URL: https://stat.gov.kg/ru/statistics/download/dynamic/511/ (listed on https://stat.gov.kg/ru/statistics/vneshneekonomicheskaya-deyatelnost/). Saved as `NSC/4.02.00.01 Номинальный курс отдельных валют..xlsx`.
- Same table, end of 2025: 87.4453. Average 2024: 87.1503.

Cross-check with the NBKR daily official rates:

- File: "Ежедневные официальные курсы по USD (данные с 2010 г.)", https://www.nbkr.kg/EXCEL/dailyrus.xls, listed on https://www.nbkr.kg/index1.jsp?item=1562&lang=RUS. Saved as `NBKR/dailyrus.xls`.
- Sheet "2025" has 365 daily rates, from 86.9963 (1 Jan) to 87.4177 (31 Dec).
- Their mean, computed here, is 87.3590. This is within 0.001 of the NSC figure.

## 2. Taxes on electricity in 2025

**Source**: Tax Code of the Kyrgyz Republic of 18 January 2022 No. 3. I read the edition of 10.07.2025 from the Ministry of Justice legal database (https://cbd.minjust.gov.kg/3-39/edition/34825/ru). The API copy is saved as `MINJUST/cbd_3-39_taxcode_edition_34825_ru.json`. The other 2025 editions (12.02.2025, 31.07.2025, 29.10.2025, 31.12.2025) were not compared article by article.

**Households pay no tax on electricity.**

- Art. 267 "Поставка коммунальных услуг": supply to an individual for household use of "электроэнергии и газа" (with water, heat and other utilities) "является поставкой, освобожденной от НДС".
- Art. 364(3)(1): "От уплаты налога с продаж освобождается реализация: 1) электроэнергии, теплоэнергии и природного газа физическому лицу для бытовых целей".
- So the household tariffs in `KGZ_tariffs.csv` are the full price paid.

**Other consumers pay VAT and sales tax on top of the tariff.**

- The tariffs in Cabinet Resolution No. 227 are stated "без учета налогов" (Annex 1 and Annex 2 titles).
- VAT is 12% (art. 254(1): "ставка НДС устанавливается в размере 12 процентов от облагаемой поставки").
- Sales tax is 1% (art. 368(1)(1)(a): 1% "при реализации товаров, работ, услуг, облагаемых НДС ... для торговой деятельности и сферы производства товаров"). Art. 258(1)(3) treats "снабжение электроэнергией" as a supply of goods. The 1% rate for electricity is my reading of these two articles. The Code has no electricity-specific sales tax rate.
- Crypto-mining is also subject to a separate 10% "налог на майнинг". Its base is the electricity bill including VAT and sales tax (arts. 437-439).

**Doubt.** For January-April 2025 the source is the NESK tariff page. That page does not say whether its tariffs are with or without taxes. Its values from June 2025 are identical to the Resolution No. 227 figures "без учета налогов". So it most likely shows tariffs before tax all year.
