# Zimbabwe: official electricity statistics 2014-2025

**Decisions in the explorer (22 December 2026), where they differ from the text below:**

- Generation, demand and trade: ZERA 2018-2025 only. ZimStat's digest (2014-2022) is not spliced in: its 2018 split differs and it has no trade for 2015-2017. Capacity stays Ember. No peak is shown.
- Tariff: stepped prepaid at 300 kWh with the 6% levy, no VAT (USD 0.1678). No industry figure: the 11 kV tariff is time-of-use only.


All sources accessed 2026-12-22. Saved copies are under `data-source/raw/ZWE/` in the repo. Values are in GWh unless stated.

## 1. Summary

| Block | Coverage | Source | Status |
|---|---|---|---|
| Generation by fuel, calendar | 2018-2025 | Zimbabwe Energy Regulatory Authority (ZERA) annual reports, energy delivered by plant | Complete. Fuel totals are sums of plant rows. Own-use plants not included |
| Generation by station group | 2014-2020, 2022 | ZimStat Quarterly Digest of Statistics, Table 13.0 (data from ZESA) | Hwange, Kariba, other ZPC stations, IPPs. Differs from ZERA in 2018-2019 |
| Generation, total | 2019-2025 | ZimStat Index of Electricity Generation (all 12 months each year) | Totals only; station shares for single quarters |
| Capacity | about 2024; captive plants 2025 | National Energy Compact (Government, 2025); ZERA 2025 | No annual series found |
| Balance | 2018-2025 (ZERA); 2019-2025 (ZimStat) | ZERA; ZimStat | Two bases, given separately. Consumption only for some years |
| Trade by partner | 2018-2025 | ZERA energy-delivered tables | Complete by counterparty (Eskom, HCB, EDM, ZESCO, CEC, NamPower, SAPP market) |
| Peak | 2020 only (approximate) | ZERA Annual Report 2020 | No measured annual peak published |
| Tariffs 2025 | full year | ZETDC schedule "as at 1 December 2023", ZERA-approved | Complete. USD rates, paid in ZiG |
| FX and taxes | 2025 | RBZ daily releases (archived, Jan-Aug); VAT regulations | See `ZWE_fx_tax.md` |

**Main findings.**

- **Ember's 2023-2024 split between hydro and coal is wrong.** ZERA gives Kariba South 3,497 GWh in 2023 and 1,967 GWh in 2024, and coal (Hwange old and new units, small thermals, ZZEE) 4,491 and 7,728 GWh. Ember shows hydro 5,460 and 5,700 GWh and coal 4,380 and 4,400 GWh. Ember's 2024 hydro is almost three times the official figure, in the year Kariba's water allocation was cut to 16 billion m3.
- **Ember's totals are 9% (2024) to 25% (2023) above ZERA**, and 2019 is 13% above. 2018 and 2020-2022 are within 2-7%.
- **2025 is now available.** ZERA: 11,339.8 GWh delivered by plants in Zimbabwe (Kariba 3,336, Hwange 2,787, Hwange 7-8 4,694). ZimStat: 11,225.9 GWh. The lead's "11.2 TWh" is ZimStat's figure.
- **Trade is published by counterparty.** ZERA lists imports from Eskom, HCB, EDM, ZESCO (for Zimplats) and the SAPP market, and exports to NamPower, CEC, ZESCO and the SAPP market. Comtrade has no export to Zambia and no import from the SAPP market; its import totals are close to ZERA's in 2019 and 2021 but far below in 2022-2023.
- **Exports are ZPC sales, not transit.** ZERA labels the 2025 export rows "CEC (ZPC Exports)" and "NAMPOWER (ZPC Exports)"; ZimStat labels them "ZPC TUoS". Power wheeled across Zimbabwe for others (for example Eskom or EDM power bought by ZESCO) does not appear in ZERA's table. In 2025 Zimbabwe exported more than it imported in both sources (ZERA 1,372 against 1,130 GWh; ZimStat 1,208 against 1,163).
- **The lead "2024 imports 2,120 GWh (ZimStat) against 1,252 (ZERA)" is a gross-net confusion.** ZERA's 1,251.6 GWh is net (imports 2,100.9 minus exports 849.2). ZERA's gross imports, 2,100.9, are close to ZimStat's 2,119.7.

## 2. Definitions and scope

**Generation, ZERA.** "Energy delivered" (2018-2019: "energy supply" or "energy sources"; 2021-2022: "sources of energy") into the transmission system, by plant, from ZETDC's records. It is net of station use: it is the energy received by ZETDC, so it is sent out. Dema, a diesel peaking plant, shows small negative values (station use in idle years). The tables cover:

- ZPC's plants: Kariba South (hydro), Hwange units 1-6 ("Hwange") and units 7-8 ("Hesco", from 2023), and the small coal stations at Bulawayo, Munyati and Harare (mothballed in 2024);
- IPPs delivering to the grid: Nyangani Renewable Energy (NRE: Nyamingura, Pungwe A, B and C, Duru, Hauna, Tsanga B mini-hydros, and Riverside solar), Kupinga, Claremont, Odzi and GZ mini-hydros, the solar plants Centragrid, Solgas, Guruve and Richaw, Chisumbanje (Green Fuel's bagasse plant), Dema (diesel), Zimbabwe Zhongxin Electrical Energy (ZZEE, "coal-fired 50 MW", from 2022), and the mines Blanket and Zimplats (technology not stated in the tables).

Not included: the own-use output of captive plants (sugar estates Triangle and Hippo Valley, ferrochrome and other industrial plants: 375.3 MW in 2025, ZERA Table 20), rooftop and net-metered solar, mini-grids.

**Generation, ZimStat.** The Quarterly Digest (Table 13.0, "Electrical Energy Produced and Distributed", source ZESA) gives "Interconnected System, Generation Sent Out" by Hwange, Kariba, "Other Power Station" (ZPC's small coal stations) and IPPs. The Index of Electricity Generation (IEG, from 2019) gives monthly volumes "based on administrative data obtained from ZESA", by station for the latest quarter only. ZimStat's 2020-2022 totals equal ZERA's within 1-5 GWh; 2019 and 2023-2025 differ (see doubts).

**Fuel labels.** Hydro: Kariba and the mini-hydros. Coal: Hwange, Hesco, Bulawayo, Munyati, Harare, ZZEE. Solar: NRE Solar (Riverside), Centragrid, Solgas, Guruve, Richaw. Bioenergy: Chisumbanje. Oil & Other Fossil: Dema. Other: Blanket Mine and Zimplats SMC (technology not stated) and, in the ZimStat Digest, the IPPs as a group.

**Imports and exports (ZERA).** Rows by counterparty of ZETDC or ZPC contracts: Eskom, HCB (Cahora Bassa, "Schedule"), EDM, ZESCO (and "ZESCO-Zimplats", ZESCO's supply to the Zimplats mines), CEC, NamPower, EnPower and the SAPP Day Ahead Market (DAM). These are contract partners, not physical borders. Power from HCB and EDM enters at Songo-Bindura (Mozambique border); Eskom power can come through Botswana; NamPower's purchases flow through Zambia. Market (DAM) trades have no country.

**Wheeling.** ZimStat's Q4 2024 report labels exports "CEC (ZPC TUoS)", "Zesco (ZPC TUoS)" and "EnPower (ZPC TUoS)", meaning ZPC sales that pay ZETDC's transmission use-of-system charge. ZERA's 2025 table calls the same rows "ZPC Exports". The National Energy Compact sets transmission use-of-system charges "levied on energy wheeled through the grid" at 2.43 US cents/kWh. Neither source shows transit volumes for third parties. So the export figures are Zimbabwean sales; they do not include transit, as far as the sources show.

**Consumption.** ZERA: ZETDC "distribution sales" (2017, 2018 and 2020 only). ZimStat: "electricity distributed" to users by sector (domestic, mining, industry, agriculture, others), equal to ZESA's "energy used by major industrial divisions" (Digest Table 13.1). Losses: distribution losses 12.75% in 2018 and 14.21% in 2017 (ZERA 2018). No GWh.

**Calendar years.** ZERA, ZimStat and ZESA report by calendar year. ZimStat's monthly table covers all 12 months of 2019-2025.

## 3. Sources

### 3.1 ZERA annual reports (saved under `ZERA/`)

Listed on https://www.zera.co.zw/annual-reports/. URL pattern `https://www.zera.co.zw/wp-content/uploads/simple-file-list/Annual-Reports/<file>`.

| Report | File | Used |
|---|---|---|
| 2018 | `2018-Annual-Report.pdf` | ZPC sent out 2017-2018 (Table 16, PDF p.55); IPP production 2012-2018 (PDF p.56); losses and distribution sales (PDF p.60) |
| 2019 | `2019-Annual-Report.pdf` | Table 24 "Energy sources 2019 and 2018", PDF p.54; supply totals PDF p.53 |
| 2020 | `2020-Annual-Report.pdf` | Table 25 "2020 Energy supply by source", PDF p.57; peak statements PDF pp.7-8; sales PDF p.10 |
| 2021 | `2021-Annual-Report.pdf` | Table 23 "2021 Energy supply by source", PDF p.53; Table 24 "IPP Energy Production" 2017-2021, PDF p.54 |
| 2022 | `2022-Annual-Report.pdf` | Table 23 "Sources of Energy", PDF p.62 (printed p.58) |
| 2023 | `2023-Annual-Report.pdf` | Table 14 "Energy delivered by source", PDF pp.31-32; tariff history PDF p.9 |
| 2024 | `2024-Annual-Report.pdf` | Table 17 "Breakdown of energy delivered", PDF p.38; supply and demand statement PDF p.10; tariff PDF p.8 |
| 2025 | `ZERA-ANNUAL-REPORT_2025-final.pdf` | Table 19 "Energy delivered" (2025 and 2024), PDF p.54; Table 20 "Captive Power Plants", PDF p.55; tariff review section 6.2.1, PDF p.33 |

### 3.2 ZimStat (saved under `ZIMSTAT/`)

- **Index of Electricity Generation, 1st Quarter 2026**: https://www.zimstat.co.zw/wp-content/uploads/production/Energy/2026/Q1/IEG_Q1_2026.pdf, saved as `IEG_Q1_2026.pdf`. Appendix A, monthly GWh 2019 to Q1 2026, PDF p.9; Figure 1.3 (quarterly imports) PDF p.5; Figure 1.4 and annual exports table PDF p.6; Figure 1.5 (export partners) and Figure 1.6 with annual "distributed" table PDF p.7; station shares PDF p.5.
- **Index of Electricity Generation, 4th Quarter 2024** (`IEG_Q4_2024.pdf`, https://www.zimstat.co.zw/wp-content/uploads/production/Mining/2025/IEG_Q4_2024.pdf): station split PDF p.5; import shares PDF p.6; export partners PDF p.7.
- Q1 2025 and Q2 2025 reports, and the combined mining and electricity reports (`Index of Electricity Generation Q1 2025 dissemination.pdf`, `2025_Q2_Index_of_Electricity_Generation.pdf`, `Q1 2025 IMPandIEG.pdf`, `2025_Q2_IMP_IEG.pdf`, `IEG_AND_IMP_Q4_2024.pdf`), all listed on https://zimstat.co.zw/energy-statistics/: quarterly shares only.
- Older IEG reports from the Internet Archive (no longer on the site): `wayback_Index_of_Electricity_Production.pdf` (Q1 2023), `wayback_Index_Electricity_Production_4th_quarter_report.pdf` and `wayback_Q4_2023_IEG_dissemination.pdf` (Q4 2023: imports 2,040.5 GWh in 2023 and 2,303.6 in 2022; exports 339.6 in 2023).
- **Quarterly Digest of Statistics**, Table 13.0 (source ZESA), Internet Archive copies under `ZIMSTAT/digest/`: `wayback_Digest_Q4_2018.pdf` (annual 2014-2017 and monthly 2017-2018, PDF p.61; notes PDF p.82), `wayback_Digest_Q4_2021.xls` and `wayback_Digest_Q4_2022.xls` (sheet 13.0, annual 2018-2022 and monthly). Original URLs `https://www.zimstat.co.zw/wp-content/uploads/publications/Miscellenious/Digest/<year>/Digest_Q4_<year>.pdf` or `.xls`. The Q4 2015, 2016, 2017 and 2019 captures are truncated at 1 MB (`wayback_Digest_Q4_2015.pdf` and others); not used.

### 3.3 Tariffs (saved under `ZETDC/`)

- ZETDC, "Electricity tariffs - as at 1 December 2023", http://www.zetdc.co.zw/wp-content/uploads/2025/03/Tariff-for-ZIG-Billed-Customers-rvsd.pdf (linked from the notice "ZWL Billed Customers" on https://www.zetdc.co.zw/?page_id=4768), saved as `Tariff-for-ZIG-Billed-Customers-rvsd.pdf`. One page; domestic tariffs, industrial and commercial tariffs, notes on taxes.
- ZETDC, "Electricity tariffs (exporters/forex earners) - as at 20 October 2023", http://www.zetdc.co.zw/wp-content/uploads/2023/10/EXPORTERS-TARIFFS.pdf, saved as `EXPORTERS-TARIFFS.pdf`. Superseded; context only.
- ZERA Annual Report 2025, section 6.2.1, PDF p.33: "The utility has been operating based on a cost-reflective electricity tariff approved in December 2023 and between then and 2025, no further adjustments have been done. The approved average tariff of USc16.08/kWh...". ZERA Annual Report 2023, PDF p.9: 25% increase in October 2023 to an average of 13.28 US cents/kWh, then 21% on 1 December 2023 to 16.08.
- ZETDC page listings saved as `zetdc_page_4768.json` and others (WordPress API).

### 3.4 Other

- Government of Zimbabwe, "National Energy Compact for the Republic of Zimbabwe" (Mission 300, 2025), https://www.zera.co.zw/wp-content/uploads/simple-file-list/POLICIES/Zimbabwe-Energy-Compact.pdf, saved as `GOV/Zimbabwe-Energy-Compact.pdf`: capacity PDF p.19; regional trade PDF p.21; use-of-system charges PDF p.26; tariff build-up Annex IX PDF p.55.
- RBZ daily exchange rates 2025 (`RBZ/daily_2025/`) and ZIMRA / VAT regulations (`ZIMRA/`): see `ZWE_fx_tax.md`.
- Zambia mirror: ERB Energy Sector Report 2024 (saved under `data-source/raw/ZMB/ERB/`), section 4.4, PDF p.59.

## 4. The series

### 4.1 Generation (GWh), `ZWE_generation.csv`

**ZERA, energy delivered by plants in Zimbabwe (main series, 2018-2025):**

| Year | Hydro | of which Kariba | Coal | of which Hwange 1-6 / Hesco 7-8 | Solar | Bioenergy | Oil | Other | Total |
|---|---|---|---|---|---|---|---|---|---|
| 2018 | 5,516.7 | 5,377.3 | 3,661.4 | 3,425.8 / - | 0 | 29.4 | 0.2 | | 9,207.7 |
| 2019 | 4,165.9 | 4,095.6 | 3,350.2 | 3,138.1 / - | 4.7 | 5.0 | 0 | | 7,525.8 |
| 2020 | 3,798.5 | 3,707.0 | 2,477.3 | 2,356.4 / - | 5.0 | 10.7 | -0.5 | | 6,291.0 |
| 2021 | 5,935.9 | 5,813.7 | 2,507.8 | 2,307.9 / - | 8.9 | 0.2 | -0.2 | | 8,452.6 |
| 2022 | 5,891.4 | 5,757.1 | 2,921.2 | 2,559.7 / - | 15.5 | 3.3 | 0 | | 8,831.4 |
| 2023 | 3,606.0 | 3,496.9 | 4,491.3 | 2,334.1 / 1,832.2 | 15.9 | 0 | | | 8,113.2 |
| 2024 | 2,041.0 | 1,967.2 | 7,728.1 | 2,491.1 / 4,918.4 | 34.5 | | | 26.9 | 9,830.5 |
| 2025 | 3,482.5 | 3,336.3 | 7,789.2 | 2,787.2 / 4,693.5 | 67.0 | | | 1.1 | 11,339.8 |

Each year is from the report of that year or the next. The 2018-2019 tables list each NRE mini-hydro; from 2020 they are grouped as "NRE hydro". Coal includes ZZEE: 232.1 (2022), 266.0 (2023), 318.6 (2024), 308.5 GWh (2025).

**ZimStat Digest (ZESA), generation sent out (2014-2022):**

| Year | Kariba | Hwange + other ZPC stations | IPPs | Total |
|---|---|---|---|---|
| 2014 | 5,402.4 | 4,380.6 | 28.9 | 9,814.9 |
| 2015 | 4,938.3 | 4,530.5 | 53.1 | 9,521.9 |
| 2016 | 2,915.1 | 3,896.7 | 277.9 | 7,089.7 |
| 2017 | 3,849.2 | 3,367.4 | 179.5 | 7,396.1 |
| 2018 | 4,922.2 | 4,114.2 | 136.4 | 9,172.8 |
| 2019 | 4,074.4 | 3,449.5 | 20.3 | 7,544.2 |
| 2020 | 3,706.9 | 2,479.2 | 115.4 | 6,301.3 |
| 2021 | 5,142.5 | 2,725.5 | 130.9 | 8,326.7 (parts add to 7,998.9) |
| 2022 | 5,757.1 | 2,689.7 | 388.6 | 8,835.4 |

Hwange 2015 is printed "3 945." and Hwange 2019 "30224"; the CSV uses total minus the other columns (3,947.3 and 3,025.4). The 2017 "other stations" figure is printed "165.".

**ZimStat IEG totals:** 7,540.0 (2019), 6,292.5 (2020), 8,452.6 (2021), 8,835.7 (2022), 8,487.2 (2023), 9,755.1 (2024), 11,225.9 (2025). Each is the sum of 12 published months.

Station shares, single quarters (ZimStat): Q4 2023 Hwange 1,447.9 GWh (65.1%), Kariba 682.6 (30.7%), IPPs 4.2%; Q4 2024 Hwange 1,650.4 (72.4%), Kariba 516.6 (22.7%), IPPs 4.9%; Q1 2026 Hwange 1,647.4 (56.3%), Kariba 926.9 (31.7%), IPPs 12.0%.

### 4.2 Capacity (MW), `ZWE_capacity.csv`

- National Energy Compact (2025): national installed capacity, on-grid and off-grid, **2,962 MW**: large hydro 1,050 (Kariba South), coal 1,680, "small hydro, bagasse and solar IPPs" 232. ZPC's own plants: 2,640 MW (Kariba 1,050, Hwange 1-6 920, Hwange 7-8 670). "The dependable capacity is between 1,200MW and 1,600MW." No reference date; the compact labels the 1,282 MW of renewables "2024".
- ZERA 2025, Table 20: captive (own-use) plants 375.3 MW at the end of 2025: Triangle 30, Hippo Valley 44, Green Fuel 18.3 (bagasse), Manhize 50 ("thermal"), Zhongjin Heli 100, Prestige Massive Xintai 50, Maximind Sabi Star 15, Tanganda 4.4, Turkey Mine 4.4, Zimplats 35 (solar), Blanket mine 12.2, Bikita Solar 12.
- No year-by-year national capacity table was found.

### 4.3 Balance (GWh), `ZWE_balance.csv`

| Year | ZERA generation | ZERA imports | ZERA exports | ZERA net supply | ZimStat generation | ZimStat imports | ZimStat exports | ZimStat distributed |
|---|---|---|---|---|---|---|---|---|
| 2018 | 9,207.7 | 1,487.5 | 516.9 | 10,178.2 | | | | |
| 2019 | 7,525.8 | 1,654.6 | 461.4 | 8,719.1 | 7,540.0 | 1,811.7 | 461.4 | 6,721.1 |
| 2020 | 6,291.0 | 2,373.8 | 354.5 | 8,310.3 | 6,292.5 | 2,553.7 | 354.5 | 6,904.1 |
| 2021 | 8,452.6 | 2,190.7 | 450.2 | 10,193.08 | 8,452.6 | 2,194.5 | 450.2 | 8,406.1 |
| 2022 | 8,831.4 | 2,287.4 | 395.1 | 10,724.55 | 8,835.7 | 2,303.6 | 395.1 | 9,229.5 |
| 2023 | 8,113.2 | 2,131.1 | 130.3 | 10,096.1 | 8,487.2 | 2,040.5 | 348.9 | 8,549.8 |
| 2024 | 9,830.5 | 2,100.9 | 849.2 | 11,082.2 | 9,755.1 | 2,119.7 | 1,037.9 | 8,525.8 |
| 2025 | 11,339.8 | 1,129.7 | 1,372.1 | 11,097.4 | 11,225.9 | 1,163.0 | 1,207.7 | 8,843.3 |

ZERA consumption (ZETDC distribution sales): 7,687 (2017), 8,505 (2018) (ZERA 2018, PDF p.60), 7,751 (2019), 6,929 GWh (2020) (ZERA 2020, Table 31, PDF p.61). ZERA net supply is the printed 'Total Supply' or 'Net Supply' (generation plus imports minus exports). For 2022 it is the 2023 report's figure, which uses that report's 2022 generation of 8,832.30.

### 4.4 Trade by partner (GWh), `ZWE_trade.csv` (ZERA)

Imports:

| Year | Eskom (South Africa) | HCB (Mozambique) | EDM (Mozambique) | ZESCO / ZESCO-Zimplats (Zambia) | SAPP DAM | Total |
|---|---|---|---|---|---|---|
| 2018 | 1,034.5 | 436.0 | | 0 | 17.0 | 1,487.5 |
| 2019 | 898.7 | 519.8 | | 1.1 | 235.0 | 1,654.6 |
| 2020 | 1,735.0 | 577.2 | 0 | 0 | 61.6 | 2,373.8 |
| 2021 | 1,502.16 | 493.38 | 185.5 | 0 | 9.65 | 2,190.69 |
| 2022 | 1,064.65 | 468.23 | 330.41 | 354.19 | 69.9 | 2,287.38 |
| 2023 | 865.44 | 479.5 | 348.98 | 317.18 | 119.98 | 2,131.08 |
| 2024 | 882.0 | 449.6 | 368.0 | 369.0 | 32.3 | 2,100.9 |
| 2025 | 103.4 | 464.5 | 154.5 | 196.7 | 210.6 | 1,129.7 |

Exports:

| Year | NamPower (Namibia) | CEC (Zambia) | ZESCO (Zambia) | EnPower | SAPP DAM | Total |
|---|---|---|---|---|---|---|
| 2018 | 516.9 (with DAM) | | | | (with NamPower) | 516.9 |
| 2019 | 331.4 | | | | 129.9 | 461.4 (461.3) |
| 2020 | 330.2 | | | | 24.3 | 354.5 |
| 2021 | 424.84 | | | | 25.4 | 450.24 |
| 2022 | 384.46 | | | | 10.66 | 395.12 |
| 2023 | 130.19 | | | | 0.14 | 130.33 |
| 2024 | 373.4 | 305.0 | 117.1 | 30.9 | 22.8 | 849.2 |
| 2025 | 334.8 | 858.9 | 166.3 | 0 | 12.1 | 1,372.1 |

- "ZESCO-Zimplats" is power ZESCO sells to the Zimplats platinum mines in Zimbabwe. ERB (Zambia) records it as 14% of ZESCO's 2024 exports ("Zimbabwe Platinum mines in Zimbabwe through ZPC"), about 358 GWh against ZERA's 369.
- ZimStat's quarterly shares agree with these rows. For example, Q4 2024 imports: Eskom 47%, HCB 25%, EDM 18%; Q4 2024 exports: CEC 222.5 GWh (52.5%), NamPower 94.4 (22.3%), ZESCO 16.9%, EnPower 7.2%.

### 4.5 Peak (MW), `ZWE_peak.csv`

No measured annual peak is published by ZETDC, ZPC, ZERA or ZimStat in the documents found. The only statements:

- 2020: "The average maximum demand for the year was 1,560 MW" (ZERA 2020, PDF p.7) and "average power generation was around 1400MW against a peak demand of 1600MW" (PDF p.8).
- 2024: "average capacity of 1,300MW against a demand of 1,700MW" (ZERA 2024, PDF p.10). Not a peak; not in the CSV.
- National Energy Compact (2025): "peak demand of 2,000MW" (PDF p.19), undated and rounded. Not in the CSV.

### 4.6 Tariffs 2025 (ZETDC, ZERA-approved, USD), `ZWE_tariffs.csv`

The schedule "as at 1 December 2023" was in force for all of 2025 (ZERA 2025: no adjustment between December 2023 and 2025). Prices are in USD, "converted to ZiG at point of purchase" at the prevailing rate since 6 April 2024.

| Category | Rate (USD) |
|---|---|
| Domestic prepayment, stepped (E1.2.2): 1st 50 kWh | 0.08/kWh |
| 51-100 kWh | 0.09 |
| 101-200 kWh | 0.16 |
| 201-300 kWh | 0.23 |
| 301-400 kWh | 0.25 |
| above 400 kWh | 0.26 |
| Domestic prepayment, standard (E1.2.1) | 0.19 flat |
| Domestic conventional meter (E1.1) | same steps, plus a fixed charge of 1.30/month |
| **Household using 300 kWh/month (stepped prepaid)** | **47.50 USD, i.e. 0.158 USD/kWh; 50.35 USD (0.168/kWh) with the 6% levy; no VAT** |
| **Industry: mining, industrial, commercial, maximum demand, 11 kV (E3.2.11, E4.2.11)** | **standard 0.13/kWh**, on-peak 0.24, off-peak 0.08 |
| fixed and demand charges (left out) | 7.93/month; capacity charge 10.18/kVA/month; reactive energy 0.052/kVArh |
| Low voltage (E3.1, E4.1) or prepaid business | 0.23/kWh; fixed 7.93/month for LV |
| ZERA-approved average tariff | 16.08 US cents/kWh |

- Most households are on prepaid meters, so the stepped tariff E1.2.2 is the one a household actually pays, in ZiG at the day's rate. The step structure resets each month. The schedule does not say which domestic customers are on the "standard" 0.19 flat rate.
- At 26.70 ZWG/USD the 300 kWh bill is about 1,268 ZWG before the levy (1,344 with it).
- Time-of-use periods are defined in note (iv) of the schedule.

## 5. Comparison with the explorer

### 5.1 Generation (explorer = Ember, refreshed 22 December 2026)

| Year | Official total | Ember total | Ember vs official | Official hydro | Ember hydro | Official coal | Ember coal | Official solar | Ember solar | Ember bioenergy | Ember oil |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2015 | 9,522 (Digest) | 9,583 | +1% | 4,938 | 4,990 | 4,531 | 4,540 | (IPPs 53) | 3 | 40 | 10 |
| 2016 | 7,090 (Digest) | 7,164 | +1% | 2,915 | 2,980 | 3,897 | 3,910 | (IPPs 278) | 4 | 230 | 40 |
| 2017 | 7,396 (Digest) | 7,546 | +2% | 3,849 | 3,970 | 3,367 | 3,380 | (IPPs 180) | 6 | 150 | 40 |
| 2018 | 9,208 (ZERA) | 9,430 | +2% | 5,517 | 5,050 | 3,661 | 4,130 | 0 | 10 | 190 | 50 |
| 2019 | 7,526 | 8,483 | +13% | 4,166 | 4,170 | 3,350 | 4,050 | 5 | 23 | 190 | 50 |
| 2020 | 6,291 | 6,735 | +7% | 3,799 | 3,810 | 2,477 | 2,740 | 5 | 45 | 100 | 40 |
| 2021 | 8,453 | 8,629 | +2% | 5,936 | 5,930 | 2,508 | 2,510 | 9 | 79 | 110 | 0 |
| 2022 | 8,831 | 9,023 | +2% | 5,891 | 5,880 | 2,921 | 2,920 | 16 | 113 | 110 | 0 |
| 2023 | 8,113 | 10,153 | +25% | 3,606 | 5,460 | 4,491 | 4,380 | 16 | 193 | 120 | 0 |
| 2024 | 9,830 | 10,667 | +9% | 2,041 | 5,700 | 7,728 | 4,400 | 35 | 447 | 120 | 0 |
| 2025 | 11,340 | none | | 3,483 | | 7,789 | | 67 | | | |

What the differences come from:

- **2015-2017.** Ember follows the ZESA data in the ZimStat Digest: hydro and coal within 2-3%. Ember's oil, solar and bioenergy add up to about the Digest's IPP column (53 against 53 in 2015, 274 against 278 in 2016).
- **2018.** Ember again follows the Digest (Kariba 4,922 plus mini-hydro, coal 4,114). ZERA splits the same total differently: Kariba 5,377, Hwange 3,426. The sum of Hwange and Kariba is the same in both (about 8,803 GWh).
- **2019-2020.** Ember's coal is 700 GWh (2019) and 263 GWh (2020) above ZERA and the Digest. No official source gives Ember's figure.
- **2021-2022.** Ember matches ZERA by fuel within 1%, except solar and bioenergy.
- **2023-2024.** Ember's hydro is far too high (5,460 and 5,700 against 3,606 and 2,041) and its 2024 coal far too low (4,400 against 7,728). Ember seems to have kept a pre-drought pattern; it misses the Hwange 7-8 units (4,918 GWh in 2024). Kariba's allocation was 30 billion m3 in 2023 and 16 in 2024 (Zambezi River Authority).
- **Solar and bioenergy.** Ember's solar (447 GWh in 2024) and bioenergy (110-230 GWh) are not in the grid-delivery data. They probably include captive plants (sugar estates' bagasse) and rooftop solar, which ZERA does not count.
- **Demand.** Ember's demand line (generation plus net imports) is 12,507 GWh for 2024 and 12,153 for 2023. ZERA's total supply (generation plus net imports) is 11,082 and 10,096. The explorer's demand is 13% and 20% too high.

### 5.2 Capacity

Ember 2024: coal 1,670, hydro 1,080, solar 100, bioenergy 100, oil 10; total 2,960 MW. The compact gives 2,962 MW: hydro 1,050, coal 1,680, and 232 MW of small hydro, bagasse and solar. The totals agree. Ember's coal series (950 MW until 2021, 1,000 in 2022, 1,330 in 2023) cannot be checked year by year with a national source.

### 5.3 Trade (Comtrade, HS 2716, in the explorer)

| Year | Comtrade imports: South Africa / Mozambique / Zambia (total) | ZERA imports: Eskom + DAM / HCB + EDM / ZESCO (total) | Comtrade exports: Namibia | ZERA exports: NamPower (total) |
|---|---|---|---|---|
| 2015 | 34.4 / 617.3 / 0 (651.7) | not found | 270.0 | not found |
| 2016 | 3,278.0 / 801.5 / 0 (4,079.5) | not found | 156.1 | not found |
| 2017 | 2,996.2 / 675.8 / 0 (3,672.0) | not found | 115.1 | not found |
| 2018 | 1,451.2 / 84.7 / 63.9 (1,599.8) | 1,051.5 / 436.0 / 0 (1,487.5) | 130.6 | 516.9 with DAM |
| 2019 | 1,132.1 / 522.3 / 1.1 (1,655.5) | 1,133.7 / 519.8 / 1.1 (1,654.6) | 190.7 | 331.4 (461.4) |
| 2020 | 2,305.3 / 882.6 / 0 (3,187.9) | 1,796.6 / 577.2 / 0 (2,373.8) | 108.8 | 330.2 (354.5) |
| 2021 | 1,635.2 / 455.4 / 0 (2,090.6) | 1,511.8 / 678.9 / 0 (2,190.7) | 40.9 | 424.8 (450.2) |
| 2022 | 445.3 / 309.8 / 162.9 (918.0) | 1,134.6 / 798.6 / 354.2 (2,287.4) | 117.5 | 384.5 (395.1) |
| 2023 | 776.2 / 618.5 / 182.1 (1,576.8) | 985.4 / 828.5 / 317.2 (2,131.1) | 181.0 | 130.2 (130.3) |

- **2019 matches almost exactly** once the SAPP market purchases (DAM) are added to Eskom: Comtrade puts market purchases under South Africa.
- 2016-2017 Comtrade imports (3.3 and 3.0 TWh from South Africa) are large. The ZimStat Digest gives net imports of 1,910.5 GWh in 2016 and 2,241.9 GWh in 2017, outside the interconnected-system drawings; no gross figure was found for those years.
- 2022-2023 Comtrade is well below ZERA on every partner.
- Comtrade has no export to Zambia (ZERA: 305 GWh to CEC and 117 GWh to ZESCO in 2024) and its exports to Namibia are below ZERA's NamPower rows in every year except 2023.

### 5.4 Tariffs

The explorer's `tariffs.json` (labelled 2023, "approximate") gives Zimbabwe 0.085 USD/kWh residential and 0.07 industrial. The official 2025 values are 0.158 USD/kWh for a 300 kWh household (0.168 with the levy) and 0.13 USD/kWh standard-period energy for an 11 kV industrial customer (0.23 at low voltage). The explorer's values predate the two increases of October and December 2023.

## 6. Open doubts

1. **Two official generation series.** ZimStat (ZESA data) and ZERA agree in 2020-2022 (within 5 GWh) but not in other years: 2019 7,540 against 7,526; 2023 8,487 against 8,113 (+374); 2024 9,755 against 9,830; 2025 11,226 against 11,340. In 2018 the Digest and ZERA split Hwange and Kariba differently (Hwange 3,880 against 3,426) with the same sum. I used ZERA as the main series because it is by plant and its tables add up.
2. **ZERA's own revisions.** The 2023 report reprints 2022 with different small-plant values (for example NRE hydro 60.33 against 121.30, Munyati 39.92 against 66.12) and a total (8,832.30) that its rows do not add up to (8,756.26). I used the 2022 report for 2022. The 2023 report's trade rows for 2023 add up to a net of 2,000.75 GWh, while it prints a net "Total External" of 1,982.92.
3. **ZimStat exports.** The annual export table of the Q1 2026 report (348.9 in 2023, 1,037.9 in 2024, 1,207.7 in 2025) does not equal the sum of the quarters in the same report (330.2, 1,110.7, 1,237.5). The Q4 2023 report gave 339.6 for 2023. ZERA gives 130.3 (2023), 849.2 (2024) and 1,372.1 (2025).
4. **ZimStat imports 2020.** Quarterly sum 2,553.7 GWh against ZERA 2,373.8.
5. **Digest 2021.** The Total (8,326.7) is not the sum of the columns (7,998.9), and the August-December 2021 monthly rows look estimated (nearly constant). IEG and ZERA give 8,452.6.
6. **Blanket Mine and Zimplats SMC** deliver to the grid (21.5 and 5.4 GWh in 2024). The tables do not give their technology. Both mines have solar plants (Zimplats "35MW Solar" in ZERA 2025), but I kept them as Other.
7. **ZZEE** is classed as coal because ZERA's licensing list describes Zimbabwe Zhongxin Electrical Energy as "Coal - fired 50 MW". The table label in 2024-2025 is "ZZZE-IEUG".
8. **Peak.** No measured annual maximum demand of the ZETDC system was found. ZESA's system peak may be in SAPP annual reports (see sources/SAPP.md).
9. **Capacity reference date.** The compact's 2,962 MW is undated. Hwange 7-8 are given as 670 MW (two units of 335 MW gross) where other sources say 600 MW.
10. **Exchange rate.** No RBZ annual average. The 26.70 mean covers January-August only.
11. **VAT on domestic electricity.** The ZETDC schedule still cites zero-rating under SI 168 of 2012, while SI 248 of 2023 made domestic electricity exempt from 1 January 2024. SI 15 of 2024 (which replaced the exemption list again) was not found; a secondary source says domestic electricity remains exempt.
12. **Who pays the 0.19 "standard" prepaid rate** rather than the stepped rate is not stated in the schedule.

## 7. Sources tried without result

- **ZETDC or ZPC annual reports** with generation, trade or system peak: none found on zetdc.co.zw. zesa.co.zw does not resolve.
- **RBZ annual report 2025, Monetary Policy Statement February 2026, monthly economic reviews**: rbz.co.zw refuses automated requests; the Internet Archive has no copies of these 2025-2026 documents.
- **ZimStat Index of Electricity Generation for Q1-Q3 2024 and Q3-Q4 2025**: not on the site and not in the Internet Archive.
- **ZimStat Quarterly Digests 2015-2017, 2019**: the archived copies are truncated at 1 MB; the 2018 digest has the 2014-2017 annual rows.
- **ZERA quarterly sector reports** (https://www.zera.co.zw/quarterly-sector-reports/): the page lists no electricity file; "Performance statistics" holds only petroleum files.
- **A national capacity table by year**: not found in ZERA, ZimStat or ZETDC publications.
- **Wayback search of zetdc.co.zw and zesa.co.zw**: the Internet Archive index returned errors (HTTP 503) during the session.

## Exchange rate and taxes (tariff)


All sources accessed 2026-12-22. Saved copies are under `data-source/raw/ZWE/` in the repo.

## 1. Exchange rate, 2025

**About 26.70 ZiG (ZWG) per USD**, mean of the RBZ interbank mid-rates for the days available (January-August 2025). This is my computation from the central bank's daily releases, not a published annual average.

How it was obtained:

- The Reserve Bank of Zimbabwe (RBZ) publishes one PDF per day, "Exchange rates", with the interbank bid, ask and mid rate in ZWG. Path pattern: `https://www.rbz.co.zw/documents/Exchange_Rates/2025/<Month>/RATES_<d>_<MONTH>_2025.pdf`.
- rbz.co.zw blocks automated access (a bot-protection page). I took the copies held by the Internet Archive (web.archive.org, `id_` captures). 161 files exist for 2025. They are saved in `RBZ/daily_2025/` with their original names.
- The USD row was read from each file with a script kept with the lot 6 working files; 157 files parsed. The result is `RBZ/rbz_usd_interbank_daily_2025_archived.csv`.
- Coverage: January 18 days, February 19, March 21, April 20, May 20, June 21, July 23, August 14, November 1. No captures for September, October and December.
- Monthly means of the mid-rate: Jan 26.20, Feb 26.45, Mar 26.68, Apr 26.80, May 26.87, Jun 26.96, Jul 26.84, Aug 26.77; one November day 26.19.
- Mean of the 157 days: **26.70**. Range 25.82 to 27.00.
- Example: Friday 1 August 2025, USD bid 26.1208, ask 27.4604, mid 26.7906 ZWG (`RATES_01_AUGUST_2025.pdf`).

Limits:

- I found no RBZ figure for the 2025 annual average. The RBZ 2025 annual report and the February 2026 Monetary Policy Statement could not be reached (rbz.co.zw refuses automated requests; no archived copy).
- Press reports quote an interbank average of "ZiG26.69" for January-September 2025. The IMF's program rate for 31 December 2025 is 25.98 ZWG/USD. Both are close to 26.70.
- The rate was stable in 2025 (within 25.8-27.0), so the missing months change the average by little.

**Which currency households pay.** The ZETDC tariff is set in US dollars. The schedule says: "the prices are in USD converted to ZiG at point of purchase, with payment made at the prevailing ZiG exchange rate as from the 6th of April 2024". A household buying prepaid tokens in ZiG pays the USD tariff at the day's rate. The USD values are therefore the ones to use; the ZiG rate is needed only to express a ZiG price.

## 2. Taxes on electricity in 2025

**The ZETDC tariffs exclude the levy and VAT.** Note (i) to the schedule: "The rates are exclusive of the 6% Rural Electrification Levy and 15% VAT. In terms of Statutory Instrument 168 of 2012, electricity charges for Domestic customers are zero rated for VAT and in terms of Statutory Instrument 215 of 2005, fixed charges on Commercial and Domestic electricity are zero rated for VAT."

- Source: ZETDC, "Electricity tariffs - as at 1 December 2023", PDF p.1, http://www.zetdc.co.zw/wp-content/uploads/2025/03/Tariff-for-ZIG-Billed-Customers-rvsd.pdf. Saved as `ZETDC/Tariff-for-ZIG-Billed-Customers-rvsd.pdf`.

**VAT: 15% in 2025; domestic electricity exempt.**

- Legal basis: Value Added Tax Act [Chapter 23:12] and the VAT (General) Regulations, SI 273 of 2003 (ZIMRA, "Mechanics of VAT", https://www.zimra.co.zw/domestic-taxes/vat/mechanics-of-vat, saved as `ZIMRA/zimra_mechanics_of_vat_2026-12-22.html`).
- The standard rate was 15% in 2025. ZIMRA's page now shows 15.5%; press and tax firms report that the 15.5% rate took effect on 1 January 2026 (ZIMRA Public Notice 7 of 2026, not retrieved).
- **Domestic electricity is exempt, not zero-rated, since 1 January 2024.** SI 248 of 2023, "Value Added Tax (General) (Amendment) Regulations, 2023 (No. 64)", effective 1 January 2024, replaced the First Schedule (exempt supplies) with a list whose Part I item (18) is "Supply of domestic electricity" (PDF p.3), and repealed the Second Schedule (section 4, PDF p.10) (the Second Schedule listed zero-rated supplies). Copy: https://cfuzim.org/wp-content/uploads/2024/02/S.I.-248-of-2023-Value-Added-Tax-General-Amendment-Regulations-2023-norm.pdf, saved under `ZIMRA/`. ZIMRA's page confirms the repeal of the Second Schedule from 1 January 2024.
- SI 15 of 2024 replaced the First Schedule again in February 2024. I did not find its text. A law firm summary (DLA Piper Africa) says domestic electricity stays exempt.
- So the ZETDC note citing zero-rating under SI 168 of 2012 is out of date in its wording. For the household the result is the same: no VAT on the bill.
- Non-domestic customers (industry, mining, commerce): 15% VAT in 2025.

**Rural Electrification Levy: 6%**, on all customers' energy purchases, as stated in the ZETDC note. The levy funds the Rural Electrification Fund under the Rural Electrification Fund Act [Chapter 13:20]. I did not retrieve the instrument that fixes the 6% rate.

**Other.** ZERA charges licensees a levy of 1% of revenue (ZERA Annual Report 2025, PDF p.33). The tariff schedule does not list it as a customer charge. The tariff build-up in the National Energy Compact (Annex IX, PDF p.55) includes "2% Government IMTT" of 0.05 US cents/kWh inside the average tariff.

## 3. Summary for the explorer

- Tariffs: the ZETDC USD rates (USD/kWh), in force all of 2025.
- Household: add the 6% levy; no VAT.
- Industry: add the 6% levy and 15% VAT.
- Rate: about 26.70 ZWG/USD (computed from archived RBZ daily releases, January-August 2025), needed only to show ZiG prices.
