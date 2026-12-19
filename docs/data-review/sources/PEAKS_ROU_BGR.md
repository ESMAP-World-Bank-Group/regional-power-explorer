# Annual peak demand, Romania and Bulgaria, 2015-2025

Access date for every document below: 2026-12-19. All downloads are saved under
`data-source/raw/BGR/` and `data-source/raw/ROU/` with the original file names (one exception noted under Romania).
Text was extracted with PyMuPDF; "PDF p" is the 1-based page of the PDF file, "printed p" the page number printed on the page.

## Bulgaria (BGR)

### Definition
- Source: ESO EAD (Electroenergien Sistemen Operator), annual "Statistical pocketbook" (Статистическа книжка), called "Annual fact sheet" for 2019 and 2020.
- Measure: "absolute annual gross peak load" (абсолютен максимален годишен брутен товар). Gross load = gross generation of all plants (own use of plants included) plus imports minus exports in the hour. The pocketbook's gross consumption also covers transmission losses, consumption of pumps (pumped storage) and BESS charging, so these are inside the peak value.
- Resolution: hourly. The pocketbook shows an "hourly gross loads duration curve" and a "gross balance for the absolute annual peak load hour". It does not say in words whether a value is an hourly average or an on-the-hour reading; the values equal the ENTSO-E hourly series to the MW (see cross-check), which suggests hourly averages.
- Time: Bulgarian local time, EET (all peaks fall in winter, UTC+2). ESO labels the hour by its end: the 2025 EN edition writes "20 February 2025, 19:00-20:00 EET" where the BG edition writes "20 февруари 2025 г., 20:00 ч.". The CSV gives the start of the hour (label minus one hour).
- Same definition in all editions 2015-2025. The multi-year chart "Absolute annual gross peak loads" (PDF p6) repeats the earlier years without revision in every edition checked (2019, 2020, 2021, 2022, 2023, 2024, 2025).

### Values
| Year | MW | Hour label as printed | Start of hour (CSV) | Document, page |
|---|---|---|---|---|
| 2015 | 7,100 | 08 Jan 2015, 19:00 h | 2015-01-08 18:00 | Statistical pocketbook 2015 EN, PDF p10 (peak-hour balance), p13 (records table) |
| 2016 | 7,105 | 04 Jan 2016, 19:00 h | 2016-01-04 18:00 | Statistical pocketbook 2016 EN, PDF p10, p13 |
| 2017 | 7,690 | 10 Jan 2017, 19:00 h | 2017-01-10 18:00 | Statistical pocketbook 2017 EN, PDF p10, p13 |
| 2018 | 7,131 | 28 Feb 2018, 20:00 h | 2018-02-28 19:00 | Statistical pocketbook 2018 EN, PDF p10, p13 |
| 2019 | 7,111 | 08 Jan 2019, 19:00 h | 2019-01-08 18:00 | Annual fact sheet 2019 EN, PDF p10, p13 |
| 2020 | 6,566 | 21 Jan 2020, 19:00 h | 2020-01-21 18:00 | Annual fact sheet 2020 (full update) EN, PDF p10, p13 |
| 2021 | 6,805 | 19 Jan 2021, 10:00 h | 2021-01-19 09:00 | Statistical pocketbook 2021 EN, PDF p10, p13 |
| 2022 | 7,150 | 26 Jan 2022, 10:00 | 2022-01-26 09:00 | Statistical pocketbook 2022 EN, PDF p10, p13 |
| 2023 | 7,198 | 8 Feb 2023, 20:00 ч. | 2023-02-08 19:00 | Статистическа книжка 2023 (BG only), PDF p10, p13 |
| 2024 | 6,899 | 23 Jan 2024, 10:00 | 2024-01-23 09:00 | Statistical pocketbook 2024 EN, PDF p10, p13 |
| 2025 | 7,332 | 20 Feb 2025, 19:00-20:00 EET | 2025-02-20 19:00 | Statistical pocketbook 2025 EN, PDF p10, p13 |

Multi-year chart (PDF p6) of the 2025 EN edition: 2016 7,105; 2017 7,690; 2018 7,131; 2019 7,111; 2020 6,566; 2021 6,805; 2022 7,150; 2023 7,198; 2024 6,899; 2025 7,332. The 2024 edition adds 2015 = 7,100.

### Documents (ESO EAD, eso.bg)
Listing page: https://www.eso.bg/doc/?pbook (lists 2019-2025 only; the 2015-2018 editions are still served by ESO at the oids below).

| Year | File (saved as) | URL |
|---|---|---|
| 2015 | 2015-EN_Statistical pocketbook.pdf, 2015-BG_Statistical pocketbook.pdf | https://www.eso.bg/fileObj.php?oid=2775 (EN), oid=2773 (BG) |
| 2016 | 2016-EN_Statistical pocketbook.pdf, 2016-BG_Statistical pocketbook.pdf | https://www.eso.bg/fileObj.php?oid=2777 (EN), oid=2772 (BG) |
| 2017 | 2017-EN_Statistical pocketbook.pdf, 2017-BG_Statistical pocketbook.pdf | https://www.eso.bg/fileObj.php?oid=2774 (EN), oid=2771 (BG) |
| 2018 | 2018-EN_Statistical pocketbook.pdf, 2018-BG_Statistical pocketbook.pdf | https://www.eso.bg/fileObj.php?oid=2776 (EN), oid=2770 (BG) |
| 2019 | EN_annual_fact_sheet_2019 .pdf, BG_annual_fact_sheet_2019 .pdf | https://www.eso.bg/fileObj.php?oid=2680 (EN), oid=2679 (BG) |
| 2020 | LAST_LONG_EN_annual_fact_sheet_2020 -full update.pdf, LAST_LONG_BG_... | https://www.eso.bg/fileObj.php?oid=3179 (EN), oid=3178 (BG) |
| 2021 | 2021-EN_Statistical pocketbook.pdf, 2021-BG_... | https://www.eso.bg/fileObj.php?oid=3573 (EN), oid=3572 (BG) |
| 2022 | 2022-EN_Statistical pocketbook.pdf, 2022-BG_... | https://www.eso.bg/fileObj.php?oid=4529 (EN), oid=4528 (BG) |
| 2023 | 2023-BG_Statistical pocketbook.pdf (no EN edition found) | https://www.eso.bg/fileObj.php?oid=4990 |
| 2024 | 2024-EN_Statistical pocketbook.pdf, 2024-BG_... | https://www.eso.bg/fileObj.php?oid=5391 (EN), oid=5390 (BG) |
| 2025 | 2025-EN_Statistical pocketbook.pdf, 2025-BG_... | https://www.eso.bg/fileObj.php?oid=5907 (EN), oid=5908 (BG) |

The two 2019 file names end with a space before ".pdf"; that is the original name sent by ESO.

### Cross-check of dates with ENTSO-E MHLV (date check only, not a source)
MHLV hours converted from UTC to Europe/Sofia, hour start.
- 2016, 2017, 2019, 2020, 2022, 2023, 2024: the MHLV annual maximum equals the ESO value to the MW and sits exactly at the hour starting one hour before ESO's label. This confirms the hour-ending reading of ESO's labels.
- 2018: MHLV for BG is on a lower basis that year (max 6,469 MW) but its maximum is at the same hour, 2018-02-28 19:00-20:00.
- 2021: MHLV shows 6,805 MW twice, on 2021-01-19 09:00-10:00 (ESO's hour) and on 2021-01-18 18:00-19:00. ESO publishes 19 January; kept as published.
- 2015: no MHLV data for 2015 in the files at hand (they start on 2015-12-31 22:00 UTC), so 2015 is not cross-checked.

### ENTSO-E 2025 comparison (explorer file public/data/load/BGR.json, ENTSO-E Transparency actual total load)
- Highest hour in the file: 7,337 MW on 2025-02-20 19:00-20:00 local.
- ESO published peak: 7,332 MW, same day and same hour.
- Gap: ENTSO-E is 5 MW (0.07%) above ESO. Agreement is good.

### Open doubts (BGR)
- Hourly average versus instantaneous is not stated in words (see definition).
- Gross includes pumps and BESS charging; the share of pumping at the peak hour is not shown in the peak-hour balance.
- 2021 tie in MHLV (see above).

## Romania (ROU)

### Definition
- Source: Transelectrica (CNTEE Transelectrica SA, the TSO), annual report (Raport anual / Raportul Directoratului), table "Consum maxim" (EN editions: "Maximum load"), with the text "Consumul maxim orar net" ("net maximum hourly load").
- Measure: net internal consumption, hourly maximum, unit MWh/h (so an hourly average in MW). Definition given in the same reports (note to the energy balance table, for example Raport Anual 2025 PDF p62 footnote 1 and PDF p63 note to Tabel 12; same wording in 2016, 2017 EN, 2019, 2021): values exclude the own use (servicii proprii) of power plants; net consumption includes transmission and distribution losses and the consumption of pumped-storage pumps; the 2025 report adds storage charging ("precum şi stocare consum"). Generation of prosumers behind the meter is not measured (2025 report: 3,454 MW of prosumer capacity on 1 Jan 2026), so measured demand is reduced by self-consumption, increasingly from 2023 on.
- Same definition in every edition 2016-2025; values for each year repeat unchanged in two or three consecutive reports.
- Date and hour: not published. The table gives only the month. `when_local` is therefore empty in the CSV; the month is in the source column.

### Values
| Year | MW (MWh/h) | Month | Primary document, table, page | Repeated in |
|---|---|---|---|---|
| 2015 | 8,488 | Jan | Raport anual 2016, Tabel 17, PDF p56 (printed p48) | Annual Report 2017 EN, Table 17, PDF p72 |
| 2016 | 8,752 | Dec | Raport anual 2016, Tabel 17, PDF p56 (printed p48) | 2017 EN Table 17; 2018 EN Table 16 |
| 2017 | 8,940 | Jan | Annual Report 2017 EN, Table 17 "Maximum load", PDF p72 (printed p49) | 2018 EN; 2019 |
| 2018 | 8,920 | Feb | Annual Report 2018 EN, Table 16 "Maximum load", PDF p58 (printed p55) | 2019; 2020 |
| 2019 | 8,812 | Jan | Raport anual 2019, Tabel 15, PDF p59 (printed p52) | 2020; 2021 |
| 2020 | 8,679 | Dec | Raport Anual 2020, Tabel 15, PDF p89 (printed p58) | 2021; 2022 |
| 2021 | 8,967 | Jan | Raport anual 2021, Tabel 15, PDF p60 (printed p54) | 2022; 2023 |
| 2022 | 8,658 | Jan | Raport anual 2022 (in the BVB annual reporting package), Tabel 15, PDF p60 (printed p55) | 2023; 2024 |
| 2023 | 8,123 | Dec | Raport Anual 2023, Tabel 15, PDF p66 (printed p59) | 2024; 2025 |
| 2024 | 8,262 | Jan | Raport Anual 2024, Tabel 15, PDF p67 (printed p61) | 2025 |
| 2025 | 8,370 | Feb | Raport Anual 2025, Tabel 15, PDF p65 (printed p59) | (latest) |

### Documents (Transelectrica)
| Year | File (saved as) | URL |
|---|---|---|
| 2016 | Raport anual 2016.pdf | https://www.transelectrica.ro/documents/10179/5121159/Raport+anual+2016.pdf/42b6b0a7-faeb-4ed5-a463-ce3cc51b7008 |
| 2017 | Raport anual 2017_ENG.pdf | https://transelectrica.ro/documents/10179/6806714/Raport+anual+2017_ENG.pdf/e4920b98-e29e-4ba7-9107-d99fbbc5ff70 |
| 2018 | Last_Annual_Report_ENG_compressed.pdf | https://transelectrica.ro/documents/10179/8439496/Last_Annual_Report_ENG_compressed.pdf/5fbe2e0a-ee1f-4e00-8a8b-8e31d822cce9 |
| 2019 | Raport anual_2019_RO.pdf | https://www.transelectrica.ro/documents/10179/10046041/Raport+anual_2019_RO.pdf/e0e2e94a-60f6-4d16-bb3b-0f0ca3ed38fb |
| 2020 | Raport Anual 2020.pdf | https://www.transelectrica.ro/documents/10179/11684857/Raport+Anual+2020.pdf/e3725341-5dcd-4ac5-bcc2-37eb817f17eb |
| 2021 | Raport anual 2021_RO.pdf | https://www.transelectrica.ro/documents/10179/13521744/Raport+anual+2021_RO.pdf/ea2f232a-3001-4f4a-bcf5-5f5720b2f66c |
| 2022 | TEL_20230427161503_Pachet-Raportare-an-2022-RO.pdf | https://bvb.ro/infocont/infocont23/TEL_20230427161503_Pachet-Raportare-an-2022-RO.pdf (Transelectrica filing on the Bucharest Stock Exchange) |
| 2023 | 03.Raport Anual 2023 Transelectrica.pdf | https://www.transelectrica.ro/documents/10179/16919692/03.Raport+Anual+2023+Transelectrica.pdf/03fd5879-d5b7-41b9-875f-6769ec1f8a43 |
| 2024 | Raport Anual 2024 Transelectrica_Modificare AGA_RO.pdf | https://www.transelectrica.ro/documents/10179/19114374/Raport+Anual+2024+Transelectrica_Modificare+AGA_RO.pdf/11ba6ab7-90df-4e43-ba57-c347d318c59c |
| 2025 | 2. Raport Anual 2025 Transelectrica_RO_clean.V3 final.pdf | https://www.transelectrica.ro/documents/10179/21722492/2.+Raport+Anual+2025+Transelectrica_RO_clean.V3+final.pdf/3fa66025-fba4-442d-88f3-0d55f1c6f3c4 |

Secondary documents (second definition, see below):
| Document | File (saved as) | URL |
|---|---|---|
| Planul de dezvoltare a RET 2020-2029 | Planul de dezvoltare a RET 2020_2029.pdf | https://www.transelectrica.ro/documents/10179/11109053/Planul+de+dezvoltare+a+RET+2020_2029.pdf/5524ca56-0166-4964-8bf9-b1d2cfadeea0 |
| Plan RET 2022-2031, annexes 1-9 | anexe 1-9 (RET 2022-2031).pdf (renamed: original name "anexe 1-9.pdf" clashes on Windows with the 2024-2033 annex file) | https://www.transelectrica.ro/documents/10179/14441468/anexe+1-9.pdf/edb72b76-bb17-4fce-b6f9-4ff59bd5fd6a |
| Plan RET 2024-2033, annexes 1-9 | Anexe 1-9.pdf | https://www.transelectrica.ro/documents/10179/18209732/Anexe+1-9.pdf/99eca375-728e-41ed-8ae9-cc2e82e54f00 |
| Winter study 2025-2026 (Memoriu) | Memoriu studiu iarna 2025-2026_site_public.pdf | https://www.transelectrica.ro/documents/10179/92180/Memoriu+studiu+iarna+2025-2026_site_public.pdf/920df4e8-c8ef-4f73-b274-81323efae0c9 |

### Second Transelectrica definition: gross maximum (not used in the CSV)
The grid development plans (Planul de dezvoltare a RET, every two years) state the gross maximum consumption ("consumul maxim brut") of the year before, with date and "interval":
| Year | Gross MW | Date | Interval as printed | Document, page |
|---|---|---|---|---|
| 2019 | 9,555 (MWh/h) | 2019-01-08 | "intervalul 18" | RET 2020-2029, section 5.2, PDF p38 |
| 2021 | 9,738 (MWh/h) | 2021-01-19 | "intervalul orar 10" | RET 2022-2031, Anexa 1, PDF p7 (printed p4) |
| 2023 | 8,710 (MW) | 2023-12-07 | "intervalul 11" | RET 2024-2033, Anexe 1-9, Anexa 1, PDF p5 (printed p4) |

The same paragraphs state differences to other years (2019 was 247 MW below 2018 and 376 MW below 2017; 2021 was 349 MW above 2020 and 183 MW above 2019; 2023 was 573 MW below 2022 and 1,028 MW below 2021). These cross-reference each other consistently (9,738 - 183 = 9,555; 8,710 + 1,028 = 9,738), but the other years are not published as values and are not used.
Why not used: only three years in range; the plans cite "valori instantanee stocate pe site-ul www.transelectrica.ro" next to these figures, so they may be instantaneous SCADA readings despite the MWh/h unit; the interval numbering (whether interval 18 is 17:00-18:00) is not stated. The 2015 and 2017 values are not available: the 2016-2025 plan gives 2014 (9,303 MWh/h, 03 Dec 2014, 18:00), and the main 2018-2027 plan was not found online (only a 2019 completion note without historical peaks).

Also not used: the winter study 2025-2026 (PDF p9) says the day with the highest hourly-average consumption of winter 2024-2025 was Wednesday 12 February 2025, 8,954 MW "la ora 10" (8,893 MW at hour 19). This is a winter (Oct-Mar) figure on a gross-type basis, not a calendar-year figure, and it does not fit the ENTSO-E profile of that day (8,189 MW at 09:00-10:00, 8,799 MW at 19:00-20:00).

### Cross-check with ENTSO-E MHLV (date check only, not a source)
MHLV hours converted from UTC to Europe/Bucharest, hour start.
| Year | Transelectrica net (month) | MHLV annual max | MHLV max hour (local start) | Same month |
|---|---|---|---|---|
| 2016 | 8,752 (Dec) | 8,752 | 2016-12-19 17:00 | yes, same MW |
| 2017 | 8,940 (Jan) | 8,940 | 2017-01-10 18:00 | yes, same MW |
| 2018 | 8,920 (Feb) | 8,920 | 2018-02-27 19:00 | yes, same MW |
| 2019 | 8,812 (Jan) | 9,443 | 2019-01-08 18:00 | yes |
| 2020 | 8,679 (Dec) | 9,320 | 2020-12-08 10:00 | yes |
| 2021 | 8,967 (Jan) | 9,614 | 2021-01-19 10:00 | yes |
| 2022 | 8,658 (Jan) | 9,211 | 2022-01-13 09:00 | yes |
| 2023 | 8,123 (Dec) | 8,623 | 2023-12-07 09:00 | yes |
| 2024 | 8,262 (Jan) | 8,760 | 2024-01-23 09:00 | yes |
| 2025 | 8,370 (Feb) | 8,882 | 2025-02-19 19:00 | yes |

For 2016-2018 the MHLV maximum equals Transelectrica's net value to the MW, so the MHLV hour is very likely the hour of the published peak. It is still not a Transelectrica publication, so these hours are not put in the CSV. From 2019 the Romanian load reported to ENTSO-E sits 500 to 650 MW above Transelectrica's net maximum, which looks like a change of basis toward gross (own use of plants included). MHLV has no 2015 data in the files at hand.
The MHLV maximum days for 2019, 2021 and 2023 are the same days as the gross maxima in the development plans (8 Jan 2019, 19 Jan 2021, 7 Dec 2023).

### ENTSO-E 2025 comparison (explorer file public/data/load/ROU.json, ENTSO-E Transparency actual total load)
- Highest hour in the file: 8,882 MW on 2025-02-19 19:00-20:00 local (next highest: 8,864 MW on 2025-02-20 19:00-20:00).
- Transelectrica published 2025 net peak: 8,370 MW in February (day not published).
- Gap: ENTSO-E is 512 MW (6.1%) above the published net peak. Same month. The gap is consistent with the 2019-2024 MHLV pattern above (about 500 to 650 MW), so it is a definition difference, not a bad hour.
- Consequence for the explorer: the 2025 ROU load profile peaks above the official net peak. If both are shown, label the peak as net of plants' own use.

### Open doubts (ROU)
- No day or hour is published for the net series. All `when_local` cells are empty.
- Prosumer self-consumption is not measured, so recent net peaks are below underlying demand by the prosumer output at the peak hour (not quantified by Transelectrica).
- The 2025 report adds storage charging to the definition; earlier reports mention only pumped-storage pumps. Grid batteries were small before 2024 (the 2024 report lists 121 MW of batteries commissioned in 2024), so the series should stay comparable.
- The 2022 report was taken from the Bucharest Stock Exchange filing (same annual report as on transelectrica.ro, in the annual reporting package); its 2020-2022 values match the 2021, 2023 and 2024 reports.

### Checked without result (ROU)
- ANRE Annual Report 2024 (EN, on ceer.eu) and ANRE national report 2023 (C23_Romania_EN, ceer.eu): no annual peak load. Not saved in raw (not relied on).
- Transelectrica preliminary results 2025 (BVB filing TEL_20260226163956): energy totals only, no peak.
- No site blocked automated access. One ESO request (oid=4252, unrelated) failed on connection; not needed.
