# Briefing notes QA

Written by `tools/check_notes.py`; do not edit by hand. The briefing notes were drafted
with AI assistance and are not fact-checked. Each note is checked against the template
in `docs/NOTES_TEMPLATE.md`, and its headline figures for generation, installed capacity
and electricity access are compared with the explorer's data, for the year the note
names, else the data's latest year.

## Template

181 of 181 notes meet the template: AFG, AGO, ALB, ARE, ARG, ARM, ATG, AUT, AZE, BDI, BEL, BEN, BFA, BGD, BGR, BHR, BHS, BIH, BLZ, BOL, BRA, BRB, BRN, BTN, BWA, CAF, CAN, CHE, CHL, CIV, CMR, COD, COG, COK, COL, COM, CPV, CRI, CUB, CYP, CZE, DEU, DJI, DMA, DNK, DOM, DZA, ECU, EGY, ESP, EST, ETH, FIN, FJI, FRA, FSM, GAB, GBR, GEO, GHA, GIN, GMB, GNB, GNQ, GRC, GRD, GTM, GUY, HND, HRV, HTI, HUN, IDN, IND, IRL, IRQ, ISL, ITA, JAM, JOR, KAZ, KEN, KGZ, KHM, KIR, KNA, KOS, KWT, LAO, LBN, LBR, LBY, LCA, LKA, LSO, LTU, LUX, LVA, MAR, MDA, MDG, MDV, MEX, MHL, MKD, MLI, MLT, MMR, MNE, MOZ, MRT, MUS, MWI, MYS, NAM, NER, NGA, NIC, NLD, NOR, NPL, NRU, OMN, PAK, PAN, PER, PHL, PLW, PNG, POL, PRT, PRY, PSE, QAT, ROU, RWA, SAU, SDN, SEN, SGP, SLB, SLE, SLV, SOL, SOM, SRB, SSD, STP, SUR, SVK, SVN, SWE, SWZ, SYC, SYR, TCD, TGO, THA, TJK, TKM, TLS, TON, TTO, TUN, TUR, TUV, TZA, UGA, UKR, URY, USA, UZB, VCT, VEN, VNM, VUT, WSM, YEM, ZAF, ZMB, ZWE.

| Country | What is missing or not allowed |
|---|---|

## Headline figures

Reasons a figure differs, and what to do:

- **The note is wrong or out of date.** Correct the note.
- **Different definition.** Notes often give grid-connection rates, while the explorer
  uses World Bank WDI access, which counts off-grid solar. Say which in the note.
- **Different scope or year** (pre-war, "with imports", a 2025 estimate). Name it in the
  label; labels with such words are skipped here.

| Measure | Compared | Within 15% | Differ by more |
|---|---|---|---|
| Generation (GWh) | 97 | 93 | 4 |
| Installed capacity (MW) | 158 | 149 | 9 |
| Electricity access (%) | 100 | 100 | 0 |

### Figures that differ by more than 15%

| Country | Note says | Note label | Measure | Year | Explorer data | Data source | Difference |
|---|---|---|---|---|---|---|---|
| NAM | 1.6 TWh | Generation (2024) | Generation (GWh) | 2024 | 2,436 | ECB, monthly energy profiles | -34% |
| MNE | 2.5 TWh | Generation (2025) | Generation (GWh) | 2024 | 3,552 | Eurostat, gross electricity production by fuel | -30% |
| SDN | 14.8 TWh | Generation (2024) | Generation (GWh) | 2021 | 17,563 | CBOS, annual reports | -16% |
| LUX | 1.54 TWh | Generation (2025) | Generation (GWh) | 2025 | 1,821 | Eurostat, gross electricity production by fuel | -15% |
| SOM | 110 MW | Installed capacity, Ember (2024) | Installed capacity (MW) | 2023 | 360 | UNSD, Energy Statistics Database | -69% |
| MDV | 680 MW | Installed capacity (2024) | Installed capacity (MW) | 2022 | 406 | URA, Energy Supply and Demand Study 2018-2022 | +67% |
| COD | 3.7 GW | Installed capacity (2024) | Installed capacity (MW) | 2024 | 2,629 | SNEL | +41% |
| NIC | 1.65 GW | Installed capacity, INE (2024) | Installed capacity (MW) | 2023 | 1,210 | Ember — Yearly Electricity Data | +36% |
| LBY | 14.3 GW | Installed capacity (2024) | Installed capacity (MW) | 2018 | 10,511 | AUE, statistical bulletins | +36% |
| SLV | 3.1 GW | Installed capacity, SIGET (2024) | Installed capacity (MW) | 2023 | 2,400 | Ember — Yearly Electricity Data | +29% |
| RWA | 390 MW | Installed capacity (2024) | Installed capacity (MW) | 2023 | 321 | REG, annual reports | +21% |
| BGD | 29.7 GW | Installed capacity (2025) | Installed capacity (MW) | 2024 | 24,718 | BPDB, annual reports | +20% |
| NPL | 3.5 GW | Installed capacity (2024) | Installed capacity (MW) | 2025 | 4,120 | NEA, annual reports | -15% |
