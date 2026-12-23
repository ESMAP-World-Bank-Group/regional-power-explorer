# Angola: official electricity statistics 2015-2025

**Decisions in the explorer (22 December 2026), where they differ from the text below:**

- Generation and capacity stay Ember's, with a note: the official figures stop in 2017 (apart from a chart total for 2019) and disagree.
- Tariff: single-phase domestic and MT industry energy charges, days-weighted, VAT not mentioned (USD 0.0140 and 0.0124). The trade note names Namibia's border supplies.


Lot 6 (SAPP) review. All sources accessed 2026-12-22. Saved copies are under `data-source/raw/AGO/` in the repo. Sources are in Portuguese; labels are quoted as printed.

## 1. Summary

| Block | Coverage | Source | Status |
|---|---|---|---|
| Generation by type | calendar 2015-2017 | PRODEL "Plano Estratégico 2018 - 2022" (Feb 2019), actual values | PRODEL plants only; hydro and thermal (thermal not split by fuel). Nothing official found for 2018-2025 |
| Generation, ministry | calendar 2017; total 2019 (chart) | INE "Anuário de Estatísticas Sociais 2017 - 2022", data from MINEA (GEPE) | Cross-check. 2017 is 34% above PRODEL's figure |
| Capacity | 2015-2017, August 2018 | PRODEL plan | PRODEL plants only |
| Balance | 2017, generation only | INE / MINEA | No imports, exports, losses or consumption published |
| Trade by partner | none | none | No interconnector of the national grid in service; no official source reports cross-border flows |
| Peak | none | none | Not found |
| Tariffs 2025 | full year, two periods | Decreto Executivo n.º 122/19 (to 3 June 2025); IRSEA Despacho n.º 3133/25 (from 4 June 2025) | Complete |
| FX and taxes | 2025 | BNA daily reference rates; Código do IVA | See `AGO_fx_tax.md`: 911.99 AOA/USD (computed), VAT 14% |

**Main findings.**

- **No official generation figure after 2017 is publicly available in a document.** PRODEL's website lists a "Relatório e Contas 2024" and a "Relatório e Contas 2021", but both links are broken and the Internet Archive has no copy. The lead "PRODEL 16,745 GWh in 2024, about 10% thermal" comes from a newspaper (Expansão) reading that report. I could not verify it.
- **2015-2017: Ember is 11-16% above PRODEL's own production**, mostly because Ember's oil-fired output is 22-29% higher (Ember 4,440, 4,550, 3,090 GWh of fossil generation against PRODEL's thermal 3,651, 3,522, 2,510 GWh). Ember's hydro is 5-8% higher.
- **The ministry's 2017 figure is far higher**: 13,069 GWh (hydro 10,372, thermal 2,697) against PRODEL's 9,731 and Ember's 10,810. The gap is all in hydro. The sources do not explain it.
- **Capacity**: Ember is 12-30% above PRODEL's installed capacity (2015: 2,400 against 2,010 MW; August 2018: 5,450 against 4,180 MW).
- **Trade**: the explorer's statement that Angola's grid has no cross-border link in service is consistent with every source found. None reports imports or exports. Small supplies from Namibia to Angolan border points exist (see section 2), but no official volume was found.
- **Tariffs 2025**: a household using 300 kWh a month ("Doméstica Monofásica") paid 10.89 AOA/kWh until 3 June 2025 and 14.16 AOA/kWh from 4 June 2025, that is 0.012 and 0.016 USD/kWh before VAT. The explorer shows 0.04 USD/kWh for households and 0.035 for industry, about 3 times too high.

## 2. Definitions and scope

**Generation (PRODEL).** PRODEL-EP (Empresa Pública de Produção de Electricidade) is the public generation company. Its strategic plan gives "Energia Produzida (GWh)" for its own plants: rows "Hídrica", "Térmica" and "Ciclo Combinado", for 2015-2017 under "Valores Efectivos" (actual values). The plan does not say whether the figures are gross or net, and does not list other producers. "Térmica" covers diesel, HFO and gas turbines without a split; "Ciclo Combinado" (the Soyo combined-cycle plant) is empty for 2015-2017. In the CSV, "Térmica" is filed as Thermal.

**Generation (MINEA via INE).** INE's social statistics yearbook reproduces the "Relatório Estatístico" of the Gabinete de Estudos, Planeamento e Estatística (GEPE) of the Ministério da Energia e Águas (MINEA): monthly production in 2017 by "Hídrica" and "Térmica" (Quadro 5.2 labels the thermal column "Diesel"), plus "Distribuição" (energy distributed, 10,428 GWh). The table header says "GW" and Quadro 5.2 says "GMh"; the values are GWh. Scope (national, grid only or including isolated systems) is not stated. A chart in the same yearbook gives 13,069 for 2017, 13,069 again for 2018 (a copy of 2017) and 13,807 for 2019.

**Power systems.** Angola's grid has historically been split into a north, centre, south and east system plus Cabinda and isolated systems. None of the documents found gives generation by system. The PRODEL figures cover all PRODEL plants in every system. The PRODEL plan explains that thermal plants keep running because the transmission operator "não assegurar ... que o fluxo de energia hídrica seja endereçado às regiões com maior isolamento" (p.59).

**Imports and exports.** None of the official documents found reports any. The explorer's current file says the national grid has no operational cross-border link, and that lines to Namibia and DR Congo are planned. I found nothing official to contradict this. Two small cross-border supplies exist according to Namibian press reports (not official documents, not verified): NamPower's 66 kV Etunda-Calueque line feeds a NamPower-owned 3 MVA substation at Calueque in Angola, which powers NamWater's pumps (a Namibian load on Angolan soil); and NamPower supplies some Angolan border towns in Cuando Cubango (Calai, Cuangar, Dirico) under an agreement with Angola's former ENE. Their volumes, if any, would appear in NamPower's records (Namibia lot).

**Tariffs.** Up to 2025 tariffs were fixed by the Ministry of Finance (Decreto Executivo n.º 122/19). From 2025 the regulator IRSEA (Instituto Regulador dos Serviços de Electricidade e de Água) sets them by Despacho, for the "Ciclo Tarifário 2025-2028". Tariffs are formulas: F (bill, AOA) = fixed charge x pc (contracted power, kVA) or x P (15-minute maximum demand, kW) + energy rate x W (kWh billed). A household using 300 kWh a month cannot use the social tariffs (limited to average consumption of 120 kWh for "Social I" and 200 kWh for "Social II"), so it is in "Doméstica Monofásica" (contracted power above 3.0 kVA and up to 9.9 kVA).

## 3. Sources

| Document | URL | Saved as | Used |
|---|---|---|---|
| PRODEL-EP, "Plano Estratégico 2018 - 2022" (dated "Fevereiro 2019"; scanned) | https://www.prodel.co.ao/assets/doc/PlanoEstrategico.pdf | `PRODEL/PlanoEstrategico_PRODEL_2018-2022.pdf` | Slide "Potência Instalada (GW)" PDF p.56; slide "Energia Produzida (GWh)" PDF p.58; slide "Mix Energético Energia Produzida" PDF p.59 (printed numbers equal PDF pages; pages are rotated) |
| INE Angola, "Anuário de Estatísticas Sociais 2017 - 2022" | https://ine.gov.ao/Arquivos/arquivosCarregados/Carregados/Publicacao_638494600314523505.pdf | `INE/Publicacao_638494600314523505_Anuario_Estatisticas_Sociais_2017-2022.pdf` | Section 5 "Energia e Águas": Quadro 5.1 and Quadro 5.2 PDF p.124; Gráfico 9 PDF p.125 (page headers read "Anuário de Estatísticas Sociais 2015 - 2019") |
| Ministério das Finanças, Decreto Executivo n.º 122/19, de 24 de Maio (Diário da República I Série n.º 72, pp.3502-3503) | https://files.lex.ao/ministerio-das-financas/2019/decreto-executivo-n-o-122-19-de-24-de-maio/download/decreto-executivo-n-o-122-19-de-24-de-maio_ministerio-das-financas_lex-ao.pdf | `LEGAL/decreto-executivo-n-o-122-19-de-24-de-maio_ministerio-das-financas_lex-ao.pdf`; text page `LEGAL/lexao_decreto_executivo_122-19.html` | Arts. 2-12, PDF pp.2-3 (formula images read visually) |
| Ministério das Finanças, Decreto Executivo n.º 144/19, de 28 de Junho (DR I Série n.º 86) | https://lex.ao/docs/ministerio-das-financas/2019/decreto-executivo-n-o-144-19-de-28-de-junho/ | `LEGAL/lexao_decreto_executivo_144-19.html` | Art. 2: DE 122/19 in force on 15 July 2019 |
| Decreto Executivo Conjunto n.º 7/25 (Finanças, Energia e Águas), signed 7 April 2025 | https://angolex.com/paginas/decreto-executivo-conjunto/revogacao-do-decreto-que-aprova-revisao-do-plano-tarifario-de-agua-potavel-e-tarifas-de-venda-de-energia-eletrica-7a-25a.html | `LEGAL/angolex_DEC_7-25_revogacao_tarifas.html` | Art. 1: revokes DE 122/19; art. 3: in force on publication |
| IRSEA, Despacho n.º 3133/25 "Aprova as Tarifas do Serviço de Electricidade em todo o Território Nacional" (DR II Série n.º 80, 5 May 2025) | https://irsea.gov.ao/wp-content/uploads/2025/05/Despacho-no-3133-25-Aprova-as-Tarifas-do-Servico-de-Electricidade-em-todo-o-Territorio-Nacional.pdf; text https://angolex.com/paginas/despachos/tarifas-do-servico-de-electrecidade-3133a-25a.html | `IRSEA/Despacho-no-3133-25-...-Nacional.pdf`; `LEGAL/angolex_despacho_3133-25_tarifas.html` | Arts. 2-14, 19 |
| IRSEA, "Comunicado de Imprensa: IRSEA Ajusta Tarifas de Electricidade e Água" (May 2025) | https://irsea.gov.ao/wp-content/uploads/2025/05/IRSEA_Comunicado-de-Imprensa.pdf | `IRSEA/IRSEA_Comunicado-de-Imprensa.pdf` | PDF p.1: in force 30 days after publication in DR n.º 80, II Série, 5 May; previous tariffs revoked by DEC 7/25 "de 21 de Abril"; average tariff 12.8 Kz/kWh, +11.5% |
| IRSEA, Despacho n.º 7536/26 (DR II Série n.º 148, 6 Aug 2026) and press release of 15 Aug 2026 | https://irsea.gov.ao/wp-content/uploads/2026/08/Despacho-no-7536-26-%E2%80%93-Aprova-Ajuste-das-Tarifas-do-Servico-de-Electricidade.pdf; https://irsea.gov.ao/wp-content/uploads/2026/08/Comunicado-de-ajuste-parcial-das-tarifas-de-electricidade-no-periodo-2025-2028.pdf | `IRSEA/Despacho-no-7536-26---Aprova-Ajuste-das-Tarifas-do-Servico-de-Electricidade.pdf`; `IRSEA/Comunicado-de-ajuste-parcial-...-2025-2028.pdf` | Confirms Despacho 3133/25 is "de 5 de Maio" and that household tariffs were unchanged in 2026 |
| Lei n.º 7/19 (Código do IVA) and Lei n.º 14/23 (amendment) | lex.ao (see `AGO_fx_tax.md`) | `LEGAL/lexao_lei_7-19_Codigo_do_IVA.html`, `LEGAL/lexao_lei_14-23_alteracao_Codigo_do_IVA.html` | VAT rate and scope |
| BNA daily reference rates | https://www.bna.ao/service/rest/taxas/get/evolucao/taxa?numeromeses=24 | `BNA/` (JSON and CSV) | 2025 average, computed |

## 4. The series

### 4.1 Generation (GWh), `AGO_generation.csv`

| Year | Hydro | Thermal | Total | Basis | Source |
|---|---|---|---|---|---|
| 2015 | 5,017 | 3,651 | 8,668 | calendar, PRODEL plants | PRODEL plan p.58 |
| 2016 | 5,905 | 3,522 | 9,427 | calendar, PRODEL plants | PRODEL plan p.58 |
| 2017 | 7,221 | 2,510 | 9,731 | calendar, PRODEL plants | PRODEL plan p.58 |
| 2017 | 10,372 | 2,697 | 13,069 | cross-check, MINEA GEPE | INE yearbook Quadro 5.1 |
| 2019 | | | 13,807 | cross-check, chart label | INE yearbook Gráfico 9 |

PRODEL's plan also gives the shares: 63% hydro and 37% thermal in 2016, 74% and 26% in 2017 (p.59).

Monthly 2017 (MINEA, GWh): hydro 777-931 a month, thermal 169-294, distribution 773-959.

### 4.2 Capacity (MW, PRODEL plants), `AGO_capacity.csv`

| Reference | Hydro | Thermal | Combined cycle (gas) | Total |
|---|---|---|---|---|
| 2015 | | | | 2,010 |
| 2016 | 1,600 | 1,190 | | 2,800 |
| 2017 | 2,280 | 1,460 | | 3,740 |
| August 2018 | 2,580 | 1,350 | 250 | 4,180 |

Printed in GW with two decimals ("2,28"). The reference date for 2015-2017 is not stated.

### 4.3 Balance, `AGO_balance.csv`

Only 2017 generation (13,069 GWh, MINEA). Imports, exports, losses and final consumption: not published in any document found.

### 4.4 Trade, `AGO_trade.csv`

Header only. No official source reports imports or exports.

### 4.5 Peak, `AGO_peak.csv`

Header only. No published maximum demand was found.

### 4.6 Tariffs 2025 (AOA/kWh, VAT treatment not stated), `AGO_tariffs.csv`

| Category | 1 Jan - 3 Jun 2025 (DE 122/19) | From 4 Jun 2025 (Despacho 3133/25) | Fixed or demand charge (left out) |
|---|---|---|---|
| **BT Doméstica Monofásica (above 3.0 kVA, up to 9.9 kVA): 300 kWh household** | **10.89** | **14.16** | 90.00 then 117.00 AOA per kVA contracted per month |
| BT Doméstica Social I (up to 1.3 kVA, up to 120 kWh) | 2.46 | 3.20 | none |
| BT Doméstica Social II (3.0 kVA, up to 200 kWh) | 6.41 (plus 80.00 AOA a month) | 8.33 | none from June 2025 |
| BT Doméstica (Especial) Trifásica (above 9.9 kVA) | 14.74 | 19.16 | 100 then 130 AOA/kVA |
| **MT Indústria** | **9.61** | **12.49** | 160 then 208 AOA/kW of 15-minute maximum demand |
| AT Indústria | 7.31 | 10.23 | 115 then 149.50 AOA/kW |

- DE 122/19 was in force from 15 July 2019 (DE 144/19). No change was found between 2019 and 2025. Decreto Executivo Conjunto n.º 7/25 revoked it on publication (21 April 2025, according to the IRSEA press release).
- Despacho 3133/25 was published on 5 May 2025 and entered into force 30 days later (art. 19), that is 4 June 2025 by my count of 30 days. It sets the medium-voltage band at up to 35 kV (30 kV in 2019).
- At 911.99 AOA/USD: household 0.0119 then 0.0155 USD/kWh; MT industry 0.0105 then 0.0137 USD/kWh (before VAT).

## 5. Comparison with the explorer

### 5.1 Generation (Ember, `public/data/supply/AGO.json`, GWh)

| Year | Official | Ember total | Ember vs official | Ember hydro / official | Ember oil + gas / official thermal | Ember solar + bio |
|---|---|---|---|---|---|---|
| 2015 | 8,668 (PRODEL) | 9,780 | +13% | 5,280 / 5,017 | 4,440 / 3,651 | 60 |
| 2016 | 9,427 (PRODEL) | 10,980 | +16% | 6,360 / 5,905 | 4,550 / 3,522 | 70 |
| 2017 | 9,731 (PRODEL); 13,069 (MINEA) | 10,810 | +11% / -17% | 7,650 / 7,221 or 10,372 | 3,090 / 2,510 or 2,697 | 70 |
| 2018 | none | 13,137 | | | | |
| 2019 | 13,807 (MINEA chart) | 15,833 | +15% | | | |
| 2020-2024 | none | 16,824 to 15,834 | | | | |

- Ember's demand equals its generation every year (no trade), consistent with no interconnection.
- Ember 2024 is 15,834 GWh (hydro 11,000, oil 2,700, gas 1,400, solar 684, bioenergy 50), so 26% thermal. The unverified press figure for PRODEL 2024 is 16,745 GWh with about 10% thermal. If confirmed, Ember's thermal share would be about 2.5 times too high. Ember's 2024 oil (2,700) equals its 2023 value.

### 5.2 Capacity (official PRODEL / Ember, MW)

| Year | Hydro | Thermal (oil + gas) | Total |
|---|---|---|---|
| 2015 | / 970 | / 1,380 | 2,010 / 2,400 (+19%) |
| 2016 | 1,600 / 1,700 | 1,190 / 1,380 | 2,800 / 3,130 (+12%) |
| 2017 | 2,280 / 2,390 | 1,460 / 2,340 | 3,740 / 4,780 (+28%) |
| 2018 (Aug) | 2,580 / 3,060 | 1,600 / 2,340 | 4,180 / 5,450 (+30%) |

Ember counts 720 MW of gas from 2017 and 1,620-1,640 MW of oil. PRODEL had 250 MW of combined cycle and 1,350 MW of other thermal plants in August 2018. Ember's totals also include 50 MW of bioenergy, which PRODEL does not list.

### 5.3 Trade

The explorer has no trade figures for Angola (`public/data/trade/AGO.json` is a status note) and no Comtrade data. That is consistent with the official sources.

### 5.4 Tariffs

The explorer's `tariffs.json` shows 0.04 USD/kWh (households) and 0.035 (industry), unsourced, for 2023. The 2025 official values are 0.012-0.016 and 0.011-0.014 USD/kWh before VAT. Even with 14% VAT the household rate is below 0.018 USD/kWh.

## 6. Open doubts

1. **PRODEL against MINEA for 2017**: 9,731 against 13,069 GWh. The difference (3,338 GWh) is almost all hydro (7,221 against 10,372). Possible causes, none confirmed by a source: plants counted by the ministry but not by PRODEL (for example the first Laúca units, commissioned in 2017), a gross/net difference, or an error.
2. **INE chart for 2018** repeats 2017 (13,069), and the 2019 value (13,807) is a chart label in the same chart. Low confidence.
3. **2018-2025**: no official document found. The PRODEL 2024 report (16,745 GWh according to Expansão) and an ANGOP figure ("mais de 12.500" for January-November 2024, PRODEL) are press only.
4. **Scope of PRODEL figures**: PRODEL plants only. Independent producers, ENDE's isolated diesel sets (if any) and self-generation by industry and oil companies are not included or not stated.
5. **Tariff gap**: DEC 7/25 revoked the 2019 tariffs on 21 April 2025, but Despacho 3133/25 only entered into force on 4 June 2025. No source says what was billed in between; I assume the 2019 rates.
6. **VAT**: the tariff instruments do not say whether VAT applies on top. The VAT Code applies the 14% general rate to electricity.
7. **FX**: computed from daily BNA rates; the BNA publishes no annual average that I found.
8. **Cross-border supplies from Namibia** (Calueque, Cuando Cubango border towns) are described only in Namibian press. Check NamPower's sales to Angola in the Namibia lot.

## 7. Sources tried without result

- **PRODEL "Relatório e Contas 2024" and "Relatório e Contas 2021"**: listed in the PRODEL website code (files `RELATORIO-E-CONTAS-DE-2024.pdf`, `RelatorioContas2021.pdf`), but every path returns the site's home page. Not in the Internet Archive. PRODEL's "indicadores.pdf" gives only billing to RNT in kwanzas (2015 to mid-2022).
- **RNT "Relatório e Contas" 2019-2023** (www.rnt.co.ao/relatorio-e-contas/): downloaded and checked; they are financial statements only (scanned), with no energy, peak or exchange data. Not kept. RNT's "Estatísticas de Exploração" page loads its data from a private network address (10.2.1.31), not reachable from outside.
- **ENDE** website: HTTP 500.
- **IRSEA** "Publicações", "Estudos", "Relatórios": "Ainda não existe informação". The Internet Archive holds only legislation and tariff files.
- **MINEA** documents portal: the quarterly bulletins are water-sector bulletins (Direcção Nacional de Águas); no energy statistics. The MINEA "Relatório Estatístico" (GEPE) itself was not found online.
- **INE Angola**: other yearbooks and national accounts releases checked; no electricity volumes beyond the 2017 table.
- **World Bank RISE library** copies of "Angola Energia 2025 - Visão de longo prazo", the MINEA "Annual Activity Report 2020" and the "PRODEL Advisory Board Report 2020": HTTP 403.
- **Ministry of Finance budget reports and PDN 2023-2027 balance reports**: not found.
- **Peak demand** (RNT, PRODEL, MINEA): no published figure found.
- **SAPP Coordination Centre reports**: see sources/SAPP.md; they may hold Angola's generation and peak for 2018-2025.

## Exchange rate and taxes (tariff)


All sources accessed 2026-12-22. Saved copies are under `data-source/raw/AGO/` in the repo.

## 1. Exchange rate, calendar 2025

**911.99 AOA per USD**, average of the Banco Nacional de Angola (BNA) daily reference rate for 2025.

- I found no annual average published by the BNA. The figure is the simple mean, computed here, of the 247 daily values of the BNA "Taxa de Referência - MEDIO" for the US dollar from 2 January to 31 December 2025.
- The daily values come from the BNA's public rate service used by the "Taxas de Câmbio" page of bna.ao: https://www.bna.ao/service/rest/taxas/get/evolucao/taxa?numeromeses=24 (USD, mid reference rate). Saved as `BNA/bna_api_evolucao_taxa_USD_medio_24m_accessed_2026-12-22.json`. The 2025 values are extracted to `BNA/bna_usd_reference_mid_daily_2025.csv`.
- The rate was almost fixed all year: minimum 911.54, maximum 912.43. Monthly means run from 911.95 to 912.21 (912.00 from January to April).
- The selling reference rate ("Taxa de referencia - VENDA", same service with `moeda=usd&tipocambio=b`) gives the same 2025 mean. Saved as `BNA/bna_api_evolucao_taxa_USD_venda_24m_accessed_2026-12-22.json`.

## 2. Taxes on electricity in 2025

**The tariff instruments do not say whether VAT is included.**

- Decreto Executivo n.º 122/19 (tariffs in force until early June 2025) and IRSEA Despacho n.º 3133/25 (from 4 June 2025) define the bill "F" in kwanzas from formulas. Neither mentions VAT.
- Both say the tariffs incorporate the regulator's fee: "O cálculo das tarifas ... incorpora a taxa da função reguladora" (DE 122/19, art. 2.º n.º 2) and "incorpora o Custo da Função Reguladora" (Despacho 3133/25, art. 2.º n.º 2). So that fee is not an extra levy.
- I treat the tariffs as excluding VAT. This is my reading, not a published statement.

**VAT (IVA): 14%, general rate.**

- Lei n.º 7/19, de 24 de Abril, Código do Imposto sobre o Valor Acrescentado, art. 19.º: "A taxa do imposto é de 14% (catorze por cento)." Text from lex.ao, https://lex.ao/docs/assembleia-nacional/2019/lei-n-o-7-19-de-24-de-abril/, saved as `LEGAL/lexao_lei_7-19_Codigo_do_IVA.html`.
- As amended by Lei n.º 14/23, de 28 de Dezembro (first amendment of the Code), art. 19.º n.º 1 a): "14%, como taxa geral, para as importações, transmissões de bens e prestações de serviços". https://lex.ao/docs/assembleia-nacional/2023/lei-n-o-14-23-de-28-de-dezembro/, saved as `LEGAL/lexao_lei_14-23_alteracao_Codigo_do_IVA.html`. The reduced rates (7% simplified regime and hotels, 5% listed food and farm inputs, 1% Cabinda) do not cover electricity.
- Electricity is a taxable good: art. 3.º n.º 2, "a energia eléctrica, o gás, o calor, o frio e similares são considerados bens corpóreos".
- The list of exempt supplies (art. 12.º) does not include electricity.
- Electricity and water distributors may opt for the cash-accounting regime ("Regime de IVA de Caixa", art. 66.º n.º 2 in the 2019 text). This changes when VAT is paid, not the rate.

## 3. Summary for the explorer

- Household using 300 kWh/month ("BT - Doméstica Monofásica"): 10.89 AOA/kWh from 1 January to 3 June 2025, then 14.16 AOA/kWh. At 911.99 AOA/USD that is 0.0119 and 0.0155 USD/kWh before VAT; 0.0136 and 0.0177 USD/kWh with 14% VAT.
- Industry, "MT - Indústria": 9.61 AOA/kWh, then 12.49 AOA/kWh; 0.0105 and 0.0137 USD/kWh before VAT.
- Fixed charges (per kVA contracted) and demand charges (per kW) are left out (see `AGO_tariffs.csv`).
