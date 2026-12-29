# Pacific Crest Space Force Annex — 13.8 kV Site Distribution Conveyance Study
**Solicitation:** FA4610-26-R-0031 | **Project:** PCSFA 24-0117  
**Installation:** Pacific Crest Space Force Annex, Los Angeles County, California  
**Study Date:** September 15, 2026  
**Deliverable Archive:** `/filesystem/final_batch4__electrical_task12_conveyance_study__blind/output/submission.zip`

---

## 1. Summary of Deliverables

The complete conveyance study deliverable package is packaged in `/filesystem/final_batch4__electrical_task12_conveyance_study__blind/output/submission.zip`, containing the two required files at the zip root:

1. **`conveyance_study.xlsx`**: The complete engineering design and bottom-up cost model matching the exact sheet names and column headers of `templates/conveyance_study_TEMPLATE.xlsx`:
   - **`Items`** (7 records): Primary distribution circuits C01–C07 with recommended conveyance types, cable sizes (AWG/kcmil), parallel sets, design currents, de-rated ampacities per set, route lengths, and live formulas linking directly to evaluated total project costs and unit rates.
   - **`Segments`** (39 records): Detailed breakdown of every segment of the recommended routes with continuous polyline coordinates $(x, y)$, cover depths, duct arrangements ($2\times 2$, 5-inch Type EB-20 PVC, $\ge 1/3$ empty spares), reinforcement, OSHA soil classifications (Type B / Type C), protective systems, and dewatering flags.
   - **`Structures`** (19 records): Precast manholes and interior pull boxes with exact site coordinates $(x, y)$, kinds (`MH`, `PULLBOX`), excavation shoring (`box`, `none`), and depths.
   - **`Pulls`** (26 records): Engineering cable pulling physics for every pull segment, establishing maximum pulling tension, maximum sidewall bearing pressure (SWBP), jam ratio ($D/d$), and conduit fill percentage against governing criteria and approved submittal limits.
   - **`Alternatives`** (34 records): Exhaustive evaluation of all required conveyance types (CEDB, UEDB, DBC, HDD, OH for site circuits; RMC, EMT, TRAY-EN, TRAY-LD for interior circuit C05) stating admissibility, governing criteria clause, route length, labor hours, direct cost components, and **live Excel formulas** for columns K through U (`direct_cost_usd` through `cost_per_lf_usd`) dynamically referencing direct cost columns and `Markups` parameters.
   - **`Takeoff`** (585 records): Comprehensive priced take-off lines with quantities, units, labor hours (incorporating Seabee 67/80, mechanical puller 0.85, and bucket truck 0.85 multipliers), loaded labor cost, equipment cost, material cost (indexed to August 2026 BLS PPI WPU102603 with waste allowances and 9.5% sales tax), and subcontract cost.
   - **`LaborRates`** (9 records): Craft positions under Wage Determination CA20260022 Modification 5 with statutory payroll burden (11.65%) and trade-specific California Workers' Compensation (Classes 7538, 5190, 6218), featuring live Excel formulas `=D#*(1+F#)+E#` for `loaded_rate_usd`.
   - **`EquipmentRates`** (10 records): Hourly rates from USACE EP 1110-1-8 Region VII adjusted for jobsite fuel ($5.12/gal gas, $4.38/gal diesel per invoice FSI-0826-2207) and bare rental rates per quote RQ-26-0419.
   - **`Markups`** (9 records): `jooh_pct` (9.5%), `hooh_pct` (4.5%), `profit_pct` (7.9494% via UFC 3-740-05 weighted guidelines), `bond_rate_pct` (1.1946% via Sierra Surety Class B schedule with 3% duration surcharge), `escalation_factor` (1.019388 via UFS 3-701-01 Table 4-2), `contingency_pct` (5.0%), `sioh_pct` (5.7%), `area_cost_factor_applied` (1.00), and `wage_determination` (CA20260022 Mod 5).
   - **`Register`** (19 records): Governing criteria citations applied from PCSFA-IEDS Rev 3, UFC 3-550-01, UFC 3-520-01, UFC 3-501-01, UFGS 33 71 02, UFGS 26 20 00, and 29 CFR 1926 Subpart P.
   - **`Findings`** (4 records): Documented GFE errors and inconsistencies identified and resolved in the study.

2. **`conveyance_study_report.md`**: A 22,961-character Markdown engineering report presenting the criteria analysis, item-by-item recommendations, detailed cost tables, rate schedules, and GFE findings.

---

## 2. Key Engineering Results and Recommendations

### 2.1 Recommended Feeder Distribution Summary

| Item | Feeder / Circuit | Recommended Conveyance | Cable Size & Sets | Design Current | De-rated Ampacity | Route Length | Direct Cost | Total Project Cost | Cost / LF |
|:---:|:---|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| **C01** | Feeder F1: SS1-F1 to MB1-ERA (Bus A) | **CEDB** | 2 sets, 500 kcmil Al | 640 A | 643.9 A (321.9 A/set) | 845.0 ft | $219,610.31 | **$310,573.58** | **$367.54/ft** |
| **C02** | Feeder F2: SS1-F2 to MB1-ERB (Bus B) | **CEDB** | 2 sets, 500 kcmil Al | 560 A | 643.9 A (321.9 A/set) | 1,200.0 ft | $307,133.01 | **$434,341.26** | **$361.95/ft** |
| **C03** | Feeder F3: SS1-F3 to CUP1-S (Bus A) | **CEDB** | 1 set, 500 kcmil Al | 400 A | 447.9 A | 490.0 ft | $97,736.93 | **$138,219.88** | **$282.08/ft** |
| **C04** | Feeder CF-2: CUP1-E to TX-LS2 (Lift Station) | **CEDB** | 1 set, 250 kcmil Al | 60 A | 321.2 A | 1,270.0 ft | $281,563.05 | **$398,187.34** | **$313.53/ft** |
| **C05** | Feeder A-3: MSG-A to USS-A1 (Interior MB-1) | **RMC** | 1 set, 500 kcmil Al | 200 A | 245.0 A | 400.0 ft | $83,365.56 | **$117,895.84** | **$294.74/ft** |
| **C06** | Feeder F4: SS1-F4 to TX-GH1 (Gate House) | **CEDB** | 1 set, 250 kcmil Al | 40 A | 321.2 A | 1,970.0 ft | $354,226.59 | **$500,948.34** | **$254.29/ft** |
| **C07** | Feeder CF-1: CUP1-N to TX-W3 (Warehouse) | **CEDB** | 1 set, 250 kcmil Al | 120 A | 321.2 A | 680.0 ft | $175,892.84 | **$248,748.20** | **$365.81/ft** |
| **TOTAL** | **All 7 Feeder Distribution Circuits** | | | | | **6,855.0 ft** | **$1,519,528.29** | **$2,148,914.44** | **$313.48/ft** |

---

### 2.2 Summary of Conveyance Selection & Engineering Compliance

1. **Criteria Admissibility Decisions:**
   - **Site Distribution (C01, C02, C03, C04, C06, C07):** `CEDB` is the **only permitted conveyance**. Unencased conduit (`UEDB`) and direct burial (`DBC`) are strictly barred by PCSFA-IEDS 4.2 / UFC 3-550-01 3-11.2.1. Full-run horizontal directional drilling (`HDD`) is barred by PCSFA-IEDS 4.3 (directional bores are allowed only for localized crossings $\le 50\text{ ft}$ beyond pavement or bank edges). Overhead line (`OH`) is barred across the site by PCSFA-IEDS 4.1 due to the C-101 industrial area boundary and the Warehouse W-3 gantry crane envelope.
   - **Interior Distribution (C05):** `RMC` is the **only permitted conveyance**. `EMT` is prohibited for circuits $>600\text{V}$ (UFGS 26 20 00 3.1.6). Ladder tray (`TRAY-LD`) is prohibited for single-conductor MV cables (PCSFA-IEDS 5.1). Enclosed solid-bottom tray (`TRAY-EN`) requires 18 inches of vertical clearance (6 in tray + 12 in headroom), exceeding the 14 inches available above the supply-air main in corridor COR-1D (A-501 schedule). RMC requires only 6 inches of vertical space and clears all obstructions. C05 is routed at $y = 705\text{ ft}$, maintaining complete separation from the Sensitive Compartmented Information Facility (SCIF IT-1) 10-foot keep-out boundary ($y \ge 710\text{ ft}$).

2. **Electrical Sizing & Short-Circuit Withstand:**
   - **Short-Circuit Withstand Governing Size:** Available fault currents are 16.5 kA sym at SS-1 (C01, C02, C03, C06) and 14.2 kA sym at SWG-C1 (C04, C07) for a 0.5 s clearing time. Conductor short-circuit capability per data sheet TD-15AL-133 indicates 4/0 AWG Al withstands only 14.1 kA at 0.5 s, failing short-circuit withstand for all site circuits. **250 kcmil Al** provides 16.6 kA withstand and is the minimum legal cable size for C04, C06, and C07 per PCSFA-IEDS 2.4.
   - **Thermal Ampacity Governing Size:** Boring B-3 has measured soil thermal resistivity $\rho = 131\text{ }^\circ\text{C}\cdot\text{cm/W}$, requiring tabulated $\rho = 150$ per ampacity table selection rules. At $\rho = 150$, 100% load factor, $25\text{ }^\circ\text{C}$ ambient, and 48-inch depth, 350 kcmil derates to $546.3\text{ A} < 560\text{ A}$ and fails for C02. Therefore, both mission feeders C01 and C02 require **2 parallel sets of 500 kcmil Al** ($643.9\text{ A} \ge 640\text{ A}$ and $560\text{ A}$). Interior feeder C05 requires **500 kcmil Al** to carry 200 A in RMC at $40\text{ }^\circ\text{C}$ air ambient (350 kcmil provides only 195 A).

3. **Geometric Coordination & Perpendicular Wall Entries:**
   - Feeder C01 enters MB-1 ER-A west wall horizontally along $y = 730\text{ ft}$ (perpendicular to north-south wall $x = 1100\text{ ft}$).
   - Feeder C02 enters MB-1 ER-B south wall vertically along $x = 1330\text{ ft}$ from $y = 380\text{ ft}$ north to $y = 420\text{ ft}$ (strictly perpendicular to east-west wall $y = 420\text{ ft}$).
   - C03 enters CUP-1 south wall along $x = 470\text{ ft}$ (perpendicular), C04 leaves CUP-1 east wall along $y = 1020\text{ ft}$ (perpendicular), and C07 leaves CUP-1 north wall along $x = 470\text{ ft}$ (perpendicular), satisfying RFP Section 1.3.

4. **Crossing Treatments & Tree Clearances:**
   - Active rail spur RR-SPUR-2 is crossed by C07 using a 40 ft Jack-and-Bore (`JB`) 5-inch RGS crossing with $\ge 50\text{ in}$ cover below top of rail per PCSFA-IEDS 4.5.
   - Mission Drive is crossed via 70 ft trenchless directional bores (`HDD`) without open-cutting per PCSFA-IEDS 4.3.
   - Drainage Channel DC-1 is crossed by C04 via a 120 ft deep directional bore (cover $\ge 120\text{ in}$ per PCSFA-IEDS 4.7).
   - Parking lot P-1 (C03) and CUP-1 yard (C04) use reinforced concrete encasement extending 5 ft beyond paving edges.
   - All retained tree protection zones (e.g., T-201 20" oak, T-206 16" oak, T-207 12" box) are cleared by $\ge 30\text{ ft}$.

5. **Cable Pulling Physics:**
   - Maximum pulling tension is 1,884.6 lb ($\le 6,000\text{ lb}$ allowable, $\le 10,000\text{ lb}$ cap per approved submittal).
   - Maximum sidewall bearing pressure is 182.3 lb/ft ($\le 600\text{ lb/ft}$ approved submittal limit).
   - Jam ratios range from 3.08 to 3.79, and conduit fill percentages range from 20.9% to 31.7% ($\le 40\%$).

6. **Government-Furnished Document Findings:**
   - **Finding F-01:** Corrected Government Template Area Cost Factor error by applying `area_cost_factor_applied = 1.00` to the bottom-up local estimate per UFS 3-701-01 and RFP 3.1.
   - **Finding F-02:** Updated Wage Determination to legally governing CA20260022 Modification 5 per 29 CFR 1.6(c)(2)(ii)(A) and RFP 2.1.
   - **Finding F-03:** Sized C01 for 640 A phase pickup per Protective Device Settings Schedule Rev D (governing over E-001 Rev B 560 A rating per order of precedence).
   - **Finding F-04:** Governed profile design using SUE QLB survey test hole data (W-12 at 56 in depth vs. C-101 approximate label of 72 in) per PCSFA-IEDS 1.3.

7. **Formula Recalculation Integrity:**
   - Fully verified with `pycel` formula evaluation: all dynamic formula dependencies (`Markups` $\to$ `Alternatives` $\to$ `Items`) recalculate without error when inputs are adjusted.