# Armenia (ARM): official electricity statistics, 2015-2025

Lot 2, Regional Power Explorer data review. All sources accessed 2026-12-19. Units: GWh = million kWh, MW = 1,000 kW.
Every value in the CSVs was transcribed from the documents below. A script (`arm_build.py`) checks that each number appears in the text extracted from its PDF. It also checks that fuels add up to the published total and that each yearly balance closes. Nothing is estimated, interpolated or extrapolated. Two Iran export figures (2018, 2019) are a subtraction inside one source and are flagged `DERIVED`.

## 1. Key series

| Year | Generation | Nuclear | Gas (thermal) | Hydro | Solar | Wind | Other | Imports | Exports | Demand = gen+imp-exp | Used consumption (ArmStat) | Network losses | Station own use | Capacity total (MW) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2015 | 7,798.2 | 2,787.7 | 2,801.2 | 2,205.6 | . | . | 3.7 | 174 | 1,424 | 6,548 | 5,367 | 812 | 369 | 3,536.8 |
| 2016 | 7,315.2 | 2,380.5 | 2,581.5 | 2,351.4 | . | . | 1.8 | 275.1 | 1,228.8 | 6,361.5 | 5,328.1 | 706.0 | 327.4 | 3,562.0 |
| 2017 | 7,762.9 | 2,619.6 | 2,871.8 | 2,269.0 | . | . | 2.5 | 319.5 | 1,439.6 | 6,642.8 | 5,620.8 | 668.5 | 353.5 | 3,579.6 |
| 2018 | 7,791.2 | 2,076.1 | 3,375.6 | 2,318.2 | 19.4 | 1.9 | . | 203.8 | 1,627.3 | 6,367.7 | 5,402.5 | 611.4 | 353.8 | 3,581.4 |
| 2019 | 7,642.5 | 2,197.8 | 3,046.9 | 2,370.9 | 23.6 | 3.3 | . | 292.6 | 1,251.1 | 6,684.0 | 5,802.0 | 548.0 | 334.0 | 3,588.3 |
| 2020 | 7,758.6 | 2,756.3 | 3,165.5 | 1,778.4 | 56.5 | 1.9 | . | 320.3 | 1,333.1 | 6,745.8 | 5,810.4 | 565.0 | 370.4 | 3,610.1 |
| 2021 | 7,748.8 | 1,998.4 | 3,383.7 | 2,201.7 | 163.5 | 1.5 | . | 368.5 | 995.2 | 7,122.1 | 6,212.5 | 552.0 | 357.6 | 3,932.5 |
| 2022 | 9,190.1 | 2,846.2 | 3,878.7 | 1,939.9 | 523.5 | 1.8 | . | 123.8 | 1,571.2 | 7,742.7 | 6,725.0 | 605.6 | 412.1 | 3,996.2 |
| 2023 | 8,806.3 | 2,709.2 | 3,715.6 | 1,645.8 | 733.4 | 2.3 | . | 97.6 | 1,240.3 | 7,663.6 | 6,705.0 | 590.6 | 368.0 | 4,069.1 |
| 2024 | 9,386.3 | 2,830.0 | 3,516.5 | 2,059.2 | 979.4 | 1.2 | . | 144.8 | 1,537.8 | 7,993.3 | 7,008.1 | 621.9 | 363.3 | 4,274.8 |
| 2025 | 10,010.3 | 2,914.9 | 3,360.9 | 2,106.5 | 1,626.8 | 1.2 | . | 63.0 | 1,500.7 | 8,572.6 | 7,548.6 | 651.1 | 372.9 | 4,716.3 |

"Other" (2015-2017) is ArmStat's "other sources": solar and wind together, not split. For each year the value comes from the latest yearbook edition that contains it (section 2, S1). The 2015 balance lines are published as whole numbers only.

## 2. Sources

**S1. ArmStat, Statistical Yearbook of Armenia, Energy chapter** (primary source for generation, capacity, balance and 2021-2025 partners). Each edition covers five years. For every year I used the latest edition that covers it:

| Edition | URL | Years used | Balance table | Output table | Capacity table |
|---|---|---|---|---|---|
| 2020 | https://armstat.am/file/doc/99565648.pdf | 2015 | 12.17, p.332 | 12.18, p.333 | 12.19, p.333 |
| 2021 | https://armstat.am/file/doc/99565663.pdf | 2016 | 12.17, pp.339-340 | 12.18, p.340 | 12.19, p.340 |
| 2022 | https://armstat.am/file/doc/99565668.pdf | 2017 | 12.17, pp.340-341 | 12.18, p.341 | 12.19, p.341 |
| 2023 | https://armstat.am/file/doc/99565653.pdf | 2018 | 12.16, pp.350-351 | 12.17, p.351 | 12.18, p.352 |
| 2024 | https://armstat.am/file/doc/99565658.pdf | 2019 | 12.16, pp.357-358 | 12.17, p.358 | 12.18, p.359 |
| 2025 | https://armstat.am/file/doc/99566368.pdf | 2020 | 12.16, pp.346-347 | 12.17, p.347 | 12.18, p.348 |
| 2026 | https://armstat.am/file/doc/99573963.pdf | 2021-2025 | 12.16, pp.357-358 (with partners Georgia, Iran) | 12.17, p.359 | 12.18, p.359 |

Index page: https://armstat.am/en/?nid=586 (select a year). I also checked edition 2019 (https://armstat.am/file/doc/99565643.pdf). Overlapping years agree across editions except for the revisions listed in section 3.

**S2. Energy Balance of the Republic of Armenia** for 2021, 2022, 2023 and 2024. Prepared by the Scientific Research Institute of Energy and published by the Ministry of Territorial Administration and Infrastructure (MTAI). Used for the Nagorno-Karabakh flows in 2021-2022, the plant-level detail and the fuel of the thermal plants:
- 2021: https://api.mtad.am/api/file/download/page/5040 (section 3.1, p.8)
- 2022: https://api.mtad.am/api/file/download/page/6684 (section 3.1)
- 2023: https://api.mtad.am/api/file/download/page/8349 (section 3.1)
- 2024: https://api.mtad.am/api/file/download/page/10245 (section 3.1, Table 3.1 pp.11-12; IEA-format table p.35)

**S3. Older MTAI energy balances** for 2018 and 2019 (English). The original links are dead, so I used Internet Archive copies of the official files:
- 2018: original http://mtad.am/u_files/file/energy/Balance%202018%20ENG%E2%80%9424,01,2020.pdf; copy https://web.archive.org/web/20211130182436/http://mtad.am/u_files/file/energy/Balance%202018%20ENG%E2%80%9424,01,2020.pdf (section 3.1, p.8)
- 2019: original http://www.mtad.am/u_files/file/energy/2_Armenia%20%20Energy%20Balance%202019_ENG.pdf; copy https://web.archive.org/web/20210318071712/http://www.mtad.am/u_files/file/energy/2_Armenia%20%20Energy%20Balance%202019_ENG.pdf (section 3.1, p.9)
- The same archive also holds the IEA-format tables only (no partner text) for 2015-2017: engIEA-2015/2016/2017.pdf. I did not use them.

**S4. MTAI, monthly report on generation by power station** (compiled by the Settlement Center). Page: https://www.mtad.am/pages/armenian-energy-system-production-stations. Files are listed by the API https://api.mtad.am/api/page/section/files?section_id=374&lang_id=1&page=1 (72 files, 2021-2026) plus a 2020 section with monthly xlsx files. I used the January-December 2025 report (https://api.mtad.am/storage/pages/files/2026/04/pdf/13_9-16-sc374-69dc7c11354e3.pdf, pdf pp.20-38, summary on p.38) as a cross-check. It gives plant-level output for 2025 and 2024.

**S5. PSRC (regulator) tariffs:**
- Current tariff table for ENA consumers: https://www.psrc.am/uploads/files/%D4%B7%D5%AC%D5%A5%D5%AF%D5%BF%D6%80%D5%A1%D5%AF%D5%A1%D5%B6%20%D4%B7%D5%B6%D5%A5%D6%80%D5%A3%D5%AB%D5%A1/%D5%8D%D5%A1%D5%AF%D5%A1%D5%A3%D5%B6%D5%A5%D6%80/2025/Sakagner.pdf (2 pages). The header cites PSRC decision 478-N of 29.12.2021, amended by 466-N of 30.12.2025. Prices are in force from 1 Feb 2022, except sub-item "g", which changed from 1 Feb 2026.
- PSRC annual report 2024 (approved 2025), pp.28-29. It contains the same tariff table and says consumer tariffs stayed unchanged; only sub-item "g" changed, from 53.48 to 54.61: https://www.psrc.am/uploads/files/%D5%8F%D5%A1%D6%80%D5%A5%D5%AF%D5%A1%D5%B6%20%D5%B0%D5%A1%D5%B7%D5%BE%D5%A5%D5%BF%D5%BE%D5%B8%D6%82%D5%A9%D5%B5%D5%B8%D6%82%D5%B6%D5%B6%D5%A5%D6%80/2025/Ardir.pdf
- PSRC tariff review for 1 Feb 2025, slides p.13: "no need to revise the tariffs for electricity sold to ENA consumers". https://www.psrc.am/uploads/files/%D4%B7%D5%AC%D5%A5%D5%AF%D5%BF%D6%80%D5%A1%D5%AF%D5%A1%D5%B6%20%D4%B7%D5%B6%D5%A5%D6%80%D5%A3%D5%AB%D5%A1/%D5%8D%D5%A1%D5%AF%D5%A1%D5%A3%D5%B6%D5%A5%D6%80/2025/Electricity_Tariffs-2025_SLIDe.pdf
- Tariff page: https://www.psrc.am/contents/info/for_customers/electricity-tariffs. Its content loads from https://www.psrc.am/content/electricity-tariffs.

**S6. Eurostat mirror:** nrg_ti_eh and nrg_te_eh, geo=GE, partner=AM, siec=E7000, unit=GWH (dataset updated 2026-12-17). Also all partners for GE, to see where the flows sit.

**S7. Georgian mirror (ESCO, Electricity Balance of Georgia, monthly, M kWh):** https://esco.ge/files/data/Balance/energobalans_{year}_eng.pdf for 2017-2025. These are already cached in `data-source/raw/GEO/esco_energobalans_{year}.pdf`. The rows used are "From Armenia", "To Armenia", "From Russia (Armenia) / To Armenia (From Russia)" and "From Armenia(Turkey) / To Turkey (From Armenia)".

**Not reachable:**
- EPSO (epso.am): from the WB network, http returns a 401 "WWW-Authenticate: Negotiate" from an IIS proxy and https fails the TLS handshake. Through WebFetch it gives "Socket is closed". No EPSO document could be read.
- PSRC annual reports 2015-2019 use an ArmSCII-8 font. After conversion they contain no trade-by-partner or peak data.

## 3. Definitions

**Generation (ArmStat "Produced electric energy" / "Electricity output").** This is gross output of all power stations. Station own use is a separate balance line ("Consumed for own production purposes of power stations", 334-412 GWh a year).
- **Hydro** includes small HPPs. In 2024 there were 171 small HPPs with 370.6 MW and 1,004.0 GWh (S2 2024, Table 3.1).
- **Gas:** ArmStat labels this line "thermal power stations". The IEA-format balance shows natural gas as the only fuel burnt in main-activity electricity plants (S2 2024 p.35: natural gas -601.8 ktoe, no oil or coal). The plants are Yerevan TPP, Hrazdan TPP, Hrazdan-5, ArmPower, and the small CHP at Yerevan State Medical University.
- **Autonomous producers** (net-metered rooftop solar). This is a series break, from yearbook footnotes 1 in S1 2020 to 2026:
  - Since 2018, only the volumes they deliver to the ENA grid (recorded by reverse meters) are included: 14.3 (2018), 10.2 (2019), 35.2 (2020), 73.9 (2021), 123.0 (2022), 186.4 (2023), 289.6 (2024) and 525.9 (2025) GWh.
  - Since 2022, ArmStat also includes power the autonomous producers make and use on site. PSRC estimated these volumes "by approximate calculations": 159.2 (2022), 164.7 (2023), 198.0 (2024) and 289.0 (2025) GWh. They are inside the official solar and total figures. The explorer should know that part of solar from 2022 is a regulator estimate published as official statistics.
- **Solar 2025 decomposition (cross-check):**
  - S4 gives licensed plants 791.9 and micro-producers 19.9.
  - ArmStat gives autonomous producers' grid deliveries of 525.9 and estimated self-consumption of 289.0.
  - Sum: 1,626.7, against ArmStat's 1,626.8. S4's total for licensed and metered stations is 9,195.3 GWh. The 815.0 gap to ArmStat's 10,010.3 is exactly the autonomous-producer volumes.
- **Revisions seen:**
  - 2018 total: 7,776.9 in YB2019, then 7,791.2 from YB2020 on (autonomous producers added). Consumption: 5,388 became 5,402.5.
  - 2018-2020 "other sources" were later split into solar and wind.
  - 2021 capacity: 3,916.2 in YB2022, then 3,932.5 from YB2023 on.
- **Plant detail for 2024** (S2 2024 Table 3.1, GWh):
  - Nuclear (ANPP) 2,830.0.
  - Gas: Yerevan TPP 1,271.3; Hrazdan TPP 96.6; Hrazdan-5 373.3; ArmPower 1,768.8; YSMU CHP 6.5.
  - Hydro: International Energy Corporation 365.8; ContourGlobal Hydro Cascade 689.3; 171 small HPPs 1,004.0.
  - Solar: licensed 491.8; autonomous 487.6.
  - Wind: 1.2.
  - Total: 9,386.3. The losses quoted in the text are 621.8, against 621.9 in ArmStat.
- **S4 matches ArmStat by technology for 2024 and 2025.** Nuclear is 2,830.0 and 2,914.9. Thermal is 3,516.4 and 3,360.9. Hydro is 2,059.2 and 2,106.4. Wind is 1.2 in both years.

**Capacity.** ArmStat "Capacity of power stations", renamed "Installed capacity of power stations" from YB2025, in 1,000 kW. The reference date is not stated (presumably 31 December). From 2022 it includes the installed capacity of autonomous producers (footnote in S1 2023-2026). Nuclear is 407.5 MW up to 2020 and 448.2 MW from 2021; ArmStat gives no reason. Thermal is 2,085.6 MW in 2021, then 1,785.6 MW from 2022; the source does not explain the change. For 2015-2017 solar and wind are only given together, as "other sources".

**Trade.** These are the import and export lines of the national electricity balance. Neither ArmStat nor the energy balance says "physical" or "commercial". The narrative in S2/S3 describes them as metered deliveries:
- exports to Iran under the gas-for-electricity swap;
- exports to Georgia, organized mainly when the 500 kV line feeding Georgia from Russia trips;
- imports from Georgia, which supply northern Armenia "in island mode" in high-flow seasons;
- flows with Nagorno-Karabakh up to 2022.

Partner coverage:

| Years | Partners | Source |
|---|---|---|
| 2015-2017 | totals only | S1 |
| 2018-2019 | Iran, Georgia, Nagorno-Karabakh | narrative text of S3 |
| 2020 | totals only | S1 |
| 2021-2025 | Georgia, Iran | S1 2026 |
| 2021-2022 | Nagorno-Karabakh | S2 |

The partner rows add up to ArmStat's totals in every year where all partners are available.

Points to watch:
- **Iran exports 2018 and 2019 are DERIVED.** The texts give Iran only as a share ("95%", "94.5%") and give the Georgia and Nagorno-Karabakh volumes. I subtracted these from the total export figure printed in the same text, which is also ArmStat's total.
- **S3 swaps its totals.** The 2018 and 2019 texts call 1,627.3 and 1,251.1 "imports" and 203.8 and 292.6 "exports". The ArmStat yearbooks confirm the reverse, which is the version used here.
- **"Georgia" includes transits.** ESCO shows Russian power transiting Georgia to Armenia in 2021 (141.3 GWh). ArmStat imports from Georgia in 2021 (287.0) equal ESCO's Georgia-to-Armenia flow (145.8) plus that transit (141.3).
- **Exports "to Georgia" include transit to Turkey.** ESCO shows Armenia-to-Turkey transit of 227.1 (2022), 144.7 (2023) and 44.9 (2025; an older copy of ESCO's 2025 file had 14.3). In 2023, all of ArmStat's 144.7 "exports to Georgia" were this transit.

**Demand and consumption.**
- Explorer demand = generation + imports - exports. This is computed in `ARM_balance.csv`, column `demand_gen_plus_net_imports`.
- ArmStat publishes "Used electric energy, total" (useful consumption) = production + imports - exports - station own use - losses in public networks. It is split by sector: industry, construction, transport, agriculture, utilities, population and others. From 2022 the "other branches" line includes the estimated on-site consumption of autonomous producers. The identity closes within 1 GWh every year.

## 4. Mirror comparisons (trade)

**Eurostat (S6).** Georgia reports 0 GWh for partner AM in both directions for 2013-2024; 2025 is not published. Georgia books all its trade under "NSP" (not specified) from 2014 onward, for example:
- imports 2024 = 2,301.8 GWh, all NSP;
- exports 2024 = 2,121.7 GWh, all NSP.

So the Eurostat mirror carries no information on Armenia. **Do not read the zeros as real values.**

**ESCO Georgia (S7)**, GWh, next to Armenia's own figures:

| Year | GE to AM (ESCO) | AM imports from GE (ARM) | AM to GE (ESCO) | AM exports to GE (ARM) | RU to AM transit via GE | AM to TR transit via GE |
|---|---|---|---|---|---|---|
| 2017 | 137.5 | n/a | 127.4 | n/a | 42.2 | . |
| 2018 | 82.3 | 82.3 | 7.8 | 7.8 | . | . |
| 2019 | 59.3 | 59.3 | 0.0 | 0.0005 | . | . |
| 2020 | 66.4 | n/a | . | n/a | . | . |
| 2021 | 145.8 | 287.0 | 0.0002 | "-" | 141.3 | . |
| 2022 | 101.2 | 101.2 | 2.6 | 365.5 | . | 227.1 |
| 2023 | 78.5 | 78.4 | 0.0 | 144.7 | . | 144.7 |
| 2024 | 137.4 | 137.4 | 72.7 | 72.7 | . | 0.0 |
| 2025 | 52.4 | 52.4 | 81.7 | 173.1 | . | 14.3 |

Imports from Georgia match ESCO in every year, after adding the Russian transit in 2021. Exports to Georgia match in 2018, 2019, 2023 (transit) and 2024. Two gaps remain:
- **2022:** ArmStat 365.5 against ESCO 2.6 + 227.1 = 229.7. The gap is 135.8 GWh.
- **2025:** ArmStat 173.1 against ESCO 81.7 + 14.3 = 96.0. The gap is 77.1 GWh.

Second check (19 December 2026): both gaps come from ESCO's incomplete "From Armenia" rows and an
older copy of its 2025 file. GSE's actual balances give 138.5 + 227.1 = 365.6 GWh (2022) and
128.5 + 44.9 = 173.4 GWh (2025), equal to ArmStat within 0.3 GWh.

## 5. Comparison with the explorer's current data (Ember and others)

The difference is (national - Ember) / national. **FLAG** marks a gap above 5%.

| Year | Gen ArmStat | Gen Ember | diff | Demand ArmStat | Demand Ember | diff | Capacity ArmStat | Capacity Ember | diff |
|---|---|---|---|---|---|---|---|---|---|
| 2015 | 7,798.2 | 7,550 | +3.2% | 6,548 | 6,300 | +3.8% | 3,536.8 | 3,270 | +7.5% FLAG |
| 2016 | 7,315.2 | 7,100 | +2.9% | 6,361.5 | 6,150 | +3.3% | 3,562.0 | 3,290 | +7.6% FLAG |
| 2017 | 7,762.9 | 7,530 | +3.0% | 6,642.8 | 6,410 | +3.5% | 3,579.6 | 3,310 | +7.5% FLAG |
| 2018 | 7,791.2 | 7,590 | +2.6% | 6,367.7 | 6,170 | +3.1% | 3,581.4 | 3,340 | +6.7% FLAG |
| 2019 | 7,642.5 | 7,490 | +2.0% | 6,684.0 | 6,530 | +2.3% | 3,588.3 | 3,340 | +6.9% FLAG |
| 2020 | 7,758.6 | 7,640 | +1.5% | 6,745.8 | 6,630 | +1.7% | 3,610.1 | 3,380 | +6.4% FLAG |
| 2021 | 7,748.8 | 7,720 | +0.4% | 7,122.1 | 7,090 | +0.5% | 3,932.5 | 3,780 | +3.9% |
| 2022 | 9,190.1 | 9,880 | -7.5% FLAG | 7,742.7 | 8,430 | -8.9% FLAG | 3,996.2 | 3,870 | +3.2% |
| 2023 | 8,806.3 | 8,650 | +1.8% | 7,663.6 | 7,510 | +2.0% | 4,069.1 | 4,040 | +0.7% |
| 2024 | 9,386.3 | 9,030 | +3.8% | 7,993.3 | 7,640 | +4.4% | 4,274.8 | 4,120 | +3.6% |
| 2025 | 10,010.3 | 8,620 | +13.9% FLAG | 8,572.6 | 7,030 | +18.0% FLAG | 4,716.3 | 4,330 | +8.2% FLAG |

**Generation flags:**
- **2022:** Ember is 690 GWh above ArmStat.
- **2025:** Ember is 1,390 GWh below ArmStat. ArmStat gives 10.0 TWh. The MTAI station report (S4), which covers metered stations only, already gives 9,195.3 GWh, above Ember's 8,620.

By fuel (ArmStat / Ember, with the difference relative to ArmStat; Ember values are the explorer's current supply file):

| Year | Nuclear | Gas | Hydro | Solar |
|---|---|---|---|---|
| 2015 | 2,787.7 / 2,570 (+8%) FLAG | 2,801.2 / 2,800 | 2,205.6 / 2,180 (+1%) | . / 0 |
| 2016 | 2,380.5 / 2,190 (+8%) FLAG | 2,581.5 / 2,580 | 2,351.4 / 2,330 (+1%) | . / 0 |
| 2017 | 2,619.6 / 2,410 (+8%) FLAG | 2,871.8 / 2,870 | 2,269.0 / 2,250 (+1%) | . / 0 |
| 2018 | 2,076.1 / 1,900 (+8%) FLAG | 3,375.6 / 3,380 | 2,318.2 / 2,290 (+1%) | 19.4 / 20 |
| 2019 | 2,197.8 / 2,030 (+8%) FLAG | 3,046.9 / 3,050 | 2,370.9 / 2,350 (+1%) | 23.6 / 60 FLAG |
| 2020 | 2,756.3 / 2,550 (+7%) FLAG | 3,165.5 / 3,170 | 1,778.4 / 1,780 | 56.5 / 140 FLAG |
| 2021 | 1,998.4 / 1,850 (+7%) FLAG | 3,383.7 / 3,380 | 2,201.7 / 2,200 | 163.5 / 290 FLAG |
| 2022 | 2,846.2 / 2,630 (+8%) FLAG | 3,878.7 / 3,880 | 1,939.9 / 2,850 (-47%) FLAG | 523.5 / 520 |
| 2023 | 2,709.2 / 2,510 (+7%) FLAG | 3,715.6 / 3,720 | 1,645.8 / 1,650 | 733.4 / 770 (-5%) |
| 2024 | 2,830.0 / 2,630 (+7%) FLAG | 3,516.5 / 3,520 | 2,059.2 / 2,000 (+3%) | 979.4 / 880 (+10%) FLAG |
| 2025 | 2,914.9 / 2,680 (+8%) FLAG | 3,360.9 / 3,310 (+2%) | 2,106.5 / 1,900 (+10%) FLAG | 1,626.8 / 730 (+55%) FLAG |

What this shows:
- **Nuclear.** Ember's nuclear is 7-8% below ArmStat every year. It matches the ANPP *net* delivery: S4 "useful supply" is 2,629.1 GWh in 2024 and 2,700.7 in 2025. ArmStat and the other fuels are gross.
- **Hydro 2022.** Ember's 2,850 equals ArmStat's *nuclear* figure for 2022 (2,846.2), not hydro (1,939.9). This looks like an error in Ember, and it explains most of the 2022 total gap.
- **Solar.** Ember's solar is above ArmStat in 2019-2021, then far below in 2025, when ArmStat includes the autonomous producers.

**Capacity flags:** ArmStat capacity is 6-8% above Ember in 2015-2020 and 2025.
- In 2015-2020 the gap is mostly gas: Ember 1,570 MW against ArmStat thermal 1,840 / 1,826.6 / 1,831.6 MW.
- In 2025 the gap is mostly solar: Ember 710 MW against ArmStat 1,085.6 MW, which includes autonomous producers.

**Current explorer trade file** (interpolated values and press aggregator) against ArmStat totals:

| Flow | Explorer | ArmStat |
|---|---|---|
| Exports 2015 | 1,400 | 1,424 |
| Exports 2016 | 938 | 1,228.8 |
| Exports 2017 | 1,000 | 1,439.6 |
| Exports 2018 | 1,050 | 1,627.3 |
| Exports 2019 | 1,140 | 1,251.1 |
| Exports 2020 | 1,040 | 1,333.1 |
| Exports 2021 | 1,034 | 995.2 |
| Exports 2022 | 1,316 | 1,571.2 |
| Exports 2023 | 1,241 | 1,240.3 |
| Imports 2015-2020 | 0 | 174 to 320 a year |
| Imports 2021 | 141 | 368.5 |
| Imports 2022 | 156 | 123.8 |
| Imports 2023 | 19 | 97.6 |

The current file should be replaced.

## 6. Peak load

**No official annual peak was found.** `ARM_peak.csv` has its header only.
- EPSO, the operator that publishes load data, could not be reached (section 2).
- The PSRC annual reports 2015-2025, the MTAI station reports, the energy balances and the ArmStat yearbooks do not publish annual peaks.
- The Energy Sector Development Strategic Program to 2040 (Government, Jan 2021) gives only a generic "winter peak about 1,300 MW, summer 1,040 MW", based on the previous five years. It has no year or date.
- A lead, not used: Armenpress (December 2026) quotes the ENA interim manager. He reports 1,607 MW on 10 Dec and 1,650 MW on 15 Dec 2026, a record since independence, and loads on 31 December of 1,243 MW (2022), 1,264 (2023), 1,317 (2024) and 1,531 (2025). These are press figures and not annual peaks, so they are not in the CSV.

## 7. Retail tariffs 2025 (ARM_tariffs.csv)

ENA (Electric Networks of Armenia) tariffs, AMD/kWh, VAT included ("ներառյալ ԱԱՀ-ն" in the source). They come from PSRC decision 478-N of 29.12.2021, as amended; the latest amendment is 466-N of 30.12.2025. The table header dates the day and night values from 1 Feb 2022. The same values appear in three places (S5), so they applied for all of 2025:
- the PSRC 2024 annual report table, valid from 1 Feb 2024;
- the 1 Feb 2025 review, which made no revision;
- the January 2026 table.

| Customer group | Day | Night |
|---|---|---|
| Households, 0.38 kV, up to 200 kWh/month | 46.48 | 36.48 |
| Households, 0.38 kV, 201-400 kWh/month | 48.48 | 38.48 |
| Households, 0.38 kV, above 400 kWh/month | 53.48 | 43.48 |
| Socially vulnerable families (Gov. decision 1122-N) | 29.99 | 19.99 |
| Non-household, 0.38 kV | 53.48 | 43.48 |
| 6(10) kV | 50.48 | 40.48 |
| 35 kV | 44.48 | 40.48 |
| 110 kV (highest voltage, large industrial) | 41.98 | 37.98 |

Sub-item "g" is a flat tariff for consumers that are not qualified consumers and have not chosen another supplier. It was 54.61 from 1 Feb 2024 to 31 Jan 2026 and is 56.77 from 1 Feb 2026 (decision 466-N of 30.12.2025).

Notes:
- The source does not give the hours of the day and night bands. I have not added them.
- The table itself refers to "qualified consumers" and "another supplier" (sub-item g). Large consumers may therefore buy outside the ENA tariff. The 110 kV value is the regulated ENA price, not what every large industrial user pays.

## 8. Open doubts

1. **No partner split for 2015-2017 and 2020.** S3 covers only 2018-2019, and the archived 2015-2017 balances are tables without partners. I found no 2020 balance on mtad.am.
2. **Estimated solar inside official figures.** From 2022, ArmStat generation and solar include PSRC's approximate on-site self-consumption of autonomous producers (159-289 GWh a year). This is also a series break against 2018-2021, when only grid-delivered volumes were counted.
3. **Exports to Georgia above ESCO in 2022 and 2025.** Resolved: GSE's balances match ArmStat (section 4).
4. **2021 export to Georgia printed as "-".** The 2021 energy balance says "practically absent", and ESCO shows 0.0002 GWh. The CSV leaves it blank.
5. **Capacity reference date** is not stated by ArmStat. The nuclear step to 448.2 MW in 2021 and the thermal step down in 2022 are unexplained in the source.
6. **No annual peak** (section 6).
7. **Eurostat's GE-AM zeros** are an artefact of Georgia booking all partners as NSP.

