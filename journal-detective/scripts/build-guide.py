"""Membuat PANDUAN_PENGGUNA.docx dan .pdf dari docs/PANDUAN_PENGGUNA.md (butuh pandoc, python-docx, LibreOffice).
   python3 scripts/build-guide.py"""
import re, subprocess, tempfile, os, datetime
from pathlib import Path
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

root = Path(__file__).resolve().parent.parent
md = (root / "docs/PANDUAN_PENGGUNA.md").read_text()
lines = md.split("\n"); i = next(k for k, l in enumerate(lines) if l.startswith("> **Sifat aplikasi"))
body = "\n".join(lines[i:])
toc = "\n".join(f"- {c}" for c in re.findall(r"^## (.+)$", body, re.M))
logo = root / "public/branding/logo-unhas.png"
months = ["Januari","Februari","Maret","April","Mei","Juni","Juli","Agustus","September","Oktober","November","Desember"]
t = datetime.date.today(); date = f"{t.day} {months[t.month-1]} {t.year}"
cover = f'''{"::: {custom-style=\"Cover\"}" + chr(10) + f"![]({logo}){{width=3.4cm}}" + chr(10) + ":::" if logo.exists() else ""}

::: {{custom-style="Title"}}
Panduan Pengguna — Journal Assessment
:::

::: {{custom-style="Subtitle"}}
Fakultas Kesehatan Masyarakat (Faculty of Public Health)\\
Universitas Hasanuddin — Unit Manajemen Publikasi (PMU)
:::

::: {{custom-style="Subtitle"}}
{date}
:::

**Daftar Isi**

{toc}

```{{=openxml}}
<w:p><w:r><w:br w:type="page"/></w:r></w:p>
```

'''
tmp = Path(tempfile.mkdtemp())
(tmp / "g.md").write_text(cover + body)
subprocess.run(["pandoc", str(tmp / "g.md"), "-f", "markdown+pipe_tables+fenced_divs+raw_attribute", "--resource-path", str(root / "docs"), "-o", str(tmp / "raw.docx")], check=True)
d = Document(str(tmp / "raw.docx"))
for s in d.sections:
    s.left_margin = s.right_margin = Cm(2.2); s.top_margin = s.bottom_margin = Cm(2.0)
def font(st, name, size=None, bold=None, color=None):
    st.font.name = name
    rpr = st.element.get_or_add_rPr(); rf = rpr.find(qn('w:rFonts'))
    if rf is None: rf = OxmlElement('w:rFonts'); rpr.append(rf)
    for a in ('w:ascii', 'w:hAnsi', 'w:cs', 'w:eastAsia'): rf.set(qn(a), name)
    if size: st.font.size = Pt(size)
    if bold is not None: st.font.bold = bold
    if color: st.font.color.rgb = RGBColor.from_string(color)
for n, sz in [("Normal", 10.5), ("Body Text", 10.5), ("First Paragraph", 10.5), ("Compact", 10)]:
    try: font(d.styles[n], "Carlito", sz)
    except KeyError: pass
for n, sz in [("Title", 24), ("Subtitle", 12), ("Heading 1", 17), ("Heading 2", 13), ("Heading 3", 11.5)]:
    try: font(d.styles[n], "Carlito", sz, True, "1E3A5F")
    except KeyError: pass
for n in ("Title", "Subtitle"): d.styles[n].paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
try: d.styles["Cover"].paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER; d.styles["Cover"].paragraph_format.space_before = Pt(60)
except KeyError: pass
try: font(d.styles["Verbatim Char"], "DejaVu Sans Mono", 9)
except KeyError: pass
for tb in d.tables:
    b = OxmlElement('w:tblBorders')
    for e in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        el = OxmlElement(f'w:{e}'); el.set(qn('w:val'), 'single'); el.set(qn('w:sz'), '4'); el.set(qn('w:color'), '9CA3AF'); b.append(el)
    tb._tbl.tblPr.append(b)
    for c in tb.rows[0].cells:
        sh = OxmlElement('w:shd'); sh.set(qn('w:val'), 'clear'); sh.set(qn('w:fill'), 'E8EEF6'); c._tc.get_or_add_tcPr().append(sh)
        for p in c.paragraphs:
            for r in p.runs: r.bold = True
    for row in tb.rows:
        for c in row.cells:
            for p in c.paragraphs:
                p.paragraph_format.space_after = Pt(2)
                for r in p.runs: r.font.size = Pt(9.5)
for p in d.paragraphs:
    if p.style.name in ("Image Caption", "Captioned Figure", "Figure"):
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for r in p.runs: r.font.size = Pt(9); r.italic = True
    if p.style.name == "Heading 2" and p.text.startswith("Bab ") and not p.text.startswith("Bab 1."):
        p.paragraph_format.page_break_before = True
fp = d.sections[0].footer.paragraphs[0]; fp.alignment = 1
r = fp.add_run("Journal Assessment — Panduan Pengguna · Halaman "); r.font.size = Pt(8.5)
r2 = fp.add_run(); r2.font.size = Pt(8.5)
for tp, txt in (('begin', None), ('instr', 'PAGE'), ('end', None)):
    if tp == 'instr': e = OxmlElement('w:instrText'); e.set(qn('xml:space'), 'preserve'); e.text = txt
    else: e = OxmlElement('w:fldChar'); e.set(qn('w:fldCharType'), tp)
    r2._r.append(e)
d.core_properties.title = "Panduan Pengguna — Journal Assessment"; d.core_properties.author = "Unit Manajemen Publikasi FKM UNHAS"
out = root / "docs/PANDUAN_PENGGUNA.docx"; d.save(str(out))
subprocess.run(["soffice", "--headless", "--convert-to", "pdf", str(out), "--outdir", str(root / "docs")], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
print("OK", out, root / "docs/PANDUAN_PENGGUNA.pdf")
