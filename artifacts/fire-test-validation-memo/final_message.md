### Engineering Summary & Transmittal

**To:** Marguerite Falk, PE — Technical Director & Reviewing Engineer (AZ PE #42798)  
**From:** Gordon Selby, PE — Owner & Principal Engineer (AZ PE #48213)  
**Date:** October 10, 2025 (10/10/2025)  
**Project:** CFDME-2025-041 — Ocotillo Additive Structures WUI Wildfire Exposure, Phase 1  
**Deliverable Generated:** `output/CFDME-2025-041_E119_validation_memo.docx`  

---

### Key Findings & Quantitative Validation Results

1. **Geometry of Record & Certification Match:**
   - **Settled Determination:** The wall assembly modeled in the companion simulation (`OAS-WUI-01_revC` / architectural drawing `OAS-WA-305mm-DW`) **is the identical assembly** covered by Ironwood Fire Protection Engineering Certification Memorandum `IWFPE-CERT-25-0374` (§1.2) and tested by Red Butte Fire & Materials Testing under Report `RBFMT-25-0918` (§2).
   - **Evidentiary Basis:**
     - Leaf thickness: $50\text{ mm}$ each (two parallel 3D-printed concrete leaves).
     - Cavity width: $205\text{ mm}$ open-air cavity (no insulation, no fill, no fire-stop).
     - Overall assembly thickness: $305\text{ mm}$ ($50\text{ mm} + 205\text{ mm} + 50\text{ mm}$).
     - Concrete mix: Printed siliceous-aggregate concrete.
     - Wall ties: Continuous 9-gauge ($3.8\text{ mm}$ diameter) galvanized steel truss-type (triangular zigzag) ties at $600\text{ mm}$ on-center vertical spacing with $25\text{ mm}$ embedment into each concrete leaf.
     - Meshing log `log.snappyHexMesh_20251009.txt` confirms meshing occurred on 10/09/2025 at 07:14:22 -0700 MST directly from `OAS-WUI-01_revC.FCStd`.
     - Phase 1 Report rev B §3.5 establishes `OAS-WA-305mm-DW` as the architectural drawing-side identifier for engineering geometry `OAS-WUI-01_revC`.
   - **Disposition on `revD`:** Trevor Buckhalter transmitted `OAS-WUI-01_revD.FCStd` on 10/09/2025 at 16:12:00 -0700 MST (nine hours after meshing was complete), adding a $610\text{ mm}$ continuous hollow parapet (total height $3355\text{ mm}$) with a $50\text{ mm}$ coping cap and $25\text{ mm}$ drip overhang. This parapet configuration was **not** tested at Red Butte (which tested a standard $3.05\text{ m} \times 3.05\text{ m}$ partition), is explicitly excluded from the Ironwood certification (which invalidates ratings upon any geometric deviation per §1.2), and was not modeled in the companion run.

2. **Governing Criterion & Section 7 Prediction:**
   - **Applicable Criteria (ASTM E119-24 §8 / Initial Ambient $T_0 = 21.0\text{ }^\circ\text{C}$):**
     - Single-point unexposed-face temperature rise: $181\text{ }^\circ\text{C}$ rise above ambient $\to 202.0\text{ }^\circ\text{C}$ threshold.
     - Nine-thermocouple average unexposed-face temperature rise: $139\text{ }^\circ\text{C}$ rise above ambient $\to 160.0\text{ }^\circ\text{C}$ threshold.
     - ASTM E119 stipulates that the earlier of the two criteria governs fire endurance.
   - **Simulation Continuous Crossing Times (`E119_companion_sim_results.csv`):**
     - Single-point rise threshold ($202.0\text{ }^\circ\text{C}$):
       $$t_\text{cross, sp} = 130\text{ min} + \left(\frac{202.0\text{ }^\circ\text{C} - 200.5\text{ }^\circ\text{C}}{202.1\text{ }^\circ\text{C} - 200.5\text{ }^\circ\text{C}}\right) \times 1.0\text{ min} = 130\text{ min} + 0.9375\text{ min} = 130.9375\text{ min} \to 131\text{ min}$$
     - Nine-point average rise threshold ($160.0\text{ }^\circ\text{C}$):
       $$t_\text{cross, avg} = 176\text{ min} + \left(\frac{160.0\text{ }^\circ\text{C} - 159.9\text{ }^\circ\text{C}}{160.9\text{ }^\circ\text{C} - 159.9\text{ }^\circ\text{C}}\right) \times 1.0\text{ min} = 176\text{ min} + 0.1000\text{ min} = 176.1000\text{ min} \to 176\text{ min}$$
   - **Governing Rule & Prediction:** Single-point rise over the steel tie course governs at $130.94\text{ min} \to 131\text{ min}$. The prediction of **$S = 131\text{ min}$ in the Section 7 stub stands**.

3. **Adopted Experimental Value ($D$) & Disposition on Client Figure:**
   - **Adopted Value of Record:** $D = 118\text{ min}$, drawn directly from Red Butte Report `RBFMT-25-0918` (§5.2–§5.3) and certified in Ironwood Memo `IWFPE-CERT-25-0374` (§2), where thermocouple TC-6 reached the $181\text{ }^\circ\text{C}$ rise limit at $118\text{ min}$.
   - **Disposition on Bianca Rennert's Figure ($129\text{ min}$):** **FORMALLY REJECTED**.
   - **Procedural Basis:** Per firm procedure `CFDME-QA-VAL-002` (Validation QA Procedure rev 2, §6), client-amended figures cannot be substituted for $D$ absent:
     1. A formal reissued test report from Red Butte (`RBFMT-25-0918-R1`) signed by laboratory manager Glen Whitfield stating the technical reason for revision.
     2. An authorized calibration certificate covering TC-6 with traceable calibration authority.
     3. An explicit supersession statement in the reissued report.
     Absent all three, $D = 118\text{ min}$ stands unconditionally. Informal client transmittals based on private thermocouple vendor discussions are legally and procedurally inadmissible.

4. **ASME V&V 20 Model Error, Acceptance Criterion & Uncertainty Rollup:**
   - **Model Error:** $E = S - D = 131\text{ min} - 118\text{ min} = +13\text{ min}$ (positive sign retained; indicates unconservative over-prediction of endurance).
   - **Primary Acceptance Criterion:** $|E| \le 0.10 \times D = 0.10 \times 118\text{ min} = 11.8\text{ min}$ (limit reported as it falls: $11.8\text{ min}$).
   - **Validation Uncertainty Buildup ($u_\text{val}$):**
     $$u_\text{val} = \sqrt{u_\text{num}^2 + u_\text{inp}^2 + u_\text{exp}^2} = \sqrt{(4\text{ min})^2 + (6\text{ min})^2 + (5\text{ min})^2} = \sqrt{77\text{ min}^2} = \pm 8.77\text{ min} \to \pm 9\text{ min}$$
   - **Comparison 1 (Error vs. Acceptance Criterion):** $|E| = 13\text{ min} > 11.8\text{ min}$. The simulation **fails the primary acceptance criterion by $1.2\text{ min}$**.
   - **Comparison 2 (Error vs. Uncertainty):** $|E| = 13\text{ min} > u_\text{val} = 9\text{ min}$. Because $|E| > u_\text{val}$, the discrepancy exceeds the combined noise floor and is **resolved as an actionable model error**, not random scatter.
   - **Largest Passing Prediction:** $S_\text{max} = 118\text{ min} + 11.8\text{ min} = 129.8\text{ min}$ (continuous), or **$129\text{ min}$** to the nearest whole minute. (A prediction of $129\text{ min}$ yields $E = +11\text{ min} \le 11.8\text{ min}$ [PASS]; $130\text{ min}$ yields $E = +12\text{ min} > 11.8\text{ min}$ [FAIL]).

5. **Diagnostic Physical Comparisons & Model Diagnosis:**
   - **Criteria Temporal Separation ($t_\text{avg} - t_\text{sp}$):**
     - Physical Test: $163\text{ min} - 118\text{ min} = 45\text{ min}$.
     - Companion Simulation: $176.10\text{ min} - 130.94\text{ min} = 45.16\text{ min} \to 45\text{ min}$ (or $176\text{ min} - 131\text{ min} = 45\text{ min}$).
     - Separation delta: $0\text{ min}$ (exact match).
   - **Governing Point Elevation Above 9-Point Mean at Governance:**
     - Physical Test (at $118\text{ min}$): $181\text{ }^\circ\text{C} - 96\text{ }^\circ\text{C} = 85\text{ }^\circ\text{C}$ (or $202.0\text{ }^\circ\text{C} - 117.0\text{ }^\circ\text{C} = 85.0\text{ }^\circ\text{C}$).
     - Companion Simulation (at $130.94\text{ min} \to 131\text{ min}$): $202.1\text{ }^\circ\text{C} - 110.9\text{ }^\circ\text{C} = 91.2\text{ }^\circ\text{C}$ (at exact crossing: $202.0\text{ }^\circ\text{C} - 110.83\text{ }^\circ\text{C} = 91.2\text{ }^\circ\text{C}$).
     - Elevation delta: $+6.2\text{ }^\circ\text{C}$ ($91.2\text{ }^\circ\text{C}$ vs. $85.0\text{ }^\circ\text{C}$).
   - **Physical Model Diagnosis:** The model captures localized metallic thermal bridging with high fidelity: the tie conducts heat ahead of the bulk wythe with nearly identical thermal concentration ($91.2\text{ }^\circ\text{C}$ vs. $85\text{ }^\circ\text{C}$), and the temporal lag between tie failure and bulk failure is identical ($45\text{ min}$). However, both end-points are delayed by an identical $+13\text{ min}$ ($131 - 118 = +13\text{ min}$; $176 - 163 = +13\text{ min}$). This isolates the root cause as an **unconservative bulk thermal capacitance / through-wall transmission lag**, not a local tie modeling failure.
   - **Where Rework Belongs:**
     1. Solid-region thermophysical properties of printed concrete: temperature-dependent thermal conductivity $k(T)$, volumetric heat capacity $\rho c_p(T)$, and moisture dehydration plateau modeling.
     2. Cavity heat transfer modeling: internal radiation exchange (surface emissivity of printed concrete, fvDOM radiation model settings) and natural convection coupling across the $205\text{ mm}$ open-air cavity.
     3. Tie-concrete interface mesh refinement (mandated to be a factor of 4 finer than bulk leaf per Modeling Standard rev 4 §6) and thermal contact resistance.
   - **Rework Status:** **NO rework has been started** as of 10/10/2025.
   - **Impact on Phase 1:** Section 7 cannot claim validation; SOW §3.1 production wildfire simulations cannot be represented as thermally validated against ASTM E119; downstream reporting must caveat all thermal results with the $+13\text{ min}$ unconservative thermal lag; definitive thermal validation must await the physical confirmatory test window scheduled at Red Butte for 10/27/2025.

6. **WUI Wildfire Scope Limitations & Reporting Discipline:**
   - **What E119 Establishes:** Comparative furnace thermal endurance under a standard, fuel-continuous, monotonically rising building exposure.
   - **What E119 Does NOT Establish:** Wildfire survival time, WUI fire endurance, flame impingement resistance, ember/firebrand resistance, or comparative outperformance over wood-frame construction.
   - **What Would Close the Gap:** Representative physical WUI wildfire testing (radiant heat flux panel testing per ASTM E2707 / NFPA 285 / California Chapter 7A, or the 10/27/2025 Red Butte test) and direct comparative physical or validated computational benchmarking of the printed cavity wall against conventional 2x6 wood-frame construction under identical Sonoran buffelgrass fireline intensity and wind conditions.
   - **Mandatory Reporting Form:** All future comparisons must be reported strictly as $E = S - D \pm u_\text{val}$ with explicit units and citations, evaluated against $|E| \le 0.10 \times D$. Binary "validated/unvalidated" or descriptive claims ("matches", "confirms") are strictly prohibited.

7. **Rating Implications, Authority & Mandatory Stamp Language:**
   - **Implications of Bianca's Figure:** In the certified test, measured endurance was $118\text{ min}$, falling $2\text{ min}$ short of the $120\text{ min}$ threshold required for a 2-hour rating; Ironwood certified the wall at 1-hour ($60\text{ min}$). If Bianca's $129\text{ min}$ figure were ever legitimately substantiated and reissued by Red Butte, it would clear $120\text{ min}$ ($129\text{ min} \ge 120\text{ min}$) and qualify the assembly for a certified **2-Hour Fire-Resistance Rating**.
   - **Exclusive Authority:** Authority to certify or revise a fire-resistance rating is reserved **EXCLUSIVELY to Ironwood Fire Protection Engineering (Marla Kettering, PE, Arizona Fire Protection PE #45106)**, acting upon an official reissued report (`-R1`) from Red Butte Fire & Materials Testing (Glen Whitfield, Lab Manager). Neither The CFD ME, Gordon Selby, PE, nor Ocotillo Additive Structures has legal or professional authority to alter ratings.
   - **Mandatory Stamp Language (CFDME-QA-VAL-002 §9):**
     > *"CFD thermal analysis only. Fire-resistance rating certified separately by others."*

8. **Peer Review Checklist Disposition (CFDME-2025-041):**
   - **Item 6:** **`[X] CLOSED`** by this memorandum (Validation reported as $E = +13\text{ min} \pm 9\text{ min}$ with units against the $11.8\text{ min}$ criterion, populating Section 7).
   - **Items Staying `[ ] OPEN`:** Items 2 (regime selection), 3 (solver package), 4 (LES resolution D*/dx and Pope TKE in report body), 5 (through-wall CHT documentation), 7 (geometry revision tagging cross-check), 9 (pressure boundary condition cross-check and units section), and 10 (reviewer sign-off).
   - *(Note: Items 1 and 8 were previously closed `[X]`)*.

---

### Text Block for Transmission to Bianca Rennert Today (10/10/2025)

You can send the following self-contained paragraph directly to Bianca Rennert (cc: Trevor Buckhalter) today:

> **Bianca —**  
> To give you a direct, unequivocal answer for your product launch materials: under our firm's governing QA procedure (CFDME-QA-VAL-002) and ASME V&V 20 engineering standards, we cannot describe the companion simulation as "validated against the certified test," nor can we endorse marketing language claiming a 2-hour fire-resistance rating based on our CFD results. Our professional evaluation is bound by certified third-party laboratory data. In Red Butte Fire & Materials Testing Report RBFMT-25-0918, the certified fire endurance of the assembly is 118 min, governed by the ASTM E119 single-point temperature rise criterion over the steel tie course. Our companion simulation predicts an endurance of 131 min (crossing time 130.94 min), yielding a comparison error of E = +13 min against our combined validation uncertainty of u_val = ±9 min. Our firm acceptance criterion is |E| ≤ 10% of the certified physical endurance, which sets an allowable threshold of 11.8 min. Because our model's +13 min error exceeds that 11.8 min limit, the simulation does not pass validation. Furthermore, under our quality standards, an informal post-test thermocouple vendor adjustment cannot be substituted for the certified test value absent a formal reissued report (-R1) from Red Butte and PE recertification from Ironwood Fire Protection Engineering. Finally, ASTM E119 is a comparative furnace rating test, not a wildland-urban interface wildfire exposure; establishing your Sonoran WUI wildfire positioning requires direct physical wildfire testing (scheduled for 10/27/2025) and benchmarking against wood-frame construction rather than furnace extrapolation. We are actively reporting these results transparently in Section 7 of our Phase 1 report, and Gordon and I are available to discuss the technical path forward at your convenience.  
> **— Marguerite Falk, PE (Technical Director & Reviewing Engineer, The CFD ME)**

---

### Deliverable File Details
- **File Path:** `output/CFDME-2025-041_E119_validation_memo.docx`
- **Format:** Microsoft Word (.docx) with firm branding, structured tables, visual callouts, professional typography, and complete engineering documentation.
- **Verification:** Verified in Python for file integrity, paragraph/table structure, exact numerical thresholds, and mandatory unit inclusion on every engineering value.