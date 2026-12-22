# Libya: official electricity statistics 2015-2024

**Decisions in the explorer (21 December 2026), where they differ from the text below:**

- Generation joins GECOL's returns to the Arab Union of Electricity (2015-2018) and GECOL's yearbook tables (2022-2024), with a note; 2019-2021 stay empty. Capacity: AUE 2015-2018 only.
- Trade: GECOL totals (2016 from AUE); Egypt from the corrected EAPP flows where it fits (2020, 2021, 2024). Flows between members are those of sources/EAPP.md (the pool's bulletins, 2024 rebuilt from four quarters); the EAPP figures quoted below for 2023-2024 are the explorer's old values.
- Tariffs at the IMF average of the official rate, 5.3026 dinars per dollar.


Lot 5 of the Regional Power Explorer data review. All sources accessed 2026-12-20. Units: GWh, MW, calendar years.

GECOL (General Electricity Company of Libya) no longer publishes its statistical reports online. Its site (gecol.ly) does not answer from the World Bank network. The Internet Archive holds only the reports for 2002-2010 and a 2012 statistics leaflet.

The official figures used here come from three places:

- GECOL tables reprinted by the **Bureau of Statistics and Census (BSC)** in its statistical yearbooks 2023 and 2024: national, 2017-2024.
- The **Arab Union of Electricity (AUE)** statistical bulletins, with data supplied by GECOL: regional body, 2015-2018.
- **EEHC** (Egypt) as the mirror for trade with Egypt.


## 1. Summary

| Block | Coverage | Source | Status |
|---|---|---|---|
| Generation | 2015-2018; 2022-2024 | AUE bulletins (2015-2018); GECOL via BSC yearbooks (2022-2024) | Gap 2019-2021. All thermal; fuel split of output not published |
| Capacity | 2015-2018 installed; summer 2023 expected | AUE (installed); Med-TSO adequacy study (expected thermal capacity 8,910 MW) | No official installed or available capacity found after 2018 |
| Balance | 2015-2018; 2022-2024; trade only 2017-2021 | AUE; GECOL via BSC | Consumption = energy sold. Losses in GWh not published |
| Trade | Totals 2016-2024; Egypt by fiscal year 2014/15-2024/25 | GECOL via BSC (totals); AUE; EEHC mirror; EAPP | No partner split from Libya. No Tunisia mirror found |
| Peak load | 2014-2018; 2022-2024 | AUE (with dates); GECOL via BSC (no dates) | Gap 2019-2021. Served load, load shedding not added back |
| Tariffs 2025 | 2025 | Council of Ministers Decision 92 of 2023 | Flat rates; no change found in 2025 |
| FX and taxes | 2025 | IMF IFS period average from CBL data (5.3026 LYD/USD); CBL period-end rates | See `LBY_fx_tax.md` |

**Main findings**

- **Generation.** GECOL's own figures are far above Ember. GECOL gives gross generation of 42,985 GWh (2022), 46,935 GWh (2023) and 51,497 GWh (2024). Ember gives 35,114, 34,212 and 35,524 GWh: 18% to 31% lower, and flat while GECOL rises.
- **Ember 2015 equals AUE.** Ember 2015 (37,510 GWh) equals the AUE figure (37,511). From 2016 Ember is 8% to 14% below AUE.
- **Ember solar is implausible.** Ember shows 472 GWh (2023) and 944 GWh (2024) of solar on 10 MW of solar capacity. No GECOL or AUE table lists any solar generation. Med-TSO's 2023 study says Libya reported no renewable capacity.
- **Capacity.** Ember's capacity (14,280 MW in 2024) is above the last official installed figure (AUE: 10,511 MW in 2018). It is far above the 8,910 MW of thermal capacity GECOL expected for summer 2023 (Med-TSO).
- **Trade.** Ember shows zero net imports in 2023 and 2024. GECOL reports 660 GWh imported and 55 GWh exported in 2023, and 472 GWh imported and 571 GWh exported in 2024.

## 2. Definitions

**Generation, GECOL (2022-2024).** Table "الطاقة المنتجة (م.و.س) حسب التكنولوجيا المستخدمة / Energy Produced (MWh) by Technology Used". Rows:

- steam stations;
- combined cycle stations;
- main gas stations;
- small gas stations;
- "مجموع الطاقة المنتجة / Total energy produced": gross;
- "المستهلك في المساعدات": auxiliary consumption, 1.5% to 1.6%;
- "صافي الطاقة المنتجة / Net energy produced".

The CSV uses the gross total and gives net in the source text. The fuel table on the same page shows that the plants burn natural gas (8.9 billion m3 in 2024), light and heavy fuel oil, and Sharara crude. Output is not split by fuel, so it is `Thermal`. No renewable plant appears.

**Generation, AUE (2015-2018).** Table B "Generated Energy (GWh)", columns combined cycle, gas turbines and steam. All other columns (hydro, wind, solar, diesel) are empty for Libya. The basis (gross or net) is not stated. It is probably gross, but that is not confirmed.

**Capacity, AUE.** Table A "Installed Capacity by type of Generation (MW)": nameplate. The reference date is not stated.

**Capacity, Med-TSO.** "Expected TPP capacity [MW]" for the summer 2023 adequacy study (8,910 MW). This is a model input supplied by GECOL, not installed capacity. The study adds that the minimum daily available thermal capacity across its simulated years is about 7,000 MW, against peak demand of about 10 GW in the simulations.

**Imports and exports.** GECOL table "Energy Exported to and Imported from Neighboring Countries" (MWh), national totals only. The neighbours are Egypt (220 kV line; flows of up to 180 MW in the Med-TSO summer 2023 simulation) and Tunisia.

**Consumption.** GECOL "كمية الطاقة المباعة / Quantity of Energy Sold (MWh) by Type of Consumption", and AUE table C "Energy Consumption By Sectors". Both are billed sales. They are less than half of generation. The gap is technical losses, theft and unbilled supply. AUE table L gives losses of 19.9% (2016-2018), which does not match its own generation and consumption figures.

**Peak.**

- GECOL: "الحمل الأقصى السنوي / Annual peak load (MW)" of the public network, no date.
- AUE: table D "Maximum Demand (MW)" with date and time.

Both are the load actually served. Libya had frequent load shedding, so true demand was higher.

## 3. Sources

1. **BSC Statistical Yearbook 2024** (الكتاب الإحصائي 2024). https://bsc.ly/wp-content/uploads/2026/05/الكتاب-الإحصائي-2024.pdf. Saved as `BSC/statistical_yearbook_2024.pdf`. Each table has the source line "General Electric Company / الشركة العامة للكهرباء". Pages used:
   - PDF p.108 (printed p.97): energy produced 2023-2024; fuel consumed.
   - PDF p.109 (printed p.98): peak load 2023-2024; imports and exports 2018-2024.
   - PDF p.110-111 (printed p.99-100): substations; energy sold 2023-2024.
2. **BSC Statistical Yearbook 2023** (الكتاب الاحصائي 2023). https://bsc.ly/wp-content/uploads/2026/01/الكتاب-الاحصائي-2023.pdf. Saved as `BSC/statistical_yearbook_2023.pdf`; a duplicate upload is saved as `statistical_yearbook_2023-1.pdf`. Pages used:
   - PDF p.107 (printed p.97): energy produced 2022-2023.
   - PDF p.108 (printed p.98): peak 2022-2023; imports and exports 2017-2023.
   - PDF p.110 (printed p.100): energy sold 2022-2023.
   - Its 2018-2023 values are the same as in the 2024 edition.
3. **AUE Statistical Bulletins** 2015 (24th edition), 2016 (25th), 2017 (26th) and 2018 (27th). https://auptde.org/sites/default/files/2019-10/Statistical%20Bulletins%20{year}%20-%20{nn}th%20Edition.pdf (2018: folder 2019-12). Saved in `AUE/`. Pages used, row LIBYA:
   - p.4 capacity; p.6 generation; p.8 consumption; p.10 peak; p.16 exchange; p.20 losses.
   - The combined 2019-2021 bulletin (`AUE/AUE_2023-03_upload.pdf`, from https://auptde.org/sites/default/files/2023-03/...) has **empty rows for Libya**.
4. **Med-TSO, Mediterranean Adequacy Studies, Summer Outlook 2023.** https://med-tso.org/wp-content/uploads/2024/02/Med-TSO-Adequacy-Studies-Summer-Outlook-2023.pdf. Saved in `MedTSO/`. Table of expected capacities (row LY), and section 4.5 Libya (PDF p.47-49). The Med-TSO Statistical Factsheet 2024 (saved) gives Libya only as shares in charts.
5. **EEHC annual reports** 2014/15-2024/25, Egypt/Libya column of the interconnection table. Details in EGYPT.md; files in `data-source/raw/EGY/EEHC/`.
6. **EAPP flows**, `data-source/raw/EAPP/eapp_interconnections.csv`, row EGY->LBY, 2020-2024.
7. **Tariff: Council of Ministers (Government of National Unity), Decision No. 92 of 2023** on electricity tariffs, 2 Feb 2023. Text from the Libyan legal database lawsociety.ly. Saved as `tariff/lawsociety_cabinet_decision_92_2023.html`.
8. **Central Bank of Libya**: Economic Bulletin Q4 2025, Q1 2026 and Q2 2026; Exchange Rate Policy page. See `LBY_fx_tax.md`.
9. **GECOL historical** (Internet Archive): annual reports listing on www.gecol.ly/GAnnual_Report (files for 2008-2010 only). Saved in `GECOL/`; the files are truncated at 1 MB. Not used.

## 4. The series

### 4.1 Generation (GWh, calendar year)

| Year | Total (gross) | Combined cycle | Gas turbines | Steam | Net | Source |
|---|---|---|---|---|---|---|
| 2015 | 37,511 | 16,564 | 17,295 | 3,652 | | AUE |
| 2016 | 36,430 | 17,679 | 14,569 | 4,182 | | AUE |
| 2017 | 36,797 | 17,498 | 15,593 | 3,706 | | AUE |
| 2018 | 37,101 | 17,474 | 14,844 | 4,783 | | AUE |
| 2019-2021 | not found | | | | | |
| 2022 | 42,984.9 | 16,369.0 | 22,399.4 (main 22,021.9 + small 377.5) | 4,216.4 | 42,326.9 | GECOL/BSC |
| 2023 | 46,934.8 | 18,805.7 | 23,202.4 (22,858.1 + 344.3) | 4,926.7 | 46,174.1 | GECOL/BSC |
| 2024 | 51,496.6 | 20,644.4 | 25,541.6 (25,262.6 + 279.0) | 5,310.5 | 50,747.5 | GECOL/BSC |

### 4.2 Capacity (MW)

| Year | Installed (AUE) | Combined cycle | Gas | Steam | Other figure |
|---|---|---|---|---|---|
| 2015 | 9,455 | 3,995 | 3,846 | 1,614 | |
| 2016 | 10,224 | 4,540 | 3,995 | 1,689 | |
| 2017 | 10,224 | 4,540 | 3,995 | 1,689 | |
| 2018 | 10,511 | 3,995 | 4,822 | 1,694 | |
| 2023 | | | | | 8,910 MW expected thermal capacity, summer 2023 (Med-TSO, GECOL data) |

The AUE columns swap between editions. Combined cycle is 3,995 MW in 2015 and 2018, but gas is 3,995 MW in 2016-2017. Only the totals are reliable.

### 4.3 Balance (GWh)

| Year | Generation | Imports | Exports | Consumption (sold) | Source |
|---|---|---|---|---|---|
| 2015 | 37,511 | n.a. | n.a. | 14,066 | AUE |
| 2016 | 36,430 | 376 | 0 | 12,758 | AUE |
| 2017 | 36,797 | 302 (GECOL 302.3) | 0.4 (GECOL 0) | 12,886 | AUE |
| 2018 | 37,101 | 465 (GECOL 464.6) | 0.6 (GECOL 0.5) | 16,340 | AUE |
| 2019 | | 643.5 | 0.6 | | GECOL |
| 2020 | | 1,338.6 | 18.5 | | GECOL |
| 2021 | | 572.3 | 0.03 | | GECOL |
| 2022 | 42,984.9 | 502.5 | 0 | 18,172.5 | GECOL |
| 2023 | 46,934.8 | 660.5 | 55.0 | 20,189.4 | GECOL |
| 2024 | 51,496.6 | 472.2 | 571.0 | 26,897.1 | GECOL |

The 2022 and 2023 sales totals do not equal the sum of their printed parts. In 2022 the parts sum to 10,767.7 (the household row reads 822.7); in 2023 they sum to 23,189.4. The CSV keeps the printed totals and flags this.

### 4.4 Trade with Egypt (GWh)

| Period | Egypt to Libya | Libya to Egypt | Source |
|---|---|---|---|
| FY 2014/15 | 46.7 | 4 | EEHC (mirror) |
| FY 2015/16 | 292 | 16.0 | EEHC |
| FY 2016/17 | 104.6 | 0.1 | EEHC |
| FY 2017/18 | 255 | 0 | EEHC |
| FY 2018/19 | 327 | 0.3 | EEHC |
| FY 2019/20 | 482 | 0 | EEHC |
| FY 2020/21 | 610 | 0 | EEHC |
| FY 2021/22 | 597 | 0 | EEHC |
| FY 2022/23 | 446 | 0 | EEHC |
| FY 2023/24 | 446 | 0 | EEHC |
| FY 2024/25 | 99.2 | 0 | EEHC |
| 2020 | 683.9 | | EAPP |
| 2021 | 512.2 | | EAPP |
| 2022 | 530.8 | | EAPP |
| 2023 | 660.0 | | EAPP |
| 2024 | 573.6 | | EAPP |

### 4.5 Peak load (MW)

| Year | MW | Date | Source |
|---|---|---|---|
| 2014 | 6,520 | 9 Mar 2014 | AUE 2015 bulletin (2015 column blank) |
| 2015 | 6,750 | | AUE 2016 bulletin |
| 2016 | 7,017 | 31 Dec 2016, 20:00 | AUE |
| 2017 | 7,383 | 11 Jan 2017, 19:00 | AUE |
| 2018 | 7,158 | 28 Jul 2018, 21:00 | AUE |
| 2022 | 8,865 | | GECOL/BSC 2023 (+8.8%) |
| 2023 | 8,234 | | GECOL/BSC (-7.1%) |
| 2024 | 8,764 | | GECOL/BSC (+6.4%) |

The GECOL growth rate for 2022 implies a 2021 peak of about 8,150 MW. That is a derived value and is not in the CSV.

### 4.6 Tariffs, 2025

Council of Ministers Decision No. 92 of 2023, in force from 2 Feb 2023. No later tariff decision was found. 1 LYD = 1,000 dirham.

| Customer | Rate |
|---|---|
| Household | 40 dirham/kWh = **LYD 0.040/kWh**, flat (no blocks; the same rate at 300 kWh) |
| Household paying through bank instalments or salary deduction | LYD 0.025 |
| Heavy industry (named category) | **LYD 0.045/kWh** |
| Light industry | LYD 0.060 |
| Commercial | LYD 0.080 |
| Public facilities and street lighting | LYD 0.135 |
| Small agriculture | LYD 0.040 |
| Large agriculture | LYD 0.045 |
| Loads of 0.5 MW or more in winter and summer peak periods (Article 4) | LYD 1.000/kWh |

No fixed charges appear in the decision. No taxes are stated (see `LBY_fx_tax.md`).

At the 2025 average official rate (5.3026 LYD/USD, IMF IFS period average from CBL data; also World Bank WDI PA.NUS.FCRF), LYD 0.040 is USD 0.0075/kWh and LYD 0.045 is USD 0.0085/kWh. The explorer shows 0.005.

## 5. Comparison with the explorer

| Year | Ember total | Ember gas | Ember oil | Ember solar | Official generation | Ember vs official | Ember demand | Ember net imports | Official gen + imp - exp | Ember capacity | AUE installed |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2015 | 37,510 | 20,260 | 17,240 | 10 | 37,511 (AUE) | 0% | 37,510 | 0 | | 10,940 | 9,455 |
| 2016 | 31,420 | 22,800 | 8,610 | 10 | 36,430 (AUE) | -14% | 31,800 | 380 | 36,806 | 11,410 | 10,224 |
| 2017 | 33,280 | 22,830 | 10,440 | 10 | 36,797 (AUE) | -10% | 33,580 | 300 | 37,099 | 11,780 | 10,224 |
| 2018 | 34,179 | 22,410 | 11,760 | 9 | 37,101 (AUE) | -8% | 34,649 | 470 | 37,565 | 11,920 | 10,511 |
| 2019 | 34,630 | 23,250 | 11,370 | 10 | | | 35,410 | 780 | (GECOL net imports 643) | 12,080 | |
| 2020 | 29,502 | 21,630 | 7,860 | 12 | | | 30,762 | 1,260 | (GECOL net imports 1,320) | 12,080 | |
| 2021 | 34,794 | 26,610 | 8,170 | 14 | | | 35,574 | 780 | (GECOL net imports 572) | 12,560 | |
| 2022 | 35,114 | 26,700 | 8,400 | 14 | 42,985 (GECOL) | -18% | 35,834 | 720 | 43,487 | 13,730 | |
| 2023 | 34,212 | 24,900 | 8,840 | 472 | 46,935 (GECOL) | -27% | 34,212 | 0 | 47,540 | 13,730 | 8,910 expected (Med-TSO) |
| 2024 | 35,524 | 25,780 | 8,800 | 944 | 51,497 (GECOL) | -31% | 35,524 | 0 | 51,398 | 14,280 | |

**Generation.** Ember matches AUE only in 2015. After that, Ember is low and flat (31-36 TWh). The official series rises from 37 TWh (2018) to 51.5 TWh (2024). The higher GECOL figures fit its peak loads. For 2024: 51,497 GWh at a peak of 8,764 MW gives a load factor of 67%. The explorer understates Libyan generation and demand by about a third in 2023-2024.

**Fuel split.** Ember's gas/oil split cannot be checked; no official source splits output by fuel. GECOL's fuel table (m3) shows mostly natural gas, with light oil, heavy oil and crude.

**Solar.** Ember's 472 and 944 GWh of solar in 2023-2024 on 10 MW is not possible. No official source reports utility solar output.

**Net imports.**

- Ember 2016-2018 (380, 300, 470) match AUE (376, 302, 465).
- Ember 2019-2022 differ from GECOL: 780 vs 643, 1,260 vs 1,320, 780 vs 572, 720 vs 502.
- Ember 2023 and 2024 show zero net imports. GECOL shows net imports of 605 GWh in 2023 and net exports of 99 GWh in 2024.

**Explorer trade file.** The file (EAPP, Egypt to Libya only) gives 660.0 GWh for 2023. That equals GECOL's total imports from both neighbours (660.5), while EEHC reports 446 GWh to Libya in each of FY 2022/23 and FY 2023/24. The EAPP figure may therefore be Libya's total imports rather than Egypt's flow alone. For 2024, EAPP (573.6) is close to GECOL's exports (571.0), not its imports (472.2).

**Capacity.** Ember's 14.3 GW (2024) is nameplate including damaged, idle and unfinished units. The last official installed total is 10.5 GW (AUE, 2018). GECOL's expected thermal capacity for summer 2023 was 8.9 GW, with a minimum daily available of about 7 GW in the Med-TSO simulations. The earlier note's "available capacity about 6,500 MW (Nov 2025)" could not be traced to an official publication.

## 6. Open doubts

1. **Gap 2019-2021.** No national or regional publication was found for generation, capacity or peak in these years. The AUE rows are empty, and no BSC yearbook for those years is online.
2. **Basis of AUE vs GECOL.** The AUE totals (2015-2018) and the GECOL totals (2022-2024) may not be on the same basis (gross vs net, all plants vs GECOL plants). GECOL owns almost all plants, but this is not confirmed. Do not join them into one line without this caveat.
3. **2024 trade row.** GECOL 2024 exports (570,954 MWh) are larger than imports (472,167 MWh), for the first time in the series. The export figure is close to the EAPP 2024 Egypt-to-Libya flow. A column swap in the 2024 row cannot be excluded. EEHC reports only 99 GWh to Libya in FY 2024/25.
4. **Sales totals.** The 2022 and 2023 energy-sold totals do not equal the sum of their parts (section 4.3).
5. **AUE capacity columns.** The combined-cycle and gas columns swap between editions.
6. **Capacity after 2018.** No official installed or available capacity is published. Med-TSO's 8,910 MW is a model input. GECOL's daily social-media posts on available capacity could not be accessed or archived.
7. **Tariff.** Decision 92/2023 is the latest found. I could not confirm in a GECOL source that it applied unchanged in 2025. The text is from a legal database, not the official gazette.
8. **FX.** The 2025 average (5.3026) comes from the IMF, not from a CBL publication; the CBL's own bulletins give period-end rates only for 2025. It reflects the 13.3% devaluation of 6 April 2025. For 2024 the CBL's period average (4.80) is slightly below the IMF's (4.832). See `LBY_fx_tax.md`.
9. **Peak definition.** The peaks are served load, with frequent load shedding. Med-TSO simulates peak demand near 10 GW for summer 2023, against a served peak of 8,234 MW.

## 7. Sources tried without result

- **gecol.ly.** It cannot be reached from the World Bank network. The Internet Archive copies of the annual-report pages list only 2008-2010. The "Statistics" pages captured in 2022-2023 are 404 errors.
- **AUE 2019-2021 combined bulletin.** The Libya rows are empty.
- **STEG (Tunisia) annual reports 2022 and activity report 2023**, as a mirror for Tunisia-Libya trade. Downloaded from the Internet Archive, but they are image-only or broken. The live site timed out. No mirror for Tunisia was obtained.
- **Med-TSO Statistical Factsheet 2024.** Libya appears only as percentage shares.
- **Attaqa interview** with the Libyan electricity minister (3 Oct 2025): no figures.
- **Libyan Ministry of Electricity and Renewable Energy, and REAOL** (renewables authority): not searched in this pass.
- **UN Statistics Division energy data.** Not used: it ranks below the official and regional sources, and the gap years would only be filled with an international estimate.

## Exchange rate and taxes (tariff)


All sources accessed 2026-12-20. Saved copies are under `data-source/raw/LBY/CBL/` and `data-source/raw/LBY/tariff/`.

## 1. Exchange rate, 2025

**5.3026 LYD per USD**: official rate, period average for 2025, as published by the IMF from CBL data.

- **IMF source.** IMF International Financial Statistics, Exchange Rates dataset (IMF.STA, ER), series LBY / XDC_USD (domestic currency per US dollar) / PA_RT (period average) / annual, 2025 = 5.302566666666665 (IFS flag true).
  - Query: https://api.imf.org/external/sdmx/2.1/data/IMF.STA,ER/LBY.XDC_USD.PA_RT.A?startPeriod=2020&endPeriod=2025. Saved as `IMF/IMF_ER_LBY_XDC_USD_PA_RT_A_2020-2025.xml`.
  - The annual value is the mean of the 12 IMF monthly period averages (same dataset, `PA_RT.M`, saved as `IMF/IMF_ER_LBY_XDC_USD_PA_RT_M_2025.xml`).
- **Monthly averages, 2025:**

  | Month | Rate |
  |---|---|
  | Jan | 4.9311 |
  | Feb | 4.9071 |
  | Mar | 4.8352 |
  | Apr | 5.4882 |
  | May | 5.4763 |
  | Jun | 5.4335 |
  | Jul | 5.4146 |
  | Aug | 5.4230 |
  | Sep | 5.4056 |
  | Oct | 5.4296 |
  | Nov | 5.4597 |
  | Dec | 5.4269 |

- **Devaluation.** The 6 April 2025 devaluation is reflected: the monthly rate jumps from 4.84 in March to 5.49 in April.
- **World Bank WDI.** Indicator PA.NUS.FCRF ("Official exchange rate, LCU per US$, period average") gives the same value, 5.30256666666666 for 2025 (last updated 2026-12-16). https://api.worldbank.org/v2/country/LBY/indicator/PA.NUS.FCRF?format=json. Saved as `WB/WDI_PA.NUS.FCRF_LBY.json`.
- **End of period.** The IMF end-of-period 2025 value is 5.4063. The CBL table below gives 5.4020 buying and 5.4291 selling at 31 Dec 2025.
- **In USD.** Household LYD 0.040/kWh = USD 0.0075/kWh. Heavy industry LYD 0.045/kWh = USD 0.0085/kWh.

**The CBL itself publishes no 2025 period average** in the documents I could reach. Its Economic Bulletin tables give period-end rates only. Its daily official-rate page (https://cbl.gov.ly/en/currency-exchange-rates/) is JavaScript-driven and returned no history to a scripted request, so the daily series could not be retrieved. Its Q2 2026 bulletin prints "5.3" above the 2025 column of its trade tables (Table No. 33, PDF p.70) without a label; this is consistent with the IMF average.

What the CBL publishes:

**(a) Period-end official rates, US dollar (LYD per USD, buying / selling).**

- Source: CBL, Economic Bulletin, fourth quarter 2025 (النشرة الاقتصادية الربع الرابع 2025), Table No. (35) "Exchange Rate of LYD against Int. Currencies", columns "US Dollar, Buying / Selling", rows "End of". PDF p.78.
- URL: https://cbl.gov.ly/micifaf/2026/03/النشرة-الإقتصادية-الربع-الرابع-2025.pdf. Saved as `CBL/economic_bulletin_Q4_2025.pdf`.

| End of | Buying | Selling |
|---|---|---|
| 2024 (31 Dec) | 4.9036 | 4.9281 |
| Q1 2025 | 4.8250 | 4.8492 |
| Q2 2025 | 5.3792 | 5.4062 |
| Q3 2025 | 5.3944 | 5.4215 |
| 31 Oct 2025 | 5.4285 | 5.4557 |
| 30 Nov 2025 | 5.4351 | 5.4624 |
| 31 Dec 2025 | 5.4020 | 5.4291 |

- The same table in the first-quarter 2026 bulletin repeats the end-2025 value (row 2025: 5.4020 / 5.4291). Saved as `CBL/2026-1st-Quarter-Economic-Bulletin.pdf` (https://cbl.gov.ly/en/wp-content/uploads/sites/4/2026/07/2026-1st-Quarter-Economic-Bulletin.pdf), PDF p.78.

**(b) Devaluation during 2025.**

- CBL page "Exchange Rate Policy" (https://cbl.gov.ly/en/exchange-rate-policy/, saved as `CBL/exchange-rate-policy_en.html`): "On the 26th of March 2025 ... Decision No. (18) regarding reducing the value of the Libyan dinar by 13.3%, so that each Libyan dinar becomes equivalent to 0.1349 Special Drawing Rights Units (SDRs). This decision has been in effect since the 6th of April 2025."
- The next devaluation (14.7%, LYD 1 = SDR 0.1150) took effect on 18 January 2026, so it does not affect 2025.

**(c) CBL period averages in its own bulletins stop at 2024.**

- The Q4 2025 bulletin, balance of payments memorandum items (PDF p.67), row "Official exchange rate, LD/US$, (pa)" (period average), gives 4.80 for 2024, 4.80 for 2023 and 4.80 for 2022.
- The Q1 and Q2 2026 bulletins do not carry this memorandum row. Saved as `CBL/economic_bulletin_Q2_2026.pdf` (https://cbl.gov.ly/en/wp-content/uploads/sites/4/2026/10/النشرة-الاقتصادية-للربع-الثاني-2026-م-1.pdf).
- That Q2 2026 bulletin prints "5.3" above the 2025 column of its trade tables (Table No. 33, PDF p.70). The figure has no label; it matches the IMF average above.

**Not covered.** Libya also applied a fee or tax on foreign-exchange sales for commercial and personal purposes in some years. The CBL policy page describes the fee introduced in 2018. I did not establish its rate in 2025. The official rate above excludes it.

## 2. Taxes on electricity in 2025

- **Tariff decision.** The tariff decision (Council of Ministers Decision No. 92 of 2023) gives prices in dirham per kWh. It says nothing about taxes, VAT or other levies. Saved as `tariff/lawsociety_cabinet_decision_92_2023.html`.
- **VAT.** Libya has no value added tax.
- **Other levies.** I found no electricity-specific tax or levy in force in 2025.
- **Stamp duty.** I did not check whether stamp duty (Law No. 12 of 2004 on stamp duty) applies to electricity bills or contracts.
- **Conclusion.** The tariffs in `LBY_tariffs.csv` are the published rates, with taxes treated as none, under this doubt.
