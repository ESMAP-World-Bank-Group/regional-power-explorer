# Mozambique: official electricity statistics 2015-2025

**Decisions in the explorer (22 December 2026), where they differ from the text below:**

- Generation: the balance series, 2018-2024. Capacity: MIREME 2018-2024. Trade: INE's table, 2020-2024; its 2020 market import is taken as 125 MWh (MIREME's 2nd edition).
- Peak: 2015-2022; the two 2023 values and the 2024 estimate are not used. Partner-years INE prints as "-" (nil) are zero.
- Tariff: domestic band 0-300 kWh with VAT (USD 0.1037); medium voltage without VAT (USD 0.0712).


Lot 6 (SAPP) review. All sources accessed 2026-12-22. Saved copies are under `data-source/raw/MOZ/` in the repo. Most sources are in Portuguese; labels are quoted as printed.

## 1. Summary

| Block | Coverage | Source | Status |
|---|---|---|---|
| Generation by fuel, national | calendar 2018-2024 | MIREME "Relatório Estatístico de Energia", balance tables (editions 3 to 5) | Complete for 2018-2024. Bagasse not available for 2023-2024. No national series found for 2015-2017 or 2025 |
| Generation, second official series | calendar 2020-2024 | INE "Anuário Estatístico 2024" (source MIREME, DNE series) | Cross-check only. Differs from the balance series by up to 1% |
| Generation, Cahora Bassa only | calendar 2012-2024 | HCB "Relatório e Contas" 2018 and 2024 | Complete. HCB is 80-82% of national generation (2018-2024) |
| Capacity | 2018-2024 | MIREME statistical reports | Complete. By fuel only for 2022-2024; reference date not stated |
| Balance | calendar 2018-2024 | MIREME balance tables | Complete. 2023 does not close; 2024 exports have three different values |
| Trade by partner | calendar 2020-2024 | INE "Anuário Estatístico 2024" (source MIREME); MIREME reports for 2020, 2021, 2023, 2024 | Complete, both directions. 2015-2019: HCB deliveries and EDM imports only |
| Peak | calendar 2015-2023 | EDM "Plano de Actividades e Orçamento" 2022, 2023, 2025 (chart labels) | EDM integrated peak, excluding Mozal. 2023 has two values; 2024 is an estimate |
| Tariffs 2025 | full year | MIREME 2023-2024 report, tariff page (EDM tariffs in force since 1 March 2019) | Complete. VAT included. No change in 2025 found |
| FX and taxes | 2025 | Banco de Moçambique annual averages; VAT Code | See `MOZ_fx_tax.md`: 63.91 MZN/USD, VAT 16% |

**Main findings.**

- **Ember follows the official balance closely for hydro, but its solar is 4 to 7 times too high.** Ember's hydro equals MIREME's to within 1% in every year 2018-2024 (2018 and 2020-2022 to within 5 GWh). Ember's solar is 424 GWh in 2024; MIREME gives 61.1 GWh (balance) or 101 GWh (INE). Ember's 2019 gas (3,780 GWh) is 19% above MIREME's 3,166.
- **Ember's totals are 1-4% above the official ones**, mainly because of solar and, in 2019, gas.
- **Trade is large in both directions, and Comtrade misses most of it.** Mozambique exports 9.7-11.6 TWh a year (mostly Cahora Bassa power sold to Eskom) and imports 7.6-8.4 TWh (almost all from South Africa, which is the supply of the Mozal smelter). Comtrade has exports for 2023 only and imports for 2017, 2021 and 2022 only.
- **No double counting of HCB and Mozal in the official balance.** Exports to South Africa equal HCB's sales to Eskom. Imports from South Africa (7.6-8.4 TWh a year) are far above EDM's own imports (72-147 GWh), so they are mostly Mozal's supply from Eskom over the MOTRACO lines. The source does not name Mozal (see section 2).
- **Peak demand.** EDM's integrated peak rose from 863 MW (2015) to 1,044 MW (2022) and 1,093 MW (2023, chart label). The Mozal smelter, supplied directly by Eskom, is not in it.
- **Tariffs.** A household using 300 kWh a month paid 6.63 MZN/kWh including VAT all through 2025 (0.104 USD/kWh). The explorer shows 0.065 USD/kWh.

## 2. Definitions and scope

**Generation (MIREME balance series).** "Balanço de Electricidade" in the "Relatório Estatístico de Energia" of the Ministério dos Recursos Minerais e Energia (MIREME), Direcção de Planificação e Cooperação. Row "PRODUÇÃO / Production" covers all plants in the country: HCB (Cahora Bassa, "2,075 MW de capacidade instalada", EDM PAO 2025, PDF p.12), EDM's own hydro and thermal plants, IPPs (gas at Ressano Garcia and Kuvaninga, the Nacala power ship, solar at Mocuba, Metoro and others) and sugar mills burning bagasse. The table subtracts own use ("USO PRÓPRIO") in a separate row, so production is gross. Rows by fuel: "Hídrica / Hydro", "Gás natural / Natural Gas", "Gasóleo / Diesel", "Bagaço / Bagasse", "Solar / Solar".

- "Gasóleo / Diesel" covers liquid-fuel plants. The capacity table lists diesel (95 MW) and HFO (126 MW) separately, but the balance has one row. I put it under Oil & Other Fossil.
- "Bagaço / Bagasse" is sugar-mill generation. Its own-use row is about as large as production (for example 96.2 GWh used against 77.7 GWh produced in 2021), so it is mostly captive. It is printed "…" (not available) for 2023 and 2024, and those totals exclude it.
- Rooftop solar and off-grid solar home systems are not listed. The 2024 report has a row "OPERADORES PRIVADOS (Stand Alone)" in its monthly annex only.

**Generation (DNE series).** The 2nd edition of the MIREME report (2020-2021, tables sourced "Fonte: DNE") and the INE yearbook 2024 (source MIREME) give a second series: hydro, thermal (gas, diesel/HFO) and solar, no bagasse. It differs from the balance series by 0.6-1.0% (see section 4.2). I use the balance series as the main one because it is a full balance and is repeated unchanged across three editions.

**HCB.** Hidroeléctrica de Cahora Bassa reports its "Produção Total" (gross, at the plant), own use, transmission losses (HVDC to Apollo in South Africa and HVAC lines) and "Energia Entregue" (delivered at the delivery points) by client: ESKOM, ZESA, EDM and "STEM / SAPP / BCP". It also reports "Venda de Energia" (invoiced sales), which differ from deliveries.

**Imports and exports.**

- *Exports to South Africa* are HCB's sales to Eskom. In the INE table they equal HCB's invoiced sales to Eskom to the GWh (9,079 in 2023, 8,403 in 2024). In the MIREME report tables they are within 1% of them.
- *Exports to Zimbabwe* (696-878 GWh) are larger than HCB's deliveries to ZESA (490-667 GWh): EDM also exports. EDM's own exports ("Mercado Externo (Exportação)") were 1,730 GWh in 2022 and 1,891 GWh in 2023 (EDM PAO 2025, Tabela 2).
- *Exports to Botswana and Lesotho*: Mozambique has no border with either. These are contract partners, with power wheeled through South Africa (and possibly Zimbabwe). The source does not say which routes. *Zambia* (235 GWh in 2023, 1,075 GWh in 2024) and *DR Congo* (293 GWh in 2024, INE only) may also be wheeled. "SAPP" rows are sales on the SAPP markets (DAM, STEM, BCP), with no counterparty named.
- *Imports from South Africa* are 7.6-8.4 TWh a year. EDM's own imports were 84-147 GWh a year in 2015-2019, of which 72-139 GWh from South Africa (INE 2019, Q 3.6.2), and 72 GWh from Eskom in 2024 (EDM PAO 2025, Tabela 5, estimate). So more than 98% of the imports are not EDM's. The Mozal aluminium smelter near Maputo is supplied by Eskom over the MOTRACO lines and is the only consumer of that size. The MIREME report does not name Mozal. It says non-ferrous metals use 67% of final consumption in 2024 (Gráfico 3.10), about 8.9 TWh. This attribution is my inference.
- *HCB power for southern Mozambique* travels on the HVDC line to Apollo (South Africa) and back to Maputo on Eskom and MOTRACO lines. EDM pays a transit fee for it ("*MOTRACO: Custo de trânsito de energia da Eskom/HCB para EDM", EDM PAO 2025, Tabela 6, PDF p.23). The MIREME totals are consistent with this flow not being counted as export and re-import, but the report does not say so.
- *Border villages* ("Vilas Fronteiriças"): small imports for Mozambican border towns fed from Malawi (Calomue, Biribiri, Lizulu, Tsangano), Zambia (Zumbo) and Eswatini (Goba), 2-5 GWh a year.

**Consumption and losses.** "CONSUMO FINAL / Final Consumption" by sector (industry, residential, commerce and public services, agriculture), and "PERDAS TOTAIS / Losses" (transport and distribution). The explorer's demand (generation + imports - exports) is not printed; I give it computed.

**Capacity.** "Capacidade Instalada de Geração" by source. The reference date is not stated. It includes HCB (2,075 MW), bagasse plants (75 MW) and, from 2022, solar plants. It does not include the 450 MW Temane plant (CTT), commissioned in 2025.

**Peak.** EDM's "Ponta Integrada": the integrated maximum demand of the EDM systems (south "DTSU", centre "DTCE", north "DTNO"). The definition (gross or net, sent out or generated, load shedding) is not stated. It excludes Mozal and HCB's exports, which do not pass through EDM.

**Calendar years.** All MIREME, INE, HCB and EDM figures are by calendar year.

## 3. Sources

### 3.1 MIREME, "Relatório Estatístico de Energia" (Direcção de Planificação e Cooperação)

| Edition | URL | Saved as (`MIREME/`) | Used |
|---|---|---|---|
| 5ª Edição 2025, data 2023-2024 | https://mireme.gov.mz/wp-content/uploads/2026/02/Relatorio-Estatistico-de-Energia_2024-1.pdf | `Relatorio-Estatistico-de-Energia_2024-1.pdf` | Tariff page PDF p.12; Quadro 3.1.1 capacity PDF p.29; Gráfico 3.1.2 capacity 2020-2024 PDF p.30; Quadro 3.2.1 balance 2023-2024 PDF p.31; Quadro 3.2.2 balance 2020-2024 PDF p.34; Gráfico 3.10 PDF p.42; Quadro 3.4.1 imports 2024 PDF p.37; Quadro 3.5.1 exports 2024 PDF p.39. No printed page numbers |
| 4ª Edição 2024, data 2022-2023 | https://mireme.gov.mz/wp-content/uploads/2025/06/Relatorio-Estatistico-de-Energia-2022-2023-DPC-1.pdf | `Relatorio-Estatistico-de-Energia-2022-2023-DPC-1.pdf` | Quadro 3.1.1 PDF p.31 (printed 17); Gráfico 3.1.2 PDF p.32 (18); Quadro 3.2.2 balance 2019-2023 PDF p.36 (22); Quadro 3.4.1 imports 2023 PDF p.39 (25); Quadro 3.5.1 exports 2023 PDF p.41 (27) |
| 3ª Edição 2022, data 2021-2022 | Internet Archive: https://web.archive.org/web/20240523053737/https://mireme.gov.mz/wp-content/uploads/2024/04/PT_EN_-Relatorio-Estatisticos-de-Energia-2021-2022-1.pdf (the live URL returns 404) | `wayback_PT_EN_-Relatorio-Estatisticos-de-Energia-2021-2022-1.pdf` | Gráfico 3.1 capacity 2018-2022 PDF p.22; Quadro 3.3 balance 2018-2022 PDF p.25 |
| IIª Edição 2022, data 2020-2021, "Fonte: DNE" | Internet Archive: https://web.archive.org/web/20240704153306/https://mireme.gov.mz/wp-content/uploads/2023/03/RELATORIO-ESTATISTICO-ENERGIA_MIREME_APROVADO.pdf | `wayback_RELATORIO-ESTATISTICO-ENERGIA_MIREME_APROVADO.pdf` | Tabela 1.2.1 capacity PDF p.10; Tabela 1.3.1 production PDF p.11; Tabela 1.4.1 exports PDF p.12; Tabela 1.5.1 imports PDF p.13 (printed pages equal PDF pages) |

### 3.2 INE (Instituto Nacional de Estatística)

- "Anuário Estatístico 2024 / Statistical Yearbook 2024": https://ine.gov.mz/documents/20119/366649/ANUARIO%20ESTAT%C3%8DSTICO_%202024.pdf/b138faa5-ff0f-839c-6bd8-0c234c1b7a9b?download=true, saved as `INE/ANUARIO_ESTATISTICO_2024.pdf`. Quadro 3.7.2.1 production by source, PDF p.96 (printed 76); Quadro 3.7.2.3 exports by destination, PDF p.97 (77); Quadro 3.7.2.4 imports by origin, PDF p.98 (78). All in GWh, source line "Ministério dos Recursos Minerais e Energia".
- "Anuário Estatístico 2019": https://www.ine.gov.mz/documents/20119/195504/Anuario%20Estatistico-%202019%20-%20Web%20Cpl.pdf/d7756176-ce2e-9d57-f734-a1a06589ab55?version=1.0&t=1694236105006&download=true, saved as `INE/Anuario_Estatistico_2019_Web_Cpl.pdf`. Q 3.6.1 EDM production by region, PDF p.69 (printed 67); Q 3.6.2 EDM imports by country and Q 3.6.3 EDM supply, PDF p.70 (68). Source EDM.

### 3.3 HCB, "Relatório e Contas / Annual Report"

- 2024 (bilingual): https://hcbadm.mzbusiness.com/wp-content/uploads/2025/08/Relatorio-e-Contas-2024-Bilingue-VF-1.pdf, saved as `HCB/Relatorio-e-Contas-2024-Bilingue-VF-1.pdf`. Tabela 6 "Balanço Energético | Power Balance" (MWh) 2018-2024, PDF p.38 (printed pp.72-73); Tabela 7 "Venda de Energia | Power Sales" 2023-2024, PDF p.39 (printed pp.74-75).
- 2018 (bilingual): https://hcbadm.mzbusiness.com/wp-content/uploads/2023/07/Relatorio-e-Contas-da-HCB-2018-Bilingue.pdf, saved as `HCB/Relatorio-e-Contas-da-HCB-2018-Bilingue.pdf`. "Balanço Energético (MWh) / Power Balance (MWh)" 2012-2018, PDF p.111 (printed p.109). The figures are printed as GWh with three decimals ("13.659,126") under a "MWh" heading; the 2024 report prints the same 2018 values in MWh ("13.659.126").

### 3.4 EDM (Electricidade de Moçambique)

- "Plano de Actividades e Orçamento 2025": https://edm.co.mz/media/7336b2611fb3/Plano_Actividades_Orcamento_2025.pdf, saved as `EDM/Plano_Actividades_Orcamento_2025.pdf`. Text PDF p.15 (no tariff adjustment foreseen); Tabela 2 "Grau de Acuricidade dos Orçamentos" PDF p.16; Gráfico 3 "Evolução da Ponta Integrada e por Sistema" and text PDF p.22; Tabelas 5 and 6 (energy and cost by source) PDF p.23. Printed pages equal PDF pages.
- "Plano de Actividades e Orçamento 2023": https://edm.co.mz/media/a3fe114fbe87/PLANO-DE-ACTIVIDADES-E-ORCAMENTO-2023.pdf, saved as `EDM/PLANO-DE-ACTIVIDADES-E-ORCAMENTO-2023.pdf`. Gráfico 3, PDF p.22.
- "Plano de Actividades e Orçamento 2022": https://edm.co.mz/media/4787ddb28764/Plano-de-Actividades-e-Orcamento-2022.pdf, saved as `EDM/Plano-de-Actividades-e-Orcamento-2022.pdf`. Gráfico 3 (peak 2011-2022), PDF p.22.
- "EDM em Números", Relatórios de Desempenho 2024 and 2025 (web pages): https://edm.co.mz/edm-em-numeros/2024 and /2025, saved as `EDM/edm-em-numeros-2024.html`, `EDM/edm-em-numeros-2025.html`. EDM's supply by source: HCB 5,487 / 5,549 GWh, IPPs 2,446 / 2,477, own gas 710 / 690, own hydro 410 / 316 (2024 / 2025). EDM only; used for context.

### 3.5 Exchange rate and taxes

See `MOZ_fx_tax.md`: Banco de Moçambique (`BdM/`), RSM tax guide 2025 (`TAX/`).

## 4. The series

### 4.1 Generation, MIREME balance series (GWh), `MOZ_generation.csv` basis `calendar`

| Year | Hydro | Gas | Oil (diesel/HFO) | Bagasse | Solar | Total (published) | Edition |
|---|---|---|---|---|---|---|---|
| 2018 | 13,899.5 | 2,760.4 | 254.2 | 105.0 | 12.2 | 17,032.5 | 3rd |
| 2019 | 14,818.4 | 3,166.1 | 139.5 | 106.8 | 30.4 | 18,262.6 | 4th (same in 3rd) |
| 2020 | 15,703.4 | 2,948.2 | 136.6 | 104.5 | 45.6 | 18,939.7 | 5th (same in 3rd, 4th) |
| 2021 | 15,466.3 | 3,004.8 | 167.5 | 77.7 | 69.2 | 18,786.9 | 5th (same in 3rd, 4th) |
| 2022 | 16,173.4 | 2,968.0 | 126.0 | 65.4 | 69.7 | 19,402.6 | 5th (same in 4th) |
| 2023 | 16,350.9 | 3,057.4 | 152.9 | n/a | 66.9 | 19,628.1 | 5th (same in 4th) |
| 2024 | 16,317.1 | 2,918.0 | 158.9 | n/a | 61.1 | 19,455.0 | 5th |

For 2018-2021 the published total exceeds the sum of the fuel rows by 1.2-1.4 GWh. HCB produced 80-82% of the total in 2018-2024.

### 4.2 Generation, second official series (DNE / INE, GWh), basis `calendar (cross-check: DNE series via INE)`

| Year | Hydro | Gas | Diesel | Solar | Total | Balance series total | Difference |
|---|---|---|---|---|---|---|---|
| 2020 | 15,703 | 2,860 | 137 | 70 | 18,771 | 18,940 | -0.9% |
| 2021 | 15,467 | 2,959 | 167 | 69 | 18,663 | 18,787 | -0.7% |
| 2022 | 16,173 | 2,919 | 126 | 73 | 19,292 | 19,403 | -0.6% |
| 2023 | 16,484 | 3,024 | 159 | 85 | 19,753 | 19,628 | +0.6% |
| 2024 | 16,167 | 2,900 | 159 | 101 | 19,327 | 19,455 | -0.7% |

For 2020-2021 the INE values equal the 2nd edition of the MIREME report (18,770,804 and 18,662,829 MWh). The 2nd edition splits the 2020 liquid fuel into "Gasóleo" 239 MWh and "HFO" 136,792 MWh.

### 4.3 Cahora Bassa (HCB) only (GWh), basis `calendar (HCB plant only)` and trade rows

| Year | Production | Delivered: Eskom | ZESA | EDM | STEM/SAPP/BCP | Total delivered |
|---|---|---|---|---|---|---|
| 2015 | 16,978.5 | 9,832.6 | 614.8 | 4,565.9 | 273.8 | 15,287.2 |
| 2016 | 15,574.9 | 9,025.9 | 745.8 | 4,091.3 | 398.2 | 14,261.2 |
| 2017 | 13,778.5 | 8,446.7 | 557.2 | 3,442.4 | 44.7 | 12,491.0 |
| 2018 | 13,659.1 | 8,319.1 | 499.9 | 3,451.5 | 81.2 | 12,351.8 |
| 2019 | 14,655.9 | 9,013.9 | 634.8 | 3,652.0 | 454.8 | 13,755.5 |
| 2020 | 15,350.9 | 9,361.5 | 667.2 | 3,488.3 | 387.7 | 13,904.7 |
| 2021 | 14,990.5 | 8,999.0 | 511.2 | 3,803.7 | 272.0 | 13,585.8 |
| 2022 | 15,753.6 | 9,240.4 | 511.8 | 4,131.7 | 189.6 | 14,073.5 |
| 2023 | 16,057.6 | 9,151.3 | 519.9 | 4,620.5 | 120.2 | 14,411.9 |
| 2024 | 15,753.6 | 8,394.8 | 490.4 | 4,628.4 | 33.9 | 13,547.5 |

HCB's invoiced sales (Tabela 7) differ from deliveries: 2023 Eskom 9,078.8, ZESA 516.5, EDM 4,869.8, SAPP 0.1 (total 14,465.2); 2024 Eskom 8,402.9, ZESA 483.4, EDM 5,514.4 (total 14,400.7).

EDM's own plants produced 157.6, 82.7, 316.9, 592.5 and 872.9 GWh in 2015-2019 (INE 2019, Q 3.6.1). No national total for 2015-2017 was found (see section 7).

### 4.4 Capacity (MW), `MOZ_capacity.csv`

| Year | Hydro | Gas | Oil (diesel + HFO) | Bagasse | Thermal (not split) | Solar | Total |
|---|---|---|---|---|---|---|---|
| 2018 | 2,191.66 |  |  |  | 733.39 | 1.55 | 2,926.6 (sum, computed) |
| 2019 | 2,192 |  |  |  | 735 | 42 | 2,970 |
| 2020 | 2,192 |  |  |  | 735 | 42 | 2,970 |
| 2021 | 2,192 |  |  |  | 735 | 43 | 2,971 |
| 2022 | 2,192 | 454 | 207 (82 + 125) | 75 |  | 84 | 3,012 |
| 2023 | 2,192 | 454 | 221 (95 + 126) | 75 |  | 102 | 3,043 |
| 2024 | 2,192 | 454 | 221 (95 + 126) | 75 |  | 112 | 3,054 |

2018-2021 are chart labels. The 2nd edition (DNE) gives 2,965 MW for 2020 and 2021 (thermal 732, of which HFO 125 and bagasse 71), and an available capacity of 2,457 and 2,514 MW.

### 4.5 Balance (GWh), `MOZ_balance.csv`

| Year | Generation | Imports | Exports | Own use | Losses | Final consumption | Gen + imp - exp |
|---|---|---|---|---|---|---|---|
| 2018 | 17,032.5 | 8,315.9 | 9,721.6 | 326.5 | 2,772.4 | 12,297.1 | 15,626.8 |
| 2019 | 18,262.6 | 8,385.8 | 11,060.8 | 338.5 | 2,684.3 | 11,943.5 | 15,587.5 |
| 2020 | 18,939.7 | 8,113.8 | 11,488.8 | 418.2 | 3,041.0 | 11,749.9 | 15,564.7 |
| 2021 | 18,786.9 | 8,129.2 | 11,174.2 | 224.8 | 2,947.4 | 11,939.1 | 15,741.9 |
| 2022 | 19,402.6 | 8,247.3 | 11,456.8 | 207.0 | 2,976.3 | 12,343.5 | 16,193.1 |
| 2023 | 19,628.1 | 7,918.1 | 11,391.5 | 255.0 | 3,360.7 | 13,180.9 | 16,154.7 |
| 2024 | 19,455.0 | 7,587.4 | 10,679.2 | 211.7 | 2,809.6 | 13,320.3 | 16,363.2 |

Industry takes 83-85% of final consumption (11,090 GWh in 2024).

### 4.6 Trade by partner (GWh), `MOZ_trade.csv`

Main series, INE "Anuário Estatístico 2024" (source MIREME), basis `calendar`:

| Partner | 2020 | 2021 | 2022 | 2023 | 2024 |
|---|---|---|---|---|---|
| Exports: South Africa | 9,383 | 9,036 | 9,258 | 9,079 | 8,403 |
| Zimbabwe | 770 | 696 | 788 | 878 | 872 |
| Zambia | - | - | - | 235 | 1,075 |
| Botswana | 13 | 93 | 130 | 396 | 100 |
| Lesotho | 100 | 98 | 99 | 97 | 45 |
| Eswatini | - | 130 | 132 | 132 | 77 |
| Malawi | 3 | 1 | 7 | 4 | 2 |
| DR Congo ("Congo") | - | - | - | - | 293 |
| SAPP markets | 1,241 | 1,134 | 1,037 | 765 | 306 |
| **Exports, total** | 11,510 | 11,188 | 11,450 | 11,585 | 11,173 |
| Imports: South Africa | 8,096 | 8,126 | 8,257 | 7,905 | 7,584 |
| Border villages | 4 | 4 | 5 | 2 | 2 |
| SAPP | 125 (probably MWh) | - | - | - | - |
| **Imports, total** | 8,225 | 8,129 | 8,262 | 7,907 | 7,586 |

MIREME report tables, basis `calendar (cross-check: MIREME report table)`:

| Partner | 2020 | 2021 | 2023 | 2024 |
|---|---|---|---|---|
| Exports: South Africa | 9,382.7 | 9,036.4 | 9,055.9 | 8,335.4 |
| Zimbabwe | 764.0 | 695.5 | 794.6 | 868.0 |
| Zambia | - | - | 294.0 | 1,087.0 |
| Botswana | 13.4 | 92.6 | 329.9 | 296.4 |
| Lesotho | 99.5 | 98.2 | 97.0 | 99.6 |
| Eswatini | 18.7 | 130.5 | 131.6 | 46.5 |
| Malawi | 3.0 | 0.8 | 3.1 | 73.4 |
| SAPP markets | 1,188.0 | 1,134.5 | 685.1 | 2.0 |
| **Exports, total (printed)** | 11,469.1 | 11,188.4 | 11,391.5 | 11,076.3 |
| Imports: South Africa | 8,095.3 | 8,125.6 | 7,915.1 | 7,585.0 |
| Border villages (Malawi, Zambia, Eswatini) | 4.1 | 3.6 | 2.0 | 2.4 |
| **Imports, total (printed)** | 8,099.6 | 8,129.2 | 7,918.1 | 7,587.4 |

2015-2019: no national trade table was found. The CSV has HCB's deliveries (Eskom, ZESA, SAPP market; section 4.3) and EDM's own imports (INE 2019: from South Africa 87.5, 91.9, 72.1, 75.6, 138.5 GWh; Malawi 3.9-8.7; Zimbabwe 2.5-4.1; Eswatini 0.2).

### 4.7 Peak (MW), `MOZ_peak.csv`

EDM "Ponta Integrada", chart labels:

| Year | MW | Source |
|---|---|---|
| 2015 | 863 | PAO 2022, Gráfico 3 |
| 2016 | 876 | PAO 2022 |
| 2017 | 911 | PAO 2022 |
| 2018 | 964 | PAO 2022 and 2023 |
| 2019 | 955 | PAO 2022, 2023 and 2025 |
| 2020 | 998 | PAO 2022, 2023 and 2025 |
| 2021 | 1,035 | PAO 2023 and 2025 (PAO 2022 estimated 1,025) |
| 2022 | 1,044 | PAO 2025, chart and Tabela 2 "REALZ" (PAO 2023 estimated 1,069) |
| 2023 | 1,093 | PAO 2025 chart; Tabela 2 of the same plan gives 1,044 |
| 2024 | 1,137 (estimate) | PAO 2025 text; Tabela 2 gives 1,157 as "PREVISÃO" |

No date or time is given.

### 4.8 Tariffs 2025, `MOZ_tariffs.csv`

EDM tariffs in force since 1 March 2019, VAT included, as listed in the MIREME 2023-2024 report (PDF p.12, "Tarifário 2023/2024"). EDM's 2025 plan says "Não se prevê ajustamento tarifário" (PDF p.15). I found no change during 2025.

| Category | Band | MZN/kWh, VAT included |
|---|---|---|
| **"Tarifa Doméstica"** | **0-300 kWh/month (300 kWh household)** | **6.63** |
|  | 301-500 kWh | 9.39 |
|  | above 500 kWh | 9.85 |
|  | prepayment | 8.44 |
|  | fixed charge (left out) | 257.97 MZN/month |
| "Tarifa Social" | 0-125 kWh | 1.07 |
| **"Média Tensão (MT)"** | energy | **5.28** (power 549.42 MZN/kW and fixed 3,545.29 MZN/month left out) |
| "Alta Tensão (AT)" | energy | 5.19 |
| "Grandes Consumidores de Baixa Tensão (GCBT)" | energy | 6.35 |

At 63.91 MZN/USD: households 0.104 USD/kWh (0.089 before VAT), medium-voltage industry 0.083 USD/kWh (0.071 before VAT).

## 5. Comparison with the explorer

### 5.1 Generation (Ember, `public/data/supply/MOZ.json`)

| Year | Official total (balance) | Ember | Ember vs official | Official gen + imp - exp | Ember demand |
|---|---|---|---|---|---|
| 2015 | none (HCB alone 16,978) | 18,384 |  |  | 15,084 |
| 2016 | none (HCB alone 15,575) | 18,865 |  |  | 15,535 |
| 2017 | none (HCB alone 13,778) | 17,646 |  |  | 15,926 |
| 2018 | 17,033 | 17,152 | +1% | 15,627 | 15,742 |
| 2019 | 18,263 | 19,033 | +4% | 15,588 | 16,543 |
| 2020 | 18,940 | 19,067 | +1% | 15,565 | 15,657 |
| 2021 | 18,787 | 18,926 | +1% | 15,742 | 15,966 |
| 2022 | 19,403 | 19,686 | +1% | 16,193 | 16,496 |
| 2023 | 19,628 | 20,191 | +3% | 16,155 | 16,731 |
| 2024 | 19,455 | 20,134 | +3% | 16,363 | 16,834 |

By fuel (official / Ember, GWh):

| Year | Hydro | Gas | Oil | Bioenergy | Solar |
|---|---|---|---|---|---|
| 2018 | 13,900 / 13,900 | 2,760 / 2,870 | 254 / 250 | 105 / 120 | 12 / 12 |
| 2019 | 14,818 / 14,930 | 3,166 / 3,780 | 139 / 140 | 107 / 110 | 30 / 73 |
| 2020 | 15,703 / 15,700 | 2,948 / 3,000 | 137 / 140 | 105 / 110 | 46 / 117 |
| 2021 | 15,466 / 15,470 | 3,005 / 3,040 | 167 / 170 | 78 / 110 | 69 / 136 |
| 2022 | 16,173 / 16,170 | 2,968 / 3,060 | 126 / 130 | 65 / 130 | 70 / 196 |
| 2023 | 16,351 / 16,480 | 3,057 / 3,120 | 153 / 160 | n/a / 130 | 67 / 301 |
| 2024 | 16,317 / 16,300 | 2,918 / 3,130 | 159 / 150 | n/a / 130 | 61 / 424 |

- **Hydro and oil**: Ember matches the MIREME balance to within 1% (2023 Ember hydro equals the DNE/INE value, 16,484).
- **Solar**: Ember is 2-7 times higher from 2019. No official source has solar above 101 GWh. Ember probably adds an estimate of off-grid and rooftop solar.
- **Gas**: Ember is 2-7% higher, and 19% higher in 2019.
- **Bioenergy**: Ember keeps 110-130 GWh; MIREME's bagasse falls to 65 GWh in 2022 and is not available after.
- **2015-2017**: Ember's hydro (17,090, 15,600, 14,060) equals HCB's production plus EDM's small hydro plants to within 10 GWh. There is no official national total to compare.
- **Demand**: Ember's net exports (generation minus demand: 2,960-3,460 GWh in 2020-2024) are close to the official ones (3,045-3,473), except 2019 (2,490 against 2,675) and 2024 (3,300 against 3,092 from the balance or 3,587 from the INE trade table).

### 5.2 Capacity (official / Ember, MW)

| Year | Hydro | Gas | Oil | Bioenergy | Solar | Total |
|---|---|---|---|---|---|---|
| 2018 | 2,192 / 2,190 | (thermal 733) / 660 | / - | / 70 | 1.6 / 0 | 2,927 / 2,920 |
| 2020 | 2,192 / 2,190 | (thermal 735) / 660 | / - | / 70 | 42 / 50 | 2,970 / 2,970 |
| 2022 | 2,192 / 2,190 | 454 / 660 | 207 / - | 75 / 70 | 84 / 110 | 3,012 / 3,030 |
| 2024 | 2,192 / 2,190 | 454 / 660 | 221 / - | 75 / 70 | 112 / 180 | 3,054 / 3,100 |

Totals agree within 2%. Ember puts all thermal capacity under gas (660 MW) and has no oil. MIREME has 454 MW gas and 207-221 MW diesel and HFO. Ember's solar is 60% above MIREME's in 2024.

### 5.3 Trade (Comtrade, `public/data/trade/MOZ.json`)

| Year | Comtrade exports | Official exports (INE) | Comtrade imports | Official imports (INE) |
|---|---|---|---|---|
| 2015-2016 | 0 (not reported) | no national table | 0 | no national table |
| 2017 | 0 | no national table | South Africa 8,492.0 | no national table (EDM alone 72.1) |
| 2018-2019 | 0 | 9,722 / 11,061 (MIREME balance) | 0 | 8,316 / 8,386 (MIREME balance) |
| 2020 | 0 | 11,510 | 0 | 8,225 |
| 2021 | 0 | 11,188 | South Africa 8,106.0; Malawi 181.6; Zambia 182.2 | South Africa 8,126; border villages 4 |
| 2022 | 0 | 11,450 | South Africa 8,231.6; Malawi 3.8; Zambia 4.0 | South Africa 8,257; border villages 5 |
| 2023 | South Africa 9,083.1; Zimbabwe 1,851.9; Lesotho 181.1 | 11,585 (South Africa 9,079; Zimbabwe 878; Lesotho 97) | 0 | 7,907 |

- Comtrade reports one direction per year at most. All its zeros are missing data, not zero flows.
- Where Comtrade has data for South Africa, it is within 0.3% of the official figure (2021 and 2022 imports; 2023 exports, which equal HCB's sales to Eskom).
- Comtrade's 2023 exports to Zimbabwe (1,851.9) and Lesotho (181.1) are about twice the official values (878 and 97). Its 2021 imports from Malawi and Zambia (181.6 and 182.2) are each about 45 times the official border-village total (4 GWh); its 2022 values (3.8 and 4.0) are consistent.
- Comtrade has no export to Zambia, Botswana, Eswatini, Malawi, DR Congo or the SAPP markets in any year.

## 6. Open doubts

1. **Two MIREME series.** The balance series (DPC, editions 3-5) and the DNE series (edition 2, repeated by INE) differ by 0.6-1.0% a year, in opposite directions in 2023. The DNE series has no bagasse and different solar and gas values. I used the balance series.
2. **2024 exports have three values**: 10,679.2 GWh in the balance (Quadros 3.2.1 and 3.2.2), 11,076.3 GWh in the partner table (Quadro 3.5.1) and 11,173 GWh in INE. The partner rows of Quadro 3.5.1 add to 10,808.4 only; the English text gives 267,958 MWh to the SAPP STEM instead of the 1,965 MWh in the table, which would close the total. The Q1 figure for Zimbabwe is printed "17 ,461" and is probably 177,461.
3. **2023 balance does not close.** Final consumption + losses + own use (16,796.6 GWh) exceed generation + imports - exports (16,154.7 GWh) by 642 GWh. The printed "OFERTA PRIMÁRIO" for 2023 and 2024 (17,646.1 and 18,115.1 GWh) match neither.
4. **Partner splits differ between MIREME and INE** for the same years (2024: Botswana 296.4 against 100; Malawi 73.4 against 2; Lesotho 99.6 against 45; DR Congo 293 in INE only). Neither says whether the partner is the physical border or the contract counterparty.
5. **INE 2020 SAPP imports "125"** are probably 125 MWh (the MIREME 2nd edition gives 125 MWh), which would make the 2020 import total 8,100 GWh, not 8,225.
6. **Mozal.** No source names the importer of the 7.6-8.4 TWh from South Africa. The attribution to Mozal is an inference (EDM's own imports are below 150 GWh).
7. **HCB transit.** HCB power delivered to EDM in the south crosses South Africa. The totals suggest MIREME does not count it as trade, but no source says so.
8. **Solar 2024**: 61.1 GWh (balance), 101 GWh (INE). The 2024 report also lists 112 MW of solar capacity, which would mean a capacity factor of 6% with the balance figure.
9. **Peak 2023**: 1,093 MW (chart) or 1,044 MW (Tabela 2, same plan). 2024 has only estimates (1,137 or 1,157 MW). The peak definition is not stated. These are planning documents, not operational reports.
10. **Tariff blocks.** The source does not say whether the domestic blocks apply to successive slices or to the whole consumption. It does not matter for 300 kWh, which is in the first block either way.
11. **2025.** No official national figure for 2025 was found in a document. Press reports cite a 2025 budget execution report with 14,408 GWh of production (25% below 2024, because of drought at Cahora Bassa); the document itself was not found.
12. **Capacity reference date** is not stated. The 2018 values are chart labels with decimals; 2019-2021 are whole numbers.

## 7. Sources tried without result

- **MIREME 1st edition** of the statistical report and any edition with 2015-2017 data: not on the site or in the Internet Archive index. The MIREME site search page was under maintenance.
- **EDM "Relatório e Contas"** and EDM annual statistical reports: not on edm.co.mz (the "Relatórios" page lists only plans). Copies of the 2020 annual report and 2020 statistical report on rise.esmap.org return HTTP 403.
- **HCB "Relatório e Contas 2025"**: not found on HCB's upload server or by search. HCB's own web page "Produção e vendas" shows only an image.
- **Ministry of Finance budget execution report ("Relatório de Execução Orçamental") and "Balanço do PES" for 2025**: not found; mef.gov.mz document pages return 404.
- **ARENE** (regulator): no tariff decision or report found online. EDM's tariff portal (opcs.edm.co.mz) returns HTTP 403.
- **UN Statistics Division energy data** (UNdata download): the handler now returns a web page, not data.
- **Text of Lei n.º 22/2022** (VAT rate): not retrieved; the rate is taken from a tax adviser's guide.
- **SAPP Coordination Centre reports**: see sources/SAPP.md.

## Exchange rate and taxes (tariff)


All sources accessed 2026-12-22. Saved copies are under `data-source/raw/MOZ/` in the repo.

## 1. Exchange rate, calendar 2025

**63.91 MZN per USD**, annual average for 2025.

- Source: Banco de Moçambique, "Taxas de Câmbio Médias Anuais" (Excel file, published 5 March 2026), sheet "Médias Anuais", row "E.U.A. / Dolar", column 2025. The same row gives 63.91 for 2024 and 63.89 for 2023.
- Page: https://www.bancomoc.mz/pt/areas-de-actuacao/estatisticas/dominios-e-indicadores-estatisticos/estatisticas-cambiais/taxa-de-cambio-media-anual-2025/
- File: https://www.bancomoc.mz/media/nz3bvkeb/taxas-de-c%C3%A2mbio-m%C3%A9dias-anuais.xls, saved as `BdM/taxas-de-cambio-medias-anuais.xls`.
- The file does not say which rate it averages (reference rate or commercial banks' rate). The two differ by less than 0.1% in 2025 (see below).

Cross-checks:

- Banco de Moçambique, "Boletim dos Mercados Monetário Interbancário e Cambial, IV Trimestre de 2025", PDF p.3: "a taxa de câmbio efectiva e de referência fecharam a 63,91 MZN/USD". https://bancomoc.mz/media/movl1s0m/dmr_boletim-do-iv-trimestre-de-2025_v01.pdf, saved as `BdM/dmr_boletim-do-iv-trimestre-de-2025_v01.pdf`.
- Banco de Moçambique, "Relatório Anual 2025", section 1.2.3.1 "Taxas de Câmbio", PDF p.16 (printed p.5): at 31 December 2025 "as cotações médias das principais moedas situaram-se em 63,97 MZN/USD" (commercial banks). https://bancomoc.mz/media/fz3ffs5q/relat%C3%B3rio-anual-2025.pdf, saved as `BdM/relatorio-anual-2025.pdf`.
- Banco de Moçambique, "Resumo Mensal de Informação Estatística, Dezembro 2025", Quadro 8 "Taxa de Câmbio" (30.11.2025): reference rate 63.27 buy, 64.54 sell. Saved as `BdM/resumo-mensal-de-informacao-estatistica-dezembro_2025.pdf`.

## 2. Taxes on electricity in 2025

**The EDM tariffs are published with VAT included.**

- MIREME, "Relatório Estatístico de Energia 2023-2024" (5ª Edição 2025), tariff page "Domínio de Energia Eléctrica, Tarifário 2023/2024", PDF p.12: "com IVA incluso em Vigor apartir de 01 de Março de 2019 / Tariffs With VAT in charge since 01st March 2019". Saved as `MIREME/Relatorio-Estatistico-de-Energia_2024-1.pdf`.

**VAT (IVA): 16%.**

- Legal source: Código do Imposto sobre o Valor Acrescentado, article 17 n.º 1, as amended by Lei n.º 22/2022, de 28 de Dezembro, which cut the general rate from 17% to 16% from 1 January 2023.
- Document read: RSM Moçambique, "Moçambique Guia Fiscal 2025", section "Imposto sobre o Valor Acrescentado", PDF p.21: "O imposto sobre o valor acrescentado (IVA) é cobrado a uma taxa de 16%". https://www.rsm.global/mozambique/sites/default/files/media/2025/Mo%C3%A7ambique%20Guia%20Fiscal%202025.PT.pdf, saved as `TAX/RSM_Mocambique_Guia_Fiscal_2025_PT.pdf`. This is an adviser's guide, not the law itself. The text of Lei n.º 22/2022 was not retrieved.
- The guide lists no exemption or reduced rate for electricity.
- The tariffs were set in March 2019, when VAT was 17%. The VAT-inclusive prices did not change when VAT fell to 16% in 2023. So the price before VAT has been about 0.9% higher since 2023. This is my reading of the two facts; no source states it.

**Other charges on bills.** EDM bills are often said to carry a radio licence fee ("taxa de radiodifusão") and municipal waste fees. I found no official document giving their 2025 rates or legal basis. They are left out.

## 3. Summary for the explorer

- Household tariff, 300 kWh/month: 6.63 MZN/kWh including 16% VAT, which is 0.104 USD/kWh at 63.91 MZN/USD. Before VAT: 5.72 MZN/kWh, 0.089 USD/kWh (computed here by dividing by 1.16).
- Industry, medium voltage ("Média Tensão (MT)"): 5.28 MZN/kWh including VAT, 0.083 USD/kWh. Before VAT: 4.55 MZN/kWh, 0.071 USD/kWh.
- Fixed and power charges are left out (see `MOZ_tariffs.csv`).
