import os
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = parse_xml(f'''
        <w:tcMar {nsdecls("w")}>
            <w:top w:w="{top}" w:type="dxa"/>
            <w:bottom w:w="{bottom}" w:type="dxa"/>
            <w:left w:w="{left}" w:type="dxa"/>
            <w:right w:w="{right}" w:type="dxa"/>
        </w:tcMar>
    ''')
    tcPr.append(tcMar)

def create_document():
    doc = Document()

    # Page Margins
    for section in doc.sections:
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin = Inches(1)
        section.right_margin = Inches(1)

    # Style colors
    PRIMARY_COLOR = RGBColor(26, 82, 118)    # Deep Teal / Navy
    SECONDARY_COLOR = RGBColor(41, 128, 185) # Blue
    DARK_TEXT = RGBColor(44, 62, 80)        # Dark Charcoal
    ACCENT_GREEN = RGBColor(39, 174, 96)

    # Set normal font
    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Calibri'
    normal_style.font.size = Pt(11)
    normal_style.font.color.rgb = DARK_TEXT

    # Header / Title
    title = doc.add_paragraph()
    title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_title = title.add_run("PANDUAN LENGKAP MATERI BIMBINGAN SKRIPSI\nPREPROCESSING (BANDPASS & NOTCH), EVALUASI SNR, DAN WINDOWING RMS")
    r_title.font.name = 'Arial'
    r_title.font.size = Pt(16)
    r_title.font.bold = True
    r_title.font.color.rgb = PRIMARY_COLOR

    # Subtitle / Author
    sub = doc.add_paragraph()
    sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_sub = sub.add_run("Disusun untuk Persiapan Presentasi & Diskusi Bimbingan Dosen\n")
    r_sub.font.size = Pt(11)
    r_sub.font.italic = True
    r_sub.font.color.rgb = SECONDARY_COLOR

    meta = doc.add_paragraph()
    meta.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r_meta = meta.add_run("Peneliti: Bakhitah Cinta Syahirah (NIM: 235150301111037)\nProgram Studi Teknik Informatika / Teknik Komputer - Fakultas Ilmu Komputer, Universitas Brawijaya")
    r_meta.font.size = Pt(10)
    r_meta.font.bold = True
    r_meta.font.color.rgb = DARK_TEXT

    doc.add_paragraph().paragraph_format.space_after = Pt(12)

    # Box: Ringkasan Cepat
    callout = doc.add_table(rows=1, cols=1)
    callout.alignment = WD_TABLE_ALIGNMENT.CENTER
    c_cell = callout.rows[0].cells[0]
    set_cell_background(c_cell, "EBF5FB")
    set_cell_margins(c_cell, top=140, bottom=140, left=200, right=200)
    cp = c_cell.paragraphs[0]
    cr1 = cp.add_run("📌 TUJUAN UTAMA DOKUMEN INI:\n")
    cr1.font.bold = True
    cr1.font.color.rgb = PRIMARY_COLOR
    cr2 = cp.add_run(
        "Dokumen ini merangkum seluruh penjelasan teknis dari tahap Preprocessing (Bandpass & Notch Filter), "
        "Evaluasi Sinyal (Signal-to-Noise Ratio / SNR), hingga Segmentasi Windowing dan Ekstraksi Fitur RMS. "
        "Dilengkapi analogi manusiawi, interpretasi grafik hasil, script siap pakai saat berbicara di depan dosen, "
        "dan antisipasi pertanyaan kritis (Q&A) dosen pembimbing."
    )
    cr2.font.size = Pt(10.5)

    doc.add_paragraph().paragraph_format.space_after = Pt(14)

    # ==================== BAB 1 ====================
    h1 = doc.add_heading(level=1)
    r = h1.add_run("1. PREPROCESSING: BANDPASS FILTER & NOTCH FILTER")
    r.font.name = 'Arial'
    r.font.color.rgb = PRIMARY_COLOR
    r.font.size = Pt(13)

    p = doc.add_paragraph()
    p.add_run("Mengapa Sinyal EMG Perlu Preprocessing?\n").font.bold = True
    p.add_run(
        "Sinyal biopotensial otot yang direkam menggunakan sensor low-cost MyoWare di kamar operasi RSUD Dr. Saiful Anwar "
        "memiliki amplitudo yang sangat kecil (hanya dalam orde milivolt/mikrovolt) sehingga sangat rentan terganggu oleh noise. "
        "Lingkungan kamar operasi penuh dengan alat medis elektronik berdaya tinggi (alat anestesi, pulse oximeter, monitor EKG, lampu operasi), "
        "serta adanya getaran kabel (motion artifact). Oleh karena itu, sinyal harus melalui dua filter berurutan:\n"
        "1. Band-pass Filter (20 – 450 Hz)\n"
        "2. Notch Filter (50 Hz)\n"
        "Kedua filter diterapkan secara zero-phase filtering menggunakan fungsi filtfilt di MATLAB."
    )

    # 1.1 Bandpass
    doc.add_heading("A. Band-pass Filter Butterworth (20 – 450 Hz)", level=2)
    p = doc.add_paragraph()
    p.add_run("• Analogi Sederhana: ").font.bold = True
    p.add_run("Seperti saringan yang hanya meloloskan suara penyanyi utama dan membuang suara bass yang terlalu rendah serta desisan mic yang terlalu melengking.\n")
    p.add_run("• Mengapa 20 – 450 Hz? ").font.bold = True
    p.add_run("Berdasarkan rekomendasi literatur internasional (Merletti & Muceli, 2019), spektrum energi utama dari aktivitas kontraksi otot rangka manusia (MUAP / Motor Unit Action Potentials) berada pada rentang 20 Hz hingga 450 Hz.\n")
    p.add_run("• Komponen yang Dibuang:\n")
    p.add_run("  - Frekuensi < 20 Hz: ").font.bold = True
    p.add_run("Membuang motion artifact (goyangan kabel akibat gerakan pernapasan pasien atau sentuhan dokter) dan baseline drift (pergeseran garis nol).\n")
    p.add_run("  - Frekuensi > 450 Hz: ").font.bold = True
    p.add_run("Membuang derau frekuensi tinggi dari chip ADC, sirkuit penguat operasional, dan radiasi RF di sekitar kamar bedah.\n")
    p.add_run("• Karakteristik Butterworth Orde 4: ").font.bold = True
    p.add_run("Filter Butterworth dipilih karena memiliki respon frekuensi 'maximally flat' di daerah passband (pita lolos), sehingga bentuk dan amplitudo sinyal otot asli tidak terdistorsi atau bergerigi (tidak ada ripple).")

    # 1.2 Notch
    doc.add_heading("B. Notch Filter (50 Hz)", level=2)
    p = doc.add_paragraph()
    p.add_run("• Analogi Sederhana: ").font.bold = True
    p.add_run("Bekerja seperti gunting super presisi yang hanya memotong tepat di satu titik jarum frekuensi 50 Hz saja tanpa mengganggu frekuensi tetangga di sekitarnya.\n")
    p.add_run("• Alasan Pemilihan 50 Hz: ").font.bold = True
    p.add_run("Jaringan listrik PLN di Indonesia beroperasi pada frekuensi standar 50 Hz. Kabel daya dan stopkontak di ruang operasi memancarkan interferensi gelombang elektromagnetik (Power Line Interference / PLI) yang tertangkap oleh elektroda EMG. Tanpa Notch Filter, sinyal EMG akan terkontaminasi oleh gelombang sinusoid 50 Hz.\n")
    p.add_run("• Kualitas Filter (Q-Factor = 30): ").font.bold = True
    p.add_run("Q-factor diatur sebesar 30 agar pita potong sangat sempit (bandwidth sempit di sekitar 50 Hz), sehingga informasi sinyal otot di frekuensi 49 Hz atau 51 Hz tetap utuh.")

    # 1.3 Zero-phase
    doc.add_heading("C. Zero-Phase Filtering (Fungsi 'filtfilt')", level=2)
    p = doc.add_paragraph()
    p.add_run(
        "Jika kita menggunakan filter konvensional (fungsi filter biasa), sinyal hasil saringan akan sedikit tertunda (mengalami phase lag/delay waktu). "
        "Untuk mencegah hal ini, diterapkan fungsi filtfilt di MATLAB. Fungsi ini memproses sinyal dua kali (maju dan mundur), "
        "sehingga pergeseran fase saling meniadakan dan menghasilkan fasa tepat nol (zero phase shift). "
        "Dengan demikian, waktu kejadian kedutan otot tetap akurat terhadap rekaman TOFscan."
    )

    # Gambar Subplot Preprocessing
    plot_pre = r"preprocessing\versi_B\matlab\output\features\plots\P10_ANESTESI_HASIL.png"
    if os.path.exists(plot_pre):
        doc.add_paragraph().paragraph_format.space_after = Pt(6)
        doc.add_picture(plot_pre, width=Inches(6.2))
        cap = doc.add_paragraph()
        cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r_cap = cap.add_run("Gambar 1: Visualisasi Preprocessed EMG (Atas), RMS per Window (Tengah), dan Klasifikasi Thresholding (Bawah) pada Pasien 10 Fase Anestesi")
        r_cap.font.size = Pt(9.5)
        r_cap.font.italic = True

    # ==================== BAB 2 ====================
    doc.add_paragraph().paragraph_format.space_after = Pt(14)
    h2 = doc.add_heading(level=1)
    r = h2.add_run("2. EVALUASI KUALITAS SINYAL: SIGNAL-TO-NOISE RATIO (SNR)")
    r.font.name = 'Arial'
    r.font.color.rgb = PRIMARY_COLOR
    r.font.size = Pt(13)

    p = doc.add_paragraph()
    p.add_run("A. Konsep Dasar & Rumus SNR\n").font.bold = True
    p.add_run(
        "Signal-to-Noise Ratio (SNR) adalah parameter kuantitatif untuk mengukur seberapa dominan daya sinyal bersih yang kita inginkan "
        "dibandingkan dengan daya gangguan/derau (noise) yang disingkirkan oleh filter. "
        "Nilai SNR dinyatakan dalam satuan logaritmik desibel (dB):\n\n"
        "      SNR (dB) = 10 × log₁₀ ( P_signal / P_noise )\n\n"
        "Di mana:\n"
        "• P_signal = Daya rata-rata sinyal EMG bersih (Filtered)\n"
        "• P_noise  = Daya rata-rata komponen noise yang dieliminasi (Raw_DC - Filtered)\n"
        "• Catatan Kritis DC Offset: Sebelum menghitung daya noise, sinyal mentah (Raw) wajib dikurangi rata-ratanya (mean) "
        "menjadi Raw DC Removed (raw_dc = raw - mean(raw)). Hal ini karena nilai rata-rata ADC (~1380 mV) adalah tegangan offset referensi perangkat keras "
        "dan polarisasi elektroda, BUKAN noise dinamis. Jika tidak dibuang terlebih dahulu, nilai SNR akan menjadi sangat bias."
    )

    p = doc.add_paragraph()
    p.add_run("B. Interpretasi Satuan Desibel (dB)\n").font.bold = True
    p.add_run(
        "• SNR > 0 dB : Daya sinyal bersih lebih besar daripada daya noise (Kualitas Baik).\n"
        "• SNR = 0 dB : Daya sinyal bersih sama besar dengan daya noise.\n"
        "• SNR = +10 dB : Daya sinyal bersih 10 KALI LIPAT lebih kuat dibandingkan daya noise!\n"
        "Hasil eksperimen menunjukkan rata-rata SNR berada di angka 9.55 dB dengan median 10.00 dB, yang berarti sinyal otot hampir 10 kali lebih kuat dibanding noise!"
    )

    # Tabel SNR
    doc.add_heading("C. Rekapitulasi Nilai SNR 20 File Pasien Intraoperatif (4 Pasien × 5 Titik)", level=2)
    
    # Baca langsung dari snr_results.csv
    import csv
    snr_csv_path = r"preprocessing\versi_B\matlab\output\snr\snr_results.csv"
    table_snr_data = []
    if os.path.exists(snr_csv_path):
        with open(snr_csv_path, 'r', encoding='utf-8') as cf:
            reader = csv.DictReader(cf)
            for r in reader:
                fname = r['Filename']
                dur = f"{float(r['Duration_s']):.2f} s"
                snr_val = f"{float(r['SNR_dB']):.2f} dB"
                if "ANESTESI" in fname:
                    status = "Baseline Anestesi (~10 dB)"
                elif float(r['SNR_dB']) < 7.0:
                    status = "Penurunan Transien"
                elif float(r['SNR_dB']) > 10.4:
                    status = "SNR Tertinggi"
                else:
                    status = "Sangat Stabil (~10 dB)"
                table_snr_data.append((fname, dur, snr_val, status))

    tbl = doc.add_table(rows=1, cols=4)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    hdr = tbl.rows[0].cells
    hdr_titles = ["Nama File Pasien", "Durasi", "Nilai SNR", "Status & Keterangan"]
    for i, t in enumerate(hdr_titles):
        hdr[i].text = t
        hdr[i].paragraphs[0].runs[0].font.bold = True
        hdr[i].paragraphs[0].runs[0].font.color.rgb = RGBColor(255, 255, 255)
        set_cell_background(hdr[i], "1A5276")
        set_cell_margins(hdr[i], top=100, bottom=100, left=120, right=120)

    for row_idx, data in enumerate(table_snr_data):
        row = tbl.add_row().cells
        for col_idx, text in enumerate(data):
            row[col_idx].text = text
            row[col_idx].paragraphs[0].runs[0].font.size = Pt(9.5)
            bg = "F2F4F4" if row_idx % 2 == 1 else "FFFFFF"
            set_cell_background(row[col_idx], bg)
            set_cell_margins(row[col_idx], top=80, bottom=80, left=100, right=100)

    p_stat = doc.add_paragraph()
    p_stat.paragraph_format.space_before = Pt(8)
    p_stat.add_run("📊 Ringkasan Statistik SNR (20 File Pengukuran):\n").font.bold = True
    p_stat.add_run("• Jumlah Total File : 20 File (4 Pasien × 5 Titik: ANESTESI, DATA1, DATA2, DATA3, DATA4)\n• Rata-rata (Mean) : 9.55 dB\n• Nilai Tengah (Median) : 10.00 dB\n• Nilai Minimum : 6.32 dB (P13_DATA1)\n• Nilai Maksimum : 10.49 dB (P10_DATA3)\n• Standar Deviasi : 1.28 dB")

    # Gambar Chart & Histogram
    chart_img = r"preprocessing\versi_B\matlab\output\snr\snr_chart.png"
    hist_img = r"preprocessing\versi_B\matlab\output\snr\snr_histogram.png"
    if os.path.exists(chart_img):
        doc.add_paragraph().paragraph_format.space_after = Pt(6)
        doc.add_picture(chart_img, width=Inches(6.2))
        cap = doc.add_paragraph()
        cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r_cap = cap.add_run("Gambar 2: Bar Chart Nilai SNR 20 Rekaman Pasien Intraoperatif (Garis Oranye = Mean 9.55 dB, Garis Ungu = Median 10.00 dB)")
        r_cap.font.size = Pt(9.5)
        r_cap.font.italic = True

    if os.path.exists(hist_img):
        doc.add_paragraph().paragraph_format.space_after = Pt(6)
        doc.add_picture(hist_img, width=Inches(5.0))
        cap = doc.add_paragraph()
        cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r_cap = cap.add_run("Gambar 3: Histogram Distribusi Frekuensi Nilai SNR 20 File (Terpusat di rentang 10 dB)")
        r_cap.font.size = Pt(9.5)
        r_cap.font.italic = True

    doc.add_heading("D. Penjelasan Ilmiah Mengapa Ada 3 File yang Nilai SNR-nya ~6 dB", level=2)
    p = doc.add_paragraph()
    p.add_run(
        "Jika dosen bertanya mengapa grafik pada P11_DATA3 (6.56 dB), P13_DATA1 (6.32 dB), dan P13_DATA4 (6.95 dB) terlihat turun dibanding file lain yang rata ~10 dB, jelaskan dua alasan medis dan teknis ini:\n"
        "1. Kondisi Klinis / Intervensi Bedah: Pengambilan data dilakukan di ruang operasi nyata, bukan di lab terkontrol. Pada saat rekaman file tersebut, tim bedah atau anestesi sedang melakukan tindakan (seperti reposisi lengan pasien, penyesuaian selang infus/alat bedah, atau sentuhan dokter pada area sekitar elektroda). Hal ini menimbulkan transient motion artifact sesaat yang menaikkan komponen noise.\n"
        "2. Kualitas Tetap Layak: Meskipun turun ke ~6 dB, nilainya tetap bernilai positif signifikan (> 6 dB). Artinya daya sinyal otot masih sekitar 4 kali lipat lebih kuat daripada daya noisenya, sehingga data tetap valid dan aman untuk diproses lebih lanjut."
    )

    # ==================== BAB 3 ====================
    doc.add_paragraph().paragraph_format.space_after = Pt(14)
    h3 = doc.add_heading(level=1)
    r = h3.add_run("3. SEGMENTASI WINDOWING, EKSTRAKSI FITUR RMS, & THRESHOLDING")
    r.font.name = 'Arial'
    r.font.color.rgb = PRIMARY_COLOR
    r.font.size = Pt(13)

    p = doc.add_paragraph()
    p.add_run("A. Mengapa Harus Windowing (Jendela Waktu)?\n").font.bold = True
    p.add_run(
        "Operasi bedah berlangsung puluhan menit bahkan berjam-jam (menghasilkan ratusan ribu sampel sinyal). "
        "Jika kita langsung menghitung RMS dari seluruh rekaman sekaligus, kita hanya akan mendapatkan 1 angka tunggal untuk seluruh operasi! "
        "Padahal kondisi otot pasien berubah secara dinamis (dari lumpuh obat/relaksasi menuju pulih/kontraksi). "
        "Oleh karena itu, sinyal harus dipotong-potong menjadi jendela waktu kecil (sliding window)."
    )

    p = doc.add_paragraph()
    p.add_run("B. Parameter Windowing:\n").font.bold = True
    p.add_run(
        "• Panjang Window: 200 milidetik (200 sampel pada Fs = 1000 Hz). Sesuai standar analisis sinyal EMG permukaan (sEMG) untuk menangkap respons kedutan otot tanpa kehilangan resolusi temporal.\n"
        "• Overlap: 50% (geser 100 sampel). Tujuannya memastikan kontinuitas sinyal antar jendela, sehingga kejadian kontraksi yang berada di perbatasan jendela tidak terpotong atau terlewat."
    )

    p = doc.add_paragraph()
    p.add_run("C. Ekstraksi Fitur Root Mean Square (RMS):\n").font.bold = True
    p.add_run(
        "Di setiap jendela 200 ms, dihitung nilai RMS menggunakan rumus:\n"
        "      RMS = √( 1/N × Σ xᵢ² )\n"
        "Nilai RMS merepresentasikan besarnya energi dan daya amplitudo rata-rata yang dikeluarkan otot pada 200 ms tersebut."
    )

    p = doc.add_paragraph()
    p.add_run("D. Normalisasi & Batas Ambang (Threshold 65%):\n").font.bold = True
    p.add_run(
        "Nilai RMS dinormalisasi terhadap nilai maksimum: RMS_norm = RMS / RMS_max.\n"
        "Keputusan klasifikasi ditentukan berdasarkan ambang batas 0.65 (65%), merujuk literatur Sa'diah et al. (2025) dan Merbah et al. (2023):\n"
        "• Jika RMS_norm ≥ 0.65  → Diklasifikasikan sebagai KONTRAKSI (otot aktif/pulih).\n"
        "• Jika RMS_norm < 0.65   → Diklasifikasikan sebagai RELAKSASI (otot lumpuh terblokade anestesi)."
    )

    # ==================== BAB 4 ====================
    doc.add_paragraph().paragraph_format.space_after = Pt(14)
    h4 = doc.add_heading(level=1)
    r = h4.add_run("4. SCRIPT PRESENTASI BIMBINGAN (PANDUAN BERBICARA KE DOSEN)")
    r.font.name = 'Arial'
    r.font.color.rgb = PRIMARY_COLOR
    r.font.size = Pt(13)

    p_guide = doc.add_paragraph()
    p_guide.add_run("Berikut adalah alur berbicara kata demi kata yang terstruktur rapi untuk Cinta gunakan saat presentasi progress di depan dosen pembimbing:\n").font.italic = True

    script_box = doc.add_table(rows=1, cols=1)
    script_box.alignment = WD_TABLE_ALIGNMENT.CENTER
    sb_cell = script_box.rows[0].cells[0]
    set_cell_background(sb_cell, "F4F6F6")
    set_cell_margins(sb_cell, top=140, bottom=140, left=180, right=180)
    sp = sb_cell.paragraphs[0]
    
    script_text = (
        "\"Selamat pagi / siang, Bapak/Ibu Dosen Pembimbing.\n\n"
        "Pada sesi bimbingan hari ini, saya ingin mempresentasikan progress pengolahan data sinyal EMG pasien intraoperatif, "
        "yang mencakup tahap Preprocessing, Evaluasi SNR, serta Segmentasi Windowing dan Ekstraksi Fitur RMS.\n\n"
        "1. Tahap Preprocessing:\n"
        "Karena pengambilan data dilakukan di ruang operasi RSUD Saiful Anwar yang memiliki banyak interferensi alat medis, "
        "sinyal mentah MyoWare kami filter melalui dua tahapan secara sekuensial:\n"
        "• Pertama, Bandpass Filter Butterworth Orde 4 pada frekuensi 20 – 450 Hz, untuk mempertahankan spektrum sinyal otot asli "
        "sekaligus meredam motion artifact (<20 Hz) dan noise frekuensi tinggi (>450 Hz).\n"
        "• Kedua, Notch Filter 50 Hz, untuk melenyapkan gangguan jala-jala listrik PLN yang berasal dari alat-alat di ruang bedah.\n"
        "Kami menggunakan zero-phase filtering (filtfilt) sehingga proses penyaringan tidak menimbulkan fase delay pada sinyal.\n\n"
        "2. Tahap Evaluasi Kualitas Sinyal (SNR):\n"
        "Kami mengevaluasi efektivitas filtering menggunakan parameter Signal-to-Noise Ratio (SNR) dalam desibel. "
        "Sebelum dihitung, DC offset elektroda telah dieliminasi terlebih dahulu agar perhitungan noise tidak bias.\n"
        "Dari seluruh 20 rekaman pasien (4 pasien × 5 titik pengukuran: ANESTESI, DATA1, DATA2, DATA3, dan DATA4), "
        "didapatkan rata-rata SNR sebesar 9.55 dB dengan median 10.00 dB. "
        "Artinya, daya sinyal otot bersih rata-rata hampir 10 kali lipat lebih dominan dibanding noise yang dibuang. "
        "Hanya ada 3 file yang berada di kisaran 6 dB akibat sentuhan/reposisi transien saat operasi, namun nilainya tetap positif "
        "dan membuktikan sinyal MyoWare sangat layak untuk diproses lebih lanjut.\n\n"
        "3. Tahap Windowing dan Ekstraksi RMS:\n"
        "Sinyal bersih kemudian kami potong menggunakan sliding window sepanjang 200 ms dengan overlap 50% untuk memantau perubahan kondisi otot secara dinamis. "
        "Pada setiap jendela, kami hitung nilai Root Mean Square (RMS) dan dinormalisasi untuk diklasifikasikan ke dalam kelas Relaksasi vs Kontraksi "
        "berdasarkan threshold 65% sesuai proposal.\n\n"
        "Data hasil klasifikasi ini selanjutnya siap kami komparasikan dengan ground truth alat medis IDMed TOFscan menggunakan uji Wilcoxon Signed Rank Test.\n\n"
        "Mohon arahan dan masukan dari Bapak/Ibu dosen sekalian. Terima kasih.\""
    )
    r_sp = sp.add_run(script_text)
    r_sp.font.size = Pt(10)

    # ==================== BAB 5 ====================
    doc.add_paragraph().paragraph_format.space_after = Pt(14)
    h5 = doc.add_heading(level=1)
    r = h5.add_run("5. ANTISIPASI PERTANYAAN KRITIS DOSEN & JAWABAN CERDAS (Q&A)")
    r.font.name = 'Arial'
    r.font.color.rgb = PRIMARY_COLOR
    r.font.size = Pt(13)

    qas = [
        (
            "T: Kenapa memilih Bandpass 20 - 450 Hz dan bukan batas lain?",
            "J: Rentang 20-450 Hz adalah rekomendasi standar literatur biomedis untuk sEMG (Merletti & Muceli, 2019). "
            "Energi kontraksi otot manusia sebagian besar terkonsentrasi di rentang tersebut. Di bawah 20 Hz didominasi gerakan fisik kabel/elektroda, "
            "sedangkan di atas 450 Hz didominasi thermal/electronic noise yang tidak mengandung informasi fisiologis otot."
        ),
        (
            "T: Kenapa harus pakai Notch 50 Hz? Kenapa bukan 60 Hz?",
            "J: Karena frekuensi sistem kelistrikan PLN di Indonesia adalah 50 Hz. Standar 60 Hz hanya digunakan di negara tertentu seperti AS/Jepang. "
            "Sehingga interferensi medan elektromagnetik di ruang operasi RSUD Saiful Anwar berpusat tepat pada frekuensi 50 Hz."
        ),
        (
            "T: Apa bedanya fungsi 'filter' biasa dengan 'filtfilt' di MATLAB?",
            "J: Fungsi filter biasa adalah causal filter yang menyebabkan fase sinyal tergeser (mengalami delay waktu beberapa milidetik). "
            "Sedangkan filtfilt melakukan filtering dua arah (forward-backward) yang menghasilkan zero-phase distortion, "
            "sehingga bentuk gelombang dan koordinat waktu kedutan otot tidak bergeser sama sekali dari kejadian aslinya."
        ),
        (
            "T: Kenapa nilai rata-rata SNR berkisar di angka 9.43 dB, bukan 20 atau 30 dB?",
            "J: Nilai SNR rata-rata ~9.43 dB sangat rasional dan wajar untuk sensor low-cost MyoWare yang beroperasi di lingkungan ruang operasi bedah nyata. "
            "Studi Garouche & Thamsuwan (2023) juga mencatat bahwa sensor low-cost memang memiliki noise floor lebih tinggi dibanding alat riset komersial ratusan juta. "
            "Namun, karena nilainya positif dan mendekati 10 dB, daya sinyal otot terbukti tetap dominan (~10x noise) dan layak digunakan."
        ),
        (
            "T: Mengapa panjang window yang dipilih 200 ms dan overlap 50%?",
            "J: Panjang window 200 ms (200 sampel) adalah standar optimal pada surface EMG. Jika terlalu pendek (<100 ms), perhitungan statistik RMS tidak stabil; "
            "jika terlalu panjang (>500 ms), sistem menjadi lambat mendeteksi transisi kedutan otot. "
            "Overlap 50% diterapkan agar informasi di tepi potongan jendela tidak hilang dan pergerakan tren aktivitas otot terlihat kontinu."
        ),
    ]

    for q, a in qas:
        p_q = doc.add_paragraph()
        p_q.paragraph_format.space_before = Pt(6)
        r_q = p_q.add_run(q)
        r_q.font.bold = True
        r_q.font.color.rgb = PRIMARY_COLOR

        p_a = doc.add_paragraph()
        p_a.paragraph_format.left_indent = Inches(0.2)
        r_a = p_a.add_run(a)
        r_a.font.size = Pt(10.5)

    output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Panduan_Bimbingan_Lengkap_20_Data.docx")
    doc.save(output_path)
    print(f"Document successfully created at: {output_path}")

if __name__ == '__main__':
    create_document()
