# Somalia (SOM): data review, lot 5

**Decisions in the explorer (21 December 2026), where they differ from the text below:**

- Generation UNSD 2015-2021, capacity UNSD 2015-2023 (public plants). Tariff: the Mogadishu rate for every customer.


Access date for every source: 2026-12-20. All saved documents are under `data-source/raw/SOM/` in the repo (gitignored).

Somalia has several administrations. Each figure below names the territory it covers. Figures for different territories are never added together here. No Somali authority publishes a national total for generation, consumption or installed capacity.

## 1. Summary

| Block | Coverage | Source | Status |
|---|---|---|---|
| Generation | 2015-2021 by fuel (thermal, solar, wind, total); solar also 2022-2023. Main-activity producers only. Territory not stated. | UN Statistics Division (UNSD) energy database, values without the estimate flag (tier 3) | No national source exists. UNSD is the only usable series. UNSD values for 2022-2024 (except solar) are estimates and are left out. |
| Capacity | UNSD 2015-2023 (wind to 2024), main-activity plants. Somaliland 2021 (135 MW). EAPP Q2 2025 (320 MW). | UNSD; Somaliland Ministry of Planning; EAPP website | No national total from a Somali authority. Partial and regional figures only. |
| Balance | Banadir sub-grid (Mogadishu) consumption 2022-2024 | Federal Ministry of Energy and Water Resources (MoEWR), Generation and Transmission Plan 2025 | No national balance exists. Mogadishu alone is above Ember's national demand. |
| Trade | None | None | No interconnector in operation. No official flow published. Header-only CSV. |
| Peak | None | None | Not published by any utility or ministry. Header-only CSV. |
| Tariffs | Six federal member state cities (report of Sep 2025). Somaliland 2025. | MoEWR report 2022-2025; Somaliland Ministry of Planning; news reports of ministry and company statements | Single rate per kWh. No household or industry split is published anywhere. |
| Exchange rate | 2025 average 30,103 SOS per USD | Central Bank of Somalia, Annual Report 2025 | Found. Tariffs are in USD, so not needed. |
| Taxes | Federal 5% sales tax since 18 Aug 2024. Somaliland GST 5%. | Ministry of Finance (via SONNA); Somaliland Ministry of Finance Development | Whether tariffs include tax is not stated. See `SOM_fx_tax.md`. |

## 2. Definitions

- **Territories.** "Federal Government" means the Federal Government of Somalia in Mogadishu (Banadir region). Federal member states are Puntland, Galmudug, Hirshabelle, Jubaland and South West State. "Somaliland" means the territory administered from Hargeisa. It has its own ministries and statistics office. The explorer also has a separate Somaliland entity (`public/data/trade/SOL.json`, status "none").
- **Sub-grids.** MoEWR plans by "sub-grid". The Banadir sub-grid is Mogadishu. The Northwestern sub-grid is the Somaliland area. The Northeastern sub-grid is the Puntland area. The Central sub-grid covers Galmudug and Hirshabelle. Southern is Jubaland. Southwestern is South West State. These are planning areas, not interconnected grids.
- **ESP.** Electricity Service Provider. All supply is by private, vertically integrated companies with isolated town networks (MoEWR plan 2025, PDF p.8).
- **Main activity and autoproducers (UNSD).** Main-activity producers sell electricity to others. Autoproducers generate mainly for their own use. For Somalia every UNSD autoproducer value is flagged as an estimate.
- **UNSD estimate flag.** UNdata footnote "1" means "Estimate". Values with that flag are excluded. A total is also excluded when one of its parts is flagged. This is why UNSD "gross production" is not used: it includes estimated autoproducer generation.
- **Fuel labels.** UNSD reports "combustible fuels" without a fuel split. Following the brief, this is labelled "Thermal". MoEWR says generation is almost all high-speed diesel (plan 2025, PDF p.8 and p.23).
- **"Electrical Consumption" (MoEWR Table 3-7).** Data reported by each ESP. The plan does not say whether it is energy sold or energy sent out. It also does not say whether years are calendar years.
- **Tariffs.** All Somali tariffs found are a single price per kWh in USD. No source splits households from industry. No block structure is published.

## 3. Sources

### Used in the CSVs

1. **UN Statistics Division, Energy Statistics Database (UNdata)**, Somalia (country code 706), last update 2026-12-11.
   - Electricity: https://data.un.org/Data.aspx?d=EDATA&f=cmID%3aEL%3bcrID%3a706. Saved `UNdata/UNdata_EDATA_EL_SOM.csv` and pages `_p1` to `_p12.html`.
   - Capacity: https://data.un.org/Data.aspx?d=EDATA&f=cmID%3aEC%3bcrID%3a706. Saved `UNdata/UNdata_EDATA_EC_SOM.csv` and pages `_p1` to `_p6.html`.
   - Database notes, "The 2021 United Nations Energy Statistics Database" (Dec 2023), PDF p.3 (printed p.2): the UNSD questionnaire is the primary source; supplementary data come from national, regional and international publications, including AFREC; UNSD makes estimates where official data are incomplete. There is no Somalia country note. Saved `UNdata/Energy_Statistics_Database_notes_UNdata.pdf`.
2. **MoEWR (Federal Government of Somalia), "Optimized Cost Electricity Generation and Transmission Development Plan for Somalia", June 2025**, posted 8 July 2025 as "Somalia Generation and Transmission Plan 2025". https://moewr.gov.so/wp-content/uploads/2025/07/Somalia-Generation-and-Transmission-Plan-2025-MoEWR.pdf. Saved `MoEWR/Somalia-Generation-and-Transmission-Plan-2025-MoEWR.pdf`. Printed page numbers equal PDF page numbers ("Page n/250"). Pages used:
   - p.8: isolated ESP networks, high-speed diesel, losses up to 50%.
   - p.23: "Tariffs are between the highest in the world (0.61 US$ kW/hour on average across the Country)".
   - p.24-26, Tables 2-2 to 2-4: ESPs by town, with losses.
   - p.27, Table 2-5: installed capacity from ESPs, by sub-grid (not dated).
   - p.36, Table 3-7: "Electrical Consumption (MWh)" 2015-2024 for six ESPs, including BSE, MPS and BECO in Mogadishu. Data collected from ESPs during 2025.
   - p.37, Tables 3-9 and 3-10: the same for twelve other ESPs.
   - p.40-41, section 3.2.6: Mogadishu 2022 generation reported by MPS and BSE.
   - p.41-42, Table 3-20: Mogadishu demand forecast (2023 and 2024 base values).
   - p.52, section 3.4.1 and Table 3-21: "BAU demand" 2024 by sub-grid.
3. **MoEWR, "Waxqabadka Wasaaradda Tamarta & Kheyraadka Biyaha Soomaaliya 2022-2025"** (achievements report, infographic, PDF created 7 Sep 2025). https://moewr.gov.so/wp-content/uploads/2025/09/Wax-qabadka-Wasaaradda-Tamarta-Kheyraadka-Biyaha-2022-2025.pdf. Saved `MoEWR/Wax-qabadka-Wasaaradda-Tamarta-Kheyraadka-Biyaha-2022-2025.pdf`. PDF p.7 (no printed page number), chart "Isbedelka qiimaha korontada" (change in electricity price). Columns: "Qiimaha hadda" (current price), "Qiimaha lasoo jeediyay" (proposed price), reduction in %. Values read from chart labels. No unit printed. The same page reports 8.1 MW solar and 37.4 MWh batteries installed under the World Bank SESRP project.
4. **Republic of Somaliland, Ministry of Planning and National Development (MoPND), "Energy and Extractives Sector: NDP III Priorities 2025-2027"** (PDF dated 15 Dec 2025, posted 19 Jan 2026). https://mopnd.govsomaliland.org/site/downloadfile/file/MjAyNi8wMS8yMDI2LTAxLTE5LTA4LTI3LTIzLTkwMTEtMTc2ODgxMTI0My5wZGY%3D. The site timed out (HTTP 522). Retrieved from web.archive.org capture 20260516053340. Saved `Somaliland/MoPND_Energy_and_Extractives_Sector_NDPIII_Priorities_2025-2027.pdf`. Pages used:
   - PDF p.4 (printed p.1): tariffs "recently reduced to USD 0.59 in Burao, Gabiley and Borama, and to USD 0.20 in Berbera", after a campaign launched in September 2025.
   - PDF p.6 (printed p.3): renewables 16.2% of installed capacity; average tariffs down 35% in major towns; 80.7% of urban households connected.
   - PDF p.10 (printed p.7): indicator EEX-1.A, installed capacity through regulated ESPs in urban areas, baseline (2021) 135 MW, target (2027) 185 MW; losses 31.9% (baseline).
5. **Eastern Africa Power Pool, website country page "Somalia"**. https://eappool.org/members/country.php?c=som. Saved `EAPP/eappool_country_som.html`. "320 MW reported to EAPP: other 285, solar PV 34, wind 1; effective 178.15", as of 2025-Q2. The page cites an unpublished EAPP workbook ("EAPP total Energy and Peak Demand for 2025 (workbook) (2026)"). Peak 320 MW is flagged by EAPP itself as suspect. Regional tier.
6. **Central Bank of Somalia, Annual Report 2025.** See `SOM_fx_tax.md`. Saved `CBS/CBS_Annual-Report_2025.pdf`.
7. **Geeska (news), "Somaliland cuts electricity tariffs to ease energy costs", 7 Nov 2025.** Reports a statement of the Somaliland Ministry of Energy and Minerals. https://www.geeska.com/en/somaliland-cuts-electricity-tariffs-ease-energy-costs. Saved `News/Geeska_2025-11-07_somaliland_tariff_cut.html`. Secondary source.
8. **Dawan Africa (news), "Mogadishu power firms raise tariffs by 5 cents amid fuel price surge", 25 Oct 2026.** Reports a joint company press release. https://www.dawan.africa/news/mogadishu-power-firms-raise-tariffs-by-5-cents-amid-fuel-price-surge. Saved `News/Dawan_2026-10-25_mogadishu_tariffs.html`. Secondary source.
9. **Tax sources.** See `SOM_fx_tax.md` (SONNA 16 Aug 2024; FGS Quarterly Financial Report Q2 2019; Somaliland Ministry of Finance Development tax page).

### Read and cited in this report, but not used in the CSVs

10. **Somali National Bureau of Statistics (SNBS), Statistical Abstract 2024**, first edition, November 2024. https://nbs.gov.so/wp-content/uploads/2025/03/Statistical-Abstract-2024.pdf. Saved `NBS/Statistical-Abstract-2024.pdf`.
    - PDF p.54 (printed p.41): "The current installed generation capacity is approximately 106 MW." No date, no coverage, no fuel split.
    - PDF p.53 and p.55 (printed p.40 and 42), Table 4.1: 61.9% of the population has access to electricity. Source: Integrated Household Budget Survey 2022.
    - PDF p.56 (printed p.43), Table 4.5 "fuel shares of electricity generation 2021", source "AFREC database": geothermal 43.6%, hydro 36.4%, wind 11.5%, fossil 6.5%. This cannot describe Somalia (see doubts).
    - PDF p.45 (printed p.32), Table 3.15: exchange rate 2010-2022 from CBS.
11. **SNBS, "SDG 7 Affordable and Clean Energy Indicators Report"** (file "Progress-in-SDG-Energy-Indicator.pdf", posted Jan 2026). https://nbs.gov.so/wp-content/uploads/2026/01/Progress-in-SDG-Energy-Indicator.pdf. Saved `NBS/Progress-in-SDG-Energy-Indicator.pdf`. PDF p.5 (printed p.ii): World Bank reports "provided the bulk of the available data". PDF p.23 (printed p.14), Figure 1.2: "Estimated Energy" by sub-grid for 2017, 2022, 2027, 2037 (from the 2018 Power Master Plan; projections, not data).
12. **African Energy Commission (AFREC), "NEIS Diagnostic Report and Action Plan", Somalia, July 2025.** https://au-afrec.org/sites/default/files/2026-04/DiagActionPlan-somalia.pdf. Saved `AFREC/DiagActionPlan-somalia.pdf`. PDF p.8: a National Energy Information System focused on electricity works since late 2024. PDF p.15: energy balances compiled since 2000 "though no public dissemination has been found"; MoEWR sends statistics to the IEA every year and to UNSD; the latest balance given to AFREC is for 2022; "approximately 106 MW installed thermal capacity and around 40 MW of solar capacity in 2024" (citing the SNBS abstract and IRENA).
13. **Somaliland Ministry of Energy and Minerals (MoEM), "Energy Booklet"** (PDF created May 2024, posted 20 Jan 2025). https://moem.govsomaliland.org/site/downloadfile/file/MjAyNS8wMS8yMDI1LTAxLTIwLTEyLTUyLTUwLTY0MTUtMTczNzM3NzU3MC5wZGY%3D (via web.archive.org capture 20251129013043). Saved `Somaliland/MoEM_Energy_Booklet.pdf`. PDF p.8 (printed p.8): "total installed capacity in Somaliland which is now estimated at 150MW up from 80 MW in 2016". PDF p.10: tariffs down about 35% in assessed towns; losses 40% in 2016.
14. **MoEWR SESRP infographic** (posted Nov 2023). https://moewr.gov.so/wp-content/uploads/2023/11/updated-version.pdf. Saved `MoEWR/updated-version.pdf`. Panel "Tariffs costs comparisons within the country": Mogadishu USD 0.25-0.55, Hargeisa 0.75, Berbera 0.5, Garowe 0.79 per kWh. Undated (project baseline 2022).
15. **MoEWR tariff and licensing regulations 2023** (Somali, .docx). https://moewr.gov.so/wp-content/uploads/2020/07/Xeer-nidaamiyaha-Tariifada-Korontada-1.docx and https://moewr.gov.so/wp-content/uploads/2020/07/XEER-NIDAAMIYAHA-RUKHSADDA-KORONTADA.docx. Saved in `MoEWR/`. Procedure only. No rates.
16. **EAPP Power Balance Statement 2023** (published March 2025), copied to `EAPP/EAPP_pbs-2023.pdf`. PDF p.4: Somalia is not included "because of lack of information". PDF p.7, Table 1, rows 34-35: two planned Ethiopia-Somalia links of 500 MW each. PDF p.31: the Somalia system is a separate synchronous area.
17. **EAPP Quarterly Bulletins 09 and 15**, copied to `EAPP/`. Bulletin 09, PDF p.6: ESIA workshop (29 Apr to 2 May 2024) for the Ethiopia-Somalia 400 kV interconnector, phase 1 Jijiga to Tog Wajaale, 73.1 km. Bulletin 15, PDF p.9: the Ethiopia-Somalia 500 kV interconnector was "expected to reach board approval in March 2026".
18. **Capital (Ethiopia), 25 Sep 2022**, "Somaliland forms one power unit to receive Ethiopia's energy". Saved `News/CapitalEthiopia_2022-09-25_wajaale.html`. One sentence: Wajaale "is accessing Ethiopian power for cheap". No supplier, volume or date.
19. **Dawan Africa, 28 Oct 2026 and 10 Dec 2026** (news). Saved `News/Dawan_2026-10-28_minister_tariffs.html` and `News/Dawan_2026-12-10_somaliland_69cents.html`. Tariff changes in 2026 (outside the 2025 scope).
20. **MoEWR Annual Report 2022-2023**, saved `MoEWR/MoEWR-Annual-Report-2022-2023.pdf`. Institutional only (Electricity Act 2023, National Electricity Authority). No statistics.

## 4. The series

### 4.1 Generation (GWh), UNSD, main-activity producers, calendar year, territory not stated

Values without the estimate flag only. Empty cells are flagged estimates or not reported.

| Year | Thermal | Solar | Wind | Total main activity |
|---|---|---|---|---|
| 2015 | 293 | 0 | 5 | 298 |
| 2016 | 304 | 7 | 5 | 316 |
| 2017 | 318 | 11 | 6 | 335 |
| 2018 | 338 | 11 | 6 | 355 |
| 2019 | 360 | 11 | 6 | 377 |
| 2020 | 370 | 24 | 6 | 400 |
| 2021 | 381 | 37 | 6 | 424 |
| 2022 | (384, estimate) | 66 | (6, estimate) | (456, estimate) |
| 2023 | (405, estimate) | 72 | (6, estimate) | (483, estimate) |
| 2024 | (419, estimate) | (79, estimate) | (6, estimate) | (504, estimate) |

Left out (all flagged estimates by UNSD): autoproducer generation (110-145 GWh a year), net production, losses, final consumption, and gross production 2022-2025. Gross production 2015-2021 (433 to 534 GWh) is not flagged, but it includes the estimated autoproducer part, so it is also left out.

### 4.2 Installed capacity (MW)

UNSD, main-activity (public) plants, net capacity, year end. Territory not stated.

| Year | Thermal | Solar | Wind | Total main activity |
|---|---|---|---|---|
| 2015 | 246 | 1 | 3 | 250 |
| 2016 | 253 | 6 | 3 | 262 |
| 2017 | 261 | 10 | 4 | 274 |
| 2018 | 273 | 10 | 4 | 287 |
| 2019 | 285 | 11 | 4 | 300 |
| 2020 | 289 | 20 | 4 | 313 |
| 2021 | 300 | 24 | 4 | 328 |
| 2022 | 303 | 38 | 4 | 345 |
| 2023 | 306 | 50 | 4 | 360 |
| 2024 | (320, estimate) | (57, estimate) | 4 | (381, estimate) |

The 2017 parts add to 275, one more than the total (rounding in the source). UNSD self-producer capacity (70 to 100 MW) is flagged as an estimate and is left out.

Other capacity figures:

| Territory | Date | MW | Source | In CSV |
|---|---|---|---|---|
| Somaliland, urban regulated ESPs | 2021 (NDP III baseline) | 135 | MoPND sector booklet, PDF p.10 | Yes |
| Not stated ("reported to EAPP") | Q2 2025 | 320 (other 285, solar 34, wind 1; "effective" 178.15) | EAPP website, citing an unpublished workbook | Yes |
| Somaliland | "now" (booklet of 2024) | 150, "estimated" | MoEM Energy Booklet, PDF p.8 | No: the source calls it an estimate |
| Somaliland | 2016 | 80 | Same sentence | No: same sentence |
| Somalia, not stated | not dated | about 106 ("approximately") | SNBS Statistical Abstract 2024, PDF p.54 | No: no date, approximate |
| ESPs surveyed in five federal sub-grids (no Somaliland) | not dated | PV 11.8, wind 0.75, diesel 95.2 (parts add to 83.6) | MoEWR plan 2025, Table 2-5, PDF p.27 | No: undated, partial, total inconsistent with its parts |

### 4.3 Balance: Banadir sub-grid (Mogadishu) consumption, GWh

MoEWR plan 2025, Table 3-7, PDF p.36. ESP data. Year basis not stated.

| Year | BSE | MPS | BECO Mogadishu | Sum of three (computed here) |
|---|---|---|---|---|
| 2015 | 18.5 | 31.9 | not reported | not complete |
| 2016 | 24.6 | 35.1 | not reported | not complete |
| 2017 | 32.0 | 38.6 | not reported | not complete |
| 2018 | 32.3 | 42.5 | not reported | not complete |
| 2019 | 43.0 | 46.7 | not reported | not complete |
| 2020 | 57.0 | 51.4 | not reported | not complete |
| 2021 | 80.1 | 56.5 | not reported | not complete |
| 2022 | 105.2 | 62.2 | 331.8 | 499.1 |
| 2023 | 112.6 | 83.9 | 385.2 | 581.7 |
| 2024 | 120.0 | 127.6 | 446.8 | 694.4 |

For 2024 the plan itself says the three ESPs "summed up in 2024 to about 700 GWh" and that this "must be considered as the current consumption of the grid" (PDF p.52). Only 2022-2024 are in the CSV, because BECO is missing before 2022.

Consumption reported by other ESPs (Tables 3-7, 3-9, 3-10), 2024, GWh: Al-Towba Beledweyne 2.7; Dayah Beledweyne 5.6; BECO Baidoa 6.8; GECO Galkayo 7.6; NEPCO Galkayo 9.3; NEPCO Goldogob 0.9; NECSOM Garowe 23.3; PEPCO Bosaso 23.7; WESCO Kismayo 2.6; Sool Power 7.9; BECO Barawe 1.9; Shebelle 1.1; ENEE Qardho 4.2; Hilaac Dhusamareb 11.6. These are single companies. They do not cover any state completely, so they are not summed and not put in the CSV. No ESP from Hargeisa, Burao, Berbera or Borama is included. Sool Power is in Laascaanood (Sool region), an area whose administration is disputed.

Not used: Table 3-21 (PDF p.52), "BAU demand" 2024 by sub-grid (Banadir 700, Northwestern 400, Northeastern 93, Central 49, Southern 58, Southwestern 29; total 1,328 GWh). The plan says the Northwestern value "has been estimated" from secondary data and that other sub-grids were completed with secondary data. It is a planning baseline, not a statistic.

### 4.4 Trade

No official flow exists. There is no interconnector in operation. Ethiopian sources (EEP Facts and Brief 2024, Ethiopian Energy Sector Brief 2026, National Bank of Ethiopia annual report 2024/25, all saved under `data-source/raw/ETH/`) list no electricity exports to Somalia or Somaliland. The Wajaale lead is one sentence in a 2022 Ethiopian newspaper, with no supplier or volume.

### 4.5 Peak

No peak demand is published for any territory or utility. MoEWR Table 3-20 gives 103.2 MW (2023) and 123.9 MW (2024) for Mogadishu, but these are the starting values of a forecast table, derived from energy and a load factor. EAPP shows 320 MW and flags it as suspect.

### 4.6 Tariffs (USD per kWh, single rate, no customer split published)

| Place (territory) | 2025 value | Dates | Source |
|---|---|---|---|
| Mogadishu (Banadir) | 0.41 | current at 7 Sep 2025 | MoEWR report 2022-2025, PDF p.7 (chart label) |
| Garowe (Puntland) | 0.59 | same | same |
| North Galkayo (Puntland) | 0.90 | same | same |
| South Galkayo (Galmudug) | 0.79 | same | same |
| Kismayo (Jubaland) | 0.70 | same | same |
| Baidoa (South West State) | 0.90 | same | same |
| Somaliland except Berbera | 0.73 | June 2022 to 30 Nov 2025 | Geeska (news, citing MoEM) |
| Somaliland except Berbera | 0.59 | from 1 Dec 2025 | Geeska (news, citing MoEM); MoPND booklet confirms 0.59 in Burao, Gabiley and Borama |
| Berbera (Somaliland) | 0.20 | 2025, date not stated | MoPND booklet, PDF p.4 |
| Mogadishu, by company | BECO 0.41; Blue Sky Energy 0.41; Mogadishu Power 0.33 | until 24 Oct 2026; start not stated | Dawan (news, citing a company press release) |

Proposed prices in the same MoEWR chart (not in force): Mogadishu 0.30, Garowe 0.42, South Galkayo 0.55, North Galkayo 0.65, Kismayo 0.54, Baidoa 0.64. Fixed and demand charges: none published. Changes after 2025 (not in CSV): Mogadishu companies added USD 0.05 per kWh from 25 Oct 2026 (BECO and Blue Sky 0.46, Mogadishu Power 0.38); Somaliland raised its rate to 0.69 in December 2026 (Dawan, 10 Dec 2026).

## 5. Comparison with the explorer (Ember) and EAPP flows

### Generation (GWh)

| Year | Ember oil | UNSD thermal | Ember solar | UNSD solar | Ember wind | UNSD wind | Ember total | UNSD main-activity total |
|---|---|---|---|---|---|---|---|---|
| 2015 | 350 | 293 | 0 | 0 | 0 | 5 | 350 | 298 |
| 2016 | 350 | 304 | 10 | 7 | 0 | 5 | 360 | 316 |
| 2017 | 350 | 318 | 10 | 11 | 10 | 6 | 370 | 335 |
| 2018 | 350 | 338 | 8 | 11 | 10 | 6 | 368 | 355 |
| 2019 | 350 | 360 | 12 | 11 | 10 | 6 | 372 | 377 |
| 2020 | 340 | 370 | 36 | 24 | 10 | 6 | 386 | 400 |
| 2021 | 340 | 381 | 74 | 37 | 10 | 6 | 424 | 424 |
| 2022 | 340 | estimate only | 102 | 66 | 10 | estimate only | 452 | estimate only |
| 2023 | 340 | estimate only | 141 | 72 | 10 | estimate only | 491 | estimate only |
| 2024 | 340 | estimate only | 213 | estimate only | 10 | estimate only | 563 | estimate only |

- Ember's oil is flat (350 then 340). UNSD main-activity thermal rises every year, from 293 to 381. Ember is higher until 2018 and lower from 2019.
- Ember's solar is about twice UNSD's in 2021-2023 (74 vs 37, 102 vs 66, 141 vs 72).
- Ember's wind (10) is above UNSD's (6) from 2017. Ember shows no wind in 2015-2016; UNSD shows 5.
- In 2021 both totals are 424 GWh, with a different fuel split. The sources do not explain this.
- UNSD main activity excludes autoproducers (diesel generators of businesses). Ember's total does not cover them either. So neither series covers all generation.

### Demand and consumption (GWh)

| Year | Ember national demand | MoEWR, Banadir sub-grid only (three ESPs) | Difference |
|---|---|---|---|
| 2022 | 452 | 499.1 | Mogadishu alone is 47 above Ember's national total |
| 2023 | 491 | 581.7 | 91 above |
| 2024 | 563 | 694.4 | 131 above |

Mogadishu is only one of several supply areas. Somaliland, Puntland and the other states come on top of it. Ember's national demand is therefore too low, at least from 2022. The ministry's own 2024 planning baseline is 1,328 GWh for all sub-grids, partly estimated (section 4.3). It is not used as data, but it points the same way.

### Capacity (MW)

| Year | Ember oil | UNSD public thermal | Ember solar | UNSD solar | Ember total | UNSD main-activity total | Other official |
|---|---|---|---|---|---|---|---|
| 2015 | 60 | 246 | 0 | 1 | 60 | 250 | |
| 2016 | 60 | 253 | 0 | 6 | 60 | 262 | Somaliland 80 (MoEM, "estimated" context) |
| 2017 | 60 | 261 | 0 | 10 | 60 | 274 | |
| 2018 | 60 | 273 | 0 | 10 | 60 | 287 | |
| 2019 | 60 | 285 | 0 | 11 | 60 | 300 | |
| 2020 | 60 | 289 | 10 | 20 | 70 | 313 | |
| 2021 | 60 | 300 | 20 | 24 | 80 | 328 | Somaliland alone 135 (MoPND) |
| 2022 | 60 | 303 | 40 | 38 | 100 | 345 | |
| 2023 | 60 | 306 | 50 | 50 | 110 | 360 | |
| 2024 | 60 | estimate only | 50 | estimate only | 110 | estimate only | |
| 2025 Q2 | | | | | | | EAPP 320 (other 285, solar 34, wind 1) |

- Ember's 60 MW of oil is far too low. UNSD public thermal capacity is 246 to 306 MW. Somaliland alone had 135 MW of regulated urban capacity in 2021. EAPP shows 285 MW of "other" (non-solar, non-wind) capacity in 2025.
- Ember's solar matches UNSD in 2022-2023 (40 vs 38, 50 vs 50). It is below UNSD in 2016-2021. EAPP shows 34 MW of solar in 2025, below both.
- Ember has no wind capacity. UNSD shows 3 to 4 MW.

### Trade

The explorer says "none" for Somalia and for Somaliland. This is confirmed. EAPP net flows (`data-source/raw/EAPP/eapp_interconnections.csv`) have no Somalia row. EAPP's Power Balance Statement 2023 leaves Somalia out. No official cross-border flow is published.

### Tariffs

The explorer shows households 0.50 and industry 0.45 USD per kWh, unsourced. Official 2025 values are single rates per kWh: Mogadishu 0.41 (MoEWR, Sep 2025); other federal member state cities 0.59 to 0.90; Somaliland 0.73, then 0.59 from 1 Dec 2025; Berbera 0.20. No source gives a separate industrial rate. The explorer's split between households and industry has no basis in any published source.

## 6. Open doubts

1. **No national statistics.** No ministry, regulator or statistics office publishes national generation, consumption, capacity or peak. AFREC (2025, PDF p.15) says MoEWR compiles energy balances and sends them to the IEA and UNSD, but none are published.
2. **UNSD source unknown.** UNSD does not say where its non-flagged Somalia values come from. They may be MoEWR questionnaire replies, but this cannot be checked. The series is very smooth. Its territorial coverage (with or without Somaliland) is not stated.
3. **UNSD totals mix data and estimates.** Gross production and total capacity are not flagged, but their autoproducer parts are. Only main-activity values are kept. Generation by autoproducers (business generators) is therefore missing from every usable series.
4. **MoEWR Table 3-7 conflicts with the same plan.** Section 3.2.6 (PDF p.40-41) says MPS generated about 16,000 MWh a month in 2022 (192 GWh a year) and BSE 29,245 MWh in 2022. Table 3-7 gives MPS 62.2 GWh and BSE 105.2 GWh for 2022. For BSE, consumption would exceed generation. Table 3-20 (Mogadishu study) gives 542.5 GWh for 2023 and 651.0 GWh for 2024, below the Table 3-7 sums (581.7 and 694.4). The meaning of "consumption" (sales or sent out) is not stated.
5. **MoEWR Table 2-5 is inconsistent.** Its diesel parts add to 83,586 kW, but its total is 95,186 kW. It is not dated and has no Somaliland column. Banaadir shows only 26 MW of diesel, which cannot produce the 694 GWh reported for 2024.
6. **SNBS 106 MW.** The Statistical Abstract gives "approximately 106 MW" with no date. The EAPP page attributes the same 106 MW to a 2020 article. It is likely an old figure repeated. It conflicts with UNSD (360 MW main activity, 2023), EAPP (320 MW, 2025) and Somaliland alone (135 MW, 2021).
7. **SNBS Table 4.5 is wrong for Somalia.** It credits 43.6% of 2021 generation to geothermal and 36.4% to hydro, from the "AFREC database". MoEWR lists only diesel, solar PV and wind at the ESPs (plan 2025, Table 2-5, PDF p.27) and marks geothermal as "No exploitation" (PDF p.13). The table looks like another country's mix or a regional mix.
8. **EAPP 320 MW.** It comes from an unpublished workbook. The reporting entity and the territory are not given. EAPP itself flags the peak row (320 MW, equal to capacity) as suspect.
9. **Somaliland capacity.** 135 MW (2021 baseline, MoPND), "estimated" 150 MW (MoEM, 2024) and 80 MW (2016). Only 135 MW is in the CSV. Renewables are 16.2% of installed capacity (MoPND, undated); this is not turned into MW.
10. **World Bank and AFSIA figures.** The World Bank figure of about 276 MW in main towns (2023) and AFSIA's 82.4 MW of solar (2025) are not national data. They are not used. They are of the same order as UNSD and EAPP, and far above Ember.
11. **Tariffs.** The MoEWR chart prints no unit and no date other than the report date (7 Sep 2025). Mogadishu 0.41 agrees with the news report for BECO and Blue Sky Energy; Mogadishu Power charged 0.33, so 0.41 is not the only Mogadishu price. The Somaliland 0.73 rate and the 1 Dec 2025 date come only from a news report; the MoEM release could not be reached. MoEWR also gives a national average of 0.61 (plan 2025, PDF p.23), undated. The 2023 SESRP poster gives Hargeisa 0.75 and Berbera 0.5.
12. **Taxes.** Whether any tariff includes the federal 5% sales tax or Somaliland's 5% GST is not stated. The federal tax's legal text was not found.
13. **Access (not an output, but a lead).** The earlier note said "61.9% of households (SIHBS 2023)". The Statistical Abstract (Table 4.1) gives 61.9% of the population, from the Integrated Household Budget Survey labelled 2022.
14. **Fuel label.** UNSD "combustible fuels" is labelled Thermal. MoEWR says almost all of it is diesel. The coordinator may map it to Oil & Other Fossil if that is acceptable.
15. **Somaliland in the explorer.** The explorer has a separate SOL entity for trade. Somaliland tariff and capacity figures may belong there rather than under SOM.
16. **Interconnector.** EAPP lists two planned Ethiopia-Somalia links (500 MW each). The northern line runs Jijiga to Tog Wajaale to Hargeisa and Berbera. Board approval was expected in March 2026 (EAPP Bulletin 15). Nothing is in operation.

## 7. Sources tried without result

- SNBS "Somalia Facts & Figures" 2019 (4th edition), 2023 (7th edition, Oct 2024) and 2024: no electricity supply data. The 2024 edition (PDF p.35) only counts 128 establishments in "Electricity, Gas, Steam and Air Conditioning". Saved in `NBS/`.
- SNBS website: no energy statistics release. The "Water and Energy Statistics" page (saved `NBS/water-and-energy-statistics.html`) describes the section only.
- MoEWR "Energy Statistics" web page (https://moewr.gov.so/energy-statistics/): empty page. Saved `MoEWR/moewr_energy-statistics_2026-12-20.html`.
- MoEWR energy information system EIMS (https://eims.so/): host not found.
- National Electricity Authority website (https://nea.gov.so/): no tariff decision, no licensee list, no statistics. The tariff methodology page has no rates. Saved `MoEWR/nea_home_2026-12-20.html` and `MoEWR/nea_tariff-methodology_2026-12-20.html`.
- MoEWR document lists (Report, Publication, Strategy): no statistics report besides those used.
- Somaliland MoEM website: timed out (HTTP 522). Archived article lists show no tariff release.
- Somaliland in Figures, 22nd edition (Sept 2024, data 2023): no electricity tables. Saved `Somaliland/MoPND_CSRD_Somaliland_in_Figures_22nd_edition_2024.pdf`. The 2015 edition only has electricity in GDP tables.
- Somaliland Ministry of Finance FAQ page: 404; archive copy empty.
- Puntland: no ministry, regulator or statistics publication with electricity data was found.
- Federal 5% sales tax: legal text not found.
- Ethiopian sources for exports to Somaliland (EEP, Ministry of Water and Energy, National Bank of Ethiopia): none.
- EAPP Quarterly Bulletins 02 to 18 (in `data-source/raw/SDN/EAPP/`): Somalia appears only in project news. No data.
- UNSD database notes: no Somalia country note.
- IRENA "Energy Transition Assessment: Somalia" (June 2025): not retrieved. It is an international report.

## Exchange rate and taxes (tariff)


Access date for every source: 2026-12-20.

## 1. Exchange rate, 2025

Electricity prices in Somalia and Somaliland are quoted in US dollars. No conversion is needed for the tariff layer. The rate below is given for completeness.

| Item | Value | Source |
|---|---|---|
| 2025 average, Somali shilling (SOS) per USD | 30,103 | Central Bank of Somalia (CBS), Annual Report 2025, section 2.3 "Exchange Rate Developments", PDF p.31 (printed p.17): "The average exchange rate weakened by 7.1 percent to SOS30,103 per USD from SOS28,118 in 2024". Same value in Table 3 "Exchange Rate Trend (2020-2025)", row "Year Average", column 2025, PDF p.32 (printed p.18). |
| 2024 average, SOS per USD | 28,118 | Same report, same pages. |
| 2025 monthly, SOS per USD | Jan 29,023; Feb 28,825; Mar 28,962; Apr 29,993; May 30,017; Jun 29,719; Jul 29,949; Aug 30,020; Sep 30,041; Oct 30,795; Nov 31,854; Dec 32,043 | Same Table 3, PDF p.32 (printed p.18). |

- URL: https://centralbank.gov.so/wp-content/uploads/2026/08/Annual-Report_2025.pdf
- Saved: `data-source/raw/SOM/CBS/CBS_Annual-Report_2025.pdf`

Notes on the rate:
- The CBS has not issued currency since 1991 (same report, PDF p.31). The rate describes the market value of the old shilling notes. The economy is largely dollarized.
- The source line under Table 3 reads "Source: SNBS, 2025". Figure 10 on PDF p.31 is credited to CBS. Both give 30,103 for 2025.
- For 2023, Table 3 gives 27,201 and Figure 10 gives 27,225. This does not affect 2025.
- Somaliland uses its own Somaliland shilling. Its tariffs are also quoted in USD. No Somaliland rate is needed here.

## 2. Taxes on electricity

No published tariff in this review says whether it includes tax. The rules found are below.

### Federal Government of Somalia (Mogadishu and federal member states)

- A general sales tax of 5% on every invoice for goods and services applies from 18 August 2024. Source: Ministry of Finance press release, reported by SONNA (Somali National News Agency, state agency), 16 August 2024: "Starting from August 18, 2024, businesses are required to add a 5% sales tax to every invoice for goods and services purchased by their customers." URL: https://sonna.so/en/ministry-of-finance-introduces-5-sales-tax-on-goods-and-services. Saved: `data-source/raw/SOM/Tax/SONNA_2024-08-16_MoF_5pct_sales_tax.html`.
- The press release names no law. It does not mention electricity. It does not say whether the tax applies outside Banadir.
- A specific "Sales taxes - Electricity Companies" revenue line (code 114103) exists in the federal budget since 2019. Source: Federal Government of Somalia, Office of the Accountant General, "Government Quarterly Financial Report Quarter Two, 2019", PDF p.9: budget USD 500,000, nothing collected by Q2 2019. No rate is given. URL: https://archive.mof.gov.so/sites/default/files/Publications/Quarterly%20financial%20report%20of%20Second%20quarter%201%20April-June%202019.pdf_0.pdf. Saved: `data-source/raw/SOM/Tax/MoF_FGS_Quarterly_financial_report_Q2_2019.pdf`.
- The federal Electricity Tariff Regulation 2023 (MoEWR, "Xeer-nidaamiyaha Tariifada Adeegga Korontada, 2023") lists "Canshuurta ku waajibaysa" (applicable tax) as one cost element of a tariff. It sets no rate. Saved: `data-source/raw/SOM/MoEWR/Xeer-nidaamiyaha-Tariifada-Korontada-1.docx`.
- Status: the legal text of the 5% sales tax was not found. Whether the published prices (for example Mogadishu USD 0.41 per kWh) include it is not stated.

### Federal member states (Puntland, Galmudug, Jubaland, South West State, Hirshabelle)

- No state tax rule on electricity was found.

### Somaliland

- Goods and Services Tax (GST): 5%. Source: Republic of Somaliland, Ministry of Finance Development, web page "Tax types" (https://www.slmof.org/tax-types/), entry "Goods & Services Tax, Tax on goods and services provided, Rate: 5%". The page refers to the Revenue Act 2016. Saved: `data-source/raw/SOM/Tax/Somaliland_MoFD_slmof_tax-types_2026-12-20.html`.
- The ministry's FAQ states that Section 165 of the Revenue Act (No. 72 of 2016) makes GST payable on electricity services, telecommunications and paid water. This was seen only in a search excerpt. The FAQ page (https://slmof.org/faq-2) returned "404 Not Found" and its archived copy was empty. Treat this point as unverified.
- Whether the Somaliland tariff (USD 0.73, then 0.59 per kWh) includes GST is not stated.
