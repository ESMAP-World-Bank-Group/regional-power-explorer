<!-- Source inventory written during the data review pilot (16 December 2026) by a research
     agent; figures used in the explorer were checked again before publication (see
     ../PILOT_TUR_IND.md). "<working folder>" was a temporary folder, not kept. -->

# Türkiye (TUR): official sources for the RPE data review (pilot)

Access date for every URL and value below: 2026-12-16 (unless noted).
All TEİAŞ values were read directly from the downloaded XLS/XLSX files (Python `-I`, xlrd/openpyxl). Row numbers are Excel row numbers.

## (a) Summary

- **The TEİAŞ 2025 annual edition is published.** The page is "TÜRKİYE ELEKTRİK ÜRETİM-İLETİM İSTATİSTİKLERİ", https://www.teias.gov.tr/turkiye-elektrik-uretim-iletim-istatistikleri. It has a section "TÜRKİYE ELEKTRİK ÜRETİM-İLETİM 2025 YILI İSTATİSTİKLERİ" (page `updated_at` 2026-10-09; file metadata saved 23-28 Sep 2026). The 2025 files keep the same numbering as the 2024 edition (9, 26, 48, 63, 64, 88, 92...), so the app's pipeline can be pointed at them directly.
- **The app's current source URL (`https://www.teias.gov.tr/istatistikler/istatistik-yayinlari`) is dead.** It is a Next.js fallback route with no content (`isFallback: true`, `page: null`). Use the URL above instead.
- **2019-2024 values in the app match the 2025 edition exactly.** This covers generation (file 63), capacity (file 9), peak (file 26) and trade (files 88/92). There is no revision, with one exception below.
- **Error in TEİAŞ file 26 (gross demand column).** For 2020 and 2025, file 26 repeats gross *generation* instead of gross demand. File 48, file 60 and the 2025 monthly report give the correct values: 306,108.97 GWh (2020) and 364,830.007 GWh (2025). The app shows 306,703 for 2020. The difference is 0.19%, below the 1% threshold, but it is a definitional error and should be fixed.
- **Wind and geothermal are available separately.** File 64 (renewable share, 2000-2025) splits them, and so do file 74 and the 2025 monthly report for 2025 months. Their sums match file 63's combined column to within 0.03 GWh.
- **Peak 2025.** Instantaneous peak was 60,405.61 MW on 28.07.2025 at 15:00 (TEİAŞ file 33, and file 26).
- **Iran is a TEİAŞ trade partner, but only under specific labels:**
  - "İran" for imports in 1996-2000 (file 90).
  - "Türkmenistan-(İran)" for imports 2001-2017 and 2022 (files 91/92). File 48 labels the same column "İRAN (TÜRKMENİSTAN)" / "IRAN".
  - The repo CSV already carries these rows (`Iran` 1996-2000, `Turkmenistan-(Iran)` 2001-2022). If the app does not show Iran, the cause is in the display or pipeline, not in the source.
- **ENTSO-E MHLV does not include Türkiye.** There is no `TR` code in the 2019, 2020, 2024, 2025 or 2026 files.
- **EPİAŞ real-time consumption cannot be downloaded anonymously.** The data endpoint returns HTTP 401. EPİAŞ requires a username and password since 26 Aug 2024.
- **Eurostat nrg_pc_204 / nrg_pc_205 include Türkiye (geo=TR)** up to 2026-S1. The app's tariffs differ by more than 1% from Eurostat (see Q7):
  - Residential is about +12% versus Eurostat.
  - Industrial is about -41% to -50% versus Eurostat.

## (b) Tables per question

### Q1. TEİAŞ 2025 edition: tables and 2025 values

Source for all rows: TEİAŞ, "Türkiye Elektrik Üretim-İletim İstatistikleri", 2025 edition. Page: https://www.teias.gov.tr/turkiye-elektrik-uretim-iletim-istatistikleri. Download URL pattern: `https://webim.teias.gov.tr/file/<slug>?download` (the full list is in section (c)).

**Gross generation by primary source, 2025** (file 63, "63-Tür. Brüt El. En. Ür. Birincil Enerji Kaynaklarına Göre Yıllar İtibariyle Gelişimi (2000-2025).xls", sheet "63", row 39; GWh, gross, all producers):

| App category | TEİAŞ columns | 2025 value (GWh) |
|---|---|---|
| Coal | Taşkömürü+Asfaltit 5,800.341 + İthal kömür 76,632.756 + Linyit 39,572.217 (col "TOPLAM") | 122,005.314 |
| Gas | Doğal gaz | 81,910.346 |
| Hydro | Hidrolik | 57,440.862 |
| Wind+Geothermal | "JEOTERMAL+RÜZGAR" | 51,048.205 |
| Solar | Güneş | 43,520.439 |
| Other | Sıvı yakıtlar toplam 412.936 + Yenilenebilir+atık+atık ısı 10,582.219 | 10,995.155 |
| Total | GENEL TOPLAM | 366,920.321 |

Check against the app for 2019-2024: identical, including Other (for example 2019 = 336.003 + 4,624.175 = 4,960.2).

**Installed capacity end-2025** (file 9, "9-Türkiye Kurulu Gücünün Birincil Enerji Kaynaklarına Göre Yıllar İtibariyle Gelişimi (2006-2025).xls", sheet "9", row 35; MW). The mapping is the same as the app's, which reproduces the app's 2019-2024 values exactly.

| App category | TEİAŞ columns | 2025 (MW) |
|---|---|---|
| Coal | Taşkömürü(*) 11,114.8 + Linyit 10,101.516 | 21,216.316 |
| Gas | Doğal gaz 20,026.826 + Sıvı+D.gaz 4,065.911 | 24,092.737 |
| Other thermal | Sıvı yakıtlar 118.556 + Yenilenebilir+atık 2,405.231 + Katı+sıvı 694.859 | 3,218.646 |
| Hydro | Hidrolik | 32,298.662 |
| Geothermal | Jeotermal | 1,757.788 |
| Wind | Rüzgar | 14,792.102 |
| Solar | Güneş | 25,926.740 |
| Total | Genel toplam | 123,302.991 |

(*) The hard coal column includes imported coal and asphaltite (footnote, row 36).

**Gross demand and peak, 2025.** File 26 is "26-Yıllar İtibariyle Türkiye Kurulu Güç, Puant, Üretim Kapasitesi Gelişimi (1980-2025).xls", sheet "26", row 60.

| Item | Value | Unit | Table / row | Note |
|---|---|---|---|---|
| Instantaneous peak ("ANİ") | 60,405.61 | MW | file 26 r60 | interconnected system (footnote r64-65) |
| Hourly peak ("SAATLİK") | 59,503.67 | MW | file 26 r60 | |
| Gross demand as printed in file 26 | 366,920.321 | GWh | file 26 r60 | **wrong: equals gross generation** |
| Gross demand, correct | **364,830.007** | GWh | file 48 r26 col "BRÜT TALEP"; 2025 monthly report sheet "Kaynaklara Göre" r38 | = 366,920.321 + 2,012.968 - 4,103.282 |
| Installed capacity | 123,302.991 | MW | file 26 r60 | = file 9 |

**App demand 2019-2024 versus TEİAŞ file 48** (gross demand, GWh):

| Year | App (file 26) | File 48 (gen + imp - exp) | Diff |
|---|---|---|---|
| 2019 | 303,320 | 303,320.36 | 0 |
| 2020 | 306,703 | **306,108.97** | +0.19% (file 26 repeats gross generation 306,703.1) |
| 2021 | 332,871 | 332,871.181 | 0 |
| 2022 | 331,105 | 331,105.194 | 0 |
| 2023 | 335,168 | 335,167.534 | 0 |
| 2024 | 353,580 | 353,579.848 | 0 |

The 2024-edition file 26 in the repo (`data-source/raw/TUR/teias_26_demand.xls`) has the same 2020 error.

**Fallbacks not needed.** TEİAŞ stopped posting monthly installed-capacity PDFs after "Aralık 2022 Kurulu Güç Raporu" (gallery `santral-kurulu-guc-raporlari`, page https://www.teias.gov.tr/kurulu-guc-raporlari), so no December 2025 TEİAŞ capacity report exists. EPDK sector reports were not consulted because the TEİAŞ annual 2025 edition exists.

### Q2. Generation with wind and geothermal separate, 2015-2025

Source: TEİAŞ 2025 edition, file 64, "64-Tür'nin Yenilenebilir Kay. El. En. Ür. Toplam Üretim İçindeki Payının Yıllar İti. Gelişimi (2000-2025).xlsx". Sheet "YENİLENEBİLİR ÜRETİM 64", rows 21-31, columns "JEOTERMAL / GEOTERMAL" and "RÜZGAR / WIND". Unit GWh, gross generation. URL: https://webim.teias.gov.tr/file/1ba44795-18a3-450b-97db-3bf2f6df3e55?download

| Year | Geothermal | Wind | Sum | File 63 "Jeotermal+Rüzgar" |
|---|---|---|---|---|
| 2015 | 3,424.500 | 11,652.500 | 15,077.000 | 15,076.975 |
| 2016 | 4,818.524 | 15,517.087 | 20,335.611 | 20,335.611 |
| 2017 | 6,127.482 | 17,903.815 | 24,031.297 | 24,031.297 |
| 2018 | 7,430.976 | 19,949.206 | 27,380.182 | 27,380.182 |
| 2019 | 8,951.740 | 21,730.713 | 30,682.453 | 30,682.453 |
| 2020 | 10,027.697 | 24,828.222 | 34,855.919 | 34,855.919 |
| 2021 | 10,793.228 | 31,436.750 | 42,229.978 | 42,229.977 |
| 2022 | 11,118.795 | 34,945.449 | 46,064.244 | 46,064.244 |
| 2023 | 11,102.076 | 34,109.049 | 45,211.125 | 45,211.125 |
| 2024 | 11,139.947 | 36,826.356 | 47,966.303 | 47,966.303 |
| 2025 | 11,282.901 | 39,765.304 | 51,048.205 | 51,048.205 |

File 64 also splits hydro into dam ("Barajlı") and run-of-river/natural lake ("D.Göl ve Akarsu"). For 2025 only, the same split is in:
- file 74, "74-Türkiye Brüt Elektrik Enerjisi Üretiminin Birincil Enerji Kaynaklarına göre Aylık Dağılımı (2025).xls" (sheet "75", total row 35);
- "2025 Yılı Elektrik Üretim-Tüketim Raporu.xlsx" (sheet "Kaynaklara Göre", rows 26 and 28).

### Q3. Peak demand 2025 (TEİAŞ itself)

Source: file 33, "33-Yıllar İtibariyle Türkiye Ani ve Saatlik Puantlarına Üretici Kuruluşların Katkıları (2017-2025).xlsx", sheet "33". URL: https://webim.teias.gov.tr/file/64fb3acb-b4d5-4879-aba2-9a2333e35085?download

| Item | Value | Unit | Date and time | Row |
|---|---|---|---|---|
| Instantaneous peak ("Ani puant") | 60,405.61 | MW | 28.07.2025, 15:00 | r17 (value), r19 (time) |
| Hourly peak ("Saatlik puant") | 59,503.67 | MW | 28.07.2025, 15:00 | r18, r20 |
| Of which imports at instantaneous peak | 219.45 | MW | | r13 |
| Of which exports at instantaneous peak | 413.22 | MW | | r15 |
| Max daily consumption 2025 | 1,244,423.07 | MWh | 29.07.2025 (Excel serial 45867) | file 27, sheet "27", r57 |

App 2019-2024 instantaneous peaks are identical to file 26 and file 33:
- 2019: 45,324.4 MW
- 2020: 49,851.9 MW
- 2021: 56,304.19 MW
- 2022: 52,286.26 MW
- 2023: 55,149.97 MW
- 2024: 58,709.76 MW

TEİAŞ defines the peaks in "TANIMLAR 2025.doc":
- "ANİ PUANT: Yıl içinde maksimum gücün anlık (kısa süreli) kaydedilen değeridir." (INSTANTANEOUS PEAK LOAD: "Peak load, recorded instantaneously (very short time) in a year.")
- "SAATLİK PUANT: ...bir saat süre ile kaydedilen değeridir."

### Q4. Definitions (quoted from TEİAŞ)

| Concept | TEİAŞ text | Where |
|---|---|---|
| Gross demand | "Brüt Talep=Elektrik Gereksinmesi=Görünen Tüketim=Brüt Üretim+İthalat-İhracat" / "Gross Demand=Electricity Requirement=Apparent Consumption=Gross Generation+Import-Export" | file 26 footnote 2 (r66-67); file 48 footnote 1 (r27-28) |
| Gross generation | "ÜRETİLEN BRÜT ENERJİ: Jeneratör çıkışında ölçülen elektrik enerjisidir." / "GROSS GENERATION: The electricity measured at the generator terminals." | "TANIMLAR 2025.doc" (xi-tanimlar-2025) |
| Net generation | "NET ÜRETİM: Santral çıkışında ölçülen elektrik enerjisidir." | same |
| Peak values scope | "Puant değerleri enterkonnekte sisteme ait değerlerdir." / "Peak Load values belong to interconnected system." | file 26 footnote 1 (r64-65) |
| Coverage of generation | The Türkiye total in file 71 ("71-...(2019-2025).xls.xlsx", sheet "72") is EÜAŞ plus the group "OTOPRODÜKTÖRLER + ÜRETİM ŞRK. + İŞLETME HAKKI DEV. + LİSANSSIZ SANTRALLER + ADÜAŞ" (Autoproducers, Production companies, TOOR, Unlicensed). 2025: 44,334.924 + 322,585.417 = 366,920.341 GWh (file 63: 366,920.321). | file 71 rows 18, 25-37, 50 |

**Conclusion:**
- Gross demand is defined exactly as gross generation + imports - exports.
- Gross generation covers all plants, including autoproducers and unlicensed (mostly distributed solar) plants.
- File 60 marks 2025 as "Geçici / Temporary" (row 47).

### Q5. Cross-border trade 2025 by country, and Iran

Sources (TEİAŞ 2025 edition, GWh):
- File 48, "48-Türkiye Brüt Elektrik Enerjisi Üretim-İthalat-İhracat ve Talebinin Yıllar İtibariyle Gelişimi (2012-2025).xls.xlsx", sheet "48", row 26.
- File 92, "92-İthal Edilen Elektrik Enerjisinin Yıllar İtibariyle Aylık Dağılımı (2010-2025).xls", sheet "93", annual block rows 93-99.
- File 88, "88-İhraç Edilen Elektrik Enerjisinin Yıllar İtibariyle Aylık Dağılımı (2010-2025).xls", sheet "89", annual block rows 105-112.

| Partner | Imports 2025 | Exports 2025 |
|---|---|---|
| Bulgaria | 406.215 | 1,192.071 |
| Greece | 343.897 | 548.560 |
| Georgia | 1,262.813 | 40.902 |
| Syria | 0.043 | 987.116 |
| Iraq | n/a | 1,334.634 |
| Azerbaijan (Nakhchivan) | 0 | 0 |
| Turkmenistan-(Iran) | 0 | 0 |
| **Total** | **2,012.968** (file 48; the file 92 TOTAL row shows 2,012.925 because it omits Syria) | **4,103.282** |

App trade 2010-2024 versus the 2025 edition (files 88/92 annual blocks): all values match. There are no revisions.

How Iran appears in TEİAŞ tables:

| Period | TEİAŞ label | Flow | Values (GWh) | Table |
|---|---|---|---|---|
| 1996-2000 | "İran / Iran" | import | 54.6, 169.8, 202.2, 292.7, 289.7 | file 90, sheet "91", r85 |
| 2001-2022 | "Türkmenistan-(İran) / Turkmenistan-(Iran)" | import | for example 2013 2,405.034; 2017 160.849; 2018-2021 0; 2022 151.564; 2023-2025 0 | files 91 (sheet "92", r84) and 92 (sheet "93", r96) |
| 2012-2025 | file 48 column "İRAN (TÜRKMENİSTAN)" / English "IRAN" | import | same numbers as above | file 48 |
| 2010 | "Turkmenistan-(Iran)" | export | 0.038 | file 88 r109 |
| 2015 | "Turkmenistan-(Iran)" | export | 371.758 | file 88 r109; **file 48 puts the same 371.758 under Iraq** (see doubts) |

File 92 also carries this note: "The electricity import from Georgia and Azerbaijan is realized for the collection of the price of the electricity exported to these countries as electricity at the ratios as mutually agreed". In other words, Georgia and Azerbaijan imports are payment in kind for exports.

### Q6. Hourly load for a full year (2025)

| Source | Türkiye included? | Detail |
|---|---|---|
| ENTSO-E MHLV, https://www.entsoe.eu/publications/data/power-stats/2025/monthly_hourly_load_values_2025.csv (and .xlsx) | **No** | 2025 file: 37 country codes (AL ... XK incl. GE, MD), no `TR`. Also no `TR` in the 2019, 2020, 2024 and 2026 (Q1-Q3) files. Columns are `MeasureItem, DateUTC, DateShort, TimeFrom, TimeTo, CountryCode, Cov_ratio, Value, Value_ScaleTo100, CreateDate, UpdateDate`. The 2025 CSV is tab-separated; 2019-2024 are comma-separated. |
| EPİAŞ Şeffaflık "Gerçek Zamanlı Tüketim" | **Not without login** | An anonymous POST to `https://seffaflik.epias.com.tr/electricity-service/v1/consumption/data/realtime-consumption` returned HTTP 401, errorCode AUTH002, "Kimlik doğrulama(authentication) bilgisi bulunamadı." (tested 2026-12-16, no token used). EPİAŞ announcement of 26.08.2024, https://www.epias.com.tr/en/announcements/go-live-of-transparency-platform-user-login-system: "access to Transparency Platform data and web services will be possible using a username and password." Registration is free (kayit.epias.com.tr). The JS web UI itself was not tested in a browser. |
| TEİAŞ YTBS, https://ytbsbilgi.teias.gov.tr/ytbsbilgi/frm_istatistikler.jsf | unclear | Date picker per day (years 2017-2026), with the note that data are provisional. No full-year hourly download was found. |

### Q7. End-user prices (Eurostat) and the EPDK alternative

Dataset codes: Eurostat `nrg_pc_204` (households, band DC "KWH2500-4999") and `nrg_pc_205` (non-households, band ID "MWH2000-19999"). Parameters: geo=TR ("Türkiye"), currency EUR, unit KWH. Data last updated 2026-10-19 (both). Queried via the API, for example https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/nrg_pc_204?format=JSON&lang=EN&geo=TR&nrg_cons=KWH2500-4999&currency=EUR&unit=KWH&sinceTimePeriod=2023-S1 (accessed 2026-12-16). Unit: EUR/kWh.

| Semester | HH I_TAX | HH X_VAT | Non-HH I_TAX | Non-HH X_VAT |
|---|---|---|---|---|
| 2023-S1 | 0.0842 | 0.0779 | 0.1506 | 0.1277 |
| 2023-S2 | 0.0562 | 0.0512 | 0.1107 | 0.0923 |
| 2024-S1 | 0.0488 | 0.0444 | 0.1004 | 0.0837 |
| 2024-S2 | 0.0620 | 0.0563 | 0.1073 | 0.0897 |
| 2025-S1 | 0.0617 | 0.0561 | 0.1005 | 0.0839 |
| 2025-S2 | 0.0636 | 0.0578 | 0.0977 | 0.0815 |
| 2026-S1 | 0.0657 | 0.0598 | 0.0748 | 0.0623 |

(X_TAX values are also in the downloaded JSON.)

Comparison with the app's tariffs (2023, USD/kWh). These are derived figures: a simple mean of the two semesters, converted at the ECB annual reference rate (2023: 1.081269 USD/EUR; 2025: 1.129983; series EXR.A.USD.EUR.SP00.A, https://data-api.ecb.europa.eu/service/data/EXR/A.USD.EUR.SP00.A).

| App value | Eurostat-derived | Difference |
|---|---|---|
| Residential 0.085 | HH I_TAX 2023 mean 0.0702 EUR = 0.0759 USD | app +12% |
| Industrial 0.070 | Non-HH band ID X_VAT 2023 mean 0.1100 EUR = 0.1189 USD; I_TAX 0.1307 EUR = 0.1413 USD | app -41% (X_VAT) / -50% (I_TAX) |
| (2025, not in app) | HH I_TAX 0.0708 USD; Non-HH X_VAT 0.0934 USD; Non-HH I_TAX 0.1120 USD | n/a |

National alternative: EPDK "Elektrik Faturalarına Esas Tarife Tabloları", https://www.epdk.gov.tr/Detay/Icerik/3-1327/elektrik-faturalarina-esas-tarife-tablolari. The table is loaded by script and did not render in the fetch, so its file list was not read. A related EPDK page is https://www.epdk.gov.tr/Detay/Icerik/3-0-1-3/elektriktarifeler (ceiling-price and index bulletins). EPDK tariffs are in TRY/kWh by subscriber group and need an exchange-rate conversion.

## (c) Direct download URLs that worked (2026-12-16) and local copies

Local folder: `<working folder>\tur_dl\`

TEİAŞ 2025 edition. The file list comes from `https://www.teias.gov.tr/api/gallery?locale=tr-TR&slug=<gallery>`, with these galleries:
- `i-kurulu-guc-2025`
- `ii-turkiye-kurulu-gucunun-kullanim-degerleri-2025`
- `iii-elektrik-enerjisi-uretimi-tuketimi-kayiplar-2025`
- `v-ithalat-ihracat-2025`
- `xi-tanimlar-2025`

Saved listings: `tur_dl\gal2025\*.json`.

| File | URL | Local copy (in `tur_dl\teias2025\`) |
|---|---|---|
| 9 Capacity by source 2006-2025 | https://webim.teias.gov.tr/file/a54df758-ab25-4c41-87c1-5359c986d77d?download | 09_capacity_2006-2025.xls |
| 26 Capacity, peak, gross demand 1980-2025 | https://webim.teias.gov.tr/file/04975c61-4cba-4fb2-87fa-dc5c2133a8dd?download | 26_peak_demand_1980-2025.xls |
| 27 Max/min daily consumption 1980-2025 | https://webim.teias.gov.tr/file/08a0b371-401b-4359-914d-4489e966cd81?download | 27_maxmin_daily_1980-2025.xls |
| 33 Peak contributions and times 2017-2025 | https://webim.teias.gov.tr/file/64fb3acb-b4d5-4879-aba2-9a2333e35085?download | 33_peak_contrib_2017-2025.xlsx |
| 37 Monthly peaks 2007-2025 | https://webim.teias.gov.tr/file/f6fd5559-928b-4370-b532-7def07ad9015?download | 37_monthly_peaks_2007-2025.xls |
| 47 Gen-imp-exp-demand 1996-2011 | https://webim.teias.gov.tr/file/25bd6851-7dde-43b9-b783-33a5adde6acd?download | 47_gen_imp_exp_demand_1996-2011.xls |
| 48 Gen-imp-exp-demand by country 2012-2025 | https://webim.teias.gov.tr/file/3ecae1f1-1713-417d-97f7-83755a327b9f?download | 48_gen_imp_exp_demand_2012-2025.xlsx |
| 52 Monthly gen-imp-exp-demand 2014-2025 | https://webim.teias.gov.tr/file/99610b23-1a83-45ee-ae56-ef567191560d?download | 52_monthly_gen_imp_exp_2014-2025.xls |
| 60 Generation, consumption, losses 1993-2025 | https://webim.teias.gov.tr/file/7007bd85-40fe-412d-8f75-8ae297af2efa?download | 60_gen_cons_losses_1993-2025.xls |
| 63 Gross generation by source 2000-2025 | https://webim.teias.gov.tr/file/c7c504e8-7656-42b0-8034-4ae46992127d?download | 63_gen_by_source_2000-2025.xls |
| 64 Renewable generation (geo/wind split) 2000-2025 | https://webim.teias.gov.tr/file/1ba44795-18a3-450b-97db-3bf2f6df3e55?download | 64_renewable_share_2000-2025.xlsx |
| 71 Generation by producer and source 2019-2025 | https://webim.teias.gov.tr/file/af1a1e8f-6250-46c8-b09a-ad74a45e5732?download | 71_gen_by_producer_source_2019-2025.xlsx |
| 74 Monthly generation by source 2025 | https://webim.teias.gov.tr/file/9c2686ce-b8be-4c4a-81bc-c9df3320400f?download | 74_gen_by_source_monthly_2025.xls |
| 75 Generation by source and producer 2025 | https://webim.teias.gov.tr/file/08eba7a9-9f3a-468c-acf0-78afca161f3c?download | 75_gen_by_source_producer_2025.xls |
| 86 Exports monthly 1990-2000 | https://webim.teias.gov.tr/file/d3971175-91b2-45e5-a178-9cebea1ba705?download | 86_exports_monthly_1990-2000.xls |
| 87 Exports monthly 2001-2009 | https://webim.teias.gov.tr/file/77d839f7-4543-4913-b16f-4bd1d608a38a?download | 87_exports_monthly_2001-2009.xls |
| 88 Exports monthly 2010-2025 | https://webim.teias.gov.tr/file/7521ec3c-c1d5-4216-9fe2-bde67dca9af0?download | 88_exports_monthly_2010-2025.xls |
| 89 Imports monthly 1975-1989 | https://webim.teias.gov.tr/file/5a3ff3ce-29de-4721-a092-3066cb6e19c2?download | 89_imports_monthly_1975-1989.xls |
| 90 Imports monthly 1990-2000 | https://webim.teias.gov.tr/file/f3279189-420e-4c1d-9420-736bb635f994?download | 90_imports_monthly_1990-2000.xls |
| 91 Imports monthly 2001-2009 | https://webim.teias.gov.tr/file/6c6ba1ed-535b-45c3-bbe9-200f9882cf20?download | 91_imports_monthly_2001-2009.xls |
| 92 Imports monthly 2010-2025 | https://webim.teias.gov.tr/file/c7e57303-5f7f-42e9-978f-c9e4d8d05d49?download | 92_imports_monthly_2010-2025.xls |
| 2025 Grafikler III | https://webim.teias.gov.tr/file/7b89ff1f-cf7b-4cd1-a3b4-70f6c8b635e0?download | Grafikler_III_2025.xlsx |
| 2025 Grafikler V (trade charts) | https://webim.teias.gov.tr/file/b0c80e5c-72e4-475a-868f-63b090fc4886?download | Grafikler_V_2025.xlsx |
| TANIMLAR 2025 (definitions) | https://webim.teias.gov.tr/file/d995be1c-6bf7-41cf-a096-e02467708c90?download | TANIMLAR_2025.doc |
| 2025 Yılı Elektrik Üretim-Tüketim Raporu (monthly report, page https://www.teias.gov.tr/aylik-elektrik-uretim-tuketim-raporlari) | https://webim.teias.gov.tr/file/eba5c7d5-1e92-480f-a4a7-5d3209fb7381?download | 2025_Yili_Elektrik_Uretim-Tuketim_Raporu.xlsx |

Note: the sheet name inside a file is sometimes the file number plus one (file 74 holds sheet "75", file 88 sheet "89", file 92 sheet "93", file 71 sheet "72"). The file names on the TEİAŞ page are authoritative.

Other downloads:
- ENTSO-E MHLV, saved in `tur_dl\entsoe\`:
  - https://www.entsoe.eu/publications/data/power-stats/2025/monthly_hourly_load_values_2025.csv
  - the same pattern for 2019, 2020, 2024 and 2026
- Eurostat JSON, saved in `tur_dl\eurostat\` as `nrg_pc_204_TR.json` and `nrg_pc_205_TR.json`.
- ECB rates, saved as `tur_dl\eurostat\ecb_usd_eur_annual.csv`.

Reader scripts (outside the download folder):
- `pilot\dump_xls.py`
- `pilot\agg_trade.py`
- `pilot\compare_trade.py`
- `pilot\mhlv_check.py`
- `pilot\jsonstat.py`
- `pilot\doc_text.py`

## (d) Open doubts

1. **File 26 gross demand 2020 and 2025 equal gross generation.** This looks like a TEİAŞ transcription error. Files 48 and 60 and the 2025 monthly report agree on 306,108.97 GWh (2020) and 364,830.007 GWh (2025). Recommendation: take demand from file 48 (or compute gen + imp - exp), not from file 26.
2. **2015 export of 371.758 GWh: Iraq or "Turkmenistan-(Iran)"?**
   - File 88 (monthly and annual rows) puts it under Turkmenistan-(Iran), with zero for Iraq.
   - File 48 puts it under Iraq.
   - The repo CSV follows file 88.
   - In file 87 (2001-2009), the January Iraq values are placed in the "Turkmenistan-(Iran)" row, while the annual totals assign them to Iraq. This suggests a recurring row-label slip in the monthly export files, so Iraq is more likely. Not confirmed with TEİAŞ.
3. **2025 is provisional.** File 60 marks 2025 "Geçici / Temporary". Values may be revised in the 2026 edition.
4. **Iran in the app.** The repo CSV already contains `Iran` (import 1996-2000) and `Turkmenistan-(Iran)` (import 2001-2022, export 2010 and 2015). TEİAŞ does not report Iranian-origin and Turkmen-origin energy separately after 2000. Whether the app should label this partner "Iran" (physical border) or "Turkmenistan (via Iran)" (commercial origin) is an editorial choice. Physically, the flow crosses the Iran-Türkiye border.
5. **Hourly load.** No anonymous full-year source was found:
   - ENTSO-E Transparency Platform (which may carry TR load) was not checked.
   - The EPİAŞ web UI was not tested in a browser (only its data endpoint).
   - TEİAŞ YTBS only showed a per-day view.
6. **Eurostat vs app tariffs.** Two caveats on the comparison in Q7:
   - The semester mean is unweighted.
   - The app's "industrial" definition (band) is unknown. Band ID may not match what the app intends; a smaller band (for example IC) would give different values.
7. **EPDK tariff page.** The tariff table loads by script and its file list could not be read with the fetch tool. Open it in a browser.
