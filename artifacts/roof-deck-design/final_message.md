# DC-2 Helena Data Centre (Building A) — Roof Deck Design Deliverable Summary

The structural roof deck package for Building A of the DC-2 data centre in Lewis and Clark County, Montana, has been designed, coordinated against the current governing project documents, modeled using 2D in-plane finite element analysis, optimized for constructability and installed cost, and packaged into the required deliverable:

**Primary Deliverable File:**
`/filesystem/final_batch4__structural_task7_roof_deck_design__blind/output/submission.zip`

The archive contains the four required deliverables at its root:
1. `deck_design.xlsx` — Complete deck design workbook with sheets `Zones`, `DesignBasis`, `Drifts`, `CalcSummary`, `Diaphragm`, and `BOM`.
2. `roof_deck_plan.dxf` — AutoCAD framing and deck zoning plan in feet with layers `S-DECK-ZONE`, `S-DECK-TEXT`, `S-FRAMING`, and `S-OPENING`.
3. `constraint_register.xlsx` — 110 verified governing engineering requirements on sheet `Register`.
4. `design_basis.md` — Comprehensive technical narrative detailing document hierarchy, load calculations, finite element modeling, semi-rigid classification, and zoning decisions.

---

## Key Results and Design Basis

### 1. Document Precedence and Conflict Resolution
- **Current Revisions (Transmittal T-118):** `EOR-DC-RD-01 Rev 2`, `LAT-2026-003 Rev 1`, `SNOW-2026-014 Rev 0`, `A-201 Rev C`, `S-101 Rev 3`, `M-401 Rev C`, and `DC2-A-STR Model Rev C` govern. Superseded revisions (including A-201 Rev B, S-101 Rev 2, and EOR-DC-RD-01 Rev 1) were completely excluded.
- **Geometry of Record:** The IFC coordination model `DC2-A-STR_Roof_Structure_Model_RevC.ifc` governs framing, openings, and equipment geometry. In particular, the screen wall `SCR-N` relocated in A-201 Rev C to $y = 164.0\text{ ft}$ governs over earlier drawings.
- **Procurement Limit (OBD-DC2-A Cl. 5):** 9-week site release allowance prohibits 16-gage deck (14-week mill order lead time). 18-gage deck (4 weeks ex stock, Pocatello, ID) governs.

### 2. Design Basis Values (`DesignBasis`)
| Parameter | Key | Value | Reference Clause |
|---|---|---|---|
| Ground Snow Load | `PG_PSF` | `63` | SNOW-2026-014 Rev 0 Table 6-1, EOR-DC-RD-01 Cl. 5.1 |
| Snow Exposure Factor | `CE` | `0.90` | EOR-DC-RD-01 Cl. 5.1 (Terrain C, partially exposed) |
| Snow Thermal Factor | `CT` | `1.0` | EOR-DC-RD-01 Cl. 5.1 (Continuously heated) |
| Snow Importance Factor | `IS` | `1.10` | EOR-DC-RD-01 Table 2-1 (Risk Category III) |
| Flat Roof Snow Load | `PF_PSF` | `43.66` | $p_f = 0.7 C_e C_t I_s p_g = 43.659\text{ psf}$ |
| Snow Density | `GAMMA_PCF` | `22.19` | $\gamma = 0.13(63) + 14 = 22.19\text{ pcf}$ |
| Unreduced Roof Live Load | `LR_PSF` | `20` | UFC 3-301-01 Table E-1, EOR-DC-RD-01 Cl. 4.1, 4.2 |
| Velocity Pressure at $h=32\text{ ft}$ | `QH_PSF` | `29.93` | $q_h = 0.00256 K_z K_{zt} K_d K_e V^2$, $V=115\text{ mph}$ |
| C&C Zone Dimension $a$ | `A_ZONE_FT` | `12.8` | $a = \min(0.1 \times 180, 0.4 \times 32) = 12.8\text{ ft}$ |
| Design Spectral Acceleration | `SDS` | `0.44` | EOR-DC-RD-01 Table 7-1, LAT-2026-003 Section 5 |
| Seismic Importance Factor | `IE` | `1.25` | EOR-DC-RD-01 Table 2-1, Table 7-1 |
| Response Modification Coeff. | `R` | `3.25` | EOR-DC-RD-01 Table 7-1 (OCBF system) |
| Effective Seismic Weight | `W_SEISMIC_PSF` | `26.732` | $18.0\text{ psf (DL)} + 0.20(43.66\text{ psf snow}) = 26.732\text{ psf}$ |
| Diaphragm Design Force | `FPX_KIP` | `195.43` | $F_{px} = C_s W = 0.16923 \times 1,154.82\text{ kip}$ |
| Wind Force Along X | `WIND_X_KIP` | `118.0` | LAT-2026-003 Table 4-1 |
| Wind Force Along Y | `WIND_Y_KIP` | `152.0` | LAT-2026-003 Table 4-1 |
| Diaphragm Classification | `DIAPHRAGM_CLASS` | `SEMI-RIGID` | $\Delta_{\text{MDD}} \le 2.0 \Delta_{\text{ADVE}}$ (EOR-DC-RD-01 Cl. 9.3) |

### 3. Drift Surcharges (`Drifts`)
Evaluated across all 4 wind directions (EOR-DC-RD-01 Cl. 5.4, 5.5; clear height $h_c = h - 1.968\text{ ft}$):
- **`MEP-PH-1` face `W` ($x = 60.0\text{ ft}$):** Leeward drift governs ($l_u = 120.0\text{ ft}$). $h_d = 4.700\text{ ft} \le h_c = 10.032\text{ ft}$. Peak surcharge $= \mathbf{104.3\text{ psf}}$, width $w = 18.8\text{ ft}$, bounding coordinates from $\mathbf{60.0\text{ ft}}$ to $\mathbf{41.2\text{ ft}}$.
- **`SCR-N` face `S` ($y = 164.0\text{ ft}$):** Windward drift governs ($l_u = 164.0\text{ ft}$). $0.75 h_d = 4.035\text{ ft} > h_c = 4.032\text{ ft}$ (truncated). Peak surcharge $= \mathbf{89.5\text{ psf}}$, width $w = 16.2\text{ ft}$, bounding coordinates from $\mathbf{164.0\text{ ft}}$ to $\mathbf{147.8\text{ ft}}$.
- **`PARAPET` face `N` ($y = 180.0\text{ ft}$ inside):** Windward drift ($l_u = 180.0\text{ ft}$). $0.75 h_d = 4.198\text{ ft} > h_c = 1.532\text{ ft}$ (truncated). Peak surcharge $= \mathbf{34.0\text{ psf}}$, width $w = 8 h_c = 12.3\text{ ft}$, bounding coordinates from $\mathbf{180.0\text{ ft}}$ to $\mathbf{167.7\text{ ft}}$.
- **`RTU-1` face `E` ($x = 36.0\text{ ft}$):** Windward drift governs ($l_u = 204.0\text{ ft}$). $0.75 h_d = 4.424\text{ ft} \le h_c = 5.032\text{ ft}$. Peak surcharge $= \mathbf{98.2\text{ psf}}$, width $w = 17.7\text{ ft}$, bounding coordinates from $\mathbf{36.0\text{ ft}}$ to $\mathbf{53.7\text{ ft}}$.

---

## Deck Zoning, Structural Validation, and Bill of Materials

### 1. Zoning Layout (`Zones`)
The roof ($240\text{ ft} \times 180\text{ ft}$) is partitioned into **13 non-overlapping rectangles** grouped into **2 zones**, covering exactly $42,192\text{ sf}$ net of openings RO-1 ($[96, 108]\times[48, 60]$), RO-2 ($[132, 144]\times[120, 132]$), and RO-3 ($[180, 210]\times[60, 84]$):

1. **`Z-CORNER-EAST`** (18-gage, `36/9`, `SCREW-10`, 4 connectors/span, $G' = 37.8\text{ kip/in}$, $\phi_d S_n = 1,039.5\text{ plf}$):
   - Rectangles: $[0, 30] \times [0, 30]$ (SW corner), $[0, 30] \times [150, 180]$ (NW corner), $[210, 240] \times [0, 180]$ (East shear & drift strip).
   - Area: $7,200\text{ sf}$.
   - Satisfies Zone 3 corner uplift ($94.9\text{ psf} \le 119.8\text{ psf}$ capacity), maximum S08 shear along grid 9 ($942.0\text{ plf} \le 1,039.5\text{ plf}$ capacity), and SCR-E drift ($160.9\text{ psf} \le 177.0\text{ psf}$ capacity).
2. **`Z-PERIM-DRIFT`** (18-gage, `36/7`, `SCREW-10`, 3 connectors/span, $G' = 26.8\text{ kip/in}$, $\phi_d S_n = 742.7\text{ plf}$):
   - Rectangles: $[0, 30] \times [30, 150]$, $[30, 210] \times [0, 48]$, $[30, 210] \times [132, 180]$, $[30, 96] \times [48, 132]$, $[96, 108] \times [60, 132]$, $[108, 132] \times [48, 132]$, $[132, 144] \times [48, 120]$, $[144, 180] \times [48, 132]$, $[180, 210] \times [48, 60]$, and $[180, 210] \times [84, 132]$.
   - Area: $34,992\text{ sf}$.
   - Satisfies boundary/opening mandates ($\ge 36/7, n_s \ge 3$), Zone 2 uplift ($67.9\text{ psf} \le 93.1\text{ psf}$ capacity), and drift gravity loads ($160.9\text{ psf} \le 177.0\text{ psf}$ capacity).
   - **Crucial Collector Protection:** Using Pattern `36/7` along Grid A between $x=30$ and $210\text{ ft}$ softens the load transfer to frames BF-X1/X2, limiting unamplified collector force to $28.57\text{ kip}$ and amplified force to $\mathbf{57.14\text{ kip} \le 58.0\text{ kip}}$ bolted splice capacity.

### 2. Calculation Summary (`CalcSummary`)
| Zone ID | Governing Scenario | Shear Demand (plf) | Shear Capacity (plf) | Gravity Demand (psf) | Gravity Capacity (psf) | Uplift Demand (psf) | Uplift Capacity (psf) |
|---|---|---|---|---|---|---|---|
| `Z-CORNER-EAST` | `S04` | 942.0 | 1039.5 | 160.9 | 177.0 | 94.9 | 119.8 |
| `Z-PERIM-DRIFT` | `S02` | 587.0 | 742.7 | 160.9 | 177.0 | 67.9 | 93.1 |

### 3. Diaphragm Lateral Scenarios Summary (`Diaphragm`)
| Scenario | Direction | Max Shear (plf) | Max Deflection (in) | Chord Force (kip) | Collector Force (kip) | Classification |
|---|---|---|---|---|---|---|
| `S05` (Wind X) | X | 320.6 | 0.49 | 14.23 | 14.23 | `SEMI-RIGID` |
| `S06` (Wind Y) | Y | 684.3 | 1.03 | 17.00 | 17.00 | `SEMI-RIGID` |
| `S07` (Seismic X) | X | 525.3 | 0.83 | 28.57 | 28.57 | `SEMI-RIGID` |
| `S08` (Seismic Y) | Y | 942.0 | 1.38 | 22.49 | 22.49 | `SEMI-RIGID` |
| `S10` (Seismic X Amplified) | X | 525.3 | 0.83 | 28.57 | 57.14 | `SEMI-RIGID` |

*Note on Capacities:* Chord capacity $= 38.0\text{ kip}$ (splice governs); collector capacity $= 58.0\text{ kip}$ (splice governs); deflection limit $= 1.60\text{ in}$. All are fully satisfied with positive reserve.

### 4. Bill of Materials and Installed Cost (`BOM`)
- `deck area 18 gage`: $42,192\text{ sf}$ (at $\$4.42/\text{sf} = \$186,488.64$)
- `support fasteners`: $17,208\text{ ea}$ (at $\$1.35/\text{ea} = \$23,230.80$)
- `sidelap connectors`: $7,432\text{ ea}$ (at $\$1.15/\text{ea} = \$8,546.80$)
- **Indirect Set-up Costs:**
  - Zone Set-up ($2 \times \$900$): $\$1,800.00$
  - Rectangle Set-up ($13 \times \$260$): $\$3,380.00$
  - Gage Set-up ($1 \times \$4,800$): $\$4,800.00$
  - Pattern Set-up ($2 \times \$1,400$): $\$2,800.00$
  - Total Indirects: $\$12,780.00$
- **Total Installed Cost:** $\mathbf{\$231,046.24}$

The deliverable package has been audited and verified for exact schema conformity, layer and geometry integrity, numerical accuracy, and 100% compliance with all hard and soft constraints.