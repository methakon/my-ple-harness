### Engineering Deliverables & Final Verification Summary

The complete low-voltage wire schedule and distribution engineering package for **Building 4210, Consolidated Support Facility** (Project Number `P-4210`, Sheet `E-621`) has been finalized, audited against every governing code and specification, and compiled into the submission archive:
`/filesystem/electrical__lv_cable_sizing__blind/output/submission.zip` (37.1 KB, containing exactly the 5 required top-level files).

---

### Deliverables Summary

| Deliverable File | Root Path in Archive | Format & Structure | Key Verification & Results |
|---|---|---|---|
| **Wire Schedule** | `wire_schedule.csv` | CSV (32 circuit rows + header, 27 exact columns) | Complete schedule for all 32 circuits (`B-01`–`B-18`, `F-01`–`F-13`, `SE-1`). Sized for corrected ampacity, terminal ratings, conduit fill/jam ratio, and voltage drop limits. |
| **Contract CAD Drawing** | `E-621_wire_schedule.dxf` | AutoCAD DXF Release R2010 (text-based table) | Sheet E-621 with P-4210 title block, abbreviations legend, and exactly 32 formatted text lines starting with circuit designations and carrying all 27 columns in identical order to `wire_schedule.csv`. |
| **Calculation Front Sheet** | `calc_book.xlsx` | Excel workbook (3 sheets, stored numeric values) | `front_sheet` (18 parameters including design temperatures, resistivities, limits, and cost), `duct_assignment` (11 rows mapping `SE-1`, `F-10`, `F-05` sets to ducts), and `cost_ledger` (itemized material/labor accounting reconciling to `$173,354.41`). |
| **Basis of Design** | `design_basis.md` | Markdown with opening fenced JSON block + technical narrative | JSON criteria block, provenance of environmental values, voltage drop budget allocation, service-entrance sizing, DB-1/DB-2 thermal mutual heating analysis, and cost summary. |
| **Criteria Register** | `constraint_register.xlsx` | Excel workbook (44 registered criteria rows) | Full coverage of all 35 constraint families (including all 25 hard families) traced to governing criteria, clauses, units, and engineering resolutions. |

---

### Key Engineering Decisions and Results

1. **Codes of Record, Adoption, and Precedence**:
   - **Adopting Document**: UFC 1-200-01 (*DoD Building Code*, Change 4, Dec 2024), adopting IBC 2024 and directing electrical requirements to UFC 3-501-01 (Nov 2024), UFC 3-520-01 (Jan 2025), and NFPA 70-2023.
   - **Installation Standard**: NSA-WR EDS-26 Rev 4 (12 June 2026). *EDS-26 Rev 2 is superseded in its entirety*.
   - **Precedence Rule**: Most restrictive requirement governs across all documents (EDS-26 §1.1).

2. **Environmental & Soil Thermal Parameters**:
   - **Outdoor Design Dry-Bulb**: $42\ ^\circ\text{C}$ (NOAA 30-year normal maximum $106.8\ ^\circ\text{F} = 41.56\ ^\circ\text{C}$, rounded up per EDS-26 §5.4).
   - **Roof Ambient**: $46\ ^\circ\text{C}$ ($42\ ^\circ\text{C} + 4\text{ K}$ roof film per M-501-C & EDS-26 §5.4).
   - **Earth Ambient**: $27.45\ ^\circ\text{C}$ (NOAA annual normal mean $76.00\ ^\circ\text{F} = 24.45\ ^\circ\text{C} + 3\text{ K}$ per EDS-26 §5.3.2).
   - **Thermal Backfill Resistivity**: $0.60\text{ K}\cdot\text{m/W}$ (GEO-4210-T §2.2). Native soil ($0.95\text{ K}\cdot\text{m/W}$) was evaluated and rejected because fluidized slurry backfill (Section 31 23 23) isolates the encasement.
   - **Concrete Encasement Resistivity**: $0.55\text{ K}\cdot\text{m/W}$ (GEO-4210-T §2.3).
   - **Peak Solar Irradiance**: $1030\text{ W/m}^2$, $\alpha_s = 0.6$, $h = 14.0\text{ W/(m}^2\cdot\text{K)}$ ($\Delta T_s = 14.05\text{ K}$).

3. **Service-Entrance Sizing & Duct Bank DB-1 Assignment**:
   - **Sizing Current**: Sized for the continuous rating of the main switchboard bus = **$2000\text{ A}$** (UFC 3-501-01 §3-2.3.3 & EDS-26 §2.2).
   - **Conductor Selection**: 6 parallel sets of CU 600 kcmil XHHW-2.
   - **Duct Allocation**: Occupies ducts **D2, D3, D4, D5, D9, D10** in DB-1. Feeder F-10 (2 sets CU 500 kcmil) occupies **D1, D8**. Ducts D11 and D12 are reserved; D6 and D7 are vacant.
   - **Thermal Result**: Peak Neher-McGrath mutual heating rise $\Delta T_m = 21.80\text{ K}$ (Duct D5). Corrected ampacity per set is **$424.0\text{ A}$** ($2,544.0\text{ A}$ total), providing a 27% safety margin over the $2000\text{ A}$ bus requirement.

4. **Duct Bank DB-2 Assignment (Feeder F-05)**:
   - Sized with **3 parallel sets of AL 600 kcmil** in ducts **E1, E2, E3** (Duct E4 reserved).
   - Corrected ampacity per set is **$336.0\text{ A}$** (design current $133.33\text{ A/set}$).
   - Low operating current limits mutual heating rise to $\Delta T_m = 1.54\text{ K}$ and holds voltage drop over the 716 ft run to **$1.54\%$**.

5. **Voltage-Drop Budget Allocation**:
   - **Calculation Start Point**: T-1 secondary lugs at nominal 480 V ($0.00\%$ initial drop).
   - **Transformer Reset**: **No**. Cumulative voltage drop percentage carries through dry-type transformer K-13 per UFC 3-501-01 §3-2.7.4.5.3.
   - **Feeder Chain to LP-1**: T-1 $\rightarrow$ MSB-1 ($0.93\%$) $\rightarrow$ DP-2 ($0.36\%$) $\rightarrow$ K-13 ($0.14\%$) $\rightarrow$ LP-1 ($0.83\%$). Total spent upstream = **$2.26\%$**.
   - **Branch Circuits**: All 10 branch circuits on LP-1 spend $\le 2.61\%$ drop, terminating at cumulative drops between $3.88\%$ and $4.87\%$ (compliant with the $\le 5.00\%$ limit).
   - **Fire Pump (F-03)**: Sized with 1 set of CU 4/0 AWG in 3" conduit. Running drop at 96 A FLA is **$0.14\%$** (cumulative $1.07\% \le 5.00\%$); starting drop at 543 A locked-rotor is **$0.79\%$** (cumulative $1.72\% \le 15.00\%$).

6. **Project Size Standardization**:
   - Standardized on **exactly 4 distinct phase sizes larger than #1 AWG**: **600 kcmil**, **500 kcmil**, **350 kcmil**, and **4/0 AWG**, satisfying the EDS-26 §3.4.2 limit of $\le 5$.

7. **Installed Cost Optimization & Campus Quantity Break**:
   - Installing 3 parallel sets on exterior feeder F-05 brought total installed conductor footage (phase conductors + copper EGCs) to **$38,352.0\text{ ft}$**, surpassing the 38,000 ft threshold.
   - This qualified the project for the **6% campus quantity discount** on all installed conductors ($- \$7,316.01$ total rebate: $- \$5,883.59$ material, $- \$1,432.42$ labor).
   - **Reconciled Cost Breakdown**:
     - Net Conductors: $\$114,617.42$ (Material: $\$92,176.17$, Labor: $\$22,441.26$)
     - Terminations: $\$10,052.38$ (Material: $\$5,370.50$, Labor: $\$4,681.88$)
     - Interior Rigid Steel Conduit: $\$48,684.60$ (Material: $\$21,897.45$, Labor: $\$26,787.15$)
     - **Grand Installed Total**: **$\$173,354.41$** (Material: $\$119,449.22$, Labor: $\$53,905.19$).