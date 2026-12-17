# Hourly load, 2025

Every hour of 2025 for 38 countries, in `public/data/load/<ISO3>.json` (24 values a day,
MW, local clock hours). The Load tab builds its day views from these files and offers
them as CSV. The average weekday is also stored as `load_profile` in
`public/data/supply/<ISO3>.json`.

Built 17 December 2026.

## Sources

| Countries | Source | Series | Licence | Script |
|---|---|---|---|---|
| 34 European countries | [ENTSO-E Transparency Platform](https://transparency.entsoe.eu) | Actual total load (A65), country area | ENTSO-E terms, reuse with attribution | `entsoe_load_profile.py` |
| United Kingdom (Great Britain) | [NESO Data Portal](https://www.neso.energy/data-portal/historic-demand-data) | Historic demand data, half-hourly | NESO Open Data Licence | `neso_load_profile.py` |
| United States (Lower 48) | [EIA Hourly Electric Grid Monitor](https://www.eia.gov/electricity/gridmonitor/) | EIA-930, respondent US48, demand | US government, public domain | `eia_load_profile.py` |
| Türkiye | EPİAŞ Transparency Platform | Real-time consumption | See [TUR.md](TUR.md) | `epias_load_profile.py` |
| India | Grid-India daily reports | All-India demand met | See [IND.md](IND.md) | `gridindia_load_profile.py` |

ENTSO-E is queried by country area, not bidding zone, so Germany, Denmark, Italy, Norway
and Sweden are national totals.

## Method

- Quarter-hourly and half-hourly data are averaged to clock hours, local time.
- Spring clock change: the missing hour is empty. Autumn: the repeated hour is averaged.
- A year is used only with at least 90% of its hours. Below 98% the note gives the share.
- EIA-930 timestamps are hour ending, UTC ([EIA](https://www.eia.gov/electricity/930-content/about.html):
  "Hourly data are published using the hour ending time reporting convention"). Each value
  is moved one hour back and converted to US Eastern time.
- NESO: demand = ND + embedded wind + embedded solar. ND alone drops at midday because
  solar on the distribution grid serves consumption it does not see. Settlement periods
  run from local midnight (46 on the spring clock change day, 50 in autumn).

## Cleaning

Zero or negative hours are dropped. So are isolated one-hour spikes, below half or above
twice the neighbouring hours (dips first, then peaks against what is left). Multi-hour
events are kept.

| Country | Hours dropped | Detail |
|---|---|---|
| Bulgaria | 2 | 26 Oct 03:00 (749 MW) and 05:00 (941 MW), autumn clock change |
| Cyprus | 4 | 21 Oct 09:00 (165), 6 Nov 02:00 (132), 21 Dec 18:00 (126), 28 Dec 14:00 (93) |
| Moldova | 13 | Single hours at 0 MW, February to December |

Kept on purpose: Portugal, 28 April 2025, 12:00 to 20:00 (90 to 1,167 MW), the Iberian
blackout. Moldova, 20, 27 and 28 April (134 to 171 MW at midday), Easter and Memorial
Easter holidays.

## Checks

Energy of the reported hours, scaled to a full year, against Ember 2025 demand (generation
plus net imports). Load reported to ENTSO-E usually excludes pumping, power plants' own use
and part of on-site generation, so ratios below 1 are expected. The files give the shape
and the level the operator reports, not the annual demand shown in the explorer.

| ISO3 | Source | Hours reported | TWh (reported hours) | Ember demand TWh | Ratio, scaled to full year | Max hour MW | Max hour (local) |
|---|---|---|---|---|---|---|---|
| ALB | ENTSO-E | 95.1% | 7.4 | n/a | n/a | 1,910 | 2025-12-31 18h |
| AUT | ENTSO-E | 100.0% | 59.2 | 77.4 | 0.77 | 10,402 | 2025-01-14 08h |
| BEL | ENTSO-E | 100.0% | 80.2 | 80.3 | 1.00 | 13,031 | 2025-02-17 10h |
| BGR | ENTSO-E | 100.0% | 37.9 | 36.7 | 1.03 | 7,337 | 2025-02-20 19h |
| BIH | ENTSO-E | 100.0% | 10.4 | 12.2 | 0.85 | 2,209 | 2025-12-31 17h |
| CHE | ENTSO-E | 100.0% | 62.1 | 65.1 | 0.95 | 10,330 | 2025-01-14 11h |
| CYP | ENTSO-E | 92.2% | 5.1 | 5.9 | 0.94 | 1,244 | 2025-07-28 16h |
| CZE | ENTSO-E | 100.0% | 62.6 | 68.1 | 0.92 | 10,794 | 2025-02-19 09h |
| DEU | ENTSO-E | 100.0% | 465.8 | 520.0 | 0.90 | 75,635 | 2025-11-27 17h |
| DNK | ENTSO-E | 99.9% | 38.4 | 41.9 | 0.92 | 6,252 | 2025-01-13 17h |
| ESP | ENTSO-E | 99.6% | 237.7 | 275.2 | 0.87 | 39,696 | 2025-01-15 20h |
| EST | ENTSO-E | 99.9% | 7.9 | 8.9 | 0.89 | 1,438 | 2025-02-19 10h |
| FIN | ENTSO-E | 100.0% | 84.5 | 87.9 | 0.96 | 13,560 | 2025-12-31 12h |
| FRA | ENTSO-E | 100.0% | 434.5 | 476.8 | 0.91 | 86,646 | 2025-01-14 08h |
| GBR | NESO | 100.0% | 264.9 | 321.4 | 0.82 | 48,117 | 2025-01-09 17h |
| GEO | ENTSO-E | 98.2% | 14.7 | 14.9 | 1.01 | 2,508 | 2025-07-30 14h |
| GRC | ENTSO-E | 100.0% | 50.2 | 55.4 | 0.91 | 10,370 | 2025-07-25 14h |
| HRV | ENTSO-E | 100.0% | 18.2 | 20.0 | 0.91 | 3,150 | 2025-07-03 19h |
| HUN | ENTSO-E | 100.0% | 43.2 | 49.2 | 0.88 | 7,395 | 2025-01-20 11h |
| IND | Grid-India | 99.1% | 1,688.9 | 2,082.8 | 0.82 | 241,314 | 2025-06-10 15h |
| IRL | ENTSO-E | 99.7% | 34.4 | 37.1 | 0.93 | 5,947 | 2025-01-08 17h |
| ITA | ENTSO-E | 100.0% | 277.1 | 311.8 | 0.89 | 49,618 | 2025-07-03 16h |
| LTU | ENTSO-E | 100.0% | 11.8 | 12.5 | 0.94 | 2,141 | 2025-02-10 10h |
| LUX | ENTSO-E | 100.0% | 4.8 | 6.5 | 0.75 | 813 | 2025-02-04 11h |
| LVA | ENTSO-E | 100.0% | 7.2 | 7.7 | 0.93 | 1,208 | 2025-11-28 09h |
| MDA | ENTSO-E | 98.3% | 5.2 | 5.5 | 0.96 | 1,110 | 2025-11-19 16h |
| MNE | ENTSO-E | 100.0% | 3.1 | 3.5 | 0.88 | 702 | 2025-08-11 20h |
| NLD | ENTSO-E | 100.0% | 116.9 | 121.0 | 0.97 | 19,556 | 2025-11-19 17h |
| NOR | ENTSO-E | 100.0% | 136.7 | 137.8 | 0.99 | 23,414 | 2025-01-06 16h |
| POL | ENTSO-E | 100.0% | 158.4 | 173.6 | 0.91 | 26,049 | 2025-11-24 12h |
| PRT | ENTSO-E | 100.0% | 53.0 | 60.4 | 0.88 | 9,358 | 2025-12-03 19h |
| ROU | ENTSO-E | 100.0% | 53.6 | 53.6 | 1.00 | 8,882 | 2025-02-19 19h |
| SRB | ENTSO-E | 100.0% | 34.3 | 38.0 | 0.90 | 5,766 | 2025-01-17 17h |
| SVK | ENTSO-E | 100.0% | 25.8 | 26.7 | 0.97 | 4,157 | 2025-01-21 09h |
| SVN | ENTSO-E | 99.7% | 12.5 | 14.4 | 0.87 | 2,249 | 2025-02-20 07h |
| SWE | ENTSO-E | 100.0% | 129.5 | 136.7 | 0.95 | 23,187 | 2025-01-13 09h |
| TUR | EPİAŞ | 100.0% | 352.5 | 364.8 | 0.97 | 59,504 | 2025-07-28 14h |
| USA | EIA | 100.0% | 4,297.3 | 4,535.8 | 0.95 | 761,177 | 2025-07-29 17h |

Lowest ratios: Austria 0.77 and Luxembourg 0.75. Likely causes, not checked with the
operators: pumped storage, which ENTSO-E load leaves out and which is large in Austria,
and Luxembourg's industrial grid, which is not part of the Creos network. Great Britain
is 0.82: no Northern Ireland, no on-site industrial generation. The United States is
0.95: Alaska and Hawaii are not in US48.

Midday dip. In June and July 2025, on weekdays, Hungary, Moldova, Romania and Slovenia
show mean load at 12:00-15:00 under 85% of the 19:00-22:00 mean. That points to rooftop
solar left out of the load they report. Their note says so ("Part of rooftop solar is
probably not counted."). Elsewhere the ratio is 0.86 or more.

No other quality problems found in the ENTSO-E series: no day departs from its 15-day
median by more than 35% (apart from the blackout), and the three highest hours of each
country sit among neighbours of the same level.

US48 against EIA's own analysis ([Today in Energy, 5 August 2025](https://www.eia.gov/todayinenergy/detail.php?id=65864)):
EIA gives 758,053 MW on 28 July "between 6:00 p.m. and 7:00 p.m."; the file has 758,036 MW
in the hour from 18:00 Eastern, which confirms the hour-ending shift. For 29 July EIA gave
759,180 MW; the file, built from the data served in December 2026, has 759,098 MW from
18:00 and its highest hour, 761,177 MW, from 17:00.

## Not covered

| Country | Why |
|---|---|
| North Macedonia | The series on ENTSO-E is load net of distributed solar: near 0 MW at midday from April to September, whole days at 0 (23 April, 18 May), 0.60 of Ember demand. Not a demand profile. |
| Ukraine | No load on ENTSO-E for 2025 (publication suspended since 2022). |
| Iceland | No load on ENTSO-E. |
| United Kingdom, ENTSO-E | Not reported since 2021. The `UK` area returns 4.4 TWh, 65% of hours, which looks like Northern Ireland only; NESO is used instead. |

## Rebuild

```
python tools/pipelines/entsoe_load_profile.py --year 2025
python tools/pipelines/neso_load_profile.py --year 2025
python tools/pipelines/eia_load_profile.py --year 2025
```

Caches: `data-source/raw/ENTSOE/load_<area>_<year>.csv`, `data-source/raw/NESO/`,
`data-source/raw/EIA/` (not committed). ENTSO-E needs the token and EIA the key in
`config/api_tokens.ini`; NESO needs none.
