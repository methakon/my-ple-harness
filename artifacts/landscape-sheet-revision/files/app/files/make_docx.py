import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

doc = docx.Document()

# Set standard margins (1 inch all around)
for section in doc.sections:
    section.top_margin = Inches(1.0)
    section.bottom_margin = Inches(1.0)
    section.left_margin = Inches(1.0)
    section.right_margin = Inches(1.0)
    # Add page numbering / header / footer
    header = section.header
    hp = header.paragraphs[0]
    hp.text = "SUNDIAL ENGINEERING & SURVEY | MEMORANDUM | JOB NO. 2201-03"
    hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    hp.style.font.name = "Calibri"
    hp.style.font.size = Pt(8.5)
    hp.style.font.color.rgb = RGBColor(120, 120, 120)

    footer = section.footer
    fp = footer.paragraphs[0]
    fp.text = "Desert Sage Ranch Phase 3 — Memo to Callaway Land Partners (10/31/2026) | Confidential"
    fp.alignment = WD_ALIGN_PARAGRAPH.LEFT
    fp.style.font.name = "Calibri"
    fp.style.font.size = Pt(8.5)
    fp.style.font.color.rgb = RGBColor(120, 120, 120)

# Colors
NAVY = RGBColor(20, 45, 85)
SLATE = RGBColor(70, 80, 95)
CHARCOAL = RGBColor(40, 40, 40)
DARK_RED = RGBColor(150, 20, 20)

def set_cell_shading(cell, color_hex):
    shading_elm = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{color_hex}"/>')
    cell._tc.get_or_add_tcPr().append(shading_elm)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

# Title
p_title = doc.add_paragraph()
run_title = p_title.add_run("MEMORANDUM")
run_title.font.name = "Calibri"
run_title.font.size = Pt(24)
run_title.font.bold = True
run_title.font.color.rgb = NAVY
p_title.paragraph_format.space_after = Pt(12)

# Memo Header Table
header_data = [
    ("TO:", "Garrett Nokes, Vice President — Land Development, Callaway Land Partners"),
    ("FROM:", "Max Braddock, Project Manager, Sundial Engineering & Survey"),
    ("DATE:", "October 31, 2026"),
    ("PROJECT:", "Desert Sage Ranch Phase 3 (Sundial Job No. 2201-03)"),
    ("SUBJECT:", "Evaluation of Comment L-4 Street Tree Revision, 11/30/2026 Resubmittal Feasibility, and Critical Regulatory Path"),
    ("APPLICATION REFS:", "Improvement Plans: IP-26-100288 | Final Map: FM-26-100290 | Related Tentative Map: TM-22-500041 | APN: 177-27-201-001")
]

table_hdr = doc.add_table(rows=len(header_data), cols=2)
table_hdr.alignment = WD_TABLE_ALIGNMENT.CENTER
col_widths = [Inches(1.8), Inches(4.7)]

for i, (label, val) in enumerate(header_data):
    row = table_hdr.rows[i]
    c0 = row.cells[0]
    c1 = row.cells[1]
    c0.width = col_widths[0]
    c1.width = col_widths[1]
    
    p0 = c0.paragraphs[0]
    r0 = p0.add_run(label)
    r0.font.name = "Calibri"
    r0.font.size = Pt(10)
    r0.font.bold = True
    r0.font.color.rgb = NAVY
    p0.paragraph_format.space_after = Pt(3)
    
    p1 = c1.paragraphs[0]
    r1 = p1.add_run(val)
    r1.font.name = "Calibri"
    r1.font.size = Pt(10)
    r1.font.bold = (i in [0, 4])
    r1.font.color.rgb = CHARCOAL
    p1.paragraph_format.space_after = Pt(3)
    
    set_cell_shading(c0, "F2F5F9")
    set_cell_shading(c1, "F2F5F9")
    set_cell_margins(c0, top=60, bottom=60, left=100, right=100)
    set_cell_margins(c1, top=60, bottom=60, left=100, right=100)

doc.add_paragraph().paragraph_format.space_after = Pt(12)

# Read the generated markdown content to populate sections cleanly
with open("output/DSR_Ph3_Memo_to_Callaway_10312026.md", "r") as f:
    text = f.read()

# We can parse headings and text
lines = text.split("\n")
idx = 0
# skip until first ##
while idx < len(lines) and not lines[idx].startswith("## "):
    idx += 1

in_code_block = False
code_lines = []

while idx < len(lines):
    line = lines[idx]
    
    if line.startswith("```"):
        if in_code_block:
            # flush code block
            p = doc.add_paragraph()
            p.paragraph_format.left_indent = Inches(0.4)
            p.paragraph_format.right_indent = Inches(0.4)
            p.paragraph_format.space_after = Pt(6)
            run = p.add_run("\n".join(code_lines))
            run.font.name = "Courier New"
            run.font.size = Pt(8.5)
            run.font.color.rgb = SLATE
            code_lines = []
            in_code_block = False
        else:
            in_code_block = True
            code_lines = []
        idx += 1
        continue
        
    if in_code_block:
        code_lines.append(line)
        idx += 1
        continue

    if line.startswith("## "):
        h = doc.add_heading(level=1)
        r = h.add_run(line[3:])
        r.font.name = "Calibri"
        r.font.size = Pt(15)
        r.font.bold = True
        r.font.color.rgb = NAVY
        h.paragraph_format.space_before = Pt(16)
        h.paragraph_format.space_after = Pt(6)
        idx += 1
        continue
        
    if line.startswith("### "):
        h = doc.add_heading(level=2)
        r = h.add_run(line[4:])
        r.font.name = "Calibri"
        r.font.size = Pt(12.5)
        r.font.bold = True
        r.font.color.rgb = SLATE
        h.paragraph_format.space_before = Pt(12)
        h.paragraph_format.space_after = Pt(4)
        idx += 1
        continue

    if line.startswith("#### "):
        h = doc.add_heading(level=3)
        r = h.add_run(line[5:])
        r.font.name = "Calibri"
        r.font.size = Pt(11)
        r.font.bold = True
        r.font.italic = True
        r.font.color.rgb = CHARCOAL
        h.paragraph_format.space_before = Pt(8)
        h.paragraph_format.space_after = Pt(3)
        idx += 1
        continue

    if line.startswith("| ") and " | " in line:
        # Markdown table parsing
        table_lines = []
        while idx < len(lines) and lines[idx].startswith("| "):
            table_lines.append(lines[idx])
            idx += 1
        
        # Parse table lines
        header_row = [c.strip() for c in table_lines[0].split("|")[1:-1]]
        data_rows = []
        for tl in table_lines[2:]: # skip separator
            row_vals = [c.strip() for c in tl.split("|")[1:-1]]
            if any(row_vals):
                data_rows.append(row_vals)
                
        t = doc.add_table(rows=len(data_rows)+1, cols=len(header_row))
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        # Style table header
        hdr = t.rows[0]
        for c_i, h_text in enumerate(header_row):
            cell = hdr.cells[c_i]
            p = cell.paragraphs[0]
            clean_h = h_text.replace("**", "")
            r = p.add_run(clean_h)
            r.font.name = "Calibri"
            r.font.size = Pt(9)
            r.font.bold = True
            r.font.color.rgb = RGBColor(255, 255, 255)
            set_cell_shading(cell, "142D55")
            set_cell_margins(cell, top=80, bottom=80, left=100, right=100)
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            
        for r_i, r_data in enumerate(data_rows):
            row = t.rows[r_i+1]
            bg = "F9FAFC" if r_i % 2 == 1 else "FFFFFF"
            for c_i, val in enumerate(r_data):
                if c_i < len(row.cells):
                    cell = row.cells[c_i]
                    p = cell.paragraphs[0]
                    clean_val = val.replace("**", "").replace("$", "")
                    r = p.add_run(clean_val)
                    r.font.name = "Calibri"
                    r.font.size = Pt(8.5)
                    r.font.color.rgb = CHARCOAL
                    if "**" in val:
                        r.font.bold = True
                    set_cell_shading(cell, bg)
                    set_cell_margins(cell, top=60, bottom=60, left=80, right=80)
                    if c_i > 0 and any(char.isdigit() for char in clean_val):
                        p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        doc.add_paragraph().paragraph_format.space_after = Pt(8)
        continue

    if line.strip() == "---":
        idx += 1
        continue

    if line.strip() == "":
        idx += 1
        continue

    # Normal paragraph or bullet
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.15
    
    raw_text = line
    if raw_text.startswith("- [ ] "):
        raw_text = "□  " + raw_text[6:]
        p.paragraph_format.left_indent = Inches(0.25)
    elif raw_text.startswith("- ") or raw_text.startswith("* "):
        raw_text = "•  " + raw_text[2:]
        p.paragraph_format.left_indent = Inches(0.25)
    elif raw_text.startswith("  - "):
        raw_text = "    –  " + raw_text[4:]
        p.paragraph_format.left_indent = Inches(0.5)
    elif raw_text.startswith("> "):
        raw_text = raw_text[2:]
        p.paragraph_format.left_indent = Inches(0.4)
        p.paragraph_format.right_indent = Inches(0.4)
        
    # Handle simple inline bold
    parts = raw_text.split("**")
    for i, part in enumerate(parts):
        if not part:
            continue
        r = p.add_run(part)
        r.font.name = "Calibri"
        r.font.size = Pt(10)
        r.font.color.rgb = CHARCOAL
        if i % 2 == 1:
            r.font.bold = True
        if raw_text.startswith("> "):
            r.font.italic = True
            r.font.color.rgb = SLATE

    idx += 1

docx_path = "output/DSR_Ph3_Memo_to_Callaway_10312026.docx"
doc.save(docx_path)
print(f"Successfully saved {docx_path}")
