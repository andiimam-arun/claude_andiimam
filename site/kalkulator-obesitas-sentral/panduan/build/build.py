"""Build the print-ready PDF of the guidebook from the Markdown source."""
import re, subprocess, pathlib, qrcode, qrcode.image.svg
from bs4 import BeautifulSoup
from weasyprint import HTML

ROOT = pathlib.Path('/home/claude/results/panduan')
TAPE = open('/home/claude/results/panduan/build/tape.svg').read()
MD = ROOT / 'Buku_Panduan_Kalkulator_Obesitas_Sentral.md'
OUT = ROOT / 'Buku_Panduan_Kalkulator_Obesitas_Sentral.pdf'
URL = 'https://andiimam-arun.github.io/claude_andiimam/site/kalkulator-obesitas-sentral/'
LOGO_U = '/home/claude/results/kalkulator/logo-unhas.png'
LOGO_I = '/home/claude/results/kalkulator/logo-igrowright.png'

frag = subprocess.run(['pandoc', str(MD), '-f', 'markdown', '-t', 'html5'],
                      capture_output=True, text=True, check=True).stdout
soup = BeautifulSoup(frag, 'html.parser')

# QR code (SVG, crisp in print)
qr = qrcode.QRCode(border=0, box_size=10)
qr.add_data(URL)
qr.make(fit=True)
qr_svg = qr.make_image(image_factory=qrcode.image.svg.SvgPathImage).to_string(encoding='unicode')
qr_svg = re.sub(r'<\?xml[^>]*>', '', qr_svg)

# ids for figures and tables, and collect lists
figs, tabs = [], []
for i, fc in enumerate(soup.find_all('figcaption')):
    fid = f'fig{i}'
    fc.parent['id'] = fid
    figs.append((fid, fc.get_text(' ', strip=True)))
for i, cap in enumerate(soup.find_all('caption')):
    tid = f'tab{i}'
    cap.parent['id'] = tid
    tabs.append((tid, cap.get_text(' ', strip=True)))

h1s = soup.find_all('h1')
# mark front matter (everything before chapter 1)
front = True
for h in h1s:
    if h.get_text().startswith('1. '):
        h['class'] = h.get('class', []) + ['first-chapter']
        front = False
    if front:
        h['class'] = h.get('class', []) + ['fm']
    if 'lampiran' in h.get('class', []) and 'first-lampiran' not in str(soup):
        pass

# wrap content between h1s into sections carrying the h1 classes
body = BeautifulSoup('', 'html.parser')
sections, cur = [], None
for node in list(soup.contents):
    if getattr(node, 'name', None) == 'h1':
        cur = soup.new_tag('section')
        cur['class'] = node.get('class', [])
        sections.append(cur)
    if cur is None:
        continue
    cur.append(node.extract() if hasattr(node, 'extract') else node)

# table of contents
toc_items = []
for h in soup.find_all(['h1', 'h2']) if False else []:
    pass
all_heads = []
for s in sections:
    for h in s.find_all(['h1', 'h2']):
        cls = h.get('class', [])
        if 'toc' in cls:
            continue
        if h.name == 'h2' and 'lampiran' in s.get('class', []):
            continue
        all_heads.append((h.name, h.get('id'), h.get_text(' ', strip=True), 'fm' in s.get('class', [])))

def toc_list(entries, cls):
    li = []
    for lvl, hid, txt, fm in entries:
        num = 'lower-roman' if fm else 'decimal'
        li.append(f'<li class="{lvl} {"fmref" if fm else ""}"><a href="#{hid}">{txt}</a></li>')
    return f'<ul class="{cls}">' + ''.join(li) + '</ul>'

toc_html = toc_list([e for e in all_heads if e[2] not in ('Informasi Buku', 'Daftar Isi')], 'toc-list')
lot = '<ul class="toc-list lo">' + ''.join(f'<li class="h2"><a href="#{i}">{t}</a></li>' for i, t in tabs) + '</ul>'
lof = '<ul class="toc-list lo">' + ''.join(f'<li class="h2"><a href="#{i}">{t}</a></li>' for i, t in figs) + '</ul>'

for s in sections:
    if 'toc' in s.get('class', []):
        s.append(BeautifulSoup(toc_html, 'html.parser'))
        extra = BeautifulSoup(
            '<section class="fm unnumbered"><h1 class="fm" id="daftar-tabel">Daftar Tabel</h1>' + lot + '</section>'
            '<section class="fm unnumbered"><h1 class="fm" id="daftar-gambar">Daftar Gambar</h1>' + lof + '</section>',
            'html.parser')
        idx = sections.index(s)
        new = list(extra.find_all('section', recursive=False))
        sections[idx + 1:idx + 1] = new
        break

for s in sections:
    for tb in s.find_all('table'):
        if len(tb.find_all('tr')) <= 14:
            tb['class'] = tb.get('class', []) + ['keep']

# callouts: blockquotes
for bq in [b for s in sections for b in s.find_all('blockquote')]:
    bq['class'] = ['callout']

# "Sekilas" box gets QR
for s in sections:
    if 'sekilas' in s.get('class', []):
        s.append(BeautifulSoup(f'<div class="qrbox"><div class="qr">{qr_svg}</div><p>Pindai untuk membuka kalkulator</p></div>', 'html.parser'))

cover = f'''
<section class="cover">
  <div class="cv-top">
    <div class="cv-logos"><span><img src="{LOGO_U}"></span><span><img src="{LOGO_I}"></span></div>
    <div class="cv-org">Universitas Hasanuddin<br>Obesity and Child Nutrition Research Group (OCN-RG)<br>Program I GROW RIGHT</div>
  </div>
  <div class="cv-mid">
    <div class="cv-kicker">Buku Panduan</div>
    <h1 class="cv-title">Kalkulator Risiko Obesitas Sentral Remaja</h1>
    <div class="cv-sub">Alat skrining awal berbasis perilaku dan keluarga untuk siswa SMP</div>
  </div>
  <div class="tape">{TAPE}</div>
  <div class="cv-bottom">
    <div class="cv-auth">Andi Imam Arundhana Thahir · Rahayu Indriasari · Laksmi Trisasmita · Mu Li · Muflih · Ilmi</div>
    <div class="cv-ed">Edisi pertama · Makassar, 2026</div>
  </div>
</section>
<section class="blank"></section>
<section class="titlepage">
  <div class="tp-kicker">Buku Panduan</div>
  <h1 class="tp-title">Kalkulator Risiko Obesitas Sentral Remaja</h1>
  <div class="tp-sub">Alat skrining awal berbasis perilaku dan keluarga untuk siswa SMP</div>
  <div class="tp-auth">Andi Imam Arundhana Thahir<br>Rahayu Indriasari<br>Laksmi Trisasmita<br>Mu Li<br>Muflih<br>Ilmi</div>
  <div class="tp-pub"><div class="cv-logos small"><span><img src="{LOGO_U}"></span><span><img src="{LOGO_I}"></span></div>
  OCN-RG · Fakultas Kesehatan Masyarakat<br>Universitas Hasanuddin<br>Makassar, 2026</div>
</section>'''

back = f'''
<section class="back">
  <div class="tape">{TAPE}</div>
  <h2>Kalkulator Risiko Obesitas Sentral Remaja</h2>
  <p>Lingkar pinggang yang lebih dari setengah tinggi badan adalah tanda awal risiko gangguan metabolik pada remaja. Kalkulator ini membantu guru UKS, guru BK, dan tenaga kesehatan memperkirakan risiko obesitas sentral siswa SMP dari kebiasaan jajan, minuman manis, aktivitas fisik, pola tidur, penggunaan layar, dan kondisi keluarga, tanpa alat ukur.</p>
  <p>Buku ini menjelaskan dasar ilmiah kalkulator, cara mengisi setiap pertanyaan, cara membaca hasil, prosedur pengukuran lingkar pinggang dan tinggi badan, tindak lanjut, serta batasan dan etika penggunaannya. Dilengkapi contoh kasus, lembar bantu pengisian, dan pesan konseling singkat.</p>
  <div class="back-qr"><div class="qr">{qr_svg}</div><div>Buka kalkulator:<br><b>{URL}</b><br>Kalkulator tidak menyimpan data apa pun.</div></div>
  <div class="back-foot"><div class="cv-logos"><span><img src="{LOGO_U}"></span><span><img src="{LOGO_I}"></span></div>
  <div>Obesity and Child Nutrition Research Group (OCN-RG)<br>Fakultas Kesehatan Masyarakat, Universitas Hasanuddin<br>https://trg.unhas.ac.id/ocnrg/</div></div>
</section>'''

CSS = r'''
@page { size: 176mm 250mm; margin: 20mm 17mm 22mm 21mm;
  @bottom-center { content: counter(page); font: 500 8.5pt Inter; color: #4a5672; } }
@page :left { margin-left: 17mm; margin-right: 21mm;
  @top-left { content: "Buku Panduan Kalkulator Risiko Obesitas Sentral Remaja"; font: 400 7.5pt Inter; color: #6b7590; vertical-align: bottom; padding-bottom: 4mm; } }
@page :right {
  @top-right { content: string(chap); font: 400 7.5pt Inter; color: #6b7590; vertical-align: bottom; padding-bottom: 4mm; } }
@page front { @bottom-center { content: counter(page, lower-roman); } }
@page front:left { @top-left { content: none; } }
@page front:right { @top-right { content: none; } }
@page cover { margin: 0; @bottom-center { content: none; } @top-left { content: none; } @top-right { content: none; } }
@page plain { @bottom-center { content: none; } @top-left { content: none; } @top-right { content: none; } }

html { font-family: Lora, serif; font-size: 10pt; line-height: 1.55; color: #16203a; }
body { margin: 0; }
section { break-before: page; }
section.cover { page: cover; }
section.blank { page: plain; }
section.titlepage { page: plain; break-before: right; }
section.fm { page: front; }

section.back { page: cover; }

h1, h2, h3, .cv-title, .tp-title { font-family: Inter, sans-serif; color: #102a5c; }
h1 { font-size: 21pt; font-weight: 800; line-height: 1.15; margin: 8mm 0 7mm; padding-bottom: 3mm;
     border-bottom: 2.2pt solid #f4c20d; string-set: chap content(); letter-spacing: -0.01em; }
h2 { font-size: 12.5pt; font-weight: 700; margin: 6mm 0 2mm; break-after: avoid; }
h3 { font-size: 10.5pt; font-weight: 700; margin: 4mm 0 1.5mm; break-after: avoid; }
p { margin: 0 0 2.6mm; text-align: justify; hyphens: auto; orphans: 3; widows: 3; }
ul, ol { margin: 0 0 3mm; padding-left: 6mm; }
li { margin-bottom: 1.2mm; }
a { color: inherit; text-decoration: none; }
code { font-family: 'DejaVu Sans Mono', monospace; font-size: 8.5pt; background: #eef2f8; padding: 0 1mm; border-radius: 1mm; }
strong { color: #0f1a33; }

table { width: 100%; border-collapse: collapse; margin: 2mm 0 5mm; font-family: Inter, sans-serif; font-size: 8.2pt; line-height: 1.35; break-inside: auto; }
caption { caption-side: top; text-align: left; font-weight: 700; font-size: 8.6pt; color: #102a5c; padding-bottom: 1.8mm; }
thead th { background: #1f4e9e; color: #fff; font-weight: 600; text-align: left; padding: 1.6mm 2mm; }
td { padding: 1.4mm 2mm; border-bottom: 0.5pt solid #d5dbe6; vertical-align: top; }
tbody tr:nth-child(even) td { background: #f4f6fa; }
tr { break-inside: avoid; }

figure { margin: 3mm 0 5mm; text-align: center; break-inside: avoid; }
figure img { max-width: 100%; border: 0.5pt solid #d5dbe6; border-radius: 1.5mm; }
figcaption { font-family: Inter, sans-serif; font-size: 8.4pt; color: #3b465f; margin-top: 2mm; font-style: italic; }
img[src*="alur_skrining"] { border: none; }

.callout { margin: 3mm 0 4mm; padding: 2.5mm 4mm; background: #fff8d6; border-left: 2.5pt solid #f4c20d; border-radius: 0 1.5mm 1.5mm 0; }
.callout p { margin: 0; text-align: left; }

/* front matter */
section.copyright h1 { display: none; }
section.copyright { font-family: Inter, sans-serif; font-size: 8pt; line-height: 1.45; padding-top: 55mm; }
section.copyright p { text-align: left; margin-bottom: 3mm; }
section.sekilas { }
section.sekilas p, section.sekilas li { font-size: 9.8pt; }
.qrbox { margin-top: 5mm; display: flex; align-items: center; gap: 5mm; font-family: Inter; font-size: 8.5pt; color: #3b465f; }
.qr svg, .qr { width: 26mm; height: 26mm; }
.qrbox p { margin: 0; }

ul.toc-list { list-style: none; padding: 0; margin: 0; font-family: Inter, sans-serif; }
ul.toc-list li { margin: 0; }
ul.toc-list li.h1 { font-weight: 700; font-size: 9.6pt; margin-top: 2.4mm; }
ul.toc-list li.h2 { font-size: 8.8pt; padding-left: 6mm; margin-top: 0.8mm; }
ul.toc-list.lo li.h2 { padding-left: 0; }
ul.toc-list a::after { content: leader('. ') target-counter(attr(href), page, lower-roman); }
ul.toc-list a.lit::after { content: leader('. ') attr(data-p); }

section.lembar table { font-size: 8pt; margin-top: 1mm; }
section.lembar td { padding: 1.25mm 2mm; }
section.lembar h1 { margin-top: 0; margin-bottom: 4mm; }
section.lembar p { margin-bottom: 1.5mm; }
table.keep { break-inside: avoid; }
h2[id="f.4-riwayat-versi"], h2[id="kasus-2-risiko-tinggi"] { break-before: page; margin-top: 0; }
section.lembar { font-size: 9pt; }
section.lembar table { font-size: 7.8pt; }
section.lembar td { padding: 0.95mm 2mm; }
section.lembar thead th { padding: 1.2mm 2mm; }

/* cover */
section.cover { height: 250mm; background: #1f4e9e; color: #fff; position: relative; font-family: Inter, sans-serif; padding: 0; }
.cv-top { position: absolute; top: 18mm; left: 18mm; right: 18mm; display: flex; align-items: center; gap: 4mm; }
.cv-logos { display: flex; gap: 2.5mm; }
.cv-logos span { background: #fff; border-radius: 2.5mm; padding: 1.8mm; display: inline-block; }
.cv-logos img { width: 15mm; height: 15mm; object-fit: contain; display: block; }
.cv-logos.small img { width: 11mm; height: 11mm; }
.cv-org { font-size: 8.5pt; line-height: 1.4; color: #dbe5fb; }
.cv-mid { position: absolute; top: 72mm; left: 18mm; right: 18mm; }
.cv-kicker { font-size: 11pt; font-weight: 700; color: #f4c20d; letter-spacing: 0.08em; text-transform: uppercase; margin-bottom: 4mm; }
h1.cv-title { color: #fff; font-size: 33pt; font-weight: 800; line-height: 1.05; margin: 0 0 6mm; border: none; padding: 0; string-set: none; letter-spacing: -0.02em; }
.cv-sub { font-size: 12.5pt; color: #dbe5fb; line-height: 1.35; }
.tape { height: 16mm; overflow: hidden; } .tape svg { width: 100%; height: 100%; display: block; }
section.cover .tape { position: absolute; left: 0; right: 0; top: 168mm; }
.cv-bottom { position: absolute; left: 18mm; right: 18mm; bottom: 18mm; }
.cv-auth { font-size: 9pt; color: #fff; line-height: 1.5; margin-bottom: 3mm; }
.cv-ed { font-size: 8.5pt; color: #dbe5fb; }

/* title page */
section.titlepage { font-family: Inter, sans-serif; text-align: center; padding-top: 22mm; }
.tp-kicker { font-size: 10pt; font-weight: 700; letter-spacing: .08em; text-transform: uppercase; color: #b38f00; }
h1.tp-title { font-size: 24pt; border: none; margin: 4mm 0 4mm; padding: 0; string-set: none; }
.tp-sub { font-size: 11pt; color: #3b465f; }
.tp-auth { margin-top: 22mm; font-size: 10.5pt; line-height: 1.7; }
.tp-pub { margin-top: 30mm; font-size: 9pt; color: #3b465f; line-height: 1.5; }
.tp-pub .cv-logos { justify-content: center; margin-bottom: 3mm; }
.tp-pub .cv-logos span { border: 0.5pt solid #d5dbe6; }

/* back cover */
section.back { height: 250mm; background: #102a5c; color: #fff; font-family: Inter, sans-serif; position: relative; padding: 0; }
section.back .tape { position: absolute; top: 0; left: 0; right: 0; height: 14mm; }
section.back h2 { color: #f4c20d; position: absolute; top: 28mm; left: 20mm; right: 20mm; font-size: 16pt; margin: 0; }
section.back p { position: relative; color: #e6ecf8; font-size: 9.6pt; line-height: 1.55; text-align: left; }
section.back .bp { position: absolute; top: 44mm; left: 20mm; right: 20mm; }
.back-qr { position: absolute; top: 150mm; left: 20mm; right: 20mm; display: flex; gap: 6mm; align-items: center; font-size: 8.5pt; color: #dbe5fb; line-height: 1.5; }
.back-qr .qr { background: #fff; padding: 2.5mm; width: 30mm; height: 30mm; }
.back-qr .qr svg { width: 30mm; height: 30mm; }
.back-qr b { color: #fff; font-weight: 600; word-break: break-all; }
.back-foot { position: absolute; bottom: 18mm; left: 20mm; right: 20mm; display: flex; gap: 4mm; align-items: center; font-size: 8pt; color: #dbe5fb; line-height: 1.45; }
'''

# wrap back-cover paragraphs into positioned block
back = back.replace('<h2>Kalkulator Risiko Obesitas Sentral Remaja</h2>\n  <p>', '<h2>Kalkulator Risiko Obesitas Sentral Remaja</h2>\n  <div class="bp"><p>', 1)
back = back.replace('</p>\n  <div class="back-qr">', '</p></div>\n  <div class="back-qr">', 1)


def page_html(inner):
    return ('<!DOCTYPE html><html lang="id"><head><meta charset="utf-8"><title>Buku Panduan Kalkulator Risiko Obesitas Sentral Remaja</title>'
            f'<style>{CSS}</style></head><body>' + inner + '</body></html>')

fm_secs = [s for s in sections if 'fm' in s.get('class', [])]
body_secs = [s for s in sections if 'fm' not in s.get('class', [])]

# 1) render body to learn page numbers of anchors
body_doc = HTML(string=page_html(''.join(str(s) for s in body_secs)), base_url=str(ROOT)).render()
pos = {}
for i, pg in enumerate(body_doc.pages, 1):
    for a in pg.anchors:
        pos.setdefault(a, i)

# 2) fill TOC/lists with literal numbers for body targets
fm_html = ''.join(str(s) for s in fm_secs)
fsoup = BeautifulSoup(fm_html, 'html.parser')
for a in fsoup.select('ul.toc-list a'):
    hid = a['href'][1:]
    if hid in pos:
        a['class'] = ['lit']
        a['data-p'] = str(pos[hid])
fm_html = str(fsoup)
front_doc = HTML(string=page_html(cover + fm_html), base_url=str(ROOT)).render()
blank_doc = HTML(string=page_html('<section class="blank"></section>'), base_url=str(ROOT)).render()
back_doc = HTML(string=page_html(back), base_url=str(ROOT)).render()

pages = list(front_doc.pages)
if len(pages) % 2: pages.append(blank_doc.pages[0])
pages += list(body_doc.pages)
if len(pages) % 2 == 0: pages.append(blank_doc.pages[0])   # back cover must land on an even page
pages += list(back_doc.pages)
doc = front_doc.copy(pages)
doc.metadata.title = 'Buku Panduan Kalkulator Risiko Obesitas Sentral Remaja'
doc.metadata.authors = ['Andi Imam Arundhana Thahir', 'Rahayu Indriasari', 'Laksmi Trisasmita', 'Mu Li', 'Muflih', 'Ilmi']
doc.write_pdf(str(OUT))
print('front', len(front_doc.pages), 'body', len(body_doc.pages), 'total', len(pages))
