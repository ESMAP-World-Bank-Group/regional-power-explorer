# Eswatini: official electricity statistics 2015-2025

**Decisions in the explorer (22 December 2026), where they differ from the text below:**

- Generation from 2016-17 (ESERA's national table). Imports from Eskom for 2024-25 and 2025-26 from Eskom's own sales. Capacity stays Ember.
- Tariff: S1 domestic with the levy, no VAT (USD 0.1368). No industry figure: T2 is time-of-use only.
- 2017-18 Eskom purchases: EEC's 818.5 GWh, consistent with ESERA's total (ESERA's Tariff Order gives 838.8, Eskom 839). In 2024-25 and 2025-26, EDM's purchases are inside other.


Reviewed on 2026-12-22 for lot 6. Public documents only. All saved copies are under `data-source/raw/SWZ/` in the repo.

## 1. Summary

| Block | Coverage | Source | Status |
|---|---|---|---|
| Generation by fuel, national | FY 2016/17 to 2025/26 | ESERA (regulator) annual reports: EEC, RESCorp, USL, Wundersight; EEC station data for the hydro/solar split | Complete. Includes the sugar mills. Excludes rooftop and other exempted own-use plants |
| Generation, utility only | FY 2014/15, 2015/16 | EEC annual reports | Hydro only; no national figure for these years |
| Capacity | EEC stations FY 2014/15 to 2020/21; national FY 2021/22 and 2022/23 | EEC key statistics; ESERA licensee tables | Partial for national scope |
| Balance | FY 2016/17 to 2025/26 national; FY 2014/15 to 2025/26 EEC system | ESERA; EEC | National consumption and losses not published |
| Trade by partner | FY 2014/15 to 2017/18 and 2021/22 to 2023/24 (Eskom, EDM, SAPP market); Eskom only 2018/19 to 2020/21; SAPP and BPC only 2024/25-2025/26 | EEC annual reports; ESERA tariff documents; Eskom mirror | Partner = contract counterparty. Totals for every year |
| Peak | FY 2014/15 to 2025/26 | EEC annual reports | Complete. 2023/24 and 2025/26 suppressed by load shedding (actual demand also given) |
| Tariffs 2025 | full year (two tariff years) | EEC published schedules (ESERA-approved) | Complete. Domestic exempt from VAT; industry pays 15% VAT |
| FX and taxes | 2025 | Central Bank of Eswatini; ERS | 17.89 E/USD. See `SWZ_fx_tax.md` |

All Eswatini sources use the fiscal year April to March. No calendar-year electricity series was found.

**Main findings.**

- **Ember does count the sugar mills, but too little.** The regulator gives sugar-mill (biomass) generation of 273 to 351 GWh a year from FY 2016/17 to 2025/26 (RESCorp plus USL). Ember's bioenergy is 200 to 240 GWh. So the earlier lead (EEC's 281 GWh below Ember because Ember counts the sugar mills) is only half the story: national generation is higher than Ember's in every year from 2016 to 2022 (for example 709.9 GWh in FY 2022/23 against Ember's 540 for 2022); in 2023 and 2024 Ember is 28 GWh higher because of its hydro.
- **Ember's hydro follows EEC's** for 2015-2019 within 4 GWh (calendar year y against FY y/y+1). From 2020 it drifts (2023: Ember 400 against 295 GWh in FY 2023/24 and 352 GWh in FY 2022/23).
- **Ember shows 20-40 GWh of coal a year.** The only coal plant found is USA Distillers (2.2 MW, own use, 5.08 MW in 2025/26). No source gives its output. ESERA's national totals do not include it.
- **Ember's net imports are close to the national imports** (Ember 900-1,080; ESERA 871-1,064 GWh a year).
- **Comtrade is not usable for Eswatini.** It covers 2019-2023 only. Its totals swing from 368 GWh (2022) to 2,128 GWh (2021), against a steady 870-1,040 GWh of national imports. It lists Zimbabwe, which no Eswatini source names as a supplier. Its South Africa figure for 2021 (1,814 GWh) is 2.5 times Eskom's sales to Eswatini (713 GWh).
- **Peak demand** rose from 226.25 MW (FY 2014/15) to 248.34 MW recorded in February 2026, with an unsuppressed 258.34 MW.

## 2. Definitions and scope

**National generation (ESERA).** The regulator's table "Total Local Electricity Consumption" (later "Energy generation sources for local supply" and "Electricity generation sources and imports") gives, by fiscal year:

- EEC: the utility's hydro stations (Maguga, Ezulwini, Edwaleni, Maguduza) and, from 2020/21, the Lavumisa 10 MW solar plant;
- RESCorp: Royal Eswatini Sugar Corporation (Mhlume 18.5 MW and Simunye 37 MW biomass); "RES Corp and USA Distillers, however, use their generated electricity exclusively for own consumption" (2021/22 report);
- USL: Ubombo Sugar Limited (Big Bend), 41 MW biomass and 2.5 MW hydro; it uses most of its output and sells the rest to EEC (44.9 to 80.6 GWh a year). EEC adds that USL "is predominantly biomass with coal supplements when there is a need" (2018/19 report);
- Wundersight: a small solar IPP (about 0.1 GWh a year);
- total local production, total imports and total energy supplied.

It excludes "local generation from own-use generation facilities exempted" (rooftop and other embedded solar; 27.5 MW by March 2026) and USA Distillers (coal, own use). The ESERA rows for RESCorp and USL are the sugar mills' total generation, including their own use. Gross or net is not stated.

In the CSV: Bioenergy = RESCorp + USL (computed; USL's figure includes its small hydro unit). Hydro = EEC hydro stations. Solar = Lavumisa + Sigcineni pilot (EEC) + Wundersight. The EEC split comes from EEC's chart "Annual generation per station (GWh)" (bar labels, 2020/21-2024/25) and ESERA's compliance report (2025/26). Before 2020/21 EEC had only hydro output. EEC's Edwaleni diesel plant (9.5 MW, listed to 2018/19) shows no output in any year.

**EEC system.** EEC's "System Requirements (GWh) Sent Out" covers its own generation, imports and purchases from USL and Wundersight (Buckswood). "Units sold" are EEC sales. "System losses" are sent out minus sold. EEC's own "imports" figure changes scope: up to 2021/22 the key statistics give "Imported Power" (cross-border only) and USL separately; from 2022/23 the operations section's "total electricity imports" includes USL (for example 1,084.0 GWh in 2024/25 = 1,018.0 cross-border + 65.9 USL).

**Imports and partners.** EEC buys from Eskom (NTCSA from 2024), EDM, the SAPP markets (mostly the Day-Ahead Market) and, from 2024, Botswana Power Corporation (BPC). Partner = contract counterparty. Physical routes:

- Eskom: direct lines from South Africa.
- EDM: Eswatini has lines to Mozambique (EDM was suspended from mid-2015 to 2020/21: "imports from EDM continued to be temporarily suspended due to the escalation of prices").
- SAPP market: the seller is the market, not a country; the energy arrives over the South African or Mozambican links.
- BPC: no line to Botswana; the energy crosses South Africa.
- Transit: the MOTRACO 400 kV lines (South Africa to Mozambique through Eswatini, licensed by ESERA as a transmission company) carry power for the Mozal smelter. That flow is not in EEC's or ESERA's import figures, and Eskom's table of sales by country excludes wheeling.

No exports are reported.

**Peak.** EEC "system maximum demand", with the time of the year's peak. It is the load on the EEC grid. When the sugar mills are not generating they draw from the grid, so the peak includes them then: the 2025/26 peak was "recorded in February 2026 when Ubombo Sugar Limited (USL) and Royal Eswatini Sugar Corporation (RESC) were not producing but drawing power from the EEC grid". Gross or net is not stated. In 2023/24 and 2025/26 the recorded peak was suppressed by load shedding; EEC also gives the actual demand.

**Capacity.** EEC: installed capacity by station at fiscal year end. National: ESERA's table of generation licensees (and, for 2021/22, exempted own-use generation).

## 3. Sources

### 3.1 EEC (utility) annual reports

Listed on https://www.eec.co.sz/aboutus/reports/. URL pattern `https://www.eec.co.sz/aboutus/reports/docs/<file>`. Saved under `EEC/`.

| File (FY) | Used |
|---|---|
| `20142015.pdf` (2014/15) | Key Statistics PDF p.13; Technical Performance PDF p.14; "Table 1 Energy and Maximum Demand Table" (suppliers by month) PDF p.34 (printed p.32) |
| `20152016.pdf` (2015/16) | Key Statistics PDF p.15; Technical Performance PDF p.16; "Table 1 Monthly Electricity Usage and Demand" PDF p.34 |
| `20162017.pdf` (2016/17) | Key Statistics PDF p.11; Technical Performance PDF p.12; Table 1 PDF p.26 (printed p.26) |
| `20172018.pdf` (2017/18) | Key Statistics PDF p.13 (printed p.11); Technical Performance PDF p.14 (printed p.12); Table 1 PDF p.31 (printed p.29) |
| `20182019.pdf` (2018/19) | Key Statistics PDF p.13; Technical Performance PDF p.14; Table 2 imports and local generation PDF p.33 |
| `20192020.pdf` (2019/20) | Key Statistics PDF p.13; Technical Performance PDF p.14; Table 2 and Table 3 "Annual System Demand Trend" PDF p.36 |
| `20202021.pdf` (2020/21) | Key Statistics PDF p.13; Technical Performance PDF p.14 |
| `EEC_IAR22.pdf` (2021/22) | Key statistics PDF p.13 (printed p.9); Technical information PDF p.14 (printed p.10); station chart PDF p.44 |
| `EEC_IAR23.pdf` (2022/23) | Operations PDF pp.39-41 (peak, sent out, SAPP trade); financial review PDF p.62 |
| `EEC_IAR24.pdf` (2023/24) | Operations PDF p.34 (printed p.31); sales PDF p.44; financial review PDF p.69 (printed p.66) |
| `EEC_IAR25.pdf` (2024/25) | Operations PDF pp.31-35 (printed pp.27-31): SAPP and BPC, generation, station chart, monthly demand, 13-year peak table; sales PDF p.42; financial review PDF p.82 |
| `EEC_IAR26.pdf` (2025/26) | Operations PDF pp.46-47; sales PDF p.54; financial review PDF p.96 |

Tariff pages: https://www.eec.co.sz/domestic/tariffs/ and https://www.eec.co.sz/commercial/tariffs/ (live copies `web/eec_*_tariffs.html`) and Internet Archive captures of 11 July 2024, 11 December 2024 and 9 July 2025 (`web/wayback_*`).

### 3.2 ESERA (regulator)

Listed on https://www.esera.org.sz/media/publications/index.php?Annual and https://www.esera.org.sz/tariffs/decisions/. Saved under `ESERA/`.

| Document | Used |
|---|---|
| Annual Report FY 2020/21 (`ESERA Annual Report 2022_compressed.pdf`) | Table 6, PDF p.27 (printed p.26): 2016/17 to 2020/21 |
| 2021/22 Annual Report (`ESERA_Annual_Report_FY22_Final.pdf`) | Licensee capacity table PDF p.26; Table 8, PDF p.27 |
| 2022/23 Annual Report | Table 3 (capacity) PDF p.23; Table 4 PDF p.24 |
| 2023/24 Annual Report (`Annual Report_2024_compressed.pdf`) | Table 6 PDF p.25; import shares PDF p.26 |
| 2024/25 Annual Report | Licences (PDF p.23); text only for supply |
| Annual Report April 2025 - March 2026 | Table 4 PDF p.22 (printed p.20); Table 10 embedded generation PDF p.27 (printed p.25) |
| Annual Electricity Compliance Reports 2024-25 and 2025-26 | Table 7 generation by station, PDF p.14 |
| Tariff Order 2025 | Table 8 PDF p.19; Table 35 PDF p.71; Table 37 PDF p.72 |
| Tariff Decision, February 2023 | purchase mix table (2021/22 actuals) PDF p.24 |
| EEC "Tariff 2025/2026 and 2026/2027 Application Write Up" (on ESERA's site) | Table 9 "Purchases Units Summary" PDF p.34 |
| Tariff Order 2026; Tariff Decision February 2021; 2020 decision (`1580735856.pdf`); other compliance reports | Read; not used for values |

### 3.3 Other

- Central Bank of Eswatini, Quarterly Reviews December 2025 and March 2026 (`CBE/`). See `SWZ_fx_tax.md`.
- Eswatini Revenue Service: VAT pages and the VAT Act 2011 (`ERS/`). See `SWZ_fx_tax.md`.
- Eskom sales to Eswatini (mirror): rows taken from the South Africa review (`ZAF_trade.csv`), saved under `data-source/raw/ZAF/Eskom/`.
- SAPP utility statistics (net imports of SEC/EEC): rows taken from the SAPP review (`sapp_flows.csv`).

## 4. The series

### 4.1 Generation, national (GWh, FY April-March), `SWZ_generation.csv`

| FY | Bioenergy (RESCorp + USL) | Hydro (EEC) | Solar (EEC + Wundersight) | Total local production | Ember (calendar year of FY start): bio / hydro / solar / coal / total |
|---|---|---|---|---|---|
| 2014/15 | | 231.0 (EEC only) | | | |
| 2015/16 | | 123.3 (EEC only) | | | 240 / 120 / 0 / 20 / 380 |
| 2016/17 | 273.0 | 119.0 | 0.13 | 392.0 | 210 / 120 / 0 / 30 / 360 |
| 2017/18 | 283.0 | 207.0 | 0.1 | 492.0 | 200 / 210 / 0 / 20 / 430 |
| 2018/19 | 310.0 | 266.0 | 0.14 | 576.0 | 200 / 270 / 2 / 20 / 492 |
| 2019/20 | 307.5 | 227.3 | 0.13 | 534.9 | 220 / 230 / 3 / 40 / 493 |
| 2020/21 | 350.9 | 256.6 | 8.0 | 615.3 | 240 / 230 / 3 / 20 / 493 |
| 2021/22 | 321.5 | 282.4 | 20.6 | 624.5 | 200 / 260 / 11 / 20 / 491 |
| 2022/23 | 335.9 | 352.5 | 21.5 | 709.9 | 200 / 300 / 20 / 20 / 540 |
| 2023/24 | 315.3 | 295.3 | 21.6 | 632.3 | 210 / 400 / 30 / 20 / 660 |
| 2024/25 | 314.0 | 258.1 | 22.5 | 594.6 | 210 / 350 / 43 / 20 / 623 |
| 2025/26 | 298.8 | 323.6 | 21.6 | 644.4 | |

- Sugar mills separately (ESERA): RESCorp 125, 118, 133, 126.9, 141.8, 138.7, 144.8, 141.2, 139.4, 129.5 GWh; USL 148, 165, 177, 180.6, 209.1, 182.8, 191.1, 174.1, 174.6, 169.3 GWh (FY 2016/17 to 2025/26).
- Hydro plus solar differs from ESERA's EEC row by up to 0.2 GWh in 2020/21-2024/25, because the split uses EEC's rounded chart labels.
- The series is consistent from 2016/17: each value is from the latest ESERA edition that covers it. Revisions: 2020/21 USL 190.3 then 209.1; 2023/24 total 629.9 then 632.3.
- ESERA's compliance report for 2024/25 gives RESCorp's two plants only 34.8 GWh, against 139.4 GWh in the annual report. I used the annual report.

### 4.2 Capacity (MW, installed, fiscal year end), `SWZ_capacity.csv`

| FY | EEC hydro | EEC diesel | EEC solar | National total (ESERA) |
|---|---|---|---|---|
| 2014/15 to 2017/18 | 60.1 | 9.5 | | |
| 2018/19 | 60.3 | 9.5 | | |
| 2019/20 | 60.3 | | | |
| 2020/21 | 60.5 | | 10.0 | |
| 2021/22 | (60.4, ESERA) | | (10.0) | 196.5: biomass 106.5, hydro 60.4, solar 27.4 (incl. 17.3 own-use), coal 2.2 |
| 2022/23 | (60.4) | | (10.0) | 203.0: biomass 106.5, hydro 63.4, solar 30.9 (incl. 20.8 own-use), other 2.2 |

Later years: EEC's 2024 report gives 70.1 MW for EEC; ESERA's compliance reports list EEC 70.6 MW and RESCorp 55.5 MW (126.1 MW). Ember: hydro 60, bioenergy 110, oil 10, solar 0 to 30 MW. Ember's 10 MW of oil matches the old Edwaleni diesel plant, which EEC stopped listing after 2018/19. Ember's solar of 30 MW from 2023 is close to ESERA's licensed plus exempted solar.

### 4.3 Balance (GWh, FY)

National (ESERA), `SWZ_balance.csv`:

| FY | Local generation | Imports | Total supplied | Ember demand (calendar year of FY start) |
|---|---|---|---|---|
| 2016/17 | 392.0 | 1,064 | 1,456 | 1,420 |
| 2017/18 | 492.0 | 1,000.0 | 1,492 | 1,450 |
| 2018/19 | 576.0 | 958.0 | 1,534 | 1,432 |
| 2019/20 | 534.9 | 1,038.0 | 1,572.9 | 1,533 |
| 2020/21 | 615.3 | 914.4 | 1,529.7 | 1,403 |
| 2021/22 | 624.5 | 901.5 | 1,526.0 | 1,391 |
| 2022/23 | 709.9 | 870.6 | 1,580.7 | 1,460 |
| 2023/24 | 632.3 | 982.0 | 1,614.3 | 1,700 |
| 2024/25 | 594.6 | 1,018.0 | 1,612.7 | 1,663 |
| 2025/26 | 644.4 | 994.1 | 1,638.5 | |

EEC system (utility only):

| FY | EEC generation | EEC cross-border imports | USL purchases | Sent out | Units sold | Losses (sent out minus sold) |
|---|---|---|---|---|---|---|
| 2014/15 | 231.0 | 978.0 | 44.9 | 1,255.4 | 1,074.4 | 181.0 (14.4%) |
| 2015/16 | 123.3 | 1,077.1 | 55.6 | 1,256.0 | 1,084.1 | 171.9 (13.7%) |
| 2016/17 | 119.0 | 1,047.8 | 52.2 | 1,234.0 | 1,058.4 | 175.6 (14.2%) |
| 2017/18 | 208.0 | 1,020.1 | 60.1 | 1,289.9 | 1,094.7 | 195.2 (14.9%) |
| 2018/19 | 266.1 | 941.7 | 60.4 | 1,259.9 | 1,105.2 | 154.7 (12.68%) |
| 2019/20 | 227.3 | 1,027.6 | 65.2 | 1,319.4 | 1,143.4 | 176.0 (13.25%) |
| 2020/21 | 264.3 | 914.4 | 80.6 | 1,258.3 | 1,113.0 | 145.3 (11.51%) |
| 2021/22 | 302.9 | 902 | 59 | 1,273.9 | 1,123.6 | 150.3 (13.4%) |
| 2022/23 | 373.9 | | 63.6 | 1,298 | 1,129 | 169 |
| 2023/24 | 316.9 | | 61.4 | 1,360 | 1,172.9 | 187.1 |
| 2024/25 | 280.6 | | 65.9 | 1,366 | 1,180.8 | 185.2 (13.54%) |
| 2025/26 | 345.1 | | | 1,378 | 1,194.75 | 183.3 |

Each FY is taken from its own year's report. Later editions revise several values (see doubts).

### 4.4 Trade by partner (GWh, FY), `SWZ_trade.csv`

| FY | Eskom (South Africa) | EDM (Mozambique) | SAPP market | BPC (Botswana) | Total (ESERA) | Eskom mirror |
|---|---|---|---|---|---|---|
| 2014/15 | 868.4 | 80.4 | 15.8 | | 978.0 (EEC) | |
| 2015/16 | 1,042.1 | 22.7 | 13.3 | | 1,077.1 (EEC) | 1,044 |
| 2016/17 | 968.3 | 0 | 77.7 | | 1,064 | 986 |
| 2017/18 | 818.5 | 0 | 182.3 | | 1,000.0 | 839 |
| 2018/19 | 766.5 | | | | 958.0 | 766 |
| 2019/20 | 1,010.9 | | | | 1,038.0 | 1,011 |
| 2020/21 | 677.0 | | | | 914.4 | 677 |
| 2021/22 | 713.2 | 130.5 | 76.6 | | 901.5 | 713 |
| 2022/23 | 609.0 | 129.1 | 120.1 | | 870.6 | 609 |
| 2023/24 | 709.6 | 132.8 | 139.6 | | 982.0 | 710 |
| 2024/25 | | | 49.4 | 46.7 | 1,018.0 | 871 |
| 2025/26 | | | 113.1 | 23.2 | 994.1 | |

- Eskom 2018/19 to 2020/21 and 2023/24: ESERA Tariff Order 2025, Table 37 (actual purchases). They match Eskom's own sales to Eswatini exactly from 2018/19. For 2016/17 and 2017/18, EEC's monthly tables are 2-3% below Eskom's figures.
- EDM and SAPP for 2018/19 to 2020/21 are published only as percentage shares, which I did not convert.
- 2024/25: EEC gives supplier shares only in a chart (Eskom 64%). Eskom's own figure is 871 GWh.
- SAPP's tables give SEC/EEC net imports of 889 (2014/15), 1,045.98 (2016/17), 840.87 (2017/18) and 926.0 GWh (2018/19), with later years copied. They are in the CSV as regional rows, flagged.

### 4.5 Peak (MW, FY), `SWZ_peak.csv`

| FY | System maximum demand | When |
|---|---|---|
| 2014/15 | 226.25 | February 2015 |
| 2015/16 | 220.12 | April 2015 |
| 2016/17 | 231.99 | February 2017 |
| 2017/18 | 236.06 | January 2018 |
| 2018/19 | 237.58 | |
| 2019/20 | 245.12 | 3 February 2020 (given as 245.17 MW in the 2023 report) |
| 2020/21 | 232.92 | |
| 2021/22 | 233.949 | |
| 2022/23 | 239.783 | 30 January 2023, 19:30 |
| 2023/24 | 245.52 (actual 252.52) | 6 March 2024, 19:30 |
| 2024/25 | 244.60 | March 2025, 19:00 (printed "11 March 2024") |
| 2025/26 | 248.34 (actual 258.34) | February 2026 |

Source: EEC 2025 report, 13-year table (PDF p.35), with dates from each year's report.

### 4.6 Tariffs, 2025 (`SWZ_tariffs.csv`, E = SZL)

| Customer | Band | 1 Jan-31 Mar 2025 (FY 2024/25) | 1 Apr-31 Dec 2025 (FY 2025/26) |
|---|---|---|---|
| S1 Domestic | all kWh (applies at 300 kWh) | 2.3266 E/kWh | 2.4871 E/kWh |
| S10 Life Line (optional) | 0-75 / 76-100 / above 100 kWh | 1.3959 / 2.3266 / 5.1185 | 1.4797 / 2.4871 / 5.4716 |
| T2 TOU at MV (large customers) | high season: peak / standard / off-peak | 5.6741 / 1.7389 / 1.1376 | 6.0628 / 1.8580 / 1.2156 |
| T2 TOU at MV | low season: peak / standard / off-peak | 1.9882 / 1.4122 / 1.1376 | 2.1244 / 1.5090 / 1.2156 |
| T2 TOU at MV (left out) | facility E/month; demand E/kVA; access E/kVA | 2,639.14; 200.45; 66.50 | 2,771.63; 214.18; 69.84 |

- A household using 300 kWh pays the S1 rate on all units. The S10 lifeline is for small users: above 100 kWh its premium rate is 2.2 times the domestic rate, so a 300 kWh household stays on S1. There is no fixed charge on S1.
- Rates include the 2.5% Rural Electrification Access Fund levy and exclude VAT. Domestic supply is VAT-exempt; T2 customers add 15% VAT.
- Rates change on 1 April each year. The FY 2025/26 schedule rose about 7% (S1 +6.9%). ESERA's Tariff Order 2025 announces a 14.67% average increase for 2025/26, but EEC's 2026 report refers to "the 8% tariff increase approved by the Regulator (ESERA) for the 2025/26 financial year". The schedule in force is EEC's published one; the approving decision that matches it was not found as a separate document.

## 5. Comparison with the explorer

### 5.1 Generation (Ember, calendar, against FY starting the same year)

The bases differ (calendar against April-March), so only large gaps matter.

- **Bioenergy:** Ember 200-240 GWh; ESERA 273-351 GWh (RESCorp + USL). Ember is 63-136 GWh low every year. Ember seems to include the sugar mills only in part.
- **Hydro:** close to EEC for 2015-2019 (Ember 120, 120, 210, 270, 230 against 123.3, 119.0, 207.0, 266.0, 227.3). From 2020 it diverges: Ember 230, 260, 300, 400, 350 against 256.6, 282.4, 352.5, 295.3, 258.1. Ember's 2023 value (400) is above every EEC figure; the closest is FY 2022/23 (352.5 GWh hydro, 373.9 GWh EEC total).
- **Coal:** Ember 20-40 GWh every year. No source reports coal-fired output. The only coal unit is USA Distillers (own use, 2.2 MW, later 5.08 MW thermal); USL may burn coal as a supplement, inside its biomass figure.
- **Solar:** Ember 2-43 GWh from 2018. EEC and Wundersight give 0.1 GWh to 2019/20, then 8-22.5 GWh. Ember's higher 2023-2024 values (30, 43) may include rooftop solar, which ESERA excludes.
- **Total:** Ember is 32-170 GWh below ESERA from 2016 to 2022 (for example 2022: 540 against 709.9) and 28 GWh above in 2023 and 2024.

### 5.2 Demand

Ember demand is 2-3% below ESERA's total supplied in 2016, 2017 and 2019, 7-9% below in 2018 and 2020-2022, and 3-5% above in 2023-2024. Part of this is the calendar/fiscal mismatch.

### 5.3 Capacity

Ember's hydro (60) and bioenergy (110) match ESERA's licensee table (60.4 and 106.5). Ember keeps 10 MW of oil to 2024; EEC stopped listing the Edwaleni diesel plant after 2018/19.

### 5.4 Trade (Comtrade, calendar, against FY national)

| Year | Comtrade South Africa | Comtrade Zimbabwe | Comtrade Mozambique | Comtrade total | National imports (FY starting) | Eskom (FY) | EDM (FY) |
|---|---|---|---|---|---|---|---|
| 2015-2018 | 0 | 0 | 0 | 0 | 1,077.1 to 958.0 | | |
| 2019 | 1,157.8 | 53.8 | 28.9 | 1,240.5 | 1,038.0 | 1,010.9 | |
| 2020 | 1,208.7 | 173.5 | 67.5 | 1,449.7 | 914.4 | 677.0 | |
| 2021 | 1,814.3 | 89.3 | 224.7 | 2,128.3 | 901.5 | 713.2 | 130.5 |
| 2022 | 300.2 | 27.2 | 40.5 | 367.9 | 870.6 | 609.0 | 129.1 |
| 2023 | 609.3 | 45.4 | 107.1 | 761.8 | 982.0 | 709.6 | 132.8 |

- 2015-2018 zeros are unreported years, not zero trade.
- 2020-2021: Comtrade totals are 1.6 and 2.4 times national imports. 2022-2023: they are 42% and 78% of national imports. No pattern.
- Zimbabwe: no Eswatini source names ZESA as a supplier. It could be SAPP market purchases attributed to the selling country, but no source says so.
- A possible reason for the high 2020-2021 values is the MOTRACO transit (Mozal's supply crossing Eswatini). That is not confirmed.

## 6. Open doubts

1. **Fiscal years only.** No calendar-year series exists. EEC's monthly demand tables give monthly sent-out energy for some years (2014/15 to 2017/18 by supplier, 2024/25 total), but not every year.
2. **EEC figures are revised between editions without explanation.** Examples: 2016/17 sent out 1,234.0 then 1,217.2; 2019/20 imports 1,027.6 then 1,043.8; 2021/22 sent out 1,273.9 then 1,326. The 2020/21 and 2022 editions shift some older columns by one year. I used each year's own report.
3. **EEC's "imports"** includes the domestic USL purchases from 2022/23 in some sections and not in others.
4. **DAM purchases in 2023/24:** ESERA Tariff Order 2025, Table 35 prints 13,553 MWh; the EEC application and its own total give 139,553 MWh. I used 139,553.
5. **RESCorp output:** ESERA's compliance report (34.8 GWh in 2024/25; 114.0 GWh in 2025/26) disagrees with its annual report (139.4 and 129.5 GWh).
6. **Coal:** Ember's 20-40 GWh of coal has no source.
7. **2025/26 tariff increase:** 14.67% in ESERA's Tariff Order 2025, 8% in EEC's 2026 report, about 7% in the published schedule.
8. **Peak definition:** the EEC peak includes sugar-mill load only when the mills are not self-supplying. It is not a national peak including own generation.
9. **The 2024/25 peak date** is printed as 11 March 2024; the monthly table puts it in March 2025.

## 7. Sources tried without result

- Central Statistical Office (gov.sz): timed out. An AFREC diagnostic (https://au-afrec.org/sites/default/files/2026-04/DiagActionPlan-Eswatini.pdf, not saved) says the energy balance is compiled by the Ministry's Energy Department, not by the CSO.
- ESERA annual reports before FY 2020/21: not on the ESERA publications page.
- ESERA approved tariff schedule for 2025/26 as a table: the tariff orders give average increases and image pages only; the schedule used is EEC's.
- Legal Notice No. 270 of 2022 (VAT schedules): ERS file returned HTTP 404.
- Eswatini VAT Act on africa-laws.org and gazettes.africa: DNS failure and HTTP 401.
- Any publication of the sugar mills' generation other than ESERA's tables (RESCorp and USL reports): not found.

## Exchange rate and taxes (tariff)


All sources accessed 2026-12-22. Saved copies are under `data-source/raw/SWZ/` in the repo.

## 1. Exchange rate, calendar 2025

**17.89 SZL (emalangeni) per USD**, average of calendar year 2025.

- Source: Central Bank of Eswatini (CBE), "Quarterly Review, March 2026", Table 1 "Major Economic Indicators: 2019 - 2025", row "Exchange rate* (E/US Dollar)", column 2025. Footnote: "* Exchange rates are quoted at average periods for the calendar years." PDF p.7 (printed p.1).
- URL: https://www.centralbank.org.sz/wp-content/uploads/2021/04/March-2026-Quarterly-Review.pdf. Saved as `CBE/March-2026-Quarterly-Review.pdf`.
- Same row, earlier years: 2024 18.32; 2023 18.45; 2022 16.37 (16.38 in the December 2025 Review, which stops at 2024: `CBE/Quarterly-Review-December-2025-1.pdf`, PDF p.7).
- Quarterly cross-checks in the same reviews: Q4 2025 average E17.12 per US dollar (March 2026 Review, PDF p.21: "compared to the E17.12 recorded in the fourth quarter of 2025").

**Peg.** The lilangeni is pegged one to one to the South African rand within the Common Monetary Area. The CBE speaks of "the Lilangeni/Rand exchange rate" and of "our currency peg" (March 2026 Review, PDF p.35). So 17.89 is also the rand rate. The South Africa review computes 17.88 from SARB daily rates; the Bank of Namibia's monthly averages give 17.8887. The small differences are rounding and averaging methods.

## 2. Taxes and levies on electricity in 2025

**Published EEC tariffs include a 2.5% levy and exclude VAT.**

- EEC tariff pages, note under every table: "Tariff is inclusive of 2.5% levy (of the energy charge) for Rural Electrification Access Fund and exclusive of the Value Added Tax (VAT) applicable to all non-domestic customers." Captures of 11 July 2024, 11 December 2024 and 9 July 2025 (`web/wayback_*_eec_*_tariffs.html`), and the live pages (`web/eec_domestic_tariffs.html`, `web/eec_commercial_tariffs.html`).
- ESERA, "Tariff Order 2025", section 3, PDF p.26: the tariff increases "exclude the 2.5% Rural Electrification Access Fund levy and 15% Value Added Tax (VAT)". File `ESERA/Tariff Order 2025.pdf`.

**VAT: 15%; household electricity is exempt.**

- Rate: Eswatini Revenue Service (ERS), page "Eswatini VAT": VAT "is levied on most goods and services at the rate of 15%. The legal basis is the VAT Act 2011 supplemented by VAT Regulations". URL https://www.ers.org.sz/VAT/Eswatini, saved as `ERS/ers_vat_eswatini.html`. The Act itself (Value Added Tax Act, 2011, Act No. 12 of 2011) says in section 24(3) that "the rate of tax shall be as specified in the VAT Regulations" (PDF p.30, `ERS/ValueAddedTaxAct2011.pdf`, https://www.ers.org.sz/documents/ValueAddedTaxAct2011.pdf).
- Exemption: ERS page "Exempt Supplies of Goods & Services" lists "The supply of electricity for domestic consumption only". URL https://www.ers.org.sz/ExemptSupplies, saved as `ERS/ers_exemptsupplies.html`. The exemption is in the First Schedule to the Act as replaced by Legal Notice No. 270 of 2022; that notice's schedule file was not online (HTTP 404). Legal Notice No. 130 of 2025 (17 December 2025, `ERS/THE_VALUE_ADDED_TAX_ACT_LEGAL_NOTICE_30_OF_2025.pdf`) amends the schedules but does not touch electricity.
- Exempt means no VAT is charged on the domestic tariff (and EEC cannot reclaim input VAT on it). Industrial and commercial customers pay 15% VAT on top of the published rates.

**Other levies.** The 2.5% Rural Electrification Access Fund levy is already inside the energy charge. ESERA's licence fees are paid by EEC, not billed separately. I found no other per-kWh levy.

## 3. Summary for the explorer

- Tariffs: EEC energy charges in E/kWh, levy included, VAT excluded.
- Households: no VAT (exempt supply). Industry: add 15% VAT.
- Exchange rate: 17.89 E per USD, CBE calendar 2025 average.
