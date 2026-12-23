# Namibia: official electricity statistics 2014/15 to 2025

**Decisions in the explorer (22 December 2026), where they differ from the text below:**

- Generation: calendar years from the ECB's monthly profiles, 2021-2025, and NSA's 2020 total (shown as "Other"); NamPower's July-June years are not spliced in. Capacity stays Ember.
- Trade: NSA's totals, suppliers from the ECB. Peak: NamPower's, without Skorpion, by fiscal year (670 MW in 2024-25; the ECB's January 2025 monthly value of 758 MW is not used, and NamPower's printed date of 30 July 2025 falls outside the year, so no date is shown).
- Tariff: Windhoek prepaid with surcharge and levies, no VAT (USD 0.1397). No industry figure: time-of-use only.


All sources accessed 2026-12-22. Saved copies are under `data-source/raw/NAM/` in the repo. Outputs: `NAM_generation.csv`, `NAM_capacity.csv`, `NAM_balance.csv`, `NAM_trade.csv`, `NAM_peak.csv`, `NAM_tariffs.csv`, `NAM_fx_tax.md`.

## 1. Summary

| Block | Coverage | Source | Status |
|---|---|---|---|
| Generation by fuel, calendar | 2021-2025 by fuel; 2020 total only | ECB monthly Namibia Energy Profile (sums of 12 months; 2025 printed 12-month total); NSA for the 2020 total | Complete for grid supply. Rooftop (net-metering) and captive plants not included |
| Generation, fiscal year (July-June) | FY 2018/19 to 2024/25 by station; FY 2014/15 to 2017/18 total only | NamPower annual reports, Directors' Report; ECB Statistical Bulletin 2022 Table 22 | IPPs not split by technology (solar plus one 5 MW wind farm) |
| Capacity | NamPower plants FY 2018/19 to 2024/25; local total incl. IPPs FY 2014/15 to 2021/22; on-grid by fuel June 2024 and November 2025; net metering March 2025 | NamPower key statistics; ECB Table 23; ECB energy profiles; ECB annual report | Different scopes, stated in each row |
| Balance | calendar 2020-2025; FY 2014/15 to 2024/25 | NSA monthly electricity reports; NamPower; ECB balance table (FY 2020/21 to 2023/24) | Losses only in the ECB balance and as NamPower percentages |
| Trade by partner | imports by supplier: calendar 2021-2025, FY 2014/15 to 2024/25; exports: totals only, with a trading / cross-border split for FY 2020/21 to 2023/24 | ECB monthly profiles; NamPower; ECB bulletins; NSA totals | Partner = contract counterparty, not physical border. No export destinations by country in GWh |
| Peak | FY 2014/15 to 2024/25 | NamPower key statistics; ECB Table 23 | Excludes the Skorpion mine (both bases given to FY 2022/23). Calendar 2025 ECB figure suspect |
| Tariffs 2025 | full year, two periods | ECB-approved schedules for the City of Windhoek and NamPower; ECB bulk tariff statements | Complete. 0% change in 2024/25; new tariffs from 1 July 2025 (NamPower) and 1 August 2025 (Windhoek) |
| FX and taxes | 2025 | Bank of Namibia Quarterly Bulletin March 2026; VAT Act; Gazette notices | See `NAM_fx_tax.md`. NEF levy notice for the current rate not found |

**Main findings.**

- **Ember files NamPower's financial years as calendar years.** For 2015-2023, Ember's hydro, coal and oil match NamPower's figures for the financial year ending in June of the same year, to within 6 GWh (for example Ember 2022 hydro 780 GWh against Ruacana 781 GWh in July 2021 to June 2022). The calendar figures are quite different, because Ruacana's output swings with the rainy season: calendar 2023 hydro was 1,749.5 GWh against Ember's 1,320.
- **Ember 2024 is wrong for hydro and solar.** Ember shows 1,000 GWh of hydro. Ruacana produced 1,964.8 GWh in calendar 2024 and 2,067 GWh in FY 2023/24. Ember shows 918 GWh of solar (580 before the 22 December refresh). Grid solar was 400.4 GWh in 2024; adding net-metering rooftop systems (229 GWh in FY 2023/24, ECB) and other self-generation (28 GWh) gives about 657 GWh, a rough check that mixes calendar and financial years.
- **Ember solar includes something beyond the grid in every year.** Ember's solar and wind exceed the grid IPP and NamPower solar and wind by 80-140 GWh a year in 2019-2023. The ECB's net-metering figures (83-99 GWh a year in FY 2020/21 to 2022/23) would explain most of this, but Ember does not say so.
- **Trade is missing from the explorer and is large.** Namibia imported 2,205-3,148 GWh a year in 2021-2025 (ECB, calendar), 47-79% of its grid supply. The suppliers are Eskom (South Africa), ZESCO (Zambia), ZPC (Zimbabwe) and the SAPP markets. Exports were 114-621 GWh a year (NSA, calendar), mostly SAPP market sales.
- **Comtrade mirror data are unreliable for Namibia.** Zambia's customs record almost no exports to Namibia (0-26 GWh in 2021-2023) while NamPower bought 920-1,353 GWh a year from ZESCO. South Africa's customs exceed NamPower's Eskom purchases by 29-45% in 2021-2023 (0-38% once the direct Eskom supply to Orange River customers is added).
- **2025 is available.** Local grid generation was 2,615 GWh (hydro 2,143), imports 2,291 GWh (ECB), and the 12-month peak printed by the ECB (758 MW) is suspect.

## 2. Definitions and scope

**Fiscal years.** NamPower's financial year runs from 1 July to 30 June. The ECB's statistical bulletins label NamPower data with the year in which the financial year ends: "2024" in the 2024 bulletin is July 2023 to June 2024. I checked this on the overlapping items: ECB "2019" imports (3,160 against 3,162) and exports (119) match NamPower's FY 2018/19 figures, and ECB "2024" imports (2,140) and exports (546 against 540) match FY 2023/24. In the CSVs the year is the calendar year in which the financial year starts (FY 2023/24 is year 2023). The ECB itself works on April-March for its own accounts (its annual report). No fiscal-year figure was relabelled as a calendar year.

**Calendar years.** Two monthly sources give calendar years.

- The ECB "Namibia Monthly Energy Profile" (compiled from NamPower data) gives monthly GWh by NamPower fuel, IPP fuel and import supplier, from June 2020. Every month of 2021-2025 is present. 2025 is printed as a 12-month total in the December 2025 profile; 2021-2024 are sums of the 12 months (computed).
- The Namibia Statistics Agency (NSA) monthly "Electricity" report gives monthly own generation, imports, domestic sales and export sales in MWh, from January 2020, sourced from NamPower. The December 2025 issue has all 72 months of 2020-2025, so calendar totals do not depend on the issues missing from the NSA website (most of 2023 and three months of 2024).
- The two agree on local generation to within 2 GWh a month. NSA imports are about 10-11 GWh a month higher, because the NSA counts the direct Eskom supply to Orange River customers ("Eskom Orange River" in the NSA text) and the ECB profile does not.

**Generation scope.**

- NamPower's own plants: Ruacana run-of-river hydro (347 MW), Van Eck coal (Windhoek; 120 MW, 90 MW in the 2019-2020 reports), Anixas diesel/HFO (Walvis Bay; Anixas I 22.5 MW, Anixas II 54 MW from November 2024), Omburu PV (20 MW, from FY 2021/22).
- IPPs selling to NamPower: 13 REFIT solar plants of about 5 MW, the 5 MW Ombepo wind farm (REFIT, Luderitz), Hardap (Alten, 37-45 MW), Greenam (two plants), Omburu Sun (Innosun). NamPower's tables give them by company to FY 2020/21 and as one "REFITs and other IPPs" line afterwards, without technology. The ECB profile splits IPPs into solar and wind.
- Not included in either grid series: net-metering rooftop systems (97 MW registered by March 2025), licensed self-generation for own use, and captive diesel and waste-heat plants of mines (for example Langer Heinrich 16.5 MW, B2Gold 31 MW hybrid). The ECB 2024 balance gives these as "total self-generated electricity for own use": 122, 126, 138 and 276 GWh in FY 2020/21 to 2023/24.
- No source states whether generation is gross or net of station use. NamPower's term is "units into the system" (energy delivered to the transmission system).

**Imports and the partner country.** NamPower reports imports by supplier, that is by **contract counterparty**.

- **Eskom (South Africa):** enters from South Africa over the 400 kV interconnector (600 MW installed transmission capacity, NamPower key statistics item 11) and older 220 kV lines. Physical neighbour and counterparty coincide.
- **Eskom direct supply to Orange River customers** (and the Skorpion zinc mine until 2020/21): "customers situated in the Republic of Namibia but supplied directly by Eskom via a back to back agreement whereby Eskom bills NamPower" (NamPower Directors' Report footnote). These units appear in NamPower's "units sold" (123-132 GWh a year, plus 274-409 GWh for Skorpion in FY 2018/19 to 2019/20) but not in its "units into system". The NSA counts them as imports; the ECB profile does not. I list them as a separate South Africa row.
- **ZESCO (Zambia):** the physical route is the Zambezi Link (Caprivi) HVDC interconnector, 300 MW, between Zambezi substation at Katima Mulilo and Gerus near Otjiwarongo (NamPower 2022 report, PDF p.105). Energy imported over the Zambezi Link was 1,223.6 GWh in FY 2021/22 and 1,396.2 GWh in FY 2022/23 (NamPower 2022 report PDF p.104, printed 99; 2023 report PDF p.84). That is less than the ZESCO plus ZPC contract volumes (1,408 and 1,808 GWh). So part of the northern contracts did not cross the Zambezi Link; the sources do not say how it was delivered.
- **ZPC (Zimbabwe Power Company):** Namibia has no line to Zimbabwe. ZPC power must be wheeled through Zambia or through Botswana and South Africa. The sources do not say which route or how wheeling is recorded. ZESA (Zimbabwe) appears as a row in the ECB profile with zero in every month since June 2020.
- **BPC (Botswana):** 0.4 GWh in FY 2022/23 only.
- **SAPP market / STEM:** short-term SAPP trades (day-ahead market and the short-term energy market). The counterparty and origin country are not identified. NamPower says it "leveraged its interconnectors with Zambia and South Africa to facilitate the trading of 540 GWh" in FY 2023/24 (2024 report PDF p.76).

**Exports.** NamPower gives one total ("Exports" in units sold). The ECB 2024 balance splits it into "NamPower exports (bilateral/SAPP/trading)" and "NamPower exports - cross border". The 2022 bulletin (PDF p.37) explains that the cross-border sales are supply points in Angola and Botswana. The NSA's monthly text gives destination shares (for example December 2025: 93.6% "STEM Sales - SAPP", Botswana 3.4%, South Africa 1.7%, Angola 1.4%) but no GWh by country. I did not convert shares into GWh.

**Consumption.** NamPower: "units sold to customers in Namibia" (sales to distributors, local authorities, mines and other bulk customers), excluding the direct Eskom supplies. NSA: "Domestic sales" (includes "Eskom Orange River", 3.4% of domestic sales in December 2025). ECB balance: "on-grid electricity uses", which also includes self-generated consumption.

**Losses.** NamPower prints transmission losses as a percentage only: 9.1% (FY 2018/19), 10.1% (2019/20), 10.1% (2020/21), 12.8% (2021/22), 12.6% (2022/23), 11.1% (2023/24); FY 2024/25 not printed. NamPower defines them as "units into the system less units sold", but the percentages cannot be reproduced from its own GWh tables. The ECB 2024 balance gives TX and DX losses in GWh.

**Peak.** NamPower's "System maximum (hourly demand)" of its transmission system, printed with and without the Skorpion zinc mine (a large load supplied directly by Eskom until FY 2020/21). It includes load met by imports. Gross or net, and treatment of exports, are not stated. The ECB monthly profiles print a "Transmission System Maximum Hourly Demand" for each month.

**Capacity.** NamPower prints "installed generation capacity" of its own plants at each financial year end. The ECB prints a total "installed capacity" including IPPs (Table 23, reference date not stated) and, in the monthly profile, an "on-grid capacity" by fuel. For IPPs the profile figures (150 MW solar, 5 MW wind) look like export capacities: the ECB licence list (2024 bulletin pp.21-24) gives each REFIT plant about 5.3-6.7 MW installed and 5 MW maximum export.

## 3. Sources

### 3.1 NamPower annual reports (financial year July-June), nampower.com.na

Listed on https://www.nampower.com.na/Media/ (section "Annual Reports"). Only the 2020 to 2025 reports are online. Saved under `NamPower/`.

| Report | URL | Saved as | Used |
|---|---|---|---|
| Integrated Annual Report 2025 (year ended 30 June 2025, published 19 March 2026) | https://www.nampower.com.na/Media/Document/108386cd-c2b5-4861-97ac-69a0eea46309.pdf | `NamPower_Integrated_Annual_Report_2025.pdf` | Directors' Report units table PDF p.134; Consolidated Key Statistics PDF p.22; system demand PDF p.21; fleet table PDF p.14; Anixas PDF p.16; key figures PDF p.11 |
| Erratum to the 2025 report | https://www.nampower.com.na/Media/Document/c6c9f241-924c-4b71-bfdb-77771a79000a.pdf | `NamPower_Erratum_2025_Integrated_Annual_Report.pdf` | Checked: corrects board biographies only |
| Integrated Annual Report 2024 | https://www.nampower.com.na/Media/Document/559400c8-51a9-427d-8cbc-62021aac8d82.pdf | `NamPower_Integrated_Annual_Report_2024.pdf` | Directors' Report PDF p.110; Key Statistics PDF p.23; system demand PDF p.22; trading and PPAs PDF pp.76-77 |
| Annual Report 2023 (Integrated) | https://www.nampower.com.na/Media/Document/b4081bfe-da1e-45cd-a2a3-6fb0775e427b.pdf | `NamPower_Annual_Report_2023_Integrated.pdf` | Directors' Report PDF p.119; Key Statistics PDF p.22; Zambezi Link imports PDF p.84 |
| Annual Report 2022 (Integrated) | https://www.nampower.com.na/Media/Document/70255071-8761-45e9-b1d4-dc2790b55d24.pdf | `NamPower_Annual_Report_2022_Integrated.pdf` | Directors' Report PDF p.143 (printed 138); Key Statistics PDF p.27; system demand PDF p.26 (printed 21); Zambezi Link PDF pp.104-105 (printed 99-100) |
| Annual Report 2021 | https://www.nampower.com.na/Media/Document/d429b1f7-e779-4dcb-a03d-00ad154faa92.pdf | `NamPower_Annual_Report_2021.pdf` | Directors' Report PDF p.103; Key Statistics PDF p.16; maximum demand text PDF p.81 |
| Annual Report 2020 | https://www.nampower.com.na/Media/Document/bc92e897-60eb-40bb-bd1c-ac52037472fd.pdf | `NamPower_Annual_Report_2020.pdf` | Directors' Report PDF pp.80-81; Key Statistics PDF pp.16-17 |

Each report gives the current and previous year. I used each financial year from the report that closes it.

### 3.2 Electricity Control Board (ECB, regulator), ecb.org.na

- **Statistical bulletins** (https://www.ecb.org.na/statistical-bulletin/), saved under `ECB/statistical_bulletin/` with original names, 2014 to 2024 editions. Used:
  - 2022 edition (`ECB-Statistical-Bulletin-2022-draft-3.pdf`, https://www.ecb.org.na/wp-content/uploads/2024/02/ECB-Statistical-Bulletin-2022-draft-3.pdf): Table 22 "Namibia's Electricity Sources in GWh" and Table 23 "Peak Demand (Excluding Scorpion) vs Local Installed Generation Capacity", PDF p.47; Figure 41 "Import versus Export of Electricity" with data labels, PDF p.37.
  - 2016 edition (`Statistical_Bulletin_2016.pdf`): Table 24 "Imports vs Export", PDF p.45 (printed 43).
  - 2024 edition (`Approved-ECB-2024-Statistical-Bulletin.pdf`, https://www.ecb.org.na/wp-content/uploads/2026/07/Approved-ECB-2024-Statistical-Bulletin.pdf): Electricity Balance table PDF p.28 (printed 16); licence list Table 5.2 PDF pp.21-24; Figure 5.3.1 June 2024 profile PDF p.24; Figure 5.3.3 capacity PDF p.25.
  - 2015, 2018, 2020, 2021 and 2023 editions: cross-checks of Tables 22-24 and revisions.
- **Monthly energy profiles** (https://www.ecb.org.na/namibia-energy-profile-2/), saved under `ECB/energy_profile/`: 11 workbooks (January to November 2025) and 12 PDFs (December 2025 to November 2026). Used: `Namibia-Energy-Profile-Updated-November-2025-1.xlsx` (sheet "Trend", 2021-2023 and capacity), `Namibia-Energy-Profile-Updated-January-2025.xlsx` (sheet "Trend", 2024; see doubt 2), `Namibia-Energy-Profile-Updated-December.pdf` (12 months to December 2025).
- **Tariff schedules** (https://www.ecb.org.na/economic-regulation/tariffs/), saved under `ECB/tariffs/`: `Windhoek-2024-Rev.pdf`, `CoW-2025.pdf`, `CoW-2023.pdf`, `CoW-2026.pdf`, `NamPower-2023.pdf`, `NamPower-2024-Rev.pdf`, `NamPower-Dx-2025.pdf`, `NamPower_TOU_Tariffs_2023.pdf`, `NamPower-TOU-Tariffs-2024-Rev.pdf`, `NamPower-TOU-Tariffs-2025.pdf`, `NamPower_Transmission_2023.pdf`, `NamPower-Transmission-2024.pdf`, `NamPower-Transmission-2025.pdf`, `NamPower-Transmission-Exporters-2024.pdf`, `Tariff-Guide-and-Rulebook-2026.pdf`; bulk tariff statements `MS-NAMPOWER-BULK-TARIFF-APPROVAL-FOR-THE-FINANCIAL-PERIOD-20242025.pdf` (26 April 2024) and `Final-Media-Statement_NP-25-26-FY-bulk-tariff-Consolidated-signed-13052025.pdf` (13 May 2025, scanned; read from page images).
- **Media statement** 27 June 2024 on distribution tariffs: `ECB/media/ECB-MS-27062024.pdf` (https://www.ecb.org.na/wp-content/uploads/2024/06/ECB-MS-27062024.pdf).
- **ECB Integrated Annual Report 2025** (ECB year to 31 March 2025): `ECB/annual_report/ECB_IAR_2025_web.pdf` (https://www.ecb.org.na/wp-content/uploads/2025/12/ECB_IAR_2025_web.pdf). Reversal of the 2024/25 increase PDF pp.15, 27, 29; tariff build-up PDF p.42; net metering PDF p.44.

### 3.3 Namibia Statistics Agency (NSA), nsa.org.na

- Monthly "Electricity" reports, listed on https://nsa.org.na/statistics/product/sector-electricity. All 45 files saved under `NSA/` with original names (May 2022 to October 2026; the page has duplicates of July 2026).
- Used: December 2025 issue, https://nsa.org.na/cms-media/api/media/file/Electricity_December-2025.pdf: Table 1 "Electricity Sources in MWH" (PDF p.6), Table 3 "Electricity Sales in MWH" (PDF p.8), text pp.2-5, methodology p.10 ("The data source for the volume of electricity is sourced from Nam-power"). The December 2024 issue (`Electricity_December-2024-1.pdf`) carries identical 2020-2024 values.

### 3.4 Tariffs, taxes, exchange rate

- City of Windhoek notice "Electricity Tariffs Adjustment: Implementation from 1 August 2025": https://www.windhoekcc.org.na/wp-content/uploads/2026/02/Electricity-Tariffs-Adjustment-2025-26.pdf, saved as `CoW/Electricity-Tariffs-Adjustment-2025-26.pdf`. The 2023/24 notice is saved as `CoW/939_cow_-_005253_-_dfcs_-_electricity_tariffs_-_tariff_codes_included.pdf`.
- Bank of Namibia Quarterly Bulletin March 2026: `BoN/BoN_Quarterly_Bulletin_March_2026.pdf`.
- Laws: `LAW/GG6884_2019.pdf` (ECB levy), `LAW/GG5228_2013.pdf` (earlier ECB levy), `LAW/GG5606_2014.pdf` (NEF levy 2014), `LAW/Value-Added_Tax_Act_10_of_2000_annotated_LAC.pdf`, `LAW/MME_NEF_pamphlet_wayback2024.pdf`. Details in `NAM_fx_tax.md`.

### 3.5 Explorer files compared

- `public/data/supply/NAM.json` (Ember, refreshed 22 December 2026, working tree). The pre-refresh copy kept for this review had 2024 solar 580 GWh and demand 4,040 GWh.
- `public/data/trade/ZAF.json`, `ZWE.json`, `ZMB.json` (Comtrade partner rows "exports to Namibia"). There is no `public/data/trade/NAM.json`.
- `data-source/raw/COMTRADE/NAM_*.json` (Namibia as reporter).

## 4. The series

### 4.1 Generation, calendar (GWh), `NAM_generation.csv`

Grid supply into the transmission system (NamPower plants and IPPs). ECB monthly profile.

| Year | Hydro | Coal | Oil (HFO) | Solar (NamPower + IPP) | Wind | Total | Source |
|---|---|---|---|---|---|---|---|
| 2020 |  |  |  |  |  | 2,308.2 | NSA (own generated, not split) |
| 2021 | 458.0 | 26.1 | 3.1 | 344.0 (0 + 344.0) | 22.3 | 853.5 | ECB, Nov 2025 workbook |
| 2022 | 974.5 | 32.9 | 1.7 | 377.0 (45.7 + 331.3) | 22.0 | 1,408.1 | ECB, Nov 2025 workbook |
| 2023 | 1,749.5 | 35.2 | 7.0 | 406.6 (60.0 + 346.6) | 22.8 | 2,221.1 | ECB, Nov 2025 workbook |
| 2024 | 1,964.8 | 32.6 | 15.6 | 400.4 (61.9 + 338.5) | 22.2 | 2,435.6 | ECB, Jan 2025 workbook |
| 2025 | 2,143 | 1 | 32 | 418 (57 + 361) | 21 | 2,615 | ECB, Dec 2025 profile (12-month total) |

NSA own generation, for comparison: 853.3 (2021), 1,408.4, 2,219.4, 2,433.5, 2,605.3 (2025). The NamPower Omburu PV appears in the ECB NamPower row only from April 2022; NamPower reports 15 GWh from it in FY 2021/22.

### 4.2 Generation, financial year July-June (GWh)

| FY | Ruacana (Hydro) | Van Eck (Coal) | Anixas (Oil) | Omburu PV (Solar) | IPPs (solar + wind, Other) | Total local | Source |
|---|---|---|---|---|---|---|---|
| 2014/15 |  |  |  |  | 2 | 1,538 (NamPower 1,536) | ECB Table 22 |
| 2015/16 |  |  |  |  | 12 | 1,433 (NamPower 1,421) | ECB Table 22 |
| 2016/17 |  |  |  |  | 40 | 1,700 (NamPower 1,660) | ECB Table 22 |
| 2017/18 |  |  |  |  | 125 | 1,290 (NamPower 1,165) | ECB Table 22 |
| 2018/19 | 954 | 44 | 8 |  | 268 | 1,274 | NamPower 2020 report |
| 2019/20 | 1,505 | 56 | 9 |  | 347 | 1,917 | NamPower 2020 report |
| 2020/21 | 968 | 40 | 1 |  | 360 | 1,369 | NamPower 2021 report |
| 2021/22 | 781 | 18 | 2 | 15 | 364 | 1,180 | NamPower 2022 report |
| 2022/23 | 1,323 | 30 | 6 | 60 | 364 | 1,783 | NamPower 2023 report |
| 2023/24 | 2,067 | 44 | 5 | 60 | 361 | 2,537 | NamPower 2024 report |
| 2024/25 | 2,050 | 17 | 37 | 60 | 357 | 2,521 | NamPower 2025 report |

IPP detail to FY 2020/21 (GWh): Innosun 12, 13, 12; REFITs 150, 160, 173; Alten Hardap 72, 114, 115; Greenam 34, 60, 60. The NamPower series (FY 2018/19 onwards) and the ECB Table 22 series agree where they overlap (FY 2018/19 to 2021/22). Summing the ECB monthly profile over July-June reproduces NamPower's FY figures to within 1% (ZESCO FY 2021/22 is 3% lower).

Local supply share, as NamPower prints it: 41% (FY 2022/23), 54% (FY 2023/24), 52% (FY 2024/25, "51%" in the text on PDF p.21 of the 2025 report).

### 4.3 Capacity (MW), `NAM_capacity.csv`

NamPower's own plants, installed, financial year end:

| FY end | Ruacana | Van Eck | Anixas | Omburu PV | Total | Note |
|---|---|---|---|---|---|---|
| June 2019 | 347 | 90 | 22.5 |  | 459.5 | printed total 760 includes the 300 MW Zambezi Link interconnector |
| June 2020 | 347 | 90 | 22.5 |  | 459.5 | same |
| June 2021 | 347 | 120 | 22.5 |  | 489.5 |  |
| June 2022 | 347 | 120 | 22.5 | 20 | 509.5 |  |
| June 2023 | 347 | 120 | 22.5 | 20 | 509.5 |  |
| June 2024 | 347 | 120 | 22.5 | 20 | 509.5 |  |
| June 2025 | 347 | 120 | 78 | 20 | 565 | fleet table p.14: Anixas I 22.5 + Anixas II 54, total 563.5 |

Local installed capacity including IPPs (ECB Table 23, 2022 bulletin): 497.18 (FY 2014/15), 516.22, 548.438, 629.916, 641.376, 627.356 (FY 2019/20; 657.356 in the 2020 bulletin), 627.356, 705.443 (FY 2021/22).

On-grid capacity by fuel (ECB profile, June 2024 and November 2025, unchanged): hydro 347, coal 120, HFO 22.5, solar 170 (NamPower 20 + IPP 150), wind 5; total 664.5. The November 2025 profile still shows Anixas at 22.5 MW, a year after Anixas II was commissioned.

Other published capacity figures:

- Net-metering (rooftop) PV: registered installations "increased from 78 MW to 97 MW" as of end March 2025 (ECB IAR 2025, PDF p.44).
- ECB 2023 and 2024 bulletins (Figure 5.3, 5.3.3): installed local capacity NamPower 518, REFIT 83, IPP 76, MSB 9, end consumer 163 MW (849 MW in all, sum computed); available on-grid NamPower 450, REFIT 70, IPP 65, MSB 7. Reference date not stated.
- The ECB licence list gives Van Eck 120 MW installed but "Max Capacity" 20 MW (2024 bulletin PDF p.21).

### 4.4 Balance (GWh), `NAM_balance.csv`

Calendar years, NSA (sums of 12 months):

| Year | Own generation | Imports (incl. Orange River) | Exports | Domestic sales | Generation + imports - exports |
|---|---|---|---|---|---|
| 2020 | 2,308.2 | 2,533.7 | 117.2 | 3,468.0 | 4,724.7 |
| 2021 | 853.3 | 3,228.6 | 113.6 | 3,509.4 | 3,968.3 |
| 2022 | 1,408.4 | 2,818.3 | 143.3 | 3,585.4 | 4,083.4 |
| 2023 | 2,219.4 | 2,334.4 | 306.6 | 3,728.5 | 4,247.2 |
| 2024 | 2,433.5 | 2,573.7 | 492.8 | 3,910.6 | 4,514.4 |
| 2025 | 2,605.3 | 2,411.5 | 621.0 | 3,819.4 | 4,395.8 |

Financial years, NamPower (imports exclude the direct Eskom supply, shown separately):

| FY | Local generation | Imports | Direct Eskom supply (Orange River, Skorpion) | Exports | Sales to customers in Namibia | Units into system |
|---|---|---|---|---|---|---|
| 2018/19 | 1,274 | 3,162 | 537 (128 + 409) | 119 | 3,503 | 4,436 |
| 2019/20 | 1,917 | 2,785 | 397 (123 + 274) | 593 | 3,362 | 4,702 |
| 2020/21 | 1,369 | 2,825 | 135 (132 + 3) | 382 | 3,386 | 4,194 |
| 2021/22 | 1,180 | 2,917 | 127 | 169 | 3,405 | 4,097 |
| 2022/23 | 1,783 | 2,484.4 | 128 | 198 | 3,530 | 4,267.4 |
| 2023/24 | 2,537 | 2,140 | 130 | 540 | 3,618 | 4,677 |
| 2024/25 | 2,521 | 2,335 | 128 | 539 | 3,708 | 4,856 |

For FY 2014/15 to 2017/18 the ECB gives generation (1,538; 1,433; 1,700; 1,290), imports (2,677; 2,772; 2,911; 3,537) and exports (88; 99; 100; 114).

ECB electricity balance (2024 bulletin), financial years:

| FY | Local generators selling to ESI | Imports (TX trading/bilateral/SAPP) | Imports (TX cross-border) | Self-generation for own use | On-grid uses | TX losses | DX losses | Exports |
|---|---|---|---|---|---|---|---|---|
| 2020/21 | 1,389 | 2,690 | 135 | 122 | 3,494 | 386 | 237 | 382 |
| 2021/22 | 1,198 | 2,790 | 127 | 126 | 3,507 | 467 | 229 | 169 |
| 2022/23 | 1,799 | 2,484 | 128 | 138 | 3,646 | 448 | 252 | 198 |
| 2023/24 | 2,575 | 2,140 | 130 | 276 | 3,813 | 525 | 356 | 546 |

### 4.5 Trade (GWh), `NAM_trade.csv`

Imports by supplier, calendar years (ECB profile):

| Year | Eskom (South Africa) | ZESCO (Zambia) | ZPC (Zimbabwe) | ZESA | STEM (SAPP) | SAPP market | TOTAL (ECB) | TOTAL (NSA, incl. Orange River) | Exports (NSA) |
|---|---|---|---|---|---|---|---|---|---|
| 2020 |  |  |  |  |  |  |  | 2,533.7 | 117.2 |
| 2021 | 1,541.0 | 920.0 | 425.0 | 0 | 262.0 | 0 | 3,148.0 | 3,228.6 | 113.6 |
| 2022 | 729.3 | 1,330.6 | 384.2 | 0 | 244.6 | 0 | 2,688.8 | 2,818.3 | 143.3 |
| 2023 | 446.0 | 1,353.0 | 330.2 | 0 | 76.2 | 0 | 2,205.4 | 2,334.4 | 306.6 |
| 2024 | 910.4 | 980.9 | 373.4 | 0 | 85.4 | 0.1 | 2,350.2 | 2,573.7 | 492.8 |
| 2025 | 1,126 | 759 | 335 | 0 | 2 | 70 | 2,291 | 2,411.5 | 621.0 |

Imports by supplier, financial years (NamPower; FY 2014/15 to 2017/18 ECB Table 22):

| FY | Eskom | ZESCO | ZPC | BPC | SAPP market | Other regional (not split) | TOTAL | Direct Eskom supply | Exports |
|---|---|---|---|---|---|---|---|---|---|
| 2014/15 | 982 |  |  |  |  | 1,695 | 2,677 |  | 88 |
| 2015/16 | 1,956 |  |  |  |  | 816 | 2,772 |  | 99 |
| 2016/17 | 2,090 |  |  |  |  | 821 | 2,911 |  | 100 |
| 2017/18 | 1,991 |  |  |  |  | 1,546 | 3,537 |  | 114 |
| 2018/19 | 1,641 | 324 | 281 |  | 916 |  | 3,162 | 537 | 119 |
| 2019/20 | 1,624 | 490 | 362 |  | 309 |  | 2,785 | 397 | 593 |
| 2020/21 | 1,473 | 816 | 401 |  | 135 |  | 2,825 | 135 | 382 |
| 2021/22 | 1,253 | 1,018 | 390 |  | 256 |  | 2,917 | 127 | 169 |
| 2022/23 | 466 | 1,478 | 330 | 0.4 | 210 |  | 2,484.4 | 128 | 198 |
| 2023/24 | 516 | 1,201 | 384 |  | 39 |  | 2,140 | 130 | 540 |
| 2024/25 | 1,087 | 836 | 315 |  | 97 |  | 2,335 | 128 | 539 |

Totals for FY 2018/19 to 2024/25 are sums of the supplier rows. The ECB prints the same values for FY 2019/20 to 2021/22 (Figure 41: 2,785; 2,825; 2,917) and FY 2022/23 to 2023/24 (2024 balance: 2,484; 2,140), and 3,160 for FY 2018/19. Export split (ECB 2024 balance): SAPP market and bilateral trading 319, 104, 164, 520 GWh and cross-border supply points (Angola and Botswana) 63, 65, 34, 26 GWh in FY 2020/21 to 2023/24.

### 4.6 Peak (MW), `NAM_peak.csv`

| FY | Excluding Skorpion | Including Skorpion | Date and time | Source |
|---|---|---|---|---|
| 2014/15 | 597 |  |  | ECB Table 23 |
| 2015/16 | 608 |  |  | ECB Table 23 |
| 2016/17 | 631 |  |  | ECB Table 23 |
| 2017/18 | 602 |  |  | ECB Table 23 |
| 2018/19 | 633 | 684 |  | NamPower 2020 report |
| 2019/20 | 629 | 688 |  | NamPower 2020 report |
| 2020/21 | 616 | 617 |  | NamPower 2021 report |
| 2021/22 | 637 | 638 |  | NamPower 2022 report |
| 2022/23 | 632 | 633 |  | NamPower 2023 report |
| 2023/24 | 672 | 672 | 20:00, 4 June 2024 | NamPower 2024 report |
| 2024/25 | 670 | 670 | printed "20:00 on 30 July 2025" | NamPower 2025 report |

The ECB's 12-month maximum for calendar 2025 is 758 MW, from a January 2025 monthly value of 757.95 MW. It is in the CSV with a "suspect" flag (doubt 5).

### 4.7 Tariffs 2025, `NAM_tariffs.csv`

The 8% NamPower bulk increase announced on 26 April 2024 was reversed with a N$365 million Government subsidy, "that maintained tariffs at 2023/24 levels" (ECB IAR 2025, PDF p.27). The revised July 2024 schedules therefore applied until mid-2025. New tariffs: NamPower from 1 July 2025 (+3.8% bulk, with N$283 million Government support), City of Windhoek from 1 August 2025 (average +3.9%).

| Customer | 1 Jan to 30 Jun/31 Jul 2025 | From 1 Jul/1 Aug 2025 | Fixed charges (left out) |
|---|---|---|---|
| **Household, 300 kWh/month: City of Windhoek Residential Prepaid** (flat) | 2.32 N$/kWh to 31 July | 2.37 N$/kWh from 1 August | none |
| plus Local Authority surcharge | 0.12 | 0.12 |  |
| City of Windhoek Residential up to 20A (credit, postpaid) | 1.57 | 1.60 | 10.90, then 12.00 N$ per ampere per month |
| NamPower Distribution Residential Postpaid (national utility, direct) | 2.3097 to 30 June | 2.4724 from 1 July | 5.60 N$ per ampere per month |
| **Industry: NamPower TOU tariff above 33 kV**, energy charge peak / standard / off-peak (N cents/kWh) | 177.00 / 132.75 / 88.49 | 168.53 / 127.40 / 86.28 | maximum demand, network access, customer and point-of-supply charges |
| same, per-kWh losses charge | 19.93 / 14.95 / 9.96 | 22.74 / 17.05 / 11.37 |  |
| same, per-kWh balancing charge | 53.10 / 39.83 / 26.55 | 50.56 / 38.22 / 25.88 |  |
| same, reliability charge (all periods) | 10.96 | 14.29 |  |
| NamPower average bulk tariff (all bulk customers) | 1.9856 N$/kWh | 2.0611 N$/kWh |  |
| City of Windhoek Industrial Demand TOU kVA, peak / standard / off-peak | 2.42 / 1.92 / 1.43 N$/kWh | 2.43 / 1.94 / 1.48 N$/kWh | 147-165 N$/kVA demand, 77-85 N$/kVA network access |
| ECB levy and NEF levy (all customers) | 0.0212 and 0.0160 N$/kWh | same |  |

All rates exclude VAT. Residential supply is zero-rated; other supply bears 15% VAT. For a Windhoek prepaid household the all-in rate is 2.4772 N$/kWh to July and 2.5272 N$/kWh from August (sums computed), about 0.138 and 0.141 USD/kWh at 17.8887 NAD/USD. Taxes and the exchange rate: see `NAM_fx_tax.md`.

Main distributor of the capital: the City of Windhoek (Department of Electricity), a licensed distributor buying in bulk from NamPower. Prepaid is the category with no fixed charge; the brief's 300 kWh household falls in it.

## 5. Comparison with the explorer (Ember) and Comtrade

### 5.1 Generation (GWh)

Ember's year matches NamPower's financial year ending in June of that year, not the calendar year:

| Ember year | Ember hydro | Ruacana, FY ending June | Ruacana, calendar | Ember coal + oil | Van Eck + Anixas, FY | Ember solar + wind | Grid solar + wind, FY (IPPs + Omburu) | Grid solar + wind, calendar |
|---|---|---|---|---|---|---|---|---|
| 2015 | 1,500 | NamPower total 1,536 (FY 2014/15) |  | 40 | (in NamPower total) | 40 | 2 |  |
| 2016 | 1,360 | NamPower total 1,421 |  | 60 |  | 60 | 12 |  |
| 2017 | 1,590 | NamPower total 1,660 |  | 70 |  | 110 | 40 |  |
| 2018 | 1,140 | NamPower total 1,165 |  | 20 |  | 250 | 125 |  |
| 2019 | 950 | 954 |  | 50 | 52 | 380 | 268 |  |
| 2020 | 1,500 | 1,505 |  | 70 | 65 | 430 | 347 |  |
| 2021 | 970 | 968 | 458.0 | 40 | 41 | 500 | 360 | 366.3 |
| 2022 | 780 | 781 | 974.5 | 20 | 20 | 520 | 379 | 399.0 |
| 2023 | 1,320 | 1,323 | 1,749.5 | 40 | 36 | 530 | 424 | 429.4 |
| 2024 | 1,000 | 2,067 | 1,964.8 | 40 | 49 | 938 | 421 | 422.6 |

- For 2015-2023, Ember's hydro plus thermal equals NamPower's generation of the financial year ending in June of the Ember year, to within 6 GWh (2015-2018 against ECB Table 22's NamPower total: 1,540 / 1,536; 1,420 / 1,421; 1,660 / 1,660; 1,160 / 1,165). So Ember presents fiscal years as calendar years. Because Ruacana depends on the Kunene floods (December to June), the shift matters: calendar 2023 hydro was 1,749.5 GWh against Ember's 1,320.
- **2024:** Ember's hydro (1,000) matches no official figure. It is less than half of both FY 2023/24 (2,067) and calendar 2024 (1,964.8).
- **Solar:** Ember is 80-140 GWh above grid solar and wind (financial year ending in June) in 2019-2023, and 517 GWh above in 2024. The ECB counts 83, 87, 99 and 229 GWh of net-metering generation in FY 2020/21 to 2023/24, plus about 20-28 GWh of unlicensed self-generation. That explains most of the 2019-2023 gap, not 2024.
- **Totals:** Ember 1,510 / 1,320 / 1,890 / 1,978 GWh for 2021-2024, against calendar grid generation of 853.5 / 1,408.1 / 2,221.1 / 2,435.6 GWh (ECB). Against the matching financial years (1,369 / 1,180 / 1,783 / 2,537 GWh) Ember is 6-12% higher in 2021-2023 (the rooftop solar) and 22% lower in 2024.

### 5.2 Demand (generation + imports - exports, GWh)

| Year | Ember | NSA calendar (incl. Orange River) | Ember vs NSA | NamPower FY ending June (incl. direct Eskom supply) |
|---|---|---|---|---|
| 2019 | 4,420 |  |  | 4,854 (FY 2018/19) |
| 2020 | 4,190 | 4,724.7 | -11% | 4,506 (FY 2019/20) |
| 2021 | 3,950 | 3,968.3 | -0.5% | 3,947 (FY 2020/21) |
| 2022 | 4,070 | 4,083.4 | -0.3% | 4,055 (FY 2021/22) |
| 2023 | 4,180 | 4,247.2 | -1.6% | 4,197 (FY 2022/23) |
| 2024 | 4,378 | 4,514.4 | -3.0% | 4,267 (FY 2023/24) |

Ember's demand for 2021-2023 matches NamPower's fiscal-year figure within 20 GWh (and the NSA calendar figure within 2%, because demand varies little). Its net imports are then computed against its own generation, so the 2021 split is wrong: Ember shows 2,440 GWh of net imports for 2021, against 3,115 GWh (NSA calendar).

### 5.3 Capacity (MW)

| Fuel | Ember 2024 | Official |
|---|---|---|
| Hydro | 350 | 347 (Ruacana) |
| Coal | 120 | 120 (Van Eck; available about 20 per the ECB licence list) |
| Oil | 70 | 22.5 to November 2024, then 76.5-78 with Anixas II; captive diesel of mines extra (ECB licence list) |
| Solar | 240 | 170 on-grid (NamPower 20 + IPP 150); net metering 97 MW registered by March 2025 (78 MW a year earlier) |
| Wind | 10 | 5 (Ombepo, export capacity; 6 MW installed) |
| Total | 790 | 509.5-565 NamPower only; 664.5 on-grid incl. IPPs; 849 incl. end-consumer plants (ECB) |

Ember's 2024 total (790 MW) is between the on-grid figure (664.5) and the ECB's all-inclusive figure (849). The earlier-pass lead of "728 MW local capacity (2024-25)" was not found in any source.

### 5.4 Trade and the Comtrade mirror data

The explorer has no Namibia trade file. Comtrade partner rows (exports to Namibia, GWh) against the Namibian supplier figures:

| Year | Comtrade South Africa | Eskom (ECB calendar; FY ending June before 2021) | Comtrade Zambia | ZESCO | Comtrade Zimbabwe | ZPC |
|---|---|---|---|---|---|---|
| 2015 | 0.0 | 982 (FY 2014/15) | 378.9 | in "other regional" 1,695 | 270.0 | in "other regional" |
| 2016 | 2,464.1 | 1,956 | 0.0 | in 816 | 156.1 | in 816 |
| 2017 | 1,969.7 | 2,090 | 0.0 | in 821 | 115.1 | in 821 |
| 2018 | 1,454.2 | 1,991 | 0.0 | in 1,546 | 130.6 | in 1,546 |
| 2019 | 2,059.1 | 1,641 + 537 direct | 0.0 | 324 | 190.7 | 281 |
| 2020 | 1,556.7 | 1,624 + 397 direct | 622.4 | 490 | 108.8 | 362 |
| 2021 | 2,241.9 | 1,541.0 | 8.6 | 920.0 | 40.9 | 425.0 |
| 2022 | 949.0 | 729.3 | 0.0 | 1,330.6 | 117.5 | 384.2 |
| 2023 | 576.7 | 446.0 | 26.4 | 1,353.0 | 181.0 | 330.2 |

- **Zambia:** Comtrade misses almost all of Namibia's purchases from ZESCO. In 2021-2023 it records 0-26 GWh against 920-1,353 GWh.
- **Zimbabwe:** Comtrade records 41-181 GWh against 330-425 GWh from ZPC.
- **South Africa:** Comtrade is 45%, 30% and 29% above Eskom's contract sales in 2021, 2022 and 2023. Adding the direct Orange River supply (the NSA's imports exceed the ECB's by 81, 130 and 129 GWh in those years), the gap is 38%, 11% and 0.3%. The 2021 excess could reflect power from other counterparties (SAPP market, possibly northern contracts) entering over the South African border, but no source says so.
- Namibia's own customs reports (`data-source/raw/COMTRADE/NAM_*.json`) record negligible quantities (for example 86 MWh of imports from South Africa in 2015) and cannot be used.
- The explorer's Angola file says there are no cross-border flows. The ECB and NSA report small NamPower sales to supply points in Angola (part of 26-65 GWh a year of "cross-border" exports, shared with Botswana; Angola 1.4% of exports in December 2025). This is for the Angola review.

## 6. Open doubts

1. **ECB year labels.** All ECB statistical bulletin tables label NamPower financial years with the ending year ("2024" = July 2023 to June 2024). A reader would take them for calendar years. Ember appears to have done so.
2. **Double count in the latest ECB workbooks.** From the November 2025 workbook onwards, a new "SAPP Market" row repeats the "STEM" values of September-December 2024 (17.7, 26.5, 33.7, 0.8 GWh; 78.7 GWh in all), and the "Import" subtotal and total include both. The January 2025 workbook does not. NSA's monthly imports confirm the January 2025 version. I used the January 2025 workbook for calendar 2024 (imports 2,350.2 GWh, not 2,429.4) and the November 2025 workbook for 2021-2023, which are identical in both editions. For FY 2024/25 the double count makes the workbook's total 4,939 GWh against NamPower's 4,856.
3. **Revisions inside the ECB profiles.** The June 2024 profile printed in the 2024 bulletin shows ZPC at 0 GWh and imports of 162 GWh; the later workbooks show ZPC 39.5 GWh and imports of 201.4 GWh for June 2024. The January 2025 dashboard shows ZPC 0; later workbooks show 21.1 GWh. I used the latest edition for each month, except the duplicate described in doubt 2.
4. **NSA August 2024.** NSA imports for August 2024 are 331,071 MWh, about 110 GWh above the ECB figure plus the usual Orange River supply. The NSA import index also jumps that month. The NSA calendar 2024 import total (2,573.7 GWh) carries this.
5. **Peaks.**
   - The ECB's calendar 2025 maximum (758 MW) comes from January 2025 (757.95 MW in the January 2025 dashboard). All other months of 2024-2025 are 603-673 MW and NamPower gives 670 MW for FY 2024/25. It is probably an error.
   - NamPower's 2025 report dates its FY 2024/25 peak "20:00 on 30 July 2025", outside the financial year. Probably 30 July 2024.
   - The 2021 report's text says "617 MW achieved in June 2021, compared to 688 MW in June 2020", mixing the excluding-Skorpion (617 is the including figure) and including-Skorpion bases. I used the key statistics table.
6. **ECB balance against NamPower.** The 2024 bulletin's balance gives imports of 2,690 and 2,790 GWh for FY 2020/21 and 2021/22, against NamPower's 2,825 and 2,917 GWh. FY 2022/23 and 2023/24 match exactly. The 2023 bulletin printed 3,000 GWh for FY 2022/23, later restated to 2,484. The ECB's local generation is 1-2% above NamPower's.
7. **FY 2014/15 and 2015/16 imports.** Table 24 of the 2016 bulletin (2,677 and 2,772 GWh, equal to Table 22) differs from Figure 41 of the 2022 bulletin (2,736 and 3,073 GWh). I used Table 24. The figure's values for later years equal Table 22.
8. **Capacity.**
   - Van Eck is 90 MW in the 2019 and 2020 reports and 120 MW afterwards; no refurbishment is mentioned. The ECB licence list gives a "max capacity" of 20 MW.
   - Anixas in FY 2024/25: 78 MW in the key statistics, 76.5 MW in the fleet table (total 565 against 563.5).
   - ECB Table 23 changed FY 2019/20 from 657.356 to 627.356 MW between editions.
   - The profiles' IPP solar (150 MW) appears to be export capacity and has not changed since at least June 2024, although the ECB reports new licences.
9. **Physical route of northern imports.** Energy over the Zambezi Link was 1,223.6 GWh (FY 2021/22) and 1,396.2 GWh (FY 2022/23), less than ZESCO + ZPC purchases (1,408 and 1,808 GWh). In FY 2022/23 ZESCO alone (1,478) exceeded the Zambezi Link flow. The sources do not say how the rest was delivered (wheeling through Zimbabwe, Botswana or South Africa, or accounting swaps). Partners in the CSV are therefore contract counterparties.
10. **Export destinations.** No source gives exports by country in GWh. NSA's monthly shares would allow an estimate, which the rules exclude.
11. **Omburu PV in the ECB profile.** The NamPower solar row is empty until March 2022, although NamPower reports 15 GWh in FY 2021/22. The output before April 2022 may sit in the IPP row or be missing.
12. **Anixas FY 2024/25.** The Directors' Report gives 37 GWh; the text says the two stations produced 35,958,676 kWh (36.0 GWh).
13. **FY 2018/19 total.** Directors' Report 4,436 GWh (Eskom 1,641); key statistics 4,435 GWh (Eskom 1,640).
14. **Tariff dates.** The ECB's 2025/26 Windhoek schedule says "Valid from 08/2025" on each page and "07/2025" on the notes page; the City's notice says 1 August 2025. I used 1 August. In June 2024 the ECB approved a 7.9% Windhoek increase but withheld it pending conditions; the revised schedule of 9 July 2024 kept the residential prepaid all-in energy price at the 2023/24 level (2.44 = 2.32 + 0.12 surcharge). The NamPower transmission schedule for 2024/25 on the ECB site dates from April 2024, before the reversal; I used the revised TOU schedule for industry. That revised schedule keeps the 2023/24 energy, losses and reliability rates but adds a "Balancing Charge" (53.10 / 39.83 / 26.55 N cents/kWh above 33 kV) that the 2023/24 schedule did not have. No document found explains it, so the 0% bulk change may not mean an unchanged bill for TOU customers.
15. **Levies.** The Gazette notice setting the NEF levy at 1.60 cents per kWh was not found (the last one found sets 1.08 cents, 2014). The legal basis of the Windhoek Local Authority surcharge was not found.
16. **Leads from the earlier pass.** "Local capacity 728 MW (2024-25)": not found. "Local supply 41% (2024)": this is NamPower's FY 2022/23; FY 2023/24 was 54% and FY 2024/25 52%. "NamPower own plants 563.5 MW": the 2025 report's fleet table (FY 2024/25), against 565 MW in its key statistics.

## 7. Sources tried without result

- **NamPower annual reports 2015 to 2019.** Not on the NamPower website (it lists 2020-2025 only). The Internet Archive's CDX index returned errors (HTTP 503) on most attempts; one successful query found no PDF captures of nampower.com.na between 2015 and 2025. FY 2014/15 to 2017/18 therefore come from ECB Table 22, without a station split.
- **Ministry of Mines and Energy (mme.gov.na).** The domain did not resolve. The NEF pamphlet came from the Internet Archive.
- **Gazette notice for the current NEF levy (1.60 cents).** Searched lac.org.na and the web; only the 2014 notice (1.08 cents) and petroleum levy notices were found.
- **ECB statement on 2025/26 distribution tariffs.** The ECB media page lists none for 2025; the allAfrica copy returned HTTP 403. The City of Windhoek's own notice gives the date.
- **Bank of Namibia annual average exchange rate.** The bulletin's key indicators table gives an inconsistent figure (see `NAM_fx_tax.md`). I used the monthly table.
- **NSA monthly reports for most of 2023 and January, March and April 2024.** Not on the NSA site; not needed, because later issues carry the full monthly tables.
- **Monthly data before June 2020 (ECB) and calendar imports by supplier for 2015-2020.** Not published; only financial-year data exist.
- **Mirror data from Eskom, ZESCO and ZPC.** Not checked here; the South Africa, Zambia and Zimbabwe reviews cover them.

## Exchange rate and taxes (tariff)


All sources accessed 2026-12-22. Saved copies are under `data-source/raw/NAM/` in the repo.

## 1. Exchange rate, calendar 2025

**17.8887 NAD per USD**, average of the twelve monthly averages of 2025 (computed).

- Source: Bank of Namibia, "Quarterly Bulletin, March 2026" (Volume 35 No 1), Table IV.J "Foreign exchange rates, Namibia Dollar per foreign currency unit, Period averages", column "US Dollar", rows 2025 Jan to Dec. PDF p.141 (printed p.139). The table's source line is "SARB".
- URL: https://www.bon.com.na/getattachment/4982e9d7-7d91-4ada-b27d-c5f627d30c03/.aspx. Saved as `BoN/BoN_Quarterly_Bulletin_March_2026.pdf` (release note: `BoN/BoN_media_release_March_2026_QB.pdf`).
- Monthly values (NAD per USD): January 18.7228, February 18.4964, March 18.2826, April 18.9080, May 18.1013, June 17.8356, July 17.7582, August 17.7295, September 17.4621, October 17.2847, November 17.2294, December 16.8542. Their mean is 17.8887. The monthly series is also kept as a CSV with the review scripts.
- Cross-check: Table 5.9 "Exchange rate developments: NAD per major foreign currency" (PDF p.78) gives quarterly averages of 18.5006 (Q1), 18.2816 (Q2), 17.6499 (Q3) and 17.1228 (Q4). Their mean is also 17.8887.
- The Namibia dollar is pegged one to one to the South African rand, so this is also the rand rate.

Doubt: the bulletin's "Key economic indicators" table (PDF p.12, printed p.10) prints "Namibia Dollar per US Dollar (period average)" as 15.9, 16.9, 18.6, 18.8 and 16.6 for 2021-2025, with the footnote "Exchange rate is the average for the twelve months of 2025". These values do not match the monthly averages of the same bulletin (2025: 17.89; 2021: about 14.8). They look like end-of-period rates. I did not use them.

## 2. Taxes and levies on electricity in 2025

**The published tariffs exclude VAT.**

- City of Windhoek schedules approved by the ECB (valid from 07/2024 and from 08/2025), notes page: "4 The published tariffs EXCLUDE VAT"; "7 Supply to residential account holders is zero rated for VAT purposes"; "8 Supply to non-residential account holders is rated at 15% for VAT purposes". Files `ECB/tariffs/Windhoek-2024-Rev.pdf` (p.7) and `ECB/tariffs/CoW-2025.pdf` (p.6).
- NamPower schedules list the ECB levy and the NEF levy as separate lines. They say nothing on VAT.

**VAT: 15%; household electricity is zero-rated.**

- Value-Added Tax Act 10 of 2000, section 6(1): tax "calculated at the rate of 15 per cent on the value of the supply or import" (as substituted by Act 6 of 2002). Annotated statute by the Legal Assistance Centre, PDF p.22. URL: https://www.lac.org.na/laws/annoSTAT/Value-Added%20Tax%20Act%2010%20of%202000.pdf. Saved as `LAW/Value-Added_Tax_Act_10_of_2000_annotated_LAC.pdf`. The annotation covers amendments up to Act 5 of 2024.
- Same Act, section 9 and Schedule III "Zero-rated Supplies", paragraph 2(w): "a supply of electricity, water, refuse removal and sewerage to a residential account". PDF p.94.
- So a Windhoek household pays no VAT on electricity. Businesses and industry pay 15% on top of the tariff.

**ECB levy: 2.12 Namibian cents per kWh (N$0.0212/kWh).**

- Government Notice No. 80 of 2019, "Imposition of levy on electricity: Electricity Act, 2007", made under section 13(1) of the Electricity Act, 2007 (Act 4 of 2007). Government Gazette No. 6884, 26 April 2019, Schedule paragraph 2. It applies to electricity supplied by NamPower as transmission licensee (measured where it leaves the transmission system) and by embedded generators. Payable to the Electricity Control Board.
- URL: https://www.lac.org.na/laws/2019/6884.pdf. Saved as `LAW/GG6884_2019.pdf`.
- It repealed Government Notice 118 of 2018. The earlier notice GN 165 of 2013 (1.5 cents per kWh) is saved as `LAW/GG5228_2013.pdf` for the record.
- The rate of N$0.0212/kWh appears as "ECB levy" in every 2024/25 and 2025/26 ECB-approved tariff schedule used here.

**NEF levy: N$0.0160/kWh (1.60 cents per kWh).**

- The rate appears as "NEF levy" in every 2024/25 and 2025/26 ECB-approved schedule (for example `ECB/tariffs/CoW-2025.pdf` and `ECB/tariffs/NamPower-TOU-Tariffs-2025.pdf`). The Ministry of Mines and Energy's National Energy Fund pamphlet also lists "Electricity levy 0.016" (Internet Archive copy of https://mme.gov.na/files/publications/d18_NEF%20pamnphlet.pdf, saved as `LAW/MME_NEF_pamphlet_wayback2024.pdf`, p.2; undated).
- Legal basis: the levy is imposed for the benefit of the National Energy Fund under section 19(1)(b) of the Petroleum Products and Energy Act, 1990 (Act 13 of 1990). The last notice I found is Government Notice No. 225 of 2014 (Government Gazette No. 5606), which set **1.08** cents per kWh on electricity supplied by NamPower to customers in Namibia. URL: https://www.lac.org.na/laws/2014/5606.pdf, saved as `LAW/GG5606_2014.pdf`.
- I did not find the notice that raised the rate to 1.60 cents. The 1.60 rate in force in 2025 is therefore cited from the ECB schedules, not from the Gazette.

**Local Authority surcharge (Windhoek): N$0.12/kWh.**

- Listed as "Local Authority Surcharge N$/kWh 0.1200" for every City of Windhoek category in the ECB schedules valid from 07/2024 and 08/2025. The 2023/24 schedule (`ECB/tariffs/CoW-2023.pdf`) had no such line: residential prepaid was 2.44 N$/kWh, which equals the 2024/25 energy charge (2.32) plus the surcharge (0.12). The ECB Integrated Annual Report 2025 lists a "Local Authority surcharge 0.1400" in its illustrative end-user tariff build-up (PDF p.42); that is a national illustration, not the Windhoek rate.
- Its legal basis was not found in a published document. The ECB pricing rulebook (`ECB/tariffs/Tariff-Guide-and-Rulebook-2026.pdf`) only shows "LA Surcharge" as an energy-based revenue item.

## 3. Summary for the explorer

- Rate: 17.8887 NAD/USD (2025 average of monthly averages, Bank of Namibia Table IV.J, source SARB).
- Household (Windhoek, residential prepaid, 300 kWh a month): energy charge 2.32 N$/kWh to 31 July 2025 and 2.37 N$/kWh from 1 August 2025, plus Local Authority surcharge 0.12, ECB levy 0.0212 and NEF levy 0.0160 N$/kWh. No VAT (zero-rated).
  - All-in per kWh: 2.4772 N$ (January-July) and 2.5272 N$ (August-December), sums computed.
  - At 17.8887 NAD/USD: about 0.138 and 0.141 USD/kWh.
- Industry: tariffs exclude VAT; VAT of 15% applies to non-residential supply. The ECB and NEF levies apply on top.
