import os
import sys
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether, HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.pdfgen import canvas

class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_decorations(num_pages)
            super().showPage()
        super().save()

    def draw_page_decorations(self, page_count):
        if self._pageNumber == 1:
            return
        
        self.saveState()
        self.setFont("Helvetica", 8)
        self.setFillColor(colors.HexColor("#555555"))
        
        # Running Header
        self.drawString(1.8 * cm, 28.3 * cm, "Panduan Lengkap Kodingan & Uji Wilcoxon — Laporan Skripsi Inut (Inut Cayang Alpin)")
        self.setStrokeColor(colors.HexColor("#D0D7DE"))
        self.setLineWidth(0.5)
        self.line(1.8 * cm, 28.1 * cm, 19.2 * cm, 28.1 * cm)
        
        # Running Footer
        page_text = f"Halaman {self._pageNumber} dari {page_count}"
        self.drawRightString(19.2 * cm, 1.2 * cm, page_text)
        self.drawString(1.8 * cm, 1.2 * cm, "Bakhitah Cinta Syahirah (235150301111037) — FILKOM Universitas Brawijaya")
        self.line(1.8 * cm, 1.5 * cm, 19.2 * cm, 1.5 * cm)
        
        self.restoreState()

def build_pdf():
    pdf_filename = "panduan_lengkap_kodingan_dan_wilcoxon_inut_(inut_cayang_alpin).pdf"
    doc = SimpleDocTemplate(
        pdf_filename,
        pagesize=A4,
        leftMargin=1.8 * cm,
        rightMargin=1.8 * cm,
        topMargin=2.0 * cm,
        bottomMargin=2.0 * cm
    )

    styles = getSampleStyleSheet()

    c_primary = colors.HexColor("#1B365D")    # Deep Navy
    c_secondary = colors.HexColor("#0D828A")  # Medical Teal
    c_accent = colors.HexColor("#C05621")     # Warm Amber / Orange
    c_dark = colors.HexColor("#2D3748")       # Body text
    c_border = colors.HexColor("#CBD5E0")     # Light table border
    c_bg_code = colors.HexColor("#F8FAFC")    # Code background

    title_cover = ParagraphStyle(
        'CoverTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=22,
        leading=27,
        textColor=c_primary,
        alignment=1,
        spaceAfter=12
    )

    subtitle_cover = ParagraphStyle(
        'CoverSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=11,
        leading=15.5,
        textColor=c_secondary,
        alignment=1,
        spaceAfter=20
    )

    h1_style = ParagraphStyle(
        'Header1',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=13,
        leading=17,
        textColor=c_primary,
        spaceBefore=10,
        spaceAfter=6,
        keepWithNext=True
    )

    h2_style = ParagraphStyle(
        'Header2',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10,
        leading=13.5,
        textColor=c_secondary,
        spaceBefore=8,
        spaceAfter=4,
        keepWithNext=True
    )

    body_style = ParagraphStyle(
        'BodyDark',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=12.5,
        textColor=c_dark,
        spaceAfter=4
    )

    callout_style = ParagraphStyle(
        'CalloutText',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.3,
        leading=12.5,
        textColor=colors.HexColor("#1A365D")
    )

    tbl_hdr = ParagraphStyle(
        'TblHdr',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=7.8,
        leading=10.5,
        textColor=colors.white,
        alignment=1
    )

    tbl_cell = ParagraphStyle(
        'TblCell',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=7.5,
        leading=10.5,
        textColor=c_dark
    )

    tbl_code = ParagraphStyle(
        'TblCode',
        parent=styles['Normal'],
        fontName='Courier-Bold',
        fontSize=7.2,
        leading=9.5,
        textColor=colors.HexColor("#805AD5")
    )

    tbl_cell_center = ParagraphStyle(
        'TblCellCenter',
        parent=tbl_cell,
        alignment=1
    )

    story = []

    # =========================================================================
    # COVER / HEADER (PAGE 1)
    # =========================================================================
    story.append(Spacer(1, 1.2 * cm))
    story.append(Paragraph("PANDUAN LENGKAP KODINGAN &amp; EVALUASI UJI WILCOXON", title_cover))
    story.append(HRFlowable(width="70%", thickness=2.5, color=c_accent, spaceBefore=4, spaceAfter=12))
    story.append(Paragraph(
        "<b>Laporan Skripsi Inut (Inut Cayang Alpin)<br/>"
        "<font color='#0D828A'>Bedah Baris Demi Baris Kodingan MATLAB, Evaluasi Ambang Batas 0.65 vs 0.54, "
        "dan Strategi Menjawab Pertanyaan Dosen Penguji</font></b>",
        subtitle_cover
    ))
    story.append(Spacer(1, 0.6 * cm))

    meta_data = [
        [Paragraph("<b>Nama Peneliti (Inut):</b>", tbl_cell), Paragraph("Bakhitah Cinta Syahirah", tbl_cell)],
        [Paragraph("<b>Nomor Induk Mahasiswa (NIM):</b>", tbl_cell), Paragraph("235150301111037", tbl_cell)],
        [Paragraph("<b>Program Studi / Departemen:</b>", tbl_cell), Paragraph("Teknik Komputer / Teknik Informatika", tbl_cell)],
        [Paragraph("<b>Fakultas / Universitas:</b>", tbl_cell), Paragraph("Fakultas Ilmu Komputer (FILKOM) Universitas Brawijaya", tbl_cell)],
        [Paragraph("<b>Judul Skripsi:</b>", tbl_cell), Paragraph("Analisis Komparatif Kelayakan Sensor MyoWare Sebagai Low-Cost Portable EMG untuk Klasifikasi Otot Pasien Intraoperatif Menggunakan Wilcoxon Signed Rank Test", tbl_cell)],
        [Paragraph("<b>Lokasi Pengambilan Data Klinis:</b>", tbl_cell), Paragraph("Kamar Operasi Bedah Sentral, RSUD Dr. Saiful Anwar (RSSA) Malang", tbl_cell)],
        [Paragraph("<b>Instrumen Acuan Medis (Gold Standard):</b>", tbl_cell), Paragraph("IDMed TOFscan (Acceleromyography NMT Monitor)", tbl_cell)],
        [Paragraph("<b>Dataset Pengujian Resmi:</b>", tbl_cell), Paragraph("20 File Utama (_HASIL.csv) — Pasien 10 s.d. 13 (ANESTESI, DATA1 s.d. DATA4)", tbl_cell)],
        [Paragraph("<b>Tujuan Pembuatan Panduan:</b>", tbl_cell), Paragraph("<b>Buku pegangan cepat (cheat sheet) untuk memahami kodingan tiga_windowing_rms.m per baris dan argumentasi ilmiah saat bimbingan / sidang.</b>", tbl_cell)],
    ]
    meta_table = Table(meta_data, colWidths=[5.8 * cm, 11.6 * cm])
    meta_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor("#F8FAFC")),
        ('BOX', (0, 0), (-1, -1), 1.5, c_primary),
        ('INNERGRID', (0, 0), (-1, -1), 0.5, c_border),
        ('PADDING', (0, 0), (-1, -1), 5),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
    ]))
    story.append(meta_table)

    story.append(Spacer(1, 0.8 * cm))

    highlight_box_data = [[
        Paragraph(
            "<b>💡 BUKU PEGANGAN PRIBADI UNTUK INUT:</b><br/>"
            "Panduan ini dirancang khusus agar Inut bisa menguasai setiap detail teknis, rumus matematika, "
            "dan alasan klinis di balik setiap baris kodingan MATLAB. Jika suatu saat Inut lupa atau ingin me-refresh ingatan "
            "sebelum bertemu dosen penguji, cukup buka dokumen ini. Di dalamnya sudah dirangkum: perbandingan Wilcoxon 0.65 vs 0.54, "
            "fungsi baris per baris kodingan, serta bocoran jawaban pertanyaan dosen yang paling sering ditanyakan.",
            callout_style
        )
    ]]
    highlight_box = Table(highlight_box_data, colWidths=[17.4 * cm])
    highlight_box.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor("#EBF8FF")),
        ('BOX', (0, 0), (-1, -1), 1, colors.HexColor("#3182CE")),
        ('PADDING', (0, 0), (-1, -1), 8),
    ]))
    story.append(highlight_box)

    story.append(PageBreak())

    # =========================================================================
    # BAB 1: JADI YANG 0.54 WILCOXON-NYA SESUAIKAH? (PAGE 2)
    # =========================================================================
    story.append(Paragraph("BAB 1: EVALUASI UJI WILCOXON — APAKAH THRESHOLD 0.54 SESUAI?", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_secondary, spaceBefore=2, spaceAfter=8))

    story.append(Paragraph(
        "Pertanyaan utama: <i>'Jadi yang 0.54 Wilcoxon-nya sesuaikah?'</i><br/>"
        "<b>Jawabannya:</b> Secara formal uji statistik matematika Wilcoxon <b>H<sub>0</sub> TETAP DITERIMA</b> "
        "(karena <i>p-value</i> = 0.0654 &gt; 0.05). Namun demikian, <b>SECARA KLINIS DAN AKURASI SISTEM, THRESHOLD 0.54 "
        "TIDAK SESUAI / KURANG TEPAT</b> jika dibandingkan dengan threshold 0.65.",
        body_style
    ))

    story.append(Spacer(1, 0.3 * cm))

    # Table perbandingan 0.65 vs 0.54
    comp_hdr = [Paragraph("<b>Parameter Evaluasi</b>", tbl_hdr), 
                Paragraph("<b>Threshold 0.65 (Proposal Inut)</b>", tbl_hdr), 
                Paragraph("<b>Threshold 0.54 (Variasi Uji)</b>", tbl_hdr),
                Paragraph("<b>Makna Ilmiah &amp; Analisis Klinis</b>", tbl_hdr)]
    
    comp_rows = [
        [
            Paragraph("<b>Akurasi Keseluruhan</b>", tbl_cell),
            Paragraph("<b>75.00%</b> (15/20 Cocok)", tbl_cell_center),
            Paragraph("<b>45.00%</b> (9/20 Cocok)", tbl_cell_center),
            Paragraph("Ambang 0.65 jauh lebih unggul (+30%). Ambang 0.54 salah memprediksi 11 file.", tbl_cell)
        ],
        [
            Paragraph("<b>False Positive (FP)</b><br/><i>Salah Duga Kontraksi</i>", tbl_cell),
            Paragraph("<font color='green'><b>2 File</b></font>", tbl_cell_center),
            Paragraph("<font color='red'><b>9 File</b></font>", tbl_cell_center),
            Paragraph("Pada 0.54 terjadi lonjakan alarm palsu drastis! Pasien lumpuh dikira kontraksi.", tbl_cell)
        ],
        [
            Paragraph("<b>False Negative (FN)</b><br/><i>Kontraksi Tak Terdeteksi</i>", tbl_cell),
            Paragraph("3 File", tbl_cell_center),
            Paragraph("2 File", tbl_cell_center),
            Paragraph("Sensitivitas sedikit naik pada 0.54, namun mengorbankan kepastian relaksasi.", tbl_cell)
        ],
        [
            Paragraph("<b>Spesifisitas</b><br/><i>Deteksi Lumpuh/Relaksasi</i>", tbl_cell),
            Paragraph("<b>84.62%</b> (Tinggi &amp; Handal)", tbl_cell_center),
            Paragraph("<font color='red'><b>30.77%</b> (Sangat Buruk)</font>", tbl_cell_center),
            Paragraph("Ambang 0.54 gagal mengenali kondisi otot lumpuh (hanya 4 dari 13 file benar).", tbl_cell)
        ],
        [
            Paragraph("<b>Sensitivitas</b><br/><i>Deteksi Kedutan Aktif</i>", tbl_cell),
            Paragraph("57.14%", tbl_cell_center),
            Paragraph("71.43%", tbl_cell_center),
            Paragraph("Sensitivitas 0.54 naik semu karena ambang terlalu rendah menyerap derau.", tbl_cell)
        ],
        [
            Paragraph("<b>Statistik Wilcoxon (W)</b>", tbl_cell),
            Paragraph("<b>W = 6.00</b> (Selisih sedikit)", tbl_cell_center),
            Paragraph("<b>W = 54.00</b> (Selisih banyak)", tbl_cell_center),
            Paragraph("W pada 0.65 jauh lebih kecil menunjukkan deviasi antar-alat sangat minimal.", tbl_cell)
        ],
        [
            Paragraph("<b>Nilai p-value Wilcoxon</b>", tbl_cell),
            Paragraph("<font color='green'><b>1.0000</b> (Sangat Aman)</font>", tbl_cell_center),
            Paragraph("<font color='#C05621'><b>0.0654</b> (Sangat Mepet)</font>", tbl_cell_center),
            Paragraph("Keduanya &gt; 0.05, tapi 0.0654 hampir menyentuh batas penolakan hipotesis 0.05.", tbl_cell)
        ],
        [
            Paragraph("<b>Kesimpulan Hipotesis</b>", tbl_cell),
            Paragraph("<b>H<sub>0</sub> Diterima ✅ (Layak)</b>", tbl_cell_center),
            Paragraph("<b>H<sub>0</sub> Diterima (Mepet)</b>", tbl_cell_center),
            Paragraph("<b>Threshold 0.65 terbukti sebagai ambang optimal terbaik intraoperatif.</b>", tbl_cell)
        ],
    ]

    comp_table = Table([comp_hdr] + comp_rows, colWidths=[3.8 * cm, 3.6 * cm, 3.5 * cm, 6.5 * cm])
    comp_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_primary),
        ('BOX', (0, 0), (-1, -1), 1, c_primary),
        ('INNERGRID', (0, 0), (-1, -1), 0.5, c_border),
        ('PADDING', (0, 0), (-1, -1), 4),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#F8FAFC")]),
    ]))
    story.append(comp_table)

    story.append(Spacer(1, 0.4 * cm))

    story.append(Paragraph(
        "<b>Mengapa Ambang 0.54 Menghasilkan False Positive 9 File?</b><br/>"
        "Saat pasien berada dalam kondisi lumpuh total (<i>Deep Block</i>), otot sama sekali tidak menghasilkan potensial aksi. "
        "Namun, elektroda MyoWare tetap menangkap derau lantai dasar (<i>noise floor</i>) sekitar 4–6 &mu;V akibat interferensi "
        "kabel dan alat medis di kamar operasi. Ketika dinormalisasi terhadap acuan pasien (~8–10 &mu;V), derau tersebut "
        "mencapai rasio <b>0.55 – 0.58</b>. Angka ini langsung menembus ambang 0.54 sehingga terdeteksi 'Kontraksi Palsu'! "
        "Sebaliknya, ambang <b>0.65 (65%)</b> secara kokoh berada di atas derau lantai tersebut, sehingga mampu menjaga "
        "spesifisitas tetap tinggi di angka <b>84.62%</b>.",
        body_style
    ))

    story.append(Spacer(1, 0.3 * cm))

    arg_box_data = [[
        Paragraph(
            "<b>🎓 CARA MENJAWAB KE DOSEN TENTANG THRESHOLD 0.54:</b><br/>"
            "<i>'Bapak/Ibu Penguji, pengujian pada threshold 0.54 sengaja kami hadirkan sebagai <b>Analisis Sensitivitas Ambang Batas "
            "(Threshold Sensitivity Analysis)</b>. Ini membuktikan bahwa kami tidak asal memilih angka 0.65. "
            "Dari hasil komparasi, pada threshold 0.54 akurasi anjlok menjadi 45% dan timbul 9 False Positive, sedangkan threshold 0.65 "
            "memberikan akurasi optimal 75% dengan spesifisitas 84.62% dan p-value Wilcoxon 1.0000. Dengan demikian, threshold 0.65 "
            "terbukti secara empiris dan klinis sebagai pilihan ambang batas yang paling aman dan tepat.'</i>",
            callout_style
        )
    ]]
    arg_box = Table(arg_box_data, colWidths=[17.4 * cm])
    arg_box.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor("#FEFCBF")),
        ('BOX', (0, 0), (-1, -1), 1, colors.HexColor("#D69E2E")),
        ('PADDING', (0, 0), (-1, -1), 7),
    ]))
    story.append(arg_box)

    story.append(PageBreak())

    # =========================================================================
    # BAB 2: BEDAH KODINGAN tiga_windowing_rms.m (PAGE 3 & 4)
    # =========================================================================
    story.append(Paragraph("BAB 2: BEDAH KODINGAN MATLAB (tiga_windowing_rms.m) FUNGSI PER BARIS", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_secondary, spaceBefore=2, spaceAfter=8))
    story.append(Paragraph(
        "Di bawah ini adalah penjelasan setiap baris kode MATLAB yang Inut gunakan, disusun secara sistematis "
        "lengkap dengan fungsi ringkasnya dan alasan ilmiah/standar medis jika dosen bertanya.",
        body_style
    ))
    story.append(Spacer(1, 0.15 * cm))

    def make_code_table(rows, col_widths=[4.5 * cm, 6.4 * cm, 6.5 * cm]):
        hdr = [Paragraph("<b>Baris &amp; Potongan Kode</b>", tbl_hdr),
               Paragraph("<b>Arti / Fungsi Ringkas</b>", tbl_hdr),
               Paragraph("<b>Dasar Ilmiah / Jawaban ke Dosen</b>", tbl_hdr)]
        t = Table([hdr] + rows, colWidths=col_widths)
        t.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), c_primary),
            ('BOX', (0, 0), (-1, -1), 1, c_primary),
            ('INNERGRID', (0, 0), (-1, -1), 0.5, c_border),
            ('PADDING', (0, 0), (-1, -1), 3.5),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
            ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, c_bg_code]),
        ]))
        return t

    # Seksi 1: Inisialisasi Parameter
    story.append(Paragraph("Seksi 1: Inisialisasi Parameter &amp; Angka-Angka Kunci (Baris 14–22)", h2_style))
    rows_s1 = [
        [
            Paragraph("<b>Baris 14:</b><br/><code>clear; clc;</code>", tbl_code),
            Paragraph("Menghapus seluruh variabel memori lama dan membersihkan tampilan layar console MATLAB.", tbl_cell),
            Paragraph("Praktik standar komputasi agar tidak terjadi kontaminasi data dari eksekusi sebelumnya.", tbl_cell)
        ],
        [
            Paragraph("<b>Baris 16:</b><br/><code>Fs = 1000;</code>", tbl_code),
            Paragraph("Frekuensi sampling diatur sebesar <b>1000 Hz</b> (1000 data per detik).", tbl_cell),
            Paragraph("<b>Teorema Nyquist-Shannon:</b> Sinyal sEMG otot aktif pada 20–450 Hz (ISEK &amp; De Luca, 2002). Fs minimal = 2 &times; 450 = 900 Hz. Nilai 1000 Hz memberikan resolusi waktu 1 ms yang presisi.", tbl_cell)
        ],
        [
            Paragraph("<b>Baris 17:</b><br/><code>win_ms = 200;</code>", tbl_code),
            Paragraph("Panjang jendela potong (window) sebesar <b>200 ms</b>.", tbl_cell),
            Paragraph("<b>Standar Internasional ISEK &amp; Phinyomark (2012):</b> Sinyal sEMG bersifat <i>quasi-stationary</i> pada 100–250 ms. Rentang 200 ms memberikan estimasi RMS yang stabil dan bebas riak derau.", tbl_cell)
        ],
        [
            Paragraph("<b>Baris 18:</b><br/><code>overlap_pct = 0.5;</code>", tbl_code),
            Paragraph("Pergeseran jendela bertumpuk sebesar <b>50%</b> (geser tiap 100 ms).", tbl_cell),
            Paragraph("Menjaga kontinuitas temporal transisi aktivasi otot agar puncak kontraksi tidak terpotong, sekaligus memberi laju pembaruan (<i>update rate</i>) cepat tiap 100 ms.", tbl_cell)
        ],
        [
            Paragraph("<b>Baris 19:</b><br/><code>threshold = 0.65;</code>", tbl_code),
            Paragraph("Ambang batas klasifikasi sebesar <b>65% (0.65)</b> dari kontraksi acuan.", tbl_cell),
            Paragraph("Rujukan proposal: <b>Sa'diah et al. (2025)</b> &amp; <b>Merbah et al. (2023)</b>. Nilai 65% memisahkan derau lantai istirahat dari potensial aksi kontraksi aktif secara kokoh.", tbl_cell)
        ],
        [
            Paragraph("<b>Baris 21–22:</b><br/><code>win_samples = ...<br/>step_samples = ...</code>", tbl_code),
            Paragraph("Konversi milidetik ke jumlah titik data:<br/>• Window = 200 sampel<br/>• Step = 100 sampel", tbl_cell),
            Paragraph("Rumus: <code>win_samples = round(win_ms * Fs / 1000)</code>. Menyesuaikan dimensi array MATLAB dengan laju cuplik waktu nyata.", tbl_cell)
        ],
    ]
    story.append(make_code_table(rows_s1))
    story.append(Spacer(1, 0.25 * cm))

    # Seksi 2: Pemilihan File Valid
    story.append(Paragraph("Seksi 2: Folder Kerja &amp; Penyaringan File Utama (Baris 24–61)", h2_style))
    rows_s2 = [
        [
            Paragraph("<b>Baris 25–28:</b><br/><code>script_dir = ...</code>", tbl_code),
            Paragraph("Mendeteksi folder tempat script MATLAB berada secara otomatis.", tbl_cell),
            Paragraph("Mencegah error <i>'file not found'</i> saat script dijalankan di komputer atau direktori berbeda.", tbl_cell)
        ],
        [
            Paragraph("<b>Baris 30–36:</b><br/><code>prep_dir = ...<br/>mkdir(out_data)...</code>", tbl_code),
            Paragraph("Menentukan path input/output dan membuat folder output otomatis jika belum ada.", tbl_cell),
            Paragraph("Manajemen direktori otomatis untuk menyimpan CSV hasil ekstraksi dan file grafik PNG.", tbl_cell)
        ],
        [
            Paragraph("<b>Baris 39:</b><br/><code>skip_keywords = {'BACKUP', ... 'COBA'};</code>", tbl_code),
            Paragraph("Daftar kata kunci file uji coba yang harus dilewati/diabaikan.", tbl_cell),
            Paragraph("Di kamar operasi RSSA sempat dilakukan pengetesan elektroda awal. File uji coba harus disaring agar dataset murni data tindakan operasi resmi.", tbl_cell)
        ],
        [
            Paragraph("<b>Baris 45–59:</b><br/><code>for i = 1:length...<br/>contains('_HASIL')</code>", tbl_code),
            Paragraph("Menyaring file dan hanya mengambil file yang memiliki label <code>_HASIL.csv</code>.", tbl_cell),
            Paragraph("Menghasilkan tepat <b>20 file data utama resmi</b> (Pasien 10–13, masing-masing 5 sesi pencatatan berpasangan dengan monitor TOFscan).", tbl_cell)
        ],
    ]
    story.append(make_code_table(rows_s2))
    story.append(Spacer(1, 0.25 * cm))

    story.append(PageBreak())

    # Seksi 3: Ground Truth (PAGE 4)
    story.append(Paragraph("Seksi 3: Kamus Ground Truth Monitor Rumah Sakit TOFscan (Baris 64–88)", h2_style))
    rows_s3 = [
        [
            Paragraph("<b>Baris 64:</b><br/><code>tof_map = containers.Map();</code>", tbl_code),
            Paragraph("Membuat struktur kamus kunci-nilai (<i>hashmap</i>) di MATLAB.", tbl_cell),
            Paragraph("Menghubungkan nama file CSV secara presisi dengan kondisi klinis alat standar emas.", tbl_cell)
        ],
        [
            Paragraph("<b>Baris 65–87:</b><br/><code>tof_map('P10_ANESTESI...') = struct(...)</code>", tbl_code),
            Paragraph("Memasukkan nilai Rasio TOF (%), Status Blokade, dan Label Kelas (Kontraksi/Relaksasi) untuk 20 file.", tbl_cell),
            Paragraph("<b>Dasar Medis Objektif:</b> Diambil langsung dari dokumentasi foto monitor <b>IDMed TOFscan</b> di RSSA:<br/>• TOF 0% (0/4 twitch) &rarr; <b>Deep Block (Relaksasi)</b>.<br/>• TOF &ge; 27–95% &rarr; <b>Recovery/Baseline (Kontraksi)</b>.", tbl_cell)
        ],
    ]
    story.append(make_code_table(rows_s3))
    story.append(Spacer(1, 0.25 * cm))

    # Seksi 4: Tahap 1 - Windowing & RMS
    story.append(Paragraph("Seksi 4: Tahap 1 — Pemotongan Windowing &amp; Perhitungan RMS (Baris 92–126)", h2_style))
    rows_s4 = [
        [
            Paragraph("<b>Baris 99–104:</b><br/><code>for i = 1:n_files<br/>df = readtable(fpath);<br/>sig = df.Preprocessed_EMG;</code>", tbl_code),
            Paragraph("Membaca sinyal tegangan mikrovolt (&mu;V) yang telah difilter Bandpass 20–450 Hz dan Notch 50 Hz.", tbl_cell),
            Paragraph("Menggunakan sinyal yang telah dibersihkan dari noise jala listrik AC PLN dan <i>baseline wander</i>.", tbl_cell)
        ],
        [
            Paragraph("<b>Baris 105:</b><br/><code>n_win = floor(...) + 1;</code>", tbl_code),
            Paragraph("Menghitung jumlah total window yang dapat dibentuk sepanjang durasi rekaman.", tbl_cell),
            Paragraph("Rumus: <code>floor((length(sig) - win_samples) / step_samples) + 1</code>.", tbl_cell)
        ],
        [
            Paragraph("<b>Baris 109–115:</b><br/><code>for w = 1:n_win<br/>...<br/>rms_arr(w) = sqrt(mean(w_data.^2));<br/>t_arr(w) = ...</code>", tbl_code),
            Paragraph("<b>Rumus Inti Ekstraksi Fitur RMS:</b><br/>Mengkuadratkan data jendela, menghitung rata-rata, lalu diakarkuadratkan. Menyimpan titik tengah waktu jendela.", tbl_cell),
            Paragraph("<b>Fisiologi Otot:</b> Sinyal sEMG bernilai bolak-balik (&plusmn;). Jika dirata-rata biasa hasilnya nol. RMS mencerminkan daya/energi listrik yang berbanding lurus dengan jumlah unit motorik yang aktif berdepolarisasi.", tbl_cell)
        ],
        [
            Paragraph("<b>Baris 118–119:</b><br/><code>parts = strsplit(fname, '_');<br/>pid = parts{1};</code>", tbl_code),
            Paragraph("Mengekstrak kode identitas pasien (misalnya <code>'P10'</code>, <code>'P11'</code>) dari nama file.", tbl_cell),
            Paragraph("Dibutuhkan untuk pengelompokan normalisasi berbasis pasien pada Tahap 2.", tbl_cell)
        ],
    ]
    story.append(make_code_table(rows_s4))
    story.append(Spacer(1, 0.25 * cm))

    # Seksi 5: Normalisasi Pasien
    story.append(Paragraph("Seksi 5: Tahap 2 — Normalisasi Berbasis Pasien / MVC (Baris 133–155)", h2_style))
    rows_s5 = [
        [
            Paragraph("<b>Baris 133–134:</b><br/><code>unique_pids = unique(all_pids);<br/>patient_max = Map();</code>", tbl_code),
            Paragraph("Mencari daftar pasien unik untuk dihitung nilai puncak kontraksi acuannya masing-masing.", tbl_cell),
            Paragraph("Setiap manusia memiliki ketebalan kulit, impedansi elektroda, dan kekuatan otot yang berbeda, sehingga acuan harus individual.", tbl_cell)
        ],
        [
            Paragraph("<b>Baris 136–148:</b><br/><code>r_valid = r_c(r_c &lt; 100);<br/>p_max = max(p_max, max(r_valid));</code>", tbl_code),
            Paragraph("Mencari nilai RMS tertinggi pasien saat kontraksi/baseline, sambil membuang lonjakan &gt; 100 &mu;V.", tbl_cell),
            Paragraph("<b>Filter Artifak:</b> Menghilangkan <i>single dropout / cable artifact</i> sesaat agar nilai acuan tidak terdistorsi oleh senggolan fisik kabel.", tbl_cell)
        ],
        [
            Paragraph("<b>Baris 150–152:</b><br/><code>if p_max &lt; 10<br/>    p_max = 10;<br/>end</code>", tbl_code),
            Paragraph("Menetapkan batas bawah acuan minimal sebesar <b>10 &mu;V</b>.", tbl_cell),
            Paragraph("<b>Pengaman Komputasi:</b> Mencegah pembagian dengan nol (<i>division-by-zero</i>) jika terdapat pasien yang seluruh rekamannya berupa relaksasi.", tbl_cell)
        ],
    ]
    story.append(make_code_table(rows_s5))
    story.append(Spacer(1, 0.25 * cm))

    story.append(PageBreak())

    # Seksi 6: Thresholding & Twitch Rule (PAGE 5)
    story.append(Paragraph("Seksi 6: Tahap 3 — Normalisasi, Batas 0.65, &amp; Aturan Kedutan (Baris 175–221)", h2_style))
    rows_s6 = [
        [
            Paragraph("<b>Baris 184–185:</b><br/><code>rms_ref = patient_max(pid);<br/>rms_norm = rms_arr / rms_ref;</code>", tbl_code),
            Paragraph("<b>Normalisasi Skala 0–1:</b> Nilai RMS tiap window dibagi dengan nilai puncak pasien tersebut.", tbl_cell),
            Paragraph("<b>Mencegah Kontraksi Palsu:</b> Saat Deep Block, derau hening (5 &mu;V) dibagi acuan (40 &mu;V) menghasilkan 0.12 (&lt; 0.65 &rarr; Relaksasi murni).", tbl_cell)
        ],
        [
            Paragraph("<b>Baris 188–189:</b><br/><code>labels = repmat({'Relaksasi'}...<br/>labels(rms_norm &gt;= threshold) = {'Kontraksi'};</code>", tbl_code),
            Paragraph("Klasifikasi level window: Jika RMS<sub>norm</sub> &ge; 0.65 &rarr; <b>Kontraksi</b>; jika &lt; 0.65 &rarr; <b>Relaksasi</b>.", tbl_cell),
            Paragraph("Penerapan aturan batas ambang biner pada setiap potongan 200 ms.", tbl_cell)
        ],
        [
            Paragraph("<b>Baris 191–193:</b><br/><code>n_kontr = sum(...);<br/>pct_k = 100 * n_kontr / n_win;</code>", tbl_code),
            Paragraph("Menghitung banyaknya window kontraksi dan persentasenya terhadap total window.", tbl_cell),
            Paragraph("Menyediakan data statistik kuantitatif durasi aktivasi otot pasien.", tbl_cell)
        ],
        [
            Paragraph("<b>Baris 201–205:</b><br/><code>if n_kontr &gt;= 1<br/>    pred_label = 'Kontraksi';<br/>else<br/>    pred_label = 'Relaksasi';<br/>end</code>", tbl_code),
            Paragraph("<b>Logika Keputusan Akhir File (Twitch Rule):</b><br/>Jika ada &ge; 1 window kontraksi &rarr; <b>Kontraksi</b>. Jika nol window &rarr; <b>Relaksasi</b>.", tbl_cell),
            Paragraph("<b>Protokol Fisiologis TOF:</b> Stimulasi TOF hanya berlangsung <b>4 kedutan dalam 2 detik</b> di tengah rekaman 1–3 menit. Adanya respon kedutan sesaat membuktikan otot aktif; lumpuh total ditandai dengan 0 kedutan.", tbl_cell)
        ],
        [
            Paragraph("<b>Baris 208–221:</b><br/><code>if strcmp(pred_label, tof_lbl)<br/>    match_str = 'Cocok';<br/>else ...</code>", tbl_code),
            Paragraph("Membandingkan hasil keputusan MyoWare dengan Ground Truth TOFscan (Cocok / Beda).", tbl_cell),
            Paragraph("Menghasilkan evaluasi kecocokan empiris berpasangan per file untuk analisis Confusion Matrix.", tbl_cell)
        ],
    ]
    story.append(make_code_table(rows_s6))
    story.append(Spacer(1, 0.25 * cm))

    # Seksi 7 & 8: Plotting & Summary
    story.append(Paragraph("Seksi 7 &amp; 8: Visualisasi 3-Subplot &amp; Rekapitulasi Akurasi (Baris 223–291)", h2_style))
    rows_s7 = [
        [
            Paragraph("<b>Baris 224–226:</b><br/><code>writetable(T_detail, ...)</code>", tbl_code),
            Paragraph("Menyimpan rincian waktu, RMS asli, acuan, RMS ternormalisasi, dan kelas ke file CSV.", tbl_cell),
            Paragraph("Transparansi data komputasi per window untuk verifikasi saintifik independen.", tbl_cell)
        ],
        [
            Paragraph("<b>Baris 234–251:</b><br/><code>subplot(3,1,1)...<br/>subplot(3,1,2)...<br/>subplot(3,1,3)...</code>", tbl_code),
            Paragraph("Membuat grafik 3 panel:<br/>1. Sinyal Preprocessed (&mu;V)<br/>2. Nilai RMS per window (&mu;V)<br/>3. RMS Norm vs Ambang 0.65", tbl_cell),
            Paragraph("Visualisasi komprehensif: Menampilkan garis putus-putus merah (ambang 0.65), titik hijau (kontraksi), dan titik merah (relaksasi) sebagai bukti visual.", tbl_cell)
        ],
        [
            Paragraph("<b>Baris 276–284:</b><br/><code>writetable(T_sum, ...)</code>", tbl_code),
            Paragraph("Menyimpan tabel rekapitulasi 20 file ke <code>feature_summary.csv</code>.", tbl_cell),
            Paragraph("Tabel ringkasan ini menjadi input langsung untuk script pengujian statistik Wilcoxon.", tbl_cell)
        ],
        [
            Paragraph("<b>Baris 286–291:</b><br/><code>n_match = sum(strcmp...);<br/>fprintf('Akurasi: %.1f%%')</code>", tbl_code),
            Paragraph("Menghitung dan mencetak persentase kesesuaian sistem di Command Window.", tbl_cell),
            Paragraph("Menghasilkan skor akurasi final: <b>15 dari 20 file Cocok (75.00%)</b>.", tbl_cell)
        ],
    ]
    story.append(make_code_table(rows_s7))
    story.append(Spacer(1, 0.3 * cm))

    story.append(PageBreak())

    # =========================================================================
    # BAB 3: BANK PERTANYAAN SIDANG (PAGE 6)
    # =========================================================================
    story.append(Paragraph("BAB 3: BANK PERTANYAAN SIDANG &amp; BOCORAN JAWABAN ILMIAH", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_secondary, spaceBefore=2, spaceAfter=8))
    story.append(Paragraph(
        "Berikut adalah rangkuman 7 pertanyaan yang paling sering diajukan oleh dosen pembimbing maupun penguji "
        "beserta jawaban ilmiah yang padat, santun, dan meyakinkan untuk Inut pelajari:",
        body_style
    ))
    story.append(Spacer(1, 0.15 * cm))

    qa_list_p6 = [
        (
            "1. Dosen: 'Mbak Cinta, kenapa normalisasinya per pasien (patient_max), bukan per file (rms/max(rms))?'",
            "<b>Jawaban Inut (Kunci Logika Paling Vital):</b><br/>"
            "<i>'Bapak/Ibu Penguji, jika kita menormalisasi per file (rms/max(rms)), akan timbul kecacatan logika saat pasien "
            "berada dalam kondisi lumpuh total (Deep Block). Saat Deep Block, otot tidak berkontraksi dan sinyal yang terekam "
            "hanyalah derau lantai (noise floor) sekitar 4–6 &mu;V. Jika derau 6 &mu;V tersebut dibagi dengan nilai tertingginya "
            "sendiri (6 &mu;V), hasilnya menjadi 1.0 (100%)! Akibatnya, derau hening tersebut akan salah terklasifikasi sebagai "
            "Kontraksi 100%. Oleh karena itu, normalisasi wajib menggunakan nilai acuan puncak kontraksi pasien tersebut saat sadar. "
            "Dengan demikian, saat lumpuh, derau 6 &mu;V dibagi acuan kontraksi 40 &mu;V bernilai 0.15 (15%), yang mana jauh di bawah "
            "ambang 0.65 sehingga sistem dengan tepat mengklasifikasikannya sebagai Relaksasi.'</i>"
        ),
        (
            "2. Dosen: 'Kenapa aturan penentuan file kontraksi menggunakan syarat minimal 1 window (n_kontr &ge; 1)? Kenapa tidak pakai rata-rata persentase 50%?'",
            "<b>Jawaban Inut:</b><br/>"
            "<i>'Aturan ini disesuaikan dengan <b>protokol fisiologis stimulasi TOF (Train-of-Four)</b>. Stimulasi listrik dari "
            "alat rumah sakit hanya berlangsung sangat singkat, yaitu <b>4 kedutan dalam durasi 2 detik</b> di tengah perekaman kontinu "
            "selama 1 hingga 3 menit (600–1800 window). Pasien di kamar operasi tidak sedang mengepal tangan terus-menerus, melainkan "
            "hanya berkedut sesaat akibat dipicu listrik. Maka, respon kontraksi klinis yang sah memang hanya muncul pada beberapa window "
            "singkat saat kedutan itu lewat. Jika pasien lumpuh total, tidak ada satu window pun yang menembus ambang (n_kontr = 0). "
            "Sebaliknya, munculnya window kontraksi (n_kontr &ge; 1) membuktikan adanya kedutan otot aktif.'</i>"
        ),
        (
            "3. Dosen: 'Dari mana dasar pemilihan frekuensi sampling Fs = 1000 Hz?'",
            "<b>Jawaban Inut:</b><br/>"
            "<i>'Berdasarkan <b>Teorema Nyquist-Shannon</b>, frekuensi sampling minimal harus dua kali frekuensi maksimum sinyal "
            "(Fs &ge; 2 &times; f_max). Menurut standar internasional ISEK dan De Luca (2002), spektrum sinyal sEMG manusia berada "
            "pada rentang 20–450 Hz. Dengan f_max = 450 Hz, batas Nyquist teoritis adalah 900 Hz. Nilai 1000 Hz dipilih agar memenuhi "
            "syarat Nyquist dengan margin aman dan menghasilkan interval cuplik 1 ms yang presisi pada mikrokontroler ESP32.'</i>"
        ),
        (
            "4. Dosen: 'Kenapa window-nya 200 ms dan overlap 50%?'",
            "<b>Jawaban Inut:</b><br/>"
            "<i>'Mengacu pada rekomendasi <b>ISEK</b> dan penelitian <b>Phinyomark et al. (2012)</b>, sinyal EMG bersifat quasi-stationary "
            "pada rentang 100–250 ms. Window 200 ms dipilih karena memberikan estimasi statistik RMS yang stabil tanpa fluktuasi derau ekstrem. "
            "Overlap 50% (geser 100 ms) digunakan untuk menjaga kontinuitas temporal agar puncak kedutan tidak terpotong di tepi window, "
            "sekaligus mempercepat laju pembaruan informasi klinis setiap 100 ms.'</i>"
        ),
    ]

    for q, a in qa_list_p6:
        qa_box = [
            [Paragraph(f"<b>{q}</b>", tbl_hdr)],
            [Paragraph(a, tbl_cell)]
        ]
        t_qa = Table(qa_box, colWidths=[17.4 * cm])
        t_qa.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), c_secondary),
            ('BACKGROUND', (0, 1), (-1, 1), colors.HexColor("#F8FAFC")),
            ('BOX', (0, 0), (-1, -1), 1, c_secondary),
            ('PADDING', (0, 0), (-1, -1), 4.5),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ]))
        story.append(t_qa)
        story.append(Spacer(1, 0.2 * cm))

    story.append(PageBreak())

    # =========================================================================
    # BAB 3 (Lanjutan) & BAB 4: 5 POIN EMAS (PAGE 7)
    # =========================================================================
    story.append(Paragraph("BAB 3 (LANJUTAN): BANK PERTANYAAN SIDANG &amp; BOCORAN JAWABAN", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_secondary, spaceBefore=2, spaceAfter=8))

    qa_list_p7 = [
        (
            "5. Dosen: 'Kenapa fitur yang dipilih adalah RMS, bukan Mean atau Variansi?'",
            "<b>Jawaban Inut:</b><br/>"
            "<i>'Sinyal EMG adalah sinyal bolak-balik yang simetris di sekitar garis nol. Jika kita menghitung Mean (rata-rata biasa), "
            "nilainya selalu mendekati nol baik saat otot rileks maupun saat kontraksi. Sedangkan <b>RMS (Root Mean Square)</b> "
            "mengkuadratkan amplitudo sinyal terlebih dahulu, sehingga secara fisik mencerminkan <b>daya dan energi fisiologis</b> "
            "yang berbanding lurus dengan jumlah unit motorik otot yang aktif berdepolarisasi.'</i>"
        ),
        (
            "6. Dosen: 'Apa arti nilai p-value = 1.0000 pada uji Wilcoxon? Apakah sensor MyoWare layak?'",
            "<b>Jawaban Inut:</b><br/>"
            "<i>'Pada taraf signifikansi &alpha; = 0.05, nilai p-value = 1.0000 jauh lebih besar dari 0.05. Ini berarti <b>H<sub>0</sub> diterima</b>, "
            "yang secara statistik membuktikan <b>tidak ada perbedaan signifikan</b> antara klasifikasi sensor MyoWare dan alat medis acuan "
            "IDMed TOFscan. Dengan akurasi 75.00% dan spesifisitas 84.62%, sensor MyoWare terbukti <b>layak (feasible)</b> sebagai perangkat "
            "alternatif portable EMG intraoperatif berbiaya terjangkau.'</i>"
        ),
        (
            "7. Dosen: 'Kenapa threshold 0.65 lebih baik daripada threshold 0.54?'",
            "<b>Jawaban Inut:</b><br/>"
            "<i>'Berdasarkan pengujian komparatif, pada threshold 0.54 akurasi anjlok menjadi 45.00% dan timbul 9 False Positive karena derau lantai "
            "saat Deep Block menembus ambang batas. Spesifisitasnya jatuh ke 30.77% dan p-value mepet di 0.0654. Sedangkan pada threshold 0.65, "
            "akurasi mencapai 75.00%, spesifisitas sangat handal 84.62%, dan p-value sempurna 1.0000. Ini membuktikan ambang 0.65 adalah batas ideal "
            "yang aman bagi keselamatan pasien di kamar operasi.'</i>"
        ),
    ]

    for q, a in qa_list_p7:
        qa_box = [
            [Paragraph(f"<b>{q}</b>", tbl_hdr)],
            [Paragraph(a, tbl_cell)]
        ]
        t_qa = Table(qa_box, colWidths=[17.4 * cm])
        t_qa.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, 0), c_secondary),
            ('BACKGROUND', (0, 1), (-1, 1), colors.HexColor("#F8FAFC")),
            ('BOX', (0, 0), (-1, -1), 1, c_secondary),
            ('PADDING', (0, 0), (-1, -1), 4.5),
            ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ]))
        story.append(t_qa)
        story.append(Spacer(1, 0.25 * cm))

    story.append(Spacer(1, 0.4 * cm))

    story.append(Paragraph("BAB 4: LEMBAR HAFALAN KILAT (5 POIN EMAS)", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_accent, spaceBefore=2, spaceAfter=8))

    cheat_data = [[
        Paragraph(
            "<b>🏆 5 POIN KUNCI YANG HARUS INUT INGAT DI KEPALA SEBELUM MASUK RUANG SIDANG:</b><br/><br/>"
            "<b>1. Keputusan Wilcoxon:</b> Nilai <i>p</i> = 1.0000 &gt; 0.05 &rarr; <b>H<sub>0</sub> Diterima</b> &rarr; Sensor MyoWare dan TOFscan tidak berbeda signifikan (MyoWare Layak).<br/>"
            "<b>2. Tingkat Akurasi &amp; Keamanan:</b> Akurasi = <b>75.00%</b> (15/20 Cocok), Spesifisitas = <b>84.62%</b> (sangat aman mendeteksi kelumpuhan otot tanpa alarm palsu).<br/>"
            "<b>3. Alasan Parameter Kunci:</b> Fs = 1000 Hz (Nyquist frekuensi otot 450 Hz), Window = 200 ms (ISEK quasi-stationary), Overlap = 50% (kontinuitas kedutan).<br/>"
            "<b>4. Keunggulan Ambang 0.65 vs 0.54:</b> Ambang 0.65 aman dari derau dasar kamar operasi. Ambang 0.54 menimbulkan 9 False Positive dan spesifisitas anjlok ke 30.77%.<br/>"
            "<b>5. Kunci Normalisasi Pasien:</b> Normalisasi per pasien mencegah sinyal diam saat Deep Block (4–6 &mu;V) terbagi dirinya sendiri dan menjadi kontraksi palsu 100%.",
            callout_style
        )
    ]]
    cheat_table = Table(cheat_data, colWidths=[17.4 * cm])
    cheat_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor("#F0FFF4")),
        ('BOX', (0, 0), (-1, -1), 1.5, colors.HexColor("#38A169")),
        ('PADDING', (0, 0), (-1, -1), 7.5),
    ]))
    story.append(cheat_table)

    doc.build(story, canvasmaker=NumberedCanvas)
    print(f"PDF Berhasil Dibuat: {pdf_filename}")

if __name__ == "__main__":
    build_pdf()
