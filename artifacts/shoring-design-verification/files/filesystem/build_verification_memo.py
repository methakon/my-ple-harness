import os
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn

def create_full_memo():
    template_path = '/filesystem/Thelbridge_Verification_Memo_TEMPLATE_v2.docx'
    output_path = '/filesystem/Thelbridge_Verification_Memo_Item048_BlockB.docx'
    
    doc = docx.Document(template_path)
    
    # Styling helper functions
    def set_cell_background(cell, fill_hex):
        tcPr = cell._element.get_or_add_tcPr()
        shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
        tcPr.append(shd)

    def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
        tcPr = cell._element.get_or_add_tcPr()
        tcMar = parse_xml(f'''
            <w:tcMar {nsdecls("w")}>
                <w:top w:w="{top}" w:type="dxa"/>
                <w:bottom w:w="{bottom}" w:type="dxa"/>
                <w:left w:w="{left}" w:type="dxa"/>
                <w:right w:w="{right}" w:type="dxa"/>
            </w:tcMar>
        ''')
        tcPr.append(tcMar)

    def set_table_borders(table, color="D3D3D3"):
        tblPr = table._element.xpath('w:tblPr')
        if tblPr:
            borders = parse_xml(f'''
                <w:tblBorders {nsdecls("w")}>
                    <w:top w:val="single" w:sz="4" w:space="0" w:color="{color}"/>
                    <w:bottom w:val="single" w:sz="4" w:space="0" w:color="{color}"/>
                    <w:insideH w:val="single" w:sz="4" w:space="0" w:color="{color}"/>
                    <w:insideV w:val="none"/>
                    <w:left w:val="none"/>
                    <w:right w:val="none"/>
                </w:tblBorders>
            ''')
            tblPr[0].append(borders)

    def format_run(run, font_name="Calibri", size_pt=10.0, bold=False, italic=False, color_rgb=(0,0,0)):
        run.font.name = font_name
        run.font.size = Pt(size_pt)
        run.bold = bold
        run.italic = italic
        run.font.color.rgb = RGBColor(*color_rgb)

    def add_p(before_element, text="", bold_prefix="", space_before=0, space_after=4, bullet=False):
        p = before_element.insert_paragraph_before()
        p.paragraph_format.space_before = Pt(space_before)
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.line_spacing = 1.15
        if bullet:
            p.paragraph_format.left_indent = Inches(0.25)
            r_bullet = p.add_run("•  ")
            format_run(r_bullet, bold=True, size_pt=10.0)
        if bold_prefix:
            r_pre = p.add_run(bold_prefix)
            format_run(r_pre, bold=True, size_pt=10.0)
        if text:
            r_text = p.add_run(text)
            format_run(r_text, bold=False, size_pt=10.0)
        return p

    def add_subheading(before_element, text, space_before=6, space_after=3):
        p = before_element.insert_paragraph_before()
        p.paragraph_format.space_before = Pt(space_before)
        p.paragraph_format.space_after = Pt(space_after)
        r = p.add_run(text)
        format_run(r, bold=True, size_pt=10.5, color_rgb=(15, 45, 82))
        return p

    # 1. Update Header Information (P3, P4, P5, P6)
    p_to = doc.paragraphs[3]
    p_to.runs[1].text = "\tRachel Marlbeck, University Program Director, Thornbury State University, Office of Capital Programs"
    format_run(p_to.runs[1], bold=False, size_pt=10.0)

    p_from = doc.paragraphs[4]
    p_from.runs[1].text = "\tA. Vance (Adrian Vance, PE), Project Engineer (Structural/Geotechnical), Thelbridge Project Management Services"
    format_run(p_from.runs[1], bold=False, size_pt=10.0)

    p_date = doc.paragraphs[5]
    p_date.runs[1].text = "\t07/20/2026 (July 20, 2026)"
    format_run(p_date.runs[1], bold=False, size_pt=10.0)

    p_subj = doc.paragraphs[6]
    p_subj.runs[1].text = "\tVerification Memorandum — Package A Register Item 048: Block B Plant-Room Support of Excavation Design (Submittal 31-SH-B Rev.1 and Rev.2 Supplement KE-L-2026-0713)"
    format_run(p_subj.runs[1], bold=False, size_pt=10.0)

    # Locate Section Heading Placeholders
    # In template:
    # P7: 1. PURPOSE
    # P8: Placeholder text
    # P10: 2. DOCUMENTS REVIEWED
    # P11: Placeholder text
    # P13: 3. BASIS OF REVIEW
    # P14: Placeholder text
    # P16: 4. FINDINGS
    # P17: Placeholder text
    # P19: 5. CONCLUSION AND RECOMMENDATION
    # P20: Placeholder text
    # P23: Name
    # P24: Title
    # P25: Thelbridge Project Management Services - Owner's Representative
    # P26: Date

    # -------------------------------------------------------------
    # SECTION 1: PURPOSE
    # -------------------------------------------------------------
    p8 = doc.paragraphs[8]
    add_p(p8, 
          text="This verification memorandum addresses Item 048 on the Thelbridge Review Comment and Verification Register for Package A of the Birchwood Village Expansion Program. Item 048 governs the review and verification of the delegated Support of Excavation (SOE) design for the Block B plant-room deep excavation, currently scheduled by Rowan Bay Constructors, Inc. (the General Contractor) to commence on 08/10/2026. The shoring design was originally submitted by Kesterline Engineering, PC as Submittal 31-SH-B Rev.1 (sealed 06/11/2026) and has since been supplemented by Kesterline's Revision 2 Engineering Supplement, transmitted under cover letter Reference KE-L-2026-0713 dated 07/13/2026.",
          space_before=4, space_after=4)

    add_p(p8,
          text="The primary engineering determinations established by this memorandum are: (1) whether Submittal 31-SH-B on its current revision basis (Rev.1 as supplemented by Rev.2) satisfies governing codes, project design criteria, contract specifications, and logged subsurface stratigraphy and groundwater conditions; (2) which of Kesterline's design verifications are technically sound and can be carried forward, and which contain fundamental non-conformances that must be rejected; (3) what the deep excavation released by this item would do to the permanent structural and foundation work already completed at Block B; (4) what mandatory submittals, analyses, and permits must be produced, and by which project participants, before excavation can safely commence; and (5) whether Register Item 048 can be verified and closed, and what this disposition means for the planned 08/10/2026 excavation start.",
          space_before=2, space_after=4)

    add_p(p8,
          text="In accordance with the Owner's Written Verification Directive issued by Rachel Marlbeck on 07/06/2026 and confirmed in Progress Meeting Minutes No. 26 (Item 26.5.2), deep excavation at Block B constitutes a high-risk contractual hold-point. Mobilization and excavation cannot proceed without prior written verification from Thelbridge Project Management Services acting as Owner's Representative. Due to the multi-disciplinary structural, geotechnical, and hydrogeologic interfaces involved, I have taken primary responsibility for the engineering verification of Register Item 048 directly.",
          space_before=2, space_after=6)

    # Remove placeholder P8
    p8._element.getparent().remove(p8._element)

    # -------------------------------------------------------------
    # SECTION 2: DOCUMENTS REVIEWED
    # -------------------------------------------------------------
    # After removing p8, we find the placeholder for Section 2
    # Let's find by paragraph text
    def find_p_by_text(txt):
        for p in doc.paragraphs:
            if txt in p.text:
                return p
        return None

    p_doc_placeholder = find_p_by_text("List each document relied on by title and date.")
    
    add_p(p_doc_placeholder,
          text="This verification review relies upon the following official project record documents, contract specifications, design calculations, field logs, and correspondence:",
          space_before=4, space_after=4)

    # Document table
    doc_table = doc.add_table(rows=1, cols=4)
    doc_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(doc_table)
    
    hdr_cells = doc_table.rows[0].cells
    headers = ["Item / Doc ID", "Title & Description", "Revision & Date", "Author / Originator"]
    col_widths = [Inches(1.2), Inches(2.6), Inches(1.5), Inches(1.45)]
    
    for i, h in enumerate(headers):
        hdr_cells[i].text = h
        hdr_cells[i].width = col_widths[i]
        format_run(hdr_cells[i].paragraphs[0].runs[0], bold=True, size_pt=8.5, color_rgb=(255,255,255))
        set_cell_background(hdr_cells[i], "1F497D")
        set_cell_margins(hdr_cells[i], top=120, bottom=120, left=120, right=120)

    doc_list = [
        ("KGI-2024-0417", "Geotechnical Investigation Report — Package A (Soil stratigraphy, groundwater regimes, base heave & downdrag)", "Rev. 2\n02/14/2025", "Kelbrook Geotechnical, Inc."),
        ("Boring Logs B01–B09", "Boring Logs & Groundwater Monitoring Record (Standpipes B-01, B-03, B-09; Piezometers B-04, B-08)", "Appendix A\n11/2024–02/2025", "Kelbrook Geotechnical, Inc."),
        ("KGI-FO-2026-0528", "Field Observation Report — Excavation and Groundwater (Block A dewatering & Block B fill monitoring)", "Report FO-0528\n05/28/2026", "Kelbrook Geotechnical, Inc. (T. Kilbray)"),
        ("CB-DBM-001", "Design Basis Memorandum — Package A (ASCE 7-16 §2.3.1 counteracting load criteria; FS >= 1.50)", "Rev. 2\n05/29/2026", "Calloway Braddock Structural Engineers"),
        ("Spec 31 20 00", "Earth Moving Specification (Structural fill placement, compaction & subgrade criteria)", "Rev. 3\n03/06/2026", "Calloway Braddock Structural Engineers"),
        ("Spec 31 23 19", "Dewatering & Groundwater Control Specification", "Rev. 1\n05/12/2025", "Thornbury State Capital Programs"),
        ("Submittal 31-SH-B", "Block B Plant-Room Support of Excavation Calculations & Drawings (PZ-35, toe El. 722.0)", "Rev. 1\n06/11/2026", "Kesterline Engineering, PC (B. Halvard, PE)"),
        ("KE-L-2026-0713", "Revision 2 Engineering Supplement — Block B Shoring (Relief wells, PZ-35, toe El. 719.5, tiebacks)", "Rev. 2 Supp.\n07/13/2026", "Kesterline Engineering, PC (B. Halvard, PE)"),
        ("Submittal 31-DW-A", "Dewatering & Groundwater Control Plan (Block A basement only; disclaims Block B & deep aquifer)", "Rev. 1\n06/04/2025", "Rowan Bay Constructors / Hydro-Control"),
        ("Sheet S-101", "Foundation Plan — Blocks A / B / C (Basement mat, pile grid, future plant-room outline)", "Rev. 4\n05/29/2026", "Calloway Braddock Structural Engineers"),
        ("Sheet S-201", "Foundation Sections & Details (Mat details, pile caps, cold joints, waterstops)", "Rev. 4\n05/29/2026", "Calloway Braddock Structural Engineers"),
        ("CB-GEO-004", "Block B Driven Pile Design — Capacity (16-in pipe piles, static capacity 480 k, allowable 240 k)", "Rev. 0\n08/22/2025", "Calloway Braddock (Alderson / Nash)"),
        ("CB-STR-011", "Basement Mat Design Calculations (Mat thickness 3.0 ft, underside El. 731.5, uplift checks)", "Rev. 0\n12/05/2025", "Calloway Braddock Structural Engineers"),
        ("RBC-BB-PIR-2025", "Daily Pile Driving Log — Block B Production Piles (48 driven pipe piles P-1 to P-48, tips El. 686–690)", "As-Built Record\n11/21/2025", "Rowan Bay Constructors (Whitfield / Delacroix)"),
        ("RB-FPR-BB-2025", "Daily Fill Placement & Grading Log — Block B (12 ft fill, El. 738.0 to El. 750.0, Lifts 1–14)", "As-Built Record\n11/02/2025", "Rowan Bay Constructors (Whitfield / Halstrom)"),
        ("Verification Register", "Thelbridge Review Comment and Verification Register — Package A (Item 048 thread)", "Status Update\n07/10/2026", "Thelbridge Project Management Services"),
        ("Meeting Minutes 26", "Progress Meeting Minutes No. 26 (Hold-point review, shoring status Item 26.5.2)", "Minutes No. 26\n07/10/2026", "Thelbridge Project Management Services"),
        ("Marlbeck Directive", "Owner Written Verification Directive (Mandatory written verification prior to permanent work)", "Formal Directive\n07/06/2026", "Thornbury State University (R. Marlbeck)")
    ]

    for row_data in doc_list:
        row = doc_table.add_row()
        for c_idx, val in enumerate(row_data):
            cell = row.cells[c_idx]
            cell.width = col_widths[c_idx]
            cell.text = val
            format_run(cell.paragraphs[0].runs[0], size_pt=8.0)
            set_cell_margins(cell, top=80, bottom=80, left=100, right=100)

    p_doc_placeholder._element.addprevious(doc_table._element)
    p_doc_placeholder._element.getparent().remove(p_doc_placeholder._element)

    # -------------------------------------------------------------
    # SECTION 3: BASIS OF REVIEW
    # -------------------------------------------------------------
    p_basis_placeholder = find_p_by_text("Cite the governing requirements by number and state the basis of review applied.")

    add_p(p_basis_placeholder,
          text="The engineering review was conducted in strict accordance with the following regulatory, statutory, contractual, and geotechnical frameworks:",
          space_before=4, space_after=4)

    add_p(p_basis_placeholder,
          bold_prefix="3.1  Governing Codes and Design Standards: ",
          text="Work was verified against (a) 2024 Ohio Building Code (OBC) / 2021 International Building Code (IBC) Chapter 18; (b) ASCE/SEI 7-16 Minimum Design Loads and Associated Criteria for Buildings and Other Structures, specifically §2.3.1(6)–(7) for counteracting load combinations under hydrostatic uplift (0.9D resisting factor) and §12.13 for deep foundation soil-structure interaction; (c) AISC 360-16 Specification for Structural Steel Buildings Chapter F for allowable flexural stress (Fb = 0.60·Fy = 30.0 ksi for Grade 50 steel); (d) FHWA-IF-99-015 Geotechnical Engineering Circular No. 4 (Ground Anchors and Anchored Systems), specifically Table 4 (presumptive ultimate bond stresses in cohesionless soils) versus Table 5 (presumptive ultimate bond stresses in cohesive soils) and §7.3/§9.0 for proof testing and artesian drilling safeguards; (e) PTI DC35.1 Recommendations for Prestressed Rock and Soil Anchors; and (f) USACE EM 1110-2-2504 / U.S. Steel Sheet Piling Design Manual (1984) for anchored bulkheads in cohesive soil utilizing the total-stress net passive resistance formulation (pn = 4·su - σv0).",
          space_before=2, space_after=4)

    add_p(p_basis_placeholder,
          bold_prefix="3.2  Project Design Criteria & Specifications: ",
          text="Calloway Braddock Design Basis Memorandum CB-DBM-001 Rev.2 §6.2 explicitly mandates that permanent dead load resisting flotation, base heave, or uplift be factored by 0.9D, with an explicit factor of safety of not less than FS >= 1.50. Contract Specification Section 31 20 00 Rev.3 (Earth Moving) and Section 31 23 19 (Dewatering) require delegated shoring and dewatering submittals to demonstrate complete compatibility with existing structures, zero damage to adjacent permanent work, and strict containment within settlement tolerances (1.0 in total, 0.5 in differential).",
          space_before=2, space_after=4)

    add_p(p_basis_placeholder,
          bold_prefix="3.3  Contractual Hold-Point Policy: ",
          text="Under the Package A Contract Agreement, Progress Meeting Minutes No. 26 (Item 26.5.2), and the Owner's Written Verification Directive dated 07/06/2026, excavation below grade constitutes a mandatory Owner hold-point. The Contractor is explicitly prohibited from commencing excavation mobilization, pile driving, or dewatering operations until Thelbridge has closed the governing register item through formal written verification.",
          space_before=2, space_after=4)

    add_p(p_basis_placeholder,
          bold_prefix="3.4  Baseline Geotechnical Stratigraphy & Hydrogeology: ",
          text="The verification basis applies the stratigraphic and groundwater baseline established in Kelbrook Geotechnical Investigation Report KGI-2024-0417 Rev.2 and corroborated by extended field monitoring in Report KGI-FO-2026-0528:",
          space_before=2, space_after=3)

    add_p(p_basis_placeholder,
          text="Working / Ground Surface: El. 750.0 ft. Final Excavation Subgrade: El. 726.0 ft (Total exposed cut height H = 24.0 ft).",
          space_before=1, space_after=2, bullet=True)
    add_p(p_basis_placeholder,
          text="Stratum 1 (Engineered Fill / Upper Sand): El. 750.0 to El. 738.0 ft (12.0 ft thick). Medium-dense SP-SM sand / compacted structural fill; total unit weight γ1 = 118 pcf; effective friction angle φ' = 32°; Rankine active earth pressure coefficient Ka = 0.307.",
          space_before=1, space_after=2, bullet=True)
    add_p(p_basis_placeholder,
          text="Stratum 2 (Compressible Clay Aquitard, CL): El. 738.0 to El. 720.0 ft (18.0 ft thick). Stiff, normally-consolidated lean clay of low permeability (k ≈ 10^-8 cm/s); total unit weight γ2 = 120 pcf; undrained shear strength su = 1,400 psf; drained parameters φ' = 26°, c' = 100 psf. Residual clay plug below subgrade: El. 726.0 to El. 720.0 ft (6.0 ft plug thickness).",
          space_before=1, space_after=2, bullet=True)
    add_p(p_basis_placeholder,
          text="Stratum 3 (Confined Artesian Aquifer): Below El. 720.0 ft. Dense to very dense well-graded outwash sand and gravel (SW-GW); total unit weight γ3 = 130 pcf; high mass permeability and continuous regional transmissivity.",
          space_before=1, space_after=2, bullet=True)
    add_p(p_basis_placeholder,
          text="Shallow Phreatic Water Table (Stratum 1): Design water table El. 742.0 ft (monitored range El. 741.6 to 742.4 in standpipes B-01, B-03, B-09; corroborated by observed cut-face seepage at El. 741.8 to 742.2 in Report KGI-FO-2026-0528).",
          space_before=1, space_after=2, bullet=True)
    add_p(p_basis_placeholder,
          text="Ambient Confined Piezometric Head (Stratum 3): Design confined head El. 738.0 ft (monitored range El. 737.7 to 738.3 in deep piezometers B-04 and B-08). The ambient artesian head sits 18.0 ft above the top of the aquifer (El. 720.0) and 12.0 ft above final excavation subgrade (El. 726.0).",
          space_before=1, space_after=4, bullet=True)

    p_basis_placeholder._element.getparent().remove(p_basis_placeholder._element)

    # -------------------------------------------------------------
    # SECTION 4: FINDINGS
    # -------------------------------------------------------------
    p_findings_placeholder = find_p_by_text("Number each finding. Each finding cites the document and the page or sheet it rests on.")

    # Finding 1
    add_subheading(p_findings_placeholder, "Finding 1: Formal Withdrawal of Dry-Excavation Assumption and Reliance on an Unengineered, Unpermitted Dewatering Scheme")
    add_p(p_findings_placeholder,
          bold_prefix="Record Citations: ",
          text="Submittal 31-SH-B Rev.1 §3.4; Revision 2 Supplement KE-L-2026-0713 §1 & §R2.1; Submittal 31-DW-A Rev.1 Parts 1.2 & 4.1; GIR KGI-2024-0417 Rev.2 §9.6; Progress Meeting Minutes No. 26 Item 26.5.3.",
          space_before=1, space_after=2)
    add_p(p_findings_placeholder,
          text="In Submittal 31-SH-B Rev.1, Kesterline performed all shoring calculations on the explicit premise that the Block B excavation would be entirely dry, claiming reliance on the Contractor's Dewatering Plan (Submittal 31-DW-A Rev.1). However, Submittal 31-DW-A Part 1.2 explicitly disclaimed Block B ('For the avoidance of doubt: no interior drawdown system is proposed for Block B under this plan... It does NOT extend to the separate deep excavation planned beneath Block B'). In Revision 2 Section R2.1, Kesterline formally withdraws the dry-excavation assumption and introduces a conceptual depressurization scheme comprising four 8-inch relief wells (RW-B1 through RW-B4) pumped to hold the confined piezometric head at or below El. 726.5 ft, achieving 11.5 ft of drawdown from the ambient head of El. 738.0 ft.",
          space_before=1, space_after=2)
    add_p(p_findings_placeholder,
          text="Review finding: Kesterline's depressurization proposal is an unengineered narrative concept that does not satisfy contract requirements. Revision 2 provides zero hydrogeologic calculations, no aquifer pumping test data, no well-interference or radius-of-influence modeling, no estimated discharge flow rates, no pump specifications, no electrical redundancy or backup generator provisions, and no discharge routing. Furthermore, GIR §9.6 mandates that all dewatering discharge obtain an Ohio EPA NPDES permit; no permit application or authorization exists for Block B confined aquifer pumping. Because the confined SW-GW aquifer is highly transmissive and regionally continuous, dropping the piezometric head by 11.5 ft will require high continuous pumping volumes. If pumping experiences an unscheduled interruption or mechanical/electrical failure, piezometric rebound will occur within minutes to hours, causing sudden catastrophic base heave and flooding of the excavation. Reliance on an unpermitted, unmodeled dewatering concept without a standalone, reviewed Submittal 31-DW-B is rejected.",
          space_before=1, space_after=4)

    # Finding 2
    add_subheading(p_findings_placeholder, "Finding 2: Verification of Excavation Base Heave Stability Under Ambient versus Controlled Depressurized Regimes")
    add_p(p_findings_placeholder,
          bold_prefix="Record Citations: ",
          text="Revision 2 Supplement KE-L-2026-0713 §R2.2; GIR KGI-2024-0417 Rev.2 §8.2 & §9.4; DBM CB-DBM-001 Rev.2 §6.2; Boring Logs B-04 & B-08.",
          space_before=1, space_after=2)
    add_p(p_findings_placeholder,
          text="With final excavation subgrade at El. 726.0 ft and the top of the confined SW-GW aquifer at El. 720.0 ft, a 6.0 ft cohesive clay plug remains across the base of the excavation. Stability against artesian base heave is governed by DBM §6.2, which requires applying a 0.90 resistance factor to total soil self-weight and achieving a minimum factor of safety of FS >= 1.50 against upward hydrostatic pressure.",
          space_before=1, space_after=2)
    add_p(p_findings_placeholder,
          text="Working and calculations: For the 6.0 ft clay plug at saturated unit weight γclay = 120 pcf, unfactored weight W = 6.0 ft × 120 pcf = 720.0 psf. The factored resisting weight is 0.9W = 648.0 psf.",
          space_before=1, space_after=2)
    add_p(p_findings_placeholder,
          text="Case A — Ambient Uncontrolled Aquifer Head (El. 738.0 ft): Under natural conditions logged in B-04 and B-08, the piezometric head above the aquifer top (El. 720.0) is hw = 738.0 - 720.0 = 18.0 ft (12.0 ft above subgrade). The upward hydrostatic uplift pressure is u_ambient = 18.0 ft × 62.4 pcf = 1,123.2 psf. The resulting factor of safety is FS_heave,ambient = 648.0 psf / 1,123.2 psf = 0.58 << 1.50. Under ambient conditions, the base of the excavation will experience immediate, catastrophic base heave blowout and boiling.",
          space_before=1, space_after=2, bullet=True)
    add_p(p_findings_placeholder,
          text="Case B — Depressurized Target Aquifer Head (El. 726.5 ft): Under Kesterline's target drawdown, the head above the aquifer top is hw = 726.5 - 720.0 = 6.5 ft (0.5 ft above subgrade). The upward uplift pressure is u_controlled = 6.5 ft × 62.4 pcf = 405.6 psf. The resulting factor of safety is FS_heave,controlled = 648.0 psf / 405.6 psf = 1.60 >= 1.50. This mathematical check is verified as correct (FS = 1.60 meets the DBM §6.2 threshold), but it is entirely contingent upon 100% continuous, uncompromised depressurization.",
          space_before=1, space_after=4, bullet=True)

    # Finding 3
    add_subheading(p_findings_placeholder, "Finding 3: Verification of Layered Effective-Stress and Hydrostatic Lateral Pressure Demands Above Subgrade")
    add_p(p_findings_placeholder,
          bold_prefix="Record Citations: ",
          text="Revision 2 Supplement KE-L-2026-0713 §R2.3 & Table 2; Submittal 31-SH-B Rev.1 §4.1 & §4.3; GIR KGI-2024-0417 Rev.2 §6 & §7; DBM CB-DBM-001 Rev.2 §5.",
          space_before=1, space_after=2)
    add_p(p_findings_placeholder,
          text="In Section R2.3, Kesterline replaced the flawed Rev.1 dry pressure diagram with a layered effective-stress analysis combined with full hydrostatic pressure below the shallow design water table at El. 742.0 ft. Over the exposed cut height of H = 24.0 ft (El. 750.0 to El. 726.0), lateral earth pressures are driven by 250 psf uniform construction surcharge, Stratum 1 sand/fill (El. 750.0–738.0, γ = 118 pcf, Ka = 0.307), Stratum 2 CL clay (El. 738.0–726.0, γ = 120 pcf, drained φ' = 26°, c' = 100 psf), and hydrostatic water head acting over hw = 742.0 - 726.0 = 16.0 ft.",
          space_before=1, space_after=2)
    add_p(p_findings_placeholder,
          text="Working and calculations: Hydrostatic water thrust acting from El. 742.0 to El. 726.0 is Pw = 0.5 · γw · hw^2 = 0.5 × 62.4 pcf × (16.0 ft)^2 = 7,987.2 lb/ft. The resultant acts at one-third height above subgrade, at El. 726.0 + 16.0/3 = El. 731.33 ft. The moment arm about the ground anchor waler at El. 745.5 ft is yw = 745.5 - 731.333 = 14.167 ft, generating a driving overturning moment of Mw = 7,987.2 lb/ft × 14.167 ft = 113,152 ft-lb/ft. The layered effective soil thrust plus 250 psf surcharge contributes Psoil = 11,622.8 lb/ft with an effective centroid arm of ysoil = 10.681 ft about El. 745.5, producing Msoil = 124,141 ft-lb/ft. The total horizontal driving force is P = Psoil + Pw = 11,622.8 + 7,987.2 = 19,610 lb/ft, and total driving overturning moment about the anchor elevation is MD = 124,141 + 113,152 = 237,293 ft-lb/ft. Total vertical overburden stress at subgrade is σv0 = 250 + (12.0 × 118) + (12.0 × 120) = 3,106 psf. This loading formulation is verified as technically sound and conforms to project criteria.",
          space_before=1, space_after=4)

    # Finding 4
    add_subheading(p_findings_placeholder, "Finding 4: Sheet-Pile Toe Embedment Check and Direct Physical Breach of the Confined Artesian Aquifer")
    add_p(p_findings_placeholder,
          bold_prefix="Record Citations: ",
          text="Revision 2 Supplement KE-L-2026-0713 §R2.4; Submittal 31-SH-B Rev.1 §6 & §13.1; GIR KGI-2024-0417 Rev.2 §9.4 & §9.6; USACE EM 1110-2-2504 §4.2; U.S. Steel Sheet Piling Design Manual (1984).",
          space_before=1, space_after=2)
    add_p(p_findings_placeholder,
          text="In Section R2.4, Kesterline revised the sheet-pile toe embedment from D = 4.0 ft (tip El. 722.0 ft in Rev.1) to D = 6.5 ft below subgrade, setting the sheet-pile tip at El. 719.5 ft (total sheet length 30.5 ft). The net passive resistance in the CL clay is computed via the undrained total-stress formulation for anchored bulkheads in clay: pn = 4·su - σv0 = 4(1,400 psf) - 3,106 psf = 2,494.0 psf. Over D = 6.5 ft, unfactored passive toe resistance is Pp = 2,494.0 psf × 6.5 ft = 16,211 lb/ft acting at mid-depth El. 722.75 ft (arm zp = 745.5 - 722.75 = 22.75 ft about waler El. 745.5). Resisting moment is MR = 16,211 lb/ft × 22.75 ft = 368,800 ft-lb/ft. The rotational factor of safety is FStoe = MR / MD = 368,800 / 237,293 = 1.55 >= 1.50.",
          space_before=1, space_after=2)
    add_p(p_findings_placeholder,
          text="Fatal engineering deficiency: While the rotational equilibrium calculation yields FS = 1.55, the physical implementation is catastrophic. The top of the confined dense sand and gravel artesian aquifer sits at El. 720.0 ft. A tip elevation of El. 719.5 ft drives the sheet piling 0.5 ft INTO the confined aquifer, completely puncturing the bottom of the cohesive clay aquitard! GIR §9.6 explicitly mandates: 'The confined-aquifer condition and the aquitard behavior of the CL clay must be preserved. Any activity that penetrates the clay across the plant-room footprint — including piles, pressure-relief wells, or shoring elements — must be sealed at the aquitard elevation so as not to short-circuit the aquitard.' Driving 30.5 ft PZ-35 steel sheet piles with a heavy vibratory and impact hammer into the pressurized artesian aquifer creates open vertical seepage conduits along sheet interlocks and sheared clay interfaces. Groundwater under artesian pressure will channel up the sheet-pile perimeter, causing severe piping, sand boiling, loss of toe passive resistance, and basal softening. Kesterline's assertion that 'the penetration is nominal and the sheet-pile wall is not credited as a cutoff' is a gross technical error. The toe embedment design is rejected.",
          space_before=1, space_after=4)

    # Finding 5
    add_subheading(p_findings_placeholder, "Finding 5: Tieback Ground Anchor Design Failure — Gross Stratigraphic Misalignment, Deficient Bond Capacity, and Artesian Blowout Hazard")
    add_p(p_findings_placeholder,
          bold_prefix="Record Citations: ",
          text="Revision 2 Supplement KE-L-2026-0713 §R2.5; Submittal 31-SH-B Rev.1 §10; FHWA-IF-99-015 Tables 4 & 5; PTI DC35.1 §6.2; GIR KGI-2024-0417 Rev.2 §6 & §7.",
          space_before=1, space_after=2)
    add_p(p_findings_placeholder,
          text="In Section R2.5, Kesterline details lateral support near the top of the wall using a single row of tieback ground anchors installed at waler elevation El. 745.5 ft, inclined at 20° below horizontal, spaced at 6.0 ft on center. Crediting allowable toe passive resistance Pp,allow = 16,211 / 1.50 = 10,807 lb/ft against horizontal driving thrust P = 19,610 lb/ft yields a horizontal anchor reaction of Th = 8,803 lb/ft. The design anchor working load is Tdesign = (8,803 lb/ft × 6.0 ft) / cos(20°) = 52,818 / 0.93969 = 56,208 lb = 56.2 kips. Each anchor is detailed with a 25.0 ft unbonded free length (Lfree) and a 24.0 ft bond length (Lbond), for a total tendon length of 49.0 ft in a nominal 6.0-in drill hole (dh = 6.0 in).",
          space_before=1, space_after=2)
    add_p(p_findings_placeholder,
          text="Gross stratigraphic and geotechnical blunder: A rigorous geometric elevation trace along the anchor drill path reveals a fatal design error:",
          space_before=1, space_after=2)
    add_p(p_findings_placeholder,
          text="Anchor head elevation at waler: El. 745.50 ft.",
          space_before=1, space_after=2, bullet=True)
    add_p(p_findings_placeholder,
          text="Elevation at start of bond zone: El. 745.50 - [25.0 ft × sin(20°)] = 745.50 - 8.55 ft = El. 736.95 ft.",
          space_before=1, space_after=2, bullet=True)
    add_p(p_findings_placeholder,
          text="Elevation at end of bond zone: El. 745.50 - [49.0 ft × sin(20°)] = 745.50 - 16.76 ft = El. 728.74 ft.",
          space_before=1, space_after=2, bullet=True)
    add_p(p_findings_placeholder,
          text="Per GIR §6, Stratum 2 (the CL clay aquitard) extends from El. 738.0 ft down to El. 720.0 ft. Therefore, the ENTIRE 24.0 ft bond zone (El. 736.95 to El. 728.74) is located 100% within the soft-to-stiff, normally-consolidated CL clay aquitard! Kesterline computed bond capacity using a design bond stress of τbond = 20.0 psi (1.44 tsf) taken from FHWA-IF-99-015 Table 4. However, FHWA Table 4 explicitly applies ONLY to COHESIONLESS SOILS (sand and gravel). For cohesive clay soils, FHWA-IF-99-015 Table 5 and PTI DC35.1 govern: the maximum presumptive bond stress for pressure-grouted anchors in stiff clay is only 5.0 to 7.0 psi (0.36 to 0.50 tsf, or α·su ≈ 420–700 psf ≈ 2.9–4.9 psi).",
          space_before=1, space_after=2)
    add_p(p_findings_placeholder,
          text="Recalculation of actual anchor capacity in clay: At governing bond stresses of τclay = 5.0 to 7.0 psi, the true ultimate bond capacity is: Qult,true = π × 6.0 in × (24 ft × 12 in/ft) × (5.0 to 7.0 psi) = 27,143 lb to 38,000 lb = 27.1 to 38.0 kips. Comparing true ultimate capacity against the design working load of Tdesign = 56.2 kips yields an actual factor of safety of FSanchor = 27.1 / 56.2 = 0.48 to 38.0 / 56.2 = 0.68 << 1.0! The ground anchors WILL SUFFER IMMINENT PULLOUT FAILURE well before reaching their design working load, and cannot even support the specified lock-off load of 42.2 kips or the proof load of 74.8 kips.",
          space_before=1, space_after=2)
    add_p(p_findings_placeholder,
          text="Artesian drilling hazard if extended into aquifer: If Kesterline attempted to reach Stratum 3 (sand and gravel below El. 720.0) to achieve 20 psi bond stress, the required free length along a 20° inclination would be (745.5 - 720.0) / sin(20°) = 25.5 / 0.34202 = 74.56 ft. Adding a 24.0 ft bond zone requires a total anchor length of 98.56 ft (horizontal reach of 92.6 ft). Drilling dozens of 6-inch tieback holes through the clay aquitard into a confined aquifer pressurized with 18 ft of artesian head creates an extreme risk of catastrophic down-hole blowouts, artesian piping, and unsealable hydraulic communication through the aquitard. The tieback design is fundamentally deficient and is rejected.",
          space_before=1, space_after=4)

    # Finding 6
    add_subheading(p_findings_placeholder, "Finding 6: Direct Spatial and Physical Clashes with Permanent Block B Foundation Piles")
    add_p(p_findings_placeholder,
          bold_prefix="Record Citations: ",
          text="Revision 2 Supplement KE-L-2026-0713 §R2.5; Structural Drawings S-101 Rev.4 & S-201 Rev.4; Daily Pile Driving Log RBC-BB-PIR-2025; Calculation CB-GEO-004 Rev.0.",
          space_before=1, space_after=2)
    add_p(p_findings_placeholder,
          text="The permanent foundation supporting Block B consists of 48 closed-end driven steel pipe piles (16-inch nominal OD, 0.500-inch wall, ASTM A252 Grade 3), driven between 11/06/2025 and 11/21/2025 from working grade El. 750.0 ft to tip elevations between El. 686.0 and El. 690.0 ft, arranged in an orthogonal grid across column lines B–L / 1–5 per Sheet S-101 Rev.4.",
          space_before=1, space_after=2)
    add_p(p_findings_placeholder,
          text="Geometric clash analysis: The plant-room shoring wall runs along column lines H–L / 3–5. Kesterline's tieback anchors are spaced at 6.0 ft centers along the perimeter waler at El. 745.5 ft, pointing outward (east and south) at an inclination of 20° below horizontal. A 49.0 ft anchor extends horizontally 49.0 ft × cos(20°) = 46.04 ft behind the wall; a 98.6 ft anchor would extend 92.61 ft. The vertical trajectory traverses from El. 745.5 down to El. 728.7 ft directly through the plan footprint of the production pile group. Kesterline performed zero spatial coordination against as-built pile locations. Rotary tieback casing will collide directly with the 16-inch heavy-wall steel pipe piles. Any strike will either destroy the tieback drill tooling or, far worse, deflect into, abrade, shear, or severely damage existing production piles that are already carrying the basement structure. Tieback anchors cannot be permitted within the driven pile field.",
          space_before=1, space_after=4)

    # Finding 7
    add_subheading(p_findings_placeholder, "Finding 7: Overburden Excavation Strips 60 kips of Geotechnical Shaft Resistance per Pile from Permanent Foundations")
    add_p(p_findings_placeholder,
          bold_prefix="Record Citations: ",
          text="Sheet S-101 Rev.4; Calculation CB-GEO-004 Rev.0 Sheets 2, 3, 4; Pile Installation Record RBC-BB-PIR-2025; GIR KGI-2024-0417 Rev.2 §9.3.",
          space_before=1, space_after=2)
    add_p(p_findings_placeholder,
          text="In Calloway Braddock calculation CB-GEO-004 Rev.0, the Structural Engineer of Record (SEOR) established the static axial capacity of each Block B 16-inch pipe pile as: Qult = Qb + Qs,lower + Qs,upper = 260 kips (end bearing) + 135 kips (shaft in sand/gravel) + 85 kips (shaft through fill and clay) = 480 kips ultimate capacity. Applying FS = 2.0 yielded an allowable geotechnical capacity of Qall = 480 / 2.0 = 240 kips per pile, which was evaluated against the design service load of Qservice = 180 kips per pile (utilization = 180 / 240 = 0.75 — Adequate).",
          space_before=1, space_after=2)
    add_p(p_findings_placeholder,
          text="Impact of plant-room excavation: The upper shaft resistance of Qs,upper = 85 kips was computed in CB-GEO-004 §3.3 across two sub-intervals from working grade El. 750.0 ft down to El. 720.0 ft: (a) Sub-interval A (Fill / upper sand, El. 750.0 to 738.0, 12 ft): Qs,A = 10 kips; and (b) Sub-interval B (CL clay, El. 738.0 to 720.0, 18 ft): Qs,B = 75 kips (based on unit side adhesion fs = 1.0 ksf over perimeter p = 4.19 ft and height 18 ft). Excavating the plant room to subgrade El. 726.0 ft removes 24.0 ft of overburden: (1) 100% of Sub-interval A is excavated, stripping 10 kips of capacity; and (2) 12.0 ft of Sub-interval B clay (El. 738.0 to 726.0) is excavated, stripping ΔQs,B = 12.0 ft × 4.19 ft × 1.0 ksf = 50.28 kips ≈ 50 kips. The total ultimate shaft capacity eliminated by excavation is 10 + 50 = 60 kips per pile! Residual ultimate pile capacity drops to Qult,residual = 480 - 60 = 420 kips. At FS = 2.0, allowable capacity drops to Qall,residual = 420 / 2.0 = 210 kips. This substantial capacity reduction has never been formally evaluated by the SEOR in an addendum to CB-GEO-004.",
          space_before=1, space_after=4)

    # Finding 8
    add_subheading(p_findings_placeholder, "Finding 8: Confined Aquifer Depressurization Induces Severe Downdrag and Accelerated Consolidation on Permanent Piles")
    add_p(p_findings_placeholder,
          bold_prefix="Record Citations: ",
          text="Revision 2 Supplement KE-L-2026-0713 §R2.1; GIR KGI-2024-0417 Rev.2 §8.3, §9.3 & §9.5; DBM CB-DBM-001 Rev.2 §6.2 & §9; Calculation CB-GEO-004 Rev.0.",
          space_before=1, space_after=2)
    add_p(p_findings_placeholder,
          text="In Revision 2 Section R2.1, Kesterline proposes to depressurize the confined SW-GW aquifer by 11.5 ft (lowering piezometric head from El. 738.0 to El. 726.5 ft) throughout excavation and substructure construction. Hydrogeologically, lowering the confined head reduces pore water pressure at the base of the CL clay aquitard by Δu = 11.5 ft × 62.4 pcf = 717.6 psf. This massive reduction in boundary pore pressure induces downward hydraulic gradients and increases vertical effective stress throughout the normally-consolidated CL clay layer, triggering rapid one-dimensional consolidation.",
          space_before=1, space_after=2)
    add_p(p_findings_placeholder,
          text="Structural overstress from negative skin friction: As documented in GIR §8.3 and §9.3, deep foundations driven from El. 750.0 through consolidating clay develop negative skin friction (downdrag) when the consolidating soil moves downward relative to the pile shaft. Over the depth where downward soil settlement exceeds pile settlement, interface shear reverses direction, acting as an ADDITIVE AXIAL LOAD rather than resistance. With 60 kips of positive shaft friction already eliminated by excavation (Finding 7), and substantial downdrag loads imposed by clay consolidation on the remaining pile shaft, total pile service demand will increase significantly above Qservice = 180 kips while allowable capacity is reduced to 210 kips. Pile utilization will severely exceed 1.0, risking settlement and structural distress of the supported building columns. The SEOR must perform a rigorous neutral-plane downdrag analysis before depressurization can be authorized.",
          space_before=1, space_after=4)

    # Finding 9
    add_subheading(p_findings_placeholder, "Finding 9: Undermining and Waterproofing Compromise of the As-Built Basement Mat and Pile Caps")
    add_p(p_findings_placeholder,
          bold_prefix="Record Citations: ",
          text="Sheet S-101 Rev.4; Sheet S-201 Rev.4 Details 1, 2, 4 & 5; Architectural Sheet A-501; Calculation CB-STR-011 Rev.0; Progress Meeting Minutes No. 26 Item 26.6.1.",
          space_before=1, space_after=2)
    add_p(p_findings_placeholder,
          text="The Block A and Block B continuous basement mat was successfully placed on 01/12/2026. The mat is 3.0 ft thick, with its top surface at El. 734.5 ft and underside at El. 731.5 ft (pile cap undersides at El. 732.0 ft, and local thickened column drops extending to El. 730.0 ft). The plant-room excavation subgrade at El. 726.0 ft will sit 5.5 ft BELOW the underside of the adjacent basement mat (and 6.0 ft below pile cap undersides).",
          space_before=1, space_after=2)
    add_p(p_findings_placeholder,
          text="Physical risk to permanent mat: Opening an unbraced or poorly tied shoring cut 5.5 ft deeper than the existing mat edge removes lateral subgrade confinement from beneath the mat. Any lateral wall deflection (Kesterline predicts 1.3 in lateral movement at El. 738.0 ft) or loss of ground during sheet driving and dewatering will result in subgrade loss, edge settlement, and flexural cracking of the mat. Furthermore, the basement waterproofing system incorporates continuous positive-side membrane and center-bulb hydrophilic PVC waterstops at cold joints B-2, F-2, and K-5 (S-201 Detail 4). Ongoing basement seepage already logged at Zone 1 drain low-point C-4 (Meeting Minutes Item 26.6.1) underscores that the below-grade waterproofing is highly vulnerable to differential movement. Dewatering-induced settlement or shoring deflection will rupture membrane seams and waterstops, causing unmitigated basement flooding.",
          space_before=1, space_after=4)

    # Finding 10
    add_subheading(p_findings_placeholder, "Finding 10: Non-Conforming Piezometer Stop-Work Trigger Violates Contractual Base Heave Safety Threshold")
    add_p(p_findings_placeholder,
          bold_prefix="Record Citations: ",
          text="Revision 2 Supplement KE-L-2026-0713 §R2.7; DBM CB-DBM-001 Rev.2 §6.2; GIR KGI-2024-0417 Rev.2 §8.2.",
          space_before=1, space_after=2)
    add_p(p_findings_placeholder,
          text="In Section R2.7, Kesterline establishes an active construction monitoring trigger for vibrating-wire piezometers VW-B1 through VW-B3, stating: 'Active construction monitoring... shall enforce a mandatory stop-work trigger if the piezometers read above El. 727.0 during excavation below El. 732.0.'",
          space_before=1, space_after=2)
    add_p(p_findings_placeholder,
          text="Safety violation analysis: At the trigger threshold of piezometric head El. 727.0 ft, the artesian head above the top of the aquifer (El. 720.0) is hw,trigger = 727.0 - 720.0 = 7.0 ft (1.0 ft above subgrade El. 726.0). The upward hydrostatic uplift pressure acting on the base of the 6.0 ft clay plug is: u_trigger = 7.0 ft × 62.4 pcf = 436.8 psf. Factored resisting plug weight per DBM §6.2 is 0.9W = 648.0 psf. The resulting factor of safety against base heave is: FS_heave,trigger = 648.0 psf / 436.8 psf = 1.48 < 1.50. Permitting excavation to proceed up to a piezometric head of El. 727.0 ft directly violates DBM §6.2, which legally mandates FS >= 1.50. To maintain FS >= 1.50, the maximum allowable upward water pressure is u_allow = 648.0 / 1.50 = 432.0 psf, which corresponds to an absolute maximum head of hw,allow = 432.0 / 62.4 = 6.923 ft, or piezometric head El. 726.92 ft. To ensure a robust operational margin, the mandatory stop-work trigger must be established at or below the design depressurization head of El. 726.5 ft (FS = 1.60). Kesterline's trigger is non-conforming and rejected.",
          space_before=1, space_after=4)

    # Finding 11
    add_subheading(p_findings_placeholder, "Finding 11: Structural Flexural Adequacy of PZ-35 Grade 50 Sheet Piling in Pure Bending")
    add_p(p_findings_placeholder,
          bold_prefix="Record Citations: ",
          text="Revision 2 Supplement KE-L-2026-0713 §R2.6; Submittal 31-SH-B Rev.1 §11.2; AISC 360-16 Chapter F; ASTM A572 Grade 50.",
          space_before=1, space_after=2)
    add_p(p_findings_placeholder,
          text="In Section R2.6, Kesterline re-checks the PZ-35 Grade 50 steel sheet-pile section (Fy = 50 ksi, elastic section modulus Sx = 48.5 in^3/ft of wall). Under AISC 360-16 Chapter F, the allowable bending stress is Fb = 0.60·Fy = 30.0 ksi. The allowable flexural capacity is Mallow = (30.0 ksi × 48.5 in^3/ft) / 12 in/ft = 121.25 kip-ft/ft (121 kip-ft/ft). Under the verified Section R2.3 lateral pressure distribution and anchor reaction at El. 745.5 ft, the calculated maximum span bending moment occurs at El. 733.1 ft with Mmax = 62.4 kip-ft/ft. The resulting structural factor of safety is FSflex = 121.25 / 62.4 = 1.94 >= 1.50. The PZ-35 section modulus is structurally adequate for the flexural demand, provided that valid, unyielding boundary supports (toe and waler reactions) are achieved.",
          space_before=1, space_after=6)

    p_findings_placeholder._element.getparent().remove(p_findings_placeholder._element)

    # -------------------------------------------------------------
    # SECTION 5: CONCLUSION AND RECOMMENDATION
    # -------------------------------------------------------------
    p_conclusion_placeholder = find_p_by_text("State the determination, the disposition recommended for the register item, and the action required.")

    add_p(p_conclusion_placeholder,
          bold_prefix="5.1  Formal Determination and Recommended Disposition: ",
          text="On the basis of the geotechnical, structural, and hydrogeologic working set forth in Section 4, Package A Register Item 048 CANNOT BE VERIFIED on the basis of Submittal 31-SH-B Rev.1 as supplemented by Revision 2 (letter KE-L-2026-0713). The submittal contains fatal non-conformances regarding ground anchor capacity, clash with permanent foundations, aquifer puncture, unengineered dewatering, and foundation overstress. The formal disposition for Register Item 048 is OPEN (Verification Withheld / Disapproved; Revise and Resubmit). The item SHALL NOT BE CLOSED.",
          space_before=4, space_after=4)

    add_p(p_conclusion_placeholder,
          bold_prefix="5.2  Design Checks Carried Forward versus Checks Rejected: ",
          text="To provide clear engineering guidance for the required Revision 3 redesign, the individual design verifications of Submittal 31-SH-B Rev.2 are categorized as follows:",
          space_before=2, space_after=3)

    # Table of checks
    checks_table = doc.add_table(rows=1, cols=4)
    checks_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(checks_table)
    
    chk_headers = ["Design Element / Check", "Submittal Section", "Disposition Status", "Technical Basis & Action Required"]
    chk_widths = [Inches(1.5), Inches(1.1), Inches(1.4), Inches(2.75)]
    
    for i, h in enumerate(chk_headers):
        c = checks_table.rows[0].cells[i]
        c.text = h
        c.width = chk_widths[i]
        format_run(c.paragraphs[0].runs[0], bold=True, size_pt=8.5, color_rgb=(255,255,255))
        set_cell_background(c, "1F497D")
        set_cell_margins(c, top=100, bottom=100, left=100, right=100)

    check_data = [
        ("Driving Pressures Above Subgrade", "Section R2.3", "CARRIED FORWARD", "Layered effective-stress + hydrostatic loading (P = 19,610 lb/ft, MD = 237,293 ft-lb/ft) correctly models shallow water table at El. 742.0. Verified."),
        ("Sheet-Pile Flexural Capacity", "Section R2.6", "CARRIED FORWARD", "PZ-35 Gr. 50 provides Mallow = 121 kip-ft/ft vs Mmax = 62.4 kip-ft/ft (FS = 1.94 >= 1.50). Structural section adequate in pure bending."),
        ("Base Heave Formulation (Math Only)", "Section R2.2", "CARRIED FORWARD (CONDITIONAL)", "Mathematical check at El. 726.5 yields FS = 1.60 >= 1.50 per DBM §6.2. Carried forward strictly conditional upon an approved, operational depressurization plan."),
        ("Active Aquifer Depressurization", "Section R2.1", "REJECTED (CANNOT CARRY)", "Unengineered narrative concept. No hydrogeologic model, pump sizing, backup power, settlement analysis, or Ohio EPA NPDES discharge permit."),
        ("Sheet-Pile Toe Embedment", "Section R2.4", "REJECTED (CANNOT CARRY)", "Toe at El. 719.5 punctures confined artesian aquifer top (El. 720.0) by 0.5 ft, breaching clay aquitard in direct violation of GIR §9.6. Artesian piping risk."),
        ("Tieback Ground Anchor Design", "Section R2.5", "REJECTED (CANNOT CARRY)", "Bond zone lies 100% in CL clay, but was designed using sand bond stress (20 psi). Actual clay capacity is 27.1–38.0 kips vs 56.2 kips load (FS = 0.48–0.68, pullout failure)."),
        ("Spatial Coordination / Clash", "Section R2.5", "REJECTED (CANNOT CARRY)", "Tiebacks drilled at 20° project 46–93 ft horizontally, directly clashing with the grid of 48 permanent 16-inch pipe piles driven under Block B."),
        ("Piezometer Stop-Work Trigger", "Section R2.7", "REJECTED (CANNOT CARRY)", "Trigger threshold of El. 727.0 ft yields FS = 1.48 < 1.50, violating DBM §6.2. Trigger must be established at or below El. 726.5 ft (FS = 1.60).")
    ]

    for row_info in check_data:
        r = checks_table.add_row()
        for idx, val in enumerate(row_info):
            cell = r.cells[idx]
            cell.width = chk_widths[idx]
            cell.text = val
            is_bold = (idx == 2)
            color = (180, 0, 0) if "REJECTED" in val else ((0, 120, 0) if "CARRIED" in val else (0,0,0))
            format_run(cell.paragraphs[0].runs[0], size_pt=8.0, bold=is_bold, color_rgb=color)
            set_cell_margins(cell, top=70, bottom=70, left=90, right=90)

    p_conclusion_placeholder._element.addprevious(checks_table._element)

    add_p(p_conclusion_placeholder,
          bold_prefix="5.3  Impact on Permanent Work Already Built at Block B: ",
          text="Releasing the deep excavation under the current shoring and dewatering design would severely compromise permanent Block B work as follows:",
          space_before=4, space_after=3)

    add_p(p_conclusion_placeholder,
          text="Loss of Pile Shaft Capacity: Removing 24 ft of overburden down to subgrade El. 726.0 ft eliminates 60 kips of ultimate shaft resistance per pile (10 kips in fill + 50 kips in clay) credited in SEOR calculation CB-GEO-004, reducing allowable capacity from 240 kips to 210 kips per pile.",
          space_before=1, space_after=2, bullet=True)
    add_p(p_conclusion_placeholder,
          text="Induced Downdrag Overstress: Drawing down the confined aquifer head by 11.5 ft accelerates one-dimensional consolidation of the 18-ft CL clay aquitard, transforming remaining shaft resistance into severe negative skin friction (downdrag). Adding downdrag to the 180-kip service load against the reduced 210-kip capacity will cause pile utilization to severely exceed 1.0.",
          space_before=1, space_after=2, bullet=True)
    add_p(p_conclusion_placeholder,
          text="Physical Destruction from Tieback Clashes: Anchors drilled at 20° across the foundation footprint will strike, abrade, or distort the 48 permanent 16-inch pipe piles.",
          space_before=1, space_after=2, bullet=True)
    add_p(p_conclusion_placeholder,
          text="Undermining of Cast Basement Mat: Excavating 5.5 ft below the underside of the existing basement mat (El. 731.5) and pile caps (El. 732.0) removes lateral subgrade confinement, causing edge distress, angular distortion, and waterstop rupture at joints B-2, F-2, and K-5.",
          space_before=1, space_after=4, bullet=True)

    add_p(p_conclusion_placeholder,
          bold_prefix="5.4  Required Deliverables and Responsible Parties (Prerequisites to Excavation): ",
          text="Before the Block B plant-room excavation hold-point can be released, the following engineering submittals and approvals must be produced:",
          space_before=2, space_after=3)

    add_p(p_conclusion_placeholder,
          bold_prefix="1. Kesterline Engineering, PC (Delegated Shoring Designer): ",
          text="Must prepare and seal Submittal 31-SH-B Revision 3, incorporating: (a) complete replacement of tieback anchors with an internally braced support scheme (e.g., corner struts, cross-lot braces, or inclined rakers bearing on mat kickers) to eliminate all clashes with existing piles and avoid drilling into the clay aquitard; (b) re-established sheet-pile toe embedment terminating above El. 720.0 ft (e.g., tip at El. 722.0 ft) to preserve an intact clay aquitard plug, or an engineered cutoff system verified against piping; and (c) revision of the piezometer stop-work trigger to El. 726.5 ft or below (maintaining FS >= 1.50).",
          space_before=1, space_after=2, bullet=True)
    add_p(p_conclusion_placeholder,
          bold_prefix="2. Rowan Bay Constructors, Inc. / Dewatering Subcontractor: ",
          text="Must prepare and submit a standalone Block B Dewatering and Depressurization Plan (Submittal 31-DW-B) including: (a) hydrogeologic pumping test analysis, well hydraulics, and discharge rate calculations; (b) dual-pump redundancy and an on-site automatic transfer generator to prevent piezometric rebound; (c) a ground settlement impact assessment on adjacent structures; and (d) an approved Ohio EPA NPDES discharge permit.",
          space_before=1, space_after=2, bullet=True)
    add_p(p_conclusion_placeholder,
          bold_prefix="3. Calloway Braddock Structural Engineers, LLC (SEOR): ",
          text="Must issue a formal engineering addendum to Calculation CB-GEO-004: (a) re-evaluating the axial capacity of the 48 Block B pipe piles accounting for the loss of 60 kips shaft resistance and superimposed downdrag from 11.5 ft aquifer drawdown; and (b) verifying edge stability, unbraced column lengths, and waterstop integrity for the basement mat adjacent to the 5.5 ft deeper plant-room cut.",
          space_before=1, space_after=4, bullet=True)

    add_p(p_conclusion_placeholder,
          bold_prefix="5.5  Schedule Impact on Planned 08/10/2026 Excavation Start: ",
          text="The General Contractor's planned excavation start date of 08/10/2026 CANNOT BE MAINTAINED and is formally FROZEN under project hold-point rules. No excavation mobilization, sheet driving, or dewatering may commence. A realistic schedule path requires: 2 weeks for Kesterline Rev.3 redesign; 2 weeks for Submittal 31-DW-B preparation and SEOR addendum; 1 week for Thelbridge verification review; and 2 to 4 weeks for Ohio EPA NPDES discharge permit processing. This represents a critical-path delay of approximately 4 to 6 weeks, shifting the earliest viable excavation start to mid-to-late September 2026.",
          space_before=2, space_after=4)

    add_p(p_conclusion_placeholder,
          bold_prefix="5.6  Package A Register Response to be Recorded: ",
          text="The following official response shall be entered into the Package A Review Comment and Verification Register under Item 048 on 07/20/2026:",
          space_before=2, space_after=2)

    # Register response callout box
    reg_box = doc.add_table(rows=1, cols=1)
    reg_box.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(reg_box, color="1F497D")
    c_reg = reg_box.rows[0].cells[0]
    set_cell_background(c_reg, "F2F2F2")
    set_cell_margins(c_reg, top=120, bottom=120, left=150, right=150)
    
    p_reg = c_reg.paragraphs[0]
    p_reg.paragraph_format.space_before = Pt(2)
    p_reg.paragraph_format.space_after = Pt(2)
    p_reg.paragraph_format.line_spacing = 1.15
    
    r_reg_title = p_reg.add_run("REGISTER RECORD ENTRY — ITEM 048 (PACKAGE A)\n")
    format_run(r_reg_title, bold=True, size_pt=9.0, color_rgb=(31, 73, 125))
    
    reg_text = (
        "Response / Disposition: Verification withheld; Submittal 31-SH-B Rev.1 as supplemented by Rev.2 (KE-L-2026-0713) is DISAPPROVED and NOT VERIFIED for construction. "
        "Review by Thelbridge identifies fatal engineering non-conformances: (1) Ground anchor bond zone (El. 736.95 to 728.74) is located 100% within the CL clay aquitard, but was designed using cohesionless bond stress (20 psi, FHWA Table 4); actual clay bond capacity (5–7 psi, Table 5) yields Qult = 27.1–38.0 kips vs 56.2 kips design load (FS = 0.48–0.68, pullout failure). "
        "(2) Anchors drilled at 20° clash directly with the grid of 48 permanent 16-inch pipe piles driven under Block B. "
        "(3) Sheet-pile toe embedment to El. 719.5 punctures the confined artesian aquifer top (El. 720.0) by 0.5 ft, breaching the clay aquitard in direct violation of GIR §9.6 and creating artesian piping hazards. "
        "(4) Proposed 11.5 ft aquifer depressurization lacks hydrogeologic modeling, backup power, settlement analysis, and Ohio EPA NPDES discharge permit; Submittal 31-DW-A Rev.1 explicitly disclaimed Block B. "
        "(5) Excavating 24 ft strips 60 kips ultimate shaft resistance per pile, and 11.5 ft aquifer drawdown induces significant downdrag on existing Block B piles, neither of which has been evaluated by the SEOR (CB-GEO-004). "
        "(6) Piezometer stop-work trigger of El. 727.0 violates DBM §6.2 (FS = 1.48 < 1.50). "
        "Block B plant-room excavation planned for 08/10/2026 is FROZEN under project hold-point rules. Resubmittal of Rev.3 (internally braced SOE), Contractor Submittal 31-DW-B with NPDES permit, and SEOR pile capacity re-evaluation required before hold-point release. "
        "Status remains OPEN.\n"
        "Response by: A. Vance (Thelbridge)  |  Response Date: 07/20/2026  |  Status: Open"
    )
    r_reg_body = p_reg.add_run(reg_text)
    format_run(r_reg_body, size_pt=8.5, bold=False, italic=False)

    p_conclusion_placeholder._element.addprevious(reg_box._element)
    p_conclusion_placeholder._element.getparent().remove(p_conclusion_placeholder._element)

    # -------------------------------------------------------------
    # SIGNATORY BLOCK (P23, P24, P25, P26)
    # -------------------------------------------------------------
    # Update Name, Title, Org, Date
    p_name = find_p_by_text("Name")
    p_title = find_p_by_text("Title")
    p_org = find_p_by_text("Thelbridge Project Management Services - Owner's Representative")
    p_sig_date = find_p_by_text("Date")

    if p_name:
        p_name.text = "Adrian Vance, PE"
        format_run(p_name.runs[0], bold=True, size_pt=10.0)
    if p_title:
        p_title.text = "Project Engineer (Structural/Geotechnical)"
        format_run(p_title.runs[0], bold=False, size_pt=10.0)
    if p_org:
        p_org.text = "Thelbridge Project Management Services — Owner's Representative"
        format_run(p_org.runs[0], bold=False, size_pt=10.0)
    if p_sig_date:
        p_sig_date.text = "07/20/2026"
        format_run(p_sig_date.runs[0], bold=False, size_pt=10.0)

    # Save document
    doc.save(output_path)
    print(f"Successfully generated {output_path} (size: {os.path.getsize(output_path)} bytes)")

if __name__ == "__main__":
    create_full_memo()
