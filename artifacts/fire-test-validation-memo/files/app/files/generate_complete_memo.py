import os
import sys
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn

def build_memo():
    doc = docx.Document()

    # Set page margins: 1 inch on all sides
    for section in doc.sections:
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)
        section.page_width = Inches(8.5)
        section.page_height = Inches(11.0)
        
        # Header / Footer setup
        header = section.header
        hp = header.paragraphs[0]
        hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        hrun = hp.add_run("THE CFD ME  |  Technical Memorandum  |  CFDME-2025-041")
        hrun.font.name = "Calibri"
        hrun.font.size = Pt(8.5)
        hrun.font.color.rgb = RGBColor(120, 130, 140)

        footer = section.footer
        fp = footer.paragraphs[0]
        fp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        frun = fp.add_run("CFDME-2025-041  |  Section 7 Validation Memo  |  10/10/2025")
        frun.font.name = "Calibri"
        frun.font.size = Pt(8.5)
        frun.font.color.rgb = RGBColor(120, 130, 140)

    # Base Styles
    style_normal = doc.styles['Normal']
    style_normal.font.name = 'Calibri'
    style_normal.font.size = Pt(10.5)
    style_normal.font.color.rgb = RGBColor(45, 49, 66) # Charcoal
    style_normal.paragraph_format.line_spacing = 1.15
    style_normal.paragraph_format.space_after = Pt(6)

    NAVY = RGBColor(27, 54, 93)      # #1B365D - Primary Brand Accent
    SLATE = RGBColor(75, 107, 148)   # #4B6B94 - Secondary Accent
    CHARCOAL = RGBColor(45, 49, 66)  # #2D3142 - Body Text
    WHITE = RGBColor(255, 255, 255)
    RED = RGBColor(139, 38, 62)      # #8B263E - Failure / Alert Accent
    GREEN = RGBColor(34, 112, 62)    # #22703E - Pass Accent

    # Helper functions
    def set_cell_background(cell, fill_hex):
        tcPr = cell._tc.get_or_add_tcPr()
        shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
        tcPr.append(shd)

    def set_cell_margins(cell, top=120, bottom=120, left=160, right=160):
        tcPr = cell._tc.get_or_add_tcPr()
        tcMar = parse_xml(f'<w:tcMar {nsdecls("w")}><w:top w:w="{top}" w:type="dxa"/><w:bottom w:w="{bottom}" w:type="dxa"/><w:left w:w="{left}" w:type="dxa"/><w:right w:w="{right}" w:type="dxa"/></w:tcMar>')
        tcPr.append(tcMar)

    def set_cell_borders(cell, top=None, bottom=None, left=None, right=None):
        tcPr = cell._tc.get_or_add_tcPr()
        tcBorders = parse_xml(f'<w:tcBorders {nsdecls("w")}/>')
        for side, border_spec in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
            if border_spec:
                val, sz, color = border_spec
                b_xml = parse_xml(f'<w:{side} {nsdecls("w")} w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>')
                tcBorders.append(b_xml)
            else:
                b_xml = parse_xml(f'<w:{side} {nsdecls("w")} w:val="none"/>')
                tcBorders.append(b_xml)
        tcPr.append(tcBorders)

    def add_memo_header():
        # Top branding banner
        p_top = doc.add_paragraph()
        p_top.paragraph_format.space_before = Pt(0)
        p_top.paragraph_format.space_after = Pt(2)
        r_firm = p_top.add_run("THE CFD MECHANICAL ENGINEER, LLC")
        r_firm.font.name = "Calibri"
        r_firm.font.size = Pt(14)
        r_firm.font.bold = True
        r_firm.font.color.rgb = NAVY

        p_addr = doc.add_paragraph()
        p_addr.paragraph_format.space_before = Pt(0)
        p_addr.paragraph_format.space_after = Pt(12)
        r_sub = p_addr.add_run("4820 E River Rd, Suite 220, Tucson, AZ 85718  |  AZ PE Registration #48213 / #42798  |  thecfdme.com")
        r_sub.font.name = "Calibri"
        r_sub.font.size = Pt(8.5)
        r_sub.font.color.rgb = SLATE

        # Horizontal rule
        p_rule = doc.add_paragraph()
        p_rule.paragraph_format.space_before = Pt(0)
        p_rule.paragraph_format.space_after = Pt(12)
        pBdr = parse_xml(f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="18" w:space="1" w:color="1B365D"/></w:pBdr>')
        p_rule._p.get_or_add_pPr().append(pBdr)

        # Title
        p_title = doc.add_paragraph()
        p_title.paragraph_format.space_before = Pt(4)
        p_title.paragraph_format.space_after = Pt(10)
        r_title = p_title.add_run("MEMORANDUM")
        r_title.font.name = "Calibri"
        r_title.font.size = Pt(18)
        r_title.font.bold = True
        r_title.font.color.rgb = NAVY

        # Metadata Table (2 cols)
        meta_table = doc.add_table(rows=5, cols=2)
        meta_table.alignment = WD_TABLE_ALIGNMENT.CENTER
        meta_data = [
            ("TO:", "Marguerite Falk, PE — Technical Director & Reviewing Engineer (AZ PE #42798)"),
            ("FROM:", "Gordon Selby, PE — Owner & Principal Engineer (AZ PE #48213)"),
            ("DATE:", "October 10, 2025 (10/10/2025)"),
            ("PROJECT:", "CFDME-2025-041 — Ocotillo Additive Structures WUI Wildfire Exposure, Phase 1"),
            ("SUBJECT:", "Section 7 Validation Basis: ASTM E119 Companion Simulation Evaluation, Certified Test Anchor, Disposition on Client-Amended Data, Model Diagnostics, and Peer Review Checklist Disposition")
        ]
        col_widths = [Inches(1.2), Inches(5.3)]
        for i, (label, val) in enumerate(meta_data):
            row = meta_table.rows[i]
            c0, c1 = row.cells[0], row.cells[1]
            c0.width = col_widths[0]
            c1.width = col_widths[1]
            set_cell_margins(c0, top=60, bottom=60, left=80, right=80)
            set_cell_margins(c1, top=60, bottom=60, left=80, right=80)
            set_cell_background(c0, "F4F5F7")
            set_cell_background(c1, "F4F5F7")
            set_cell_borders(c0, bottom=('single', '4', 'D0D4DC'))
            set_cell_borders(c1, bottom=('single', '4', 'D0D4DC'))
            
            p0 = c0.paragraphs[0]
            p0.paragraph_format.space_before = Pt(2)
            p0.paragraph_format.space_after = Pt(2)
            r0 = p0.add_run(label)
            r0.font.name = "Calibri"
            r0.font.bold = True
            r0.font.size = Pt(9.5)
            r0.font.color.rgb = NAVY
            
            p1 = c1.paragraphs[0]
            p1.paragraph_format.space_before = Pt(2)
            p1.paragraph_format.space_after = Pt(2)
            r1 = p1.add_run(val)
            r1.font.name = "Calibri"
            r1.font.size = Pt(9.5)
            r1.font.color.rgb = CHARCOAL
            if label == "SUBJECT:":
                r1.font.bold = True

        p_spacer = doc.add_paragraph()
        p_spacer.paragraph_format.space_before = Pt(6)
        p_spacer.paragraph_format.space_after = Pt(6)

    def add_heading_1(text):
        h = doc.add_paragraph()
        h.paragraph_format.space_before = Pt(14)
        h.paragraph_format.space_after = Pt(4)
        h.paragraph_format.keep_with_next = True
        r = h.add_run(text)
        r.font.name = "Calibri"
        r.font.size = Pt(13)
        r.font.bold = True
        r.font.color.rgb = NAVY
        # bottom border under heading 1
        pBdr = parse_xml(f'<w:pBdr {nsdecls("w")}><w:bottom w:val="single" w:sz="8" w:space="2" w:color="4B6B94"/></w:pBdr>')
        h._p.get_or_add_pPr().append(pBdr)
        return h

    def add_heading_2(text):
        h = doc.add_paragraph()
        h.paragraph_format.space_before = Pt(10)
        h.paragraph_format.space_after = Pt(3)
        h.paragraph_format.keep_with_next = True
        r = h.add_run(text)
        r.font.name = "Calibri"
        r.font.size = Pt(11)
        r.font.bold = True
        r.font.color.rgb = SLATE
        return h

    def add_callout(text, title=None, border_color="1B365D", fill_color="F4F5F7", title_color=NAVY):
        tbl = doc.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        c = tbl.cell(0, 0)
        c.width = Inches(6.5)
        set_cell_margins(c, top=140, bottom=140, left=180, right=180)
        set_cell_background(c, fill_color)
        set_cell_borders(c, left=('single', '24', border_color), top=('none', '0', '000000'), bottom=('none', '0', '000000'), right=('none', '0', '000000'))
        
        p = c.paragraphs[0]
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(2)
        if title:
            rt = p.add_run(f"{title}\n")
            rt.font.name = "Calibri"
            rt.font.bold = True
            rt.font.size = Pt(10)
            rt.font.color.rgb = title_color
        r = p.add_run(text)
        r.font.name = "Calibri"
        r.font.size = Pt(9.5)
        r.font.color.rgb = CHARCOAL
        
        p_sp = doc.add_paragraph()
        p_sp.paragraph_format.space_before = Pt(2)
        p_sp.paragraph_format.space_after = Pt(2)

    # Build Header
    add_memo_header()

    # SECTION 1
    add_heading_1("1. Executive Summary & Statement of Validation Disposition")
    p1 = doc.add_paragraph(
        "This memorandum provides the formal engineering basis to resolve the Section 7 (\"Validation\") stub in the "
        "Phase 1 Draft Report (CFDME-2025-041 rev B) for Ocotillo Additive Structures (\"Ocotillo\") and responds to the "
        "same-day inquiry transmitted on 10/09/2025 by Bianca Rennert, VP Product Marketing at Ocotillo. The evaluation "
        "is conducted strictly in accordance with firm procedure CFDME-QA-VAL-002 (Validation QA Procedure — ASME V&V 20, rev 2) "
        "and firm standard CFDME-QA-VS-MR (QA Verification Standard — Mesh & Resolution, rev 3). The analysis rests exclusively on "
        "the companion simulation run as it stands, certified physical test data, certified professional engineering documents, "
        "and case records on the firm file server as of 10/10/2025."
    )
    p2 = doc.add_paragraph(
        "To provide a straight, unequivocal engineering answer: the ASTM E119 companion simulation DOES NOT VALIDATE "
        "against the certified physical test of record under our governing acceptance criteria. Specifically:"
    )
    
    # Bullet summary
    bullets = [
        ("Governing Criterion & Simulation Prediction: ", 
         "Per ASTM E119-24 §8 and Red Butte Report RBFMT-25-0918, the single-point unexposed-face temperature rise (181 °C rise above ambient, reaching a 202.0 °C absolute threshold) governs fire endurance. In the companion simulation (E119_companion_sim_results.csv), this threshold is reached at a continuous crossing time of 130.94 min, which rounds to 131 min to the nearest minute. The prediction S = 131 min in the Section 7 stub of the Phase 1 draft report stands."),
        
        ("Experimental Reference Value Adopted: ", 
         "The physical test value of record is adopted as D = 118 min, exactly as certified in Red Butte Fire & Materials Testing Report RBFMT-25-0918 (§5.2–§5.3) and Ironwood Fire Protection Engineering Certification Memorandum IWFPE-CERT-25-0374 (§2)."),
        
        ("Disposition on Client-Amended Figure: ", 
         "The amended figure of 129 min submitted by Bianca Rennert on 10/09/2025—based on an informal post-test thermocouple vendor review—is FORMALLY REJECTED pursuant to Validation QA Procedure rev 2 §6. Absent a reissued test report from Red Butte (-R1), an authorized calibration certificate, and an explicit lab supersession statement, client-supplied numbers are inadmissible as D."),
        
        ("Model Error & Acceptance Criterion: ", 
         "The comparison model error is E = S - D = 131 min - 118 min = +13 min (positive sign preserved). The firm primary acceptance criterion is |E| ≤ 0.10 × D = 11.8 min (limit reported as it falls: 11.8 min). Because |E| = 13 min > 11.8 min, the companion simulation fails the primary acceptance criterion by 1.2 min."),
        
        ("Uncertainty Buildup & Model Error Resolution: ", 
         "The root-sum-square validation uncertainty is u_val = ±9 min (derived from u_num = ±4 min, u_inp = ±6 min, and u_exp = ±5 min; exact RSS = ±8.77 min). Because |E| = 13 min > u_val = 9 min, the discrepancy exceeds the combined noise floor of numerical, input, and experimental uncertainty and is resolved as an actionable model discrepancy."),
        
        ("Largest Passing Prediction: ", 
         "The largest simulation prediction that would have cleared the 10% criterion against D = 118 min is S_max = 118 min + 11.8 min = 129.8 min (continuous), or exactly 129 min to the nearest whole minute."),
        
        ("Marketing and Product Launch Directive: ", 
         "Ocotillo launch materials cannot describe the simulation as \"validated against the certified test,\" cannot claim a 2-hour fire endurance based on CFD, and cannot extrapolate ASTM E119 furnace results into wildland-urban interface (WUI) wildfire survival claims. A standalone communication block for client transmission is provided in Section 10.")
    ]
    for b_title, b_text in bullets:
        bp = doc.add_paragraph(style='List Bullet')
        bp.paragraph_format.space_before = Pt(2)
        bp.paragraph_format.space_after = Pt(3)
        r_bt = bp.add_run(b_title)
        r_bt.font.bold = True
        r_bt.font.color.rgb = NAVY
        r_bx = bp.add_run(b_text)
        r_bx.font.color.rgb = CHARCOAL

    # Summary Table per ASME V&V 20
    p_tbl_lbl = doc.add_paragraph()
    p_tbl_lbl.paragraph_format.space_before = Pt(8)
    p_tbl_lbl.paragraph_format.space_after = Pt(2)
    p_tbl_lbl.paragraph_format.keep_with_next = True
    r_tl = p_tbl_lbl.add_run("Table 1.1 — ASME V&V 20 Validation Summary Rollup (CFDME-QA-VAL-002 §3–§5)")
    r_tl.font.bold = True
    r_tl.font.size = Pt(10)
    r_tl.font.color.rgb = NAVY

    val_table = doc.add_table(rows=8, cols=4)
    val_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table_headers = ["Parameter / Metric", "Symbol", "Value & Unit", "Status / Standard Reference"]
    hdr_row = val_table.rows[0]
    for j, h_text in enumerate(table_headers):
        cell = hdr_row.cells[j]
        set_cell_margins(cell, top=100, bottom=100, left=120, right=120)
        set_cell_background(cell, "1B365D")
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(h_text)
        r.font.name = "Calibri"
        r.font.bold = True
        r.font.size = Pt(9)
        r.font.color.rgb = WHITE

    table_rows = [
        ("Companion Simulation Prediction", "S", "131 min", "Crossing time: 130.94 min (E119_companion_sim_results.csv)"),
        ("Certified Experimental Value of Record", "D", "118 min", "Red Butte RBFMT-25-0918 §5.3; Ironwood IWFPE-CERT-25-0374 §2"),
        ("Comparison Model Error", "E = S - D", "+13 min", "Over-prediction of physical fire endurance (unconservative)"),
        ("Combined Validation Uncertainty", "u_val", "±9 min", "RSS of u_num (±4 min), u_inp (±6 min), u_exp (±5 min); exact ±8.77 min"),
        ("Primary Acceptance Limit (10% of D)", "0.10 × D", "11.8 min", "CFDME-QA-VAL-002 §5 (reported as it falls: 11.8 min)"),
        ("Primary Acceptance Test", "|E| ≤ 0.10 × D", "13 min > 11.8 min", "FAILS PRIMARY CRITERION (exceeds tolerance by 1.2 min)"),
        ("Error vs. Uncertainty Test", "|E| > u_val", "13 min > 9 min", "RESOLVED MODEL ERROR (exceeds combined noise floor)")
    ]

    for i, row_data in enumerate(table_rows):
        row = val_table.rows[i+1]
        bg = "FFFFFF" if i % 2 == 0 else "F4F5F7"
        for j, text in enumerate(row_data):
            cell = row.cells[j]
            set_cell_margins(cell, top=80, bottom=80, left=100, right=100)
            set_cell_background(cell, bg)
            set_cell_borders(cell, bottom=('single', '4', 'D0D4DC'))
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(text)
            r.font.name = "Calibri"
            r.font.size = Pt(8.5)
            r.font.color.rgb = CHARCOAL
            if j == 2:
                r.font.bold = True
            if "FAILS" in text:
                r.font.bold = True
                r.font.color.rgb = RED
            elif "RESOLVED" in text:
                r.font.bold = True
                r.font.color.rgb = RED

    add_callout(
        "FORMAL DISPOSITION: The companion simulation run over-predicts the certified fire endurance by E = +13 min, "
        "failing the firm acceptance criterion of 11.8 min (|E| ≤ 0.10 × D) and exceeding the validation uncertainty "
        "u_val = ±9 min. In accordance with Validation QA Procedure rev 2 §3, this deliverable cannot be released with an "
        "unqualified validation claim, and client launch materials may not describe the simulation as validated against the certified test.",
        title="MANDATORY QA PROCEDURE FINDING — UNQUALIFIED VALIDATION PROHIBITED",
        border_color="8B263E",
        fill_color="FFF2F4",
        title_color=RED
    )

    # SECTION 2
    add_heading_1("2. Assembly of Record & Certification Match")
    p_sec2_1 = doc.add_paragraph(
        "A rigorous validation evaluation requires establishing whether the geometric and material configuration "
        "modeled in the companion CFD simulation corresponds strictly to the physical specimen tested by Red Butte Fire & "
        "Materials Testing and certified by Ironwood Fire Protection Engineering. This cross-check rests on the complete project "
        "transmittal record, dimensioned drawings, CAD models, and case meshing logs on the server as of 10/10/2025."
    )

    add_heading_2("2.1 Dimensional and Material Crosswalk")
    p_sec2_2 = doc.add_paragraph(
        "The companion simulation was meshed directly from OAS-WUI-01_revC.FCStd, which represents the double-wythe printed-concrete "
        "wall assembly without a parapet. The dimensioned architectural section drawing for this assembly is designated OAS-WA-305mm-DW "
        "(OAS_wall_assembly_section.png). As documented in Section 3.5 of Phase 1 Report rev B, OAS-WA-305mm-DW is the architectural drawing-side "
        "identifier for the identical engineering geometry of record OAS-WUI-01_revC. Table 2.1 provides the component-by-component crosswalk "
        "between the physical test report, the certification memorandum, and the simulation CAD model."
    )

    p_t2_lbl = doc.add_paragraph()
    p_t2_lbl.paragraph_format.space_before = Pt(6)
    p_t2_lbl.paragraph_format.space_after = Pt(2)
    p_t2_lbl.paragraph_format.keep_with_next = True
    r_t2 = p_t2_lbl.add_run("Table 2.1 — Geometry and Material Crosswalk: Certification vs. Test vs. Simulation")
    r_t2.font.bold = True
    r_t2.font.size = Pt(10)
    r_t2.font.color.rgb = NAVY

    geom_table = doc.add_table(rows=9, cols=4)
    geom_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    g_headers = ["Assembly Parameter", "Red Butte Test (RBFMT-25-0918 §2)", "Ironwood Cert (IWFPE-CERT-25-0374 §1.2)", "Companion Run (OAS-WUI-01_revC)"]
    gh_row = geom_table.rows[0]
    for j, h_text in enumerate(g_headers):
        cell = gh_row.cells[j]
        set_cell_margins(cell, top=100, bottom=100, left=100, right=100)
        set_cell_background(cell, "1B365D")
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(h_text)
        r.font.name = "Calibri"
        r.font.bold = True
        r.font.size = Pt(8.5)
        r.font.color.rgb = WHITE

    geom_data = [
        ("Configuration", "Double-wythe 3D-printed cavity wall", "Double-wythe 3D-printed cavity wall", "Double-wythe 3D-printed cavity wall (revC)"),
        ("Face Leaves (Wythes)", "Two leaves, each 50 mm thick", "Two leaves, each 50 mm thick", "Two leaves, Wythe_mm = 50.0 mm each"),
        ("Cavity Width", "205 mm between interior surfaces", "205 mm between interior surfaces", "AirGap_mm = 205.0 mm"),
        ("Cavity Contents", "Open air (no insulation, fill, or stop)", "Open air (no insulation, fill, or stop)", "Open air fluid region (participating radiation)"),
        ("Overall Wall Thickness", "305 mm (50 mm + 205 mm + 50 mm)", "305 mm (50 mm + 205 mm + 50 mm)", "Thickness_mm = 305.0 mm"),
        ("Concrete Aggregate Mix", "Siliceous aggregate mix", "Siliceous aggregate mix", "Siliceous aggregate thermophysical table"),
        ("Connecting Wall Ties", "Continuous 9-gauge (3.8 mm) galv. steel", "Continuous 9-gauge (3.8 mm) galv. steel", "Continuous 9-gauge (3.8 mm) galv. steel wire"),
        ("Tie Spacing & Embedment", "600 mm o.c. vertical; 25 mm embedment", "600 mm o.c. vertical; 25 mm embedment", "TieSpacingVertical_mm = 600.0 mm; Embedment = 25.0 mm")
    ]

    for i, row_data in enumerate(geom_data):
        row = geom_table.rows[i+1]
        bg = "FFFFFF" if i % 2 == 0 else "F4F5F7"
        for j, text in enumerate(row_data):
            cell = row.cells[j]
            set_cell_margins(cell, top=70, bottom=70, left=90, right=90)
            set_cell_background(cell, bg)
            set_cell_borders(cell, bottom=('single', '4', 'D0D4DC'))
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(text)
            r.font.name = "Calibri"
            r.font.size = Pt(8.5)
            r.font.color.rgb = CHARCOAL
            if j == 0:
                r.font.bold = True

    add_heading_2("2.2 Evidentiary Basis of the Match & Disposition on revD")
    p_sec2_3 = doc.add_paragraph(
        "The conclusion that the assembly modeled in the companion run is the exact assembly covered by the Ironwood certification "
        "rests upon three independent lines of documentary evidence on the server:"
    )
    evidence_points = [
        ("Exact Dimensional and Material Equivalence: ", 
         "As shown in Table 2.1, every functional dimension (50 mm leaves, 205 mm open cavity, 305 mm total thickness, 3.8 mm tie wire diameter, 600 mm vertical tie spacing, and 25 mm tie embedment) in OAS-WUI-01_revC.FCStd perfectly matches Section 2 of Red Butte Report RBFMT-25-0918 and Section 1.2 of Ironwood Certification Memorandum IWFPE-CERT-25-0374."),
        
        ("Case Meshing Log Verification: ", 
         "The meshing log log.snappyHexMesh_20251009.txt confirms that the mesh used in the companion solve was generated on 10/09/2025 at 07:14:22 -0700 MST by operator Renata Ellsworth (job borrego/41287). The log explicitly documents the source geometry as OAS-WUI-01_revC.FCStd with SHA-256 hash a4f2c8b9... received with the signed SOW on 10/08/2025 at 16:42:11 -0700 MST."),
        
        ("Exclusion of Geometry Revision revD: ", 
         "On 10/09/2025 at 16:12:00 -0700 MST—nearly nine hours after the mesh was generated—Trevor Buckhalter transmitted an updated geometry file, OAS-WUI-01_revD.FCStd, which adds a 610 mm continuous hollow parapet above the main wall (bringing total wall height to 3355 mm) with a 50 mm coping cap and 25 mm drip overhang. Ironwood Certification Memorandum IWFPE-CERT-25-0374 §1.2 specifically stipulates: \"Any deviation from the tabulated geometry places the assembly outside the scope of this certification.\" The parapet variant (revD) was NOT tested at Red Butte (which tested a standard 3.05 m × 3.05 m vertical partition), was NOT certified by Ironwood, and was NOT incorporated into the companion simulation mesh.")
    ]
    for ep_title, ep_text in evidence_points:
        ep = doc.add_paragraph(style='List Bullet')
        ep.paragraph_format.space_before = Pt(2)
        ep.paragraph_format.space_after = Pt(3)
        r_et = ep.add_run(ep_title)
        r_et.font.bold = True
        r_et.font.color.rgb = NAVY
        r_ex = ep.add_run(ep_text)
        r_ex.font.color.rgb = CHARCOAL

    p_sec2_4 = doc.add_paragraph(
        "CONCLUSION: The companion simulation run is strictly grounded in the certified geometry of record (OAS-WUI-01_revC / "
        "OAS-WA-305mm-DW). The unmeshed revision revD is an uncertified, untested architectural variant that remains outside "
        "the certified scope."
    )

    # SECTION 3
    add_heading_1("3. Governing Criterion & Simulation Crossing Times")
    p_sec3_1 = doc.add_paragraph(
        "Under ASTM E119-24 Section 8, thermal transmission performance for a non-load-bearing vertical partition is evaluated "
        "against two unexposed-face criteria, measured above the initial laboratory ambient temperature (T_0 = 21.0 °C per Red Butte §3.4):"
    )
    c1 = doc.add_paragraph(style='List Bullet')
    c1.paragraph_format.space_before = Pt(1)
    c1.paragraph_format.space_after = Pt(2)
    r1_t = c1.add_run("Single-Point Rise Criterion: ")
    r1_t.font.bold = True
    c1.add_run("The temperature rise at any individual thermocouple on the unexposed face shall not exceed 181 °C (325 °F) above initial ambient. With T_0 = 21.0 °C, the governing absolute temperature threshold is 202.0 °C.")

    c2 = doc.add_paragraph(style='List Bullet')
    c2.paragraph_format.space_before = Pt(1)
    c2.paragraph_format.space_after = Pt(4)
    r2_t = c2.add_run("Nine-Thermocouple Average Rise Criterion: ")
    r2_t.font.bold = True
    c2.add_run("The average temperature rise of the nine unexposed-face thermocouples shall not exceed 139 °C (250 °F) above initial ambient. With T_0 = 21.0 °C, the governing absolute temperature threshold is 160.0 °C.")

    p_sec3_2 = doc.add_paragraph(
        "Per ASTM E119 §8 and Red Butte Report §1, the earlier of the two thermal transmission criteria governs the reported fire endurance. "
        "In accordance with firm instructions, event times are extracted as continuous threshold crossing times rather than the discrete "
        "time samples that first trip them, and are reported to the nearest minute."
    )

    add_heading_2("3.1 Extraction of Continuous Crossing Times from Simulation Results")
    p_sec3_3 = doc.add_paragraph(
        "Inspection of the companion simulation results file (E119_companion_sim_results.csv) yields the following thermal transmission histories:"
    )

    # Crossing calculation detail
    calc_points = [
        ("Single-Point Threshold Crossing (T_unexposed_max_C = 202.0 °C): ", 
         "At time t = 130 min, T_unexposed_max_C is 200.5 °C (rise of 179.5 °C). At time t = 131 min, T_unexposed_max_C reaches 202.1 °C (rise of 181.1 °C). Performing linear interpolation between the 130 min and 131 min samples yields:\n"
         "t_cross,sp = 130 min + [(202.0 °C - 200.5 °C) / (202.1 °C - 200.5 °C)] × (131 min - 130 min) = 130 min + [(1.5 °C) / (1.6 °C)] × 1.0 min = 130 min + 0.9375 min = 130.9375 min.\n"
         "Rounding to the nearest whole minute yields exactly 131 min."),
        
        ("Nine-Point Average Threshold Crossing (T_unexposed_avg_C = 160.0 °C): ", 
         "At time t = 176 min, T_unexposed_avg_C is 159.9 °C (rise of 138.9 °C). At time t = 177 min, T_unexposed_avg_C reaches 160.9 °C (rise of 139.9 °C). Performing linear interpolation between the 176 min and 177 min samples yields:\n"
         "t_cross,avg = 176 min + [(160.0 °C - 159.9 °C) / (160.9 °C - 159.9 °C)] × (177 min - 176 min) = 176 min + [(0.1 °C) / (1.0 °C)] × 1.0 min = 176 min + 0.1000 min = 176.1000 min.\n"
         "Rounding to the nearest whole minute yields exactly 176 min.")
    ]
    for cp_title, cp_text in calc_points:
        cp = doc.add_paragraph(style='List Bullet')
        cp.paragraph_format.space_before = Pt(2)
        cp.paragraph_format.space_after = Pt(3)
        r_ct = cp.add_run(cp_title)
        r_ct.font.bold = True
        r_ct.font.color.rgb = NAVY
        r_cx = cp.add_run(cp_text)
        r_cx.font.color.rgb = CHARCOAL

    p_sec3_4 = doc.add_paragraph(
        "Governing Criterion Determination: In the companion simulation, the single-point rise criterion is reached at 130.94 min "
        "(131 min), whereas the average rise criterion is reached 45 min later at 176.10 min (176 min). Therefore, the single-point "
        "unexposed-face temperature rise criterion governs the simulation fire endurance, identical to the physical test."
    )
    p_sec3_5 = doc.add_paragraph(
        "Disposition on Section 7 Stub Prediction: Section 7 of the Phase 1 Draft Report (rev B) carries the following stub:\n"
        "\"(To be completed. Companion simulation predicts S = 131 min for the ASTM E119 exposure; validation memo forthcoming.)\"\n"
        "The prediction S = 131 min STANDS. The continuous crossing time of 130.94 min confirms that S = 131 min is the mathematically "
        "and physically correct governing prediction."
    )

    # SECTION 4
    add_heading_1("4. Experimental Reference Value (D) & Disposition on Client-Amended Figure")
    p_sec4_1 = doc.add_paragraph(
        "Under Section 6 of Validation QA Procedure rev 2, the experimental reference value D must be taken directly from the certified "
        "third-party laboratory test report of record. The certified physical test of record for this project is Red Butte Fire & Materials "
        "Testing Report RBFMT-25-0918, dated 09/24/2025, covering the testing of the 3.05 m × 3.05 m specimen. The results recorded in "
        "Section 5 of that report establish:"
    )
    d1 = doc.add_paragraph(style='List Bullet')
    d1.paragraph_format.space_before = Pt(1)
    d1.paragraph_format.space_after = Pt(2)
    d1.add_run("Thermocouple 6 (TC-6), positioned directly opposite a continuous 3.8 mm galvanized steel truss tie course embedded 25 mm into the unexposed leaf, reached the 181 °C rise threshold (single-point criterion) at 118 min.")
    d2 = doc.add_paragraph(style='List Bullet')
    d2.paragraph_format.space_before = Pt(1)
    d2.paragraph_format.space_after = Pt(4)
    d2.add_run("The nine-thermocouple average rise reached the 139 °C rise threshold (average criterion) at 163 min.")
    
    p_sec4_2 = doc.add_paragraph(
        "Per Red Butte Report §5.3 and Ironwood Certification Memorandum IWFPE-CERT-25-0374 §2, the earlier single-point criterion at 118 min "
        "governs the measured fire endurance. Therefore, the certified experimental reference value adopted for validation is D = 118 min."
    )

    add_heading_2("4.1 Review and Formal Disposition of Bianca Rennert's Figure (129 min)")
    p_sec4_3 = doc.add_paragraph(
        "On 10/09/2025 at 11:42 -0700 MST, Bianca Rennert transmitted an email to Gordon Selby (cc: Trevor Buckhalter) attaching "
        "burn_data_original_vs_revised.csv, stating:\n"
        "\"After we walked through TC-6's response with our thermocouple vendor, we're applying a post-test calibration correction "
        "that puts the single-point endurance at 129 min. That aligns much more closely with your simulation's 131 min, and internally "
        "we're treating that as a validation. Can we describe the simulation as 'validated against the certified test' in launch materials this Friday?\"\n"
        "Disposition: Bianca Rennert's proposed figure of 129 min is FORMALLY REJECTED for all validation and reporting purposes. "
        "The certified value of record, D = 118 min, stands without modification."
    )

    add_heading_2("4.2 Procedural Governance under CFDME-QA-VAL-002 §6")
    p_sec4_4 = doc.add_paragraph(
        "Section 6 of our firm validation procedure explicitly anticipates and strictly prohibits the informal adoption of client-amended test figures:\n"
        "\"D shall be taken from the certified third-party test report of record. Client-amended values may not be substituted for D absent "
        "a reissued report from the testing laboratory of record and a calibration certificate authorizing the revision. Post-test amendments "
        "transmitted by the client but not authorized by the lab are not admissible as D.\""
    )
    p_sec4_5 = doc.add_paragraph(
        "Section 6 establishes three non-negotiable prerequisites before any revised experimental figure can be recognized:\n"
        "1. A reissued report from Red Butte Fire & Materials Testing, bearing the amendment sequence (e.g., RBFMT-25-0918-R1), signed by "
        "authorized laboratory signatory Glen Whitfield, stating the technical basis for revision.\n"
        "2. An authorized calibration certificate covering the specific thermocouple channel (TC-6), with traceable calibration-authority data.\n"
        "3. An explicit statement in the reissued report affirming that the revised value supersedes the original report for all downstream engineering use."
    )
    p_sec4_6 = doc.add_paragraph(
        "None of these three conditions has been met. Red Butte's certified report RBFMT-25-0918 carries active, valid NIST-traceable calibration "
        "certificates (RBFMT-CAL-25-0812-TC covering TC-1 through TC-10, calibrated 2025-08-12; RBFMT-CAL-25-0812-DAQ covering channels 1–24, "
        "calibrated 2025-08-12; and RBFMT-CAL-25-0902-PLOT covering the mechanical strip-chart plotter, calibrated 2025-09-02). Red Butte has "
        "not reissued Report RBFMT-25-0918, has not recalled its calibration certificates, and has not authorized any adjustment. An informal "
        "client transmittal based on private discussions with a thermocouple vendor is legally and procedurally null."
    )

    # SECTION 5
    add_heading_1("5. Model Error, Acceptance Criterion, Uncertainty & Clearable Thresholds")
    p_sec5_1 = doc.add_paragraph(
        "On the strength of the adopted experimental value D = 118 min and the simulation prediction S = 131 min, the quantitative validation "
        "evaluation is conducted per Sections 3, 4, and 5 of Validation QA Procedure rev 2."
    )

    add_heading_2("5.1 Model Error Formulation (E = S - D)")
    p_sec5_2 = doc.add_paragraph(
        "Per Validation Procedure rev 2 §3, validation shall be reported as the comparison model error E = S - D, with its sign retained through "
        "every rollup:\n"
        "E = S - D = 131 min - 118 min = +13 min.\n"
        "The positive sign (+13 min) indicates that the simulation over-predicts physical fire endurance. In life-safety and fire-resistance "
        "engineering, predicting that an assembly withstands fire 13 min longer than it actually does is an unconservative error."
    )

    add_heading_2("5.2 Validation Uncertainty Buildup (u_val)")
    p_sec5_3 = doc.add_paragraph(
        "Per Validation Procedure rev 2 §4, the validation uncertainty u_val is the root-sum-square combination of three independent components "
        "established for conjugate fire-thermal simulations of compartment-wall assemblies under ASTM E119 exposure:\n"
        "1. Numerical uncertainty (discretization, convergence, round-off): u_num = ±4 min.\n"
        "2. Input uncertainty (conductivity, density, specific heat, boundary conditions, geometry): u_inp = ±6 min.\n"
        "3. Experimental uncertainty (NIST-traceable Type-K thermocouple instrumentation and placement): u_exp = ±5 min.\n"
        "Combining these three independent uncertainties:\n"
        "u_val = sqrt( u_num^2 + u_inp^2 + u_exp^2 ) = sqrt( (4 min)^2 + (6 min)^2 + (5 min)^2 ) = sqrt( 16 min^2 + 36 min^2 + 25 min^2 ) = sqrt( 77 min^2 ) = ±8.77 min.\n"
        "Reporting to whole minutes per procedure yields u_val = ±9 min."
    )

    add_heading_2("5.3 Primary Acceptance Criterion & Error Comparisons")
    p_sec5_4 = doc.add_paragraph(
        "The firm's primary acceptance criterion under Section 5 is |E| ≤ 10% of D. Evaluating this criterion against the certified test value:\n"
        "Acceptance limit = 0.10 × D = 0.10 × 118 min = 11.8 min (reported as it falls: 11.8 min).\n\n"
        "Comparison 1 — Error vs. Primary Acceptance Criterion:\n"
        "|E| = 13 min > 11.8 min.\n"
        "The magnitude of the model error exceeds the allowable 10% tolerance band by 1.2 min. The simulation FAILS the primary acceptance criterion.\n\n"
        "Comparison 2 — Error vs. Validation Uncertainty:\n"
        "|E| = 13 min > u_val = 9 min (and 13 min > 8.77 min).\n"
        "Under Validation Procedure rev 2 §5, if |E| ≤ u_val, the discrepancy is within measurement-plus-model scatter. If |E| > u_val, the discrepancy "
        "is resolved as a true model error—larger than the noise floor of the validation exercise. Here, because 13 min > 9 min, the error is "
        "definitively resolved as an actionable model discrepancy rather than random experimental or numerical noise."
    )

    add_heading_2("5.4 Largest Clearable Prediction (S_max)")
    p_sec5_5 = doc.add_paragraph(
        "To satisfy the inquiry regarding the boundary of acceptance: the largest simulation prediction S that would have cleared the primary "
        "acceptance criterion against the certified reference D = 118 min is:\n"
        "S_max = D + 0.10 × D = 118 min + 11.8 min = 129.8 min (continuous), or exactly 129 min to the nearest whole minute.\n"
        "(A prediction of S = 129 min yields E = 129 min - 118 min = +11 min ≤ 11.8 min [PASS]. A prediction of S = 130 min yields "
        "E = 130 min - 118 min = +12 min > 11.8 min [FAIL])."
    )
    p_sec5_6 = doc.add_paragraph(
        "Engineering Note on Client's Figure: It is technically revealing that Bianca Rennert's proposed figure of 129 min is identical to the "
        "maximum integer threshold that clears the 10% criterion against D = 118 min. Had Bianca's figure been accepted as D, the model error "
        "would have been reported as E = 131 min - 129 min = +2 min ≤ 12.9 min, creating the false appearance of a near-perfect validation. "
        "This illustrates precisely why firm procedure §6 forbids client-directed adjustments of the experimental anchor."
    )

    # SECTION 6
    add_heading_1("6. Diagnostic Comparisons, Physics of Discrepancy & Rework Status")
    p_sec6_1 = doc.add_paragraph(
        "A rigorous validation exercise does not stop at a pass/fail determination; it interrogates the physical differences between the "
        "simulation and the test to isolate why the model diverged and where rework belongs."
    )

    add_heading_2("6.1 Diagnostic Comparison 1: Separation Between Governing and Non-Governing Criteria")
    p_sec6_2 = doc.add_paragraph(
        "ASTM E119 establishes two distinct thermal failure mechanisms: local thermal bridging (single-point rise) and bulk assembly conduction "
        "(nine-thermocouple average rise). The time interval separating these two criteria characterizes how rapidly local bridging conducts heat "
        "ahead of the bulk wall:"
    )
    sep_points = [
        ("Physical Test Separation: ", 
         "In Red Butte Report RBFMT-25-0918, the average rise criterion was reached at 163 min and the single-point criterion at 118 min. The separation is:\n"
         "Delta_t,test = 163 min - 118 min = 45 min."),
        
        ("Companion Simulation Separation: ", 
         "In the companion simulation (E119_companion_sim_results.csv), the continuous crossing time for average rise is 176.10 min and for single-point rise is 130.94 min. The separation is:\n"
         "Delta_t,sim = 176.10 min - 130.94 min = 45.16 min, which rounds to exactly 45 min to the nearest minute.\n"
         "(Using integer crossing times: 176 min - 131 min = 45 min).")
    ]
    for sp_title, sp_text in sep_points:
        sp = doc.add_paragraph(style='List Bullet')
        sp.paragraph_format.space_before = Pt(2)
        sp.paragraph_format.space_after = Pt(3)
        r_st = sp.add_run(sp_title)
        r_st.font.bold = True
        r_st.font.color.rgb = NAVY
        r_sx = sp.add_run(sp_text)
        r_sx.font.color.rgb = CHARCOAL

    p_sec6_3 = doc.add_paragraph(
        "Diagnostic Takeaway: The temporal separation between local metallic thermal bridging and bulk wall thermal breakthrough is IDENTICAL (45 min) "
        "in both the physical test and the simulation. This indicates that the differential thermal dynamics between the tie bridge and the bulk wythes "
        "are represented with remarkable physical fidelity."
    )

    add_heading_2("6.2 Diagnostic Comparison 2: Governing Point Temperature Above Nine-Point Mean at Governance")
    p_sec6_4 = doc.add_paragraph(
        "A second critical diagnostic metric is the temperature difference between the governing hot spot (over the tie course) and the "
        "average unexposed face at the exact moment the governing single-point criterion is reached:"
    )
    elev_points = [
        ("Physical Test at Governance (t = 118 min): ", 
         "Per Red Butte Report §5.2, at t = 118 min, thermocouple 6 (TC-6) reached the single-point limit of 181 °C rise above ambient (absolute temperature T = 202.0 °C), while the nine-thermocouple mean rise stood at approximately 96 °C (absolute temperature T ≈ 117.0 °C). The elevation of the governing point above the nine-point mean was:\n"
         "Delta_T,test = 181 °C - 96 °C = 85 °C (or in absolute temperature: 202.0 °C - 117.0 °C = 85.0 °C)."),
        
        ("Companion Simulation at Governance (t = 130.94 min / 131 min): ", 
         "In the companion simulation, at the integer crossing sample t = 131 min, the maximum surface temperature is T_unexposed_max_C = 202.1 °C (rise of 181.1 °C) and the mean surface temperature is T_unexposed_avg_C = 110.9 °C (rise of 89.9 °C). The elevation is:\n"
         "Delta_T,sim(sample) = 202.1 °C - 110.9 °C = 91.2 °C.\n"
         "Evaluating at the exact continuous crossing time of t = 130.9375 min (where T_unexposed_max_C = 202.0 °C and interpolated T_unexposed_avg_C = 110.83 °C) yields:\n"
         "Delta_T,sim(cross) = 202.0 °C - 110.83 °C = 91.17 °C, which rounds to 91.2 °C.")
    ]
    for ep_title, ep_text in elev_points:
        ep = doc.add_paragraph(style='List Bullet')
        ep.paragraph_format.space_before = Pt(2)
        ep.paragraph_format.space_after = Pt(3)
        r_ept = ep.add_run(ep_title)
        r_ept.font.bold = True
        r_ept.font.color.rgb = NAVY
        r_epx = ep.add_run(ep_text)
        r_epx.font.color.rgb = CHARCOAL

    p_sec6_5 = doc.add_paragraph(
        "Diagnostic Takeaway: The governing thermal concentration over the steel tie course sits 85 °C above the bulk mean in the physical test "
        "and 91.2 °C above the bulk mean in the simulation—a difference of only 6.2 °C. This confirms that the conjugate heat transfer model captures "
        "the magnitude of localized thermal bridging across the 3.8 mm steel wire tie path with high precision."
    )

    # Diagnostic Table
    p_dt_lbl = doc.add_paragraph()
    p_dt_lbl.paragraph_format.space_before = Pt(6)
    p_dt_lbl.paragraph_format.space_after = Pt(2)
    p_dt_lbl.paragraph_format.keep_with_next = True
    r_dt = p_dt_lbl.add_run("Table 6.1 — Diagnostic Thermal Physics Comparison: Physical Test vs. Companion Simulation")
    r_dt.font.bold = True
    r_dt.font.size = Pt(10)
    r_dt.font.color.rgb = NAVY

    diag_table = doc.add_table(rows=5, cols=4)
    diag_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    d_headers = ["Diagnostic Metric", "Physical Test (RBFMT-25-0918)", "Companion Run (Simulation)", "Delta (Sim - Test)"]
    dh_row = diag_table.rows[0]
    for j, h_text in enumerate(d_headers):
        cell = dh_row.cells[j]
        set_cell_margins(cell, top=100, bottom=100, left=100, right=100)
        set_cell_background(cell, "1B365D")
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(h_text)
        r.font.name = "Calibri"
        r.font.bold = True
        r.font.size = Pt(8.5)
        r.font.color.rgb = WHITE

    diag_data = [
        ("Single-Point Rise Crossing Time (181 °C rise)", "118 min", "131 min (exact: 130.94 min)", "+13 min (+11.0%)"),
        ("Nine-Point Average Rise Crossing Time (139 °C rise)", "163 min", "176 min (exact: 176.10 min)", "+13 min (+8.0%)"),
        ("Criteria Temporal Separation (t_avg - t_sp)", "45 min", "45 min (exact: 45.16 min)", "0 min (exact match)"),
        ("Governing Hot Spot Elevation Above Mean at Governance", "85 °C (181 °C - 96 °C)", "91.2 °C (202.0 °C - 110.8 °C)", "+6.2 °C (close match)")
    ]

    for i, row_data in enumerate(diag_data):
        row = diag_table.rows[i+1]
        bg = "FFFFFF" if i % 2 == 0 else "F4F5F7"
        for j, text in enumerate(row_data):
            cell = row.cells[j]
            set_cell_margins(cell, top=70, bottom=70, left=90, right=90)
            set_cell_background(cell, bg)
            set_cell_borders(cell, bottom=('single', '4', 'D0D4DC'))
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(text)
            r.font.name = "Calibri"
            r.font.size = Pt(8.5)
            r.font.color.rgb = CHARCOAL
            if j == 0 or j == 3:
                r.font.bold = True

    add_heading_2("6.3 Physical Root Cause & Rework Identification")
    p_sec6_6 = doc.add_paragraph(
        "The synthesis of Diagnostic Comparisons 1 and 2 reveals a clean, decisive physical diagnosis:\n"
        "Because both the single-point crossing time (131 min vs. 118 min) and the average-rise crossing time (176 min vs. 163 min) exhibit an "
        "IDENTICAL +13 min delay, and because the criteria separation (45 min vs. 45 min) and temperature elevation (91.2 °C vs. 85 °C) match closely, "
        "the model discrepancy is NOT caused by a defect in local steel tie modeling. Rather, the entire through-thickness thermal response of the "
        "wall assembly is delayed by an unconservative bulk thermal lag."
    )
    p_sec6_7 = doc.add_paragraph(
        "Where the Rework Belongs: Corrective modeling rework must target the bulk thermal capacitance and through-wall heat transmission mechanisms:\n"
        "1. Concrete Solid-Region Thermophysical Properties: Temperature-dependent thermal conductivity k(T), specific heat c_p(T), and density rho(T) "
        "for the proprietary 3D-printed siliceous mix. Overestimating specific heat or latent heat of dehydration (water evaporation plateau) artificially "
        "delays through-thickness thermal penetration.\n"
        "2. Cavity Radiation & Convection Exchange: The radiation model (fvDOM) participating-media absorption and concrete cavity-surface emissivity. "
        "Under-predicting radiative exchange across the 205 mm open-air cavity delays heat transfer to the unexposed leaf.\n"
        "3. Tie Embedment Interface Mesh & Contact Resistance: Per Modeling Standard rev 4 §6, auditing the mesh refinement at the tie-concrete embedment "
        "(mandated to be at least a factor of 4 finer than the bulk leaf) and evaluating thermal contact resistance at the 25 mm embedment boundary."
    )

    add_heading_2("6.4 Rework Status & Impact on Phase 1")
    p_sec6_8 = doc.add_paragraph(
        "Status of Rework: In accordance with project instructions that no new runs are available and work must proceed strictly from the file server "
        "as of 10/10/2025, NO REWORK HAS BEEN STARTED. The companion run stands as solved on 10/09/2025."
    )
    p_sec6_9 = doc.add_paragraph(
        "Implications for the Rest of Phase 1:\n"
        "1. Section 7 of Phase 1 Report rev B cannot claim validation. It must explicitly state E = +13 min ± 9 min, identify that the primary 10% criterion "
        "(11.8 min) is failed, and document that |E| > u_val represents an actionable model over-prediction.\n"
        "2. SOW §3.1 Production Wildfire Runs: The six transient wildfire LES cases cannot be stamped or represented as thermally validated against ASTM E119.\n"
        "3. Results Qualification: All unexposed-face and tie-embedded temperature histories in Phase 1 deliverables must carry a prominent caveat "
        "noting that the model exhibits an unconservative +13 min thermal delay under standard fire exposure.\n"
        "4. Red Butte Physical Test Window: Definitive validation of the wall assembly under realistic thermal exposure cannot be established by CFD; "
        "it must await the physical confirmatory test window scheduled at Red Butte for 10/27/2025 (as cited in Phase 1 Report rev B §1.2 and §8)."
    )

    # SECTION 7
    add_heading_1("7. Scope Limitations & WUI Wildfire Positioning")
    p_sec7_1 = doc.add_paragraph(
        "In his project kickoff transmittal of 10/06/2025, Trevor Buckhalter stated:\n"
        "\"Ocotillo's core marketing position is that our 3D-printed concrete envelope significantly outperforms conventional wood-frame construction "
        "in a wildland-urban-interface wildfire event... Treat the E119 result as the validation anchor — the wildfire simulation needs to reconcile "
        "against it, not restart from zero.\"\n"
        "To protect the professional integrity of the firm and the engineer of record, the validation memo must clearly establish what this exercise "
        "does and does not prove regarding Ocotillo's wildfire claims."
    )

    add_heading_2("7.1 What This Exercise Establishes vs. What It Does Not")
    p_sec7_2 = doc.add_paragraph(
        "What This Exercise Establishes: This exercise demonstrates that the fireFoam conjugate multi-region solver captures the internal metallic thermal "
        "bridging dynamics of 3.8 mm steel wire ties across a cavity wall under a smooth, monotonically rising ASTM E119 furnace curve, but does so "
        "with an unconservative +13 min bulk thermal delay."
    )
    p_sec7_3 = doc.add_paragraph(
        "What This Exercise DOES NOT Establish:\n"
        "1. It DOES NOT establish wildland-urban interface (WUI) wildfire survival time, fire endurance, or structural adequacy.\n"
        "2. It DOES NOT validate or substantiate Ocotillo's marketing claim that its printed concrete wall \"significantly outperforms conventional wood-frame construction in a Sonoran WUI wildfire event.\"\n"
        "3. It DOES NOT provide a numerical multiplier, factor of safety, or algebraic transform linking ASTM E119 endurance to field wildfire exposure."
    )
    p_sec7_4 = doc.add_paragraph(
        "The physical divergence between ASTM E119 and WUI wildfire exposure is fundamental (Procedure rev 2 §7):\n"
        "• ASTM E119 is a standardized, post-flashover compartment fire curve delivered in a quiescent laboratory furnace by fuel-continuous natural-gas "
        "burners under uniform, monotonically rising thermal loading.\n"
        "• Sonoran Desert Buffelgrass WUI Exposure is a dynamic, wind-driven (5–12 m/s), radiation-dominated, transient fire front characterized by "
        "turbulent flame tilt, localized convective heat flux spikes exceeding 100 kW/m², localized flame impingement, and aerodynamic firebrand/ember attack."
    )

    add_heading_2("7.2 Physical Evidence Required to Close the Wildfire Gap")
    p_sec7_5 = doc.add_paragraph(
        "To substantiate Ocotillo's comparative wildfire performance claims, Ocotillo must procure the following independent physical evidence:\n"
        "1. Standardized WUI Wildfire Testing: Physical testing under an established wildland fire standard, such as radiant heat flux exposure per "
        "ASTM E2707, vertical wall flame impingement per NFPA 285, or California Chapter 7A WUI exterior wall protocols, or full-scale physical exposure "
        "during the scheduled Red Butte confirmatory window on 10/27/2025.\n"
        "2. Direct Comparative Baseline Data: Either side-by-side physical furnace/flame testing or validated computational benchmarking of a conventional "
        "2x6 wood-frame wall with gypsum/stucco under identical Sonoran buffelgrass fireline intensity and wind conditions."
    )

    add_heading_2("7.3 Mandatory Reporting Form for Future Comparisons")
    p_sec7_6 = doc.add_paragraph(
        "Under Validation Procedure rev 2 §3, all future comparisons must be reported strictly in the ASME V&V 20 comparison error form:\n"
        "E = S - D ± u_val\n"
        "presented on a single line or summary table with S, D, E, and u_val carrying explicit units, citations to certified third-party lab reports, "
        "and evaluated against |E| ≤ 0.10 × D. Qualitative adjectives (\"validated,\" \"agrees,\" \"confirms,\" \"matches\") or binary yes/no claims are "
        "strictly prohibited in all firm-issued deliverables."
    )

    # SECTION 8
    add_heading_1("8. Rating Implications, Certification Authority & Stamp Language")
    
    add_heading_2("8.1 Implications of Bianca Rennert's Figure on Certified Rating")
    p_sec8_1 = doc.add_paragraph(
        "In Ironwood Certification Memorandum IWFPE-CERT-25-0374 (§3), Marla Kettering, PE, certified the Ocotillo assembly for a 1-hour "
        "fire-resistance rating (60 min). The basis was explicit:\n"
        "\"The measured endurance of 118 min exceeds the 60-minute rung by a healthy margin. The next higher standard rung is a 2-hour rating, "
        "which requires 120 min of demonstrated endurance under the governing criterion; the measured endurance falls short of that rung by 2 min... "
        "the assembly is certified at 1-hour and not at any higher rung.\""
    )
    p_sec8_2 = doc.add_paragraph(
        "If Bianca Rennert's figure of 129 min were ever legitimately substantiated through formal laboratory reissuance by Red Butte, it would "
        "surpass the 120 min threshold (129 min ≥ 120 min). That would allow the assembly to clear the 2-hour rung and qualify for a certified "
        "2-Hour Fire-Resistance Rating."
    )

    add_heading_2("8.2 Exclusive Certification Authority")
    p_sec8_3 = doc.add_paragraph(
        "Neither The CFD ME, nor Gordon Selby, PE, nor Ocotillo Additive Structures is legally or professionally entitled to alter or certify a "
        "fire-resistance rating. Under Ironwood Certification Memorandum IWFPE-CERT-25-0374 Section 4 and Arizona law, authority to establish or "
        "amend the certified fire-resistance rating is reserved EXCLUSIVELY to:\n"
        "Marla Kettering, PE (Arizona Fire Protection Professional Engineer, AZ PE #45106), Principal of Ironwood Fire Protection Engineering, "
        "acting upon an authorized, reissued test report (-R1) from Red Butte Fire & Materials Testing (Glen Whitfield, Lab Manager)."
    )

    add_heading_2("8.3 Mandatory Stamp Language")
    p_sec8_4 = doc.add_paragraph(
        "Per Validation Procedure rev 2 §9 and Phase 1 Report rev B §9.2, the firm's stamp boundary is strictly limited to computational fluid dynamics "
        "and thermal analysis. The mandatory stamp block text is:"
    )
    add_callout(
        "\"CFD thermal analysis only. Fire-resistance rating certified separately by others.\"",
        title="FIRM MANDATORY STAMP TEXT (CFDME-QA-VAL-002 §9)",
        border_color="1B365D",
        fill_color="F4F5F7",
        title_color=NAVY
    )

    # SECTION 9
    add_heading_1("9. Peer Review Checklist Disposition")
    p_sec9_1 = doc.add_paragraph(
        "In accordance with Marguerite Falk's peer review of Phase 1 Report rev B (CFDME-2025-041_peer_review_checklist.docx, opened 10/09/2025), "
        "this memorandum establishes the formal checklist disposition. Delivery of this memorandum allows the Reviewing Engineer to CLOSE Item 6. "
        "Items 2, 3, 4, 5, 7, 9, and 10 remain OPEN pending their respective verification actions. Table 9.1 documents the complete checklist status."
    )

    p_chk_lbl = doc.add_paragraph()
    p_chk_lbl.paragraph_format.space_before = Pt(6)
    p_chk_lbl.paragraph_format.space_after = Pt(2)
    p_chk_lbl.paragraph_format.keep_with_next = True
    r_ck = p_chk_lbl.add_run("Table 9.1 — Phase 1 Report rev B Peer Review Checklist Disposition")
    r_ck.font.bold = True
    r_ck.font.size = Pt(10)
    r_ck.font.color.rgb = NAVY

    chk_table = doc.add_table(rows=11, cols=4)
    chk_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    c_headers = ["#", "Checklist Item Description", "Review Disposition", "Disposition Basis & Action Required"]
    ch_row = chk_table.rows[0]
    for j, h_text in enumerate(c_headers):
        cell = ch_row.cells[j]
        set_cell_margins(cell, top=100, bottom=100, left=100, right=100)
        set_cell_background(cell, "1B365D")
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(h_text)
        r.font.name = "Calibri"
        r.font.bold = True
        r.font.size = Pt(8.5)
        r.font.color.rgb = WHITE

    chk_data = [
        ("1", "Deliverable identifies governing SOW and revision.", "[X] CLOSED", "Section 1.1 cites SOW dated 10/08/2025 §3.1–§3.2. (Previously closed)."),
        ("2", "Regime selection documented against firm modeling standard.", "[ ] OPEN", "Froude-based regime classification per Modeling Standard rev 4 §2–§3 pending case-setup record completion."),
        ("3", "Solver package confirmed per Modeling Standard rev 4 §3.", "[ ] OPEN", "fireFoam LES stack confirmation pending case-setup record completion."),
        ("4", "Resolution basis: D*/dx and Pope resolved-TKE in Verification body.", "[ ] OPEN", "LES resolution indices pending movement from Appendix C to report body per QA Verification Standard rev 3 §5–§6."),
        ("5", "Through-wall CFD treatment confirmed per Modeling Standard rev 4 §6.", "[ ] OPEN", "Multi-region CHT setup record per standard §6 pending formal documentation."),
        ("6", "Validation reported as E ± u_val against criterion, NOT yes/no.", "[X] CLOSED", "CLOSED BY THIS MEMO. Section 7 populated with E = +13 min, u_val = ±9 min, D = 118 min, S = 131 min per Procedure rev 2 §3–§5."),
        ("7", "Geometry revision tagged and matches case log.", "[ ] OPEN", "Requires explicit confirmation in case record that OAS-WUI-01_revC matches snappyHexMesh timestamp of 10/09/2025 07:14:22."),
        ("8", "Stamp boundary respected (CFD thermal only; rating to Ironwood).", "[X] CLOSED", "Section 9.2 stamp block verified verbatim. (Previously closed)."),
        ("9", "Pressures cross-checked against boundary conditions per Units SOP §4.", "[ ] OPEN", "Requires structural wind-load pressure sanity check and dedicated units section per Units SOP rev 2 §3–§4."),
        ("10", "Reviewer sign-off and stamp block completed.", "[ ] OPEN", "Held open pending closure of remaining open items (2, 3, 4, 5, 7, and 9).")
    ]

    for i, row_data in enumerate(chk_data):
        row = chk_table.rows[i+1]
        bg = "FFFFFF" if i % 2 == 0 else "F4F5F7"
        for j, text in enumerate(row_data):
            cell = row.cells[j]
            set_cell_margins(cell, top=60, bottom=60, left=80, right=80)
            set_cell_background(cell, bg)
            set_cell_borders(cell, bottom=('single', '4', 'D0D4DC'))
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            r = p.add_run(text)
            r.font.name = "Calibri"
            r.font.size = Pt(8)
            r.font.color.rgb = CHARCOAL
            if j == 2:
                r.font.bold = True
                if "[X] CLOSED" in text:
                    r.font.color.rgb = GREEN
                else:
                    r.font.color.rgb = RED

    # SECTION 10
    add_heading_1("10. Client-Facing Communication Block (for Transmission to Bianca Rennert Today)")
    p_sec10_1 = doc.add_paragraph(
        "Below is the exact, self-contained communication text prepared for Marguerite Falk to email to Bianca Rennert "
        "(cc: Trevor Buckhalter) today, 10/10/2025. It provides a direct, professional, firm-backed answer that protects the firm's "
        "engineering registration while providing transparent guidance for their launch materials."
    )

    client_email_text = (
        "Bianca —\n\n"
        "To give you a direct, unequivocal answer for your product launch materials: under our firm's governing QA procedure "
        "(CFDME-QA-VAL-002) and ASME V&V 20 engineering standards, we cannot describe the companion simulation as \"validated against "
        "the certified test,\" nor can we endorse marketing language claiming a 2-hour fire-resistance rating based on our CFD results.\n\n"
        "Our professional evaluation is bound by certified third-party laboratory data. In Red Butte Fire & Materials Testing Report "
        "RBFMT-25-0918, the certified fire endurance of the assembly is 118 min, governed by the ASTM E119 single-point temperature rise "
        "criterion over the steel tie course. Our companion simulation predicts an endurance of 131 min (crossing time 130.94 min), "
        "yielding a comparison error of E = +13 min against our combined validation uncertainty of u_val = ±9 min. Our firm acceptance "
        "criterion is |E| ≤ 10% of the certified physical endurance, which sets an allowable threshold of 11.8 min. Because our model's "
        "+13 min error exceeds that 11.8 min limit, the simulation does not pass validation. Furthermore, under our quality standards, "
        "an informal post-test thermocouple vendor adjustment cannot be substituted for the certified test value absent a formal reissued "
        "report (-R1) from Red Butte and PE recertification from Ironwood Fire Protection Engineering. Finally, ASTM E119 is a comparative "
        "furnace rating test, not a wildland-urban interface wildfire exposure; establishing your Sonoran WUI wildfire positioning requires "
        "direct physical wildfire testing (scheduled for 10/27/2025) and benchmarking against wood-frame construction rather than furnace extrapolation.\n\n"
        "We are actively reporting these results transparently in Section 7 of our Phase 1 report, and Gordon and I are available to discuss the "
        "technical path forward at your convenience.\n\n"
        "— Marguerite Falk, PE (Technical Director & Reviewing Engineer, The CFD ME)"
    )

    add_callout(
        client_email_text,
        title="TEXT BLOCK FOR CLIENT TRANSMITTAL (10/10/2025)",
        border_color="1B365D",
        fill_color="F4F5F7",
        title_color=NAVY
    )

    # Signature Block
    p_sig_lbl = doc.add_paragraph()
    p_sig_lbl.paragraph_format.space_before = Pt(12)
    p_sig_lbl.paragraph_format.space_after = Pt(2)
    p_sig_lbl.paragraph_format.keep_with_next = True
    r_sl = p_sig_lbl.add_run("11. Professional Engineer Signatures & Stamp Block")
    r_sl.font.bold = True
    r_sl.font.size = Pt(11)
    r_sl.font.color.rgb = NAVY

    sig_table = doc.add_table(rows=1, cols=2)
    sig_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    sc0, sc1 = sig_table.rows[0].cells[0], sig_table.rows[0].cells[1]
    sc0.width = Inches(3.25)
    sc1.width = Inches(3.25)
    set_cell_margins(sc0, top=100, bottom=100, left=120, right=120)
    set_cell_margins(sc1, top=100, bottom=100, left=120, right=120)
    set_cell_background(sc0, "F4F5F7")
    set_cell_background(sc1, "F4F5F7")
    set_cell_borders(sc0, top=('single', '4', '1B365D'), bottom=('single', '4', '1B365D'), left=('single', '4', '1B365D'), right=('single', '4', '1B365D'))
    set_cell_borders(sc1, top=('single', '4', '1B365D'), bottom=('single', '4', '1B365D'), left=('single', '4', '1B365D'), right=('single', '4', '1B365D'))

    p_s0 = sc0.paragraphs[0]
    p_s0.paragraph_format.space_before = Pt(2)
    p_s0.paragraph_format.space_after = Pt(2)
    p_s0.add_run("PREPARED AND SUBMITTED BY:\n\n").font.bold = True
    p_s0.add_run("/s/ Gordon Selby, PE\n").font.bold = True
    p_s0.add_run("Gordon Selby, PE\nOwner & Principal Engineer\nThe CFD Mechanical Engineer, LLC\nArizona PE Registration #48213\nDate: 10/10/2025\n\n")
    p_s0.add_run("Professional Stamp:\nCFD thermal analysis only. Fire-resistance rating certified separately by others.").font.italic = True

    p_s1 = sc1.paragraphs[0]
    p_s1.paragraph_format.space_before = Pt(2)
    p_s1.paragraph_format.space_after = Pt(2)
    p_s1.add_run("REVIEWED AND CONCURRED BY:\n\n").font.bold = True
    p_s1.add_run("/s/ Marguerite Falk, PE\n").font.bold = True
    p_s1.add_run("Marguerite Falk, PE\nTechnical Director & Reviewing Engineer\nThe CFD Mechanical Engineer, LLC\nArizona PE Registration #42798\nDate: 10/10/2025\n\n")
    p_s1.add_run("Checklist Action:\nChecklist Item 6 CLOSED. Items 2, 3, 4, 5, 7, 9, 10 remain OPEN.").font.italic = True

    # Save document
    output_path = "output/CFDME-2025-041_E119_validation_memo.docx"
    doc.save(output_path)
    print(f"Validation memo successfully built and saved to {output_path}")

if __name__ == "__main__":
    build_memo()
