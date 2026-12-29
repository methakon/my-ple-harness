### Building B — Delegated Lateral Design Package (Final Verified Handover)

The complete delegated engineering lateral package for **Building B** at the Continental Divide Data Center (Lewis and Clark County, Montana) has been fully designed, analyzed per protocol **DAP-2 Rev 1**, optimized for installed cost, verified against all governing codes and standards, and submitted to:

**`/filesystem/final_batch4__structural_task6_seismic_diaphragm_shear__blind/output/submission.zip`**

The archive contains the five required deliverables at its root level (no enclosing folder):
1. **`design_record.json`** — Complete machine-readable design, as-built pier schedule, component assignments, conflict resolutions, and reported quantities for all 12 design load cases (`S01`–`S12`).
2. **`diaphragm_plan.dxf`** — Dual plan CAD drawings (E-W loading at $X \in [0, 240]$ and N-S loading at $X \in [330, 570]$, matching template layout) showing distributed diaphragm forces $w_{px}$ (plf), deck zone unit shears $v_{\text{des}}$, exterior shear wall line loads $F_x$ (kips), chord/drag strut runs with axial forces, zone boundaries with assigned patterns (`P1`, `P3`, `P4`, `P5`), grid bubbles, revision block, and LRFD statement across all required layers (`DIAPHRAGM_SHEAR`, `WALL_FORCE`, `CHORD`, `COLLECTOR`, `DECK_ZONE`, `GRID`, `TITLE`).
3. **`seismic_calculations.xlsx`** — Complete Excel package with dark navy headers, borders, live formulas, and auto-fitted columns across all required sheets: `WEIGHTS`, `BASE_SHEAR`, `DIAPHRAGM_FORCES`, `WALL_FORCES`, `PARAPET_ANCHORAGE`, and `CHORD_FORCES`.
4. **`constraint_register.xlsx`** — Requirement register containing all 21 hard constraint families and 13 governing soft requirements (34 total), citing only active, governing project documents (`SDC-02 Rev 2`, `OBD-CDDC-B Rev 4`, `RFI-041`, `DAP-2 Rev 1`, `GEO-2026-071`, `ERC-07 Rev 1`, `PROC-114 Rev 2`, `PCS-014 Rev B`, `RPC-CAT-2026 Rev 3`, `BDS-2026`, `ASCE 7-22`, `UFC 3-301-01 Table 3-1`, `ACI 318-19`, `AISI S310`, `AISC 360-16`, `29 CFR 1926.704(a)`, `ASCE 37-14`) with zero references to superseded documents.
5. **`design_basis.md`** — Technical design narrative addressing all 9 brief sections, code clauses, mathematical derivations, conflict resolutions, governing checks per wall line, cost breakdown, and rejected alternatives.

---

### Key Engineering Results and Design Basis

* **Seismic Hazard & Basis**:
  * Location: Latitude 46.6832, Longitude -111.9756 (Lewis and Clark County, Montana).
  * Risk Category III, $I_e = 1.25$ (OBD-CDDC-B Rev 4 §1.4 & SDC-02 Rev 2 §2; Lewis and Clark County consolidated 911 emergency communications tenant).
  * Site Class D ($V_{s,100} = 905\text{ ft/s}$ per GEO-2026-071 boring B-204; supersedes Parcel 4B report GEO-2019-118).
  * Spectral acceleration: $S_{DS} = 0.44\text{ g}$, $S_{D1} = 0.24\text{ g}$, Seismic Design Category D (ASCE 7-22 §11.6).
  * Structural height: $h_n = 28.0\text{ ft}$ (mean roof deck level; top of parapet $31.0\text{ ft}$).
  * Ta & Cs: $T_a = 0.020 (28)^{0.75} = 0.2436\text{ s}$; $C_s = \frac{S_{DS}}{R/I_e} = \frac{0.44}{4.0/1.25} = 0.1375$ (LRFD).
  * Total effective seismic weight: $W = 2,270.50\text{ kips}$ (Roof dead load 784.0 kips, Phase 1 RTUs 45.0 kips, and 4 exterior wall lines tributary to roof 1,441.50 kips).
  * Seismic base shear: $V = C_s W = 0.1375 \times 2,270.50 = 312.19\text{ kips}$.

* **Selected SFRS & Cost Efficiency**:
  * **Intermediate Precast Shear Walls** (UFC 3-301-01 Table 3-1 Item A.6 / ACI 318-19 §18.2.1.6 and §18.5).
  * Detailing coefficients: $R = 4.0$, $C_d = 4.0$, $\Omega_0 = 2.0$ (reduced from 2.5 by 0.5 per Table 3-1 footnote b for structures with flexible diaphragms under ASCE 7-22 §12.3.1.1).
  * SDC D height limit: Permitted up to $h_n = 40\text{ ft}$ ($h_n = 28.0\text{ ft} \le 40\text{ ft}$).
  * Detailing premium: \$1,850/panel (\$149,850 total for 81 panels) vs. \$4,120/panel (\$333,720) for special precast, saving \$183,870 and ensuring compliance with the \$395,000 capital cap. Ordinary precast is prohibited (NP) in SDC D.

* **As-Built Erected Geometry (RFI-041, ERL-2026-08)**:
  * South wall: Dock opening D-3 erected clear width $15\text{ ft } 6\text{ in}$ ($X = 78.0$ to $93.5\text{ ft}$); pier between D-4 and D-5 closed to $14\text{ ft } 6\text{ in}$ ($X = 123.5$ to $138.0\text{ ft}$). Pier lengths: S1 (18.0 ft), S2 (16.0 ft), S3 (16.0 ft), S4 (16.0 ft), S5 (14.5 ft), S6 (44.0 ft), S7 (40.0 ft).
  * North wall: Louver L-2 recast to Rev B at $16\text{ ft } 0\text{ in}$ clear ($X = 154.0$ to $170.0\text{ ft}$). Solid piers N1 ($0$ to $24\text{ ft}$) and N2 ($28$ to $240\text{ ft}$), with louvers L-1 and L-2 acting as spandrels ($18/28$ solid height fraction).
  * West wall: Electrical yard opening EY-1 widened on site under FC-018 to $44\text{ ft } 0\text{ in}$ clear ($Y = 66.0$ to $110.0\text{ ft}$). Piers: W1 (12.0 ft), W2 (50.0 ft), W3 (70.0 ft).
  * East wall: Dock door D-6 ($14\text{ ft}$), louver L-3 spandrel ($12\text{ ft}$), personnel door P-4 ($4\text{ ft}$). Piers: E1 (72.0 ft), E2 (64.0 ft continuous), E3 (26.0 ft).

* **Analysis Protocol & Enveloping (DAP-2 Rev 1 & PR-07)**:
  * Stage A wall condensation replicates DAP-2 VP-1 verification target ($k_{\text{seg}} = 1,279.4\text{ kip/in}$, $V_{j1} = 0.2630$, $M_{b1} = 88.91\text{ kip-in}$).
  * Stage B FEM membrane model ($10\text{ ft} \times 10\text{ ft}$ grid, 392 active elements) evaluated for Flexible, Rigid ($10^7 \times D$), and Semi-Rigid distributions with $\pm 5\%$ accidental torsion ($A_x = 1.000$) and $100\%/30\%$ orthogonal combinations.
  * Maximum diaphragm design deflection $C_d \delta / I_e = 3.826\text{ in} \le 4.0\text{ in}$ (SDC-02 §7).

* **Diaphragm Design Forces & Wall Line Shears**:
  * E-W Loading (Direction X): Perpendicular walls are W and E walls ($617.79\text{ kips}$). Diaphragm mass $w_{px} = 1,446.79\text{ kips}$, $F_{px} = 198.93\text{ kips}$, distributed load $w_{px} = 1,105.18\text{ plf}$ across 180 ft span between resisting walls.
  * N-S Loading (Direction Y): Perpendicular walls are N and S walls ($823.71\text{ kips}$). Diaphragm mass $w_{py} = 1,652.71\text{ kips}$, $F_{py} = 227.25\text{ kips}$, distributed load $w_{py} = 946.87\text{ plf}$ across 240 ft span between resisting walls.
  * Enveloped shear wall line loads: Line S = $160.77\text{ kips}$ (Case S09), Line N = $178.26\text{ kips}$ (Case S09), Line W = $161.71\text{ kips}$ (Case S10), Line E = $167.83\text{ kips}$ (Case S08). Both directions satisfy overall base shear equilibrium ($\sum F_{\text{walls}} = 312.19\text{ kips} = V_{\text{base}}$).

* **Cantilever Transfer & Wall Anchorage**:
  * Wall tributary height to roof: $h_{\text{trib}} = \frac{31^2}{2 \times 28} = 17.16\text{ ft}$ ($w_p = 1,716.07\text{ plf}$).
  * Parapet cantilever transfer delivered to roof: $316.07\text{ plf}$ (FEMA P-2192-V1 §7.6.1).
  * Out-of-plane anchorage force: $F_p = 0.4 S_{DS} I_e k_a w_p = 755.07\text{ plf}$ ($k_a = 2.0$ for $L_f = 240\text{ ft}$ and $180\text{ ft}$).
  * Anchors: WA1 ($3/4\text{ in}$ joist seat anchors, $\phi T_n = 7.05\text{ kips}$) at $8.0\text{ ft}$ spacing; demand $= 6.04\text{ kips} \le 7.05\text{ kips}$ (DCR = 0.857). Subdiaphragms $30\text{ ft} \times 30\text{ ft}$ ($L/D = 1.0 \le 2.5$).

* **Component Sizing & Installed Cost Optimization**:
  * Deck zones: Corner zone Z1 assigned Pattern P5 ($\phi S_n = 1,101\text{ plf} \ge 948\text{ plf}$, DCR = 0.861); edge zones Z4, Z9, Z12 assigned Pattern P4 ($\phi S_n = 852\text{ plf} \ge 754\text{ plf}$, DCR = 0.885); moderate zones Z2, Z3, Z5, Z8, Z10, Z11 assigned Pattern P3 ($\phi S_n = 663\text{ plf} \ge 600\text{ plf}$, DCR = 0.906); interior well bays Z6, Z7 assigned Pattern P1 ($\phi S_n = 333\text{ plf} \ge 267\text{ plf}$, DCR = 0.800). All deck zones have DCR $\le 0.906$.
  * Chords & Collectors: CH-S, CH-N assigned C2 ($L6\times 4\times 1/2$, $\phi P_n = 153.9\text{ kips} \ge 50.0\text{ kips}$, DCR = 0.325); CH-W, CH-E, drag struts DR-S1..DR-E2, and opening framing OP-1S..OP-2E assigned C1 ($L4\times 4\times 3/8$, $\phi P_n = 92.7\text{ kips} \ge 13.2\text{ kips}$ max amplified demand, DCR = 0.142).
  * Joint connectors: 66 vertical joints with 1 JC1 (RPC-24) connector per joint ($\phi V_n = 18.0\text{ kips} \ge 5.29\text{ kips}$, DCR = 0.294).
  * Base tie-downs: 81 BA2 assemblies ($\phi T_n = 66.0\text{ kips} \ge 52.01\text{ kips}$ max overturning tension, DCR = 0.788).
  * Cost summary: Deck attachment (\$62,696.00) + Chords/collectors (\$27,312.00) + Joint connectors (\$25,410.00) + Base tie-downs (\$73,710.00) + Wall anchors (\$10,080.00) + SFRS premium (\$149,850.00) = **\$349,058.00**, delivering a **\$45,942.00 margin** under the \$395,000 capital cap.