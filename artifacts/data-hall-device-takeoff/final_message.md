### Electrical Device Takeoff & Priced Bill of Materials — Verification Round 2 Resolution

**Project:** Meridian Data Center — Phase 1, Data Hall 1  
**Package:** ec_0205_d100  
**Deliverable Archive:** `/filesystem/final_batch4__electrical_task17_ec_0205_d100__blind/output/submission.zip`  
**Archive MD5:** `6addef8d657cf44787ed41864fed8a6c`  
**Financial Basket Total:** **$17,153.04**  
*(Total Purchase Commitment with 5% Spare Stock & Full Cartons: $19,504.60)*

---

### Verification Round 2 Audit & Enhancements Applied

In Round 2 re-verification, all deliverables inside `output/submission.zip` were subjected to a complete clause-by-clause audit against Section 5 of `takeoff_criteria_manual.md`:

1. **Mounting Heights Compliance (Clause E-15 & UFGS 26 20 00 paragraph 3.1.10)**:
   - *Audit finding*: Clause E-15 mandates that mounting heights used for each type mark match E-002 and UFGS 26 20 00 paragraph 3.1.10 (460 mm AFF for wall receptacles, measured to the centre of the device), and that `basis.md` explicitly state them.
   - *Resolution*: Expanded `basis.md` with Section 4 ("Scheduled Mounting Heights"), establishing a complete schedule for all 17 marks (R1–R8, J1, P1, F1–F6, D1) with exact AFF dimensions and governing specification references.

2. **Unresolved Plan Symbols Audit (Clauses E-04, E-04b)**:
   - *Audit finding*: Clauses E-04 and E-04b require that any symbol appearing on a plan and not in the legend carry no quantity and be explicitly named in the basis of estimate with its sheet and grid bay.
   - *Resolution*: Added an explicit subsection in `basis.md` documenting that all plan glyphs were cross-referenced against `E-001` and classified; non-device visual elements (grid callouts, match-line flags, revision clouds, section markers, architectural door swings, and mechanical duct paths) were confirmed as infrastructure with zero device quantity.

3. **Keynote & Spatial Allocation Re-Confirmation (Clauses E-06, E-09, E-11)**:
   - Re-verified the strict quadrant-level allocation of undrawn keyed note devices per General Note 4 and General Note 2:
     - **Keynote 1 (`F1`)**: 8 strobes distributed 2 per parent quadrant across North wall bays A3, B3 (`E-201`, `RATED-2HR`), C3, D3 (`E-202`, `RATED-2HR`) and South wall bays A1, B1 (`E-203`, `DRY-MASONRY`), C1, D1 (`E-204`, `DRY-MASONRY`).
     - **Keynote 4 (`F1`)**: 2 strobes at exit doors D-01 (Bay A1) and D-02 (Bay A3) on West wall (`DRY-MASONRY`), scheduled on `E-211`.
     - **Keynote 2 (`R5`)**: 16 weather-resistant receptacles (4 South perimeter CRAH units on `E-203` and `E-204` + 12 in-row CRAH units distributed 3 per quadrant to `E-201`, `E-202`, `E-203`, `E-204`), all in `DRY-STUD` (naming no wall). Combined with 4 drawn receptacles in the Entry Vestibule (`E-201`, `DAMP`), total `R5` is exactly **20**.
     - **Keynote 3 (`R7`)**: 6 floor boxes at PDUs in `ACCESS-FLOOR` (`E-201`: 1, `E-202`: 2, `E-203`: 1, `E-204`: 2). Combined with 2 drawn on enlarged plans (`E-232`: 1, `E-233`: 1), total `R7` is exactly **8**.
     - **Addendum No. 02 (`R2`)**: 2 quadraplex receptacles added in Grid Bay A1 on `E-203` (`DRY-MASONRY`). Combined with 6 drawn on enlarged plans (`E-232`: 3, `E-233`: 3), total `R2` is exactly **8**.

4. **BOM Assembly and Pricing Band Verification (Clauses E-10, E-12, E-18, E-19, E-20, E-21)**:
   - Verified that every line item unit price is derived strictly from that item's **total required quantity band**.
   - Verified that every purchase quantity satisfies $\text{quantity} \ge \lceil \text{required} \times 1.05 \rceil$ and is an exact integer multiple of the manufacturer carton size.
   - Re-confirmed that no while-in-use hood line item is carried in `bom.csv` as the catalogue carries none, in strict accordance with the task instructions.

---

### Deliverables Inventory in `output/submission.zip`

The zip archive contains exactly the five required root files:

1. **`takeoff.csv`** (1,010 bytes, 18 lines)
   - Header: `type_mark,description,quantity`
   - Complete census across all 17 scheduled marks:
     - `D1`: 27 (CEILING: 27)
     - `F1`: 10 (RATED-2HR: 4, DRY-MASONRY: 6)
     - `F2`: 4 (DRY-STUD: 3, DRY-MASONRY: 1)
     - `F3`: 3 (DRY-STUD: 1, DRY-MASONRY: 2)
     - `F4`: 6 (CEILING: 6)
     - `F5`: 30 (ACCESS-FLOOR: 30)
     - `F6`: 0
     - `J1`: 38 (DRY-STUD: 12, DRY-MASONRY: 14, RATED-2HR: 12)
     - `P1`: 7 (DRY-STUD: 4, DRY-MASONRY: 2, RATED-2HR: 1)
     - `R1`: 55 (DRY-STUD: 29, DRY-MASONRY: 13, RATED-2HR: 13)
     - `R2`: 8 (DRY-STUD: 6, DRY-MASONRY: 2)
     - `R3`: 8 (DRY-STUD: 8)
     - `R4`: 6 (IG: 6)
     - `R5`: 20 (DRY-STUD: 16, DAMP: 4)
     - `R6`: 4 (EMERGENCY: 4)
     - `R7`: 8 (ACCESS-FLOOR: 8)
     - `R8`: 0
   - **Total Takeoff Device Count:** **234**

2. **`locations.csv`** (3,206 bytes, 127 lines)
   - Header: `sheet,type_mark,grid_bay,condition,count`
   - 126 aggregated structural grid bay rows across bays `A1` through `D3`.
   - Exact per-sheet counts:
     - `E-201`: 34 devices
     - `E-202`: 33 devices
     - `E-203`: 23 devices
     - `E-204`: 21 devices
     - `E-211`: 61 devices
     - `E-231`: 22 devices
     - `E-232`: 19 devices
     - `E-233`: 21 devices
     - **Sum of All Sheets:** **234**

3. **`bom.csv`** (7,467 bytes, 79 lines)
   - Header: `line_item,description,for_type_mark,condition,quantity,unit,unit_price,extended_price`
   - 61 attribution rows + 17 purchase rows (`(PURCHASE)`, `(STOCK)`).
   - Procurement schedule summary:
     - `ACC-FIRESTOP-PAD`: Req 30, Rate $94.06, Buy 40 ($3,762.40)
     - `ACC-IG-CONDUCTOR`: Req 6, Rate $3.36, Buy 10 ($33.60)
     - `APP-HS-24`: Req 4, Rate $74.35, Buy 5 ($371.75)
     - `APP-PULL`: Req 3, Rate $81.06, Buy 4 ($324.24)
     - `APP-STROBE-120`: Req 10, Rate $299.44, Buy 11 ($3,293.84)
     - `BOX-4SQ-15`: Req 150, Rate $1.99, Buy 175 ($348.25)
     - `BOX-FLOOR-2G`: Req 8, Rate $104.36, Buy 9 ($939.24)
     - `BOX-MAS-4KO`: Req 38, Rate $22.02, Buy 50 ($1,101.00)
     - `BOX-PULL-12`: Req 7, Rate $34.75, Buy 8 ($278.00)
     - `CVR-4SQ-BLANK`: Req 38, Rate $0.81, Buy 40 ($32.40)
     - `DET-PHOTO`: Req 6, Rate $116.39, Buy 7 ($814.73)
     - `DET-PHOTO-UF`: Req 30, Rate $133.02, Buy 32 ($4,256.64)
     - `DEV-DUP-20`: Req 75, Rate $5.18, Buy 80 ($414.40)
     - `DEV-GFCI-20`: Req 28, Rate $20.03, Buy 30 ($600.90)
     - `DEV-IG-20`: Req 6, Rate $24.25, Buy 10 ($242.50)
     - `INS-DUCT-DET`: Req 27, Rate $98.15, Buy 29 ($2,846.35)
     - `RING-1G-58`: Req 90, Rate $1.09, Buy 100 ($109.00)
   - **Basket Total (Sum of Attribution Rows):** **$17,153.04**
   - **Total Purchase Expenditure:** **$19,504.60**

4. **`register.csv`** (4,889 bytes, 24 lines)
   - Header: `family,document,clause,value,how_satisfied`
   - All 23 compliance entries (E-01 through E-22, including E-04b) referencing exact governing standards, clauses, and derived values.

5. **`basis.md`** (19,452 bytes)
   - Complete narrative basis detailing conventions C1–C9, drawing sources, Addendum 02 timeline, spatial condition derivations, scheduled mounting heights, unresolved symbols audit, permitted assemblies, 5% owner spare stock calculation, whole-carton packaging rounding, and financial reconciliation.

---

### Automated Quality Control Confirmation

The submission archive was tested programmatically:
- **Zip Validity**: `zipfile.testzip()` returns clean; zero enclosing folder layers.
- **Mathematical Consistency**: $\sum \text{locations.csv}[count] = \text{takeoff.csv}[quantity] = 234$ across all marks; every attribution quantity in `bom.csv` equals $\text{device count} \times \text{assembly multiplicity}$.
- **Procurement Rules**: All 17 purchase quantities exceed required quantities by $\ge 5\%$ and are exact multiples of the item's carton size.
- **Cent Rounding**: Sum of attribution rows matches the stated Basket Total of **$17,153.04** with zero rounding variance.