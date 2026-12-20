# Central Asian Power System (CAPS): interstate flows and peak, 2015-2025


## 1. What CDC Energiya publishes

The Coordinating Dispatch Center "Energiya" (KDTs "Energiya", Tashkent) coordinates the parallel operation of the power systems of southern Kazakhstan, Kyrgyzstan and Uzbekistan (Tajikistan was isolated from December 2009 and is being reconnected; Turkmenistan runs separately and supplies Uzbekistan and Kyrgyzstan from units connected to the Uzbek grid).

- **Website**: https://udc.uz/ (rebuilt in 2026; the old domain cdc.uz is now a domain auction page). Pages: activity, CAPS history, CDC history, network map, REMIT programme, news (tenders). **No statistics, reports or data downloads.** Its task list includes "представление энергосистемам оперативной и отчетной информации по межсистемным перетокам электроэнергии", i.e. flow reports go to the member systems, not to the public.
- The CAPS history page (https://udc.uz/istoriya-oes-ca/, file `udc.uz_istoriya-oes-ca.html`) has five chart images (files `dinamika1.jpg` to `dinamika5.jpg`): generation and consumption 1960-2008 by five-year steps (without Turkmenistan from 2000), installed capacity 1960-2009, **CAPS and South Kazakhstan maximum load 1980-2009 ("с 2004 года без учета данных Туркм.ЭС")**, installed capacity 2009-2020 (no labels), and consumption and generation 2009-2020 (labelled bars, but the image is 485 px wide and the labels are too small to transcribe reliably). Nothing on peak or flows after 2009. Not transcribed.
- **Interstate flows are published only in CDC conference presentations** (CAREC Energy Sector Coordinating Committee, UNECE-ESCAP, Energy Charter). Found:
  - C1 Kh. Shamsiev (Director), "The Interconnected Power Grid of Central Asia: regional trade outlooks", CAREC ESCC, March 2018. Full export-by-import matrices (mln kWh) for 2005, 2010, 2013, 2014, **2015, 2016** (PDF p.6, image tables). https://www.carecprogram.org/uploads/04-The-Interconnected-Power-Grid-of-Central-Asia.pdf (file `04-The-Interconnected-Power-Grid-of-Central-Asia.pdf`).
  - C2 Kh. Shamsiev, "Современное состояние и перспективы развития Объединенной энергосистемы Центральной Азии", Tashkent, April 2019. Matrices for **2017 and 2018** (PDF p.17); CAPS + South Kazakhstan installed capacity 1 Jan 2019 21,656.1 MW, generation 2018 89.3 billion kWh, consumption 2018 99.5 billion kWh (pp.11, 14, 15). https://www.carecprogram.org/uploads/CAPS-Modern-condition-and-outlook-ru.pdf (Russian; English version "4.-Dispatch-Center_Mr-Shamsiev.pdf" on the same site).
  - C3 A. Mirzaev (CDC), "Современное состояние Объединенной энергосистемы Центральной Азии", CAREC, Tbilisi, November 2023. Selected flows **2021-2022** (PDF p.6) and consumption by country 2016-2022 (p.7). https://energy.carecprogram.org/wp-content/uploads/2023/11/22-Современное-состояние-Объединенной-энергосистемы-Центральной-Азии.pdf (English: "Current-state-of-the-Central-Asian-Unified-Energy-System.pdf").
  - C4 CDC, "Сотрудничество энергосистем в рамках Объединенной энергосистемы Центральной Азии", CAREC ESCC, Tashkent, April 2024. Selected flows **2021-2023** (PDF p.6). https://www.carecprogram.org/uploads/CDC-presentation-Dr-Shamshiev-ESCC-2024-RUS.pdf (English version saved too).
  - C5 A. Mirzaev (chief dispatcher), "Трансграничная торговля электрической энергией в Центральной Азии и вопросы интеграции ВИЭ в регионе", UNECE-ESCAP Regional Stakeholder Consultations on Financing Energy Connectivity in Central Asia, Astana, 28 May 2025. Selected flows **2021-2024** (PDF p.4). https://www.unescap.org/sites/default/d8files/event-documents/Abdurashid%20Mirzaev%20CDC%20Energia_0.pdf; listed on https://www.unescap.org/events/2025/regional-stakeholder-consultations-financing-energy-connectivity-central-asia (file saved).
  - Not used: Energy Charter decks of 2013 and 2015 (Issyk-Kul; 2015 gives only June and July 2015 KAZ-UZB-KGZ transit volumes); UNESCAP Bangkok August 2024 and Dushanbe November 2025 decks (no flow figures).

## 2. Definitions and coverage

- Matrices C1-C2: rows = exporting system, columns = importing system, mln kWh, calendar year, flows dispatched or recorded by CDC. Columns include Afghanistan, but only Uzbekistan's supply to Afghanistan appears; Turkmenistan's and Tajikistan's supplies to Afghanistan, and Turkmenistan's to Iran, are outside CAPS and are absent. **The Turkmenistan row shows 0.0 in 2015-2017; this means "no flow into CAPS", not "no exports".** Turkmen to Uzbek flows start in 2018 (356).
- Tables C3-C5: selected exporter-importer pairs only, not a full matrix (for example no Kyrgyzstan to Kazakhstan line). C3-C5 add Tajikistan to Afghanistan.
- "-" in C5 (Kazakhstan to Uzbekistan 2022-2024) is kept as an empty `gwh` with the note "Printed '-'".
- Flows to Kyrgyzstan from Turkmenistan transit the Uzbek grid; CDC says a transit contract is signed between the Uzbek and Kyrgyz systems.

## 3. CAPS_flows.csv content

| Year | Source | Pairs |
|---|---|---|
| 2015, 2016 | C1 | full matrix: 7 non-zero flows each |
| 2017, 2018 | C2 | full matrix: 7 and 11 non-zero flows |
| 2019, 2020 | none found | . |
| 2021-2024 | C5 (latest edition) | 10 pairs |
| 2025 | none found | . |

Editions disagree twice:
- Turkmenistan to Uzbekistan 2021: C5 prints **209,9**, C3 and C4 print **4209,9**. C5 dropped a digit; the CSV uses 4,209.9 and says so.
- Tajikistan to Afghanistan 2023: C4 1,534.5, C5 1,624.7. The CSV uses the later C5 value and notes C4.

## 4. Peak (CAPS_peak.csv)

No CAPS maximum load for 2015-2025 was found in any CDC page or deck. The only CDC peak series is the udc.uz chart for 1980-2009 (CAPS and South Kazakhstan, without Turkmenistan from 2004), a line chart without data labels. CAPS_peak.csv is header only.

## 5. Cross-check with country data (for the country files)

Country figures: UN Comtrade (explorer trade JSONs, `data-source/raw/COMTRADE/`), NSIA (Afghanistan, fiscal year ending about 21 December), Tavanir.

| Flow | Year | CDC | Importer record | Exporter record |
|---|---|---|---|---|
| Uzbekistan to Afghanistan | 2015 | 1,288.5 | NSIA FY1394 1,354.1 | . |
| Uzbekistan to Afghanistan | 2016 | 1,497.8 | NSIA FY1395 1,654.1 | . |
| Uzbekistan to Afghanistan | 2017 | 1,850.8 | NSIA FY1396 2,009.11 | Comtrade UZB 1,798.8 |
| Uzbekistan to Afghanistan | 2018 | 2,591.7 | NSIA FY1397 2,592.43 | Comtrade UZB 2,591.8 |
| Uzbekistan to Afghanistan | 2021 | 2,151.3 | . | Comtrade UZB 1,472.8 |
| Uzbekistan to Afghanistan | 2022 | 1,425.6 | . | Comtrade UZB 1,649.4 |
| Uzbekistan to Afghanistan | 2023 | 1,823.5 | . | Comtrade UZB 1,664.5 |
| Tajikistan to Uzbekistan | 2018 | 1,480.9 | Comtrade UZB 1,480.9 | . |
| Tajikistan to Uzbekistan | 2021 | 1,146.8 | Comtrade UZB 328.4 | . |
| Tajikistan to Uzbekistan | 2022 | 839.4 | Comtrade UZB 823.2 | . |
| Tajikistan to Uzbekistan | 2023 | 907.5 | Comtrade UZB 884.4 | . |
| Kyrgyzstan to Uzbekistan | 2017 | 1,218.0 | Comtrade UZB 1,143.0 | Comtrade KGZ 1,212.5 |
| Kyrgyzstan to Uzbekistan | 2018 | 754.9 | Comtrade UZB 752.2 | Comtrade KGZ 752.2 |
| Kazakhstan to Kyrgyzstan | 2015 | 602.8 | Comtrade KGZ 582.7 | . |
| Kyrgyzstan to Kazakhstan | 2015 | 337.5 | . | Comtrade KGZ 183.8 |
| Kyrgyzstan to Kazakhstan | 2016 | 210.6 | . | Comtrade KGZ 588.3 |
| Kazakhstan to Uzbekistan | 2021 | 637.7 | Comtrade UZB 234.8 | . |
| Uzbekistan to Kyrgyzstan | 2022 | 1,300.0 | . | Comtrade UZB 1,300.0 |
| Turkmenistan to Uzbekistan | 2021 | 4,209.9 | Comtrade UZB 1,399.6 | . |
| Turkmenistan to Uzbekistan | 2022 | 4,529.4 | Comtrade UZB 3,903.6 | . |
| Turkmenistan to Uzbekistan | 2023 | 4,014.6 | Comtrade UZB 4,062.4 | . |
| Turkmenistan to Uzbekistan | 2024 | 3,087.8 | Comtrade UZB 3,029.0 | . |
| Turkmenistan to Kyrgyzstan | 2021 | 498.2 | Comtrade KGZ 498.2 | . |
| Turkmenistan to Kyrgyzstan | 2022 | 813.5 | Comtrade KGZ 264.1 | . |

Reading: CDC and customs agree closely in about half the cases (2018 flows, Turkmenistan to Uzbekistan 2023-2024, Uzbekistan to Kyrgyzstan 2022) and differ by 20-70% in others, with no consistent direction. CDC figures are dispatch records of physical or contracted flows at the system level; customs figures are commercial declarations. Neither should overwrite the other without a note.

## 6. Open points

- 2019, 2020 and 2025 flows: no CDC publication found. A CAREC ESCC deck of 2020-2022 (meetings were virtual during the pandemic) may exist but was not found on carecprogram.org.
- CAPS peak 2015-2025: not published.
- The 2009-2020 consumption and generation chart on udc.uz could be read from a higher-resolution original if CDC provides one; C2's 2018 text values (generation 89.3, consumption 99.5 billion kWh) agree with the chart labels as far as they can be read.
