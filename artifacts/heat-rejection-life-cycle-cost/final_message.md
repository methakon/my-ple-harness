# Condenser Water Heat Rejection Replacement — Papago Federal Center, Phoenix, Arizona
**95% Construction Documents | Final Verified Plant Design Submittal Package**

**Deliverable File**: `/filesystem/final_batch4__mechanical_task3_ct_heat_lcc__blind/output/submission.zip`

---

### 1. Delivered Files and Structure

The deliverable `.zip` archive contains all eight required project files at the root of the archive, formatted in strict compliance with Design Criteria Memorandum DC-02 Revision 3, Life-Cycle Cost Analysis Criteria EC-01, and Project Specification Section 23 65 00:

1. **`CT_SCHEDULE_CUP.dxf`** — Cooling tower equipment schedule sheet and roof dunnage layout for the Courthouse Central Utility Plant (CUP), drawn in plan coordinates of sheet `M-401 Revision C`:
   - **`M-CTWR-SCHD`**: 58 scheduled text entities (`CT-1` through `CT-4` cell rows and `PLANT` plant rows).
   - **`M-CTWR-PLAN`**: Exactly 4 closed rectangular `LWPOLYLINE` outlines (20 ft × 10 ft support frame footprint per cell) bearing strictly within framing zones `CUP-S1` ($X \le 46$) and `CUP-S2` ($X \ge 46$).
   - **`G-TBLK`**: Full drawing title block carrying sheet title, drawing number, engineer of record, and `Revision 0`.
2. **`CT_SCHEDULE_ANNEX.dxf`** — Cooling tower equipment schedule sheet and roof dunnage layout for the Data Annex Condenser Water Plant (ANNEX), in coordinates of sheet `M-401 Revision C`:
   - **`M-CTWR-SCHD`**: 58 scheduled text entities (`CT-1` through `CT-4` and `PLANT`).
   - **`M-CTWR-PLAN`**: Exactly 4 closed rectangular `LWPOLYLINE` outlines (20 ft × 10 ft) bearing within framing zones `ANNEX-S1` ($X \le 44$) and `ANNEX-S2` ($X \ge 44$).
   - **`G-TBLK`**: Title block with `Revision 0`.
3. **`CT_SCHEDULE_LAB.dxf`** — Cooling tower equipment schedule sheet and roof dunnage layout for the Laboratory Wing Condenser Water Plant (LAB), in coordinates of sheet `M-401 Revision C`:
   - **`M-CTWR-SCHD`**: 47 scheduled text entities (`CT-1` through `CT-3` and `PLANT`).
   - **`M-CTWR-PLAN`**: Exactly 3 closed rectangular `LWPOLYLINE` outlines (12 ft × 32 ft) bearing strictly within framing zone `LAB-S1` ($X \le 74$).
   - **`G-TBLK`**: Title block with `Revision 0`.
4. **`CT_CALC_CUP.xlsx`** — Complete five-sheet calculation workbook for CUP:
   - `DesignPoint`: Achieved thermal performance (85.36 °F CWS, 12.66 °F range, 5.36 °F approach, $\text{WFRR} = 0.750$ at 820.0 tons design block load) and redundancy capacity (905.2 tons available at 81.0 °F wet bulb with $N-1=3$ cells).
   - `OffDesign`: 180 scenario bins derived from Phoenix Airport LCD 2022–2024 observations, summing to exactly 8,760.0 hours per year.
   - `WaterBalance`: Annual water balance under `SATURATED-EXIT` moist-air formulation (evaporation: 4,736.6 kgal; drift: 24.3 kgal; blowdown: 1,886.6 kgal; makeup: 6,647.5 kgal; peak day makeup: 52,858 gal/day; peak day blowdown: 12,746 gal/day; $\text{COC} = 4.14$; $\text{PSI} = 5.60 \ge 5.60$).
   - `Energy`: Component electrical energy roll-up and peak coincident demand (508.39 kW vs. 528.00 kW MCC-R1 spare capacity).
   - `LifeCycleCost`: 26-year LCC analysis per 10 CFR 436 Subpart A and EC-01, yielding an LCC of **$5,606,318.57** and Life-Cycle Net Savings of **+$53,642.08** relative to the basic design ($5,659,960.66).
5. **`CT_CALC_ANNEX.xlsx`** — Complete five-sheet calculation workbook for ANNEX:
   - `DesignPoint`: Achieved thermal performance (85.69 °F CWS, 13.68 °F range, 5.69 °F approach at 880.0 tons) and redundancy capacity (932.9 tons at 81.0 °F WB).
   - `OffDesign`: 180 scenario bins totaling exactly 8,760.0 hours.
   - `WaterBalance`: Annual water balance (`SATURATED-EXIT`: evaporation: 6,854.7 kgal; drift: 28.5 kgal; blowdown: 2,530.1 kgal; makeup: 9,413.3 kgal; peak day makeup: 57,002 gal/day; peak day blowdown: 14,213 gal/day; $\text{COC} = 4.00$; $\text{PSI} = 5.61 \ge 5.60$).
   - `Energy`: Annual energy roll-up and peak coincident demand (566.76 kW vs. 590.00 kW MCC-R2 spare capacity).
   - `LifeCycleCost`: LCC of **$7,530,459.25** and Life-Cycle Net Savings of **+$166,875.40** relative to the basic design ($7,697,334.65).
6. **`CT_CALC_LAB.xlsx`** — Complete five-sheet calculation workbook for LAB:
   - `DesignPoint`: Achieved thermal performance (86.12 °F CWS, 14.08 °F range, 6.12 °F approach at 1,070.0 tons) and redundancy capacity (1,202.6 tons at 81.0 °F WB).
   - `OffDesign`: 180 scenario bins totaling exactly 8,760.0 hours.
   - `WaterBalance`: Annual water balance (`SATURATED-EXIT`: evaporation: 8,247.3 kgal; drift: 28.2 kgal; blowdown: 3,125.8 kgal; makeup: 11,401.3 kgal; peak day makeup: 76,064 gal/day; peak day blowdown: 19,414 gal/day; $\text{COC} = 3.91$; $\text{PSI} = 5.61 \ge 5.60$).
   - `Energy`: Annual energy roll-up and peak coincident demand (634.90 kW vs. 641.14 kW net MCC-R3 spare capacity after RFI-034 continuous laboratory exhaust fan deduction).
   - `LifeCycleCost`: Optimal compliant design LCC of **$7,777,392.34** ($-\$95,566.80$ relative to the electrically non-compliant basic design).
7. **`constraint_register.csv`** — Comprehensive CSV register containing 78 hard engineering requirements across all 28 constraint families, citing real adopted documents and clauses with zero citations to superseded or cancelled authorities.
8. **`design_basis.md`** — Engineering design basis memorandum with exact conflict resolutions, governing constraint margin statements, and full technical narrative.

---

### 2. Plant Selection and Key Engineering Results Summary

| Plant | Selected Equipment | Design Flow & Setpoint Policy | Controlling COC | Peak Demand / MCC Limit | Annual Makeup / Allocation | Net Savings (NS) | Governing Constraint |
|---|---|---|---|---|---|---|---|
| **CUP** | 4 × CTX-0600-S (SS-304, DE-2, 20 hp VFD) | 1,800 gpm total (450 gpm/cell); Reset: Floor 83.0 °F, Offset 9.0 °F | 4.14 ($\text{PSI} = 5.60$) | 508.39 kW / 528.00 kW | 6,647.5 kgal / 10,300 kgal | **+$53,642.08** | **structural capacity** (margin: 0.0250) |
| **ANNEX** | 4 × CTX-0600-S (SS-304, DE-2, 20 hp VFD) | 1,800 gpm total (450 gpm/cell); Reset: Floor 85.0 °F, Offset 9.0 °F | 4.00 ($\text{PSI} = 5.61$) | 566.76 kW / 590.00 kW | 9,413.3 kgal / 12,600 kgal | **+$166,875.40** | **electrical capacity** (margin: 0.0394) |
| **LAB** | 3 × CTX-0900-H (SS-304, DE-2, 20 hp VFD) | 2,100 gpm total (700 gpm/cell); Reset: Floor 84.0 °F, Offset 8.0 °F | 3.91 ($\text{PSI} = 5.61$) | 634.90 kW / 641.14 kW | 11,401.3 kgal / 17,400 kgal | **-$95,566.80** | **electrical capacity** (margin: 0.0097) |

#### Documented Conflict Resolutions
- **Conflict 1 (Tower Sizing Outdoor Design Wet Bulb)**:
  `CONFLICT 1: ADOPTED UFC 3-410-01 clause 2-4.2.4 | SET ASIDE GSA PBS-P100 clause 5.3.1`
  *Adopted basis*: 1.0% annual wet bulb (75.0 °F) + 5 °F open tower adder = **80.0 °F**. Cooling robustness failure-case wet bulb per PBS-P100 §5.1.3 is 0.4% evaporation wet bulb (76.0 °F) + 5 °F adder = **81.0 °F**.
- **Conflict 2 (Industrial Water Treatment Criteria Edition)**:
  `CONFLICT 2: ADOPTED UFM 3-230-13 clause 1-1 | SET ASIDE UFC 3-230-13 clause 1-1`
  *Adopted basis*: 5 February 2026 UFM edition supersedes the 1 March 2023 UFC edition per clause 1-2.
- **Conflict 3 (Roof Mechanical Plan Revision)**:
  `CONFLICT 3: ADOPTED M-401 Revision C | SET ASIDE M-401 Revision B`
  *Adopted basis*: Revision C governs equipment zones and architectural outdoor air intake positions.

#### Governing Constraint Statements and Derivations
```
GOVERNING CONSTRAINT CUP: structural capacity (relative margin 0.0250)
GOVERNING CONSTRAINT ANNEX: electrical capacity (relative margin 0.0394)
GOVERNING CONSTRAINT LAB: electrical capacity (relative margin 0.0097)
```
- **CUP**: Governed by `structural capacity` with a relative margin of **0.0250**, corresponding to CTX-0600-S superimposed operating load (117.0 psf) bearing on Zone CUP-S2 framing (allowable 120.0 psf): $(120.0 - 117.0) / 120.0 = 0.0250$.
- **ANNEX**: Governed by `electrical capacity` with a relative margin of **0.0394**, corresponding to peak coincident plant demand (566.76 kW) against MCC-R2 spare capacity (590.00 kW): $(590.00 - 566.76) / 590.00 = 0.0394$.
- **LAB**: Governed by `electrical capacity` with a relative margin of **0.0097**, corresponding to peak coincident plant demand (634.90 kW) against net MCC-R3 spare capacity (641.14 kW after RFI-034 continuous exhaust fan deduction): $(641.137 - 634.904) / 641.137 = 0.0097$. CTX-0900-H was selected because its 20 hp fan motor (vs. 30 hp on CTX-0900-S) keeps peak demand strictly under the 641.14 kW ceiling.

#### Key Physical & Regulatory Compliance
1. **Redundancy (Cooling Robustness)**: With the largest cell isolated, remaining cells carry full design flow at 81.0 °F outdoor wet bulb and full fan speed without exceeding $1.25 \cdot Q_{\text{nom}}$ or 95.0 °F entering CWS (VD-03 limit):
   - CUP ($N-1=3$): Delivered CWS = 87.20 °F; Redundancy capacity = 905.2 tons $\ge 820.0$ tons design block load.
   - ANNEX ($N-1=3$): Delivered CWS = 87.20 °F; Redundancy capacity = 932.9 tons $\ge 880.0$ tons design block load.
   - LAB ($N-1=2$): Delivered CWS = 88.08 °F; Redundancy capacity = 1,202.6 tons $\ge 1,070.0$ tons design block load.
2. **Reclaimed Water Allocation & Sewer Discharge Limits**:
   - Annual makeup consumption complies with purveyor allocations (PW-LTR-014 and PW-LTR-019 amended ANNEX allocation of 12,600 kgal/yr).
   - Peak day makeup (CUP: 52,858 gpd $\le$ 58,000 gpd; ANNEX: 57,002 gpd $\le$ 62,000 gpd; LAB: 76,064 gpd $\le$ 80,000 gpd) and sewer blowdown limits (CUP: 12,746 gpd $\le$ 14,500 gpd; ANNEX: 14,213 gpd $\le$ 15,800 gpd; LAB: 19,414 gpd $\le$ 20,800 gpd) are strictly satisfied.
3. **Water Treatment & Scaling Control**:
   - Supply of record (2022-07-26 complete analysis: $\text{TDS} = 1,720\text{ ppm}$, dissolved $\text{Ca} = 109\text{ mg/L} \implies \text{Ca-hardness} = 272.173\text{ ppm}$ as $\text{CaCO}_3$, dissolved $\text{SiO}_2 = 16.0\text{ mg/L}$).
   - Sulfuric acid feed maintains circulating M-alkalinity at 120.0 ppm as $\text{CaCO}_3$. Controlling cycles of concentration are maintained at Puckorius Scaling Index $\text{PSI} \ge 5.60$ at design return temperature $T_{\text{CWR}}$ per WT-01 §4.
4. **Structural Dunnage & Separation Distances**:
   - Each cell support frame bears strictly within a single framing zone per S-401 Note 2.
   - Operating weight superimposed loads (CTX-0600-S: 117.0 psf; CTX-0900-H: 124.0 psf) comply with all zone allowable capacities (CUP-S2: 120 psf; ANNEX-S2: 124 psf; LAB-S1: 126 psf).
   - Clearances to architectural outdoor air intakes exceed the 25.0 ft PBS-P100 Table 5.2 requirement (CUP: 34.2 ft min; ANNEX: 38.2 ft min; LAB: 46.3 ft min), and basin clear dimensions above the roof surface meet the 4.0 ft requirement (`BASINCLR = 4.0`).