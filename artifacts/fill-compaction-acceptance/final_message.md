### Executive Summary & Deliverable

**Deliverable File:**  
`/filesystem/Thelbridge_Materials_Acceptance_Fill_Compaction_2026-0708.docx`  
Generated directly from `/filesystem/Thelbridge_Materials_Acceptance_Record_TEMPLATE.docx`, preserving all Thelbridge house formatting, styles, typographic hierarchy, headers, and signature conventions.

**Contractual & Quality Disposition:**  
**REJECTED**  
*(In accordance with Thelbridge Project Management Services quality register conventions, the disposition is strictly designated as `ACCEPTED` or `REJECTED`; the term "approved" is reserved exclusively for the Structural Engineer of Record, Calloway Braddock / Gregory Nash, PE).*

Verification Register **Item 054** remains **OPEN (NON-CONFORMING / REJECTED)** on `Thelbridge_Verification_Register_PkgA.xlsx` pending contractor rework, retesting, and report reissuance.

---

### 1. Acceptance Basis Used and Numerical Limits Produced

#### A. Acceptance Basis
Under **Specification Section 31 20 00, *Earth Moving*, Rev.3 (dated 03/06/2026)**:
- **Article 1.2.A.1:** Disqualifies ASTM D698 (Standard Proctor) as an acceptance standard, stating it is cited for historical borrow characterization only.
- **Article 1.2.A.2 & Article 2.1.D:** Designates **ASTM D1557 Method C (Modified Proctor)** as the governing laboratory reference compaction standard for all Package A structural fill.
- **Article 1.3.E & Article 1.4.C (Placed-Material Correspondence):** Strictly mandates that the laboratory maximum dry density and optimum moisture content used as acceptance denominators must be determined by ASTM D1557 Method C on the specific material *actually placed* in the field.
- **Article 3.4.B (Acceptance Criteria):** Establishes dual independent criteria that must be simultaneously satisfied at each test location:
  1. *In-place dry density:* Not less than **95%** of ASTM D1557 Method C maximum dry density ($\gamma_{d,\max}$).
  2. *In-place moisture content:* Within **$-1.0\%$ to $+2.0\%$** of ASTM D1557 Method C optimum moisture content ($w_{\mathrm{opt}}$).
- **Article 3.4.D (Mandatory Interpretation):** Forbids accepting any test location on density alone or moisture alone; both must independently pass.
- **Article 3.4.C.3:** Strictly prohibits averaging isolated failing tests with adjacent passing tests.

#### B. Produced Numerical Limits
Based on the governing ASTM D1557 Method C laboratory curve for the placed material (**Vantree Report No. VMT-25-0918-P04**):
- **Laboratory Maximum Dry Density ($\gamma_{d,\max}$):** $128.4\text{ pcf}$
- **Laboratory Optimum Moisture Content ($w_{\mathrm{opt}}$):** $9.2\%$
- **Minimum In-Place Dry Density Limit:**  
  $$\gamma_{d,\text{req}} = 0.95 \times 128.4\text{ pcf} = 121.98\text{ pcf} \implies \mathbf{122.0\text{ pcf}} \quad (\ge 95.0\%\text{ compaction})$$
- **Allowable In-Place Moisture Content Range:**  
  $$[w_{\mathrm{opt}} - 1.0\%, w_{\mathrm{opt}} + 2.0\%] = [9.2\% - 1.0\%, 9.2\% + 2.0\%] \implies \mathbf{8.2\%\text{ to }11.2\%}$$
  *(Permissible deviation from optimum: $\Delta w = w - w_{\mathrm{opt}} \in [-1.0\%, +2.0\%]$)*

---

### 2. What in the Record Establishes That Basis

1. **Borrow Source Identification & RFI 079 Approval:**
   Rowan Bay Constructors' Placement Log `Fill_Placement_Records_BlockA_SlabOnGrade.xlsx` (Cover Entry 23 and Notes Sheet Note 4) identifies the structural fill as drawn from the *"Stockpile north of Block C - approved for reuse per RFI 079 (closed 10/10/2025)."* Letter TPM-25-079 confirmed this on-site granular borrow meets Package A structural fill gradation ($9.4\%$ passing No. 200 sieve, non-plastic, USCS dual classification **SM / SW-SM**, well-graded silty sand and gravel).
2. **Contractor Operating Log Proctor of Record:**
   Cover Entry 24 and Notes Sheet Note 5 of Log RB-FPR-BA-2026 explicitly declare:  
   *"Governing Proctor reference: Vantree Materials Testing Report VMT-25-0918-P04, ASTM D1557 Method C, $\gamma_{d,\max} = 128.4\text{ pcf}$, $w_{\mathrm{opt}} = 9.2\%$."*
3. **Laboratory Report Explicit Supersession:**
   Section 7 of Vantree Report VMT-25-0918-P04 (dated 09/18/2025, sealed by Talia Brennard, PE) explicitly certifies:  
   *"The reported maximum dry density of 128.4 pcf and optimum moisture content of 9.2 % constitute the laboratory reference values for percent-compaction determinations on Package A structural fill... This result supersedes any earlier Proctor result for structural fill on Package A. Field compaction acceptance shall be evaluated against these values in accordance with Specification Section 31 20 00, Article 3.4.B."*
4. **Thelbridge Verification Register Baselines:**
   Register Item 012 confirmed ASTM D1557 Method C (VMT-25-0918-P04) as the governing standard for structural fill; Item 027 reaffirmed that dual density and moisture criteria bind independently under Article 3.4.B; and Item 054 tasked this review with verifying that field density results are evaluated against the appropriate laboratory reference standard.
5. **Contractual Disqualification of Vantree's Cited Curve:**
   In Field Density Report SF-26-0708, Vantree incorrectly cited Report VMT-2024-0403-P1B ($\gamma_{d,\max} = 118.6\text{ pcf}$, $w_{\mathrm{opt}} = 12.1\%$). That curve is invalid because:
   - It was run per ASTM D698 Method A (Standard Proctor: $12,375\text{ ft-lbf/ft}^3$ effort vs. $56,000\text{ ft-lbf/ft}^3$ modified effort), which is expressly excluded by Spec 31 20 00 Article 1.2.A.1.
   - It characterized Phase 1 Wexford Ridge borrow, which is a **CL-ML silty clay** ($68\%$ passing No. 200, $\mathrm{PI} = 11$), violating the placed-material correspondence mandates of Articles 1.3.E, 1.4.C, and 2.1.D.

---

### 3. Evaluation of Testing and Results

#### A. Adequacy of Field Testing Execution
- **Testing Frequency (Spec 31 20 00 Art. 3.7.A.1):**  
  Pad plan area is $11,400\text{ sf}$ (Grids B–G / 1–5). Spec requires 1 test per $5,000\text{ sf}$ per lift, minimum 3 tests per lift ($11,400 / 5,000 = 2.28 \implies 3\text{ tests minimum}$). Vantree performed **4 tests** (FD-14 to FD-17), or 1 test per $2,850\text{ sf}$. **Frequency is SUFFICIENT.**
- **Physical Test Procedure & Calibration (Art. 1.2.A.3 & 1.4.B):**  
  Testing was conducted per ASTM D6938 direct transmission (6-inch probe depth, 60-second count time) using Troxler Model 3440 (SN 34-047162), factory-calibrated 02/06/2026, with daily on-site standard counts ($2,478$ density, $738$ moisture) within manufacturer tolerances. **The physical measurements of dry density ($\text{pcf}$) and moisture ($\%$) are methodologically valid.**

#### B. Deficiencies of Field Density Report SF-26-0708
Report SF-26-0708 as issued is **INSUFFICIENT and DEFECTIVE**:
1. It cited an excluded standard (ASTM D698 Standard Proctor).
2. It applied a cohesive clay curve to granular structural fill.
3. It completely omitted in-place moisture compliance evaluation (evaluating density alone).
4. It erroneously certified Lift 6 as "PASS" based on artificially depressed denominators ($118.6\text{ pcf}$ vs. $128.4\text{ pcf}$), masking true performance.

#### C. Results Re-evaluated Against Specification 31 20 00 Article 3.4.B

| Test ID | Location (Grid / Elev.) | Measured Field Values | Vantree Report SF-26-0708 (Erroneous D698 Basis) | Spec 31 20 00 Density ($\ge 122.0\text{ pcf}$) | Spec 31 20 00 Moisture ($8.2\% - 11.2\%$) | Dual-Criteria Determination |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **FD-14** | Grid B-3<br>El. 748.6 ft | $\gamma_d = 124.8\text{ pcf}$<br>$w = 6.1\%$ | $105.2\%$ Compaction<br>Reported PASS (Moisture N/A) | $97.2\%$ Compaction<br>($+2.8\text{ pcf}$ above min)<br>**PASS** | $\Delta w = -3.1\%$<br>($2.1\%$ dry of limit)<br>**FAIL** | **FAIL**<br>*(Moisture Non-conformance)* |
| **FD-15** | Grid D-5<br>El. 748.6 ft | $\gamma_d = 123.5\text{ pcf}$<br>$w = 9.8\%$ | $104.1\%$ Compaction<br>Reported PASS (Moisture N/A) | $96.2\%$ Compaction<br>($+1.5\text{ pcf}$ above min)<br>**PASS** | $\Delta w = +0.6\%$<br>(Within target window)<br>**PASS** | **PASS**<br>*(Dual Independent Pass)* |
| **FD-16** | Grid F-4<br>El. 748.6 ft | $\gamma_d = 122.9\text{ pcf}$<br>$w = 10.4\%$ | $103.6\%$ Compaction<br>Reported PASS (Moisture N/A) | $95.7\%$ Compaction<br>($+0.9\text{ pcf}$ above min)<br>**PASS** | $\Delta w = +1.2\%$<br>(Within target window)<br>**PASS** | **PASS**<br>*(Dual Independent Pass)* |
| **FD-17** | Grid G-2<br>El. 748.6 ft | $\gamma_d = 126.1\text{ pcf}$<br>$w = 5.8\%$ | $106.3\%$ Compaction<br>Reported PASS (Moisture N/A) | $98.2\%$ Compaction<br>($+4.1\text{ pcf}$ above min)<br>**PASS** | $\Delta w = -3.4\%$<br>($2.4\%$ dry of limit)<br>**FAIL** | **FAIL**<br>*(Moisture Non-conformance)* |
| **Summary** | **Block A Pad**<br>11,400 sf | $\gamma_{d,\text{avg}} = 124.3\text{ pcf}$<br>$w_{\text{avg}} = 8.0\%$ | Erroneous Certification:<br>All 4 Tests PASS (Density only) | **4 of 4 PASS**<br>($100\%$ density compliance) | **2 of 4 FAIL**<br>($50\%$ moisture failure) | **REJECTED**<br>*(Spec 31 20 00 Art. 3.4.B/D)* |

#### D. Root Cause & Geotechnical Significance
The non-conforming tests are concentrated along the exposed perimeter edges (FD-14 at Grid B-3 on the west; FD-17 at Grid G-2 on the southeast). An 8-day placement hiatus (06/30 to 07/08), high ambient temperatures ($84^\circ\text{F}$), and solar desiccation caused rapid surface drying that was not adequately compensated by water-truck conditioning prior to rolling. 

While heavy rolling achieved passing dry densities, **compacting granular fill $>3\%$ dry of optimum creates an unstable, open-pore soil fabric with apparent cohesion that is subject to wetting collapse ("hydro-collapse")** upon post-construction saturation (e.g., from underslab condensation, capillary groundwater rise from El. 742.0 ft, or utility leaks). This hydro-collapse risks non-uniform post-construction settlement exceeding the $1.0\text{ in}$ total / $0.5\text{ in}$ differential settlement tolerances of Spec 31 20 00 Article 3.6, leading to slab cracking.

---

### 4. Mandatory Pre-requisites Before Anything Can Be Built on this Fill

Under **Specification Section 31 20 00 Articles 1.6.B, 3.4.A, 3.4.C, 3.7.B, 3.7.C, and 3.8.A**, and the Program Director's directive of 07/06/2026, **NO PERMANENT CONSTRUCTION**—specifically including placement of the 3/4-inch crushed stone capillary break drainage course (Article 2.3), underslab vapor barrier, reinforcement, or cast-in-place concrete slab-on-grade (Section 03 30 00)—may proceed until ALL of the following six (6) requirements are completed and documented in hand:

1. **Non-Conformance Notice (NCR) Issuance:**  
   Thelbridge will issue formal Non-Conformance Notice NCR-PA-024 to Rowan Bay Constructors and Vantree Materials Testing citing Spec 31 20 00 Articles 1.4.C, 3.4.B, 3.4.D, and 3.7.B.
2. **Remedial Rework of Lift 6 Non-Conforming Zones:**  
   Rowan Bay must scarify Lift 6 to its full compacted depth (minimum $7.2\text{ in}$) across Grids B-3, G-2, and adjacent dry perimeter zones extending at least 25 ft inward; apply water uniformly via distributor truck; thoroughly blade/disk blend to bring moisture into the specified range of **$8.2\%\text{ to }11.2\%$** (target $9.2\%$); and recompact using the approved test-strip pattern (minimum 6 passes CS56B smooth-drum + 4 passes pneumatic roller) per Article 3.4.C.1.
3. **Independent Verification Retesting:**  
   Vantree must perform ASTM D6938 direct-transmission nuclear-gauge retests at the reworked locations (including original coordinates at Grids B-3 and G-2, plus boundary verification), demonstrating that **both** in-place dry density ($\ge 122.0\text{ pcf}$) **and** in-place moisture ($8.2\%\text{ to }11.2\%$) independently pass per Article 3.4.C.2.
4. **Reissuance of Compliant Field Density Report:**  
   Vantree must reissue Report SF-26-0708 (as Rev.1 or Retest Report SF-26-0708-R1) correctly citing ASTM D1557 Method C (VMT-25-0918-P04: $\gamma_{d,\max}=128.4\text{ pcf}$, $w_{\mathrm{opt}}=9.2\%$), tabulating moisture deviations from optimum ($\Delta w$), documenting passing retest results with dual-criteria PASS dispositions, sealed and signed by Talia Brennard, PE, per Article 3.7.B.
5. **Finished Grade and Surface Protection Verification:**  
   Rowan Bay field engineering must survey the $11,400\text{ sf}$ pad verifying finished subgrade conforms to El. 748.6 ft within $\pm 0.1\text{ ft}$ tolerance, and Thelbridge/Vantree must jointly inspect the surface to verify freedom from desiccation cracking, softening, or construction traffic disturbance per Article 3.8.A.
6. **Formal Written Hold-Point Release from Thelbridge:**  
   Adrian Vance (Project Engineer / Owner's Representative) must execute a written hold-point release on Thelbridge letterhead formally closing Verification Register Item 054 and distributing it to Rachel Marlbeck (Owner) and Steven Kendrow (Contractor). Only upon receipt of this release is Rowan Bay authorized to proceed with capillary break stone placement.

---

### 5. Document Structure & Record Verification

The finalized Materials Acceptance Record saved at `/filesystem/Thelbridge_Materials_Acceptance_Fill_Compaction_2026-0708.docx` contains:
- **Header Block:** Fully populated with To (Adrian Vance), From (Karen Tarbray), Date (07/15/2026), Subject, and Project Directory Standing Lists 5.3 & 5.4 Distribution.
- **Section 1 (PURPOSE):** Defines closure of Register Item 054 ahead of 07/20/2026, placement scope, testing scope, and determination objectives.
- **Section 2 (DOCUMENTS REVIEWED):** A 13-row structured table detailing all 12 referenced specifications, reports, logs, and correspondence.
- **Section 3 (BASIS OF REVIEW):** Comprehensive citations of Spec 31 20 00 clauses, establishment of the ASTM D1557 Method C baseline ($128.4\text{ pcf}$ / $9.2\%$), derivation of limits ($\ge 122.0\text{ pcf}$, $8.2\% - 11.2\%$), and the project record establishing this basis.
- **Section 4 (FINDINGS):** Numbered Findings 1 through 7 with document and page citations, test frequency and nuclear gauge execution adequacy, the full Lift 6 re-evaluation table, spatial/environmental drying analysis, and reporting insufficiency.
- **Section 5 (CONCLUSION AND RECOMMENDATION):** Prominent determination callout box, explicit **REJECTED** determination, technical rationale, and the detailed six-point mandatory hold-point pre-requisites.
- **Sign-off Block:** Certified by Karen Tarbray, Materials / QA Reviewer, Thelbridge Project Management Services, dated 07/15/2026.