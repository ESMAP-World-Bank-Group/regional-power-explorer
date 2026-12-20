# Tajikistan: official electricity statistics 2015-2025

**Second check (20 December 2026), corrections to the text below:**

- TajStat does publish customs quantities by country (foreign-trade yearbook 2025: 2024 exports 2,166 GWh, imports 516 GWh), far below its balance (3,907 and 1,618): not used. The text below says partners are published in dollars only.
- UN Comtrade is not used: the 2020 Comtrade rows described below are not published.



## 1. Summary

| Block | Coverage | Source | Status |
|---|---|---|---|
| Generation | 2015-2025 | TajStat: total and hydro; thermal computed as the difference. 2025 by type (thermal, hydro, solar) | Complete. Thermal fuel split not published |
| Capacity | 2015-2024 | TajStat: total and hydro; thermal computed | 2025 not published |
| Balance | 2015-2025 | TajStat electricity balance | Complete |
| Trade totals | 2015-2025 | TajStat electricity balance | Complete |
| Trade by partner | 2015-2024 | CDC Energiya (Uzbekistan, Afghanistan, Kyrgyzstan, Kazakhstan); NSIA mirror for Afghanistan 2015-2020; Comtrade last resort 2020 | Partial: partner sums fall short of the totals; no partner data for imports from Uzbekistan; 2025 none |
| Peak load | none | none found | Empty |
| Tariffs 2025 | full year | Government Resolutions No. 546 (as amended) and No. 165 (legal database extract); household rows from press reports | Household rows rest on news reports |
| FX and taxes | 2025 | NBT bulletin; VAT unverified | See `TJK_fx_tax.md` |

## 2. Definitions

**Generation.** "Производство электроэнергии", million kWh, all power stations, with hydro as an "of which" row ("в том числе гидроэлектростанции").

- For 2015-2024 TajStat publishes only the total and hydro. The CSV row "Thermal and other" is computed here as total minus hydro. It covers fossil plants and any solar.
- For 2025 the monthly report for January-December 2025 gives thermal 1,641.4, hydro 22,346.6 and solar 1.9 GWh, total 23,989.9 GWh.
- The final 2025 total in "Таджикистан в цифрах 2026" is 23,983 GWh. That figure is used in the balance.
- Fuel split of thermal (coal or gas): not published.

**Capacity.** "Мощность, тыс. квт", all power stations and hydro. Thermal is computed as the difference. TajStat does not say whether the figures are year-end or annual average.

**Balance.**

| TajStat row | CSV column |
|---|---|
| Произведено | generation |
| Получено из-за пределов республики | imports |
| Отпущено за пределы республики | exports |
| Потери в сети общего пользования | losses |
| Израсходовано на собственные нужды | (own needs; in the source text only) |
| Потреблено электроэнергии (final consumption) | (in the source text only) |

The CSV `consumption` is generation + imports - exports, computed here, to match the explorer's demand definition. It equals the published losses + final consumption (+ own needs from 2018). In the 2015-2017 edition, own needs are inside final consumption.

**Note on 2025 own needs.** The 2025 own-needs figure is printed as 23.0 against 241.6 in 2024. It is consistent with the other 2025 lines (the balance closes), but looks like a possible misprint of 230.

## 3. Sources

### 3.1 Agency on Statistics under the President (TajStat), stat.tj

All PDFs are listed on https://www.stat.tj/ru/elektronnye-versii-publikaczij-arhiv/ and saved in `TAJSTAT/`. Printed page = PDF page in each case.

**(a) Statistical Yearbook 2021, 30 years of independence edition** ("Омори солона / Статистический ежегодник 2021").

- URL: https://www.stat.tj/wp-content/uploads/2026/06/ezhegod.-30-let-2021.pdf.
- p.415: table "Мощность электростанций и производство электроэнергии", 1991-2020. Used for capacity and generation 2015-2020.
- p.416: table "Электробаланс" 2015-2020. Used for the balance 2015-2020.

**(a2) Statistical Yearbook 2018** (https://www.stat.tj/wp-content/uploads/2024/08/ezhegodnik-2018.pdf, pp.276-278), saved and used only as a check.

- It gives 2015 total capacity as 6,279 MW against 6,283 in the 2021 edition.
- Its electricity balance uses an older definition: consumption includes losses (15,829 for 2015).

**(b) Statistical Yearbook 2025.**

- URL: https://www.stat.tj/wp-content/uploads/2026/03/okonchat-ezhegodnik-2025.pdf.
- p.269: capacity and production for 1991, 2000, 2005, 2010, 2015, 2018-2024. Used for 2021-2024.
- p.270: "Электробаланс" 2018-2024. Used for 2021-2024.
- The values for 2015 and 2018-2020 are identical to the 2021 yearbook.

**(c) "Промышленность 2025"** (file name machmuai-sanoat-2024.pdf, released February 2026).

- URL: https://www.stat.tj/wp-content/uploads/2026/02/machmuai-sanoat-2024.pdf, p.27. Same tables.
- It differs from the Yearbook 2025 by 1 GWh in 2022 (exports 3,344 against 3,343; consumption 14,711 against 14,712).
- The earlier edition "Промышленность 2024" (machmuai-sanoat-2024-1.pdf, p.26) is also saved.

**(d) "Таджикистан в цифрах 2026"** (November 2026).

- URL: https://www.stat.tj/wp-content/uploads/2026/11/ohiron-variant-tadzhikistan-v-czifrah-asosi-rab-8.pdf.
- pp.114-115: "Электробаланс" 2020-2025. Used for the 2025 balance.
- It has no 2025 capacity table.

**(e) "Социально-экономическое положение Республики Таджикистан, январь-декабрь 2025 года".**

- URL: https://www.stat.tj/wp-content/uploads/2026/06/dekabr-2025-doklad-rusi.pdf.
- Printed p.157 (PDF p.17), table "Производство электроэнергии и теплоэнергии". Used for 2025 generation by type.
- It also gives 2024: thermal 1,659.4, hydro 20,767.1, solar 1.2, total 22,427.7. The yearbook hydro for 2024 is 20,755; the CSV keeps the yearbook.

**(f) TajStat open-data portal**, https://data.stat.tj/. Saved as `TAJSTAT/datastat_SeriesData_<id>_ru.json` and `datastat_show_<id>_ru.html`. Used only as a cross-check.

| Id | Series | Unit, years | Notes |
|---|---|---|---|
| 243 | Production, total / hydro / "Отопительно-электрический центр" | billion kWh, 1 decimal | The CHP line shows 0.04 for 2015-2016 against a computed thermal of 302 and 600 GWh, so it does not cover all thermal output in those years |
| 374 | Exports | million kWh, 2000-2025 | |
| 378 | Imports ("Входная мощность") | labelled billion kWh but in million kWh | |
| 229 | Consumption by sector | billion kWh | |
| 375 | Export price | USD per kWh | |

Portal trade totals differ slightly from the yearbook: 2016 imports 38.5 against 103; 2023 exports 3,606.6 against 3,462.

**(g) "Внешнеэкономическая деятельность Республики Таджикистан 2025".**

- URL: https://www.stat.tj/wp-content/uploads/2026/02/sbornik-ves-za-2025-g.pdf.
- p.57: electricity exports by country, thousand USD, 2020-2024. p.62: imports by country, thousand USD.
- These give partner shares by value only, not quantity, so they are not used in the CSV.
- 2024 exports by value: Uzbekistan 46.8, Afghanistan 65.9, Kazakhstan 3.8, Kyrgyzstan 0.3 (million USD).
- 2024 imports by value: Uzbekistan 29.1 and Kyrgyzstan 0.4 (million USD). Imports come almost entirely from Uzbekistan.

### 3.2 CDC Energiya (partner flows)

**2021-2024.** Same Mirzaev slide as for Kyrgyzstan: UNECE-ESCAP consultations, Astana, 28 May 2025, slide 4.

- URL: https://www.unescap.org/sites/default/d8files/event-documents/Abdurashid%20Mirzaev%20CDC%20Energia_0.pdf. Saved in `CDC/`.

| Flow | 2021 | 2022 | 2023 | 2024 |
|---|---|---|---|---|
| Tajikistan to Uzbekistan | 1,146.8 | 839.4 | 907.5 | 933.2 |
| Tajikistan to Afghanistan | 1,275.2 | 1,663.7 | 1,624.7 | 1,525.4 |

The April 2024 CDC slide (CAREC ESCC) gave 1,534.5 GWh for Tajikistan to Afghanistan in 2023. CDC shows no flow from Uzbekistan to Tajikistan.


- Tajikistan to and from Kyrgyzstan, all four years;
- in 2018 also Tajikistan to Uzbekistan 1,480.9 GWh, and 12.1 GWh each way with Kazakhstan.

These matrices do not include Tajik supplies to Afghanistan.

### 3.3 Afghanistan mirror (2015-2020)


- These are Afghan solar years 1394-1399. Lot 3 maps them to 2015-2020; they are not calendar years.
- They are labelled MIRROR in the CSV.

### 3.4 UN Comtrade, last resort (2020 only)

- Used only for years without CDC data (2019-2020), and only when the Comtrade total for the flow is within 3% of TajStat.
- Only 2020 exports pass: 1,834.9 against 1,870.
- The rows used are Uzbekistan 756.9, Kyrgyzstan 134.9, Kazakhstan 12.2, and "Areas, nes" 8.1. Afghanistan is taken from the NSIA mirror instead.
- Raw files: `data-source/raw/COMTRADE/TJK_<year>_<M|X>.json`. Only the aggregate rows are used (customsCode C00, motCode 0, partner2Code 0); the files also hold breakdown rows.

### 3.5 Tariffs

**Resolution No. 546.** Government Resolution No. 546 of 29 Nov 2023 "О тарифах на электрическую и тепловую энергию", in force 1 Jan 2024, text as amended to 30.10.2024.

- Free extract of the Continent legal database: https://continent-online.com/Document/?doc_id=34992866, saved in `LEGAL/`.
- Annex 1, visible rows: industrial and non-industrial 70.35 dirams/kWh; budget, utilities and others 30.75; TALCO 18.06.

**Resolution No. 165.** Government Resolution No. 165 of 11 March 2025, in force 1 April 2025, repealed from 1 Feb 2026 by No. 709.

- Extract: https://continent-online.com/Document/?doc_id=35160173, saved in `LEGAL/`.
- Annex 1: industrial and non-industrial 80.90; budget etc. 35.36; TALCO 20.77.

**The household row is not visible in either free extract.** The household values come from press reports:

- TASS via fomag.ru, 12 Dec 2023: 30.75 dirams from 1 Jan 2024 (+16%, previously 26.51).
- Asia-Plus, "Electricity rates to rise in Tajikistan from April 1", quoting Resolution No. 165 as published in "Jumhuriyat": 35.36 dirams from 1 April 2025, "up from 30.75".
- Both pages are saved in `NEWS/`.
- No consumption blocks are shown for 2025. Press reports say a block above 10,000 kWh/month was introduced only by Resolution No. 709 for 2026.

**Asia-Plus prints some stale "before" values.** For other groups (budget 26.51, TALCO 15.57, metallurgical plant 60.65) it gives the pre-2024 values; the amended Resolution No. 546 shows 30.75, 18.06 and 70.35. The CSV uses the legal text for those groups.

### 3.6 Local leads: the three Sales*.xlsx files

`data-source/raw/TJK/Sales.xlsx` and `Sales (1).xlsx` are identical.

- They are exports of the TajStat open-data indicator 229 "Потребляемая мощность", electricity consumption by sector in billion kWh, 2000-2025. Every value matches `https://data.stat.tj/Home/SeriesData/229?lang=ru`.
- The sheet and file name "Sales" is the default of the portal's DevExtreme/ExcelJS export.
- The citable public URL is https://data.stat.tj/Home/show/229?lang=ru.
- In this series "Total" excludes network losses, which are shown separately.
- The 2016 "Other areas" value of 4.3 looks wrong: the sector values then add to 17.1 against a total of 15.9.

`Sales (2).xlsx` has one "Total" row, 2000-2023 (for example 122.2 in 2020, 54.7 in 2023).

- It does not match any electricity indicator I downloaded (ids 229, 243, 374, 375, 378).
- Its origin is not identified. It is not used.

### 3.7 Sources tried without result

**Peak load: none found.** I searched:

- TajStat publications;
- the Barqi Tojik site, whose "Выработка", "Финансы и аудит" and "Открытые данные" links are placeholders, and its Internet Archive copies (consumer and auditor-report pages only);
- the CDC site udc.uz;
- the SO UPS foreign TSO review.

The Government "Программа развития электроэнергетического сектора на 2026-2030 годы" (Resolution No. 648 of 26 Nov 2025) may contain peak and capacity data. Only a paywalled copy was found (continent-online doc_id 32799008). `TJK_peak.csv` is header-only.

**Partner quantities from national statistics: not published.** TajStat publishes partner values in USD only.

**Barqi Tojik.** Its auditor reports exist only as old Internet Archive pages. Not pursued.

## 4. Series (from the CSVs)

| Year | Generation | Hydro | Thermal and other (computed) | Imports | Exports | Consumption (gen+imp-exp) | Losses | Capacity total | Hydro MW | Thermal and other MW |
|---|---|---|---|---|---|---|---|---|---|---|
| 2015 | 17,162 | 16,860 | 302 | 63 | 1,396 | 15,829 | 2,670 | 6,283 | 5,861 | 422 |
| 2016 | 17,232 | 16,632 | 600 | 103 | 1,428 | 15,907 | 2,746 | 6,577 | 5,858 | 719 |
| 2017 | 18,144 | 17,163 | 981 | 110 | 1,421 | 16,833 | 2,884 | 5,718 | 5,000 | 718 |
| 2018 | 19,742 | 18,394 | 1,348 | 559 | 2,945 | 17,356 | 2,878 | 6,197 | 5,479 | 718 |
| 2019 | 20,676 (balance 20,677) | 19,169 | 1,507 | 281 | 3,175 | 17,783 | 2,429 | 6,475 | 5,757 | 718 |
| 2020 | 19,771 | 18,114 | 1,657 | 379 | 1,870 | 18,280 | 2,549 | 6,356 | 5,758 | 598 |
| 2021 | 20,625 (balance 20,624) | 18,967 | 1,658 | 883 | 3,307 | 18,200 | 4,071 | 6,476 | 5,758 | 718 |
| 2022 | 21,400 | 19,924 | 1,476 | 797 | 3,343 | 18,854 | 3,920 | 6,506 | 5,788 | 718 |
| 2023 | 21,861 | 20,632 | 1,229 | 945 | 3,462 | 19,344 | 3,786 | 6,562 | 5,844 | 718 |
| 2024 | 22,428 | 20,755 | 1,673 | 1,618 | 3,907 | 20,139 | 3,628 | 6,611 | 5,893 | 718 |
| 2025 | 23,989.9 (final 23,983) | 22,346.6 | 1,641.4 thermal + 1.9 solar | 2,702 | 5,361 | 21,324 | 3,108 | not published | | |

## 5. Comparison with Ember and UN Comtrade (current explorer data)

The comparison uses the working-tree `public/data/supply/TJK.json`. It is not modified here.

| Year | TajStat total | Ember total | TajStat hydro | Ember hydro | TajStat thermal+other | Ember fossil+solar | TajStat demand | Ember demand |
|---|---|---|---|---|---|---|---|---|
| 2015 | 17,162 | 17,160 | 16,860 | 17,000 | 302 | 160 | 15,829 | 15,820 |
| 2016 | 17,232 | 17,240 | 16,632 | 16,630 | 600 | 610 | 15,907 | 15,910 |
| 2017 | 18,144 | 18,110 | 17,163 | 17,130 | 981 | 980 | 16,833 | 16,800 |
| 2018 | 19,742 | 19,740 | 18,394 | 18,390 | 1,348 | 1,350 | 17,356 | 17,350 |
| 2019 | 20,676 | 20,960 | 19,169 | 19,170 | 1,507 | 1,790 | 17,783 | 18,070 |
| 2020 | 19,771 | 20,100 | 18,114 | 18,110 | 1,657 | 1,990 | 18,280 | 18,610 |
| 2021 | 20,625 | 20,721 | 18,967 | 18,660 | 1,658 | 2,061 | 18,200 | 18,301 |
| 2022 | 21,400 | 21,492 | 19,924 | 19,920 | 1,476 | 1,572 | 18,854 | 18,942 |
| 2023 | 21,861 | 21,232 | 20,632 | 20,000 | 1,229 | 1,232 | 19,344 | 18,712 |
| 2024 | 22,428 | 22,204 | 20,755 | 21,000 | 1,673 | 1,204 | 20,139 | 19,604 |
| 2025 | 23,990 | 24,048 | 22,347 | 22,674 | 1,643 | 1,374 | 21,324 | 18,867 |

**Generation: close to TajStat except for some thermal and hydro years.**

- Ember matches TajStat within 1% in 2015-2018 and 2022.
- Ember adds 280-400 GWh of gas generation in 2019-2021 that TajStat does not show.
- Ember uses round hydro values (20,000 in 2023, 21,000 in 2024) that are 632 GWh below and 245 GWh above TajStat.

**Demand: Ember 2025 is about 2,460 GWh below TajStat.** TajStat net exports in 2025 are 2,659 GWh (exports 5,361, imports 2,702). Ember's implied net exports are 5,181 GWh, so it appears to miss most of the 2025 imports.

**Capacity: TajStat is above Ember throughout.**

- TajStat hydro is about 900 MW above Ember in 2015-2016 (5,861 against 4,960) and 519 MW above in 2018.
- TajStat publishes 5,000 MW hydro and 5,718 MW total for 2017, between 5,858 (2016) and 5,479 (2018). That looks like a break in the TajStat series, but it is printed the same way in the 2018 and 2021 yearbooks and in "Промышленность 2024".
- TajStat's computed thermal capacity (718 MW) compares with Ember's coal + gas of 610 MW.

**Comtrade (current explorer trade file).**

| Year | TajStat imports | Comtrade imports | TajStat exports | Comtrade exports |
|---|---|---|---|---|
| 2015 | 63 | 0 | 1,396 | 0 |
| 2016 | 103 | 110 | 1,428 | 106 |
| 2017 | 110 | 58 | 1,421 | 56 |
| 2018 | 559 | 590 | 2,945 | 2,991 |
| 2019 | 281 | 0 | 3,175 | 1,737 |
| 2020 | 379 | 294 | 1,870 | 1,827 |
| 2021 | 883 | 226 | 3,307 | 1,269 |
| 2022 | 797 | 810 | 3,343 | 3,380 |
| 2023 | 945 | 478 | 3,462 | 3,243 |

Comtrade misses Tajik exports to Afghanistan in 2015-2017 and understates them in 2019 (61 GWh) and 2021 (775 GWh). Afghan statistics record 0.9-1.5 TWh a year in 2015-2020, and CDC 1,275 GWh in 2021.

## 6. Trade by partner (TJK_trade.csv)

Partner rows do not add up to the TajStat totals:

| Year | Partner sum | TajStat total exports |
|---|---|---|
| 2015 | 1,314 | 1,396 |
| 2018 | 2,410 | 2,945 |
| 2021 | 2,422 | 3,307 |
| 2022 | 2,503 | 3,343 |
| 2023 | 2,532 | 3,462 |
| 2024 | 2,459 | 3,907 |

- The CDC slide lists only selected pairs (Uzbekistan and Afghanistan).
- The 2018 matrix flow to Uzbekistan (1,481) is well below the Tajik customs figure (1,900).
- Imports by partner exist only for Kyrgyzstan and Kazakhstan (CDC 2015-2018). TajStat's USD table shows imports come almost entirely from Uzbekistan, but no official quantity is published.
- 2019 and 2025 have no partner rows except the 2019 NSIA mirror for Afghanistan.

## 7. Open doubts

1. **Thermal output and capacity for 2015-2024 are computed** as total minus hydro. Their fuel split (coal or gas) is not published.
2. **2025 generation figures disagree slightly.** The 2025 split comes from the January-December monthly report. The final yearbook total for 2025 is 6.9 GWh lower (23,983).
3. **2025 capacity** is not yet published.
4. **Capacity anomaly in 2017** (hydro 5,000 MW), and a 900 MW gap with Ember's hydro capacity in 2015-2016.
5. **Own needs in 2025** (23.0 GWh) are probably a misprint.
6. **Household tariffs** rest on press reports quoting the resolutions. Whether 2025 tariffs include VAT is not verified, nor is the 14% rate.
7. **Peak load.** None published.
8. **CDC figures are regional dispatch-centre presentation numbers.** They are not national statistics; their basis (metered or scheduled) is not stated.

## Exchange rate and taxes (tariff)


All sources accessed 2026-12-20. Saved copies are under `data-source/raw/TJK/`.

## 1. Exchange rate, calendar 2025

**10.0119 TJS per USD**, average for January-December 2025.

- Source: National Bank of Tajikistan (NBT), "Банковский статистический бюллетень" No. 12 (365), December 2025. Table 30 "Официальный курс иностранных валют (сомони)", row "доллар США", line "2025 (миёнадавра)" (cumulative average for the period), December column, PDF p.84.
- URL: https://nbt.tj/upload/iblock/bb6/v5xmiyf9lwgcs8pbi5k91lpi9zq5ypfb/BULL_12_03.pdf, listed on https://nbt.tj/ru/statistics/statistical_bulletin.php as "Последный выпуск 2025 год, №12 (365)". Saved as `NBT/BULL_12_03.pdf`.
- The same row gives the monthly averages for 2025: 10.9421 (January) falling to 9.2434 (December). Their simple mean, computed here, is 10.0177. The NBT period average (10.0119) is used because NBT publishes it.
- The somoni strengthened through 2025. The end-December rate was 9.2513.

## 2. Taxes on electricity in 2025

**VAT inclusion is likely but not verified for 2025.**

- The resolutions that set the 2025 tariffs (Government Resolution No. 546 of 29 Nov 2023 as amended, then No. 165 of 11 Mar 2025) do not say whether VAT is included in the part I could read. I read the free extract of the Continent legal database; the official legal portal was not reached.
- Barqi Tojik's tariff page today shows the tariffs in force from 1 Feb 2026 (Resolution No. 709): households 0.4137 TJS/kWh, industry 0.9465 TJS/kWh. It states "Цены указаны с учётом налога на добавленную стоимость (НДС)". Source: https://barqitojik.tj/ru/tariffs-ru/, saved as `BARQITOJIK/barqitojik_tariffs_ru_2026-12-20.html`.
- The 2026 resolution tariff for households (41.37 dirams, per press reports) equals the Barqi Tojik VAT-inclusive price. So the resolution tariffs are most likely VAT-inclusive. I assume the 2025 ones are too, but no 2025 document confirms it.

**VAT rate.** The standard VAT rate is reported as 14% for 2024-2026. This comes from the Tax Code of the Republic of Tajikistan of 23 Dec 2021 No. 1844, art. 397(4), a transitional rate; the base rate in art. 264(1) is 15%.

- This was read only in a secondary summary (https://www.lookuptax.com/docs/country/tajikistan-vat-guidelines-indirect-tax), not in the official text. The Tax Committee site andoz.tj timed out.
- I found no electricity-specific VAT exemption or reduced rate, but the official exemption list was not checked.

**Open point.** Confirm the VAT inclusion and the 14% rate on the official legal portal (Национальный центр законодательства, adlia.tj) or with the Antimonopoly Service.
