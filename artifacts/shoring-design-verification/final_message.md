# Executive Verification Summary

**To:** Rachel Marlbeck, University Program Director, Thornbury State University, Office of Capital Programs  
**From:** A. Vance (Adrian Vance, PE), Project Engineer (Structural/Geotechnical), Thelbridge Project Management Services  
**Date:** 07/20/2026  
**Subject:** Verification Review of Package A Register Item 048 — Block B Plant-Room Support of Excavation Design (Submittal 31-SH-B Rev.1 and Rev.2 Supplement KE-L-2026-0713)  
**Deliverable File Generated:** `/filesystem/Thelbridge_Verification_Memo_Item048_BlockB.docx` (25.8 KB; Microsoft Word `.docx` generated on the official memorandum form preserving all sections)  
**Register File Updated:** `/filesystem/Birchwood/PackageA/00_Program/Thelbridge_Verification_Register_PkgA.xlsx` (Item 048, Row 50)

---

## 1. Executive Determination and Register Disposition

- **Formal Determination:** Package A Register Item 048 **CANNOT BE VERIFIED** on the basis of Submittal 31-SH-B Rev.1 as supplemented by Revision 2 (Letter Reference KE-L-2026-0713, dated 07/13/2026). Verification is formally **WITHHELD / DISAPPROVED**.
- **Item Status on Package A Register:** **OPEN** (Revise and Resubmit). In accordance with the Owner's Directive of 07/06/2026 and project hold-point rules, the item **remains open and shall not be closed**.
- **Impact on 08/10/2026 Planned Excavation Start:** The Contractor’s planned excavation start of **08/10/2026 CANNOT PROCEED and is FROZEN**. Re-engineering an internally braced support system, preparing a compliant dewatering and depressurization plan, obtaining an Ohio EPA NPDES discharge permit, and completing SEOR pile capacity reconciliations will require a critical-path postponement of **4 to 6 weeks**, shifting the earliest viable excavation start to **mid-to-late September 2026**.

---

## 2. Key Findings and Engineering Working

A comprehensive verification of Kesterline’s Revision 2 Supplement against the project geotechnical record (GIR KGI-2024-0417 Rev.2), field groundwater monitoring (Report KGI-FO-2026-0528), structural design basis (CB-DBM-001 Rev.2), and as-built foundation records (S-101 Rev.4, S-201 Rev.4, CB-GEO-004 Rev.0, RBC-BB-PIR-2025) reveals **five fatal engineering non-conformances**:

```
                                [SOE REVIEW SUMMARY: ITEM 048]
                                              │
       ┌──────────────────────────────────────┼──────────────────────────────────────┐
       ▼                                      ▼                                      ▼
1. BASE HEAVE (R2.2)               2. DRIVING PRESSURES (R2.3)            3. TOE EMBEDMENT (R2.4)
   • 6.0' Clay Plug (W=720 psf)       • Surcharge q = 250 psf                • Clay net passive: pn = 2,494 psf
   • Resisting 0.9W = 648 psf         • Water table at El. 742.0             • D = 6.5' -> Tip at El. 719.5
   • Target Head 726.5: u=405.6 psf     Pw = 7,987 lb/ft (yw = 14.17')       • Rotational MR = 368,800 ft-lb/ft
     FS = 648 / 405.6 = 1.60 ≥ 1.50   • Layered Soil: Psoil = 11,623 lb/ft     FS = 1.55 ≥ 1.50 (Math OK)
   • Ambient Head 738.0: u=1,123 psf  • Total P = 19,610 lb/ft               • FATAL: Tip El. 719.5 punctures
     FS = 648 / 1,123 = 0.58 (BLOWOUT)  MD = 237,293 ft-lb/ft                  aquifer top (El. 720.0) by 0.5'
   • Trigger Head 727.0: u=436.8 psf  • STATUS: CARRIED FORWARD                Punctures aquitard! Breach of
     FS = 648 / 436.8 = 1.48 < 1.50                                            GIR §9.6. REJECTED.
     (FAILS DBM §6.2). REJECTED.
       │                                      │                                      │
       ├──────────────────────────────────────┴──────────────────────────────────────┤
       ▼                                                                             ▼
4. TIEBACK GROUND ANCHORS (R2.5)                                          5. IMPACT ON PERMANENT WORK
   • Waler El. 745.5, angle 20°, Tdesign = 56.2 kips                         • As-built: 48 pipe piles (tips 686-690),
   • Lfree = 25' -> Top of bond at El. 736.95                                  mat (El. 731.5), caps (El. 732.0).
   • Lbond = 24' -> Bottom of bond at El. 728.74                             • Overburden removal: 24' cut strips
   • Stratum 2 (CL Clay) is El. 738.0 to El. 720.0!                            60 kips ultimate shaft capacity per pile!
     Bond zone lies 100% IN COHESIVE CLAY AQUITARD!                          • Tieback clash: 46' to 93' horizontal reach
   • Kesterline used sand bond stress (20 psi, FHWA Table 4).                  collides with 48 production pipe piles!
     Clay bond stress is 5-7 psi (FHWA Table 5).                             • 11.5' drawdown: triggers consolidation
     -> True Qult = 27.1 to 38.0 kips < Tdesign = 56.2 kips!                   downdrag on all permanent piles.
     -> Actual FS = 0.48 to 0.68 << 1.0 (PULLOUT FAILURE). REJECTED.         • Mat edge: subgrade El. 726 is 5.5' below
   • Reaching sand at El. 720 requires Lfree = 74.6', Ltotal = 98.6'.          mat underside, risking edge undermining.
     Drilling into artesian aquifer risks down-hole blowout!
```

### Detailed Finding Highlights
1. **Tieback Anchor Capacity & Stratigraphic Blunder (R2.5 vs. FHWA-IF-99-015):**  
   Kesterline detailed tiebacks with $L_{\text{free}} = 25\text{ ft}$ and $L_{\text{bond}} = 24\text{ ft}$ at a $20^\circ$ downward angle from waler El. 745.5 ft. The resulting bond zone sits entirely between **El. 736.95 ft and El. 728.74 ft**, which is **100% inside Stratum 2 (the CL clay aquitard, El. 738.0 to El. 720.0 ft)**. Kesterline adopted $\tau_{\text{bond}} = 20\text{ psi}$ from FHWA-IF-99-015 Table 4, which applies strictly to *cohesionless sand and gravel*. Under FHWA Table 5 / PTI DC35.1 for cohesive clay, presumptive ultimate bond stress is only $5\text{ to }7\text{ psi}$. The true ultimate bond capacity is only **$27.1\text{ to }38.0\text{ kips}$**, falling far short of the design working load of **$56.2\text{ kips}$** ($FS = 0.48\text{ to }0.68 \ll 1.0$). The tiebacks will pull out of the clay during lock-off or proof testing.
2. **Sheet-Pile Toe Aquifer Breach (R2.4 vs. GIR §9.6):**  
   To achieve rotational stability ($FS = 1.55$), Kesterline lowered the sheet-pile toe to **El. 719.5 ft**. The top of the artesian dense sand and gravel aquifer sits at **El. 720.0 ft**. Lowering the tip to El. 719.5 ft drives steel sheets **0.5 ft into the pressurized artesian aquifer**, directly rupturing the base of the clay aquitard and short-circuiting the confining layer in violation of GIR §9.6. This creates severe vertical piping conduits along interlocks, inducing sand boils and basal softening.
3. **Unengineered & Unpermitted Dewatering Concept (R2.1 vs. Submittal 31-DW-A Rev.1):**  
   Submittal 31-DW-A Rev.1 explicitly disclaimed Block B deep aquifer depressurization. Kesterline’s Revision 2 narrative introduces four 8-inch relief wells to lower the confined head by $11.5\text{ ft}$ (from El. 738.0 to El. 726.5 ft), but provides zero hydrogeologic modeling, no pumping rates, no well-interference calculations, no backup generator provisions, and no Ohio EPA NPDES discharge permit (mandated by GIR §9.6). If pumping pauses, piezometric rebound will cause an immediate bottom blowout ($FS = 0.58$).
4. **Non-Conforming Piezometer Trigger (R2.7 vs. DBM §6.2):**  
   Kesterline established a stop-work trigger at piezometric head **El. 727.0 ft**. At El. 727.0 ft, upward uplift pressure on the 6.0 ft clay plug is $u = 7.0\text{ ft} \times 62.4\text{ pcf} = 436.8\text{ psf}$. Against factored plug weight $0.9W = 648.0\text{ psf}$, the factor of safety is **$FS = 648.0 / 436.8 = 1.48 < 1.50$**, violating DBM §6.2. The stop-work trigger must be $\le \text{El. } 726.5\text{ ft}$ ($FS \ge 1.60$).

---

## 3. Design Checks: Carried Forward vs. Rejected

| Design Check / Component | Submittal Section | Verification Status | Technical Basis & Direction |
| :--- | :---: | :---: | :--- |
| **Driving Pressures Above Subgrade** | §R2.3 | **CARRIED FORWARD** | Layered effective-stress + hydrostatic loading ($P = 19,610\text{ lb/ft}$, $M_D = 237,293\text{ ft-lb/ft}$) correctly models the shallow water table at El. 742.0 ft. Verified. |
| **PZ-35 Sheet-Pile Flexural Capacity** | §R2.6 | **CARRIED FORWARD** | PZ-35 Gr. 50 provides $M_{\text{allow}} = 121.25\text{ kip-ft/ft} > M_{\text{max}} = 62.4\text{ kip-ft/ft}$ ($FS = 1.94 \ge 1.50$). Section modulus is adequate in pure bending. |
| **Base Heave Formulation (Math Only)** | §R2.2 | **CARRIED FORWARD (CONDITIONAL)** | Mathematical formulation at El. 726.5 ft yields $FS = 1.60 \ge 1.50$ per DBM §6.2. Carried forward strictly conditional upon an approved, redundant depressurization system. |
| **Active Aquifer Depressurization** | §R2.1 | **REJECTED** | Unengineered narrative. Lacks hydrogeologic model, pump sizing, backup power, settlement analysis, and Ohio EPA NPDES discharge permit. |
| **Sheet-Pile Toe Embedment** | §R2.4 | **REJECTED** | Toe at El. 719.5 ft punctures artesian aquifer top (El. 720.0 ft) by 0.5 ft, breaching the clay aquitard in direct violation of GIR §9.6. |
| **Tieback Ground Anchor Design** | §R2.5 | **REJECTED** | Bond zone lies 100% in CL clay, but was designed using sand bond stress. Actual capacity is $27.1\text{–}38.0\text{ kips}$ vs. $56.2\text{ kips}$ load ($FS = 0.48\text{–}0.68$, pullout failure). |
| **Spatial Coordination / Pile Clashes** | §R2.5 | **REJECTED** | Tiebacks drilled at $20^\circ$ project $46\text{ to }93\text{ ft}$ horizontally, directly clashing with the grid of 48 permanent 16-inch pipe piles driven under Block B. |
| **Piezometer Stop-Work Trigger** | §R2.7 | **REJECTED** | Stop-work threshold of El. 727.0 ft yields $FS = 1.48 < 1.50$, violating DBM §6.2. Trigger must be $\le \text{El. } 726.5\text{ ft}$. |

---

## 4. Impact on Permanent Work Already Built at Block B

If the excavation were released under the current submittal, it would cause severe structural and physical damage to permanent Block B work:
1. **Elimination of 60 kips Shaft Resistance per Pile:**  
   The 48 production pipe piles (16-inch OD, tips El. 686–690) derive $85\text{ kips}$ of upper shaft resistance ($10\text{ kips}$ in fill $+ 75\text{ kips}$ in clay) in SEOR calculation CB-GEO-004. Removing 24 ft of overburden down to El. 726.0 ft removes 100% of the fill ($10\text{ kips}$) and 12 ft of clay ($50\text{ kips}$), stripping **$60\text{ kips}$ of ultimate capacity per pile**. Allowable capacity drops from $240\text{ kips}$ to $210\text{ kips}$.
2. **Induced Downdrag Overstress on Permanent Deep Foundations:**  
   Drawing down the confined aquifer by $11.5\text{ ft}$ drops pore pressure at the base of the clay by $717.6\text{ psf}$, accelerating primary consolidation of the normally consolidated CL clay. As the clay moves downward relative to the end-bearing piles, positive shaft friction reverses to **negative skin friction (downdrag)**. Per GIR §8.3 and §9.3, downdrag acts as an *added axial load*. Adding downdrag to the $180\text{ kips}$ service load against the reduced $210\text{ kips}$ capacity will drive pile utilization far above 1.0, causing foundation overstress and potential building settlement.
3. **Physical Destruction from Tieback Clashes:**  
   Tieback drill casings advanced at $20^\circ$ below horizontal will physically intersect the vertical shafts of the 48 driven 16-inch pipe piles, causing severe structural damage to deep foundations already carrying basement structural dead loads.
4. **Undermining of the As-Built Basement Mat and Pile Caps:**  
   The Block A/B basement mat (cast 01/12/2026, underside El. 731.5) and pile caps (underside El. 732.0) sit **$5.5\text{ ft}$ above the plant-room subgrade El. 726.0 ft**. An unbraced cut or dewatering ground loss will remove lateral subgrade confinement, inducing edge settlement, mat cracking, and waterstop failure at cold joints B-2, F-2, and K-5.

---

## 5. Mandatory Prerequisites Prior to Excavation Start

Before the contractual hold-point on excavation can be lifted, the following deliverables must be submitted and approved:
1. **Kesterline Engineering, PC (Delegated Shoring Designer):**  
   - Submit sealed **Submittal 31-SH-B Revision 3**, replacing tieback anchors with an **internally braced support scheme** (corner struts, cross-lot walers, or rakers bearing on mat kickers) to eliminate all clashes with existing piles and avoid drilling into/through the clay aquitard.
   - Re-evaluate sheet-pile toe embedment to terminate tips strictly **above El. 720.0 ft** (e.g., El. 722.0 ft) to preserve an intact clay plug, or provide an engineered hydrogeologic cutoff wall.
   - Revise the piezometer stop-work action limit to **$\le \text{El. } 726.5\text{ ft}$** ($FS \ge 1.60$).
2. **Rowan Bay Constructors, Inc. / Dewatering Subcontractor:**  
   - Submit a dedicated **Block B Dewatering and Aquifer Depressurization Plan (Submittal 31-DW-B)** with hydrogeologic pumping test analysis, well hydraulics, dual-pump redundancy, on-site automatic transfer backup generation, and settlement impact modeling.
   - Secure and submit an approved **Ohio EPA NPDES discharge permit** for depressurization effluent.
3. **Calloway Braddock Structural Engineers, LLC (SEOR):**  
   - Issue a formal **Addendum to Calculation CB-GEO-004** reconciling the 48 Block B production pipe piles for the loss of $60\text{ kips}$ shaft resistance and superimposed downdrag from $11.5\text{ ft}$ aquifer drawdown.
   - Verify edge bearing, unbraced column lengths, and waterstop integrity for the basement mat adjacent to the $5.5\text{ ft}$ deeper plant-room excavation.

---

## 6. Official Package A Register Record Entry

The following entry has been formally recorded in `Thelbridge_Verification_Register_PkgA.xlsx` under Item 048, and is documented verbatim in Section 5.6 of the verification memorandum:

- **Item #:** 048  
- **Discipline:** Geotechnical  
- **Response by:** A. Vance (Thelbridge)  
- **Response Date:** 07/20/2026  
- **Status:** **Open**  
- **Verification Date:** — *(blank, item remains unverified)*  
- **Response / Disposition Text:**  
  > *"Verification withheld; Submittal 31-SH-B Rev.1 as supplemented by Rev.2 (KE-L-2026-0713) is DISAPPROVED and NOT VERIFIED for construction. Technical review identifies fatal engineering non-conformances: (1) Ground anchor bond zone (El. 736.95 to 728.74) is located 100% within the CL clay aquitard, but was designed using cohesionless bond stress (20 psi, FHWA Table 4); actual clay bond capacity (5–7 psi, Table 5) yields Qult = 27.1–38.0 kips vs 56.2 kips design load (FS = 0.48–0.68, pullout failure). (2) Anchors drilled at 20° clash directly with the grid of 48 permanent 16-inch pipe piles driven under Block B. (3) Sheet-pile toe embedment to El. 719.5 punctures the confined artesian aquifer top (El. 720.0) by 0.5 ft, breaching the clay aquitard in direct violation of GIR §9.6 and creating artesian piping hazards. (4) Proposed 11.5 ft aquifer depressurization lacks hydrogeologic modeling, backup power, settlement analysis, and Ohio EPA NPDES discharge permit; Submittal 31-DW-A Rev.1 explicitly disclaimed Block B. (5) Excavating 24 ft strips 60 kips ultimate shaft resistance per pile, and 11.5 ft aquifer drawdown induces significant downdrag on existing Block B piles, neither of which has been evaluated by the SEOR (CB-GEO-004). (6) Piezometer stop-work trigger of El. 727.0 violates DBM §6.2 (FS = 1.48 < 1.50). Block B plant-room excavation planned for 08/10/2026 is FROZEN under project hold-point rules. Resubmittal of Rev.3 (internally braced SOE), Contractor Submittal 31-DW-B with NPDES permit, and SEOR pile capacity re-evaluation required before hold-point release. Status remains OPEN. (See Thelbridge Verification Memorandum dated 07/20/2026)."*

---

## 7. Deliverable Verification

The final deliverable has been verified in the task environment:
- **File Path:** `/filesystem/Thelbridge_Verification_Memo_Item048_BlockB.docx`
- **File Size:** 25,816 bytes
- **Structure:** Preserves all 5 required template sections, document metadata header, professional tables, callout box, and Adrian Vance signature block, with 100% elimination of template placeholder prompts.