# Uzbekistan: official electricity statistics 2015-2025

**Second check (20 December 2026), corrections to the text below:**

- Generation: SIAT total, solar and wind; hydro from UNSD (2015-2024) and the Ministry (2025); thermal is the rest. Trade totals from UNSD and the 2025 balance; the Comtrade rows below are not used; no peak is shown.
- Uzbekhydroenergo's 8.2 TWh for 2024 could not be checked in the saved post (an image not saved); UNSD's 8,200 GWh is used.
- The Ministry's 2.4 GW of hydro is the status at the start of 2026.


All sources accessed 2026-12-20. Calendar years. GWh = million kWh. Every saved document is under

## 1. What to use (short)

| Block | Best official series | Coverage | File |
|---|---|---|---|
| Generation, total | Statistics Agency SIAT 1.02.02.0004 | 2015-2025 (2025 preliminary) | UZB_generation.csv |
| Generation, solar and wind | SIAT 1.02.02.0006 and 0007 | 2015-2025 | UZB_generation.csv |
| Generation, hydro | UNSD Energy Statistics Database 015HY for 2015-2024 (section 13, checked against the 2020 balance); Ministry of Energy for 2025 | 2015-2025 | UZB_unsd.csv, UZB_generation.csv |
| Generation, gas/coal/oil split | none published | none | |
| Demand (generation + imports - exports) | SIAT 1.02.02.0028 "Volume of electricity supply" | 2015-2025 | UZB_balance.csv |
| Net imports | SIAT 0028 minus SIAT 0004 | 2015-2025 | section 5 |
| Gross imports and exports | UNSD 03/04 for 2015-2024 (net equals SIAT, section 13); Statistics Agency energy balances for 2020 and 2025 | 2015-2025 | UZB_unsd.csv, UZB_trade.csv, UZB_balance.csv |
| Trade by partner | no official source found; UN Comtrade (last resort) and the Afghan mirror | 2015-2025 | UZB_trade.csv |
| Capacity | SIAT total, thermal, hydro 2015-2025; Ministry by type at 1 Jan 2026 | | UZB_capacity.csv |
| Peak | only record announcements, none stated as the annual maximum | 2024, 2025 candidates | UZB_peak.csv |
| Tariffs 2025 | CoM Resolution 204 (2024) as amended by CoM Resolution 194 (2025) | 2025 | UZB_tariffs.csv, UZB_fx_tax.md |

The key new finding: SIAT 1.02.02.0028 "Volume of electricity supply" (Russian title "Объём поставки
электроэнергии") equals production + imports - exports. This holds exactly for 2025 (86,924.2 + 4,130.0 -
3,874.4 = 87,179.8) and to 0.2 GWh for 2020 (66,500.7 + 5,206.8 - 2,686.5 = 69,021.0 against 69,021.1),
using the two energy balances below. It is therefore an official demand series with the explorer's
definition, and SIAT 0028 minus SIAT 0004 is official net imports for every year.

## 2. Definitions

- **SIAT production (1.02.02.0004)**: "Volume of electricity production", Republic of Uzbekistan
  including data not allocated to regions. The methodology note says the industry data come from
  monthly and annual reports of legal entities, quarterly sample surveys of small enterprises and
  micro-firms, quarterly samples of individual entrepreneurs (tax data) and household surveys. So
  autoproducers and small plants are covered in principle. The series is gross (the 2025 energy
  balance books own use of 4,739 GWh separately). 2010-2024 final, 2025 preliminary (edition last
  modified 2026-09-02 / 2026-11-06).
- **SIAT solar (0006) and wind (0007)**: electricity produced by solar and wind power plants. Whether
  rooftop solar is included is not stated (see doubts).
- **SIAT supply (0028)**: Obyom postavki elektroenergii, = production + imports - exports (checked above).
- **SIAT capacity**: 0001 total installed capacity of power plants, 0002 thermal power plants and CHPs,
  0003 hydro power plants (MW, end of year). Solar and wind are not published separately; the
  residual total - thermal - hydro is not an official figure.
- **Ministry of Energy figures**: "operational data" (tezkor ma'lumot / оперативные сведения) from the
  dispatch system, rounded to 0.1 bn kWh. Totals differ slightly from SIAT (2024: 81.5 against 82.7).
- **Energy balances**: in ktoe. Converted at 11.63 GWh/ktoe. The factor is confirmed on the 2025
  balance: households 1,530.331 ktoe x 11.63 = 17,797.7 GWh, identical to SIAT 1.02.02.0021 (supply
  to the housing sector, 2025: 17,797.7).

## 3. Sources

| # | Source | URL | Page / table | Saved as |
|---|---|---|---|---|
| S1 | Statistics Agency, SIAT open data, indicators 1.02.02.0001/0002/0003/0004/0006/0007/0019/0020/0021/0028/0030-0033/0036 | https://siat.stat.uz/data/440/?lang=en (JSON https://api.siat.stat.uz/media/uploads/sdmx/sdmx_data_<id>.json, ids 588, 376, 380, 440, 446, 458, 2684, 2685, 2686, 3167, 3169-3172, 4618) | national row (code 1700) | sdmx_data_<id>_2026-12-20.json |
| S2 | Statistics Agency, Pilot fuel and energy balance of the Republic of Uzbekistan for 2025 (ktoe) | https://stat.uz/img/news/balans-1_1-2025_p74399.xlsx, listed on https://stat.uz/ru/ofitsialnaya-statistika/energoeffektivnost-i-toplivno-energeticheskij-balans | sheet "Cвод баланс", column "Электроэнергия" | balans-1_1-2025_p74399.xlsx; stat_uz_ru_energoeffektivnost-i-toplivno-energeticheskij-balans.html; stat_uz_en_energy-efficiency-and-fuel-balance.html |
| S3 | Statistics Agency, "Analytical data on energy production and use: fuel and energy balance of the Republic of Uzbekistan for 2020" | https://stat.uz/images/uploads/reliz2021/sanoat_ru_2021.pdf | p.3 (production, imports, exports), p.15 (solar) | sanoat_ru_2021.pdf |
| S4 | Ministry of Energy, "2025-yilda yoqilg'i-energetika sohasida amalga oshirilgan ishlar" (5 Jan 2026) | https://gov.uz/oz/minenergy/news/view/127308 (gov.uz refuses automated access; Internet Archive capture https://web.archive.org/web/20261010093741/https://gov.uz/oz/minenergy/news/view/127308); same text Telegram https://t.me/minenergy_uz/18768 and /18770 | whole page | gov_uz_oz_minenergy_news_view_127308_wayback20261010093741.html; t_me_minenergy_uz_18768_embed.html; t_me_minenergy_uz_18770_embed.html |
| S5 | Ministry of Energy, "2024-yilda energetika sohasida amalga oshirilgan ishlar haqida ma'lumot" (3 Feb 2025) | https://gov.uz/oz/minenergy/news/view/39442 (Internet Archive 20251224190232; Russian 20260304123436) | section "2024-yilda yashil elektr stansiyalar" | gov_uz_oz_minenergy_news_view_39442_wayback20251224190232.html; gov_uz_ru_..._39442_wayback20260304123436.html |
| S6 | Ministry of Energy, "Выработки электроэнергии" 2016-2025 (updated 6 Jan 2026) | https://gov.uz/ru/minenergy/news/view/116764 (Internet Archive 20260812083144); Telegram https://t.me/minenergy_uz/18777, /14437, /10347, /7258 | list | gov_uz_ru_minenergy_news_view_116764_wayback20260812083144.html (+ uz, en); t_me_minenergy_uz_*.html |
| S7 | Ministry of Energy, supply to consumers 2016-2025 | https://t.me/minenergy_uz/18779 (6 Jan 2026) | list | t_me_minenergy_uz_18779_embed.html |
| S8 | Ministry of Energy, hydro 2025 | https://t.me/minenergy_uz/19391 (17 Mar 2026) | text | t_me_minenergy_uz_19391_embed.html |
| S9 | Uzbekhydroenergo JSC, 2025 delivery | https://t.me/uzgidrouz/16493 (31 Dec 2025) | text | t_me_uzgidrouz_16493_embed.html |
| S10 | Ministry of Energy, peak announcements | https://t.me/minenergy_uz/17159 (22 Jul 2025), /12322 (27 Jul 2024), /18892 (21 Jan 2026), /19146 (18 Feb 2026), /8181 (14 Jun 2023), /20542 (20 Jul 2026) | text | t_me_minenergy_uz_<id>_embed.html |
| S11 | Ministry of Energy, rooftop solar 2025, monthly balances | https://t.me/minenergy_uz/18841, /21203, /8254, /12374, /19113, /19146 | text | t_me_minenergy_uz_<id>_embed.html |
| S12 | UN Comtrade, reporter Uzbekistan (860), HS 2716 | 2017-2023: data-source/raw/COMTRADE/UZB_<year>_<M or X>.json (already in repo); 2024-2025: https://comtradeapi.un.org/public/v1/preview/C/A/HS?reporterCode=860&period=<year>&cmdCode=2716&flowCode=<M or X> | quantity, unit 1000 kWh | comtrade_preview_UZB_2024_M.json etc. |
| S13 | Afghanistan NSIA/CSO statistical yearbooks (mirror) | see data-source/raw/AFG/afg_trade_nsia.csv (each row has table, page and archive URL) | imports from Uzbekistan | (AFG folder) |
| S14 | Tariffs, VAT, FX | see UZB_fx_tax.md and UZB_tariffs.csv (lex.uz CoM Resolutions 204/2024, 194/2025, 319/2024; Tax Code art. 258; CBU Annual report 2025 p.20) | | lex_uz_*.html, gov_uz_minenergy_news_view_15899.html, Annual-report-2025.pdf, EXR_Uzbekistan_STA.xml |

## 4. Generation (GWh)

| Year | SIAT total | SIAT solar | SIAT wind | Ministry total (bn kWh) | Hydro (official) |
|---|---|---|---|---|---|
| 2015 | 57,658.1 | 0.003 | 0.0 | | |
| 2016 | 59,100.5 | 0.3 | 0.0 | 59.0 | |
| 2017 | 60,820.1 | 0.7 | 0.0 | 60.7 | |
| 2018 | 62,896.6 | 0.2 | 0.0 | 62.8 | |
| 2019 | 63,531.6 | 0.1 | 15.5 | 63.6 | |
| 2020 | 66,500.7 | 0.03 | 0.0 | 66.4 | 4,999.7 (derived, S3) |
| 2021 | 71,364.6 | 49.0 | 1.2 | 71.3 | |
| 2022 | 74,269.3 | 435.8 | 0.0 | 74.3 | |
| 2023 | 78,005.4 | 622.4 | 7.2 | 78.0 | |
| 2024 | 82,739.7 | 3,965.2 | 789.6 | 81.5 | |
| 2025 | 86,924.2 (prelim.) | 7,300.7 | 4,219.7 | 86.7 | 6,500 (S8) |

- Hydro 2020: energy balance 2020, primary electricity production 429.9 ktoe (hydro + solar + wind),
  minus solar 0.003 ktoe (p.15), wind 0: (429.9 - 0.003) x 11.63 = 4,999.7 GWh. A conversion and a
  negligible subtraction, labelled "Derived" in the CSV.
- Hydro 2025: Ministry, "2025-yilda GESlar tomonidan 6,5 mlrd kVt·soat elektr energiyasi ishlab
  chiqarildi" (S8). Uzbekhydroenergo says it delivered 6.5 bn kWh to Uzenergosotish in 2025 (S9).
- Other official figures for 2025 that do not agree exactly:
  - Ministry 2025 results (S4): solar, wind and hydro 16.8 bn kWh; solar and wind 10.5 bn kWh. The
    difference (6.3) is 0.2 below the Ministry's own hydro figure.
  - Energy balance 2025 (S2): primary electricity production 1,596.847 ktoe = 18,571.3 GWh. Minus SIAT
    solar and wind gives 7,050.9 GWh of hydro, 0.55 TWh above the Ministry figure. SIAT "share of green
    energy" 2025 (1.02.02.0036) is 21.4%, which matches the balance (18,571 / 86,924 = 21.4%).
- Ministry 2024 (S5): solar 4,061.3 GWh, wind 799.2 GWh (SIAT: 3,965.2 and 789.6).
- Ministry: small rooftop panels (2 GW) produced 2 bn kWh in 2025 (https://t.me/minenergy_uz/18841).
  The Ministry's 10.5 bn kWh is for "all solar and wind power plants" and its 2026 monthly balances
  list rooftop separately (S11), so 10.5 likely excludes rooftop. SIAT solar + wind 2025 is 11,520.4,
  1.0 TWh above the Ministry. Whether SIAT includes rooftop injections is not stated.
- Thermal split by fuel (gas, coal, oil): not published by the Statistics Agency, the Ministry, TPP JSC
  or NEGU in anything I could find. The 2025 balance gives only the fuel inputs of CHPs (coal 1,492.7
  ktoe, natural gas 7,747.8 ktoe, fuel oil 262.4 ktoe) and books their output at 3,429.8 ktoe (39,888
  GWh), far below the roughly 68 TWh of thermal output implied by SIAT, with the "power plants" row
  left at zero. It cannot be used for a fuel split.
- The Ministry's operational monthly balances for 2026 split generation into TPP, large solar and wind,
  hydro, rooftop and block stations (e.g. January-August 2026: 44.5 / 9.1 / 6.2 / 2.3 / 0.69 bn kWh,
  https://t.me/minenergy_uz/21203), but I found no such breakdown for a full calendar year 2015-2025.

## 5. Balance and demand (GWh)

| Year | Generation (SIAT 0004) | Supply = demand (SIAT 0028) | Net imports (0028 - 0004) | Imports | Exports | Ministry: supplied to consumers (bn kWh) |
|---|---|---|---|---|---|---|
| 2015 | 57,658.1 | 56,368.6 | -1,289.5 | | | |
| 2016 | 59,100.5 | 57,605.2 | -1,495.3 | | | 45.7 |
| 2017 | 60,820.1 | 60,180.8 | -639.3 | | | 47.4 |
| 2018 | 62,896.6 | 62,502.8 | -393.8 | | | 50.5 |
| 2019 | 63,531.6 | 64,844.0 | 1,312.4 | | | 52.7 |
| 2020 | 66,500.7 | 69,021.1 | 2,520.4 | 5,206.8 (S3) | 2,686.5 (S3) | 55.8 |
| 2021 | 71,364.6 | 74,951.7 | 3,587.1 | | | 59.1 |
| 2022 | 74,269.3 | 76,543.3 | 2,274.0 | | | 62.6 |
| 2023 | 78,005.4 | 80,755.7 | 2,750.3 | | | 66.1 |
| 2024 | 82,739.7 | 84,185.4 | 1,445.7 | | | 67.5 |
| 2025 | 86,924.2 | 87,179.8 | 255.6 | 4,130.0 (S2) | 3,874.4 (S2) | 71.0 |

- 2025 balance (S2), electricity column, in GWh: own use of the energy sector 4,739.0, losses 1,546.2,
  final consumption 67,816.6 (households 17,797.7). The electricity column does not close (primary
  supply 1,618.8 ktoe + CHP output 3,429.8 = 5,048.6 against uses of 6,371.6 ktoe), so the losses
  figure is doubtful and is flagged in the CSV. No losses figure for 2015-2024 was found.
- Ministry "supplied to consumers" (S7) is a narrower concept (deliveries to end users after losses and
  own use); it is not demand in the explorer's sense. Telegram post 18771 (2 Jan 2026) gives 77.1 bn kWh
  for 2025 while S4 and S7 give 71.0.
- The Energy Minister was quoted in the press (Tashkent Times, Dec 2025,
  https://www.tashkenttimes.uz/national/16630-uzbekistan-has-become-net-exporter-of-electricity-says-energy-minister;
  not checked against an official text) saying Uzbekistan became a net exporter in 2025. The Statistics
  Agency data show a small net import (+255.6 GWh) for 2025.

## 6. Trade

### Official totals
Only two years have official gross figures: 2020 (imports 5,206.8, exports 2,686.5; S3) and 2025
(imports 4,130.0, exports 3,874.4; S2). Net imports for every year come from SIAT (section 5). No official
breakdown by partner was found: SIAT has no trade indicator, the Ministry's monthly posts give totals for
partial periods only (e.g. January-May 2023: imports 2.5 bn kWh, exports 1.1 bn kWh), and NEGU publishes
nothing comparable online. Partner rows in UZB_trade.csv are therefore Comtrade or mirror data, labelled
in the `basis` column.

### UN Comtrade, reported by Uzbekistan (GWh; last resort)

| Year | Imp. KAZ | Imp. KGZ | Imp. TJK | Imp. TKM | Exp. AFG | Exp. KAZ | Exp. KGZ |
|---|---|---|---|---|---|---|---|
| 2017 | | 1,143.0 | | | 1,798.8 | 0.1 | 0.1 |
| 2018 | | 752.2 | 1,480.9 | | 2,591.8 | 0.1 | |
| 2019 | 839.3 | | 1,425.1 | 1,115.0 | 2,023.0 | | |
| 2020 | 710.8 | | 566.7 | 3,441.2 | 3,050.7 | 253.1 | |
| 2021 (est.) | 234.8 | | 328.4 | 1,399.6 | 1,472.8 | | |
| 2022 | | | 823.2 | 3,903.6 | 1,649.4 | | 1,300.0 |
| 2023 | | | 884.4 | 4,062.4 | 1,664.5 | | |
| 2024 | | | 933.2 | 3,029.0 | 1,813.9 | 173.8 | 515.0 |
| 2025 | | | 1,116.4 (est.) | 2,629.1 | 2,100.0 | 522.2 | 1,130.2 |

Uzbekistan did not report 2015-2016. 2021 quantities are flagged as estimated by Comtrade, as is the 2025
Tajikistan import. Tiny 2017-2022 quantities to other partners (below 0.5 GWh, or many non-neighbours in
2022) are customs noise and are kept in the CSV only for the five neighbours.

Consistency with the official figures:
- 2020: Comtrade imports 4,718.7 and exports 3,303.8 (net +1,414.9) against official 5,206.8 and 2,686.5
  (net +2,520.3).
- 2025: Comtrade imports 3,745.5 and exports 3,752.4 (net -6.9) against official 4,130.0 and 3,874.4 (net
  +255.6).
- Net imports against SIAT: 2019 +1,356 against +1,312; 2021 +490 against +3,587; 2022 +1,777 (five
  neighbours) against +2,274; 2023 +3,282 against +2,750; 2024 +1,459 against +1,446.
- Comtrade is close in 2019 and 2024 but far off in 2021 (estimated quantities) and does not match the
  2020 and 2025 balances. It should only be used for the partner split, scaled or not, with a label.

### Afghan mirror (NSIA, Afghanistan imports from Uzbekistan, GWh)

| Year | NSIA (Afghan year) | Comtrade, Uzbek exports to AFG |
|---|---|---|
| 2015 (1394) | 1,354.1 | not reported |
| 2016 (1395) | 1,654.1 | not reported |
| 2017 (1396) | 2,009.1 | 1,798.8 |
| 2018 (1397) | 2,592.4 | 2,591.8 |
| 2019 (1398) | 2,023.3 | 2,023.0 |
| 2020 (1399) | 2,674.5 | 3,050.7 |

2018 and 2019 agree to within 1 GWh. The Afghan year runs from about 21 December to 20 December. For
2015-2016 the mirror is the only partner figure; SIAT net exports in those years (1,289.5 and 1,495.3)
are consistent with exports to Afghanistan being the main flow.

## 7. Installed capacity (MW, end of year)

| Year | SIAT total | SIAT thermal | SIAT hydro | Total - thermal - hydro (not official) |
|---|---|---|---|---|
| 2015 | 13,215.8 | 11,335.4 | 1,880.4 | 0.0 |
| 2016 | 14,102.1 | 12,221.7 | 1,880.4 | 0.0 |
| 2017 | 14,373.9 | 12,516.4 | 1,857.5 | 0.0 |
| 2018 | 14,191.4 | 12,276.5 | 1,914.9 | 0.0 |
| 2019 | 15,939.4 | 14,031.9 | 1,907.5 | 0.0 |
| 2020 | 16,643.0 | 14,620.4 | 2,020.6 | 2.0 |
| 2021 | 16,493.3 | 14,440.3 | 2,051.9 | 1.1 |
| 2022 | 17,658.9 | 15,232.3 | 2,225.2 | 201.4 |
| 2023 | 20,400.5 | 16,319.4 | 3,831.9 | 249.2 |
| 2024 | 19,779.4 | 15,683.9 | 3,134.2 | 961.3 |
| 2025 | 24,743.5 (prelim.) | 18,279.9 | 2,655.0 | 3,808.6 |

Ministry of Energy at 1 January 2026 (S4): 148 plants, 25,797 MW = TPP and CHP 17,551; hydro 2,441 (more
than 100 HPPs); solar 3,930 (15 plants); wind 1,652 (5 plants); block stations 223. Batteries (1,245 MW
added in 2025) and about 2,000 MW of small rooftop panels are outside this total. Additions in 2025: solar
1,413, wind 752, batteries 1,245, TPP 1,065, hydro 168, cogeneration 102. Additions in 2024 (S5): solar
1,000, wind 800, TPP 965.2, hydro 22.7, batteries 300.

The SIAT capacity series has problems after 2022 (see doubts). For the fuel split at end 2025, the
Ministry figure is the only official source with solar and wind separated. No official by-type totals
were found for end 2015-2024 apart from SIAT thermal and hydro, and no split of thermal capacity by fuel.

## 8. Peak load

No source gives the annual maximum as such. Candidates (UZB_peak.csv, both marked CANDIDATE):
- 2025: 13.3 GW on 21 July 2025 at 17:00, "maximum power of the energy system", National Dispatch Center
  data, announced as a new historical record (S10, post 17159). I scanned all Ministry posts from July
  to early September 2025 and found no higher value. The Ministry reported the winter 2025/26 peaks at
  13.0-13.2 GW (post 19146) and 13.0 GW on 20 January 2026 (post 18892), so 13.3 GW was probably the
  2025 maximum, but this is not stated.
- 2024: 11,822 MW on 25 July 2024 at 15:47, summer absolute record (post 12322). The Jan 2026 post cites
  a previous winter record of 12.5 GW without a date, so the 2024 maximum may be higher.
- Earlier: 28 July 2023 summer maximum = 11,822 - 343 = 11,479 MW (derived from post 12322); July 2022
  maximum load "did not exceed 10,800 MW" (post 8181). Not annual maxima.
- Ministry 2026 posts (for context): 13.8 GW on 19 July 2026 (post 20542).

## 9. Tariffs, VAT and FX (summary; details in UZB_tariffs.csv and UZB_fx_tax.md)

- Households (group III), UZS/kWh incl. VAT, increasing blocks (each kWh priced in its slice, confirmed
  by the Ministry's worked example of 9 July 2024, https://gov.uz/uz/minenergy/news/view/15899):
  1 Jan-30 Apr 2025: 0-200 kWh/month 450; 201-1000 900; 1001-5000 1,350; 5001-10000 1,575; above 10000
  1,800. From 1 May 2025: 0-200 600; 201-500 800; 501-1000 1,000; 1001-5000 1,500; 5001-10000 1,750; above
  10000 2,000. Base norm 200 kWh/month in all seasons. Households in buildings with centralised electric
  cooking stoves pay 50%.
- Legal entities: 900 UZS/kWh (Jan-Apr 2025) then 1,000 (May-Dec 2025); 1,000 all year for Almalyk MMC,
  Navoi MMC, Uzbekistan Metallurgical Combine, budget organisations and budget-funded pumping. Group I
  time-of-day coefficients x1.5 peak and /1.5 night (computed rows, labelled).
- Legal basis: CoM Resolution No. 204 of 16.04.2024, Annex 1, as amended by CoM Resolution No. 194 of
  31.03.2025 (https://lex.uz/docs/6884060, editions by date; https://lex.uz/docs/7458466). Rules: CoM
  Resolution No. 319 of 31.05.2024 (https://lex.uz/docs/6954979).
- VAT 12%, Tax Code art. 258 part 1 (https://lex.uz/docs/4674902#4682449); published tariffs include VAT.
- 2025 average 12,575 UZS per USD, CBU Annual report 2025, p.20.

## 10. Comparison with the current explorer data

- Generation (OWID/Ember with SIAT solar and wind): the sum of fuels is within 0.7% of SIAT 0004 in
  2015-2021, +1.1% in 2022 (75,066 against 74,269) and -2.0% in 2023 (76,430 against 78,005). The
  explorer stops at 2023; SIAT adds 2024 and 2025.
- Demand (OWID electricity_demand): within 0.7% of SIAT 0028 in 2015-2021, +1.1% in 2022, -1.3% in 2023.
- Hydro: Ember 2020 5,000 GWh matches the official derived 4,999.7. No other year can be checked.
- Capacity: the explorer block equals the earlier SIAT edition for 2015-2023 (no change in the new
  edition for those years). Its "Solar+Wind" residual (total - thermal - hydro) is not an official
  series. It does not fit the Ministry's figures: SIAT residuals are 961.3 MW for 2024 and 3,808.6 MW
  for 2025, while the Ministry counts 5,582 MW of solar and wind at 1 Jan 2026 and reports 1,800 MW of
  solar and wind commissioned in 2024 alone (see doubts on SIAT hydro). SIAT 2024 total was revised from
  21,501.4 to 19,779.4 in the 2026 edition.
- Trade: the explorer uses Comtrade as reported by Uzbekistan for 2017-2023 (values identical to
  section 6). 2015-2016 are zeros in the explorer, but Uzbekistan was a net exporter of 1.3-1.5 TWh in
  those years (SIAT) and exported 1.35-1.65 TWh to Afghanistan (NSIA mirror): the zeros are missing
  data, not zero trade.

## 11. Open doubts

1. **No official fuel split of thermal generation** (gas, coal, oil) for any year. If the explorer keeps
   Ember's split, it should be labelled as such.
2. **Hydro generation**: no official annual series for 2015-2024. 2025 has three official values: 6.5 bn
   kWh (Ministry, Uzbekhydroenergo), 6.3 (Ministry green minus solar/wind) and 7,050.9 GWh (Statistics
   Agency balance minus SIAT solar/wind). Press figures of 8.16 (2024) and 6.3 (2025) bn kWh attributed
   to the Ministry by spot.uz are spot.uz's own subtractions, not published figures.
3. **SIAT hydro capacity 2023 (3,831.9 MW) and 2024 (3,134.2 MW)** are inconsistent with the Ministry
   (2,441 MW at 1 Jan 2026, more than 100 HPPs) and with SIAT 2025 (2,655.0). Probably solar or other
   capacity booked under hydro. Same issue for SIAT thermal 2024 (15,683.9, below 2023 although 965 MW
   of TPP were commissioned in 2024).
4. **Solar and wind scope**: SIAT 2025 solar + wind (11,520.4 GWh) exceeds the Ministry's 10.5 bn kWh by
   about 1 TWh; rooftop panels produced about 2 bn kWh in 2025. Not resolved.
5. **Pilot balance 2025** does not close for electricity; only its imports and exports are confirmed (they
   reproduce SIAT supply exactly). Losses (1,546 GWh, under 2% of supply) look too low.
6. **Trade by partner**: no official source; Comtrade disagrees with the official totals by several
   hundred GWh in both checkable years.
7. **Peak**: no annual maximum published; 2024 and 2025 values are record announcements. NEGU and the
   National Dispatch Center publish no annual statistics online that I could find.
8. **Access**: gov.uz refuses connections from this laptop and from the fetch tool (ECONNREFUSED);
   Ministry pages were read from Internet Archive captures (cited) and from the Ministry's official
   Telegram channel (@minenergy_uz), which republishes the same texts. Three Ministry pages could not
   be read at all (news 115858 "So'nggi 5 yilda O'zbekiston energetikasi", 115891, 143492; no archive
   copy). stat.uz returned 403 to the fetch tool but was reachable directly.
9. **2025 values are preliminary** in SIAT (final figures expected in the 2027 edition).

## 12. Files saved under data-source/raw/UZB/ by this task

sdmx_data_{588,376,380,440,446,458,2684,2685,2686,3167,3169,3170,3171,3172,4618}_2026-12-20.json;
balans-1_1-2025_p74399.xlsx; stat_uz_en_energy-efficiency-and-fuel-balance.html;
stat_uz_ru_energoeffektivnost-i-toplivno-energeticheskij-balans.html; sanoat_ru_2021.pdf;
gov_uz_oz_minenergy_news_view_127308_wayback20261010093741.html;
gov_uz_oz_minenergy_news_view_39442_wayback20251224190232.html;
gov_uz_ru_minenergy_news_view_39442_wayback20260304123436.html;
gov_uz_{uz,ru,en}_minenergy_news_view_116764_wayback*.html;
t_me_minenergy_uz_{7258,8181,8254,10347,12322,12374,14437,17159,18501,18768,18770,18777,18779,18841,18892,19113,19146,19337,19391,20489,20542,21203}_embed.html;
t_me_uzgidrouz_{12175,16493}_embed.html; comtrade_preview_UZB_{2024,2025}_{M,X}.json;
UNdata_EDATA_EL_UZB_trID<code>_<name>.html for codes 01, 015C, 015CE, 015CC, 016C, 016CE, 016CC, 015HY, 016HY,
015S, 016S, 015W, 016W, 015O, 016O, 015PH, 019, 03, 04, 101, GA (section 13);
tariff files: lex_uz_docs_6884060*.html, lex_uz_docs_7458466.html, lex_uz_docs_6954979_ondate_*.html,
lex_uz_docs_4674902.html, gov_uz_minenergy_news_view_15899.html,
afisha_uz_ru_gorod_2025-04-09_electric-power.html, Annual-report-2025.pdf, EXR_Uzbekistan_STA.xml.

## 13. UN Statistics Division Energy Statistics Database (follow-up, 2026-12-20)

UNdata record views, commodity "Total Electricity" (cmID EL), Uzbekistan (crID 860). Page title "UNdata |
record view | Total Electricity", URL pattern
https://data.un.org/Data.aspx?d=EDATA&f=cmID%3aEL%3bcrID%3a860%3btrID%3a<code>, accessed 2026-12-20. Saved as
into `UZB_unsd.csv` (year, item, gwh, footnote, source). Latest year 2024. Footnote 1 = "Estimate".

Codes with data: 01 gross production, 015C combustible fuels main activity (015CE electricity plants, 015CC
CHP plants), 016C combustible fuels autoproducer (016CC), 015HY hydro, 015S solar, 015W wind, 015O other
sources (2019-2024 only), 019 net production, 03 imports, 04 exports, 101 losses, GA gross demand. Codes with
no record for Uzbekistan: 016HY, 016S, 016W, 016O, 015PH.

Estimates (footnote 1): 016C and 016CC in every year 2015-2024; 015CE and 015CC 2015-2018; 019 and GA 2015-2017
and 2023-2024; 101 2015-2017. Not estimated: 01, 015C, 015HY, 015S, 015W, 015O, 03, 04.

GWh. "Main sum" = 015C + 015HY + 015S + 015W + 015O. * = estimate.

| Year | UNSD gross (01) | SIAT total | diff | UNSD main sum | diff | UNSD autoprod. (016C) | UNSD hydro | UNSD comb. fuels main | UNSD other (015O) | Solar UNSD / SIAT | Wind UNSD / SIAT | UNSD imp. - exp. | SIAT net imp. | UNSD imports | UNSD exports |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2015 | 57,712 | 57,658.1 | +0.09% | 57,414 | -0.42% | 298* | 6,825 | 50,589 | | 0 / 0.003 | none / 0 | -1,290 | -1,289.5 | 5,520 | 6,810 |
| 2016 | 58,917 | 59,100.5 | -0.31% | 58,633 | -0.79% | 284* | 6,860 | 51,773 | | 0 / 0.3 | none / 0 | -1,496 | -1,495.3 | 5,278 | 6,774 |
| 2017 | 60,540 | 60,820.1 | -0.46% | 60,324 | -0.82% | 217* | 7,930 | 52,393 | | 1 / 0.7 | none / 0 | -640 | -639.3 | 6,945 | 7,585 |
| 2018 | 62,733 | 62,896.6 | -0.26% | 62,407 | -0.78% | 325* | 5,897 | 56,510 | | 0 / 0.2 | none / 0 | -394 | -393.8 | 2,233 | 2,627 |
| 2019 | 63,672 | 63,531.6 | +0.22% | 63,548 | +0.03% | 125* | 6,462 | 56,544 | 510 | 16 / 0.1 | 16 / 15.5 | 1,312 | 1,312.4 | 3,379 | 2,067 |
| 2020 | 67,778 | 66,500.7 | +1.92% | 66,516 | +0.02% | 1,262* | 4,999 | 61,008 | 493 | 0 / 0.03 | 16 / 0 | 2,520 | 2,520.4 | 5,207 | 2,687 |
| 2021 | 73,230 | 71,364.6 | +2.61% | 71,364 | 0.00% | 1,866* | 4,972 | 65,911 | 431 | 49 / 49.0 | 1 / 1.2 | 3,588 | 3,587.1 | 6,232 | 2,644 |
| 2022 | 76,863 | 74,269.3 | +3.49% | 74,270 | 0.00% | 2,594* | 6,484 | 66,325 | 1,025 | 436 / 435.8 | 0 / 0 | 2,274 | 2,274.0 | 4,977 | 2,703 |
| 2023 | 82,253 | 78,005.4 | +5.45% | 78,005 | 0.00% | 4,247* | 6,874 | 68,733 | 1,769 | 622 / 622.4 | 7 / 7.2 | 2,750 | 2,750.3 | 4,428 | 1,678 |
| 2024 | 84,165 | 82,739.7 | +1.72% | 82,741 | 0.00% | 1,425* | 8,200 | 68,205 | 1,581 | 3,965 / 3,965.2 | 790 / 789.6 | 1,446 | 1,445.7 | 4,034 | 2,588 |

Checks asked for:
- (a) Gross production: UNSD 01 is within 0.5% of SIAT for 2015-2019 but 1.7% to 5.5% above it in 2020-2024. The
  gap equals the estimated autoproducer layer (016C): UNSD main sum reproduces SIAT to within 16 GWh in
  2019-2024. In 2015-2018 the main sum is 0.42% to 0.82% below SIAT (244 to 496 GWh) and adding the estimated
  autoproducer brings it within 0.5%. So SIAT counts autoproducers inside its total; UNSD adds an estimated
  autoproducer amount on top from 2019.
- (b) Solar and wind: identical to SIAT after rounding, except solar 2019 (UNSD 16, SIAT 0.1) and wind 2020
  (UNSD 16, the 2019 value repeated, SIAT 0). Use SIAT.
- (c) Hydro 2020: UNSD 4,999 against 4,999.7 derived from the stat.uz 2020 balance. Agrees. UNSD 2024 hydro
  (8,200) also matches Uzbekhydroenergo's reported 8.2 bn kWh for 2024.
- (d) Net imports: UNSD imports minus exports equals SIAT 0028 minus 0004 to within 1 GWh in every year 2015-2024.
- (e) 2020 gross trade: UNSD 5,207 / 2,687 against the stat.uz 2020 balance 5,206.8 / 2,686.5. Agrees.
- Carry-forward: no year repeats the previous year for every item. Single repeats: wind 2020 = 2019 (16)
  and losses 2023 = 2022 (3,380).

Verdict:
- Hydro: UNSD 015HY gives a full 2015-2024 hydro series, not flagged as estimated, consistent with every official
  check point (2020 balance, 2024 Uzbekhydroenergo). With 2025 from the Ministry (6,500) this completes the hydro
  series. Ember's hydro equals UNSD for 2015-2022 (6,820 to 6,480) but not 2023 (Ember 6,600, UNSD 6,874).
- Thermal: thermal = SIAT total - UNSD hydro - SIAT solar - SIAT wind is consistent with SIAT by construction.
  For 2019-2024 it equals UNSD 015C + 015O to within 16 GWh. For 2015-2018 it is 244 to 496 GWh (0.5% to 0.9%)
  above UNSD 015C, the autoproducer part that UNSD estimates separately. UNSD gives no gas/coal/oil split in
  the electricity table, and "other sources" (015O, 431 to 1,769 GWh in 2019-2024) is not identified.
- Do not use UNSD 01 as the total: it carries an estimated autoproducer layer (up to +5.5% in 2023).
- Gross trade: UNSD 03 and 04 are consistent with SIAT net imports in every year and with the 2020 balance, with
  no estimate flags, so they can fill 2015-2024 (2025 from the stat.uz pilot balance: imports 4,130.0,
  exports 3,874.4). Caveat: 2015-2017 gross flows (imports 5.3 to 6.9 TWh, exports 6.8 to
  7.6 TWh) are much larger than Comtrade (2017: 1.1 / 1.8 TWh) and the Afghan mirror. They probably include
  transit or parallel flows through the Central Asian ring. The net balance is right but the gross values for
  those years should carry a note.

## Exchange rate and taxes (tariff)


Access date for all sources: 2026-12-20.

## 2025 average exchange rate

- Value: 12,575 UZS per USD (average for 2025).
- Source: Central Bank of the Republic of Uzbekistan, "Annual report 2025", section III "Foreign exchange market and international reserves", report page 20 (PDF page 21): "While the average exchange rate in 2025 was UZS 12,575, the maximum value recorded during the year was UZS 13,004 ... and the minimum value was UZS 11,881".
- URL: https://cbu.uz/upload/medialibrary/b0d/4h8ufsm1pbs5e7dl336ygil61lalyws1/Annual-report-2025.pdf (saved as data-source/raw/UZB/Annual-report-2025.pdf).
- How computed: published by the CBU itself as a rounded integer. The report does not state the method. Not computed by us.
- Cross-check only (not used): CBU e-GDDS exchange rate file https://cbu.uz/sdmx/EXR_Uzbekistan_STA.xml (saved as EXR_Uzbekistan_STA.xml), series ENDA_XDC_USD_RATE (monthly period average, UZS per USD), 2025:

| Month | UZS per USD |
|---|---|
| Jan | 12,954.68 |
| Feb | 12,957.86 |
| Mar | 12,920.74 |
| Apr | 12,944.90 |
| May | 12,905.04 |
| Jun | 12,675.17 |
| Jul | 12,639.00 |
| Aug | 12,529.15 |
| Sep | 12,337.60 |
| Oct | 12,098.94 |
| Nov | 11,971.37 |
| Dec | 12,018.30 |

Simple mean of the 12 monthly averages: 12,579.39. Mean weighted by calendar days: 12,577.35. Both are within 0.04% of the CBU figure of 12,575.

## VAT

- Rate in 2025: 12%. Tax Code of the Republic of Uzbekistan (30.12.2019), article 258 "Tax rates", part 1: "Агар ушбу Кодекснинг 36-бобида бошқача қоида белгиланмаган бўлса, солиқ ставкаси 12 фоиз миқдорида белгиланади" (12% unless chapter 36 provides otherwise; part 2 sets 0% for the zero-rated cases of chapter 36). Wording per Law ZRU-812 of 30.12.2022, in force from 1 January 2023, unchanged through 2025 and still current on 2026-12-20.
- URL: https://lex.uz/docs/4674902#4682449 (saved as lex_uz_docs_4674902.html).
- Electricity is not VAT exempt. The tariff schedule (CoM Resolution No. 204 of 16.04.2024, Annex 1) states in its header "Ўлчов бирлиги учун нархлар (ҚҚС ҳисобга олинган ҳолда, сўм)", i.e. prices per unit including VAT, in UZS. This covers both the household and the legal entity rates. The Ministry of Energy statement of 9 July 2024 (https://gov.uz/uz/minenergy/news/view/15899) also quotes the base norm rate as "450 сўм (ҚҚС билан)".

## Conversion to US cents/kWh

The FX figure is official (CBU), so the conversion is shown.

Formula: US cents/kWh = tariff in UZS/kWh / 12,575 x 100. Excluding VAT: tariff / 1.12 / 12,575 x 100.

The same 2025 annual average rate is applied to both sub-periods of 2025. Values marked "computed" are derived from the official base tariff and the time-of-day coefficients in point 78 of the Rules (CoM Resolution No. 319).

| Customer | Band | Period | UZS/kWh incl. VAT | US cents/kWh incl. VAT | US cents/kWh excl. VAT |
|---|---|---|---|---|---|
| Household, other | 0-200 kWh/month (base norm) | Jan-Apr 2025 | 450 | 3.58 | 3.20 |
| Household, other | 201-1000 kWh/month | Jan-Apr 2025 | 900 | 7.16 | 6.39 |
| Household, other | 1001-5000 kWh/month | Jan-Apr 2025 | 1,350 | 10.74 | 9.59 |
| Household, other | 5001-10000 kWh/month | Jan-Apr 2025 | 1,575 | 12.52 | 11.18 |
| Household, other | 10001 kWh/month and above | Jan-Apr 2025 | 1,800 | 14.31 | 12.78 |
| Household, other | 0-200 kWh/month (base norm) | May-Dec 2025 | 600 | 4.77 | 4.26 |
| Household, other | 201-500 kWh/month | May-Dec 2025 | 800 | 6.36 | 5.68 |
| Household, other | 501-1000 kWh/month | May-Dec 2025 | 1,000 | 7.95 | 7.10 |
| Household, other | 1001-5000 kWh/month | May-Dec 2025 | 1,500 | 11.93 | 10.65 |
| Household, other | 5001-10000 kWh/month | May-Dec 2025 | 1,750 | 13.92 | 12.43 |
| Household, other | 10001 kWh/month and above | May-Dec 2025 | 2,000 | 15.90 | 14.20 |
| Household, electric cooking stoves (multi-apartment, dormitory) | 0-200 kWh/month | Jan-Apr 2025 | 225 | 1.79 | 1.60 |
| Household, electric cooking stoves | 201-1000 kWh/month | Jan-Apr 2025 | 450 | 3.58 | 3.20 |
| Household, electric cooking stoves | 1001-5000 kWh/month | Jan-Apr 2025 | 675 | 5.37 | 4.79 |
| Household, electric cooking stoves | 5001-10000 kWh/month | Jan-Apr 2025 | 787.5 | 6.26 | 5.59 |
| Household, electric cooking stoves | 10001 kWh/month and above | Jan-Apr 2025 | 900 | 7.16 | 6.39 |
| Household, electric cooking stoves | 0-200 kWh/month | May-Dec 2025 | 300 | 2.39 | 2.13 |
| Household, electric cooking stoves | 201-500 kWh/month | May-Dec 2025 | 400 | 3.18 | 2.84 |
| Household, electric cooking stoves | 501-1000 kWh/month | May-Dec 2025 | 500 | 3.98 | 3.55 |
| Household, electric cooking stoves | 1001-5000 kWh/month | May-Dec 2025 | 750 | 5.96 | 5.33 |
| Household, electric cooking stoves | 5001-10000 kWh/month | May-Dec 2025 | 875 | 6.96 | 6.21 |
| Household, electric cooking stoves | 10001 kWh/month and above | May-Dec 2025 | 1,000 | 7.95 | 7.10 |
| Legal entity: Almalyk MMC, Navoi MMC, UMK, budget organisations, budget-funded pumping | flat | all 2025 | 1,000 | 7.95 | 7.10 |
| Legal entity, groups I and II, all other | flat | Jan-Apr 2025 | 900 | 7.16 | 6.39 |
| Legal entity, groups I and II, all other | flat | May-Dec 2025 | 1,000 | 7.95 | 7.10 |
| Tariff group IV | flat | Jan-Apr 2025 | 900 | 7.16 | 6.39 |
| Tariff group IV | flat | May-Dec 2025 | 1,000 | 7.95 | 7.10 |
| Group I time-of-day, base 900 (computed) | peak 06-09, 17-22 (x 1.5) | Jan-Apr 2025 | 1,350 | 10.74 | 9.59 |
| Group I time-of-day, base 900 (computed) | half-peak 09-17 (base) | Jan-Apr 2025 | 900 | 7.16 | 6.39 |
| Group I time-of-day, base 900 (computed) | night 22-06 (/ 1.5) | Jan-Apr 2025 | 600 | 4.77 | 4.26 |
| Group I time-of-day, base 1000 (computed) | peak 06-09, 17-22 (x 1.5) | Jan-Apr 2025 (combines) and May-Dec 2025 (all group I) | 1,500 | 11.93 | 10.65 |
| Group I time-of-day, base 1000 (computed) | half-peak 09-17 (base) | same | 1,000 | 7.95 | 7.10 |
| Group I time-of-day, base 1000 (computed) | night 22-06 (/ 1.5) | same | 666.67 | 5.30 | 4.73 |

Example check: 600 / 12,575 x 100 = 4.77 US cents/kWh incl. VAT; 600 / 1.12 / 12,575 x 100 = 4.26 US cents/kWh excl. VAT.
