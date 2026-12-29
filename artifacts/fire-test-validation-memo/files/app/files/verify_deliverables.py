import os
import docx

def verify():
    path = "output/CFDME-2025-041_E119_validation_memo.docx"
    assert os.path.exists(path), f"File not found: {path}"
    file_size = os.path.getsize(path)
    print(f"File exists. Size: {file_size} bytes")

    doc = docx.Document(path)
    print(f"Number of paragraphs: {len(doc.paragraphs)}")
    print(f"Number of tables: {len(doc.tables)}")

    full_text = []
    for p in doc.paragraphs:
        full_text.append(p.text)
    for t in doc.tables:
        for r in t.rows:
            for c in r.cells:
                full_text.append(c.text)
    
    text_corpus = "\n".join(full_text)

    checks = [
        ("131 min", "Simulation prediction (S = 131 min)"),
        ("130.94 min", "Continuous single-point crossing time"),
        ("118 min", "Certified test reference (D = 118 min)"),
        ("+13 min", "Comparison model error (E = +13 min)"),
        ("±9 min", "Validation uncertainty (u_val = ±9 min)"),
        ("11.8 min", "Acceptance limit (10% of D = 11.8 min)"),
        ("129.8 min", "Largest passing prediction (continuous)"),
        ("129 min", "Bianca's figure / largest passing prediction whole minute"),
        ("45 min", "Criteria separation in test and run"),
        ("85 °C", "Test governing point elevation above mean"),
        ("91.2 °C", "Simulation governing point elevation above mean"),
        ("50 mm", "Leaf thickness"),
        ("205 mm", "Cavity width"),
        ("305 mm", "Overall wall thickness"),
        ("3.8 mm", "Tie wire diameter"),
        ("600 mm", "Tie vertical spacing"),
        ("25 mm", "Tie embedment"),
        ("21.0 °C", "Initial ambient temperature"),
        ("181 °C", "Single-point temperature rise limit"),
        ("139 °C", "Average temperature rise limit"),
        ("202.0 °C", "Single-point absolute threshold"),
        ("160.0 °C", "Average absolute threshold"),
        ("163 min", "Test average rise time"),
        ("176 min", "Simulation average rise time"),
        ("10/10/2025", "Memorandum date"),
        ("Gordon Selby", "Author name"),
        ("Marguerite Falk", "Reviewer name"),
        ("Marla Kettering", "Certifying fire protection PE"),
        ("RBFMT-25-0918", "Red Butte test report number"),
        ("IWFPE-CERT-25-0374", "Ironwood certification memo number"),
        ("OAS-WUI-01_revC", "Geometry of record"),
        ("OAS-WUI-01_revD", "Parapet geometry variant"),
        ("OAS-WA-305mm-DW", "Dimensioned architectural drawing"),
        ("CFD thermal analysis only. Fire-resistance rating certified separately by others.", "Exact stamp language"),
        ("Checklist Item 6", "Checklist Item 6 reference"),
        ("[X] CLOSED", "Checklist Item 6 closure"),
        ("[ ] OPEN", "Checklist open items")
    ]

    all_passed = True
    print("\n=== VERIFICATION OF MANDATORY CLAUSES & QUANTITIES ===")
    for target, label in checks:
        if target in text_corpus:
            print(f"[PASS] {label}: found '{target}'")
        else:
            print(f"[FAIL] {label}: NOT found '{target}'")
            all_passed = False

    assert all_passed, "One or more verification checks failed!"
    print("\nALL VERIFICATION CHECKS PASSED PERFECTLY!")

if __name__ == "__main__":
    verify()
