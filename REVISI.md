# REVISI.md: Panduan Sisa Revisi Skripsi (untuk agen AI dan penulis)

Terakhir diperbarui: 28 November 2026. Dokumen ini ditulis supaya agen lain bisa melanjutkan revisi tanpa membaca percakapan sebelumnya. Baca seluruhnya sebelum mengubah file apa pun.

---

## 1. Konteks singkat

- **Penulis:** Bakhitah Cinta Syahirah, Teknik Komputer FILKOM Universitas Brawijaya.
- **Judul (kerja):** Analisis komparatif kelayakan sensor MyoWare 2.0 terhadap TOFscan dalam klasifikasi kondisi otot pasien intraoperatif menggunakan Wilcoxon Signed Rank Test. [CEK: salin judul resmi dari `gacor_skrip/Proposal Skripsi_Bakhitah Cinta Syahirah_235150301111037.pdf`]
- **Alat:** alat dari penelitian Sa'diah et al. (2025), dipakai ulang tanpa membuat perangkat keras baru. Alat terdiri atas sensor MyoWare 2.0 (keluaran RAW) yang dibaca GPIO34 ESP32 DevKit V1 dan dikirim lewat Bluetooth ke GUI MATLAB (`EMGv3.m`). Sensor dipasang di lengan atas, di atas otot **biceps**, dan diikat sabuk elastis.
- **Data:** pasien 10–13, masing-masing 5 rekaman (ANESTESI, DATA1–DATA4, direncanakan berjarak ±15 menit), jadi totalnya 20 rekaman di RSUD Dr. Saiful Anwar Malang. Data pasien 1–9 tidak dipakai karena hanya sekitar 22 sampel/detik. Data ada di `gacor_skrip/Data_baru/`.
- **Pengolahan:** offline di MATLAB (`gacor_skrip/preprocessing/*.m`) dengan langkah berikut:
  - band-pass Butterworth orde 4, 20–450 Hz, lalu notch 50 Hz Q=30 (filtfilt);
  - SNR;
  - window 200 sampel, overlap 50%;
  - RMS dinormalisasi terhadap RMS maksimum per pasien (RMS ≥ 100 mV diabaikan, acuan minimum 10 mV);
  - threshold 0,65, dan rekaman dilabeli Kontraksi jika ada ≥ 1 window Kontraksi;
  - confusion matrix dan Wilcoxon Signed Rank Test.
  - Uji pendukung: Spearman RMS/MDF/MNF terhadap waktu, lalu Wilcoxon terhadap nol.
- **Label TOFscan:** Kontraksi jika twitch count 4/4 dan rasio TOF > 0%. Selain itu Relaksasi.
- **Struktur 6 bab (sesuai kisi-kisi dosen, `Inut/Kisi-kisi Penulisan Laporan Akhir Skripsi.pdf`):**
  1. Pendahuluan
  2. Landasan Kepustakaan
  3. Metodologi
  4. Perancangan dan Implementasi
  5. Pengujian
  6. Penutup

  Poin 4 kisi-kisi (Bab Rekayasa Kebutuhan) **tidak dipakai**, jadi jangan menambahkan kode kebutuhan F-01 dan seterusnya.
- **Tanpa Python:** pengguna tidak boleh memakai Python untuk pengolahan atau grafik. Semua pengolahan dan grafik harus MATLAB.

## 2. File di folder `draft rancangan`

| File | Isi / fungsi |
|---|---|
| `Bab1.docx` | Bab 1 Pendahuluan (ditulis pengguna, sudah direvisi) |
| `Bab2.docx` | Bab 2 Landasan Kepustakaan (ditulis pengguna, sudah direvisi; subbab terakhir MDF/MNF/Spearman baru) |
| `Bab3.docx` | Bab 3 Metodologi (ditulis pengguna, sudah direvisi; masih berisi catatan [CEK]) |
| `BAB_4_Perancangan_Implementasi.docx` | Bab 4 |
| `BAB_5_Pengujian.docx` | Bab 5 (gambar 5.1–5.8, tabel 5.1–5.8) |
| `BAB_6_Penutup.docx` | Bab 6 (kesimpulan bernomor, 5 saran) |
| `ABSTRAK.docx` | Abstrak (ID ±285 kata) dan Abstract (EN ±298 kata), kata kunci urut abjad |
| `Temuan_Pemeriksaan_Bab1-6.md` | Daftar 25 temuan pemeriksaan awal (sebagian besar sudah diperbaiki) |
| `Catatan_Revisi_Bab1-6.md` | Log perubahan per bab |
| `_backup_sebelum_revisi/` | Salinan Bab 1–6 sebelum revisi 28 Nov. Jangan dihapus. |
| `REVISI.md` | Dokumen ini |

Format: A4, margin kiri 4 cm, atas/kanan/bawah 3 cm, font dan spasi mengikuti style yang sudah ada di file (Heading 1–4, Body Text First Indent, Caption, Sub Caption).
- Bab 1–3 memakai penomoran caption otomatis (field).
- Bab 4–6 memakai teks manual, misalnya "Gambar 5.1".
- Judul Bab 4–6 ditulis manual ("BAB 4 ...") dengan penomoran heading dimatikan.

## 3. Aturan tetap (jangan dilanggar)

- [ ] **Angka utama harus sama di semua bab dan abstrak:**
  - akurasi/kesesuaian 75% (15/20): TP 4, TN 11, FP 2, FN 3;
  - sensitivitas 57,1%, spesifisitas 84,6%, presisi 66,7%, F1 61,5%;
  - Wilcoxon klasifikasi W = 6, p = 1,0000, H₀ diterima;
  - SNR 9,55 ± 1,28 dB (median 10,00; rentang 6,32–10,49);
  - uji pendukung p RMS/MDF/MNF = 0,9405 / 0,8228 / 0,5016;
  - Bland-Altman: bias 0,357, SD 0,433, batas −0,491 sampai 1,205;
  - FN: P11_ANESTESI, P12_DATA4, P13_DATA2. FP: P11_DATA3, P13_DATA4.
- [ ] Satuan amplitudo/RMS = **mV** (bukan µV).
- [ ] Frekuensi sampling ditulis **1000 Hz**. Jangan menambahkan pembahasan "laju efektif 149–697 sampel/detik"; pengguna sudah menyatakan data direkam pada 1000 Hz.
- [ ] **SNR** dihitung dari kolom Raw vs kolom **Filtered** GUI (DC removal + notch 50 Hz satu arah), **tanpa band-pass**. **RMS/MDF/MNF** dihitung dari sinyal band-pass + notch (filtfilt).
- [ ] Jangan memakai frasa "tidak berbeda signifikan", "tidak terdapat/ditemukan perbedaan yang signifikan", atau "tidak signifikan" sebagai kesimpulan. Tulis "H₀ diterima (p = 1,0000 > α = 0,05)". Kalimat rumusan masalah, tujuan, dan definisi H₀/H₁ boleh tetap memakai kata "signifikan".
- [ ] Powerbank hanya disebut sebagai catu daya saat perekaman (Bab 1 batasan 3, Bab 3 Tabel 3.6, Bab 4 4.2.1, Bab 5 pembuka). Rancangan alat tetap baterai Li-Po.
- [ ] Gambar:
  - foto ruang operasi dan pemasangan = foto milik pengguna ("Sumber: dokumentasi penelitian");
  - skematik, flowchart ESP32/GUI, desain box, dan foto prototipe = "Sumber: Sa'diah et al. (2025)";
  - blok diagram Gambar 4.1 = "diadaptasi dari Sa'diah et al. (2025)".
- [ ] Istilah: "window" (bukan "jendela"), "offline" (bukan "luring"), "TOFscan", "MyoWare 2.0", "rekaman" (bukan "sesi").
- [ ] Sitasi gaya Harvard-Anglia: (Nama, Tahun), misalnya "Sa'diah et al. (2025)".
- [ ] Sebelum mengubah file `.docx`, buat cadangan dulu dan pastikan file tidak sedang terbuka di Word.

## 4. Checklist sisa pekerjaan

### 4.1 Catatan [CEK] yang masih ada (18 buah)
Sebagian besar hanya bisa dijawab pengguna atau dosen. Tanyakan, lalu ganti teks [CEK ...] dengan jawabannya.

**Bab2.docx**
- [ ] 2.2.2 (paragraf terakhir sebelum "Sensor MyoWare 2.0"): `[CEK: pastikan definisi label TOFscan ini sudah disetujui dosen]`. Butuh konfirmasi dosen pembimbing. Kalau sudah disetujui, hapus catatannya.

**Bab3.docx**
- [ ] 3.2.1 tahap 2: `[CEK: nomor dan tanggal ethical clearance, serta cara informed consent diperoleh]`. Jawaban dari surat etik RSUD Dr. Saiful Anwar dan pengguna.
- [ ] 3.2.2 paragraf 1: `[CEK: kriteria inklusi dan eksklusi pasien, jenis operasi, jenis NMBA, serta data usia dan jenis kelamin pasien]`. Jawaban dari pengguna atau dokter anestesi pendamping.
- [ ] 3.2.3: `[CEK: nama instalasi atau ruang operasi]`. Jawaban dari pengguna.
- [ ] 3.2.4.1 kalimat 2: `[CEK: jenis atau merek elektroda, sisi lengan kanan atau kiri]`. Jawaban dari pengguna; foto pemasangan ada di Gambar 4.10/5.1.
- [ ] 3.2.4.1 kalimat terakhir: `[CEK: lokasi pemasangan TOFscan ... dan apakah pada lengan yang sama dengan MyoWare]`. **Penting:** Bab 5 (5.4 faktor keempat) dan Bab 6 sudah menulis TOFscan di adductor pollicis dengan stimulasi nervus ulnaris. Kalau jawabannya berbeda, perbaiki juga Bab 5 dan Bab 6.
- [ ] 3.2.4.3 paragraf terakhir: `[CEK: definisi label TOFscan ini perlu dikonfirmasi dosen pembimbing]`. Sama dengan Bab 2.
- [ ] 3.2.5.7 butir 3: `[CEK: cara memasangkan nilai MyoWare dan TOFscan ini perlu dikonfirmasi dosen]`. Butuh konfirmasi dosen.
- [ ] 3.2.5.7 paragraf terakhir: `[CEK: apakah plot Bland-Altman perlu dibuat ulang di MATLAB]`. Lihat 4.3; setelah plot dibuat di MATLAB, hapus catatan ini dan ganti kalimat "dibuat dengan script Python ...".
- [ ] Tabel 3.6, baris Elektroda: `[CEK: jenis dan merek]`.
- [ ] Tabel 3.6, baris Powerbank: `[CEK: kapasitas]`.
- [ ] Tabel 3.6, baris Laptop akuisisi: `[CEK: merek dan spesifikasi laptop saat perekaman pasien 10–13]`.
- [ ] Tabel 3.6, baris Laptop pengolahan: `[CEK: kapasitas RAM]`.
- [ ] Tabel 3.6, baris Kamera ponsel: `[CEK]`.
- [ ] Tabel 3.7, baris Arduino IDE: `[CEK: versi]`.
- [ ] Tabel 3.7, baris Python: `[CEK: versi]`. Kalau Bland-Altman sudah pindah ke MATLAB, **hapus seluruh baris Python**.
- [ ] Tabel 3.7, baris Microsoft Windows: `[CEK: versi]`.
- [ ] (Judul di bagian 1 dokumen ini) Salin judul resmi dari PDF proposal.

### 4.2 Daftar Pustaka (belum ada file daftar pustaka di draft rancangan)
- [ ] Buat `Daftar_Pustaka.docx` dengan format Harvard-Anglia, urut abjad, dan kelompok Buku / Jurnal / Internet seperti kisi-kisi.
- [ ] Kumpulkan semua sitasi dari Bab 1–6. Sitasi yang muncul antara lain:
  - Thilen et al. (2023); Garouche dan Thamsuwan (2023); Fuentes del Toro et al. (2019); Bawa dan Banitsas (2022);
  - Merletti dan Cerone (2020); Merletti dan Muceli (2019); Li, Wang dan Huang (2020); Daffa, Widasari dan Syauqy (2023);
  - Merbah et al. (2023); Sa'diah et al. (2025); Bland dan Altman (1986); Giavarina (2015);
  - Kamen dan Gabriel (2010) dikutip dalam Howard (2016); Drägerwerk AG & Co. KGaA (2026);
  - Nemes et al. (2021); Danielsons, Welter dan Dullenkopf (2025).

  Detail referensi lama bisa diambil dari `draft_contoh/Bab_II_+ ambil dafpus nya.docx` dan proposal.
- [ ] Tambahkan dua referensi baru (dipakai di Bab 2 subbab MDF/MNF/Spearman):
  - Phinyomark, A., Phukpattaranont, P. and Limsakul, C. (2012) 'Feature reduction and selection for EMG signal classification', *Expert Systems with Applications*, 39(8), pp. 7420–7431.
  - Mukaka, M.M. (2012) 'A guide to appropriate use of correlation coefficient in medical research', *Malawi Medical Journal*, 24(3), pp. 69–71.
- [ ] Pastikan setiap sitasi di teks ada di daftar pustaka dan sebaliknya.

### 4.3 Plot Bland-Altman di MATLAB (bukan Python)
- [ ] Sekarang Gambar 5.7 (plot Bland-Altman) dibuat oleh `gacor_skrip/hasil_revisi_dosen/kode/2_bland_altman_sebaran_rms.py` (Python), yang tidak boleh dipakai.
- [ ] Buat script MATLAB baru, misalnya `gacor_skrip/preprocessing/lima_bland_altman.m`:
  - masukannya tabel ringkasan dari `tiga_windowing_rms.m` (RMS maks, RMS acuan, rasio TOF per rekaman);
  - indeks MyoWare = min(RMS_maks / RMS_acuan, 1); TOF = rasio/100;
  - selisih = MyoWare − TOF; rata-rata = (MyoWare + TOF)/2;
  - bias = mean(selisih); SD = std(selisih) (n−1); batas = bias ± 1,96·SD.
- [ ] Hasilnya harus tetap bias 0,357, SD 0,433, batas −0,491 sampai 1,205, dengan 1 titik di luar batas (P11_ANESTESI). Kalau berbeda, laporkan ke pengguna; jangan langsung mengubah angka di bab.
- [ ] Ganti gambar di BAB_5 Gambar 5.7 dengan keluaran MATLAB. Ubah kalimat di Bab 3 (3.2.5.7, paragraf terakhir), Bab 4 (4.2.2.3, paragraf sebelum "Tahap terakhir ...") dan Tabel 3.1 baris "Perbandingan dengan TOFscan" (kolom program) dari Python ke nama script MATLAB. Hapus baris Python di Tabel 3.7.

### 4.4 Bagian skripsi yang belum ada
- [ ] Halaman judul, lembar pengesahan, pernyataan orisinalitas, kata pengantar, daftar isi, daftar tabel, daftar gambar, daftar lampiran (ikuti `draft_contoh/Template-ProposalSkripsi-v3.0.docx` / panduan FILKOM).
- [ ] Lampiran bila diperlukan (kode MATLAB lengkap, foto TOFscan per rekaman).

### 4.5 Perapian di Word
- [ ] Buka Bab 1–3, tekan **Ctrl+A lalu F9** untuk memperbarui nomor caption dan field.
- [ ] Gambar 2.2 dan Gambar 2.4 di Bab2 belum punya baris "Sumber: ...". Tanyakan pengguna asal gambarnya.
- [ ] Gambar 3.1 (diagram alir penelitian dari proposal) masih punya blok keputusan "p-value > 0,05" yang kembali ke pemrosesan. Teks Bab 3 tahap 7 sengaja dibiarkan cocok dengan gambar. Kalau pengguna mau mengubah, gambar dan teksnya harus diubah bersama.
- [ ] Cek tampilan tabel yang diubah: Tabel 3.1 (kolom Kode dihapus, ada baris baru), Tabel 3.4 (baris uji pendukung), dan Tabel 5.1.
- [ ] Gabungkan semua bab menjadi satu dokumen skripsi jika diminta pengguna.

## 5. Jangan diubah tanpa bertanya ke pengguna

- Rumusan masalah, tujuan, manfaat, dan definisi H₀/H₁ (Bab 1 dan Bab 2).
- Semua angka hasil di bagian 3, threshold 0,65, aturan label rekaman, definisi label TOFscan, batas 100 mV / acuan 10 mV.
- Struktur 6 bab dan urutan subbab. Jangan menambah Bab Rekayasa Kebutuhan, pengujian waktu komputasi, atau MAPE (Bab 5 sudah menjelaskan alasannya).
- Lima faktor ketidaksesuaian (Bab 5.4) dan lima saran (Bab 6.2).
- Pilihan gambar (foto pengguna vs gambar Sa'diah) dan isi abstrak.
- Kode dan data di `gacor_skrip/` (jangan menjalankan ulang pipeline yang mengubah output tanpa izin).
- Jangan menghapus `_backup_sebelum_revisi/`, dan jangan menimpa file tanpa membuat cadangan.
