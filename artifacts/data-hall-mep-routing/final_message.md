### Coordination & Verification Summary: Data Hall `hall_seed000_d000`

Following an exhaustive end-to-end audit against the architectural drawing set (`A-101` through `F-101`), building codes, spatial contracts, and clash/connectivity gates, all deliverables have been authored, validated, and verified.

---

### Delivered Files

1. **`output/solution.py`**
   - **Type**: Self-contained, deterministic Python 3 coordination script.
   - **Dependencies**: `ifcopenshell==0.8.4` and `numpy`.
   - **Runtime**: **~3.7 seconds** (limit: $< 300\text{ s}$), fully headless, zero runtime image reading or external network calls.
   - **CLI Interface**: Accepts target IFC destination via `sys.argv[1]`, defaulting to `output/model.ifc`.

2. **`output/model.ifc`**
   - **Type**: IFC4 STEP physical file (`229,950` bytes, 257 product instances).
   - **Hierarchy**: `IfcProject` $\rightarrow$ `IfcSite` $\rightarrow$ `IfcBuilding` $\rightarrow$ `IfcBuildingStorey`.
   - **Units & Coordinates**: Millimetres project units (`MILLI`, `METRE`), with all `IfcAxis2Placement3D` placement translations authored in **metres** per the modelling contract. All profile representations use 2D profile definitions (`IfcRectangleProfileDef`, `IfcCircleProfileDef`) extruded via `IfcExtrudedAreaSolid`.

3. **`output/reconciliation.json`**
   - **Type**: Diagnostic side-file documenting all numeric tolerances, clearances, equipment schedules, elevations, and rule reconciliations extracted across the seven drawing sheets.

---

### Validation Gates and Engineering Results

| Gate / Requirement | Code / Drawing Rule | Achieved Value in Model | Gate Status |
| :--- | :--- | :--- | :--- |
| **Schema Validation** | IFC4 `express_rules=True` | **0 errors / violations** | **PASS** |
| **Hard Clash Check** | Zero solid overlaps $> 2.0\text{ mm}$ across all 254 elements | **0 clashes** ($0.0\text{ mm}$ max overlap) | **PASS** |
| **Network Connectivity** | 1 connected network per service to entry at West Wall ($X = 0$) | BFS confirms 100% reachable from $(0, Y_{entry}, Z_{CL})$ | **PASS** |
| **Row Length Coverage** | $\ge 80.0\%$ along each row within $2500\text{ mm}$ across row | **$\ge 96.7\%$ to $100\%$** across all 6 rows (within $1500\text{ mm}$) | **PASS** |
| **CRAH Proximity** | CHW within $2500\text{ mm}$ of all perimeter CRAH units | **$1513.3\text{ mm}$ to $2229.9\text{ mm}$** ($\le 2500\text{ mm}$) | **PASS** |
| **Headroom Clearance** | Min $2600\text{ mm}$ under overhead services | **$+3150.0\text{ mm}$** tray underside ($+550.0\text{ mm}$ margin) | **PASS** |
| **Sprinkler Clearance** | $\ge 460\text{ mm}$ below $+4700\text{ mm}$ deflectors | **$467.45\text{ mm}$** below deflectors to CHW pipe top | **PASS** |
| **Tray–Busway Separation**| $\ge 300\text{ mm}$ separation on at least one axis | **$350.0\text{ mm}$ vertical clearance** ($+3600\text{ mm}$ to $+3250\text{ mm}$) | **PASS** |
| **PDU Dedicated Space** | Zero CHW in $1800\text{ mm}$ zone ($Z = 2000$ to $3800\text{ mm}$) above PDUs | **$0\text{ mm}$ inside zone** (lowest overhead CHW is $+4067.45\text{ mm}$) | **PASS** |

---

### Detailed Reconciliation Data

#### 1. Background Coordination Architecture
- **Room Dimensions**: $26700.0\text{ mm}$ ($X$) $\times$ $21000.0\text{ mm}$ ($Y$) $\times$ $5200.0\text{ mm}$ clear ceiling height.
- **Raised Floor (`IfcSlab`, `FLOOR`, `RaisedFloor`)**: Slab thickness $50\text{ mm}$ ($Z \in [-50, 0]\text{ mm}$), finished floor at $Z = 0.0\text{ mm}$, sub-floor slab at $Z = -800.0\text{ mm}$.
- **Structural Columns (`IfcColumn`, `USERDEFINED`, `Column`)**: 6 square concrete columns ($400 \times 400\text{ mm}$) extending full clear height ($Z = 0$ to $+5200\text{ mm}$) at:
  $$(X, Y) \in \{8400, 16800, 25200\} \times \{8400, 16800\}\text{ mm}$$
- **Cabinets / Racks (`IfcFurniture`, `USERDEFINED`, `Rack`)**: 128 units ($600\text{W} \times 1200\text{D} \times 2200\text{H mm}$) placed about footprint centres:
  - **Row A** (22 racks, $Y = [16200, 17400]\text{ mm}$): Faces SOUTH ($-Y$, $180^\circ$).
  - **Row B** (21 racks, $Y = [13200, 14400]\text{ mm}$): Faces NORTH ($+Y$, $0^\circ$).
  - **Row C** (18 racks, $Y = [10800, 12000]\text{ mm}$): Faces SOUTH ($-Y$, $180^\circ$).
  - **Row D** (21 racks, $Y = [7800, 9000]\text{ mm}$): Faces NORTH ($+Y$, $0^\circ$).
  - **Row E** (22 racks, $Y = [5400, 6600]\text{ mm}$): Faces SOUTH ($-Y$, $180^\circ$).
  - **Row F** (24 racks, $Y = [2400, 3600]\text{ mm}$): Faces NORTH ($+Y$, $0^\circ$).
- **Cold Aisle Containment (`IfcCovering`, `USERDEFINED`, `Containment`)**:
  - Three cold aisles (CAC-1, CAC-2, CAC-3 at $Y = 4500, 9900, 15300\text{ mm}$, width $1800\text{ mm}$).
  - Roof panels at $Z \in [2380, 2400]\text{ mm}$; end sliding doors at $X = 1800\text{ mm}$ and $X = 19800\text{ mm}$ from $Z = 0$ to $+2400\text{ mm}$.
- **Perimeter CRAHs (`IfcUnitaryEquipment`, `USERDEFINED`, `CRAH`)**: 4 units ($2400\text{W} \times 1000\text{D} \times 2500\text{H mm}$) along South wall ($Y \in [0, 1000]\text{ mm}$) facing NORTH at $X = 1200, 9500, 17200, 25500\text{ mm}$.
- **PDUs (`IfcElectricDistributionBoard`, `USERDEFINED`, `PDU`)**: 6 units ($1000\text{W} \times 800\text{D} \times 2000\text{H mm}$) at row East ends ($X > 20000\text{ mm}$).
- **Sprinkler Grid (`IfcFireSuppressionTerminal`, `USERDEFINED`, `SprinklerHead`)**: 79 heads total (63 ceiling heads at $+4700\text{ mm}$ and 16 in-containment heads at $+2350\text{ mm}$).

#### 2. MEP Service Network Geometry & Tier Allocations
- **Tier 1 Telecom Cable Tray (`IfcCableCarrierSegment`, `CABLETRAYSEGMENT`)**:
  - Profile: $600\text{ mm wide} \times 100\text{ mm deep}$; $\text{CL} = +3200.0\text{ mm}$ ($Z \in [3150, 3250]\text{ mm}$).
  - Service Entry: $(0, 10400, 3200)\text{ mm}$ through West wall.
  - Distribution: Main West corridor spine ($X = 1000\text{ mm}$, $Y = 5000$ to $15800\text{ mm}$) feeding 3 branches along cold aisles to $X = 19200\text{ mm}$.
  - Total centreline length: $66.4\text{ m}$ (100% overhead plenum).
- **Tier 2 Power Busway (`IfcCableSegment`, `BUSBARSEGMENT`, `ObjectType="Busway"`)**:
  - Profile: $250\text{ mm wide} \times 200\text{ mm deep}$; $\text{CL} = +3700.0\text{ mm}$ ($Z \in [3600, 3800]\text{ mm}$).
  - Service Entry: $(0, 9500, 3700)\text{ mm}$ through West wall.
  - Distribution: Main West corridor spine ($X = 1000\text{ mm}$, $Y = 4100$ to $14900\text{ mm}$) feeding 3 branches along cold aisles to $X = 19200\text{ mm}$.
  - Total centreline length: $66.4\text{ m}$ (100% overhead plenum).
- **Tier 3 Chilled Water Pipe (`IfcPipeSegment`, `USERDEFINED`, `ObjectType="Pipe"`)**:
  - Specification: DN100 steel pipe ($\text{OD} = 114.3\text{ mm}$) $+ 25.4\text{ mm}$ continuous thermal insulation ($\text{Total OD} = 165.1\text{ mm}$, radius $82.55\text{ mm}$).
  - Service Entry: $(0, 9900, 4150)\text{ mm}$ through West wall.
  - Distribution:
    - Overhead network ($\text{CL} = +4150.0\text{ mm}$, $Z \in [4067.45, 4232.55]\text{ mm}$): Main West spine ($X = 1000\text{ mm}$, $Y = 2000$ to $15300\text{ mm}$) feeding 3 overhead branches along cold aisles to $X = 19200\text{ mm}$ ($68.9\text{ m}$).
    - Transition riser: Vertical drop from $+4150.0\text{ mm}$ to $-400.0\text{ mm}$ at $(1000, 2000)\text{ mm}$ ($4.55\text{ m}$).
    - Under-floor CRAH header ($\text{CL} = -400.0\text{ mm}$, $Z \in [-482.55, -317.45]\text{ mm}$): Eastward run along South perimeter corridor from $X = 1000\text{ mm}$ to $X = 25500\text{ mm}$ at $Y = 2000\text{ mm}$ ($24.5\text{ m}$).
  - Total centreline length: $97.95\text{ m}$ ($73.45\text{ m}$ overhead/riser, $24.50\text{ m}$ under-floor plenum).