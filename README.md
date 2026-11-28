# 🧠 Analisis Komparatif Kelayakan Sensor MyoWare Pasien Intraoperatif

**Judul Penelitian:** Analisis Komparatif Kelayakan Sensor MyoWare Sebagai Low-Cost Portable EMG untuk Klasifikasi Otot Pasien Intraoperatif Menggunakan Wilcoxon Signed Rank Test  
**Peneliti:** Bakhitah Cinta Syahirah  
**NIM:** 235150301111037  
**Program Studi:** S1 Teknik Informatika, Departemen Sistem Informasi, Fakultas Ilmu Komputer, Universitas Brawijaya  

---

## 📌 Ringkasan Eksekutif Penelitian

Penelitian ini mengevaluasi kelayakan sensor EMG berbiaya rendah (**MyoWare Muscle Sensor**) sebagai perangkat portabel alternatif untuk memantau pemulihan blokade neuromuskular pasien intraoperatif di kamar operasi. Standar medis acuan rumah sakit (*ground truth*) menggunakan monitor **IDMed TOFscan** berbasis stimulasi *Train-of-Four* (TOF).

Hasil pengujian statistik komparatif membuktikan:
- **Kesesuaian Klasifikasi (Akurasi):** **75.00%** (15 dari 20 sesi rekaman cocok sempurna).
- **Uji Wilcoxon Signed Rank Test:** $W = 6.00$, $Z = 0.0000$, **$p\text{-value} = 1.0000$** ($p > 0.05$).
- **Keputusan Statistik:** **$H_0$ DITERIMA** — Tidak terdapat perbedaan signifikan secara statistik antara keputusan klasifikasi sensor MyoWare dan alat medis IDMed TOFscan.
- **Kesimpulan Kelayakan:** **Sensor MyoWare terbukti layak (*feasible*)** sebagai perangkat portabel pendukung pemantauan otot intraoperatif.

---

## 📸 Tabel Master Ground Truth Pembacaan Monitor IDMed TOFscan

Data pembacaan langsung dari layar monitor medis acuan **IDMed TOFscan** untuk seluruh 20 rekaman uji klinis (4 pasien × 5 fase):

| Pasien | Nama File Rekaman | Rasio TOF (%) | Twitch Count | Mode Alat | Status Klinis TOF | Label Ground Truth |
|:---:|---|:---:|:---:|:---:|---|:---:|
| **Pasien 10** | `P10_ANESTESI_HASIL.csv` | **60%** | `4/4` | Auto TOF | Pre-block / Baseline | **Kontraksi** |
| | `P10_DATA1_HASIL.csv` | **0%** | `0/4` | Auto TOF | Deep Block | **Relaksasi** |
| | `P10_DATA2_HASIL.csv` | **0%** | `0/4` | Auto TOF | Deep Block | **Relaksasi** |
| | `P10_DATA3_HASIL.csv` | **0%** | `0/4` | Auto TOF | Deep Block | **Relaksasi** |
| | `P10_DATA4_HASIL.csv` | **0%** | `2/4` | Auto TOF | Moderate Block | **Relaksasi** |
| **Pasien 11** | `P11_ANESTESI_HASIL.csv` | **95%** | `4/4` | Auto TOF | Baseline / Normal | **Kontraksi** |
| | `P11_DATA1_HASIL.csv` | **0%** | `0/4` | Auto TOF | Deep Block | **Relaksasi** |
| | `P11_DATA2_HASIL.csv` | **0%** | `0/4` | Auto TOF | Deep Block | **Relaksasi** |
| | `P11_DATA3_HASIL.csv` | **0%** | `0/4` | Auto TOF | Deep Block | **Relaksasi** |
| | `P11_DATA4_HASIL.csv` | **0%** | `0/4` | Auto TOF | Deep Block | **Relaksasi** |
| **Pasien 12** | `P12_ANESTESI_HASIL.csv` | **80%** | `4/4` | Auto TOF | Baseline / Normal | **Kontraksi** |
| | `P12_DATA1_HASIL.csv` | **0%** | `0/4` | Auto TOF | Deep Block | **Relaksasi** |
| | `P12_DATA2_HASIL.csv` | **0%** | `1/4` | Auto TOF | Deep Block | **Relaksasi** |
| | `P12_DATA3_HASIL.csv` | **0%** | `2/4` | Auto TOF | Moderate Block | **Relaksasi** |
| | `P12_DATA4_HASIL.csv` | **37%** | `4/4` | Single TOF | Partial Recovery | **Kontraksi** |
| **Pasien 13** | `P13_ANESTESI_HASIL.csv` | **0%** | `0/4` | Auto TOF | Deep Block | **Relaksasi** |
| | `P13_DATA1_HASIL.csv` | **51%** | `4/4` | Single TOF | Partial Recovery | **Kontraksi** |
| | `P13_DATA2_HASIL.csv` | **36%** | `4/4` | Single TOF | Partial Recovery | **Kontraksi** |
| | `P13_DATA3_HASIL.csv` | **27%** | `4/4` | Single TOF | Partial Recovery | **Kontraksi** |
| | `P13_DATA4_HASIL.csv` | **0%** | `1/4` | Single TOF | Deep Block | **Relaksasi** |

---

## 🛠️ Cara Menjalankan Pipeline & Urutan Eksekusi

### 1. Urutan Pipeline Pengolahan Data Utama (MATLAB)

Jalankan script di folder `preprocessing/` secara berurutan di Command Window MATLAB atau terminal:

```matlab
% Masuk ke folder preprocessing
cd('preprocessing');

% Tahap 1: Filtering Butterworth 20-450 Hz + Notch 50 Hz (Zero-Phase filtfilt)
satu_preprocessing

% Tahap 2: Evaluasi Kualitas Sinyal (Signal-to-Noise Ratio dalam dB)
dua_snr_preprocessed

% Tahap 3: Windowing 200 ms (overlap 50%), Normalisasi Patient-Max, & Thresholding 65%
tiga_windowing_rms

% Tahap 4: Uji Hipotesis Komparatif Wilcoxon Signed Rank Test & Confusion Matrix Medis
empat_uji_wilcoxon

% Tahap 5: Analisis Frekuensi Spektral (MNF, MDF) & Korelasi Spearman vs Time
empat_korelasi_wilcoxon

% Tahap 6: Ekspor dan Penataan Seluruh Output ke Folder hasil/
export_hasil_lengkap

% Tahap 7: Analisis Kesesuaian Bland-Altman (Murni MATLAB, Resolusi 300 DPI)
% Dapat dijalankan langsung dari root workspace atau dari folder preprocessing:
bland_altman
% atau:
% cd('preprocessing'); lima_bland_altman;
```

> **Catatan Penggunaan MATLAB:** Sesuai arahan revisi skripsi, seluruh proses komputasi dan visualisasi (termasuk plot Bland-Altman) dijalankan **murni menggunakan MATLAB** tanpa modul/script Python. Script `bland_altman.m` membaca langsung data CSV dari folder `hasil/` dan menghasilkan grafik standar publikasi 300 DPI.

---

## ⚙️ Parameter yang Digunakan

| Tahap | Parameter | Nilai / Konfigurasi | Keterangan / Rujukan |
|---|---|---|---|
| **Akuisisi** | Sampling Frequency ($F_s$) | **1000 Hz** (1 ms interval) | Frekuensi Nyquist mencakup sinyal sEMG hingga 500 Hz |
| **Preprocessing** | Band-pass Filter | **Butterworth Orde 4 (20 – 450 Hz)** | Menghilangkan *baseline wander* (<20 Hz) dan derau frekuensi tinggi (>450 Hz) |
| | Notch Filter | **IIR Notch 50 Hz ($Q = 30$)** | Menghilangkan interferensi harmonik jala-jala listrik PLN 50 Hz |
| | Metode Filtering | **Zero-Phase Filtering (`filtfilt`)** | Mencegah distorsi pergeseran fase pada gelombang sinyal |
| **Evaluasi SNR** | Formula SNR | $\text{SNR (dB)} = 10 \log_{10} (P_{\text{signal}} / P_{\text{noise}})$ | Mengeliminasi bias DC offset: $P_{\text{noise}} = \text{mean}((Raw_{DC} - Filtered)^2)$ |
| **Windowing & RMS** | Panjang Window | **200 ms** (200 sampel) | Standar respons motor unit kontraksi dinamis |
| | Overlap Window | **50%** (step 100 ms / 100 sampel) | Menangkap transisi onset kedutan otot secara kontinu |
| | Normalisasi | **Patient-Level Maximum ($MVC_{\text{ref}}$)** | Berbasis nilai puncak per pasien (mencegah inflasi derau pada *deep block*) |
| | Batas Cutoff Artefak | **100 µV / ADC** | Mengabaikan spike instan akibat gerak kabel saat menentukan acuan dasar |
| | Nilai Acuan Minimal | **10.00 µV / ADC** | Menjamin pembagi normalisasi tidak mendekati nol |
| | Threshold Kontraksi | **65% (0.65)** | Sesuai proposal & Sa'diah et al. (2025); Merbah et al. (2023) |
| | Rule Klasifikasi Sesi | $\ge 1$ window $\ge 0.65 \rightarrow$ **Kontraksi** | Kedutan TOF hanya berlangsung singkat di tengah rekaman rileks |
| **Analisis Spektral** | Window FFT | **1000 ms** (1000 sampel, Hamming win) | Resolusi spektral frekuensi 1 Hz (20–450 Hz) |
| | Parameter Frekuensi | **MNF** (Mean Power) & **MDF** (Median Power) | Mengikuti metodologi Garouche & Thamsuwan (2023) |
| **Uji Statistik** | Uji Hipotesis | **Wilcoxon Signed Rank Test** | Uji non-parametrik berpasangan pada tingkat signifikansi $\alpha = 0.05$ |

---

## 🔧 Catatan Perbaikan Script (Minimal Fixes)

Seluruh logika sinyal, algoritma filter, nilai threshold, dan metodologi pengujian **tidak diubah sama sekali**. Perbaikan yang dilakukan bersifat seminimal mungkin untuk menjamin kompatibilitas eksekusi lintas platform (Windows & Linux):

1. **Path Resolving Dinamis pada Script Python:**
   - File: `hasil_revisi_dosen/kode/1_hitung_rms_klasifikasi.py` dan `3_susun_dokumen.py`.
   - Permasalahan: Terdapat hardcoded path absolut Linux (`/mnt/project-files/...`) yang menyebabkan `FileNotFoundError` saat dijalankan di Windows.
   - Solusi: Mengganti basis path menggunakan direktori relatif dinamis `os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))`.
2. **Path Resolving Dinamis pada Script Generator Dokumen:**
   - File: `generate_laporan_skripsi_word.py`, `generate_panduan_word.py`, `generate_panduan_belajar.py`, dan `create_clean_dosen_package.py`.
   - Permasalahan: Mengarah ke folder statis `d:\FILE SKRIPSI CINTA\inut\...`.
   - Solusi: Dibuat fleksibel mengacu pada direktori workspace saat ini (`os.path.dirname(os.path.abspath(__file__))`).
3. **Penyusunan Otomasi Ekspor Lengkap:**
   - Dibuat script `preprocessing/export_hasil_lengkap.m` untuk mengekstrak seluruh data sinyal, tabel ringkasan, grafik, dan menyatukannya ke dalam file `.mat` v7.3 serta tabel CSV di folder `hasil/`.

---

## 📁 Daftar File Hasil Pengolahan di Folder `hasil/`

Folder `hasil/` berisi seluruh artefak olahan data yang siap dipresentasikan dan diuji:

```
hasil/
├── data_olahan_lengkap.mat                     ← Struct MATLAB lengkap (sinyal RAW, Preprocessed,
│                                                 RMS, MDF, MNF, SNR, klasifikasi, & Wilcoxon)
│
├── tabel_confusion_matrix.csv                  ← Tabel metrik performa (Akurasi, Sensitivitas, Spesifisitas, F1)
├── tabel_fitur_rms_dan_status.csv              ← Ringkasan fitur RMS per file & status prediksi vs ground truth
├── tabel_status_kontraksi_relaksasi.csv        ← Klasifikasi biner MyoWare vs TOFscan per sesi
├── tabel_hasil_wilcoxon_klasifikasi.csv        ← Hasil uji Wilcoxon (W, Z, p-value, H0 Diterima)
├── tabel_hasil_wilcoxon_korelasi_frekuensi.csv ← Hasil uji Wilcoxon parameter spektral frekuensi (MDF, MNF)
├── tabel_komparasi_wilcoxon_klasifikasi.csv    ← Tabel komparasi biner 20 file (MyoWare_Bin, TOF_Bin, Selisih)
├── tabel_korelasi_mdf_mnf_rms.csv              ← Ringkasan korelasi Spearman (RMS, MDF, MNF vs waktu)
├── tabel_master_ringkasan_20_sesi.csv          ← Tabel master gabungan seluruh parameter 20 rekaman
├── tabel_snr.csv                               ← Tabel nilai SNR (dB) dan durasi seluruh file
├── bland_altman.csv                            ← Tabel data pendukung analisis Bland-Altman
│
├── confusion_matrix.png                        ← Heatmap Confusion Matrix MyoWare vs IDMed TOFscan
├── grafik_komparasi_klasifikasi.png            ← Bar chart komparasi klasifikasi biner 20 rekaman
├── snr_chart.png                               ← Bar chart nilai SNR per file dengan garis mean/median
├── snr_histogram.png                           ← Histogram distribusi nilai SNR seluruh rekaman
├── gambar1_korelasi_emg_vs_time.png            ← Multi-plot tren parameter RMS, MNF, MDF vs waktu & regresi
├── gambar2_boxplot_spearman_correlation.png    ← Boxplot korelasi Spearman dengan individual scatter jitter
├── bland_altman.png                            ← Plot Bland-Altman rasio TOF vs indeks MyoWare (Limits of Agreement)
├── sebaran_rms_per_rekaman.png                 ← Boxplot sebaran nilai RMS logaritmik per 20 rekaman
├── sebaran_rms_per_kelas.png                   ← Boxplot perbandingan sebaran RMS kelas Relaksasi vs Kontraksi
│
├── grafik/                                     ← Arsip lengkap seluruh grafik individual per rekaman
│   ├── plots_preprocessed/                     ← 20 PNG plot domain waktu sinyal terfilter
│   ├── plots_snr/                              ← 20 PNG plot perbandingan Raw vs Filtered
│   ├── plots_rms_3subplot/                     ← 20 PNG plot 3-subplot (sinyal, RMS, & klasifikasi)
│   └── plots_trend_spearman/                   ← 20 PNG plot tren regresi RMS, MDF, MNF vs waktu
│
└── tabel_csv/                                  ← Arsip tabel CSV lengkap
    └── detail_rms_per_window/                  ← 20 file CSV nilai RMS dan kelas per window 200 ms
```

---

## 📊 Ringkasan Angka Utama

### 1. Metrik Kualitas Sinyal (Signal-to-Noise Ratio)
- **Jumlah Rekaman Diuji:** 20 file (4 pasien × 5 fase pengukuran).
- **Rata-rata SNR:** **9.55 dB** ($\pm 1.28\text{ dB}$).
- **Median SNR:** **10.00 dB** (9.9989 dB).
- **Rentang SNR:** **6.32 dB** (minimum pada `P13_DATA1`) hingga **10.49 dB** (maksimum pada `P10_DATA3`).
- **Interpretasi:** Seluruh rekaman memiliki SNR positif yang melampaui batas transmisi biopotensial klinis, membuktikan keandalan kombinasi filter band-pass dan notch.

### 2. Matriks Evaluasi Klasifikasi (Confusion Matrix)

| Kondisi | MyoWare Kontraksi (Prediksi = 1) | MyoWare Relaksasi (Prediksi = 0) | Total Ground Truth |
|---|:---:|:---:|:---:|
| **TOFscan Kontraksi (Aktual = 1)** | **$TP = 4$** | **$FN = 3$** | **7 file** |
| **TOFscan Relaksasi (Aktual = 0)** | **$FP = 2$** | **$TN = 11$** | **13 file** |
| **Total Prediksi** | **6 file** | **14 file** | **20 file** |

- **Akurasi (*Accuracy*):** **75.00%** (15 dari 20 rekaman sesuai).
- **Spesifisitas (*Specificity*):** **84.62%** (11 dari 13 rekaman relaksasi terdeteksi akurat tanpa *false alarm*).
- **Presisi (*Precision*):** **66.67%** (4 dari 6 prediksi kontraksi benar).
- **Sensitivitas (*Sensitivity / Recall*):** **57.14%** (4 dari 7 kontraksi terdeteksi).
- **F1-Score:** **61.54%**.

### 3. Hasil Uji Statistik Komparatif Wilcoxon Signed Rank Test

| Parameter Uji | Nilai Statistik | $p\text{-value}$ | Taraf $\alpha$ | Keputusan Statistik | Makna Klinis |
|---|:---:|:---:|:---:|---|---|
| **Klasifikasi MyoWare vs TOFscan** | $W = 6.00$, $Z = 0.0000$ | **$1.0000$** | $0.05$ | **$H_0$ Diterima** ($p > 0.05$) | Tidak ada perbedaan signifikan; **Sensor MyoWare Layak (*Feasible*)** |
| **Korelasi Spearman RMS vs 0** | Median $r = -0.026$ | $0.9405$ | $0.05$ | Tidak Signifikan ($p \ge 0.05$) | Tren aktivitas otot stabil selama pengukuran |
| **Korelasi Spearman MDF vs 0** | Median $r = +0.007$ | $0.8228$ | $0.05$ | Tidak Signifikan ($p \ge 0.05$) | Tidak ada pergeseran spektrum median kelelahan |
| **Korelasi Spearman MNF vs 0** | Median $r = +0.007$ | $0.5016$ | $0.05$ | Tidak Signifikan ($p \ge 0.05$) | Tidak ada pergeseran spektrum rata-rata |
| **RMS-time vs MDF-time** | Uji Pasangan | $0.8228$ | $0.05$ | Tidak Signifikan ($p \ge 0.05$) | Konsistensi antar parameter waktu dan frekuensi |
| **MDF-time vs MNF-time** | Uji Pasangan | $0.3547$ | $0.05$ | Tidak Signifikan ($p \ge 0.05$) | Konsistensi internal parameter domain frekuensi |

### 4. Analisis Kesesuaian Bland-Altman (Murni MATLAB 300 DPI)

Plot Bland-Altman diimplementasikan secara murni dengan MATLAB (`bland_altman.m` / `preprocessing/lima_bland_altman.m`) memuat data CSV dari folder `hasil/`:
- **Dua Variabel yang Dibandingkan:**
  1. **Indeks MyoWare:** $\min\left(\frac{RMS_{\text{maks}}}{RMS_{\text{acuan}}}, 1.0\right)$ (skala proporsi 0.0 – 1.0, dinormalisasi terhadap acuan puncak kontraksi pasien $MVC_{\text{ref}}$ bertaraf tegangan sensor mV).
  2. **Rasio TOFscan:** $\frac{\text{Rasio TOF (\%)}}{100}$ (skala proporsi 0.0 – 1.0, dari monitor standar IDMed TOFscan).
- **Sumbu Plot:**
  - Sumbu X: Rata-rata dua pengukuran = $\frac{\text{Indeks MyoWare} + \text{Rasio TOF}}{2}$ (tanpa satuan).
  - Sumbu Y: Selisih dua pengukuran = $\text{Indeks MyoWare} - \text{Rasio TOF}$ (tanpa satuan).
- **Hasil Parameter Statistik:**
  - **Bias ($\bar{d}$ / Rata-rata Selisih):** **+0,357** (+0.3571)
  - **Simpangan Baku ($s$ / Sample SD, ddof = 1):** **0,433** (0.4326)
  - **Batas Kesesuaian Atas (LoA Hi, $+1.96\text{ SD}$):** **+1,205** (+1.2051)
  - **Batas Kesesuaian Bawah (LoA Lo, $-1.96\text{ SD}$):** **−0,491** (-0.4908)
  - **Titik di Luar Batas Kesesuaian:** Tepat **1 rekaman (5.0%)**, yaitu `P11_ANESTESI` (selisih = $-0.8502$, berada di bawah batas bawah $-0,491$).
  - **Anotasi Titik Terpilih:** Nama rekaman hanya ditampilkan pada titik penting (outlier `P11_ANESTESI` dan 4 rekaman dengan hasil klasifikasi berbeda: `P11_DATA3`, `P12_DATA4`, `P13_DATA2`, `P13_DATA4`) dengan posisi label yang tidak saling bertumpuk. Sebanyak 15 titik lain yang klasifikasinya sesuai dibiarkan bersih tanpa label.
- **Format Tampilan Visual Sesuai Revisi:**
  - Seluruh angka pada sumbu dan label menggunakan format koma desimal (`0,357`, `−0,491`, `1,205`).
  - Judul di dalam gambar ditiadakan agar dapat diberi *caption* langsung pada naskah skripsi.
  - Sumbu plot dilengkapi label keterangan `(tanpa satuan)`.
- **Berkas Hasil:** Tersimpan sebagai `hasil/bland_altman.png` (300 DPI) dan `hasil/bland_altman.csv`.

---

## 🔍 Pengecekan Kesesuaian Angka & $p\text{-value}$

Pengecekan kesesuaian antara hasil komputasi script saat ini dengan dokumen proposal, catatan bimbingan, dan laporan penelitian:

1. **Angka Kesesuaian (Akurasi):**
   - Laporan/Proposal: **75.00%** (15 / 20 Cocok).
   - Hasil Eksekusi Script: **75.00%** (15 / 20 Cocok) $\rightarrow$ **100% SESUAI / COCOK**.
2. **Nilai $p\text{-value}$ Wilcoxon Klasifikasi:**
   - Laporan/Proposal: **$p = 1.0000$** (pendekatan normal) / **$p = 0.6547$** (pendekatan eksak) $> 0.05$.
   - Hasil Eksekusi Script: **$p = 1.0000$**, $W = 6.00$ $\rightarrow$ **100% SESUAI / COCOK**.
3. **Status Hipotesis:**
   - Laporan/Proposal: **$H_0$ Diterima**, Sensor MyoWare Terbukti Layak (*Feasible*).
   - Hasil Eksekusi Script: **$H_0$ Diterima**, Sensor MyoWare Terbukti Layak (*Feasible*) $\rightarrow$ **100% SESUAI / COCOK**.

---

## ⚠️ Keanehan & Fenomena Klinis yang Ditemukan

Analisis mendalam terhadap 5 rekaman yang mengalami diskrepansi (tidak cocok) antara MyoWare dan TOFscan:

```
Rekaman Tidak Cocok (5 File):
├── False Negative (3 File): P11_ANESTESI, P12_DATA4, P13_DATA2  (TOF Kontraksi, MyoWare Relaksasi)
└── False Positive (2 File): P11_DATA3, P13_DATA4                 (TOF Relaksasi, MyoWare Kontraksi)
```

### 1. Distorsi Nilai Acuan Pasien (*Patient-Level Normalization Distortion*)
- **Kasus Pasien 11 (`P11_ANESTESI` vs `P11_DATA3`):**
  - Pada `P11_ANESTESI`, monitor TOF menunjukkan rasio 95% (4/4 kedutan penuh, baseline sadar). Namun, MyoWare memprediksinya sebagai **Relaksasi**.
  - **Penyebab:** Pada file `P11_DATA3` (deep block, TOF 0%), terjadi lonjakan derau mekanis berurutan (34 window bernilai 32–74.45 µV, SNR hanya 6.56 dB). Lonjakan ini menaikkan acuan $RMS_{\text{max}}$ Pasien 11 menjadi **74.45 µV**, sehingga threshold 65% melonjak menjadi **48.39 µV**. Akibatnya, `P11_ANESTESI` yang memiliki nilai RMS normal di rentang 5–7.43 µV tidak mampu menembus threshold tinggi tersebut (False Negative). Sebaliknya, derau di `P11_DATA3` memicu deteksi False Positive.
- **Kasus Pasien 13 (`P13_DATA2` vs `P13_DATA4`):**
  - Acuan Pasien 13 terangkat menjadi **65.39 µV** (threshold 42.50 µV) akibat lonjakan artefak di `P13_DATA4` (mencapai 192.96 µV pada window pertama detik 0.1) serta nilai ekstrem di `P13_DATA1`/`DATA3`. Hal ini menyebabkan respons kedutan nyata pada `P13_DATA2` (rasio TOF 36%, RMS maks 5.48 µV) gagal melampaui threshold 42.50 µV (False Negative). Sementara pada `P13_DATA4`, terdapat 9 window artefak yang menembus threshold sehingga terdeteksi False Positive.

### 2. Respons Kedutan yang Lemah pada Fase Pemulihan Parsial (*Weak Partial Recovery Twitches*)
- Pada fase pemulihan sebagian (*moderate block / partial recovery*) dengan rasio TOF 36%–37% (`P12_DATA4` rasio 37% dan `P13_DATA2` rasio 36%), kedutan otot yang ditimbulkan stimulasi listrik TOFscan masih beramplitudo mikro ($< 7\text{ µV}$).
- Elektroda permukaan MyoWare yang berjarak dari motor end-plate tidak menangkap peningkatan tegangan yang cukup besar dibandingkan derau dasar, sehingga sistem mengklasifikasikannya sebagai Relaksasi.

### 3. Tumpang Tindih (*Overlap*) Distribusi RMS Antar Kelas
- Analisis sebaran nilai RMS logaritmik menunjukkan bahwa median RMS pada kelas Relaksasi (**5.07 ADC/µV**) hampir identik bahkan sedikit lebih tinggi daripada kelas Kontraksi (**4.69 ADC/µV**).
- **Penjelasan Klinis:** Stimulasi TOF hanya berlangsung selama **2 detik** (4 kedutan berfrekuensi 2 Hz) di tengah rekaman kontinu berdurasi 1 hingga 3 menit. Akibatnya, 98% waktu rekaman pada fase kontraksi sejatinya adalah kondisi otot diam (baseline pasif), sehingga nilai RMS rata-rata kedua kelas saling bertumpuk. Klasifikasi bergantung pada ada/tidaknya spike kedutan sesaat yang melampaui ambang batas.

### 4. Artefak Transien Awal Rekaman (Detik 0.0 – 0.3)
- Pada beberapa rekaman (`P12_ANESTESI`, `P13_DATA3`, `P13_DATA4`), ditemukan lonjakan amplitudo tinggi sesaat pada window ke-1 atau ke-2 (detik 0.1–0.3). Hal ini lazim terjadi pada rangkaian analog operasional amplifier (op-amp) saat awal inisialisasi tegangan elektroda atau pelepasan kontak sementara.
- Mekanisme penyaringan nilai $> 100\text{ µV}$ telah berhasil melindungi acuan dasar dari nilai pencilan (*outlier*), namun disarankan menambahkan *guard band* (memotong 0.5 detik awal rekaman) pada implementasi real-time di masa mendatang.

---

## 👥 Tim Peneliti & Pembimbing

- **Peneliti:** Bakhitah Cinta Syahirah (NIM: 235150301111037)
- **Fakultas:** Fakultas Ilmu Komputer, Universitas Brawijaya
- **Repositori:** [GitHub - Cintabcs/gacor_skrip](https://github.com/Cintabcs/gacor_skrip)
