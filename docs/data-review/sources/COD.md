# DR Congo (COD): official electricity statistics 2015-2025

**Decisions in the explorer (21 December 2026), where they differ from the text below:**

- Generation: SNEL's own plants and Busanga's deliveries, 2016-2025; ARE's compilation and the central bank's 2015 total are not used. ARE's peak is not shown (definition not stated).
- Tariff: Résidentiel 1 on three successive blocks (0.0391) and medium voltage at 400 to 1,599 kW subscribed.


Lot 5 of the Regional Power Explorer data review. All sources were accessed on 2026-12-20. Units: GWh = million kWh, MW. Calendar years throughout: SNEL, ARE and the central bank all report by calendar year.

- Saved documents are in `data-source/raw/COD/` in the repo, in subfolders ARE, SNEL, BCC, SINELAC, TAX, CAID, MIRROR_ZMB, OTHER and web.

## 1. Summary

| Block | Coverage | Source | Status |
|---|---|---|---|
| Generation, national | 2020-2025 | ARE (regulator) annual reports, latest vintage (2025 report, Tableau 7): hydro, thermal, solar | Official, but compiled from operators who report voluntarily, so coverage changes from year to year (section 2) |
| Generation, SNEL | 2016-2025 | SNEL data: ARE 2021 report annex (2016-2020) and SNEL "Indicateurs 2025" (2021-2025); hydro and thermal | Consistent utility series |
| Generation, Busanga IPP | 2021-2025 | SNEL "Indicateurs 2025", transport table | Energy injected into SNEL's grid |
| Generation, total only | 2015-2025 | Banque Centrale du Congo, "Volume de production, électricité" | Same as SNEL's production in most years; only source for 2015 |
| Capacity | 2016-2025 (SNEL); 2020-2025 (ARE, with fuel split for 2022, 2024, 2025) | SNEL; ARE | 2023 split given as percentages only |
| Balance | 2016-2025 | SNEL: production, imports, exports, transport, sales | National consumption and losses are not published |
| Trade totals | 2016-2025 | SNEL total imports and exports | No partner split from Congolese sources |
| Trade by partner | 2015-2025, partial | Mirror data from Burundi, Rwanda and Uganda (other lot 5 agents); SINELAC deliveries to SNEL | Zambia, the main supplier, has no usable partner figure |
| Peak | 2020-2022 | ARE 2022 report, "Puissance de pointe annuelle" | Definition, date and time not given |
| Tariffs 2025 | full year | SNEL tariff grid (snel.cd), which matches the arrêté of 7 March 2009 as described by ACP; ACP said in June 2024 that it was unchanged; the 2022 arrêté is recorded but was not applied | No 2025 document confirms the grid directly |
| FX and taxes | 2025 | BCC annual average 2,692.7726 CDF/USD; VAT 16 % (Ordonnance-loi 10/001) | See `COD_fx_tax.md` |

**Main finding.** Ember's solar for DR Congo is not supported by any national source. Ember shows 1,050 to 2,510 GWh for 2021-2024, against 1.1 to 3.5 GWh in ARE's corrected series.
- Ember's 2021 and 2022 solar (1,050 and 2,110 GWh) is within 2 % of the photovoltaic figures in ARE's 2022 report (1,034.5 and 2,089.7 GWh).
- Those figures were later corrected. The corrected values are about 1,000 times smaller (2021: 1,034,471,554 kWh before, 1,074,312.72 kWh after), which points to a unit error in the 2022 report.
- As a result, Ember's total generation is 0.9 to 2.3 TWh too high in 2021-2024.

## 2. Definitions

**Three generation series, with different coverage.**

1. **ARE national compilation** (`basis` = "ARE national compilation (declaring operators)").
   - ARE builds it from statistical forms that operators fill in voluntarily.
   - The 2025 report (PDF p.29-30) says the figures "reflètent uniquement les activités des opérateurs déclarants volontaires et ne sauraient, en aucun cas, être considérées comme représentatif de l'intégralité des opérateurs actifs".
   - Operators named:
     - 2022: SNEL, Virunga Energies, NURU, Bboxx, Altech, ENERKA, Sicohydro, SOCODEE, SACIM.
     - 2024: the same plus "certains auto-producteurs, et importateurs notamment dans le secteur minier".
     - 2025: SNEL, ENERKA, SACIM, CEC, Equatorial Power, CRE Seko, Vostro, Metalkol, Goshop, Bboxx, Altech and some mining self-producers. 2024 data were carried forward for NURU, SICOHYDRO, SOCODEE and VIRUNGA.
   - Thermal jumps from 7 GWh (2023) to 155 GWh (2024) and 705 GWh (2025), and solar from 3.5 GWh (2024) to 384 GWh (2025). Both jumps come from mining self-producers entering the compilation, not from new national supply alone.
   - The ARE 2024 report (PDF p.45) says: "L'évolution de la production annuelle tel que présentée dans le présent rapport 2024, corrige celles présentées dans les rapports antérieurs (2021, 2022, 2023)". So only the 2024 and 2025 vintages should be used. The superseded 2022-report figures are in the CSV under a basis marked "SUPERSEDED", for the Ember comparison only.
2. **SNEL own plants** (`basis` = "SNEL SA own plants (gross production)").
   - "Production brute", split into hydro (interconnected network and isolated network) and thermal (diesel groups). SNEL gives no fuel split for thermal, so it is labelled "Thermal".
   - SNEL's plant list (ARE 2021 report, Tableau 97, PDF p.41) names four isolated hydro centres: Tshopo, Mobayi-Mbongo, Bendera and Kilubi.
   - The other plants, in the West, South and East grids, presumably make up the "réseau interconnecté" figure. The East grid (Ruzizi I) is not physically linked to the other two.
3. **Busanga independent producer** (Sicohydro, 240 MW, Lualaba).
   - The SNEL transport table shows the energy it injects into SNEL's grid: 220.5 GWh in 2021 rising to 1,844.9 GWh in 2024.
   - This is energy received by the grid, not gross generation. It is not part of SNEL's own production.

**Central bank series.** BCC's "Electricité, 1000 Mwh" matches SNEL's gross production to the GWh in 2018, 2020 and 2023. It is within 1.1 % in the other years of 2016-2025. Values for 2016-2019 (in the 2021 edition), 2024 and 2025 are marked provisional. It is used here only for 2015 and as a cross-check.

**Not covered by any series.**
- Mining self-producers that do not report to ARE.
- Small private mini-grids outside ARE's list.
- Solar home systems: ARE counts some kits; 6.5 MWc in 2025.
- Imports by mining companies under their own licences. The IFRI note (2025) says these cover about 20 % of mining consumption, from ZESCO and CEC (Zambia). The Zambian regulator lists supply agreements such as ZESCO-ENPower Trading DRC (350 MW) and CEC-CEC DRC (35 MW) (ERB Energy Sector Report 2023, PDF p.97-98).

**Ruzizi II (SINELAC).**
- The plant "installée sur la rivière Ruzizi à cheval entre le Rwanda et la RDC" is owned by the three CEPGL states. SINELAC sells its output to SNEL, EUCL (Rwanda) and REGIDESO (Burundi).
- Neither SNEL nor ARE counts it as Congolese generation. Its output is listed separately (`basis` = "Ruzizi II (SINELAC ...)"), and SNEL's share appears in the trade file as source_type "other".

**Capacity.**
- "Puissance installée" for the year. Neither SNEL nor ARE gives a reference date.
- ARE warns that many listed plants are stopped or abandoned, so installed capacity overstates what can run. ARE's "puissance disponible" was 2,808.6 MW in 2025 against 4,024.6 MW installed.

**Balance.**
- SNEL publishes production, imports, exports, energy received and delivered by the transport network, transport efficiency, and sales by segment.
- It does not publish national consumption or total losses.
- `COD_balance.csv` uses generation = SNEL gross production + Busanga injections (sum computed here; Busanga from 2021).
- consumption = generation + imports - exports, computed here to match the explorer's definition.
- losses are left empty. Transport efficiency and sales are given in the source text.

**Trade.**
- SNEL publishes total imports, split into "secteur interconnecté" and "secteur isolé", and total exports. It gives no partner split.
- Imports come mainly from Zambia to the Katanga (South) grid, plus small flows in the East (Rwanda, Uganda).
- Exports go to Burundi and Rwanda from Ruzizi I. IFRI, citing SNEL's 2022 annual report, also names Congo-Brazzaville, Zimbabwe and South Africa.

**Peak.**
- ARE 2022 report, Tableau 7, "Puissance de pointe annuelle (MW)", 2020-2022.
- No date, time or definition is given. DR Congo has three separate SNEL grids (West, South, East) and isolated centres, so a single national figure is probably a sum of non-simultaneous peaks. This is not stated.
- The 2023-2025 reports do not repeat it.

## 3. Sources

All accessed 2026-12-20. Paths are relative to `data-source/raw/COD/`.

### 3.1 ARE (Autorité de Régulation du secteur de l'Électricité)

Website https://are.gouv.cd; annual reports listed at https://are.gouv.cd/category/rapports/.

- **Rapport Annuel 2025** (posted 20 Aug 2026). https://are.gouv.cd/download/rapport-annuel-2025/ (WP Download Manager file, wpdmdl=10478). Saved as `ARE/ARE_Rapport_annuel_2025.pdf` (104 p.).
  - Coverage statement: PDF p.29-30 (printed p.25-26).
  - Tableau 4 (installed capacity by province and source): PDF p.31 (printed p.27).
  - Tableau 5 (capacity by source): PDF p.32 (printed p.28).
  - Tableau 6 (installed and available capacity 2020-2025): PDF p.33 (printed p.29).
  - Tableau 6 (capacity, available capacity, production, load factor 2020-2025, image): PDF p.35 (printed p.31).
  - **Tableau 7 "Production annuelle Vs Mix énergétique" 2020-2025 (image table): PDF p.36 (printed p.32).**
  - The same values are on https://are.gouv.cd/indicateurs-du-secteur-de-lelectricite/ (saved as `web/are_indicateurs-du-secteur-de-lelectricite_2026-12-20.html`).
- **Rapport Annuel 2024**. https://are.gouv.cd/wp-content/uploads/2025/03/ARE-RAP-2024-RAPPORT-ANNUEL-2024-VF-2.pdf. Saved as `ARE/ARE-RAP-2024-RAPPORT-ANNUEL-2024-VF-2.pdf` (154 p.).
  - Tableau 4: PDF p.39.
  - Tableau 5: PDF p.40.
  - Tableau 7 (installed, available, production 2020-2024): PDF p.42.
  - Tableaux 7A-7C (solar production and capacity 2020-2024): PDF p.44.
  - Figure 8 and correction note: PDF p.45.
  - Printed page numbers equal PDF page numbers.
- **Rapport Annuel 2023**. https://are.gouv.cd/download/rapport-annuel-2023/ (wpdmdl=8705). Saved as `ARE/ARE_Rapport_annuel_2023.pdf` (142 p.).
  - Capacity text and Tableau 2: PDF p.18.
  - Imports 1,497.11 GWh: PDF p.19.
  - Tableau 16: PDF p.81.
  - Tableau 21 (renewables 14,296.98, fossil 6.84, imports 1,497.11, total available 15,800.93 GWh): PDF p.86.
  - Its production totals are superseded.
- **Rapport Annuel 2022** (May 2023). https://are.gouv.cd/wp-content/uploads/2023/05/ARE-RAP-2022-RAPPORT-ANNUEL-2022-6.pdf. Saved as `ARE/ARE-RAP-2022-RAPPORT-ANNUEL-2022-6.pdf` (103 p.).
  - Operators covered: PDF p.34.
  - Tableau 4: PDF p.34 (printed p.33).
  - Tableau 5: PDF p.35 (printed p.34).
  - **Tableau 7, installed, available and peak 2020-2022: PDF p.38 (printed p.37).**
  - Tableau 8, production mix 2020-2022 in kWh (superseded): PDF p.43 (printed p.42).
- **Rapport Annuel 2021**. https://are.gouv.cd/wp-content/uploads/2023/02/ARE-RAP-2021-RAPPORT-ANNUEL-2021.pdf. Saved as `ARE/ARE-RAP-2021-RAPPORT-ANNUEL-2021.pdf` (45 p.).
  - **Annexe 1 "Résultats des activités de SNEL SA en 2020" (image tables, SNEL data 2016-2020):**
    - Tableau 1 production, Tableau 2 imports, Tableau 3 transport (with exports), Tableau 4 distribution: PDF p.39.
    - Tableau 5 sales, Tableau 7 production vs imports: PDF p.40.
    - Tableau 8 and Tableau 97, plant list 2019-2020: PDF p.41.
  - Printed page numbers equal PDF page numbers.
- **Rapport Annuel 2020**. Saved as `ARE/ARE-RAP-2020-RAPPORT-ANNUEL-2020.pdf`. No energy data.
- **"Overview of the Electricity Sector and Impact of ARE ... 2020 to 2022"** (IEEE PES/IAS PowerAfrica 2023 paper, ARE authors). Saved as `ARE/ARE_Overview_electricity_sector_2020-2022_IEEE_PowerAfrica_2023.pdf`. It repeats the superseded 2022 totals.
- **Arrêté interministériel n°038/CAB/MIN/ECONAT/NKK/2022 et n°060/CAB-MIN/RHE/OMM/22 du 05/11/2022**, on SNEL's producer, network-access and final-consumer tariffs.
  - Scanned, 18 p. https://are.gouv.cd/download/arrete-interminist-tarifs-snel-2022/ (file https://are.gouv.cd/wp-content/uploads/2026/08/ARRETE-INTERMINIST-TARIFS-SNEL-2022.pdf). Saved as `ARE/ARRETE_INTERMINIST_TARIFS_SNEL_2022.pdf`.
  - Article 1: p.2. Tableau 1: p.3. HT: p.4. MT: p.6-13. BT categories: p.14. BT schedules: p.15-17. Signature and entry into force: p.18.

### 3.2 SNEL SA

- **"Indicateurs de performance 2025: Évolution des chiffres clés au 31 décembre 2025"** (6 p., no printed page numbers). Served at https://www.snel.cd/view-indicators-2025-pdf, embedded in https://www.snel.cd/indicateurs-2025. Saved as `SNEL/SNEL_indicateurs_2025_chiffres_cles_31dec2025.pdf`.
  - Production 2021-2025: p.1.
  - Imports and transport (including Busanga and exports): p.2.
  - Distribution: p.3.
  - Sales by segment: p.4.
- **SNEL home page tariff modals**, "Grilles tarifaires Basse Tension (BT)" and "Moyenne Tension (MT)". https://www.snel.cd, saved as `web/snel_home_2026-12-20.html`. Also saved: the production and commercialisation pages (`web/snel_production_2026-12-20.html`, `web/snel_commercialisation_2026-12-20.html`).

### 3.3 Banque Centrale du Congo (BCC)

- **Condensé hebdomadaire d'informations statistiques n°50-2026** (2ème semaine décembre 2026). https://resources.bcc.cd/publications/condense-informations-statistiques/condense_hebdomadaire_d_informations_statistiques_ndeg_50-2026_2eme_semaine_decembre.pdf. Saved in `BCC/`.
  - Tableau I.1 "Volume de production", row "Electricité, 1000 Mwh", 2020-2026: PDF p.10 (printed p.1).
  - Tableau IV.3 exchange rates, 2025 annual average: PDF p.29 (printed p.20).
- **Condensé d'informations statistiques n°01-2026** (1ère semaine janvier 2026). https://resources.bcc.cd/publications/condense-informations-statistiques/condense_dinformations_statistiques_ndeg_01-2026_1ere_semaine_janvier_2026.pdf. Saved in `BCC/`.
  - 2025 monthly exchange rates: PDF p.29.
  - Volume de production: PDF p.10 (2025 provisional to end-November).
- **Condensé d'informations statistiques n°04** (listed at https://www.bcc.cd/statistiques/condense-informations-statistiques/2021-02-03). https://resources.bcc.cd/publications/condense-informations-statistiques/condense_dinformations_statistiques_ndeg_04.pdf. Saved as `BCC/condense_dinformations_statistiques_ndeg_04_2021-02-03.pdf`.
  - Tableau I.1, electricity 2013-2019: PDF p.10.

### 3.4 SINELAC (Ruzizi II)

- **"Rapport annuel d'activités, Exercice 2025"** (Bukavu, March 2026, approved). https://sinelac.org/wp-content/uploads/RAPPORT-ANNUEL-DACTIVITES-DE-2025-APPROUVE.pdf. Saved in `SINELAC/`.
  - Table "Evolution de la production de la centrale Ruzizi II et répartition pour 20 dernières années", 2006-2025: PDF p.35 (printed p.34).
  - The 2024 and 2023 reports are also saved in `SINELAC/`.

### 3.5 Mirror data (other lot 5 agents)


- Burundi, REGIDESO imports from SNEL (Ruzizi I): INSBU, REGIDESO and AREEN documents.
- Rwanda, imports from SNEL (Rusizi I) and exports to Goma and Kamanyola: RURA 2015; NISR Statistical Yearbooks 2020, 2023, 2025.
- Uganda, UETCL sales to SNEL: ERA ESI Performance Reports 2019, 2023, 2024.

### 3.6 Taxes, tariffs context and press

- **VAT.** Ordonnance-loi n°10/001 du 20 août 2010, Journal officiel numéro spécial, 27 décembre 2010. Internet Archive copy of http://leganet.cd/Legislation/JO/2010/JOS.27.12.2010.pdf, saved as `TAX/leganet_JOS.27.12.2010.pdf`.
  - Art. 6: PDF p.7.
  - Art. 15-18, exemptions: PDF p.10-14.
  - Art. 35, rate: PDF p.21.
  - Art. 78, entry into force: PDF p.32.
  - Ordonnance-loi n°001/2012 du 21 septembre 2012 (amendments): `TAX/leganet_OL.001.2012.21.09.2012.pdf`.
- **ACP** (Agence Congolaise de Presse, state news agency), "Energie : les tarifs de l'énergie électrique demeurent inchangés en devise", 4 June 2024. https://acp.cd/economie/energie-les-tarifs-de-lenergie-electrique-demeurent-inchanges-en-devise/, saved as `web/acp_tarifs_inchanges_en_devise_2024-06-04.html`.
- **Mediacongo**, "SNEL : Lusinde instaure son RAM", 5 January 2024. Press source on taxes on bills. Saved in `web/`.
- **IFRI**, B. Cussaguet, "Perspectives du secteur électrique en RDC" (April 2025). https://ifri.org/sites/default/files/2025-04/ifri_cussaguet_secteur_electrique_rdc_2025.pdf, saved as `OTHER/ifri_cussaguet_secteur_electrique_rdc_2025.pdf`. A think tank, used for context only:
  - export partners, citing SNEL's 2022 annual report;
  - mining imports, about 20 % of mining consumption;
  - Busanga makes 70 MW available to SNEL.

## 4. The series

### 4.1 Generation (GWh)

| Year | ARE national: hydro | ARE: thermal | ARE: solar | ARE: total | SNEL own: hydro | SNEL: thermal | SNEL: total | Busanga IPP (injected) | BCC total |
|---|---|---|---|---|---|---|---|---|---|
| 2015 | | | | | | | | | 8,930 |
| 2016 | | | | | 8,879.45 | 9.64 | 8,889.09 | | 8,891 (p) |
| 2017 | | | | | 9,443.88 | 6.32 | 9,450.20 | | 9,410 (p) |
| 2018 | | | | | 10,516.22 | 6.63 | 10,561.35 * | | 10,561 (p) |
| 2019 | | | | | 11,482.61 | 8.49 | 11,491.10 | | 11,448 (p) |
| 2020 | 12,452.94 | 7.006 | 0.25 | 12,460.2 | 12,389.82 | 7.00 | 12,396.82 | | 12,397 |
| 2021 | 13,131.04 | 2.692 | 1.074 | 13,134.8 | 13,033.20 | 2.70 | 13,035.90 | 220.52 | 13,148 |
| 2022 | 13,191.91 | 5.551 | 1.9 | 13,199.36 | 13,056.88 | 5.55 | 13,062.43 | 1,331.11 | 13,088 |
| 2023 | 13,312.76 | 6.840 | 2.72 | 13,322.3 | 13,520.38 | 6.17 | 13,526.55 | 1,551.30 | 13,527 |
| 2024 | 13,467.15 | 154.72 | 3.54 | 13,625.42 | 13,317.60 | 13.63 | 13,331.23 | 1,844.88 | 13,470 (p) |
| 2025 | 15,362.19 | 705.02 | 384.09 | 16,451.31 | 12,696.76 | 15.58 | 12,712.35 | 1,476.45 | 12,788 (p) |

\* Printed total; hydro + thermal = 10,522.85.

- Ruzizi II gross output (SINELAC), for reference: 207.6 GWh (2015) to 241.0 GWh (2024) and 218.6 GWh (2025).
- Superseded ARE figures (2022 report, Tableau 8):
  - totals 12,460.2 (2020), 14,168.2 (2021), 15,287.2 (2022) GWh;
  - photovoltaic 0.25, 1,034.5 and 2,089.7 GWh.

### 4.2 Capacity (MW)

| Year | SNEL hydro | SNEL thermal | SNEL total | ARE hydro | ARE thermal | ARE solar (MWc) | ARE total |
|---|---|---|---|---|---|---|---|
| 2016 | 2,426.94 | 28.48 | 2,455.42 | | | | |
| 2017 | 2,426.94 | 29.49 | 2,456.43 | | | | |
| 2018 | 2,576.94 | 31.52 | 2,608.46 | | | | |
| 2019 | 2,576.94 | 31.84 | 2,608.78 | | | | |
| 2020 | 2,576.94 | 31.84 | 2,608.78 | | | 0.03 | 2,972.19 |
| 2021 | 2,585.94 | 37.70 | 2,623.64 | | | 0.12 | 2,978.05 |
| 2022 | 2,585.94 | 39.39 | 2,625.33 | 2,901.652 | 75.574 | 3.495 | 2,980.721 |
| 2023 | 2,585.94 | 43.03 | 2,628.97 | 3,157.57 | 81.30 thermal and solar together ("Other" in the CSV; total minus hydro) | 3.85 | 3,238.87 |
| 2024 | 2,585.94 | 43.18 | 2,629.12 | 3,216.4 | 421.4 | 8.7 | 3,646.5 |
| 2025 | 2,585.94 | 43.88 | 2,629.82 | 3,419.53 | 427.21 | 177.84 | 4,024.58 |

SNEL plants in 2020 (ARE 2021 report, Tableau 97):
- West: Inga 1 351, Inga 2 1,424, Zongo 1 75, Zongo 2 150, Sanga 12 MW.
- South: Nseke 260, Nzilo 108, M'Sha 67.8, Koni 42.12 MW.
- East: Ruzizi 1 29.8 MW.
- Isolated: Tshopo 19.65, Mobayi-Mbongo 11.367, Bendera 17.2, Kilubi 9 MW.

### 4.3 Balance, SNEL system (GWh)

| Year | Generation (SNEL + Busanga) | Imports | Exports | Consumption (computed) | SNEL sales | Transport efficiency |
|---|---|---|---|---|---|---|
| 2016 | 8,889.09 | 778.39 | 50.24 | 9,617.24 | 6,951.2 | 91.03 % |
| 2017 | 9,450.20 | 806.37 | 45.40 | 10,211.17 | 7,226.1 | 93.72 % |
| 2018 | 10,561.35 | 828.82 | 74.66 | 11,315.51 | 7,606.9 | 93.80 % |
| 2019 | 11,491.10 | 1,004.97 | 68.62 | 12,427.45 | 8,726.6 | 91.78 % |
| 2020 | 12,396.82 | 1,189.29 | 50.11 | 13,536.00 | 9,652.4 | 91.78 % |
| 2021 | 13,256.42 | 1,475.99 | 50.10 | 14,682.31 | 10,325.2 | 92.87 % |
| 2022 | 14,393.54 | 1,666.06 | 50.66 | 16,008.94 | 10,395.6 | 93.04 % |
| 2023 | 15,077.85 | 1,521.34 | 52.35 | 16,546.84 | 10,412.8 | 92.29 % |
| 2024 | 15,176.11 | 1,934.76 | 37.97 | 17,072.90 | 9,774.5 | 92.91 % |
| 2025 | 14,188.80 | 2,753.90 | 57.49 | 16,885.21 | 8,811.6 | 91.96 % |

- SNEL sales are 52 to 72 % of the computed consumption, and the share falls after 2021. The gap includes network losses, own use and unbilled energy. SNEL does not publish them as a single figure.
- From 2021 the gap may also include Busanga energy delivered to its owner's mine. SNEL does not say whether it sells that energy or only carries it.
- Sales include HT sales of imported energy: 1,580.9 GWh in 2021, falling to 716.6 GWh in 2025.

### 4.4 Trade (GWh)

- National totals (SNEL) are in 4.3.
- Partner rows in `COD_trade.csv`:
  - DR Congo exports to Burundi (mirror): 20.7 (2015) to 8.3 (2025).
  - Exports to Rwanda (mirror): 19.7 to 26.7 in 2015-2023, 0.0 in 2024.
  - Imports from Rwanda (Goma, Kamanyola, mirror): 0 to 4.0.
  - Imports from Uganda (mirror): 1.8 to 2.8.
  - SINELAC Ruzizi II deliveries to SNEL: 47.0 to 89.5.
- Burundi + Rwanda mirror exports (38 to 45 GWh a year in 2015 and 2017-2023) are a little below SNEL's total exports (45 to 75 GWh in 2016-2023). In 2024 they are much lower: 13.7 against SNEL's 37.97.
- Imports from Zambia, the bulk of the 0.8 to 2.8 TWh, have no partner figure.

### 4.5 Peak

2020: 1,782.19 MW; 2021: 1,901.93 MW; 2022: 1,912.08 MW (ARE). No later year is published.

### 4.6 Tariffs 2025 (USD/kWh, billed in CDF at the BCC rate)

**Households, BT Résidentiel 1** (metered), 4th adjustment of the 2009 grid:
- 1-100 kWh/month: 0.0388.
- 101-200: 0.0394, as printed.
- 201-300: 0.0390.
- 301-400: 0.0386.
- Average reference price 0.039.
- Résidentiel 2 starts at 0.0888. The social flat rate is 2.65 USD per 100 kWh.

**Industry, MT force motrice (binôme).** Energy term (Terme B) by subscribed power:
- 0.0897 (0-99), 0.0805 (100-399), 0.0735 (400-1,599), 0.0678 (1,600-3,999), 0.0632 (4,000 and more).
- Demand term (Terme A) 4.57 to 6.01. Meter rental 30.69 USD/month.
- Average reference price 0.098.

**HT contracts:** 0.0435 to 0.0569 (ACP).

**The 2022 arrêté** would have raised Résidentiel 1 in four semi-annual steps to 0.0440 (West), 0.0465 (South) and 0.0850 (East). ACP said in June 2024 that SNEL had not changed its tariffs since 2009, and SNEL's site still shows the 2009 grid.

## 5. Comparison with the explorer (Ember) and EAPP

The explorer has no COD trade file. The EAPP Secretariat flows used for other members (`eapp_interconnections.csv`) contain no DR Congo line. The EAPP Power Balance Statement 2023 says DRC West and South are not connected to EAPP. Only DRC East links to Rwanda and Burundi (3.5 to 12 MW lines).

### 5.1 Total generation (GWh)

| Year | Ember | ARE latest | SNEL + Busanga | BCC | Ember minus ARE | Ember minus SNEL + Busanga |
|---|---|---|---|---|---|---|
| 2015 | 8,840 | | | 8,930 | | |
| 2016 | 9,020 | | 8,889.09 | 8,891 | | +130.9 |
| 2017 | 9,420 | | 9,450.20 | 9,410 | | -30.2 |
| 2018 | 10,460 | | 10,561.35 | 10,561 | | -101.4 |
| 2019 | 11,790 | | 11,491.10 | 11,448 | | +298.9 |
| 2020 | 12,490 | 12,460.2 | 12,396.82 | 12,397 | +29.8 | +93.2 |
| 2021 | 14,190 | 13,134.8 | 13,256.42 | 13,148 | +1,055.2 | +933.6 |
| 2022 | 15,310 | 13,199.36 | 14,393.54 | 13,088 | +2,110.6 | +916.5 |
| 2023 | 15,630 | 13,322.3 | 15,077.85 | 13,527 | +2,307.7 | +552.2 |
| 2024 | 15,920 | 13,625.42 | 15,176.11 | 13,470 | +2,294.6 | +743.9 |
| 2025 | not in explorer | 16,451.31 | 14,188.80 | 12,788 | | |

**2015-2020: Ember is within 3 % of SNEL and BCC.** Ember's hydro for 2020-2022 (12,450, 13,130, 13,190) equals ARE's hydro (12,452.94, 13,131.04, 13,191.91) after rounding. So Ember follows ARE for hydro. That series apparently leaves out Busanga in 2021-2024 (see 6.3).

**Solar, 2021-2024, has no national support.**
- Ember: 1,050, 2,110, 2,200, 2,510 GWh.
- ARE corrected: 1.074, 1.9, 2.72, 3.54 GWh.
- ARE's superseded 2022 report: 1,034.5 (2021) and 2,089.7 (2022) GWh. Ember's figures are within 1.5 % and 1 % of these.
- The corrected values are about one thousandth of the superseded ones, so the superseded figures look like a Wh/kWh unit error.
- No national source supports Ember's 2023 and 2024 solar values.
- National installed solar was 3.85 MWc (2023) and 8.7 MWc (2024). These could not produce 2 TWh.

**Thermal.**
- Ember: 10 GWh (2015-2020), 0 from 2021.
- SNEL thermal: 6.3 to 15.6 GWh.
- ARE thermal: 154.7 GWh in 2024 and 705.0 GWh in 2025, mining self-producers.

**Bioenergy.** Ember's 10 GWh a year (2017-2024) has no national source.

### 5.2 Imports and demand (GWh)

| Year | Ember net imports (demand minus generation) | SNEL imports minus exports | Difference | Ember demand | SNEL-system consumption (computed) | Difference |
|---|---|---|---|---|---|---|
| 2015 | 1,060 | | | 9,900 | | |
| 2016 | 710 | 728.15 | -18.2 | 9,730 | 9,617.24 | +112.8 |
| 2017 | 730 | 760.97 | -31.0 | 10,150 | 10,211.17 | -61.2 |
| 2018 | 730 | 754.16 | -24.2 | 11,190 | 11,315.51 | -125.5 |
| 2019 | 920 | 936.35 | -16.4 | 12,710 | 12,427.45 | +282.6 |
| 2020 | 1,140 | 1,139.18 | +0.8 | 13,630 | 13,536.00 | +94.0 |
| 2021 | 1,410 | 1,425.89 | -15.9 | 15,600 | 14,682.31 | +917.7 |
| 2022 | 1,330 | 1,615.40 | -285.4 | 16,640 | 16,008.94 | +631.1 |
| 2023 | 1,440 | 1,468.99 | -29.0 | 17,070 | 16,546.84 | +523.2 |
| 2024 | 1,440 | 1,896.79 | -456.8 | 17,360 | 17,072.90 | +287.1 |

- Ember's net imports match SNEL's within 31 GWh in every year except 2022 (-285) and 2024 (-457). In those two years SNEL's imports rose (1,666 and 1,935 GWh). Ember seems not to have caught the rise.
- Ember's demand 2021-2024 is 0.3 to 0.9 TWh above the SNEL-system value. Two errors in opposite directions explain this: Ember adds about 1 to 2.5 TWh of unsupported solar and leaves out Busanga (0.2 to 1.8 TWh).

### 5.3 Capacity (MW)

| Year | Ember total | ARE total | Ember hydro | ARE hydro | Ember thermal | ARE thermal | Ember solar | ARE solar |
|---|---|---|---|---|---|---|---|---|
| 2020 | 2,650 | 2,972.19 | 2,610 | | 30 | | 10 | 0.03 |
| 2021 | 2,660 | 2,978.05 | 2,610 | | 30 | | 20 | 0.12 |
| 2022 | 3,030 | 2,980.72 | 2,930 | 2,901.65 | 80 | 75.57 | 20 | 3.50 |
| 2023 | 3,290 | 3,238.87 | 3,190 | 3,157.57 | 80 | n/a | 20 | 3.85 |
| 2024 | 3,700 | 3,646.5 | 3,250 | 3,216.4 | 420 | 421.4 | 30 | 8.7 |

- Ember's 2022-2024 capacity follows ARE closely: hydro about 30 MW higher, thermal the same.
- Ember's solar (20 to 30 MW) is 2 to 6 times ARE's.
- Before 2022, Ember's hydro (2,420 to 2,610 MW) is close to SNEL's own hydro (2,427 to 2,586 MW). ARE's totals for 2020-2021 are about 320 MW higher.

### 5.4 Tariffs

- The explorer shows res 0.07 and ind 0.055 USD/kWh, marked "approximate, verify".
- SNEL's published residential rate at 300 kWh is 0.039 USD/kWh before VAT, or 0.045 with 16 % VAT.
- For industry, MT force motrice energy rates are 0.063 to 0.090 USD/kWh (average binôme 0.098), and HT contracts 0.0435 to 0.0569.

## 6. Open doubts

1. **Which national series to use.**
   - ARE is the only national compilation. But its coverage changes every year, and its 2023 hydro (13,312.76) is below SNEL's own hydro (13,520.38).
   - SNEL + Busanga is consistent for 2016-2025 but leaves out self-producers and private operators. Virunga Energies alone produced 43.6 GWh in 2021 (ARE 2021 report, Annexe 3).
   - My suggestion is SNEL + Busanga for the 2016-2025 time series, with ARE shown for 2020-2025 as the regulator's national figure. The choice is for the reviewers.
2. **Busanga in ARE's figures.**
   - ARE's hydro for 2021, 2022 and 2024 is only 98 to 150 GWh above SNEL's own hydro, and in 2023 it is 208 GWh below. Busanga injected 220 to 1,845 GWh in those years. So ARE's hydro and SNEL's figures cannot both include Busanga.
   - ARE's capacity, however, appears to include it from 2023 or 2024: Lualaba hydro rose from 374.5 MW (2022) to 617.7 MW (2024).
   - In 2025, ARE hydro is 2,665 GWh above SNEL's, so it probably includes Busanga and mining plants. Not confirmed.
3. **2015.** Only the BCC total (8,930 GWh) is available. SNEL's 2015 and 2016 annual reports are on the ESMAP RISE library, which returned HTTP 403, and the Internet Archive has no copy. So 2015 imports, exports and the hydro/thermal split are missing.
4. **SNEL inconsistencies.**
   - The 2018 total (10,561.35) exceeds hydro + thermal (10,522.85) by 38.5 GWh. BCC also prints 10,561.
   - The 2023 import in the transport table is printed 497.11. The import table and the column total show 1,497.11.
   - The 2024 import is 1,934.76 in the import table and 1,962.43 + isolated in the transport table (difference 51.9 GWh). The import table is used.
5. **ARE capacity 2020.** 2,972.19 MW in tables, but 3,212.19 MW in the 2022 report text (PDF p.39) and the 2023 report chart (PDF p.18).
6. **Peak.**
   - The definition is not stated, and the figure is probably a sum of peaks of separate grids.
   - The EAPP Power Balance Statement 2023 uses 2023 starting points of 2,066 MW (DRC West) and 232 MW (DRC East) for its projections. These are planning figures, not measured peaks, so they are not used.
7. **Tariffs in 2025.**
   - The sources for the 2009 grid are SNEL's website (accessed December 2026) and ACP (June 2024). Neither is a 2025 document, and the 2009 arrêté itself was not found.
   - Whether the 2022 arrêté's adjustments were ever applied is not confirmed either way for 2025.
   - The SNEL grid's tranche header reads "TRANCHES HEURES/MOIS", while the values are clearly kWh ranges. Whether the tranches apply to successive slices or to the whole consumption is not stated.
   - The 101-200 kWh rate (0.0394) is higher than the 1-100 rate (0.0388), while every earlier adjustment column decreases with the tranche. It may be a typo.
   - The criterion between Résidentiel 1 and 2 in the 2009 grid is not stated. The 2022 arrêté defines Résidentiel 1 as 101-500 kWh/month.
   - The MT "Terme A" is labelled USD/kWh but is most likely USD/kW per month.
8. **VAT on SNEL bills.** VAT treatment comes only from the press (16 % VAT and 1 % urban tax on BT bills). The 3 % consumption tax is reported to apply to HT mining customers only.
9. **Partner split of imports.** No Congolese source splits SNEL's imports by country. Zambia's regulator publishes only ZESCO's total exports (3,661 GWh in 2023), not by destination. Imports by mining companies under their own licences are outside SNEL's figures and are not published anywhere I found.
10. **Ruzizi II.** SNEL does not say whether its SINELAC deliveries (47 to 89 GWh) are counted in its imports. Ember's treatment of Ruzizi II is unknown.

## 7. Sources tried without result

- **SNEL annual reports**:
  - 2015 and 2016 on rise.esmap.org: HTTP 403 for Python, PowerShell and WebFetch; no Internet Archive copy.
  - 2022 and 2023 (cited by IFRI): not found online. snel.cd has no reports page, only the 2025 indicators file.
- **INS (Institut National de la Statistique)**: ins.cd does not resolve, and ins-rdc.org returned HTTP 403. No Annuaire statistique was reached.
- **Ministère des Ressources Hydrauliques et Électricité** (mrhe.gouv.cd): the electricity page has potential figures only, no statistics (saved as `web/mrhe_electricite_2026-12-20.html`).
- **ARE "Avis sur les tarifs"** page: it lists only five Sky Power producer-tariff opinions. No SNEL tariff decision for 2023-2025.
- **CAID (Primature), "Importation et exportation de l'énergie électrique des territoires et villes frontaliers"** (October 2023), saved as `CAID/IMPORT_EXPORT_ELECTRIQUE.pdf`. It names border points and partner countries but gives no volumes, and some statements conflict with other sources.
- **Zambia ERB** Energy Sector Reports 2021 and 2023 and Statistical Bulletin 2023 (saved in `MIRROR_ZMB/`). They give ZESCO total exports and imports only, not exports to DR Congo.
- **EAPP** quarterly bulletins and Power Balance Statement 2023 (already in `data-source/raw/EAPP/`). They contain no DR Congo flow statistics. Bulletin 6 reports only the Rwanda-Ruzizi II exchange for April-June 2023.
- **BCC annual reports** were not searched: the weekly condensé already gives the electricity series and the exchange rate.
- **The DGI VAT note** (dgi.webmodev.com): TLS error.
- **The leganet.cd originals**: certificate error. Internet Archive copies were used.

## Exchange rate and taxes (tariff)


All sources accessed 2026-12-20. Saved copies are under `data-source/raw/COD/` in the repo.

## 1. Exchange rate, calendar 2025

**2,692.7726 CDF per USD**, average for 2025.

- Source: Banque Centrale du Congo (BCC), "Condensé hebdomadaire d'informations statistiques n°50-2026, 2ème semaine décembre", Tableau IV.3 "Évolution des cours de change opérationnels (USD/CDF)", row "2025, Moyenne annuelle", column "Cours indicatif", PDF p.29 (printed p.20).
  - URL: https://resources.bcc.cd/publications/condense-informations-statistiques/condense_hebdomadaire_d_informations_statistiques_ndeg_50-2026_2eme_semaine_decembre.pdf (listed on https://www.bcc.cd/statistiques/condense-informations-statistiques/2026-12-16).
  - Saved as `BCC/condense_hebdomadaire_d_informations_statistiques_ndeg_50-2026_2eme_semaine_decembre.pdf`.
- Cross-check: the same BCC table in "Condensé d'informations statistiques n°01-2026, 1ère semaine janvier 2026" (PDF p.29) gives the 2025 monthly averages ("Moyenne mensuelle", cours indicatif). Saved as `BCC/condense_dinformations_statistiques_ndeg_01-2026_1ere_semaine_janvier_2026.pdf`.

| Month 2025 | CDF per USD |
|---|---|
| January | 2,837.8284 |
| February | 2,852.5276 |
| March | 2,859.2882 |
| April | 2,856.8123 |
| May | 2,853.8220 |
| June | 2,864.4565 |
| July | 2,873.1203 |
| August | 2,866.0616 |
| September | 2,770.3124 |
| October | 2,274.0302 |
| November | 2,190.3176 |
| December | 2,214.6947 |

- The mean of these twelve monthly averages, computed here, is 2,692.7727. It matches the published annual average.
- The franc appreciated sharply from September 2025 (about 2,850 to about 2,200 per USD). A single annual average therefore hides a 23 % move within the year.
- Same table: 2024 average 2,803.9020 CDF per USD.

**The exchange rate barely matters for SNEL tariffs.** They are set in US dollars and billed in francs at the BCC rate. Sources: arrêté ministériel of 7 March 2009 as quoted by ACP (4 June 2024); and Article 1 of Arrêté interministériel n°038/CAB/MIN/ECONAT/NKK/2022 et n°060/CAB-MIN/RHE/OMM/22 du 05/11/2022: "fixés en dollars américain payable en francs congolais au taux de la Banque Centrale du Congo".

## 2. Taxes on electricity in 2025

### VAT: 16 %

- Ordonnance-loi n°10/001 du 20 août 2010 portant institution de la taxe sur la valeur ajoutée, Journal officiel de la RDC, numéro spécial, 27 décembre 2010:
  - Article 6: supplies of "eau, d'électricité, de gaz, d'énergie thermique et des biens similaires" are deliveries of goods, so they are taxable.
  - Article 35: "Le taux de la taxe sur la valeur ajoutée est fixé à 16 %". The rate is 0 % for exports.
  - Article 78: in force within eighteen months of signature. VAT applies from 2012.
  - The exemption lists (Articles 15 to 18) do not mention electricity.
- Text read in the leganet.cd copy: http://leganet.cd/Legislation/JO/2010/JOS.27.12.2010.pdf. The site's certificate failed, so the file came from the Internet Archive: https://web.archive.org/web/20240330111559/http://leganet.cd/Legislation/JO/2010/JOS.27.12.2010.pdf. Saved as `TAX/leganet_JOS.27.12.2010.pdf`.
- Amended by Ordonnance-loi n°001/2012 du 21 septembre 2012 (Internet Archive copy saved as `TAX/leganet_OL.001.2012.21.09.2012.pdf`). The amendment keeps electricity among taxable supplies (PDF p.2). It contains no new rate for electricity.
- Not checked: later Finance Laws. A DGI note mentions a reduced 8 % rate for some products; I did not find whether it covers electricity. The DGI file (https://dgi.webmodev.com/wp-content/uploads/2025/10/TVA-CORRIGE.pdf) failed with a TLS error.

### Are SNEL's tariffs before or after VAT?

- **Not stated.** No tax is mentioned in the SNEL tariff grid on snel.cd, in the 2022 arrêté or in the ACP article.
- The grid in force comes from a 2009 arrêté, which predates VAT (2012). So the grid values are most likely before VAT.
- One press report supports this. Mediacongo, "SNEL : Lusinde instaure son RAM", 5 January 2024 (https://www.mediacongo.net/article-actualite-131539_snel_lusinde_instaure_son_ram.html; saved as `web/mediacongo_131539_snel_lusinde_instaure_son_ram.html`): "dans la facture basse tension (foyers, ménages, etc.,), une TVA a été déjà incorporée au taux de 16%, une taxe urbaine (éclairage public) de 1%".
- This is a press source, not a legal text.

### Other levies

- **Urban tax (public lighting), 1 %**, on low-voltage bills. Source: the same Mediacongo article. The legal act was not found.
- **Electricity consumption tax, 3 %.** It rests on Arrêté interministériel n°001/CAB/MIN/RHE/OMM/22 et n°011/CAB/MIN/FINANCES/2022 du 08 avril 2022 portant fixation des taux des droits, taxes et redevances à percevoir à l'initiative du Ministère des Ressources Hydrauliques et Électricité. The 2022 tariff arrêté cites it in its preamble.
  - Mediacongo (5 January 2024) reports that SNEL started billing it in January 2024.
  - According to SNEL as quoted by the press (deskeco.com), only 55 high-voltage mining customers pay it.
  - I did not read the arrêté itself. ARE lists an earlier version (Arrêté interministériel 019 RHE et 104 Finances du 15 août 2020) on https://are.gouv.cd/documentation/arretes/.

## 3. 2025 tariffs in USD

No conversion is needed: the tariffs are in USD (see `COD_tariffs.csv`). Grid values are probably before VAT. Adding 16 % VAT is a simple product, shown here only as an illustration.

| Customer | Band | USD/kWh, grid | USD/kWh with 16 % VAT (computed) |
|---|---|---|---|
| Household, Résidentiel 1 | tranche 201-300 kWh/month | 0.0390 | 0.0452 |
| Household, Résidentiel 1 | average reference price | 0.039 | 0.0452 |
| Household, social flat rate | 2.65 USD per 100 kWh | 0.0265 | 0.0307 |
| Industry, MT force motrice | Terme B (energy), 400-1,599 kW subscribed | 0.0735 | 0.0853 |
| Industry, MT force motrice | average binôme reference price | 0.098 | 0.1137 |

- The explorer now shows res 0.07 and ind 0.055 USD/kWh for DR Congo. Its household value is almost twice SNEL's published residential rate.
- Its industrial value lies between the HT contract range (0.0435 to 0.0569) and the MT force motrice energy rates (0.0632 to 0.0897).
