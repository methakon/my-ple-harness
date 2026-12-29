# Technical Memorandum Summary & Key Results

**Deliverable File Path:**  
`/filesystem/Memo_to_Callaway_Spillway_2026-10-31.docx`

**Document Description:** Technical Memorandum: Desert Sage Ranch Phase 3 (IP-26-100288 / FM-26-100290 / TM-22-500041) — Plan Check Comment G-4 Technical Evaluation, Emergency Spillway Hydraulic Sizing, Sheet C-9 Revisions, Master Drainage Study Regulatory Impact, and Downstream Overflow Conveyance Analysis  
**Date:** October 31, 2026 (10/31/2026)  
**To:** Garrett Nokes, Vice President of Land Development, Callaway Land Partners  
**From:** Max Braddock, PE, Project Manager, Sundial Engineering & Survey (Nevada PE No. 19482)  
**Format:** Microsoft Word document (`.docx`) prepared to professional consulting engineering standards, complete with project header block, structured technical sections, engineering analysis tables, exact governing citations, unrounded intermediate hydraulic proofs, and a formal PE signature block dated 10/31/2026.

---

### Core Technical Dispositions & Engineering Analysis

#### 1. Does the emergency spillway as drawn hold up?
* **Committed Disposition:** **NO.** The as-drawn spillway on Sheet C-9 fails both hydraulically and geometrically, posing an immediate danger of catastrophic earthen embankment failure during extreme storm events.
* **Hydraulic Overtopping Failure:**
  * **Design Peak Inflow:** $Q_{100} = 88.400000\text{ cfs}$ routed ($96.800000\text{ cfs}$ unrouted) per Master Drainage Study (MDS) Appendix C-2 (Table C-2) and Phase 3 Hydrology Worksheet (`DSR_Ph3_Hydrology_Worksheet.xlsx`, Tab "Peak Flows", Row 13).
  * **Available Energy Head:** Top of berm is at elevation $2,859.200000\text{ ft}$ NAVD 88 and the spillway crest is at elevation $2,858.500000\text{ ft}$ NAVD 88 (Sheet C-9 Storage Summary Table and Detail 4/C-9), yielding an available head before berm overtopping of $H_{\text{avail}} = 2,859.200000\text{ ft} - 2,858.500000\text{ ft} = 0.700000\text{ ft}$ ($8.400000\text{ in.}$).
  * **Discharge Capacity Deficit:** Under CCRFCD Hydrologic Criteria and Drainage Design Manual Section 800 broad-crested weir formulations ($Q = C \cdot L \cdot H^{3/2}$), for $C = 2.630000$ to $3.087000$, the as-drawn $20.000000\text{ ft}$ weir conveys only $Q_{\text{cap}} = 30.805824\text{ cfs}$ (at $C = 2.630000$) to $36.158775\text{ cfs}$ (at $C = 3.087000$)—less than $41\%$ of the required routed peak inflow.
  * **Overtopping Depth & Negative Freeboard:** Conveying $88.400000\text{ cfs}$ over a $20.000000\text{ ft}$ weir requires $H_{\text{req}} = 1.413472\text{ ft}$ of head (at $C = 2.630000$), driving the emergency water surface to elevation $2,859.913472\text{ ft}$ NAVD 88. This overtops the adjacent earthen berm by $0.713472\text{ ft}$ ($8.561661\text{ in.}$) with negative residual freeboard ($-0.713472\text{ ft}$). At $C = 3.000000$, overtopping is $0.594792\text{ ft}$ ($7.137500\text{ in.}$). Under unrouted peak inflow ($96.800000\text{ cfs}$), overtopping reaches $0.801676\text{ ft}$ ($9.620111\text{ in.}$).
* **Downstream Apron Geometric Failure:**
  * **Embankment Geometry:** The vertical drop from crest ($2,858.500000\text{ ft}$) to natural grade ($2,853.000000\text{ ft}$) is $\Delta z = 5.500000\text{ ft}$. At an exterior slope of $3.000000\text{H}:1.000000\text{V}$ (Sheet C-6), the horizontal slope run is $16.500000\text{ ft}$ and the slope face distance is $\sqrt{(16.500000\text{ ft})^2 + (5.500000\text{ ft})^2} = 17.392527\text{ ft}$.
  * **Slope Undermining Deficit:** The as-drawn $15.000000\text{ ft}$ apron terminates mid-slope on the embankment ($1.500000\text{ ft}$ short of the toe in horizontal projection; $2.392527\text{ ft}$ short along the slope face), releasing supercritical overflow directly onto unprotected compacted fill, guaranteeing severe headcutting and embankment breach.

---

#### 2. Can we answer Comment G-4 with what is on Sheet C-9 today?
* **Committed Disposition:** **NO.** Sheet C-9 as submitted is completely deficient with respect to all three mandates of Comment G-4:
  1. *Freeboard Dimensioning:* Sheet C-9 lacks graphical freeboard dimensioning and contains an internal arithmetic error: Detail 4/C-9 states `(0.71′ above 100-year water surface)`, whereas $2,858.500000\text{ ft} - 2,857.910000\text{ ft} = 0.590000\text{ ft}$. Note 5 introduces another conflicting number by stating `0.60′ above the 100-year water surface and 0.70′ below the top of berm`. Emergency overflow freeboard is omitted entirely.
  2. *Sizing Calculations:* No hydraulic sizing calculations were provided on the sheet or in the supporting engineering calculations to justify the $20.000000\text{ ft}$ weir length.
  3. *Downstream Apron Detailing:* Detail 4/C-9 lacks an engineered cross-section, riprap placement thickness (required $24.000000\text{ in.}$ per CCUSD SD-402), cutoff key depth (required $3.000000\text{ ft}$ minimum), bedding/filter specifications, and reference to Clark County Uniform Standard Drawing SD-402.
* **Internal QA/QC Audit:** Review of `DSR_Ph3_QAQC_Checklist.xlsx` (08/18/2026, initialled by Priya Sarwal [PS], accepted by Max Braddock [MB]) confirms that Tab 3, Item 27 checked only that Detail 4/C-9 was "present" and matched the section elevation. It did not evaluate hydraulic capacity, overtopping, or slope geometry.

---

#### 3. Do the revisions trigger an amendment to the accepted master study?
* **Committed Disposition:** **NO.** Re-engineering the emergency spillway does not trigger an amendment to the accepted Master Drainage Study.
* **Governing Regulatory Criteria:** Master Drainage Study Section 4.4 ("Fixed at Acceptance") and Section 7.3 ("Amendments"), along with the CCRFCD Acceptance Letter dated February 28, 2022 (signed by Timothy L. Anders, PE), strictly restrict formal amendments to departures from:
  1. Phase tributary area ($40.000000\text{ acres}$ per MDS Table 4-1) — *Unchanged*.
  2. Assumed impervious cover ($42.000000\%$ per MDS Table 4-1) — *Unchanged*.
  3. Hydrologic methodology / loss rates (Green-Ampt) — *Unchanged*.
  4. Reservoir routing inputs (stage-storage curve) — *Unchanged*.
  5. Active detention allocation ($6.400000\text{ acre-feet}$ between $2,851.000000\text{ ft}$ and $2,857.910000\text{ ft}$) — *Unchanged*.
  6. Phase boundary or basin location (Common-Area Parcel "E") — *Unchanged*.
  7. Shared outfall cap ($Q_{100} \le 78.000000\text{ cfs}$) — *Unchanged; primary headwall and $12\text{ in.} \times 18\text{ in.}$ orifice plate attenuating Phase 3 outflow to $27.900000\text{ cfs}$ are completely untouched*.
* **Rejection of Preliminary Working Draft:** We explicitly audit and reject the internal working workbook `DSR_Ph3_Detention_Calc_prelim.xlsx` (prepared by MRO on 09/25/2026), which tested an unapproved $65.000000\%$ impervious cover and a $66.500000\text{ acre}$ composite tributary area requiring $8.100000\text{ acre-feet}$ of storage. Adopting that preliminary draft would trigger a formal Master Drainage Study amendment. Our committed stance is to adhere strictly to the approved Phase 3 Hydrology Worksheet (`DSR_Ph3_Hydrology_Worksheet.xlsx`, July 2026) and the CCRFCD-accepted MDS allocations ($40.000000\text{ acres}$, $42.000000\%$ impervious, $6.400000\text{ acre-feet}$ active storage).
* **Phase-Level Precedent:** Emergency spillways operate exclusively above the $100\text{-year WSEL}$ ($2,857.910000\text{ ft}$ NAVD 88). Sizing the weir crest and detailing the downstream apron constitute phase-level civil detailing. This directly mirrors Phase 2 (IP-22-100156 / `DSR_Ph2_Comment_Response_Matrix.xlsx`, Rows 13–14), where Dale Yeoman's comments G-2 and G-3 regarding Basin DB-2 outlet sizing and freeboard were resolved on improvement plans without an amendment. Resolving this via plan check redlines avoids a 4-to-6 month District re-review and preserves Callaway's December 18, 2026 Final Map recordation date.

---

#### 4. What do the spillway detail and basin notes have to say on revised C-9?
* **Committed Disposition:** Sheet C-9 must incorporate the following specific revisions:
  * **Detail 4/C-9 Drawing Revisions:**
    * *Title & Code Citation:* Update title to `EMERGENCY SPILLWAY WEIR & EROSION PROTECTION APRON — DETAIL 4/C-9`, citing `Clark County Uniform Standard Drawing CCUSD SD-402`.
    * *Design Discharge:* State design overflow discharge $Q_{100} = 88.400000\text{ cfs}$ routed peak inflow.
    * *Weir Length & Operating Head:* Lengthen weir crest along the east berm from $L = 20.000000\text{ ft}$ to $L = 58.000000\text{ ft}$ (or nominal $60.000000\text{ ft}$). At $L = 58.000000\text{ ft}$ and $C = 2.630000$, operating head is $H = 0.695082\text{ ft}$ ($8.340984\text{ in.}$) and Emergency WSEL is $2,859.195082\text{ ft}$ NAVD 88, maintaining positive containment within the $0.700000\text{ ft}$ weir notch below the adjacent top of berm ($2,859.200000\text{ ft}$ NAVD 88).
    * *Reconciled Offsets:* Reconcile crest elevation to $2,858.500000\text{ ft}$ NAVD 88, dimensioned exactly $0.590000\text{ ft}$ above 100-year WSEL ($2,857.910000\text{ ft}$) and $0.700000\text{ ft}$ below top of berm ($2,859.200000\text{ ft}$).
    * *Weir Revetment:* $6.000000\text{ ft}$ breadth in direction of flow; $12\text{ in.} \times 18\text{ in.}$ Articulated Concrete Block (ACB) revetment over AASHTO M288 Class 1 geotextile, keyed into concrete perimeter grade beams.
    * *Downstream Apron Dimensions & Scour Protection:* Total horizontal apron length $= 27.000000\text{ ft}$ ($16.500000\text{ ft}$ slope run $+ 10.500000\text{ ft}$ horizontal extension past toe onto natural grade at elev. $2,853.000000\text{ ft}$; total laid slope length $= 27.892527\text{ ft}$, dimensioned as $28.000000\text{ ft}$) by $60.000000\text{ ft}$ width.
    * *Materials & Cutoff Key:* Grouted riprap $D_{50} = 12.000000\text{ in.}$, placement thickness $= 24.000000\text{ in.}$ ($2 \times D_{50}$ per CCUSD SD-402), $f'_c \ge 2,500\text{ psi}$ cement grout filling voids to $2/3$ stone depth, $6.000000\text{ in.}$ Class A aggregate bedding over non-woven geotextile, and a terminal toe cutoff key minimum $3.000000\text{ ft}$ deep into native subgrade (invert elev. $2,850.000000\text{ ft}$) $\times 2.000000\text{ ft}$ wide.
  * **Sheet C-9 Basin Notes (1 through 10):**
    * *Note 1:* Sized for $6.400000\text{ acre-feet}$ active storage between $2,851.000000\text{ ft}$ and $2,857.910000\text{ ft}$ NAVD 88.
    * *Note 2:* Formally cites Master Drainage Study (Rev. 1, Feb 2022, accepted by CCRFCD on 02/28/2022).
    * *Note 3:* Identifies Common-Area Parcel "E" ownership and maintenance by the Desert Sage Ranch Community Association.
    * *Note 4:* Dimensions normal freeboard as $1.290000\text{ ft}$ ($2,859.200000\text{ ft} - 2,857.910000\text{ ft}$), meeting the CCRFCD $1.000000\text{ ft}$ minimum requirement.
    * *Note 5:* Reconciles crest offset to $0.590000\text{ ft}$ above 100-yr WSEL and $0.700000\text{ ft}$ below berm; specifies that the $58.0\text{ ft}$ weir passes $88.4\text{ cfs}$ at $H = 0.70\text{ ft}$ (EWSEL $2,859.20\text{ ft}$) contained within the notch.
    * *Note 6:* Specifies $0.500000\%$ bottom slope and maximum 72-hour standing water drawdown.
    * *Note 7:* Primary orifice attenuates Phase 3 peak to $27.900000\text{ cfs}$, complying with the site-wide $Q_{100} \le 78.000000\text{ cfs}$ outfall cap.
    * *Note 8:* Mandates HOA maintenance per the CC-PW approved Operations & Maintenance Manual.
    * *Note 9 (New):* Mandates apron and cutoff construction per CCUSD SD-402 ($D_{50} = 12.0\text{ in.}$, $24.0\text{ in.}$ thickness, $3.0\text{ ft}$ cutoff depth).
    * *Note 10 (New):* Details the downstream overland overflow routing path.

---

#### 5. Where does the overflow end up once it leaves the berm?
* **Committed Disposition:**
  1. *Apron Outfall:* Overflow leaves the east embankment over the grouted riprap apron at natural grade (elevation $2,853.000000\text{ ft}$ NAVD 88).
  2. *Common-Area Swale:* Stormwater enters an engineered, graded open drainage swale running north-to-south within Common-Area Parcel "E", situated in a dedicated $20.000000\text{ ft}$ drainage corridor between the basin embankment toe and residential lots 31–38 (pad elevations $2,862.000000\text{ ft}$ to $2,868.000000\text{ ft}$, providing $> 9.0\text{ ft}$ of vertical separation).
  3. *Public Right-of-Way Outfall:* The swale conveys south to the property line and outfalls directly into the north curb and gutter of **Windmill Lane** (a dedicated public half-street right-of-way).
  4. *Westward Gutter Flow:* Runoff travels westerly by gravity along the north gutter of Windmill Lane at a $1.400000\%$ to $1.600000\%$ street slope.
  5. *Sag Low Point & Regional Connection:* Gutter flow accumulates at the street sag vertical curve low point at the intersection of **Windmill Lane and Desert Sage Parkway** (the exact low point cited in plan check comment G-6). Floodwaters are intercepted by public storm drain curb inlets (Type G, CCUSD SD-305) connected to trunk Line B, or, in the event of inlet surcharge, convey overland within the curbed public street section directly to the downstream CCRFCD regional flood control channel and detention facility southwest of the property. No private residential parcels are encumbered.

---

### Verification and Deliverable Confirmation
The finalized deliverable is saved at `/filesystem/Memo_to_Callaway_Spillway_2026-10-31.docx` (56,294 bytes). It is fully formatted, verified, and complete for signature by Max Braddock, PE, and transmittal to Callaway Land Partners.