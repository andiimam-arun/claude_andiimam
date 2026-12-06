# Kalkulator Risiko Obesitas Sentral Remaja

Purwarupa alat skrining TRG 2026, Obesity and Child Nutrition Research Group (OCN-RG), Universitas Hasanuddin, Program I GROW RIGHT.

Kalkulator memperkirakan peluang siswa SMP memiliki obesitas sentral (WHtR ≥ 0,5) dari kebiasaan makan, aktivitas fisik, tidur, layar sebelum tidur, dan kondisi keluarga. Hasilnya bukan diagnosis.

Satu halaman statis. Tanpa build, tanpa database. Kalkulator tidak mengumpulkan, mengirim, atau menyimpan data apa pun.

## Isi folder

| Berkas | Fungsi |
|---|---|
| `index.html` | Kalkulator (halaman depan informasi, pertanyaan, hasil, cara hitung) |
| `logo-unhas.png`, `logo-igrowright.png` | Logo |
| `panduan/` | Buku panduan (Markdown, PDF, Word 97 .doc) dan gambar |

## Membuka secara publik (GitHub Pages)

Settings → Pages → Deploy from a branch → pilih cabang utama, folder `/(root)` → Save.
Alamat: `https://andiimam-arun.github.io/claude_andiimam/` (ditayangkan dari cabang `kalkulator-pages`)

## Model

Regresi logistik dari 337 siswa di 7 SMP negeri Makassar (72 obesitas sentral). Model umum AUC terkoreksi 0,65, model terintegrasi (dengan sekolah) 0,74. Rincian di buku panduan, Bab 3 dan Lampiran A–B.

Info riset: https://trg.unhas.ac.id/ocnrg/
