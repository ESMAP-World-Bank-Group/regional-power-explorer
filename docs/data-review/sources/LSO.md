# Lesotho: official electricity statistics 2015-2025

**Decisions in the explorer (22 December 2026), where they differ from the text below:**

- Peak: LEWA's series by fiscal year. Capacity stays Ember (close to LEWA's 74.7 and 104.7 MW).
- Tariff: before VAT, the 10% rate not being confirmed from an official text (USD 0.1077); industrial HV energy charge (USD 0.0186). Exchange rate: the rand average from SARB daily rates (17.88), the loti being at par.


Reviewed on 2026-12-22 for lot 6. Public documents only. All saved copies are under `data-source/raw/LSO/` in the repo.

## 1. Summary

| Block | Coverage | Source | Status |
|---|---|---|---|
| Generation, calendar | 2015-2024 (Muela, monthly); solar 2023-2024 | LHDA monthly table "Electricity Sales from LHDA to LEC"; Bureau of Statistics (BOS) Energy Reports 2016-2024 | Complete. Muela is the only large plant. Small LEC plants (under 2.5 GWh a year) not in the CSV |
| Generation, fiscal year | FY 2014/15 to 2020/21 (LEC purchases from Muela) | BOS annex tables (source LEC) | Purchases, not generation. Used in the balance |
| Capacity | FY 2015/16 to 2024/25 | LEWA (regulator) annual reports | Complete. 74.7 MW to 2022/23, 104.7 MW from 2023/24 |
| Balance | calendar 2015-2024; FY 2015/16 to 2024/25 | BOS (LHDA and LEC data); LEWA | Calendar: no consumption except 2024. FY: split by source only to 2020/21 |
| Trade by partner | calendar totals 2015-2024; by partner calendar 2022-2024 and FY 2014/15 to 2020/21 | BOS (LEC data); LHDA for exports; Eskom mirror | Partner = contract counterparty (Eskom, EDM). EDM power reaches Lesotho through South Africa |
| Peak | FY 2015/16 to 2024/25; calendar 2015-2024 | LEWA; LHDA; BOS (LEC) | Three series that do not agree. LEWA's is the regulator's |
| Tariffs 2025 | full year (two tariff years) | LEWA approved LEC charges for 2024/25 and 2025/26 | Complete. Exclude VAT, include two levies |
| FX and taxes | 2025 | Central Bank of Lesotho; ACCA tax tables | No CBL annual average; VAT 10% from a secondary source. See `LSO_fx_tax.md` |

**Main findings.**

- **Ember's 2023 and 2024 hydro (0 GWh) is wrong.** 'Muela generated 470.6 GWh in 2023 and 383.3 GWh in 2024 (LHDA). The plant stopped only from October 2024 to April 2025, for planned maintenance of the Lesotho Highlands Water Project transfer tunnel. As a result Ember's 2023 and 2024 demand (479 and 636 GWh) is 50% and 38% below national supply, which was 956 GWh in 2023 and 1,019 GWh in 2024 (generation plus imports minus exports, computed).
- **Ember 2015-2022 hydro matches LHDA closely**, except 2017 (Ember 540, LHDA 501.0) and 2016 (520 against 507.7).
- **Ember's net imports match the national import totals**, except 2019 (540 against 509.3; an earlier BOS edition printed 529.3) and 2022 (430 against 507.7).
- **Solar.** The 30 MW Ha Ramarothole plant started in late 2023. LEC bought 9.55 GWh from it in November and December 2023 and 54.9 GWh in 2024. Ember shows 29 GWh for 2023.
- **Comtrade is not usable for Lesotho.** It reports only four years (2017-2020). Its 2017 total (633.7 GWh) is 64% above the national figure (386.9). Its Mozambique flows (216.8 GWh in 2017) are about twice what LEC bought from EDM (about 98-99 GWh a year). In 2019 it has Mozambique only. The years with zero are unreported, not zero.
- **Imports have grown.** They were 260.6 GWh in 2015 and 581.0 GWh in 2024. Most come from Eskom (535.3 GWh in 2024) and a smaller part from EDM (45.7 GWh in 2024). Exports are tiny: surplus 'Muela energy sold to Eskom, 0.1 GWh in 2024.

## 2. Definitions and scope

**Generation (calendar, LHDA).** The Lesotho Highlands Development Authority (LHDA) publishes a monthly table of its 'Muela hydropower station (72 MW) since August 1998. Columns: "Lesotho Load (MWh)", "Energy Gen. (MWh)", "Energy to LEC (MWh)", "Total Energy Export (MWh)", "Lesotho Peak (MW)", "Muela Peak (MW)", "Max Demand to LEC (MW)", and revenue. Each year has a total row. I use "Energy Gen.". The table does not say whether it is gross or sent out. Energy to LEC plus exports equals generation within 0.1%. BOS reproduces the same annual values (source line "Lesotho Highlands Development Authority").

- 2019: October and November are printed as 0 in every column. The source gives no reason. LEC's purchases from 'Muela in FY 2019/20 (389.14 GWh) equal the sum of the months shown, so these look like real zero months.
- 2024: October to December are 0 because the plant was shut. LEWA: "No generation was recorded from October 2024 to March 2025. This was due to a planned maintenance of the water transfer tunnel" (Annual Report 2024/25, PDF p.46). BOS 2024: "Electricity generation stopped in September 2024 due to planned maintenance by LHDA".
- 2025: the table shows zero for January to April (the shutdown lasted longer than planned: "technical challenges resulted in failure to resume operations as planned", LEWA 2024/25, PDF p.40), then May 7.7, June 50.8 and July 57.4 GWh, then zero from August. The file seems not yet updated after July 2025. I left 2025 out of the CSV.

**Scope of generation.** 'Muela is owned by LHDA and sells all its output to the Lesotho Electricity Company (LEC) or, when LEC cannot take it, to Eskom. Other plants:

- LEC's mini plants: Mantšonyane hydro (2 MW) and Semonkong hydro-diesel (0.18 MW hydro, 0.5 MW diesel). BOS gives 1.67 GWh for Mantšonyane and 0.72 GWh for Semonkong in 2017 (2017 Energy Report, Table 2), and 0.74 and 0.74 GWh in 2018 (2019 Energy Report, Table 3). They are not in the CSV.
- Ha Ramarothole solar PV (30 MW), owned by the Lesotho Electricity Generation Company (LEGCO), from late 2023. BOS gives LEC's purchases from it (CSV) and the plant's monthly output only as chart labels.
- Moshoeshoe I airport solar (0.28 MW) and OnePower solar mini-grids (0.43 GWh in 2023). Not in the CSV.
- No captive industrial plants are reported. Lesotho has no mines or smelters with their own plants in these sources.

**Imports and exports.** BOS gives calendar totals from LHDA and LEC data. LEC buys from Eskom (South Africa) and EDM (Mozambique). Lesotho's grid connects only to South Africa: LEC "buys electricity from 'Muela Hydro-power station (LHDA), Eskom and EDM through a 132kV and 88kV networks", and Qacha's Nek is fed from Matatiele in South Africa at 22 kV (BOS 2024, section 3.2). EDM energy therefore crosses South Africa. Press reports say EDM delivers to the South African border and the power is wheeled over Eskom's lines; no LEWA, LEC or BOS document I found describes the wheeling. In the CSV the partner is the contract counterparty. Exports are surplus 'Muela energy sold to Eskom.

**Balance.** Calendar: generation ('Muela, plus Ramarothole purchases in 2023-2024), imports and exports. LEC sales by calendar year are published only for 2024 (870.95 GWh). Fiscal year (April-March): LEC purchases by source to FY 2020/21 (BOS, from LEC), LEC sales (LEWA), LEC distribution losses (BOS, from LEC). From FY 2021/22 only total purchases and total sales are published (LEWA).

**Capacity.** LEWA "Installed capacity (MW)" at the end of each fiscal year. 74.7 MW = 'Muela 72 + Mantšonyane 2 + Semonkong 0.4 + airport solar 0.28. From 2023/24 it adds Ha Ramarothole 30 MW, giving 104.7 MW. The 2014/15 to 2016/17 editions printed 72 MW (Muela only) for the same years.

**Peak.** Three published series:

- LEWA "Maximum Demand (MW)", by fiscal year: "the total Maximum Demand of the country", compared with installed capacity to show the import need. Date not given. Not stated whether gross or net, or whether load shedding is included.
- BOS "Yearly Peak Demand" by fiscal year, source line "Lesotho Electricity Company". It is lower than LEWA's every year (for example 170 MW against 196.41 MW in 2019/20).
- LHDA "Lesotho Peak (MW)", monthly. Its scope is not stated. The matching "Lesotho Load" energy (781 GWh in 2017) is below LEC's purchases (about 890 GWh), so it may not cover the whole LEC system.

**Fiscal years.** LEC, LEWA and BOS tables of purchases, sales and peaks use April-March. LHDA and the BOS import totals use calendar years. I did not convert any fiscal year.

## 3. Sources

### 3.1 LHDA

- "Electricity Sales from LHDA to LEC", monthly table with annual totals, August 1998 to December 2025, 7 pages. URL https://lhda.org.ls/Uploads/documents/royalties/AllSales/ElectricityBilledToLEC.pdf. Saved as `LHDA/AllSales_ElectricityBilledToLEC.pdf`. Annual rows: 2015 PDF p.4; 2016-2019 p.5; 2020-2024 p.6; 2025 p.7.
- An older, transposed version of the same table: https://www.lhda.org.ls/Uploads/documents/royalties/ElectricityBilledToLEC.pdf, saved as `LHDA/royalties_ElectricityBilledToLEC.pdf`. Not used.
- LHDA Annual Financial Statements FY24, saved as `LHDA/LHDA_Annual_Financial_Statements_FY24.pdf`. Not used.

### 3.2 Bureau of Statistics (BOS), Energy Reports

Listed on https://www.bos.gov.ls/publications.htm (only the 2024 edition is linked; the others were found at the same address pattern). Saved under `BOS/`.

| Edition | URL | Used |
|---|---|---|
| 2016 Energy Report | https://www.bos.gov.ls/Bos_Reports/Environment%20and%20Energy/2016_Energy_Report.pdf | Table 2 imports and exports 2012-2016, PDF p.9 (printed p.6); purchases chart 2012/13-2016/17, PDF p.8 |
| 2017 Energy Report | .../2017_Energy_Report.pdf | Figure 1 generation (chart labels), PDF p.5 (printed p.2); Table 2 generation by plant 2017, PDF p.7 (printed p.4); Table 3 imports and exports 2013-2017, PDF p.9 (printed p.6) |
| 2019 Energy Report | .../2019_Energy_Report.pdf | Table 3 monthly generation by plant 2018, PDF p.8 (printed p.4); Table 4 imports and exports 2014-2018, PDF p.10 (printed p.6); Figure 6 peaks, PDF p.16 (printed p.12) |
| 2020 Energy Report | .../2020_Energy_Report.pdf | Table 2 imports and exports 2015-2019, PDF p.8 (printed p.4); Annex Table 3 purchases FY 2015/16-2019/20, PDF p.20 (printed p.16); Annex Table 4 losses; Annex Table 6 peaks, PDF p.21 (printed p.17) |
| 2021 Energy Report | .../2021_Energy_Report.pdf | Table 2 imports and exports 2017-2021, PDF p.9 (printed p.5); Annex Table 1 generation 2017-2021 and Annex Table 2 purchases FY 2016/17-2020/21, PDF p.22 (printed p.18); Annex Tables 6 (losses) and 8 (peaks), PDF p.23 (printed p.19) |
| 2022 Energy Report | .../2022_Energy_Report.pdf | Table 3 purchases by month 2022, PDF p.12 (printed p.7); Table 4 imports and exports by month 2022, PDF p.13 (printed p.8); Figure 7 peaks, PDF p.18 (printed p.13); Annex Tables 13, 20, 22, PDF pp.25-30 (printed pp.20-25) |
| 2023 Energy Report | .../2023_Energy_Report.pdf | Table 1 capacity, PDF p.6; Figure 2 generation 2019-2023, PDF p.8 (printed p.4); Table 4 purchases by month 2023, PDF pp.10-11 (printed pp.6-7); Table 5 imports and exports by month 2023, PDF p.11 (printed p.7); Figure 11 monthly peaks 2023, PDF p.17 (printed p.13) |
| 2024 Energy Report | https://www.bos.gov.ls/Bos_Reports/Environment%20and%20Energy/2024_Energy_Report.zip (PDF in `BOS/unzipped/`) | Figure 2 generation 2020-2024, PDF p.6 (printed p.3); Figure 3 Ramarothole, PDF p.7 (printed p.4); Table 1 purchases by month 2024, PDF p.10 (printed p.7); Table 2 imports and exports by month 2024 and Figure 6, PDF p.11 (printed p.8); Table 3 consumption 2024, PDF p.13 (printed p.10) |

Also saved: BOS Foreign Trade Statistics Reports 2024 and 2025 (`BOS/Foreign_Trade_Statistics_Report_202x.zip`), not used.

### 3.3 LEWA (regulator), annual reports and tariff documents

Listed on https://www.lewa.org.ls/annual-reports/ (pages 1-3), https://www.lewa.org.ls/approved-electricity-tariffs-charges/ and https://www.lewa.org.ls/tariffs-determinations/. Download pattern `https://www.lewa.org.ls/download/<slug>/?wpdmdl=<id>`. Saved under `LEWA/`.

| Document | Used |
|---|---|
| Annual Report 2014/15 | Table 13 LEC purchases and sales, PDF p.40 (printed p.38); Table 14 maximum demand, PDF p.41 (printed p.39) |
| Annual Report 2015/16 | Tables 6-7, PDF p.42 |
| Annual Report 2016/17 | Tables 10-11, PDF p.45 (printed p.34) |
| Annual Report 2017/18 | Tables 10-11, PDF p.46 (printed p.29) |
| Annual Report 2018/19 | Text only (peak 177.31 MW); no purchases table |
| Annual Report 2019/20 | Tables 8-9, PDF p.28 (printed p.18); lifeline block rule, PDF p.19 (printed p.9) and p.25 (printed p.15) |
| Annual Report 2020/21 | Tables 4-5, PDF p.21 (printed p.20); Table 12, PDF p.28 (printed p.27) |
| Annual Report 2021/22 | Table 7, PDF p.34 (printed p.32); Table 9, PDF p.40 (printed p.38) |
| Annual Report 2022/23 | Tables 7-8, PDF p.21 (printed p.11); plant list, PDF p.20 |
| Annual Report 2023/24 | Tables 14-15, PDF p.35 (printed p.25); plant list, PDF p.34 (printed p.24) |
| Annual Report 2024/25 | Tables 8-9 tariffs, PDF p.31 (printed p.21); plant list and tunnel shutdown, PDF p.40 (printed p.30); Tables 19-20, PDF p.41 (printed p.31); 'Muela section, PDF pp.45-47; Table 27 consumption, PDF p.57 (printed p.47) |
| "LEC Energy and Maximum Demand Charges for the Financial Years 2024/25 and 2025/26" (1 page) | Tariffs, PDF p.1 |
| "Approved 2022/23 Electricity Charges"; "LEC approved 21/22" | Cross-checks only |
| LEWA determination of LEC's MYT application 2023/24-2025/26 | Image only (46 pages); not used |
| LEC 2023/24-2025/26 MYT application (zip) | Opened the spreadsheets (forecasts only); not used. A macro-enabled workbook in it was not opened |

### 3.4 Other

- Eskom sales to Lesotho (mirror): rows taken from the South Africa review (`ZAF_trade.csv`), Eskom integrated reports 2016 and 2021 and performance report 2026, saved under `data-source/raw/ZAF/Eskom/`.
- SAPP Coordination Centre utility statistics (net imports of LEC): rows taken from the SAPP review (`sapp_flows.csv`), saved under `data-source/raw/SAPP/`.
- Central Bank of Lesotho, ACCA tax tables: see `LSO_fx_tax.md`.

## 4. The series

### 4.1 Generation, calendar (GWh), `LSO_generation.csv`

| Year | Hydro ('Muela, LHDA) | Solar (Ramarothole, bought by LEC) | Ember hydro | Ember solar |
|---|---|---|---|---|
| 2015 | 532.2 | | 530 | 1 |
| 2016 | 507.7 | | 520 | 1 |
| 2017 | 501.0 | | 540 | 1 |
| 2018 | 515.8 | | 520 | 1 |
| 2019 | 391.7 | | 390 | 1 |
| 2020 | 426.3 | | 430 | 1 |
| 2021 | 531.4 | | 530 | 1 |
| 2022 | 480.3 | | 480 | 1 |
| 2023 | 470.6 | 9.55 (Nov-Dec) | 0 | 29 |
| 2024 | 383.3 (no output Oct-Dec) | 54.9 | 0 | 56 |

The 'Muela series is one source and one basis for all years.

### 4.2 Capacity (MW, installed, end of fiscal year), `LSO_capacity.csv`

| FY | Total | Hydro | Solar | Oil | Ember (calendar year of FY start) |
|---|---|---|---|---|---|
| 2015/16 to 2021/22 | 74.7 | (74) | (0.28) | (0.4) | hydro 70, solar 0 |
| 2022/23 | 74.7 | 74 | 0.28 | 0.4 | hydro 70, solar 0 |
| 2023/24 | 104.7 | 74 | 30.3 | 0.4 | hydro 70, solar 30 |
| 2024/25 | 104.7 | 74 | 30.28 | 0.4 | hydro 80, solar 30 |

The split is printed only from the 2022/23 edition; in brackets for earlier years it is implied by the same 74.7 MW total but not printed. A 20 MW NEO 1 solar plant has a conditional licence and is not built.

### 4.3 Balance

Calendar (GWh), `LSO_balance.csv`:

| Year | Generation | Imports | Exports | Supply (gen + imp - exp, computed) | Consumption |
|---|---|---|---|---|---|
| 2015 | 532.2 | 260.6 | 4.4 | 788.4 | |
| 2016 | 507.7 | 372.6 | 2.6 | 877.7 | |
| 2017 | 501.0 | 386.9 | 0.8 | 887.1 | |
| 2018 | 515.8 | 396.7 | 2.9 | 909.6 | |
| 2019 | 391.7 | 509.3 | 0.9 | 900.1 | |
| 2020 | 426.3 | 441.8 | 0.5 | 867.7 | |
| 2021 | 531.4 | 426.8 | 1.2 | 957.1 | |
| 2022 | 480.3 | 507.7 | 0.7 | 987.2 | |
| 2023 | 480.2 (incl. 9.55 solar) | 475.8 | 0.05 | 956.0 | |
| 2024 | 438.2 (incl. 54.9 solar) | 581.0 | 0.1 | 1,019.1 | 871.0 |

Fiscal year (GWh):

| FY | 'Muela | Eskom | EDM | Total purchases | LEC sales | Losses |
|---|---|---|---|---|---|---|
| 2014/15 | 515.15 | 229.29 | 41.93 | 786.36 | 680 | 121.77 |
| 2015/16 | 520.81 | 203.01 | 80.37 | 804.18 | 699 | 112.77 |
| 2016/17 | 512.05 | 268.36 | 105.18 | 885.59 | 743.31 | 153.72 |
| 2017/18 | 518.28 | 275.83 | 98.06 | 892.17 | 778.24 | 119.22 |
| 2018/19 | 494.43 | 296.61 | 99.08 | 890.11 | 787.70 | 105.41 |
| 2019/20 | 389.14 | 429.82 | 99.51 | 918.47 | 807.05 | 119.34 |
| 2020/21 | 442.02 | 323.37 | 99.39 | 864.78 | 757.08 | 87.19 |
| 2021/22 | | | | 970.22 | 821.11 | |
| 2022/23 | | | | 989.29 | 860.18 | |
| 2023/24 | | | | 931.14 | 859.56 | |
| 2024/25 | | | | 1,022.13 | 884.75 | |

Purchases by source: BOS annex tables (LEC). Totals from 2021/22: LEWA 2024/25 Table 20; sales from 2021/22: LEWA Table 27. Losses: BOS (LEC "distribution losses"). The 2014/15 row is in the trade CSV only (the balance CSV starts in 2015).

### 4.4 Trade by partner (GWh), `LSO_trade.csv`

Calendar, by partner (LEC purchases; exports from LHDA):

| Year | Eskom (South Africa) | EDM (Mozambique) | Total imports | Exports to Eskom |
|---|---|---|---|---|
| 2015-2021 | not split | not split | see 4.3 | 4.4, 2.6, 0.8, 2.9, 0.9, 0.5, 1.2 |
| 2022 | 409.62 | 98.08 | 507.71 | 0.74 |
| 2023 | 389.84 | 86.01 | 475.85 | 0.05 |
| 2024 | 535.28 | 45.75 | 581.02 | 0.12 |

Fiscal year, by partner (LEC purchases) and Eskom's own records (mirror):

| FY | Eskom (LEC data) | Eskom sales to Lesotho (mirror) | EDM (LEC data) |
|---|---|---|---|
| 2014/15 | 229.29 | | 41.93 |
| 2015/16 | 203.01 | 205 | 80.37 |
| 2016/17 | 268.36 | 252 | 105.18 |
| 2017/18 | 275.83 | 276 | 98.06 |
| 2018/19 | 296.61 | 292 | 99.08 |
| 2019/20 | 429.82 | 426 | 99.51 |
| 2020/21 | 323.37 | 324 | 99.39 |
| 2021/22 | | 341 | |
| 2022/23 | | 416 | |
| 2023/24 | | 370 | |
| 2024/25 | | 794 | |

The mirror agrees within 2% wherever both exist, except 2016/17 (252 against 268.36, 6%). The trade CSV also carries SAPP's "net imports" for LEC (175 GWh in 2014/15, 294.39 in 2017/18, then repeated). They are far below LEC's own figures and several years are copies; I flagged them.

### 4.5 Peak (MW), `LSO_peak.csv`

| Year | LEWA, FY maximum demand | BOS (LEC), FY peak | LHDA, calendar "Lesotho Peak" (month) |
|---|---|---|---|
| 2014 | (149, 2014/15 edition) | 144.12 | |
| 2015 | 152.98 | 154.2 | 137.9 (Jul) |
| 2016 | 161.84 | 161 | 145.1 (Jul) |
| 2017 | 166.91 | 154 | 142.9 (Jun-Jul) |
| 2018 | 177.31 | 160 | 149.6 (Jul) |
| 2019 | 196.41 | 170 | 153.3 (Jun-Jul) |
| 2020 | 180.57 | 170 | 150.7 (Jul) |
| 2021 | 203.48 | 172.15 | 160.7 (Jul) |
| 2022 | 222.12 | | 179.4 (Jun) |
| 2023 | 209.62 | | 180.2 (Jul) |
| 2024 | 244.86 | | 189.3 (Jul) |

FY rows are April of the year shown to March of the next. LEWA's series is the regulator's and the longest. SAPP's tables give LEC peaks of 140-170 MW for the same years (see `sapp_peaks.csv`).

### 4.6 Tariffs, 2025 (`LSO_tariffs.csv`, M = LSL)

| Customer | Band | 1 Jan-31 Mar 2025 (FY 2024/25) | 1 Apr-31 Dec 2025 (FY 2025/26) |
|---|---|---|---|
| Domestic, block 1 (lifeline) | first 30 kWh of the month | 0.8898 M/kWh | 0.9304 M/kWh |
| Domestic, block 2 | above 30 kWh | 1.9056 M/kWh | 2.0816 M/kWh |
| Industrial HV | energy, all kWh | 0.3150 M/kWh | 0.3393 M/kWh |
| Industrial HV | maximum demand (left out) | 356.0204 M/kVA | 390.3003 M/kVA |

- A household using 300 kWh pays 30 kWh at the lifeline rate and 270 kWh at the domestic rate (LEWA 2019/20: the lifeline "applies to the first 30kWh consumed by all domestic customers in a month"). Most households are prepaid; the same rates apply.
- Rates include the customer levy (M0.0423/kWh) and the rural electrification levy (M0.0350/kWh for domestic, M0.0200/kWh for large customers). They exclude VAT.
- The tariffs are LEWA's multi-year determination for 2023/24 to 2025/26 (2023/24 kept the 2022/23 rates). The April 2025 step was applied: press reports of April 2025 quote a domestic rate of M2.08/kWh from 1 April 2025 (for example https://publiceyenews.com/2025/04/08/rights-group-slams-unjust-electricity-tariff-hike/, not saved). LEWA rejected a further LEC application for 2025/26 (Annual Report 2024/25, PDF p.30).
- No industrial category other than HV and LV exists. Industrial HV is the large-customer tariff.

## 5. Comparison with the explorer

### 5.1 Generation and demand (Ember, calendar, GWh)

| Year | Ember hydro | LHDA 'Muela | Ember demand | National supply (computed) | Difference |
|---|---|---|---|---|---|
| 2015 | 530 | 532.2 | 791 | 788.4 | +3 |
| 2016 | 520 | 507.7 | 891 | 877.7 | +13 |
| 2017 | 540 | 501.0 | 931 | 887.1 | +44 |
| 2018 | 520 | 515.8 | 911 | 909.6 | +1 |
| 2019 | 390 | 391.7 | 931 | 900.1 | +31 |
| 2020 | 430 | 426.3 | 871 | 867.7 | +3 |
| 2021 | 530 | 531.4 | 961 | 957.1 | +4 |
| 2022 | 480 | 480.3 | 911 | 987.2 | -76 |
| 2023 | 0 | 470.6 | 479 | 956.0 | -477 |
| 2024 | 0 | 383.3 | 636 | 1,019.1 | -383 |

Explanations, where the sources allow:

- 2023-2024: Ember has no hydro. LHDA, BOS and LEWA all report 'Muela output. This is the main error for Lesotho.
- 2017: Ember hydro is 39 GWh above LHDA. No source gives 540.
- 2019: Ember net imports are 540 GWh; BOS printed 529.3 GWh in its 2020 edition and 509.3 GWh in the 2021 and 2023 editions.
- 2022: Ember net imports are 430 GWh, but BOS (LEC purchases by month) gives 507.7 GWh.
- Ember solar of 1 GWh a year to 2022 matches the small airport plant (0.28 MW) and mini-grids; it is not reported in GWh by any Lesotho source.

### 5.2 Capacity

- Ember hydro 70 MW (80 MW in 2024) against LEWA's 74 MW (72 'Muela + 2 Mantšonyane). No source gives 80 MW.
- Ember solar 30 MW from 2023 matches Ha Ramarothole.
- Ember's total (100 MW in 2023, 110 MW in 2024) against LEWA's 104.7 MW.

### 5.3 Trade (Comtrade, calendar, GWh)

| Year | Comtrade South Africa | Comtrade Mozambique | Comtrade total | National total (BOS) | Eskom (LEC) | EDM (LEC) |
|---|---|---|---|---|---|---|
| 2015 | 0 | 0 | 0 | 260.6 | | |
| 2016 | 0 | 0 | 0 | 372.6 | | |
| 2017 | 416.9 | 216.8 | 633.7 | 386.9 | 275.8 (FY 17/18) | 98.1 (FY 17/18) |
| 2018 | 393.2 | 120.5 | 513.7 | 396.7 | 296.6 (FY 18/19) | 99.1 (FY 18/19) |
| 2019 | 0 | 134.9 | 134.9 | 509.3 | 429.8 (FY 19/20) | 99.5 (FY 19/20) |
| 2020 | 434.9 | 36.0 | 470.9 | 441.8 | 323.4 (FY 20/21) | 99.4 (FY 20/21) |
| 2021 | 0 | 0 | 0 | 426.8 | | |
| 2022 | 0 | 0 | 0 | 507.7 | 409.6 | 98.1 |
| 2023 | 0 | 0 | 0 | 475.8 | 389.8 | 86.0 |

- Comtrade's zeros are years with no report, not zero trade.
- 2017-2018: Comtrade is 30-64% above the national totals. The Mozambique figures are 1.2 to 2.2 times EDM's sales to LEC, and the South Africa figures are 1.3 to 1.5 times Eskom's. The earlier pass suggested EDM power wheeled through South Africa was counted twice. The numbers do not show a clean double count (Comtrade South Africa minus Eskom is 140 GWh in 2017, not 98). I cannot explain the gap from the sources.
- 2019 and 2020 are incomplete (one partner missing in each).
- Exports: Comtrade has none; LHDA reports 0.05 to 4.4 GWh a year to Eskom.

## 6. Open doubts

1. **LEWA's fiscal-year purchase tables are internally inconsistent.** In the 2019/20 and 2020/21 editions the local and import columns do not add to the totals (for example 2018/19: 496.5 + 340 against 890.11). The 2016/17 table prints 855.61 in the table and 882.12 in the text; the BOS sources add to 885.59. For 2019/20, LEWA gives 902.09 and 905.45 GWh, BOS 918.47. I used the BOS tables (source LEC), whose rows add up.
2. **Three peak series.** LEWA's maximum demand differs from BOS's LEC series by -1 to +31 MW and is 15-56 MW above LHDA's "Lesotho Peak". None states its definition. LEWA's is the regulator's and is the one to show.
3. **Scope of LHDA's "Lesotho Load" and "Lesotho Peak".** The load (for example 781 GWh in 2017) is about 88% of LEC purchases. It may exclude areas fed directly from Eskom (Qacha's Nek). Not stated.
4. **2019 'Muela zeros in October and November** have no stated reason.
5. **2025 'Muela data are incomplete** in the LHDA file (zeros after July 2025). The plant restarted in May 2025.
6. **Eskom's mirror for FY 2024/25 (794 GWh)** looks high. LEC bought 1,022 GWh in total that year, and 'Muela supplied about 262 GWh (April-September 2024) and Ramarothole about 55 GWh. That leaves about 705 GWh for Eskom and EDM together. Eskom's figure may include energy wheeled for others or a different period; not checked.
7. **EDM wheeling.** No official Lesotho document describes how EDM energy reaches Lesotho. Press reports say it is wheeled over Eskom's network.
8. **VAT on electricity** (10%) rests on an ACCA summary, not on the law. The Revenue Services Lesotho site timed out.
9. **Exchange rate.** The CBL publishes no 2025 annual average. The rand average (17.89, CBE) is the practical value.

## 7. Sources tried without result

- LEC annual reports: the LEC "Annual Reports" page (https://lec.co.ls/annual-reports/) lists no annual report, only resettlement reports. LEC's 2022 financial statements and its 2023-2024 newsletter are image-only PDFs (`LEC/`).
- BOS Energy Reports 2015 and 2018: not found at the address pattern used for the other years (HTTP 404). The 2024 edition is the only one linked from the BOS site.
- LEWA Annual Report 2018/19: no LEC purchases table.
- LEWA determination of LEC's 2023/24-2025/26 application: image-only PDF.
- Revenue Services Lesotho (rsl.org.ls) VAT, FAQ and legislation pages: timed out; its 2026 public notice on zero rating returned HTTP 404. LesLII copy of the VAT Act: HTTP 403.
- Central Bank of Lesotho: no 2025 annual report online; NSDP page on opendataforafrica.org: HTTP 403.
- Official confirmation that EDM energy is wheeled through South Africa: none found.

## Exchange rate and taxes (tariff)


All sources accessed 2026-12-22. Saved copies are under `data-source/raw/LSO/` in the repo.

## 1. Exchange rate, calendar 2025

**The Central Bank of Lesotho (CBL) publishes no 2025 annual average that I could find.** It publishes month-end rates and quarterly averages. I did not compute an average from them.

The loti is pegged to the rand one to one under the Common Monetary Area. The CBL itself describes "Lesotho's fixed exchange rate regime" and a policy rate set "to sustain the exchange rate peg" (CBL, Monetary Policy Statement, 27 March 2026, PDF pp.2-3, `CBL/CBL_Monetary_Policy_Statement_27_March_2026_Final.pdf`). Its quarterly reviews write "The rand, hence, loti". So any rand per dollar average applies to the loti.

**Recommended value: 17.89 LSL per USD** (the rand average), taken from the Central Bank of Eswatini (see `SWZ_fx_tax.md`: 17.89 E/USD, calendar average 2025). The South Africa review computes 17.88 from SARB daily rates, and the Bank of Namibia's monthly averages give 17.8887. These are all the same currency peg. This is not a CBL figure. Say so if it is used.

What the CBL publishes for 2025 (saved as `lso/LSO_fx_cbl_2025.csv` in the lot 6 folder):

- Quarterly averages, loti per US dollar:
  - Q3 2025: 17.65. CBL, "Quarterly Economic Review, September 2025" (QIII 2025), section "Exchange Rates", PDF p.13: "It particularly appreciated by, 3.5 per cent to the average of 17.65 against the US dollar". URL https://centralbank.org.ls/wp-content/uploads/QIII-2025-Quarterly-Economic-Review-1.pdf, saved as `CBL/QIII-2025-Quarterly-Economic-Review-1.pdf`.
  - Q4 2025: 17.13. CBL, "Quarterly Review, December 2025" (Q4 2025), section "Exchange Rates", PDF p.13: "It appreciated by 2.9 per cent against the US dollar to record 17.13". URL https://centralbank.org.ls/wp-content/uploads/Q4-2025-Quarterly-Review.pdf, saved as `CBL/Q4-2025-Quarterly-Review.pdf`.
  - Q1 and Q2 2025: only percentage changes are given (Q1: the rand "depreciated by 3.4 per cent against the US dollar"; Q2: "appreciated by 1.1 per cent"). Files `CBL/QI-2025-Quarterly-Review-2.pdf` (PDF p.12) and `CBL/QII-2025-Quarterly-Economic-Review-1.pdf` (PDF p.13).
- Month-end rates, appendix "Key Economic Indicators", row "Exchange Rates (Monthly End Period) USD":
  - January to April 2025: 18.5173, 18.5100, 18.2695, 18.9095. CBL "Monthly Economic Review, April 2025", PDF p.12, https://centralbank.org.ls/wp-content/uploads/2025-CBL-April-Monthly-Economic-Review.pdf. The January value equals the December 2024 value, which looks like a carry-over.
  - May to December 2025: 17.8902, 17.7516, 17.7498, 17.7236, 17.2607, 17.3156, 17.1666, 16.6080. CBL "Monthly Economic Review, December 2025", PDF p.12, https://centralbank.org.ls/wp-content/uploads/2025-CBL-December-Monthly-Economic-Review.pdf.
  - These are end-of-month rates, not averages.

Tried without result: CBL Annual Report 2025 (not online; the corporate reports page lists the 2024 report and the 2025 financial statements only, `CBL/CBL-AFS-2025.pdf` is image-only); the CBL National Summary Data Page on opendataforafrica.org (HTTP 403).

## 2. Taxes and levies on electricity in 2025

**The approved LEC tariffs exclude VAT and include two levies.**

- LEWA, "Table 1: Approved LEC Energy Charges for the Financial Years 2024/25 and 2025/26", footnote: "The figures in Table 1 above exclude VAT". The column headers say the charges include "Customer and Rural Electrification levies". File `LEWA/LEC-Energy-and-Maximum-Demand-Charges-for-the-Financial-Years-2024-25-and-2025-26.pdf`, PDF p.1, https://www.lewa.org.ls/download/lec-energy-and-maximum-demand-charges-for-the-financial-years-2024-25-and-2025-26/?wpdmdl=21037.
- **Levies inside the energy charge** (same document, footnote 1; also LEWA Annual Report 2024/25, Table 8, footnote 6, PDF p.31):
  - customer levy: M0.0423/kWh (funds LEWA);
  - rural electrification levy: M0.0200/kWh for larger customers, M0.0350/kWh for others (households included).
  - Example: the 2024/25 domestic charge is M1.8283/kWh before levies and M1.9056/kWh with levies (LEWA Annual Report 2024/25, Table 8). The legal basis of the levies is the LEWA Act 2002 as amended; I did not open the Act.
- **VAT on electricity: 10% (not confirmed from the law).**
  - Standard VAT rate 15%; "Supplies of electricity 10%". Source: ACCA, "Advanced Taxation - Lesotho (FTX-LSO), Tax rates and allowances, June and December 2025 exams", PDF p.2, https://accaglobal.com/content/dam/acca/global/PDF-students/fia/ftx/examdocs/FTX-LSO-TT-2025.pdf, saved as `RSL/FTX-LSO-TT-2025.pdf`. This is an exam body's summary of the law, not an official source.
  - Legal basis: Value Added Tax Act 2001 (Act No. 9 of 2001) as amended. Electricity was taxed at 5%, then raised in steps from 2018 towards the standard rate (2018/19 Budget). I could not open the amending acts.
  - Revenue Services Lesotho (rsl.org.ls) VAT pages time out from this network; the saved page `RSL/rsl_node_113.html` describes VAT but gives no rates. The LesLII copy of the Act returned HTTP 403.
- So a household bill is the energy charge (levies included) plus VAT, most likely at 10%.

## 3. Summary for the explorer

- Tariffs: LEWA-approved LEC energy charges in M/kWh, levies included, VAT excluded.
- VAT: 10% on electricity according to a secondary source; the legal text was not found online. Flag it.
- Exchange rate: no CBL annual average for 2025. Use the rand average (17.89 per USD, Central Bank of Eswatini) and say so.
