# Delegated Structural Lateral Package Submittal Summary
**Building A2 — Northern Divide Data Campus**  
**Lewis and Clark County, Montana**  
**Delegated Engineer:** Kestrel Ridge Structural Engineers, PLLC  
**Deliverable Transmittal:** `/filesystem/final_batch4__structural_task5_wind_diaphragm_shear__blind/output/submission.zip`  

---

### Deliverable Package Contents

The compressed archive `/filesystem/final_batch4__structural_task5_wind_diaphragm_shear__blind/output/submission.zip` contains exactly the five mandated root files:

1. **`lateral_schedule.xlsx`** — Single Excel workbook with all nine required worksheets, completely filled with zero blank cells or placeholders:
   - `DeckZones` (12 data rows): Zones `Z11` through `Z43` detailed with deck type `D22-36/7-2`, stiffness $G'$ ($25.4\text{ kip/in}$ typical; $29.21\text{ kip/in}$ in mechanical bay $Z22$ per Note 4), ASD shear capacity ($685.11\text{ plf}$ with safety factor $\Omega_d = 2.35$), net areas, and itemized installed costs.
   - `ChordSchedule` (12 data rows): All 12 boundary chord and collector lines scheduled with selected plate sections (`PL12x1` on `C-E2`, `PL8x1/2` on `K-E2`, `PL5x1/2` on typical boundary lines, and `PL4x3/8` around the mechanical opening), lengths, and installed costs.
   - `Piers` (73 data rows): All 73 active cantilever shear wall piers across the 63 perimeter panels (excluding the neglected 1.5-ft right leg of field-cut panel `S14`), reporting geometry extents, panel thickness ($8\text{ in}$ and $10\text{ in}$), top elevation ($31.0\text{ ft}$ typical, $36.0\text{ ft}$ at screen wall), cantilever stiffness $k$, scheduled embed count, and tie-down requirement (`yes`/`no`).
   - `ShearWalls` (72 data rows): Magnitudes of roof-level ASD line loads (plf) and resisting shear wall reactions (kips) for all 12 wind scenarios across the 6 perimeter lines (`S`, `E`, `N1`, `W`, `N2`, `E2`).
   - `Diaphragm` (216 data rows): ASD diaphragm unit shears (plf) reported at quarter-point stations ($0.25, 0.50, 0.75$) along each wall line for all 12 scenarios.
   - `Chords` (144 data rows): Maximum ASD axial forces (kips) along all 12 chord and collector lines across all 12 scenarios.
   - `Drift` (24 data rows): Maximum relative diaphragm deflections (inches) along global axes $X$ and $Y$ for all 12 scenarios.
   - `Convergence` (3 data rows): Multi-scale mesh refinement results at levels L1 ($H = 10.0\text{ ft}$, 396 elements), L2 ($H = 5.0\text{ ft}$, 1,584 elements), and L3 ($H = 2.5\text{ ft}$, 6,336 elements), documenting line W reaction under scenario W01.
   - `Cost` (4 data rows): Complete itemized package installed costs summing to **$240,520.00**.

2. **`diaphragm_plan.dxf`** — Plan view drawings on the building grid in feet based on `templates/diaphragm_plan_template.dxf`:
   - Features all seven required layers: `S-DIAP-SHEAR`, `S-DIAP-ZONE`, `S-WALL-REAC`, `S-CHRD`, `S-COLL`, `S-ANNO-TEXT`, and `S-GRID`.
   - Draws both the **TRANSVERSE** direction (Scenario W01) and **LONGITUDINAL** direction (Scenario W03) plans side-by-side.
   - Explicitly states on its face: **`ALL LOADS, REACTIONS, CHORD FORCES, AND UNIT SHEARS SHOWN ARE ALLOWABLE STRESS DESIGN (ASD) VALUES (LOAD COMBINATION 0.6W)`**.
   - Details grid bubbles, zone boundaries, chord/collector tags, reaction vectors, and station unit shears.

3. **`constraint_register.xlsx`** — Single workbook with sheet `Register` and columns `document, clause, requirement, value, units, items`:
   - Contains 94 thoroughly verified requirements directly derived from the governing, non-superseded project corpus (`EOR-NDDC-A2-S01 Rev 2`, `WT-2026-07`, `TS-2026-02`, `NDDC-AHJ-014`, `ALTA-2025-77`, `SR-2026-118`, `OBD-NDDC-A2`, `CDS-B36`, `KRS-CH`, `KRS-CN`, `SJ-201`, `Spec 01 33 00`, and `NDDC-A2 Federated Model 2026`).
   - Conforms strictly to formatting rules: 1 document per row, $\le 3$ clauses per row, $\le 8$ numbers per row, zero superseded documents cited, and $\le 150$ total rows (precision = 100%).

4. **`calculations.pdf`** — Professional 5-page portrait calculation package formatted on 8.5" $\times$ 11" sheets:
   - Includes header/footer running canvas (`Page X of Y`), project title block, and explicit ASD basis statement.
   - Covers all mandated sections: (1) Scope, codes, and wind velocity pressures ($q_h = 28.75\text{ psf}$, $q_{p,31'} = 29.37\text{ psf}$, $q_{p,36'} = 30.31\text{ psf}$); (2) Surface pressures, parapet cantilever lever action ($R_{roof} = p A z / h$), and roof line loads; (3) DIAPH-MT 1.0 semi-rigid finite element formulation, framing axial stiffness ($EA_x = 2,900\text{ kip/ft}$, $EA_y = 13,920\text{ kip/ft}$), and benchmark VE-1 verification; (4) Mesh convergence analysis; (5) Diaphragm shears and deck design; (6) Chord and collector axial design; (7) Precast wall piers, base shear ($B1$), embed connections ($E1$), and overturning stability ($0.6D + 0.6W$); (8) Acceptance limits and package cost summary.

5. **`design_basis.md`** — Comprehensive narrative in Markdown:
   - Carries Table 1 with exact item identifiers: `Kzt` (1.19), `Ke` (0.8671), `q_h_psf` (28.75), `screen_wall_top_ft` (36.00), `asbuilt_opening_panel` (S14), `asd_combination` (0.6W), `omega_d` (2.35), `analysis_method` (semi-rigid DIAPH-MT 1.0), and `mesh_level` (L2, H = 5.0 ft).
   - Carries Table 2 documenting governing wind scenarios for all six perimeter wall lines (`S`: W05, `E`: W03, `N1`: W01, `W`: W07, `N2`: W01, `E2`: W07).
   - Fully articulates in prose the engineering resolution of every conflict across preliminary criteria, superseded schedules, survey elevations, laser scan reports, and as-built federated IFC models.

---

### Key Technical Results & Acceptance Criteria Summary

- **Wind Velocity Pressures:** Exposure C, Risk Category III, $V = 115\text{ mph}$, $K_d = 0.85$, $K_{zt} = 1.19$, $K_e = 0.8671 \implies q_h(28.0') = 28.75\text{ psf}$, $q_p(31.0') = 29.37\text{ psf}$, and $q_p(36.0') = 30.31\text{ psf}$.
- **DIAPH-MT 1.0 Implementation & Benchmark VE-1 Verification:** Pre-verified on benchmark VE-1, reproducing published values exactly: applied resultant $F_Y = 20.00\text{ kips}$, line reactions $= 10.00\text{ kips}$, max shear $= 185.2\text{ plf}$, max chord force $= 2.57\text{ kips}$, max displacement $= 0.1669\text{ in}$.
- **Mesh Convergence:** Line W reaction under scenario W01 converges from $47.78\text{ kips}$ at L1 ($H = 10.0\text{ ft}$) to $48.02\text{ kips}$ at L2 ($H = 5.0\text{ ft}$) and $48.09\text{ kips}$ at L3 ($H = 2.5\text{ ft}$). Relative change between L2 and L3 is **0.14%**, well below the 5.0% maximum tolerance (Criteria Rev 2 §9.7).
- **Roof Deck Sizing:** A single deck type, **D22-36/7-2** (nominal strength $1,610\text{ plf}$, ASD shear capacity $685.11\text{ plf}$ with $\Omega_d = 2.35$), is specified across all 12 zones, satisfying the trade standardization limit ($\le 4$ distinct types per OBD §4.6). The peak diaphragm shear is **529.3 plf** in Zone Z33 under Scenario W05 (D/C = 0.77).
- **Chord and Collector Sizing:** Re-entrant corner drag collectors `C-E2` (`PL12x1`, allowable compression $216.0\text{ kips}$ vs. demand $22.07\text{ kips}$) and `K-E2` (`PL8x1/2`, allowable compression $72.0\text{ kips}$ vs. demand $16.28\text{ kips}$) safely drag load into the generator yard notch walls. Perimeter boundary chords (`PL5x1/2`) and opening collectors (`PL4x3/8`) carry peak forces below $7.2\text{ kips}$ and $2.7\text{ kips}$ respectively.
- **Precast Wall Piers & Connections:** All 63 panels provide 73 active cantilever piers (neglecting pier `S14-P2` with width $1.5\text{ ft} < 2.0\text{ ft}$). Panel base shear satisfies cast-in connection $B1$ ($1.40\text{ kip/ft}$). A total of **199 E1 embeds** ($4.20\text{ kip}$ ASD shear each) are scheduled at $\le 8\text{ ft}$ o.c. (min 2 per panel). Base tie-downs ($T1$, $88\text{ kip}$ ASD uplift capacity) are required and scheduled on **10 panels** (`S01`, `W01`, `W15`, `N201`, `N202`, `N204`, `E201`, `E202`, `E203`, `E204`) to satisfy $0.6D + 0.6W$ overturning stability.
- **Deflection & Serviceability Limits:**
  - Max relative diaphragm deflection in X: $\delta_X = \mathbf{0.2783\text{ in}} \le 0.55\text{ in}$ limit (49% safety margin).
  - Max relative diaphragm deflection in Y: $\delta_Y = \mathbf{0.5349\text{ in}} \le 0.55\text{ in}$ limit (3% safety margin).
  - Max pier lateral drift: $\Delta = \mathbf{0.118\text{ in}} \le h/400 = 0.84\text{ in}$ limit (86% safety margin).
- **Installed Package Cost:** Total installed package cost is **$240,520.00** ($143,352.00 deck + $35,853.00 chord steel + $36,815.00 embeds + $24,500.00 tie-downs), providing a **$69,480.00 (22.4%) cost buffer** below the $310,000.00 budget cap (OBD §4.7).