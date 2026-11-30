# Panduan Pengguna — Journal Assessment

Fakultas Kesehatan Masyarakat (Faculty of Public Health), Universitas Hasanuddin
Unit Manajemen Publikasi (PMU)

> **Sifat aplikasi.** Journal Assessment adalah alat **pendukung keputusan**. Aplikasi mengumpulkan bukti, menjelaskan alasan, dan menyiapkan draf. **Keputusan akhir selalu ada pada manusia** (Peninjau dan Kepala Unit). Aplikasi tidak pernah menyatakan sebuah jurnal "bagus" atau "palsu" tanpa bukti, dan tidak menerbitkan surat tanpa persetujuan.

---

## Bab 1. Dasar-dasar

### 1.1 Peran pengguna

| Peran | Dapat melakukan | Tidak dapat |
|---|---|---|
| **Mahasiswa** | Mengajukan permohonan klirens, melihat status, mengunduh surat yang sudah disetujui | Melihat investigasi, bukti, atau pengaturan |
| **Peninjau (Reviewer)** | Investigasi jurnal, tinjau bukti, usulkan keputusan, validasi dunia nyata | Mengubah kebijakan, impor data rujukan, kelola akun |
| **Kepala Unit Publikasi (HEAD)** | Semua milik Peninjau + persetujuan akhir + impor data rujukan + ubah kebijakan | Kelola akun |
| **Administrator** | Kelola akun, impor data rujukan, ubah kebijakan, lihat riwayat | Menyetujui klirens |

### 1.2 Mode DEMO dan PILOT

- **DEMO**: berisi 9 skenario fiktif untuk latihan. Tidak boleh dipakai untuk keputusan nyata. Ada label mode di layar.
- **PILOT**: data nyata. Dipakai setelah tim siap dan sumber eksternal sudah diuji (lihat Bab 8).

Mode ditentukan oleh `APP_MODE` di file `.env`. Jangan mencampur database DEMO dan PILOT.

### 1.3 Masuk dan keluar

1. Buka alamat aplikasi (lokal: `http://localhost:3000`).
2. Masukkan email dan kata sandi dari Administrator.
3. Ganti kata sandi sementara pada login pertama.
4. Pilih bahasa (Indonesia/English) di sudut layar. **Keluar** ada di bagian bawah menu kiri.


![Gambar 1. Halaman masuk. Pilih bahasa di pojok layar bila perlu.](img/01-login.png){width=100%}

### 1.4 Empat penilaian yang selalu terpisah

Aplikasi sengaja **tidak** menggabungkan semuanya menjadi satu skor:

1. **Status identitas jurnal**: apakah jurnal ini benar-benar ada dan siapa penerbitnya.
2. **Status tujuan (alamat situs yang tepat)**: apakah alamat web yang diajukan adalah situs resmi jurnal, atau tiruan.
3. **Klirens administratif**: apakah persyaratan administratif PMU terpenuhi.
4. **Keputusan akhir**: gabungan ketiganya, **selalu disetujui manusia**.

Satu jurnal sah bisa punya situs tiruan. Karena itu status per-alamat (host) dicatat permanen. Situs tiruan yang terkonfirmasi adalah **blokir keras**.

### 1.5 Arti status bukti

| Status | Arti |
|---|---|
| VERIFIED | Terbukti dari sumber yang dapat dilacak |
| REPORTED_UNVERIFIED | Ada laporan, belum diverifikasi |
| NOT_FOUND | Sumber diperiksa, data tidak ditemukan |
| UNAVAILABLE | Sumber tidak dapat diakses saat ini |
| CONFLICTED | Sumber saling bertentangan |

Aturan penting:

- **Tidak ditemukan di data impor ≠ tidak terindeks.** Artinya hanya "belum terverifikasi".
- **Inactive di Scopus ≠ jurnal berkualitas buruk.** Itu status cakupan, bukan penilaian mutu.
- **Accepted (Scopus) ≠ aktif.** Jurnal yang diterima belum tentu sudah terindeks.
- **Terindeks ≠ situs yang diajukan asli ≠ klirens terpenuhi.** Ketiganya diperiksa terpisah.

### 1.6 Mengenal layar utama

Menu di sebelah kiri menyesuaikan peran Anda. Bilah ungu di atas menunjukkan **lingkungan** (DEMO atau PILOT), dan bilah kuning menunjukkan bahwa kebijakan yang aktif masih kebijakan demonstrasi. Halaman **Ikhtisar** merangkum jumlah jurnal per status, permohonan yang menunggu, dan aktivitas terbaru.

![Gambar 2. Ikhtisar untuk Kepala Unit (data demonstrasi fiktif).](img/02-ikhtisar.png){width=100%}

> **Tentang tangkapan layar.** Semua tangkapan layar diambil dari lingkungan DEMO. Datanya fiktif, kecuali hasil pencarian Scopus dan hasil DOAJ/Crossref untuk *Scientific Reports*, yang berasal dari sumber publik. Tampilan di PILOT sama, tanpa data fiktif.

---

## Bab 2. Panduan Mahasiswa

1. Menu **Permohonan Mahasiswa** → **Permohonan baru**.
2. Isi judul artikel, nama jurnal, ISSN, dan **alamat web jurnal** persis seperti yang Anda gunakan untuk mengirim naskah.
3. Unggah dokumen pendukung bila diminta (surat penerimaan, bukti pembayaran, dsb.).
4. Kirim. Status permohonan dapat dilihat di halaman yang sama.
5. Setelah disetujui, surat tersedia di **Surat Klirens** dan dapat diunduh sebagai PDF. Surat memuat **kode QR** untuk verifikasi keaslian.


![Gambar 3. Beranda mahasiswa: daftar permohonan dan statusnya.](img/19-mahasiswa-beranda.png){width=100%}

![Gambar 4. Formulir permohonan baru.](img/20-permohonan-baru.png){width=100%}

Jika permohonan ditolak atau ditahan, alasan ditampilkan. Mahasiswa dapat memperbaiki data dan mengajukan ulang.

---

## Bab 3. Panduan Peninjau

### 3.1 Investigasi jurnal baru

1. Menu **Investigasi Jurnal Baru**.
2. Ketik judul atau ISSN. Jika jurnal ada di database Scopus yang sudah diimpor, saran muncul otomatis (autocomplete).
3. Masukkan alamat web yang diajukan (bila ada).
4. Jalankan. Aplikasi memeriksa: ISSN (termasuk digit pemeriksa), kecocokan penerbit, DOAJ dan Crossref (langsung, bila tersedia), data Scopus yang diimpor, daftar rujukan lain, dan anomali (misalnya domain mencurigakan, klaim indeks tanpa bukti).
5. Hasil muncul di halaman investigasi dengan **alasan per temuan** dan tautan bukti.


![Gambar 5. Formulir investigasi. Saat mengetik nama, saran dari database Scopus muncul otomatis.](img/03-investigasi-baru.png){width=100%}

![Gambar 6. Hasil investigasi: empat penilaian terpisah, alasan, linimasa bukti, dan kartu verifikasi indeksasi.](img/04-hasil-investigasi.png){width=100%}

### 3.2 Journal Passport

**Journal Passport** adalah profil satu jurnal: identitas, bukti terkumpul, alamat situs yang pernah dinilai, dan riwayat penilaian. Buka dari menu **Journal Passport**. Semua perubahan tercatat di **Riwayat Penilaian**.


![Gambar 7. Daftar Journal Passport.](img/05-journal-passport-daftar.png){width=100%}

![Gambar 8. Detail satu Journal Passport.](img/06-journal-passport-detail.png){width=100%}

![Gambar 9. Riwayat Penilaian: setiap penilaian tersimpan dan tidak ditimpa.](img/07-riwayat-penilaian.png){width=100%}

### 3.3 Tinjauan Bukti

Menu **Tinjauan Bukti** berisi bukti yang butuh keputusan manusia (laporan belum terverifikasi, konflik antar-sumber). Untuk tiap bukti:

- **Terima** bila Anda dapat memverifikasinya (cantumkan sumber/alasan),
- **Tolak** bila terbukti salah,
- **Tahan** bila belum cukup.

Setiap tindakan dicatat dengan nama dan waktu. Jangan menerima bukti hanya karena "terlihat meyakinkan".


![Gambar 10. Tinjauan Bukti: bukti yang butuh keputusan manusia.](img/11-tinjauan-bukti.png){width=100%}

### 3.4 Mengusulkan keputusan

Dari halaman investigasi atau permohonan, pilih rekomendasi dan tulis alasan. Usulan masuk ke **Persetujuan Tertunda** untuk Kepala Unit.

### 3.5 Validasi Dunia Nyata

Menu **Validasi Dunia Nyata** dipakai untuk menguji ketepatan aplikasi: Anda mencatat kasus nyata, hasil aplikasi, dan hasil penilaian manual yang independen. Tujuannya mengukur kesesuaian sebelum aplikasi diandalkan. Saat ini jumlah kasus validasi nyata masih nol; target pilot ditentukan di `docs/REAL_WORLD_VALIDATION.md`.

### 3.6 Permohonan mahasiswa (sisi peninjau)

Menu **Permohonan Mahasiswa** menampilkan semua permohonan. Buka satu permohonan untuk melihat dokumen, daftar periksa, penilaian jurnal, dan tindakan yang tersedia.

![Gambar 11. Daftar permohonan mahasiswa.](img/09-permohonan-daftar.png){width=100%}

![Gambar 12. Detail permohonan: penilaian jurnal, daftar periksa dokumen, dan tindakan peninjauan.](img/10-permohonan-detail.png){width=100%}


![Gambar 13. Validasi Dunia Nyata (kasus yang tampil berlabel fiktif).](img/08-validasi-dunia-nyata.png){width=100%}

---

## Bab 4. Panduan Kepala Unit Publikasi

1. Menu **Persetujuan Tertunda** menampilkan usulan yang menunggu.
2. Baca ringkasan, bukti, dan alasan. Pastikan empat penilaian (Bab 1.4) konsisten.
3. **Setujui**, **Tolak**, atau **Kembalikan** dengan catatan.
4. Setelah disetujui, surat PDF dibuat otomatis dengan nomor, tanda tangan sesuai pengaturan, dan kode QR verifikasi.
5. Aplikasi menerapkan aturan konservatif: bila ada ketidakpastian, aplikasi **tidak** merekomendasikan persetujuan otomatis.

Halaman **Pengaturan & Kebijakan** memuat aturan penilaian. Ubah hanya setelah rapat tim; setiap perubahan dicatat.

### 4.1 Layar yang Anda pakai

![Gambar 14. Persetujuan Tertunda: kasus "Perlu perhatian" di atas, kasus "Bersih" di bawah dengan tombol persetujuan sekaligus.](img/12-persetujuan-tertunda.png){width=100%}

![Gambar 15. Daftar Surat Klirens.](img/13-surat-klirens-daftar.png){width=100%}

![Gambar 16. Surat klirens yang diterbitkan, dengan kode verifikasi publik dan riwayat persetujuan.](img/14-surat-klirens-detail.png){width=100%}

![Gambar 17. Analitik & Laporan.](img/15-analitik.png){width=100%}

![Gambar 18. Pengaturan & Kebijakan: identitas surat, kebijakan, dan retensi.](img/18-pengaturan.png){width=100%}

---

## Bab 5. Panduan Administrator

### 5.1 Akun pengguna

Pembuatan akun massal dilakukan lewat skrip, bukan lewat layar:

```bash
cp docs/templates/tim-pmu-akun.csv ~/akun-tim.csv     # isi email dan peran
npm run users:bulk -- ~/akun-tim.csv                  # uji coba (tidak menulis apa pun)
npm run users:bulk -- ~/akun-tim.csv --apply          # benar-benar membuat akun
```

Kata sandi acak ditulis ke berkas lokal berizin 600. Bagikan lewat saluran aman dan minta pengguna menggantinya. Jangan menaruh berkas itu di repositori.

### 5.2 Pencadangan

```bash
npm run pilot:backup -- /lokasi/aman/backup-$(date +%F)
```

Mencadangkan database dan dokumen beserta manifest sha256. Simpan di lokasi terenkripsi. Uji pemulihan sebelum pilot dimulai (lihat `docs/PILOT_RUNBOOK.md`).

### 5.3 Berkas `.env` penting

| Variabel | Fungsi |
|---|---|
| `DATABASE_URL` | Lokasi database |
| `SESSION_SECRET` | Rahasia sesi (acak, panjang; jangan dibagikan) |
| `APP_MODE` | `DEMO` atau `PILOT` |
| `DISABLE_EXTERNAL_LOOKUPS` | Isi `1` untuk mematikan DOAJ/Crossref; **kosongkan** agar pencarian langsung berjalan |

### 5.4 Logo

Logo UNHAS ada di `public/branding/logo-unhas.png`. Untuk mengganti, timpa berkas itu (PNG/JPG; SVG tampil di layar tetapi tidak masuk PDF), lalu muat ulang aplikasi.

---

## Bab 6. Menjaga database rujukan tetap terkini

**Prinsip:** database diperbarui berkala secara otomatis, dan Peninjau tidak mengisi bukti per jurnal kecuali kasusnya benar-benar meragukan.

### 6.1 Pembaruan otomatis

| Sumber | Cara | Batas "kedaluwarsa" |
|---|---|---|
| **DOAJ (CSV)** | Diunduh otomatis dari `doaj.org/csv` | 30 hari |
| **Scopus Source List** | Letakkan berkas `.xlsx` baru di folder `data/inbox/scopus/`. Versi dan tanggal dibaca dari nama berkas, mis. `ext_list_Dec_2026.xlsx` → "Desember 2026" | 120 hari |
| **DOAJ & Crossref (langsung)** | Dicek per ISSN setiap investigasi; tidak perlu pembaruan | – |
| **SCImago, Beall, jurnal dibajak** | Tidak otomatis (SCImago memakai perlindungan anti-bot dan tidak kami lewati). Impor manual tetap ada di lipatan "Impor manual (lanjutan)" pada Sumber Rujukan | – |

Pembaruan dijalankan dengan tombol **Perbarui sekarang** (Sumber Rujukan) atau lewat jadwal mingguan:

```bash
npm run db:update
```


![Gambar 19. Sumber Rujukan: umur data, tombol Perbarui sekarang, status integrasi, dan riwayat dataset.](img/17-sumber-rujukan.png){width=100%}

**Menjadwalkan di Mac (sekali saja):**

```bash
bash scripts/schedule-mac.sh install
```

Berjalan setiap Senin 06:30 (bila Mac tidur, dijalankan saat bangun). Perintah lain: `status`, `run-now`, `remove`. Log ada di `data/logs/db-update.log`. Mac harus menyala dan terhubung internet; di server kampus nanti cukup memakai `cron` untuk perintah `npm run db:update` yang sama.

**Pengaman otomatis** (supaya berkas rusak tidak merusak data):

- Berkas identik dilewati ("tidak berubah").
- Jumlah baris turun lebih dari 20% dibanding data aktif → **ditolak**, data lama tetap dipakai. Berkas Scopus yang ditolak dipindahkan ke `rejected/`.
- Berkas Scopus yang lebih lama daripada data aktif ditolak.
- Berkas Scopus yang namanya tidak memuat bulan dan tahun tidak ditebak; dibiarkan di folder dan dilaporkan.
- Hasil terakhir dan umur data tampil di **Sumber Rujukan**. Di **Ikhtisar** muncul peringatan bila ada sumber kedaluwarsa atau belum ada. Peringatan ini tidak mengubah keputusan, hanya mengingatkan Anda.

**Mengambil berkas Scopus baru.** Unduh daftar sumber resmi dari situs Scopus (halaman Source Title List), simpan ke `data/inbox/scopus/`, lalu tunggu jadwal berikutnya atau tekan **Perbarui sekarang**. Pembaruan otomatis tidak menampilkan pratinjau, jadi periksa angka konflik pada hasilnya.

### 6.2 Kapan Peninjau benar-benar perlu bekerja

Halaman **Persetujuan Tertunda** kini terbagi dua:

- **Perlu perhatian:** ada penilaian yang tidak HIJAU, sumber bertentangan, domain tidak cocok, sinyal jurnal dibajak, atau penilaian perlu diperbarui. Ditinjau satu per satu, bukti manual ditambahkan bila perlu.
- **Bersih:** jurnal, tujuan, dan administratif semuanya HIJAU. Kepala Unit dapat mencentang dan menekan **Setujui yang dicentang**. Setiap permohonan dinilai ulang saat disetujui; yang sudah tidak sepenuhnya HIJAU dilewati (tidak pernah di-override), dan tiap persetujuan tercatat atas nama Kepala.

Jurnal lokal yang tidak ada di Scopus maupun DOAJ tidak akan "bersih" secara otomatis; itu memang tidak dianggap buruk, tetapi perlu mata manusia.

### 6.3 Pengujian koneksi langsung

```bash
npm run pilot:smoke
```

Hasil `LIVE_OK` untuk DOAJ dan Crossref menghapus tulisan "Belum pernah terbukti hidup" di Sumber Rujukan. Uji ini perlu dijalankan di mesin tempat aplikasi berjalan.

### 6.4 DOAJ sebagai cadangan

Bila pencarian langsung ke DOAJ gagal, investigasi memakai CSV DOAJ yang diunduh otomatis, ditandai **data impor bertanggal**, bukan "langsung". "Tidak ada pada impor" hanya berarti tidak konklusif.

### 6.5 Scopus: impor manual dengan pratinjau (opsional)

1. Unduh daftar sumber Scopus resmi (Excel) dari situs Elsevier.
2. Masuk sebagai Administrator atau Kepala Unit → **Database Scopus**.
3. Unggah berkas. Aplikasi menampilkan **pratinjau**: jumlah baris per lembar, kolom yang terdeteksi, dan baris bermasalah (ISSN tidak valid, dsb.).
4. Periksa pratinjau, lalu **Konfirmasi**. Impor lama tidak dihapus; ditandai digantikan.
5. Setiap hasil menyebut: "berdasarkan impor <bulan tahun>". Data yang lebih tua dari impor terbaru harus dibaca dengan hati-hati.

Uji sederhana setelah impor: cari "Scientific Reports". Hasil yang benar: Source ID 21100200805, E-ISSN 2045-2322, Active, 2011–2026, Nature Research / Springer Nature.


![Gambar 20. Database Scopus: pencarian dan riwayat impor.](img/16-database-scopus.png){width=100%}

### 6.6 Urutan yang disarankan

1. Jalankan `npm run pilot:smoke` → DOAJ dan Crossref hidup.
2. Letakkan berkas Scopus di `data/inbox/scopus/`, lalu `npm run db:update` (DOAJ ikut diunduh).
3. (Opsional) Impor manual SCImago bila butuh kuartil.
4. (Opsional) Impor daftar Beall/hijacked yang **Anda** pilih dan dokumentasikan sumbernya.
5. Jalankan beberapa jurnal yang sudah Anda kenal (satu terkenal, satu meragukan) dan bandingkan hasilnya secara manual.
6. Catat hasilnya di **Validasi Dunia Nyata**.

### 6.7 Cakupan dan batasan

- Tidak ada satu sumber pun yang lengkap. Hasil "tidak ditemukan" harus dibaca sebagai **belum terverifikasi**.
- Daftar jurnal predator/dibajak sering berubah dan diperdebatkan. Aplikasi memperlakukannya sebagai **sinyal**, bukan putusan.
- Metrik (SJR, kuartil) tidak sama dengan kualitas satu artikel.

---

## Bab 7. Membaca hasil dengan benar

| Jika Anda melihat | Artinya | Tindakan |
|---|---|---|
| Terindeks Scopus, **Active** | Dalam daftar cakupan terakhir yang diimpor | Tetap periksa alamat situs yang diajukan |
| **Inactive** | Cakupan Scopus berhenti | Periksa tanggal; bukan otomatis "buruk" |
| **Tidak ditemukan** | Tidak ada di data yang kami miliki | Cari bukti manual sebelum memutuskan |
| Domain berbeda dari situs resmi | Kemungkinan tiruan | Konfirmasi dengan penerbit; bila terbukti, tandai blokir keras |
| Sumber **UNAVAILABLE** | Sumber tidak dapat dijangkau | Ulangi nanti; jangan anggap lolos |
| **CONFLICTED** | Sumber bertentangan | Tinjau manual di **Tinjauan Bukti** |

---

## Bab 8. Alur kerja harian dan sebelum pilot

**Harian:** mahasiswa mengajukan → Peninjau investigasi dan meninjau bukti → Peninjau mengusulkan → Kepala menyetujui → surat terbit.

**Daftar periksa sebelum PILOT:**

- [ ] `npm run pilot:smoke` berhasil untuk DOAJ dan Crossref di jaringan Anda
- [ ] Daftar Scopus terbaru sudah diimpor dan diuji
- [ ] Akun tim dibuat, kata sandi sementara sudah diganti
- [ ] Pencadangan dan **pemulihan** sudah diuji
- [ ] `SESSION_SECRET` acak dan unik; `.env` tidak ada di repositori
- [ ] Minimal beberapa kasus nyata dicatat di Validasi Dunia Nyata dan hasilnya ditinjau
- [ ] Mode diganti ke PILOT dengan database baru (bukan database DEMO)

---

## Bab 9. Pemecahan masalah

| Masalah | Penyebab umum | Solusi |
|---|---|---|
| Tidak bisa masuk setelah pembaruan | Server lama masih berjalan dengan database lama | Hentikan server lama, jalankan ulang |
| Seed gagal di instalasi baru | `.env` dibuat setelah `npm ci` | Buat `.env`, lalu `npx prisma generate` |
| DOAJ/Crossref "Tidak tersedia" | Uji koneksi belum berhasil, atau `DISABLE_EXTERNAL_LOOKUPS` terisi | Bab 6.2 |
| Logo tidak tampil | Berkas tidak ada di `public/branding/` | Pastikan `logo-unhas.png` ada, muat ulang |
| Impor Scopus lambat | Berkas besar (≈100.000 baris, ±6 detik, memori ±550 MB) | Tunggu; tutup aplikasi lain |
| Port 3000 terpakai | Proses lain | Jalankan dengan port lain atau hentikan proses itu |

Untuk pembaruan di Mac: `git pull`, `npm ci`, `npx prisma generate`, `npm run db:migrate`, lalu mulai ulang aplikasi. Jangan menjalankan `db:reset` pada data PILOT.

---

## Lampiran. Daftar istilah

- **Journal Passport**: profil bukti dan riwayat satu jurnal.
- **Host**: alamat web persis (misalnya `jurnal.contoh.ac.id`) tempat naskah dikirim.
- **Klirens**: persetujuan administratif PMU untuk menerbitkan di jurnal tertentu.
- **Blokir keras**: situs tiruan yang sudah terkonfirmasi; tidak dapat dikliren.
- **Bukti**: satu temuan dengan sumber, waktu, dan status.
- **Impor**: unggahan berkas rujukan (Scopus, SCImago, dst.) dengan pratinjau dan riwayat.

Dokumen teknis terkait: `docs/ASSESSMENT_POLICY.md`, `docs/DATA_SOURCES.md`, `docs/SCOPUS_IMPORT.md`, `docs/PILOT_RUNBOOK.md`, `docs/DEPLOYMENT.md`, `docs/REAL_WORLD_VALIDATION.md`.
