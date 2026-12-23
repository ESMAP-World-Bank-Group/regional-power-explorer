# South Africa: official electricity statistics 2015-2025

**Decisions in the explorer (22 December 2026), where they differ from the text below:**

- Generation and capacity stay Ember's: no official source splits generation by fuel by calendar year, and Ember's total equals Stats SA's to 2021. The note names its two limits (rooftop solar estimate; Eskom's fiscal years for nuclear, hydro and oil to 2021).
- Grid demand: Stats SA's electricity available for distribution, 2015-2025. Peak: NTCSA's RSA contracted demand, 2016-2025.
- Trade: Eskom's international sales by partner and its imports, fiscal years 2015-16 to 2025-26; the SAPP short-term market and the imports (no partner published) are under other; wheeling left out.
- Tariff: Tshwane at 300 kWh with VAT, days-weighted (USD 0.2035). No industry figure: Megaflex is time-of-use only.



## 1. Summary

| Block | Coverage | Source | Status |
|---|---|---|---|
| Total generation, calendar | 2015-2025, every month present | Stats SA P4141, monthly time series (release of October 2026) | Complete. Gross output of all producers surveyed. No split by fuel. Excludes rooftop solar. |
| Generation by fuel, fiscal | FY Apr-Mar 2015/16 to 2025/26 | Eskom integrated reports (10-year tables) | Complete for Eskom's own stations (sent out). IPP purchases are one unsplit figure. |
| Renewables by technology, calendar | 2016-2025 | NTCSA (system operator) weekly system status reports | Wind, utility solar (PV, CSP) and "other RE" contracted to NTCSA. Utility scale only. |
| Generation by fuel, all producers | 4 survey years (FY ending mid-2016, 2019, 2021, 2024) | Stats SA Report 41-01-02 | By fuel, all enterprises in the industry. Mixed fiscal years. Revised heavily between editions. |
| Coal, nuclear, hydro by calendar year | none | - | No official calendar split by fuel. The DMRE energy balance puts Eskom's fiscal-year figures under calendar labels (see 2). |
| Balance | 2015-2025 calendar; FY 2015/16-2025/26 | Stats SA P4141 (calendar); Eskom (FY) | Calendar: generation, imports, exports, own use, available for distribution. Losses only from Eskom (FY). |
| Capacity | at 31 March 2016 to 31 March 2026 | Eskom integrated reports | Eskom stations (installed and nominal) and IPPs contracted to Eskom (nominal). Not national: municipal, private and own-use plants missing. NTCSA estimate of rooftop PV, Dec 2022 to Nov 2025. |
| Trade by partner | exports FY 2015/16-2025/26 | Eskom integrated reports, "International sales to countries in southern Africa" | Exports by contract partner. Imports: total only (mostly Cahora Bassa). Wheeling given separately. |
| Trade totals, calendar | 2015-2025 | Stats SA P4141 | Metered border inflow and outflow. No partners. |
| Peak | calendar 2016-2025 with date; FY 2015/16-2025/26 | NTCSA weekly system status reports; Eskom integrated reports | Complete from 2016 (calendar). Hour not published. Three definitions. |
| Tariffs 2025 | Tshwane 2024/25 and 2025/26; Eskom Homelight, Homepower, Megaflex 2024/25 and 2025/26 | City of Tshwane tariff gazettes; Eskom schedules of standard prices | Complete. All rates printed excluding VAT (Eskom also prints them with VAT). |
| Exchange rate 2025 | daily, 250 values | SARB | 17.88 ZAR per USD (average computed from the daily series). See `ZAF_fx_tax.md`. |

**Main findings.**

- **Ember's totals are Stats SA's gross generation up to 2021.** From 2015 to 2021 Ember's total is within 0.5% of the Stats SA P4141 figure for "electricity produced" by all producers. From 2022 Ember adds rooftop solar on top. The gap grows to 5.0% in 2024 and 5.1% in 2025 (+11.8 TWh and +11.7 TWh). It matches Ember's solar minus NTCSA's utility-scale solar.
- **Ember's nuclear, hydro and diesel figures for 2015-2021 are Eskom fiscal years relabelled as calendar years.** Ember nuclear 2016 is 15,030 GWh. Eskom's Koeberg output for April 2016-March 2017 is 15,026 GWh. The same holds for 2015-2021 for nuclear, and approximately for hydro and diesel. The DMRE energy balance does the same thing (2019 "public" coal output = 194,357 GWh = Eskom FY 2019/20). Ember's coal is then the residual: Stats SA gross total minus the other fuels. It is a gross figure. It includes station own use, Sasol and other non-Eskom coal plants, and it absorbs the timing error.
- **No official source splits national generation by fuel by calendar year.** Calendar years are available for the total (Stats SA) and for wind and utility solar (NTCSA). Coal, nuclear and hydro by fuel are available only for Eskom's fiscal year, or from Stats SA's industry survey in four survey years.
- **Rooftop solar is in no official generation figure.** NTCSA estimates rooftop and other embedded PV at 7,463.6 MW (November 2025), up from 2,574.3 MW (December 2022). Eskom estimates 7.7 GW at March 2026. Stats SA's survey excludes plants below 500 kW and households. Ember's solar (19.5 TWh in 2025) is three times NTCSA's utility-scale solar (6.5 TWh).
- **Peak now available.** The national (RSA contracted) peak was 31,902 MW on Monday 7 July 2025. It was 35,769 MW on 30 May 2017, the highest of the decade.
- **Trade.** Comtrade (SARS customs) misses partners in some years: Namibia, Zambia and Zimbabwe show zero in 2015, and Lesotho and Zambia zero in 2021, although Eskom sold 1,746, 344, 252, 341 and 6 GWh. Comtrade's total exports otherwise track Stats SA's border outflow within about 6%, except 2018 (19% below). Comtrade imports cover Mozambique only (and Zambia in 2015) and are 1.3-3.0 TWh below Stats SA's border inflow.
- **Tariffs.** A Tshwane household using 300 kWh a month paid 331.73 c/kWh before VAT from 1 July 2025 (100 kWh at 297.90, 200 kWh at 348.64). That is USD 0.186 (USD 0.213 with VAT). From January to June 2025 it was 301.02 c/kWh (USD 0.168). The explorer shows USD 0.125.

## 2. Definitions and scope

**Fiscal years.** Eskom and NERSA use April-March. Eskom labels a fiscal year by its end ("2025" = 1 April 2024 to 31 March 2025). In the CSVs, such a year has basis `FY Apr-Mar (2024-25)` and `year` 2024. Municipal tariffs run July-June. Stats SA P4141 and the NTCSA weekly reports are calendar years. I did not convert any fiscal year to a calendar year.

**Stats SA P4141 "Electricity generated and available for distribution".** A monthly survey.

- Scope: "enterprises conducting activities concerned with the generation and/or distribution of electricity (excluding the distribution of purchased electric energy). It includes electrical power installations, which, as subsidiary divisions of enterprises, produce electricity for regular use by these enterprises" (explanatory note 4, PDF p.8, printed p.7). So own-use plants of enterprises are in scope.
- Sample: 24 enterprises. "As from September 2013, the national electricity supplier provided additional data for independent power producers (IPPs) that were not in the original sample of 24 enterprises. As from January 2015, the national electricity supplier provided additional data from IPPs involved in electricity wheeling." "An enterprise with a total generating capacity of less than 500 kilowatts is excluded from the sample" (technical notes 1-2, PDF p.9, printed p.8). Households are not enterprises. Rooftop solar is therefore outside the scope.
- The series is consistent from January 2015. All 12 months are present for every year 2015-2025.
- Items, for "Total - all producers" and for "National electricity supplier" (Eskom): electricity produced (gross); purchased outside South Africa (imports); consumed in power stations and auxiliary systems (own use, including pumping); sold outside South Africa (exports); electricity available for distribution in South Africa. Inflow and outflow are "as measured by the metering systems at the South African borders" (glossary, PDF p.10).
- No split by fuel. No losses. Annual figures in the CSVs are sums of the 12 published monthly values. For 2021-2025 the release also prints the annual total for "distributed" (Table 4, Total row), and it equals my sums.
- I read "electricity produced" as gross, because own use is deducted afterwards. The release does not use the word "gross".

**Eskom integrated reports.** Eskom's own stations, power "sent out" (net of auxiliary use). Rows: coal-fired, nuclear (Koeberg), pumped storage (gross output, before deducting pumping), gas turbine stations (open-cycle turbines burning diesel and kerosene, mapped to Oil & Other Fossil), hydroelectric (Gariep, Vanderkloof and small hydro), wind (Sere). "IPP purchases" is one figure for all IPPs selling to Eskom. Eskom gives two sub-totals in the text only: renewable IPPs 17,851 (FY 2023/24), 17,420 (FY 2024/25) and 18,421 GWh (FY 2025/26), and IPP open-cycle gas turbines 1,509, 662 and 268 GWh (Performance report 2026, PDF p.22 and p.41; Integrated report 2025, PDF p.117). Imports are "Energy imports from SADC countries". Wheeling ("the movement of electricity between international customers through Eskom's network, without the power being available to customers on the South African grid") is separate.

**NTCSA weekly system status reports.** NTCSA is the transmission company that houses the System Operator since 2024. The Eskom reports before that carry the same tables.

- "Annual Energy Contribution (MWh) - based on System Operator data (subject to metering verification)", by calendar year: CSP, PV, Wind (Eskom+IPP), Total (incl. other REs). Utility-scale plants with NTCSA contracts. "Other REs" (total minus the three named) is small hydro, biomass and landfill gas, not split.
- Demand definitions (2025 Week 51, PDF p.1, notes 3 and 5): "Actual Residual Demand is the aggregated metered hourly sent-out generation and imports from dispatchable resources and includes demand reductions. The Actual RSA Contracted Demand includes renewable generation." "These figures do not include any demand side products." "Incl IOS" means interruption of supply is added back. These are measured on the supply side, so they cover exports and pumping as well as domestic load. That last point is my reading; the report does not say it.

**Stats SA Report 41-01-02 "Electricity, gas and water supply industry".** A periodic large-sample survey (2016, 2019, 2021, 2024). Electricity generated by source: coal, nuclear, diesel, hydro, wind, solar, pumped storage (and in 2016 heavy fuel oil). Reference period: "the financial year of the enterprise which ends on any date between 1 July 2023 and 30 June 2024" for the 2024 edition. For Eskom this is April 2023-March 2024. I give it year 2023. Coverage: enterprises "contributing to the top 99% of the industry turnover". Whether own-use plants of mines and smelters are in is not stated.

**DMRE energy balances** (energy department, now Department of Electricity and Energy). Calendar-year labels. The main-activity (public) electricity output equals Eskom's fiscal-year sent-out figures: 2018 coal 200,210 (Eskom FY 2018/19), 2019 coal 194,357 (FY 2019/20), 2021 coal 184,568 (FY 2021/22). The 2017 balance repeats the 2016 imports and exports and has no coal output. The 2020 file is not online. I did not use these balances in the CSVs.

**Capacity.** Eskom's tables "Power station capacities at 31 March". Installed and nominal capacity of Eskom's stations, by type. "The difference between installed and nominal capacity reflects auxiliary power consumption and reduced capacity caused by the age of the plant." IPP capacity is the nominal capacity contracted to Eskom (REIPPPP and other programmes, plus the Avon and Dedisa diesel peakers, 1,005 MW). Not covered: municipal plants, Sasol and other own-use plants, private plants wheeling power, and embedded generation. Pumped storage (2,732 MW) is given as `Hydro (pumped storage)`. Hydro adds the 61 MW of small hydro in reserve storage to Gariep and Vanderkloof (600 MW).

**Rooftop solar.** NTCSA's "Estimated Rooftop PV" (MW) "includes ground-mounted as well as all other PV installations that do not have contracts with NTCSA" (2025 Week 51, PDF p.6). It is an estimate published by the system operator. It is in `ZAF_capacity.csv` as a separate row. No official source publishes its generation.

**Trade partner.** Eskom's "International sales to countries in southern Africa" are by contract counterparty. Mozambique includes the Mozal aluminium smelter. "International sales include sales to the Mozal aluminium smelter in Mozambique" (Performance report 2026, PDF p.27). Mozal is supplied over the MOTRACO lines, which run through Eswatini. Eskom does not split imports by partner. "Most of our imported power is supplied by Hidroelèctrica de Cahora Bassa" (Performance report 2026, PDF p.41). Cahora Bassa sales are Mozambique's exports. Wheeling is a transit flow. Eskom counts it in both "total imports" and "total exports" (Integrated report 2017, PDF p.53) but not in purchases or sales. Stats SA's border metering includes all physical flows, so transit too.

**Peak.**

- NTCSA, calendar year, three series, with the date (the hour is not given): RSA contracted demand (incl. IOS), residual demand (incl. IOS) and dispatchable generation. The RSA contracted peak is the national system peak in the explorer's sense. It excludes rooftop and embedded generation and load shed.
- Eskom, fiscal year: "Total peak demand on integrated power system" (2025 report). The 2026 report calls the same figures "Peak demand (all contracted generation and demand side resources)", and older reports "Peak demand on integrated Eskom system, including load reductions and non-Eskom generation". This series equals NTCSA's RSA contracted peak of the winter inside the fiscal year. Eskom's second series ("after load curtailment", or "Eskom generation only") is different and is given for reference.

## 3. Sources

### Statistics South Africa (Stats SA)

| Document | URL | Saved as | Used |
|---|---|---|---|
| P4141 time series, Excel, release 202610 | https://www.statssa.gov.za/timeseriesdata/Excel/P4141%20Electricity%20generated%20and%20available%20for%20distribution(202610).zip (link found on https://www.statssa.gov.za/?page_id=1847 via web.archive.org, capture 4 Dec 2026) | `StatsSA/P4141 Electricity generated and available for distribution(202610).zip`, unzipped to `StatsSA/P4141_ts_202610/EXCEL/` | `Excel table from 2000.xlsx`, rows ELEKTR10-14 (all producers) and ELEKTR20-24 (national supplier), columns MO012015-MO122025, unadjusted |
| P4141 October 2026 (released 3 Dec 2026) | https://www.statssa.gov.za/publications/P4141/P4141October2026.pdf | `StatsSA/P4141October2026.pdf` | Table 4 PDF p.6 (printed 5); Tables 7-8 PDF p.7 (printed 6); notes PDF pp.8-10 (printed 7-9) |
| P4141 December 2025 | https://www.statssa.gov.za/publications/P4141/P4141December2025.pdf | `StatsSA/P4141December2025.pdf` | Table 8 PDF p.7: preliminary 2025 totals (generated 231,066; revised to 231,095 in the time series) |
| P4141 August and September 2026 | .../P4141August2026.pdf, .../P4141September2026.pdf | `StatsSA/` | not used |
| Report 41-01-02 (2024), (2021), (2019), (2016) | https://www.statssa.gov.za/publications/Report-41-01-02/Report-41-01-022024.pdf (and ...2021.pdf, ...2019.pdf, ...2016.pdf) | `StatsSA/Report-41-01-02<year>.pdf` | 2024: Table 12 PDF p.23 (printed 19), Table F PDF p.15 (printed 11), reference period PDF p.5. 2021 and 2019: Table 12 PDF p.23 (printed 19). 2016: Table 11 PDF p.22 (printed 18) |
| Report 41-01-02 media presentation; time-series zip (2024) | .../Report-41-01-02/Media%20presentation.pdf; https://www.statssa.gov.za/timeseriesdata/Excel/Report-41-01-02%20Electricity,%20gas%20and%20water%20supply%20industry(2024).zip | `StatsSA/` | not used |
| Physical energy flow accounts 2015-2021 and 2022 (D0401.6, D0401.7) | https://www.statssa.gov.za/publications/D04016/D040162021.pdf, .../D04017/D040172022.pdf | `StatsSA/D040162021.pdf`, `StatsSA/D040172022.pdf` | not used (electricity in PJ, from the DMRE balances) |

### Eskom (utility) and NTCSA (system operator)

| Document | URL (https://www.eskom.co.za/wp-content/uploads/...) | Saved in `Eskom/` | Used |
|---|---|---|---|
| Performance report 2026 (FY to 31 Mar 2026) | 2026/09/Eskom-performance-report-2026.pdf | same name | Technical statistics PDF pp.72-73 (printed 70-71); power station capacities PDF pp.77-78 (75-76); customer information PDF p.80 (78); energy flow PDF p.9; OCGT PDF p.22; international sales and purchases PDF p.27 (25); renewables PDF p.41 (39); glossary PDF p.71 |
| Integrated report August 2026 | 2026/09/Eskom-integrated-report-August-2026.pdf | same name | text on Mozal only |
| Integrated report 2025 | 2025/10/Eskom-integrated-report-2025.pdf | same name | Performance overview PDF pp.140-141 (FY2016 column); capacities PDF pp.145-146; customers PDF p.148; energy flow PDF pp.8-9; sales and purchases PDF p.105; glossary PDF p.135 |
| Integrated report 2024 | 2024/12/Eskom-integrated-report-2024.pdf | same name | PDF p.115; capacities PDF pp.120-121; customers PDF p.123 |
| Integrated report 2023 | 2023/10/Eskom_integrated_report_2023.pdf | same name | PDF p.81; capacities PDF p.85; customers PDF p.86 |
| Integrated report 2022 | 2022/12/2022_integrated_report.pdf | same name | PDF p.74; capacities PDF p.78; customers PDF p.79 |
| Integrated report 2021 | 2021/08/2021IntegratedReport.pdf | same name | PDF p.67; capacities PDF p.71; customers PDF p.72 (FY2017-FY2021 sales by country) |
| Integrated report 2020 | 2021/06/2020IntegratedReport_secured.pdf | same name | PDF p.73; capacities PDF p.77; customers PDF p.78 |
| Integrated report 2019 | 2021/02/Eskom_2019_integrated_report.pdf | same name | PDF p.87; capacities PDF pp.91-92; customers PDF p.94 |
| Integrated report 2018 | 2021/02/Eskom2018IntegratedReport.pdf | same name | PDF p.72; capacities PDF p.75; customers PDF p.78 |
| Integrated report 2017 | 2021/02/Eskom_integrated_report_2017.pdf | same name | energy flow and losses PDF p.53; PDF p.54; capacities PDF p.58; customers PDF p.57 |
| Integrated report 2016 | 2021/02/Eskom_integrated_report_2016.pdf | same name | PDF p.62; customers PDF p.65 (FY2015/16 sales by country); capacities PDF p.66 |
| Weekly System Status Report 2021 Week 10 | 2021/11/Weekly_System_Status_Report_2021_w10.pdf | `NTCSA/` | annual energy PDF p.2, annual peaks PDF p.3, renewables PDF p.5 (2016-2020) |
| Weekly System Status Report 2022 Week 10 | 2022/03/Weekly_System_Status_Report_2022_w10.pdf | `NTCSA/` | cross-check of 2017-2021 (identical) |
| Weekly System Status Report 2025 Week 51 | https://www.ntcsa.co.za/wp-content/uploads/2025/12/Weekly_System_Status_Report_2025_w51.pdf | `NTCSA/` | definitions PDF p.1; rooftop PV PDF p.6 |
| Weekly System Status Report 2026 Week 10 | https://www.ntcsa.co.za/wp-content/uploads/2026/03/Weekly_System_Status_Report_2026_w10.pdf | `NTCSA/` | annual energy PDF p.2, peaks PDF p.3, renewables PDF p.5 (2021-2025 complete years) |
| Medium-Term System Adequacy Outlook 2027-2036 | https://www.ntcsa.co.za/wp-content/uploads/2026/10/Medium-Term-System-Adequacy-Outlook-2027-2036.pdf | `NTCSA/` | context only (Mozal contract terminated March 2026, PDF p.27) |
| Eskom Data Portal CSV guide | https://www.eskom.co.za/dataportal/wp-content/uploads/2023/04/Eskom-Data-Portal-CSV-File-Guide.pdf | `EskomDataPortal/` | not used (see 7) |

### Energy department (DMRE, now DEE)

Energy balances, listed on http://www.energy.gov.za/files/media/Energy_Balances.html, read through web.archive.org (the live site has an expired certificate). Files `<year>-Commodity-Flow-and-Energy-Balance.xlsx` for 2015-2019 and `.xlsm` for 2021, and `Consolidated-Aggregated-Historical-Energy-Balances-per-commodity.xlsx`. Saved in `DMRE/`. Sheet "Commodity flow native units", rows "Elect.Output in GWh", "Elect.Output-public elec. Plant", "Elect.Output-autoprod. elec. Plant"; 2021 sheet "Data in physical units", rows 93-95. Used only for the checks in section 2.

### Tariffs, tax and exchange rate

| Document | URL | Saved in | Used |
|---|---|---|---|
| City of Tshwane, tariffs 2025/26, Local Authority Notice 648, Gauteng Provincial Gazette No. 217, 18 June 2025 | https://www.tshwane.gov.za/wp-admin/admin-ajax.php?juwpfisadmin=false&action=wpfd&task=file.download&wpfd_category_id=559&wpfd_file_id=89174 (listed on https://www.tshwane.gov.za/?page_id=6924) | `Tariffs/Tshwane_Tariffs_2025-26_LAN648_GPG217_18Jun2025.pdf` | Schedule 2, Part I, items 1.1-1.3, PDF pp.102-103 (gazette pages the same) |
| City of Tshwane, tariffs 2024/25, Local Authority Notice 838 of 2024, Gazette Extraordinary No. 214, 19 June 2024 | ...wpfd_category_id=448&wpfd_file_id=74593 | `Tariffs/Tshwane_Determination_Tariffs_Gaz214_19Jun2024.pdf` | Schedule 2, Part I, PDF pp.3-4 (gazette pp.13-14). Scanned images, read visually |
| Eskom, Schedule of standard prices 1 April 2025 to 31 March 2026 (ver2) | https://www.eskom.co.za/distribution/wp-content/uploads/2025/05/20250424-Schedule-of-standard-prices-for-01-April-2025-ver2.pdf | `Tariffs/` | Table 3 Megaflex PDF p.16; Table 12 Homepower PDF p.29; Table 14 Homelight PDF p.30; TOU periods PDF p.8; VAT PDF p.10 |
| Eskom, Schedule of standard prices 2024/25 (Rev0, 1 April 2024) | https://www.eskom.co.za/distribution/wp-content/uploads/2026/03/Schedule-of-standard-prices-2024_25-V1.pdf | `Tariffs/` | Table 7 Megaflex PDF p.21; Table 16 Homepower PDF p.30; Table 19 Homelight PDF p.32; VAT PDF p.9 |
| Eskom, Tariff and Charges Booklet 2025/2026 | https://www.eskom.co.za/distribution/wp-content/uploads/2025/06/Tariff-booklet.pdf | `Tariffs/Eskom-Tariff-booklet-2025-26.pdf` | NERSA increases PDF p.6; Appendix G PDF p.56 |
| SARB daily rand per US dollar 2025 | https://custom.resbank.co.za/SarbWebApi/WebIndicators/Shared/GetTimeseriesObservations/EXCX135D/2025-01-01/2025-12-31 | `SARB/` | see `ZAF_fx_tax.md` |
| National Treasury, Treasury on reversal of VAT increase, 24 April 2025 | https://www.gov.za/news/media-statements/treasury-reversal-vat-increase-24-apr-2025 | `Tax/` | VAT stays 15% |

### Other

CSIR (a public research council), "Utility-scale power generation statistics in South Africa, 2024": https://www.csir.co.za/sites/default/files/2025-11/UtilityStatisticsReportJan2025Final.pdf, saved in `CSIR/`. It splits Eskom-dispatched generation by technology by calendar year, in TWh with one decimal, from Eskom data. Not an official statistical source. Not used in the CSVs.

## 4. The series

### 4.1 Calendar totals, Stats SA P4141 (GWh), `ZAF_balance.csv`

All producers. Annual = sum of the 12 published monthly values.

| Year | Electricity produced (gross) | Imports (border inflow) | Own use incl. pumping | Exports (border outflow) | Available for distribution | Of which produced by Eskom ("national supplier") |
|---|---|---|---|---|---|---|
| 2015 | 250,466 | 13,059 | 17,984 | 14,609 | 230,933 | 233,633 |
| 2016 | 253,138 | 10,555 | 18,534 | 16,549 | 228,609 | 234,001 |
| 2017 | 255,485 | 8,568 | 19,128 | 15,201 | 229,722 | 234,258 |
| 2018 | 256,411 | 9,687 | 19,834 | 14,386 | 231,880 | 233,136 |
| 2019 | 252,653 | 9,804 | 20,067 | 14,977 | 227,411 | 228,480 |
| 2020 | 239,547 | 9,829 | 19,631 | 13,647 | 216,098 | 215,192 |
| 2021 | 244,412 | 10,137 | 19,725 | 13,705 | 221,120 | 217,650 |
| 2022 | 234,910 | 10,761 | 18,507 | 12,270 | 214,891 | 208,587 |
| 2023 | 224,540 | 10,709 | 17,649 | 11,256 | 206,341 | 194,657 |
| 2024 | 235,834 | 9,755 | 18,493 | 13,528 | 213,567 | 204,807 |
| 2025 | 231,095 | 6,519 | 18,051 | 14,927 | 204,638 | 200,082 |

The identity produced + imports - own use - exports = available holds within 3 GWh (rounding) every year. Imports fell by a third in 2025 (Cahora Bassa drought). January-October 2026: produced 181,865, imports 7,095, exports 6,786 (Table 8 of the October 2026 release).

### 4.2 Eskom, fiscal year April-March (GWh), `ZAF_generation.csv` and `ZAF_balance.csv`

Eskom stations sent out (net). "FY 2024/25" = April 2024 to March 2025.

| FY | Coal | Nuclear | Hydro | Pumped storage (gross) | OCGT (diesel) | Wind (Sere) | Eskom sent out | IPP purchases | Imports | Wheeling | Pumping | Total sales | International sales | Technical and other losses |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2015/16 | 199,888 | 12,237 | 688 | 2,919 | 3,936 | 311 | 219,979 | 9,033 | 9,703 | 3,930 | 4,046 | 214,487 | 13,465 | 19,895 |
| 2016/17 | 200,893 | 15,026 | 579 | 3,294 | 29 | 345 | 220,166 | 11,529 | 7,418 | 2,910 | 4,808 | 214,121 | 15,093 | 21,399 |
| 2017/18 | 202,106 | 14,193 | 709 | 4,479 | 118 | 331 | 221,936 | 9,584 | 7,731 | 2,266 | 6,031 | 212,190 | 15,268 | 21,086 |
| 2018/19 | 200,210 | 11,580 | 1,029 | 4,590 | 1,202 | 328 | 218,939 | 11,344 | 7,355 | 2,750 | 5,981 | 208,319 | 12,461 | 23,292 |
| 2019/20 | 194,357 | 13,252 | 688 | 5,060 | 1,328 | 283 | 214,968 | 11,958 | 8,568 | 2,491 | 6,629 | 205,635 | 15,189 | 23,457 |
| 2020/21 | 183,553 | 9,903 | 1,387 | 4,795 | 1,457 | 305 | 201,400 | 13,526 | 8,812 | 2,310 | 6,625 | 191,852 | 13,497 | 25,078 |
| 2021/22 | 184,568 | 12,355 | 1,943 | 4,743 | 1,826 | 253 | 205,688 | 15,973 | 8,500 | 2,499 | 6,434 | 198,281 | 13,298 | 24,811 |
| 2022/23 | 171,131 | 9,803 | 3,060 | 4,081 | 3,018 | 214 | 191,307 | 17,957 | 8,654 | 2,904 | 5,504 | 188,401 | 11,437 | 23,879 |
| 2023/24 | 166,607 | 8,172 | 1,448 | 4,386 | 3,634 | 329 | 184,576 | 20,183 | 9,150 | 2,449 | 5,710 | 183,311 | 10,362 | 23,502 |
| 2024/25 | 179,426 | 8,409 | 710 | 4,649 | 2,176 | 332 | 195,702 | 19,365 | 7,570 | 2,028 | 6,064 | 189,723 | 14,532 | 25,339 |
| 2025/26 | 165,431 | 11,618 | 2,416 | 4,406 | 811 | 284 | 184,966 | 19,596 | 4,090 | 3,103 | 5,762 | 178,032 | 13,324 | 23,921 |

The six station rows add up to "sent out" exactly in every year. In `ZAF_balance.csv` the fiscal rows give generation = sent out + IPP purchases, and consumption = total sales minus international sales (local sales). Both are my sums of published figures.

### 4.3 Renewables, calendar, NTCSA (GWh)

| Year | Wind (Eskom + IPP) | Solar PV | CSP | Other RE | Total RE contracted |
|---|---|---|---|---|---|
| 2016 | 3,731 | 2,630 | 530 | 61 | 6,951 |
| 2017 | 5,081 | 3,325 | 688 | 105 | 9,199 |
| 2018 | 6,467 | 3,282 | 1,031 | 107 | 10,888 |
| 2019 | 6,625 | 3,325 | 1,557 | 80 | 11,587 |
| 2020 | 6,626 | 4,140 | 1,626 | 87 | 12,479 |
| 2021 | 8,359 | 5,069 | 1,656 | 124 | 15,208 |
| 2022 | 9,692 | 4,845 | 1,448 | 218 | 16,203 |
| 2023 | 11,613 | 5,015 | 1,375 | 238 | 18,241 |
| 2024 | 11,138 | 5,290 | 1,305 | 247 | 17,981 |
| 2025 | 11,333 | 5,079 | 1,410 | 281 | 18,103 |

"Other RE" is the total minus the three named technologies (computed). In the CSV, Solar = PV + CSP.

### 4.4 Generation by source, Stats SA industry survey (GWh)

| Survey (enterprise FY ending) | Coal | Nuclear | Diesel | HFO | Hydro | Wind | Solar | Pumped storage | Total | Edition used |
|---|---|---|---|---|---|---|---|---|---|---|
| Jul 2015-Jun 2016 | 201,141 | 12,305 | 4,108 | 959 | 783 | 2,126 | 2,151 | 2,934 | 226,507 | 2019 (revised) |
| Jul 2018-Jun 2019 | 203,891 | 11,686 | 1,208 | | 1,244 | 6,610 | 3,424 | 4,629 | 232,692 | 2021 (revised) |
| Jul 2020-Jun 2021 | 195,138 | 9,983 | 2,131 | | 1,593 | 6,512 | 5,679 | 4,797 | 225,833 | 2024 (revised) |
| Jul 2023-Jun 2024 | 177,335 | 8,226 | 5,182 | | 1,812 | 10,450 | 7,145 | 4,412 | 214,562 | 2024 (preliminary) |

Revisions between editions are large (see 6). Imports and exports from the same tables are in `ZAF_balance.csv`.

### 4.5 Capacity at 31 March (MW), `ZAF_capacity.csv`

Eskom stations, installed (nominal in brackets), and IPPs contracted to Eskom (nominal).

| At 31 March | Coal | Nuclear | OCGT | Pumped storage | Hydro | Wind (Sere) | Eskom total | IPP total | of which wind | IPP solar PV + CSP | IPP OCGT |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2016 | 38,548 (36,441) | 1,940 (1,860) | 2,426 | 1,400 | 661 (600) | 100 | 45,075 (42,810) | 3,392 | 970 | 965 + 200 | 588 |
| 2017 | 38,548 (36,441) | 1,940 (1,860) | 2,426 | 2,732 | 661 (600) | 100 | 46,407 (44,134) | 5,027 | 1,419 | 1,474 + 200 | 1,258 |
| 2018 | 40,180 (37,868) | 1,940 (1,860) | 2,426 | 2,732 | 661 (600) | 100 | 48,039 (45,561) | 4,779 | 1,978 | 1,474 + 300 | 1,005 |
| 2019 | 40,170 (36,479) | 1,940 (1,860) | 2,426 | 2,732 | 661 (600) | 100 | 48,029 (44,172) | 4,981 | 1,980 | 1,474 + 500 | 1,005 |
| 2020 | 41,658 (37,424) | 1,940 (1,860) | 2,426 | 2,732 | 661 (600) | 100 | 49,517 (45,117) | 5,206 | 1,980 | 1,699 + 500 | 1,005 |
| 2021 | 43,256 (38,773) | 1,940 (1,860) | 2,426 | 2,732 | 661 (600) | 100 | 51,115 (46,466) | 6,083 | 2,395 | 2,157 + 500 | 1,005 |
| 2022 | 44,013 (39,456) | 1,934 (1,854) | 2,426 | 2,732 | 661 (602) | 100 | 51,866 (47,145) | 6,831 | 3,063 | 2,212 + 500 | 1,005 |
| 2023 | 44,598 (39,099) | 1,934 (1,854) | 2,426 | 2,732 | 661 (602) | 100 | 52,451 (46,788) | 7,110 | 3,342 | 2,212 + 500 | 1,005 |
| 2024 | 44,598 (39,099) | 1,934 (1,854) | 2,426 | 2,732 | 661 (602) | 100 | 52,451 (46,788) | 7,495 | 3,342 | 2,287 + 500 | 1,005 |
| 2025 | 45,340 (39,177) | 1,934 (1,854) | 2,426 | 2,732 | 661 (602) | 100 | 53,193 (46,866) | 7,495 | 3,342 | 2,287 + 500 | 1,005 |
| 2026 | 46,139 (39,692) | 1,960 (1,880) | 2,397 | 2,732 | 661 (602) | 106 (100) | 53,995 (47,378) | 8,565 | 4,043 | 2,661 + 600 | 1,005 |

Other IPP rows: coal 460 and 455 MW (2016, 2017), "Other" 199 and 207 MW (2016, 2017), hydro 10-18 MW, landfill 8 MW (from 2018), biomass 25 MW (from 2022), "renewable with battery storage (RMIPPPP)" 150 MW (2024, 2025) and 205 MW (2026). In the CSV each capacity row is listed under the year the fiscal year starts (31 March 2026 = year 2025).

NTCSA estimated rooftop and other non-contracted PV: 2,574.3 MW (December 2022), 5,203.7 (December 2023), 6,165.2 (December 2024), 7,463.6 (November 2025, still shown as current in March 2026).

### 4.6 Trade (GWh), `ZAF_trade.csv`

Eskom international sales by partner, fiscal year (national source, contract partner):

| FY | Botswana | Eswatini | Lesotho | Mozambique | Namibia | Zambia | Zimbabwe | SAPP short-term market | Total sales | Imports (all partners) | Wheeling |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2015/16 | 1,099 | 1,044 | 205 | 8,281 | 1,746 | 344 | 252 | 494 | 13,465 | 9,703 | 3,930 |
| 2016/17 | 984 | 986 | 252 | 8,120 | 2,089 | 352 | 1,743 | 567 | 15,093 | 7,418 | 2,910 |
| 2017/18 | 147 | 839 | 276 | 8,326 | 2,147 | 362 | 2,250 | 921 | 15,268 | 7,731 | 2,266 |
| 2018/19 | 247 | 766 | 292 | 8,339 | 1,518 | 258 | 456 | 585 | 12,461 | 7,355 | 2,750 |
| 2019/20 | 1,261 | 1,011 | 426 | 8,358 | 2,013 | 238 | 1,245 | 637 | 15,189 | 8,568 | 2,491 |
| 2020/21 | 785 | 677 | 324 | 8,263 | 1,493 | 78 | 1,791 | 86 | 13,497 | 8,812 | 2,310 |
| 2021/22 | 851 | 713 | 341 | 8,215 | 1,653 | 6 | 1,456 | 63 | 13,298 | 8,500 | 2,499 |
| 2022/23 | 370 | 609 | 416 | 8,228 | 622 | 25 | 1,152 | 15 | 11,437 | 8,654 | 2,904 |
| 2023/24 | 179 | 710 | 370 | 7,662 | 423 | 83 | 927 | 8 | 10,362 | 9,150 | 2,449 |
| 2024/25 | 771 | 871 | 794 | 7,873 | 1,079 | 1,847 | 1,083 | 214 | 14,532 | 7,570 | 2,028 |
| 2025/26 | 1,013 | 796 | 654 | 7,674 | 1,212 | 1,002 | 62 | 911 | 13,324 | 4,090 | 3,103 |

The partner rows add up to the published total in every year. Eskom's 2017 report notes that the Lesotho figures include exports by Eskom Distribution International: 87 GWh in 2016/17 and 89 GWh in 2015/16 (PDF p.53).

Calendar totals (Stats SA border metering): see 4.1.

### 4.7 Peak (MW), `ZAF_peak.csv`

Calendar year, NTCSA (date of the annual peak; hour not published):

| Year | RSA contracted demand (incl. IOS) | Date | Residual demand (incl. IOS) | Date | Dispatchable generation | Date |
|---|---|---|---|---|---|---|
| 2016 | 34,913 | Mon 30 May | 34,488 | Thu 7 Jul | 34,181 | Thu 4 Aug |
| 2017 | 35,769 | Tue 30 May | 35,517 | Tue 30 May | 35,457 | Tue 30 May |
| 2018 | 35,345 | Tue 29 May | 34,907 | Tue 29 May | 34,256 | Mon 16 Jul |
| 2019 | 34,510 | Thu 30 May | 33,746 | Thu 30 May | 33,066 | Thu 30 May |
| 2020 | 34,155 | Tue 1 Sep | 32,756 | Wed 15 Jul | 32,384 | Wed 17 Jun |
| 2021 | 35,005 | Thu 22 Jul | 34,029 | Tue 8 Jun | 32,292 | Thu 15 Jul |
| 2022 | 34,666 | Thu 23 Jun | 33,136 | Thu 23 Jun | 31,756 | Thu 2 Jun |
| 2023 | 33,873 | Mon 10 Jul | 33,016 | Tue 30 May | 28,937 | Mon 10 Jul |
| 2024 | 33,485 | Tue 9 Jul | 32,044 | Mon 22 Jul | 31,547 | Mon 22 Jul |
| 2025 | 31,902 | Mon 7 Jul | 31,153 | Mon 7 Jul | 30,670 | Mon 7 Jul |

Eskom fiscal year, "total peak demand on integrated power system": 34,499 (2015/16), then the RSA contracted figure of the winter inside each fiscal year (34,913 for 2016/17 to 31,902 for 2025/26). Eskom's 2016 report gave 34,481 for 2015/16, later revised to 34,499. Calendar 2015 is not available: the oldest weekly report online is from 2021.

The same weekly reports give annual system energy (GWh, 1 January to 31 December): RSA contracted energy 238,069 (2016), 235,426, 235,482, 232,511, 220,630, 227,165, 227,337, 225,875, 219,649 and 209,554 (2025). Residual energy: 226,808 (2016) to 191,377 (2025). These are not in the CSVs.

### 4.8 Tariffs 2025, `ZAF_tariffs.csv`

All rates in c/kWh before VAT. 2025 is split: Tshwane changed its rates on 1 July 2025, Eskom on 1 April 2025.

| Customer | 1 Jan-31 Mar 2025 | 1 Apr-30 Jun 2025 | 1 Jul-31 Dec 2025 |
|---|---|---|---|
| **Tshwane household, domestic standard supply** (blocks applied per calendar month) | Block 1 (0-100 kWh) 270.33; Block 2 (101-400) 316.37; Block 3 (401-650) 344.68; Block 4 (>650) 371.58 | same | Block 1 297.90; Block 2 348.64; Block 3 379.84; Block 4 409.48 |
| Tshwane, 300 kWh a month (100 in Block 1, 200 in Block 2, computed) | 301.02 | 301.02 | 331.73 |
| Eskom direct, Homelight 20A | Block 1 (0-350 kWh) 190.28; Block 2 215.62 | 216.11, all kWh | 216.11 |
| Eskom direct, Homelight 60A | Block 1 (0-600 kWh) 232.31; Block 2 394.86 | 274.72, all kWh | 274.72 |
| Eskom direct, Homepower Standard | Block 1 (0-600 kWh) 245.54 | energy 268.78 + ancillary 0.41 + network demand 26.37 = 295.56 | 295.56 |
| **Industry: Eskom Megaflex**, ≤300 km, 500 V to <66 kV | high season (Jun-Aug): peak 602.34, standard 182.47, off-peak 99.11; low season (Sep-May): 196.46, 135.24, 85.80; plus ancillary 0.79, electrification and rural subsidy 15.56, affordability subsidy 9.23 | high season: 666.92, 166.73, 111.15; low season: 276.78, 155.62, 111.15; plus legacy 22.20, ancillary 0.39, electrification and rural subsidy 4.94, affordability subsidy 4.69 | same |

- The household that uses 300 kWh in the capital buys from the City of Tshwane (Pretoria), the municipal distributor. Tshwane's domestic standard tariff has no fixed charge (item 1.1). Indigent households get the first 100 kWh free and slightly lower block rates (item 1.2).
- Eskom's 2025/26 Homepower tariff adds daily fixed charges: for Homepower 1, network capacity R12.13, service and administration R3.27, generation capacity R0.72 per day. Homelight has none. Fixed charges are left out of the figures above, as the brief requires.
- Megaflex demand and fixed charges (left out): for 2025/26, generation capacity R8.09/kVA/month, transmission network R10.25/kVA/month, distribution network capacity R35.98/kVA/month, network demand R24.17/kVA/month, service R198.52 and administration R19.37 per day.
- **A single Megaflex "energy rate"** would be the customer's energy bill divided by its kWh. It depends on how much the customer uses in each of the six season and time-of-use slots. Eskom publishes no such weighting for the category. The published range for 2025/26 is 111.15 (off-peak) to 666.92 c/kWh (high-season peak). Most hours fall in the low-demand season (nine months), where the standard rate is 155.62 c/kWh. I did not compute a weighted average.
- USD at 17.88 ZAR per USD, before VAT: Tshwane 300 kWh 0.168 (January-June) and 0.186 (July-December); Homelight 20A 0.121 and 60A 0.154 (from April); Homepower 0.165; Megaflex 2025/26 off-peak 0.062, low-season standard 0.087, high-season peak 0.373.
- Taxes: VAT 15% on all rates. See `ZAF_fx_tax.md`.

## 5. Comparison with the explorer

### 5.1 Total generation and demand (GWh)

The explorer's `public/data/supply/ZAF.json` (Ember, refreshed 22 December 2026), against Stats SA P4141 (calendar, all producers, gross).

| Year | Stats SA gross generation | Ember generation | Ember vs Stats SA | Stats SA gen + imports - exports | Ember demand | Ember vs Stats SA |
|---|---|---|---|---|---|---|
| 2015 | 250,466 | 250,050 | -0.2% | 248,916 | 248,500 | -0.2% |
| 2016 | 253,138 | 252,810 | -0.1% | 247,144 | 246,820 | -0.1% |
| 2017 | 255,485 | 255,140 | -0.1% | 248,852 | 248,510 | -0.1% |
| 2018 | 256,411 | 256,300 | 0.0% | 251,712 | 251,600 | 0.0% |
| 2019 | 252,653 | 253,070 | +0.2% | 247,480 | 247,900 | +0.2% |
| 2020 | 239,547 | 240,740 | +0.5% | 235,729 | 236,920 | +0.5% |
| 2021 | 244,412 | 245,460 | +0.4% | 240,844 | 241,890 | +0.4% |
| 2022 | 234,910 | 239,111 | +1.8% | 233,401 | 237,601 | +1.8% |
| 2023 | 224,540 | 232,883 | +3.7% | 223,993 | 232,333 | +3.7% |
| 2024 | 235,834 | 247,614 | +5.0% | 232,061 | 246,314 | +6.1% |
| 2025 | 231,095 | 242,830 | +5.1% | 222,687 | 236,896 | +6.4% |

- 2015-2021: Ember's total and demand match Stats SA within 0.5%. Ember's demand matches Stats SA's generation plus border imports minus border exports.
- 2022-2025: Ember adds embedded solar that is outside Stats SA's scope. Ember's excess over Stats SA (4,201, 8,343, 11,780 and 11,735 GWh) is close to Ember's solar minus NTCSA's utility solar (4,108, 8,353, 11,799 and 13,048 GWh, see 5.2).
- 2024-2025: Ember's net imports differ from Stats SA's. Ember implies -1,300 (2024) and -5,934 GWh (2025). Stats SA gives -3,773 and -8,408. Ember's 2024 figure is close to Eskom's fiscal 2023/24 net imports (-1,212). I cannot tell which source Ember used.

### 5.2 Wind and solar (GWh)

| Year | NTCSA wind | Ember wind | NTCSA solar (PV + CSP) | Ember solar | Ember solar minus NTCSA |
|---|---|---|---|---|---|
| 2016 | 3,731 | 4,210 | 3,160 | 3,010 | -150 |
| 2017 | 5,081 | 7,020 | 4,013 | 3,940 | -73 |
| 2018 | 6,467 | 6,410 | 4,313 | 4,540 | 227 |
| 2019 | 6,625 | 6,630 | 4,882 | 5,400 | 518 |
| 2020 | 6,626 | 6,410 | 5,766 | 6,980 | 1,214 |
| 2021 | 8,359 | 8,650 | 6,725 | 7,840 | 1,115 |
| 2022 | 9,692 | 9,700 | 6,293 | 10,401 | 4,108 |
| 2023 | 11,613 | 11,600 | 6,390 | 14,743 | 8,353 |
| 2024 | 11,138 | 11,100 | 6,595 | 18,394 | 11,799 |
| 2025 | 11,333 | 11,310 | 6,489 | 19,537 | 13,048 |

- Wind: Ember matches NTCSA from 2018 (within 4%). Ember 2017 is 1,939 GWh (38%) above NTCSA. Ember 2016 is 13% above.
- Solar: the gap from 2020 is embedded and rooftop solar, which Ember estimates. No official source publishes rooftop generation. The official capacity estimate (NTCSA) is 7.5 GW in November 2025.

### 5.3 Other fuels: Eskom fiscal year against Ember calendar (GWh)

| Year | Eskom coal, FY starting that year | Ember coal | Eskom nuclear, FY | Ember nuclear | Eskom hydro + pumped storage, FY | Ember hydro | Eskom OCGT, FY | Ember oil | Ember bioenergy |
|---|---|---|---|---|---|---|---|---|---|
| 2015 | 199,888 | 227,300 | 12,237 | 12,240 | 688 + 2,919 | 730 | 3,936 | 3,990 | 320 |
| 2016 | 200,893 | 229,580 | 15,026 | 15,030 | 579 + 3,294 | 620 | 29 | 30 | 330 |
| 2017 | 202,106 | 228,700 | 14,193 | 14,190 | 709 + 4,479 | 780 | 118 | 120 | 390 |
| 2018 | 200,210 | 231,010 | 11,580 | 11,580 | 1,029 + 4,590 | 1,100 | 1,202 | 1,230 | 430 |
| 2019 | 194,357 | 225,260 | 13,252 | 13,250 | 688 + 5,060 | 740 | 1,328 | 1,360 | 430 |
| 2020 | 183,553 | 214,080 | 9,903 | 9,900 | 1,387 + 4,795 | 1,470 | 1,457 | 1,490 | 410 |
| 2021 | 184,568 | 210,920 | 12,355 | 12,350 | 1,943 + 4,743 | 2,020 | 1,826 | 3,270 | 410 |
| 2022 | 171,131 | 201,770 | 9,803 | 10,100 | 3,060 + 4,081 | 3,100 | 3,018 | 3,680 | 360 |
| 2023 | 166,607 | 192,290 | 8,172 | 8,100 | 1,448 + 4,386 | 2,000 | 3,634 | 3,680 | 470 |
| 2024 | 179,426 | 206,810 | 8,409 | 7,800 | 710 + 4,649 | 1,100 | 2,176 | 1,940 | 470 |
| 2025 | 165,431 | 197,538 | 11,618 | 10,210 | 2,416 + 4,406 | 1,820 | 811 | 1,945 | 470 |

- Nuclear 2015-2021: Ember equals Eskom's figure for the fiscal year starting in April of that year, to within rounding. Hydro and diesel follow the same pattern, with small additions (probably IPP small hydro and IPP diesel). So Ember shifts these fuels by three months. The DMRE energy balance does the same, and it is the likely upstream source.
- Coal: Ember is 27-32 TWh above Eskom's coal sent out. Ember's coal is the residual of the Stats SA gross total. It includes station own use (about 18 TWh a year in P4141), Sasol and other non-Eskom coal plants, and the timing difference of the other fuels. No official source gives national coal generation by calendar year. The Stats SA industry survey gives coal for all producers in four survey years: 201,141 (2015/16), 203,891 (2018/19), 195,138 (2020/21) and 177,335 GWh (2023/24). For those years Ember's coal (same calendar year as the survey's fiscal-year start) is 8-13% higher.
- Bioenergy (320-470 GWh in Ember): no official series. NTCSA's "other RE" (small hydro, biomass, landfill gas under NTCSA contracts) is 61-281 GWh. Own-use bagasse plants of sugar mills are not reported anywhere I found.
- Ember's 2022-2025 nuclear no longer matches the fiscal years exactly (2024: Ember 7,800; FY 2023/24 8,172; FY 2024/25 8,409).

### 5.4 Capacity (MW)

| Year | Eskom coal, installed at 31 March next | Ember coal | Koeberg | Ember nuclear | Eskom + IPP OCGT | Ember gas + oil | Eskom hydro + IPP hydro (no pumped storage) | Ember hydro | IPP solar (PV + CSP) | NTCSA rooftop estimate | Ember solar | Eskom + IPP wind | Ember wind |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2015 | 38,548 | 39,900 | 1,940 | 1,940 | 3,014 | 3,040 | 671 | 750 | 1,165 | - | 1,350 | 1,070 | 1,080 |
| 2016 | 38,548 | 39,900 | 1,940 | 1,940 | 3,684 | 3,710 | 675 | 750 | 1,674 | - | 1,900 | 1,519 | 1,470 |
| 2017 | 40,180 | 41,490 | 1,940 | 1,940 | 3,431 | 3,710 | 675 | 750 | 1,774 | - | 2,210 | 2,078 | 2,090 |
| 2018 | 40,170 | 42,290 | 1,940 | 1,940 | 3,431 | 3,710 | 675 | 750 | 1,974 | - | 2,510 | 2,080 | 2,090 |
| 2019 | 41,658 | 43,880 | 1,940 | 1,940 | 3,431 | 3,710 | 675 | 750 | 2,199 | - | 2,810 | 2,080 | 2,090 |
| 2020 | 43,256 | 44,680 | 1,940 | 1,940 | 3,431 | 3,710 | 679 | 750 | 2,657 | - | 3,710 | 2,495 | 2,520 |
| 2021 | 44,013 | 46,270 | 1,934 | 1,930 | 3,431 | 3,710 | 679 | 750 | 2,712 | - | 4,210 | 3,163 | 2,490 |
| 2022 | 44,598 | 45,890 | 1,934 | 1,940 | 3,431 | 3,710 | 679 | 750 | 2,712 | 2,574 | 5,710 | 3,442 | 3,160 |
| 2023 | 44,598 | 45,890 | 1,934 | 1,930 | 3,431 | 3,710 | 679 | 750 | 2,787 | 5,204 | 8,010 | 3,442 | 3,440 |
| 2024 | 45,340 | 46,690 | 1,934 | 1,930 | 3,431 | 3,710 | 679 | 750 | 2,787 | 6,165 | 9,060 | 3,442 | 3,440 |
| 2025 | 46,139 | 47,490 | 1,960 | 1,930 | 3,402 | 3,710 | 679 | 750 | 3,261 | 7,464 | 11,260 | 4,149 | 4,330 |

- The official figures are at 31 March of the following year. Ember's are probably at year end, so up to three months of additions differ.
- Coal: Ember is 1.3-2.3 GW above Eskom. Eskom's table leaves out non-Eskom coal plants (Kelvin, Sasol and other own-use plants; IPP coal 460 MW in 2016). No official table of them was found.
- Solar: Ember's 11,260 MW (2025) is close to IPP solar (3,261) plus NTCSA's rooftop estimate (7,464), 10,725 MW.
- Ember's "Gas" 1,290 MW: South Africa's open-cycle turbines burn diesel. Eskom has 2,397-2,426 MW and the IPP peakers 1,005 MW. Ember's gas plus oil (3,710) is 280 MW above.

### 5.5 Trade against Comtrade (GWh)

Totals:

| Year | Comtrade exports | Eskom sales (FY starting) | Eskom sales + wheeling | Stats SA outflow | Comtrade imports | Eskom imports (FY) | Eskom imports + wheeling | Stats SA inflow |
|---|---|---|---|---|---|---|---|---|
| 2015 | 9,940 | 13,465 | 17,395 | 14,609 | 10,322 | 9,703 | 13,633 | 13,059 |
| 2016 | 16,141 | 15,093 | 18,003 | 16,549 | 9,106 | 7,418 | 10,328 | 10,555 |
| 2017 | 14,422 | 15,268 | 17,534 | 15,201 | 7,315 | 7,731 | 9,997 | 8,568 |
| 2018 | 11,681 | 12,461 | 15,211 | 14,386 | 7,679 | 7,355 | 10,105 | 9,687 |
| 2019 | 14,482 | 15,189 | 17,680 | 14,977 | 7,816 | 8,568 | 11,059 | 9,804 |
| 2020 | 13,749 | 13,497 | 15,807 | 13,647 | 7,991 | 8,812 | 11,122 | 9,829 |
| 2021 | 14,530 | 13,298 | 15,797 | 13,705 | 7,605 | 8,500 | 10,999 | 10,137 |
| 2022 | 12,602 | 11,437 | 14,341 | 12,270 | 7,775 | 8,654 | 11,558 | 10,761 |
| 2023 | 10,628 | 10,362 | 12,811 | 11,256 | 8,040 | 9,150 | 11,599 | 10,709 |

Exports by partner, Comtrade (calendar) / Eskom sales (FY starting that year):

| Year | Botswana | Eswatini | Lesotho | Mozambique | Namibia | Zambia | Zimbabwe |
|---|---|---|---|---|---|---|---|
| 2015 | 1,159 / 1,099 | 798 / 1,044 | 354 / 205 | 7,630 / 8,281 | 0 / 1,746 | 0 / 344 | 0 / 252 |
| 2016 | 1,238 / 984 | 1,082 / 986 | 887 / 252 | 8,369 / 8,120 | 2,464 / 2,089 | 620 / 352 | 1,481 / 1,743 |
| 2017 | 301 / 147 | 767 / 839 | 973 / 276 | 8,333 / 8,326 | 1,970 / 2,147 | 291 / 362 | 1,788 / 2,250 |
| 2018 | 146 / 247 | 656 / 766 | 246 / 292 | 7,662 / 8,339 | 1,454 / 1,518 | 279 / 258 | 1,238 / 456 |
| 2019 | 998 / 1,261 | 990 / 1,011 | 424 / 426 | 9,044 / 8,358 | 2,059 / 2,013 | 200 / 238 | 767 / 1,245 |
| 2020 | 942 / 785 | 801 / 677 | 335 / 324 | 8,299 / 8,263 | 1,557 / 1,493 | 108 / 78 | 1,707 / 1,791 |
| 2021 | 1,240 / 851 | 932 / 713 | 0 / 341 | 8,277 / 8,215 | 2,242 / 1,653 | 0 / 6 | 1,838 / 1,456 |
| 2022 | 528 / 370 | 430 / 609 | 632 / 416 | 8,960 / 8,228 | 949 / 622 | 0 / 25 | 1,103 / 1,152 |
| 2023 | 148 / 179 | 648 / 710 | 377 / 370 | 7,964 / 7,662 | 577 / 423 | 44 / 83 | 871 / 927 |

- Comtrade's zeros (Namibia, Zambia, Zimbabwe 2015; Lesotho and Zambia 2021; Zambia 2022) are unreported values, not zero trade. Eskom sold to all of them.
- Comtrade's total exports are within 6% of Stats SA's border outflow in 2016-2023, except 2018 (19% below). Comtrade's 2015 total is 32% low because of the missing partners.
- Comtrade's Lesotho figures for 2016-2017 (887 and 973) are three to four times Eskom's sales (252 and 276). Comtrade's Botswana and Namibia figures are above Eskom's in 2016, 2021 and 2022. A possible reason is power wheeled through South Africa for third parties (for example Mozambique's EDM to Botswana or Lesotho), which customs may record as South African exports while Eskom excludes it from its sales. I could not confirm this.
- Imports: Comtrade has Mozambique only (plus Zambia in 2015, 824 GWh). Stats SA's border inflow is 1.3-3.0 TWh higher than Comtrade in 2016-2023 (2.7 TWh in 2015). Eskom's purchases plus wheeling are higher still. Physical imports include transit flows that are re-exported.

### 5.6 Tariffs

The explorer shows ZAF households at USD 0.125/kWh and industry at USD 0.095, unsourced. The official 2025 figures (before VAT, at 17.88 ZAR/USD):

- Households, Tshwane, 300 kWh: 0.168 (January-June) and 0.186 (July-December). With VAT: 0.194 and 0.213.
- Households, Eskom direct, Homelight 60A: 0.130 (January-March, Block 1) and 0.154 (from April). Homelight 20A: 0.106 and 0.121.
- Industry, Megaflex (≤300 km, 500 V to <66 kV), 2025/26: 0.062 off-peak to 0.373 high-season peak. Low-season standard: 0.087. No single figure is published.

## 6. Open doubts

1. **No calendar split by fuel.** The explorer's by-fuel series needs a choice: (a) Eskom fiscal years with IPPs unsplit, (b) the Stats SA survey (four years, mixed fiscal years), or (c) keep Ember's calendar labels, which are Eskom fiscal years for 2015-2021. Calendar 2025 by fuel is available only for wind, utility solar and "other RE".
2. **Where are IPPs counted in P4141?** Eskom ("national supplier") produced 200,082 GWh gross in 2025; all producers 231,095. Eskom's own stations sent out 195,702 (FY 2024/25) and 184,966 GWh (FY 2025/26). With station own use added (about 17,000 GWh for the national supplier in P4141), that is the size of the national supplier's figure. So the IPP output reported by Eskom (about 19,500 GWh a year) seems to sit in "all producers" only. The release does not say so. Also unclear: whether all private plants that wheel power to customers (allowed since 2023) are in the survey.
3. **Stats SA survey revisions.** The 2024 edition's Table F gives 2016 total generation as 237,168 GWh and 2019 as 242,307 GWh. The 2019 and 2021 editions give revised totals of 226,507 and 232,692 for the same years. The 2021 edition's preliminary 2021 total (215,377) was revised to 225,833. I used the latest edition that gives each year with a fuel split, and flag the conflict.
4. **IPP capacity 2024 and 2025.** Eskom's tables at 31 March 2024 and 2025 print an IPP total of 7,495 MW, but the technology rows add up to 7,335 MW. The 160 MW gap is unexplained.
5. **Peak hour.** NTCSA gives only the date of each annual peak. Eskom's glossary says peaks occur "traditionally between 7:00 and 10:00 as well as 18:00 to 20:00 in summer; and 6:00 to 9:00 as well as 17:00 to 19:00 in winter". The hour of the 7 July 2025 peak is not published.
6. **Peak definition.** RSA contracted demand is measured on the supply side (sent-out generation plus imports, plus renewables, plus interrupted load added back). I read it as including exports and pumping load. It excludes demand met by rooftop solar. The report does not state these points. The "dispatchable generation" series has no printed definition. Its annual energy (190,810 GWh in 2025) is close to residual demand (191,377), not to residual minus imports, so it seems to include imports and to leave out the added-back interruptions.
7. **Eskom peak labels changed.** The same fiscal-year numbers are called "Total peak demand on integrated power system" (2025 report) and "Peak demand (all contracted generation and demand side resources)" (2026 report). The second series is "after load curtailment" in 2025 and "Eskom generation only" in 2026. The 2026 label suggests a different concept with the same numbers.
8. **Wheeling partners.** Eskom gives wheeling only as a total. Who sends power to whom through South Africa is not published. Comtrade may count some of it as South African trade.
9. **Imports by partner.** Eskom says most imports come from Cahora Bassa (Mozambique), but no split is published. Mozambique's records (see sources/MOZ.md) would be needed.
10. **Mozal.** Sales to Mozal are inside "Mozambique" (about 8 TWh a year). Mozal went into care and maintenance in March 2026, so exports to Mozambique will drop sharply from FY 2026/27.
11. **Tariff rates are read from images.** The Eskom tables and the 2024/25 Tshwane gazette are images inside the PDFs. I read them visually at high resolution. The 2025/26 Tshwane gazette has a text layer.
12. **Exchange rate.** The 2025 average (17.88) is my average of SARB daily rates. A SARB-published annual average was not found.

## 7. Sources tried without result

- **Eskom Data Portal hourly data (calendar 2025).** Not downloadable. The public CSV files cover only the last 7 days ("System hourly actual and forecasted demand", "Station build-up for the last 7 days", "Weekly peak demand"), and their links on the portal pages returned HTTP 404 on 22 December 2026 (for example https://www.eskom.co.za/dataportal/wp-content/uploads/2026/07/System_hourly_actual_and_forecasted_demand.csv). Longer histories are supplied through a "data request form" that asks for personal details. I did not use it. The Internet Archive index returned errors (HTTP 503), so I could not look for archived files. The portal publishes no annual peak. The weekly reports above do.
- **Stats SA time-series page** (https://www.statssa.gov.za/?page_id=1847): blocked by a bot filter. I found the file link through web.archive.org and downloaded it from Stats SA directly.
- **DMRE/DEE energy balances**: the live site (energy.gov.za) has an expired certificate; dmre.gov.za timed out. The 2020 balance is not in the Internet Archive. The balances were not used because of the fiscal-year problem.
- **2022-2025 national energy balance**: not found online.
- **IPP Office (REIPPPP) quarterly reports**: no 2025 report found by search. Not needed, because NTCSA's calendar series covers the same plants.
- **NERSA "Monitoring renewable energy performance of power plants" (issues 25-26)**: known only from press reports. The PDFs were not located.
- **NERSA electricity supply statistics**: no recent edition found.
- **SARS trade statistics**: not checked directly. Comtrade's South African data come from SARS customs.
- **SARB annual average exchange rate**: Quarterly Bulletin tables load through scripts; the web API returned nothing for the monthly and annual codes I tried.
- **VAT Act text**: the SARS PDF URL I tried returned HTTP 404.
- **Calendar 2015 peak**: the oldest weekly system status report online is from 2021 (it starts at 2016).

## Exchange rate and taxes (tariff)


Access date for all sources: 22 December 2026.

## Exchange rate, 2025

**17.88 rand per US dollar** (17.8829), the simple average of the 250 daily rates the South African Reserve Bank (SARB) published for 2 January to 31 December 2025.

- Series: SARB "Rand per US Dollar", code EXCX135D. SARB's definition: "Weighted average of the banks' daily rates at approximately 10:30 am. Weights are based on the banks' foreign exchange transactions."
- Source: SARB web API, https://custom.resbank.co.za/SarbWebApi/WebIndicators/Shared/GetTimeseriesObservations/EXCX135D/2025-01-01/2025-12-31 (JSON, 250 observations). The series code comes from the SARB current market rates feed, https://custom.resbank.co.za/SarbWebApi/WebIndicators/CurrentMarketRates.
- Saved: `data-source/raw/ZAF/SARB/SARB_EXCX135D_2025_daily.json` and `data-source/raw/ZAF/SARB/SARB_CurrentMarketRates_20261222.json`.
- I computed the average myself from the published daily values. I did not find a SARB annual average for 2025 in a form I could open. The Quarterly Bulletin xlsx and table pages load through scripts, and the web API returned nothing for the monthly and annual codes I tried (KBP5339M, KBP5339J, EXCX135M). The September 2026 Quarterly Bulletin table KB522 that I opened (`SARB/KB522_Sep2026.pdf`) gives effective exchange rates, not rand per dollar.
- First and last values: 18.7604 on 2 January 2025, 16.5980 on 31 December 2025. The rand strengthened through the year, so the rate in force on a given tariff date differs from the average.

## Value-added tax (VAT)

- **Rate: 15%** for all of 2025.
- Legal basis: Value-Added Tax Act 89 of 1991, section 7(1). I did not obtain the text of the Act (the SARS copy I tried returned an error), so the rate is cited from the two documents below.
- The 2025 Budget (March 2025) proposed raising VAT to 15.5% from 1 May 2025. The increase was withdrawn. National Treasury, "Treasury on reversal of VAT increase", 24 April 2025: the Rates and Monetary Amounts and Amendment of Revenue Laws Bill "proposes to maintain the Value-Added Tax (VAT) rate at 15 per cent from 1 May 2025". URL: https://www.gov.za/news/media-statements/treasury-reversal-vat-increase-24-apr-2025. Saved: `data-source/raw/ZAF/Tax/Treasury_reversal_VAT_increase_24Apr2025.html`.
- Eskom: "The standard prices as specified in this Schedule include value-added tax (VAT) at the current prescribed tax rate of 15%." The schedule prints every rate twice, excluding and including VAT. Schedule of standard prices 1 April 2025 to 31 March 2026, section 9 "Value-added tax", PDF p.10. The 2024/25 schedule has the same clause on PDF p.9. Both saved under `data-source/raw/ZAF/Tariffs/`.
- City of Tshwane: Schedule 2 "Supply of electricity", Part I is headed "Energy, demand and fixed demand charges (excluding VAT)". VAT at 15% is added to the bill. 2025/26: Gauteng Provincial Gazette No. 217, 18 June 2025, PDF p.102. 2024/25: Gazette No. 214, 19 June 2024, PDF p.3.

## Other levies

- Eskom's 2025/26 tariffs carry several separate c/kWh charges inside the published rates. They are not taxes. For Megaflex they are a legacy charge, an ancillary service charge, an electrification and rural network subsidy charge and an affordability subsidy charge (Table 3, PDF p.16). For Homepower they are an ancillary service charge and a network demand charge (Table 12, PDF p.29). They are listed in `ZAF_tariffs.csv`.
- South Africa levies an environmental levy on electricity generated from non-renewable sources. It is charged to generators, not shown on customer bills. I did not open its legal text, and no customer tariff document I used mentions it.
- Municipal surcharges: Tshwane's Part I rates are the full energy rates. Part II covers connection, erf quota and other once-off charges, not per-kWh levies.

## Rates in force during 2025

| Supplier | Tariff year | In force | Increase approved by NERSA |
|---|---|---|---|
| Eskom, direct (non-local authority) customers | 2024/25 | 1 Jan to 31 Mar 2025 | 12.74% average adjustment for 2024/25 (Eskom Tariff and Charges Booklet 2025/2026, Appendix G, PDF p.56) |
| Eskom, direct customers | 2025/26 | 1 Apr to 31 Dec 2025 | 12.74% from 1 April 2025; tariffs restructured, approved by NERSA on 11 March 2025 (booklet PDF p.6); the schedule cites restructured rates approved by NERSA on 18 February 2025 (schedule PDF p.1) |
| Eskom, bulk sales to municipalities | 2025/26 | from 1 Jul 2025 | 11.32% (booklet PDF p.6) |
| City of Tshwane, households | 2024/25 | 1 Jan to 30 Jun 2025 | Council resolution, Gazette No. 214 of 19 June 2024 |
| City of Tshwane, households | 2025/26 | 1 Jul to 31 Dec 2025 | Council resolution, Gazette No. 217 of 18 June 2025 |

Booklet: Eskom, Tariff and Charges Booklet 2025/2026, https://www.eskom.co.za/distribution/wp-content/uploads/2025/06/Tariff-booklet.pdf, saved as `data-source/raw/ZAF/Tariffs/Eskom-Tariff-booklet-2025-26.pdf`.
