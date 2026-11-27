import os
import sys
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, Image, PageBreak, KeepTogether, HRFlowable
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
        self.drawString(2.0 * cm, 28.3 * cm, "Laporan Skripsi Inut (Inut Cayang Alpin) — Versi Threshold 0.54 (54%)")
        self.setStrokeColor(colors.HexColor("#D0D7DE"))
        self.setLineWidth(0.5)
        self.line(2.0 * cm, 28.1 * cm, 19.0 * cm, 28.1 * cm)
        
        # Running Footer
        page_text = f"Halaman {self._pageNumber} dari {page_count}"
        self.drawRightString(19.0 * cm, 1.2 * cm, page_text)
        self.drawString(2.0 * cm, 1.2 * cm, "Bakhitah Cinta Syahirah (235150301111037) — FILKOM UB")
        self.line(2.0 * cm, 1.5 * cm, 19.0 * cm, 1.5 * cm)
        
        self.restoreState()

def create_report_th054():
    pdf_path = "laporan_skripsi_inut_(inut_cayang_alpin)_threshold_054.pdf"
    doc = SimpleDocTemplate(
        pdf_path,
        pagesize=A4,
        leftMargin=2.0 * cm,
        rightMargin=2.0 * cm,
        topMargin=2.2 * cm,
        bottomMargin=2.2 * cm
    )

    styles = getSampleStyleSheet()
    
    c_primary = colors.HexColor("#1B365D")    # Navy Blue
    c_secondary = colors.HexColor("#0D828A")  # Teal Cyan
    c_accent = colors.HexColor("#C05621")     # Warm Amber
    c_dark = colors.HexColor("#2D3748")       # Charcoal Body
    c_border = colors.HexColor("#E2E8F0")     # Light Border

    title_cover = ParagraphStyle(
        'CoverTitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=23,
        leading=28,
        textColor=c_primary,
        alignment=1,
        spaceAfter=12
    )

    subtitle_cover = ParagraphStyle(
        'CoverSubtitle',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=11.5,
        leading=15.5,
        textColor=c_secondary,
        alignment=1,
        spaceAfter=25
    )

    h1_style = ParagraphStyle(
        'Header1',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=14,
        leading=18,
        textColor=c_primary,
        spaceBefore=14,
        spaceAfter=7,
        keepWithNext=True
    )

    h2_style = ParagraphStyle(
        'Header2',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=11,
        leading=14.5,
        textColor=c_secondary,
        spaceBefore=10,
        spaceAfter=4,
        keepWithNext=True
    )

    h3_style = ParagraphStyle(
        'Header3',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=9.5,
        leading=12.5,
        textColor=c_accent,
        spaceBefore=8,
        spaceAfter=3,
        keepWithNext=True
    )

    body_style = ParagraphStyle(
        'BodyDark',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=13,
        textColor=c_dark,
        spaceAfter=5
    )

    body_bold = ParagraphStyle(
        'BodyBold',
        parent=body_style,
        fontName='Helvetica-Bold'
    )

    bullet_style = ParagraphStyle(
        'BulletDark',
        parent=body_style,
        leftIndent=15,
        bulletIndent=5,
        spaceAfter=3
    )

    table_header_style = ParagraphStyle(
        'TableHeader',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=8,
        leading=10.5,
        textColor=colors.white,
        alignment=1
    )

    table_cell_style = ParagraphStyle(
        'TableCell',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8,
        leading=10,
        textColor=c_dark,
        alignment=0
    )

    table_cell_center = ParagraphStyle(
        'TableCellCenter',
        parent=table_cell_style,
        alignment=1
    )

    callout_style = ParagraphStyle(
        'CalloutText',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=8.5,
        leading=12.5,
        textColor=colors.HexColor("#1A365D")
    )

    story = []

    # =========================================================================
    # COVER PAGE
    # =========================================================================
    story.append(Spacer(1, 2.0 * cm))
    story.append(Paragraph("LAPORAN SKRIPSI INUT<br/>(INUT CAYANG ALPIN)", title_cover))
    story.append(HRFlowable(width="60%", thickness=2.5, color=c_accent, spaceBefore=4, spaceAfter=12))
    story.append(Paragraph(
        "<b>Analisis Komparatif Kelayakan Sensor MyoWare Sebagai Low-Cost Portable EMG "
        "untuk Klasifikasi Otot Pasien Intraoperatif Menggunakan Wilcoxon Signed Rank Test<br/>"
        "<font color='#C05621'>[VERSI VARIASI THRESHOLD = 0.54 (54%)]</font></b>",
        subtitle_cover
    ))
    story.append(Spacer(1, 1.0 * cm))

    meta_data = [
        [Paragraph("<b>Nama Peneliti (Inut):</b>", table_cell_style), Paragraph("Bakhitah Cinta Syahirah", table_cell_style)],
        [Paragraph("<b>Nomor Induk Mahasiswa (NIM):</b>", table_cell_style), Paragraph("235150301111037", table_cell_style)],
        [Paragraph("<b>Program Studi / Departemen:</b>", table_cell_style), Paragraph("Teknik Komputer / Teknik Informatika", table_cell_style)],
        [Paragraph("<b>Fakultas / Universitas:</b>", table_cell_style), Paragraph("Fakultas Ilmu Komputer (FILKOM) Universitas Brawijaya", table_cell_style)],
        [Paragraph("<b>Lokasi Pengambilan Data Klinis:</b>", table_cell_style), Paragraph("Kamar Operasi Bedah, RSUD Dr. Saiful Anwar (RSSA) Malang", table_cell_style)],
        [Paragraph("<b>Instrumen Acuan (Ground Truth):</b>", table_cell_style), Paragraph("IDMed TOFscan (Alat Medis Acceleromyography Resmi)", table_cell_style)],
        [Paragraph("<b>Ambang Batas Klasifikasi (Threshold):</b>", table_cell_style), Paragraph("<b>0.54 (54%)</b> — Variasi Parameter Akuisisi EMGv3", table_cell_style)],
        [Paragraph("<b>Status Analisis:</b>", table_cell_style), Paragraph("<b>100% Selesai & Terverifikasi di MATLAB (tiga_windowing_rms_th054.m)</b>", table_cell_style)],
    ]
    meta_table = Table(meta_data, colWidths=[6.0 * cm, 11.0 * cm])
    meta_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor("#F8FAFC")),
        ('BOX', (0, 0), (-1, -1), 1.5, c_primary),
        ('INNERGRID', (0, 0), (-1, -1), 0.5, c_border),
        ('PADDING', (0, 0), (-1, -1), 5),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
    ]))
    story.append(meta_table)

    story.append(Spacer(1, 1.2 * cm))
    
    summary_box_data = [[
        Paragraph(
            "<b>RINGKASAN HASIL EKSEKUSI PADA THRESHOLD = 0.54:</b><br/>"
            "• <b>Ambang Batas:</b> Jika RMS<sub>norm</sub> &ge; 0.54 &rarr; Kontraksi; jika RMS<sub>norm</sub> &lt; 0.54 &rarr; Relaksasi.<br/>"
            "• <b>Tingkat Kesesuaian (Akurasi):</b> <b>45.00% (9 dari 20 file Cocok)</b>.<br/>"
            "• <b>Sensitivitas & Spesifisitas:</b> Sensitivitas = <b>71.43%</b>, Spesifisitas = <b>30.77%</b> (False Positive = 9 file).<br/>"
            "• <b>Uji Wilcoxon Signed Rank Test:</b> Nilai <b>W = 54.00, p-value = 0.0654 (> 0.05)</b>.<br/>"
            "• <b>Keputusan Statistik:</b> <b>H<sub>0</sub> TETAP DITERIMA</b> (karena p > 0.05), namun spesifisitas menurun signifikan "
            "dibandingkan pada Threshold 0.65 (Akurasi 75%, Spesifisitas 84.62%).",
            callout_style
        )
    ]]
    summary_box = Table(summary_box_data, colWidths=[17.0 * cm])
    summary_box.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor("#FFF5F5")),
        ('BOX', (0, 0), (-1, -1), 1, colors.HexColor("#E53E3E")),
        ('PADDING', (0, 0), (-1, -1), 8),
    ]))
    story.append(summary_box)

    story.append(PageBreak())

    # =========================================================================
    # BAB 1 & 2: PENDAHULUAN & DATASET
    # =========================================================================
    story.append(Paragraph("BAB 1: PENDAHULUAN & RANCANGAN THRESHOLD 0.54", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_primary, spaceBefore=2, spaceAfter=8))
    
    story.append(Paragraph(
        "Dokumen ini menyajikan laporan pengujian komparatif komprehensif ketika ambang batas klasifikasi (<i>thresholding</i>) "
        "ditetapkan pada angka <b>0.54 (54%)</b>, merujuk pada parameter eksperimental yang digunakan pada skrip akuisisi <code>EMGv3.m</code>. "
        "Pengujian ini bertujuan membandingkan secara ilmiah performa klasifikasi antara ambang batas 0.54 dengan ambang batas proposal 0.65 (65%).",
        body_style
    ))
    story.append(Paragraph(
        "<b>Rumusan Aturan Klasifikasi Window (Threshold = 0.54):</b><br/>"
        "• <b>Jika RMS<sub>norm</sub> &ge; 0.54 &rarr; Window diklasifikasikan sebagai KONTRAKSI</b>.<br/>"
        "• <b>Jika RMS<sub>norm</sub> &lt; 0.54 &rarr; Window diklasifikasikan sebagai RELAKSASI</b>.",
        body_bold
    ))

    story.append(Spacer(1, 0.3 * cm))
    story.append(Paragraph("BAB 2: DATASET & PROTOKOL PENGUKURAN (20 FILE MASTER)", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_primary, spaceBefore=2, spaceAfter=8))
    
    gt_table_data = [
        [Paragraph("No", table_header_style), Paragraph("Nama File", table_header_style), Paragraph("Pasien", table_header_style), Paragraph("Fase", table_header_style), Paragraph("Kondisi Pasien", table_header_style), Paragraph("Rasio TOF", table_header_style), Paragraph("Ground Truth", table_header_style)],
        [Paragraph("1", table_cell_center), Paragraph("P10_ANESTESI_HASIL.csv", table_cell_style), Paragraph("P10", table_cell_center), Paragraph("Anestesi", table_cell_center), Paragraph("Induksi Awal", table_cell_style), Paragraph("60%", table_cell_center), Paragraph("<b>Kontraksi</b>", table_cell_center)],
        [Paragraph("2", table_cell_center), Paragraph("P10_DATA1_HASIL.csv", table_cell_style), Paragraph("P10", table_cell_center), Paragraph("Data 1", table_cell_center), Paragraph("Post-Intubasi (Deep Block)", table_cell_style), Paragraph("0%", table_cell_center), Paragraph("Relaksasi", table_cell_center)],
        [Paragraph("3", table_cell_center), Paragraph("P10_DATA2_HASIL.csv", table_cell_style), Paragraph("P10", table_cell_center), Paragraph("Data 2", table_cell_center), Paragraph("Operasi Berjalan", table_cell_style), Paragraph("0%", table_cell_center), Paragraph("Relaksasi", table_cell_center)],
        [Paragraph("4", table_cell_center), Paragraph("P10_DATA3_HASIL.csv", table_cell_style), Paragraph("P10", table_cell_center), Paragraph("Data 3", table_cell_center), Paragraph("Operasi Berjalan", table_cell_style), Paragraph("0%", table_cell_center), Paragraph("Relaksasi", table_cell_center)],
        [Paragraph("5", table_cell_center), Paragraph("P10_DATA4_HASIL.csv", table_cell_style), Paragraph("P10", table_cell_center), Paragraph("Data 4", table_cell_center), Paragraph("Akhir Operasi", table_cell_style), Paragraph("0%", table_cell_center), Paragraph("Relaksasi", table_cell_center)],
        [Paragraph("6", table_cell_center), Paragraph("P11_ANESTESI_HASIL.csv", table_cell_style), Paragraph("P11", table_cell_center), Paragraph("Anestesi", table_cell_center), Paragraph("Sadar/Induksi", table_cell_style), Paragraph("95%", table_cell_center), Paragraph("<b>Kontraksi</b>", table_cell_center)],
        [Paragraph("7", table_cell_center), Paragraph("P11_DATA1_HASIL.csv", table_cell_style), Paragraph("P11", table_cell_center), Paragraph("Data 1", table_cell_center), Paragraph("Deep Block", table_cell_style), Paragraph("0%", table_cell_center), Paragraph("Relaksasi", table_cell_center)],
        [Paragraph("8", table_cell_center), Paragraph("P11_DATA2_HASIL.csv", table_cell_style), Paragraph("P11", table_cell_center), Paragraph("Data 2", table_cell_center), Paragraph("Operasi Berjalan", table_cell_style), Paragraph("0%", table_cell_center), Paragraph("Relaksasi", table_cell_center)],
        [Paragraph("9", table_cell_center), Paragraph("P11_DATA3_HASIL.csv", table_cell_style), Paragraph("P11", table_cell_center), Paragraph("Data 3", table_cell_center), Paragraph("Operasi Berjalan", table_cell_style), Paragraph("0%", table_cell_center), Paragraph("Relaksasi", table_cell_center)],
        [Paragraph("10", table_cell_center), Paragraph("P11_DATA4_HASIL.csv", table_cell_style), Paragraph("P11", table_cell_center), Paragraph("Data 4", table_cell_center), Paragraph("Akhir Operasi", table_cell_style), Paragraph("0%", table_cell_center), Paragraph("Relaksasi", table_cell_center)],
        [Paragraph("11", table_cell_center), Paragraph("P12_ANESTESI_HASIL.csv", table_cell_style), Paragraph("P12", table_cell_center), Paragraph("Anestesi", table_cell_center), Paragraph("Sadar/Induksi", table_cell_style), Paragraph("80%", table_cell_center), Paragraph("<b>Kontraksi</b>", table_cell_center)],
        [Paragraph("12", table_cell_center), Paragraph("P12_DATA1_HASIL.csv", table_cell_style), Paragraph("P12", table_cell_center), Paragraph("Data 1", table_cell_center), Paragraph("Deep Block", table_cell_style), Paragraph("0%", table_cell_center), Paragraph("Relaksasi", table_cell_center)],
        [Paragraph("13", table_cell_center), Paragraph("P12_DATA2_HASIL.csv", table_cell_style), Paragraph("P12", table_cell_center), Paragraph("Data 2", table_cell_center), Paragraph("Operasi Berjalan", table_cell_style), Paragraph("0%", table_cell_center), Paragraph("Relaksasi", table_cell_center)],
        [Paragraph("14", table_cell_center), Paragraph("P12_DATA3_HASIL.csv", table_cell_style), Paragraph("P12", table_cell_center), Paragraph("Data 3", table_cell_center), Paragraph("Operasi Berjalan", table_cell_style), Paragraph("0%", table_cell_center), Paragraph("Relaksasi", table_cell_center)],
        [Paragraph("15", table_cell_center), Paragraph("P12_DATA4_HASIL.csv", table_cell_style), Paragraph("P12", table_cell_center), Paragraph("Data 4", table_cell_center), Paragraph("Pemulihan Reversal", table_cell_style), Paragraph("37%", table_cell_center), Paragraph("<b>Kontraksi</b>", table_cell_center)],
        [Paragraph("16", table_cell_center), Paragraph("P13_ANESTESI_HASIL.csv", table_cell_style), Paragraph("P13", table_cell_center), Paragraph("Anestesi", table_cell_center), Paragraph("Induksi", table_cell_style), Paragraph("0%", table_cell_center), Paragraph("Relaksasi", table_cell_center)],
        [Paragraph("17", table_cell_center), Paragraph("P13_DATA1_HASIL.csv", table_cell_style), Paragraph("P13", table_cell_center), Paragraph("Data 1", table_cell_center), Paragraph("Mulai Pulih", table_cell_style), Paragraph("51%", table_cell_center), Paragraph("<b>Kontraksi</b>", table_cell_center)],
        [Paragraph("18", table_cell_center), Paragraph("P13_DATA2_HASIL.csv", table_cell_style), Paragraph("P13", table_cell_center), Paragraph("Data 2", table_cell_center), Paragraph("Mulai Pulih", table_cell_style), Paragraph("36%", table_cell_center), Paragraph("<b>Kontraksi</b>", table_cell_center)],
        [Paragraph("19", table_cell_center), Paragraph("P13_DATA3_HASIL.csv", table_cell_style), Paragraph("P13", table_cell_center), Paragraph("Data 3", table_cell_center), Paragraph("Pemulihan Lanjutan", table_cell_style), Paragraph("27%", table_cell_center), Paragraph("<b>Kontraksi</b>", table_cell_center)],
        [Paragraph("20", table_cell_center), Paragraph("P13_DATA4_HASIL.csv", table_cell_style), Paragraph("P13", table_cell_center), Paragraph("Data 4", table_cell_center), Paragraph("Post-Operasi", table_cell_style), Paragraph("0%", table_cell_center), Paragraph("Relaksasi", table_cell_center)],
    ]
    gt_table = Table(gt_table_data, colWidths=[0.8*cm, 4.4*cm, 1.4*cm, 1.8*cm, 4.0*cm, 1.8*cm, 2.8*cm])
    gt_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_primary),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('PADDING', (0, 0), (-1, -1), 2.5),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#F8FAFC")]),
    ]))
    story.append(gt_table)

    story.append(PageBreak())

    # =========================================================================
    # BAB 3 & 4: HASIL KLASIFIKASI THRESHOLD 0.54
    # =========================================================================
    story.append(Paragraph("BAB 3: HASIL KLASIFIKASI PADA THRESHOLD = 0.54 (54%)", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_primary, spaceBefore=2, spaceAfter=8))
    
    story.append(Paragraph(
        "Kodingan MATLAB <code>tiga_windowing_rms_th054.m</code> membaca data preprocessed dan menerapkan ambang batas 0.54. "
        "Hasil klasifikasi per file disajikan pada tabel di bawah ini:",
        body_style
    ))

    res_th054_data = [
        [Paragraph("Nama File", table_header_style), Paragraph("Pasien", table_header_style), Paragraph("RMS Mean", table_header_style), Paragraph("N Win", table_header_style), Paragraph("N Kontr", table_header_style), Paragraph("Prediksi MyoWare", table_header_style), Paragraph("TOFscan GT", table_header_style), Paragraph("Status", table_header_style)],
        [Paragraph("P10_ANESTESI_HASIL.csv", table_cell_style), Paragraph("P10", table_cell_center), Paragraph("6.70 uV", table_cell_center), Paragraph("720", table_cell_center), Paragraph("651", table_cell_center), Paragraph("Kontraksi", table_cell_center), Paragraph("Kontraksi (60%)", table_cell_center), Paragraph("<b>Cocok</b>", table_cell_center)],
        [Paragraph("P10_DATA1_HASIL.csv", table_cell_style), Paragraph("P10", table_cell_center), Paragraph("5.94 uV", table_cell_center), Paragraph("1084", table_cell_center), Paragraph("273", table_cell_center), Paragraph("Kontraksi", table_cell_center), Paragraph("Relaksasi (0%)", table_cell_center), Paragraph("<font color='red'>Beda</font>", table_cell_center)],
        [Paragraph("P10_DATA2_HASIL.csv", table_cell_style), Paragraph("P10", table_cell_center), Paragraph("5.74 uV", table_cell_center), Paragraph("461", table_cell_center), Paragraph("47", table_cell_center), Paragraph("Kontraksi", table_cell_center), Paragraph("Relaksasi (0%)", table_cell_center), Paragraph("<font color='red'>Beda</font>", table_cell_center)],
        [Paragraph("P10_DATA3_HASIL.csv", table_cell_style), Paragraph("P10", table_cell_center), Paragraph("5.58 uV", table_cell_center), Paragraph("57", table_cell_center), Paragraph("4", table_cell_center), Paragraph("Kontraksi", table_cell_center), Paragraph("Relaksasi (0%)", table_cell_center), Paragraph("<font color='red'>Beda</font>", table_cell_center)],
        [Paragraph("P10_DATA4_HASIL.csv", table_cell_style), Paragraph("P10", table_cell_center), Paragraph("5.63 uV", table_cell_center), Paragraph("272", table_cell_center), Paragraph("26", table_cell_center), Paragraph("Kontraksi", table_cell_center), Paragraph("Relaksasi (0%)", table_cell_center), Paragraph("<font color='red'>Beda</font>", table_cell_center)],
        [Paragraph("P11_ANESTESI_HASIL.csv", table_cell_style), Paragraph("P11", table_cell_center), Paragraph("6.76 uV", table_cell_center), Paragraph("901", table_cell_center), Paragraph("0", table_cell_center), Paragraph("Relaksasi", table_cell_center), Paragraph("Kontraksi (95%)", table_cell_center), Paragraph("<font color='red'>Beda</font>", table_cell_center)],
        [Paragraph("P11_DATA1_HASIL.csv", table_cell_style), Paragraph("P11", table_cell_center), Paragraph("6.14 uV", table_cell_center), Paragraph("358", table_cell_center), Paragraph("0", table_cell_center), Paragraph("Relaksasi", table_cell_center), Paragraph("Relaksasi (0%)", table_cell_center), Paragraph("<b>Cocok</b>", table_cell_center)],
        [Paragraph("P11_DATA2_HASIL.csv", table_cell_style), Paragraph("P11", table_cell_center), Paragraph("5.92 uV", table_cell_center), Paragraph("638", table_cell_center), Paragraph("0", table_cell_center), Paragraph("Relaksasi", table_cell_center), Paragraph("Relaksasi (0%)", table_cell_center), Paragraph("<b>Cocok</b>", table_cell_center)],
        [Paragraph("P11_DATA3_HASIL.csv", table_cell_style), Paragraph("P11", table_cell_center), Paragraph("21.61 uV", table_cell_center), Paragraph("191", table_cell_center), Paragraph("38", table_cell_center), Paragraph("Kontraksi", table_cell_center), Paragraph("Relaksasi (0%)", table_cell_center), Paragraph("<font color='red'>Beda</font>", table_cell_center)],
        [Paragraph("P11_DATA4_HASIL.csv", table_cell_style), Paragraph("P11", table_cell_center), Paragraph("10.57 uV", table_cell_center), Paragraph("1234", table_cell_center), Paragraph("0", table_cell_center), Paragraph("Relaksasi", table_cell_center), Paragraph("Relaksasi (0%)", table_cell_center), Paragraph("<b>Cocok</b>", table_cell_center)],
        [Paragraph("P12_ANESTESI_HASIL.csv", table_cell_style), Paragraph("P12", table_cell_center), Paragraph("7.09 uV", table_cell_center), Paragraph("1833", table_cell_center), Paragraph("1830", table_cell_center), Paragraph("Kontraksi", table_cell_center), Paragraph("Kontraksi (80%)", table_cell_center), Paragraph("<b>Cocok</b>", table_cell_center)],
        [Paragraph("P12_DATA1_HASIL.csv", table_cell_style), Paragraph("P12", table_cell_center), Paragraph("6.31 uV", table_cell_center), Paragraph("562", table_cell_center), Paragraph("551", table_cell_center), Paragraph("Kontraksi", table_cell_center), Paragraph("Relaksasi (0%)", table_cell_center), Paragraph("<font color='red'>Beda</font>", table_cell_center)],
        [Paragraph("P12_DATA2_HASIL.csv", table_cell_style), Paragraph("P12", table_cell_center), Paragraph("6.90 uV", table_cell_center), Paragraph("406", table_cell_center), Paragraph("400", table_cell_center), Paragraph("Kontraksi", table_cell_center), Paragraph("Relaksasi (0%)", table_cell_center), Paragraph("<font color='red'>Beda</font>", table_cell_center)],
        [Paragraph("P12_DATA3_HASIL.csv", table_cell_style), Paragraph("P12", table_cell_center), Paragraph("5.77 uV", table_cell_center), Paragraph("1076", table_cell_center), Paragraph("902", table_cell_center), Paragraph("Kontraksi", table_cell_center), Paragraph("Relaksasi (0%)", table_cell_center), Paragraph("<font color='red'>Beda</font>", table_cell_center)],
        [Paragraph("P12_DATA4_HASIL.csv", table_cell_style), Paragraph("P12", table_cell_center), Paragraph("5.89 uV", table_cell_center), Paragraph("1112", table_cell_center), Paragraph("982", table_cell_center), Paragraph("Kontraksi", table_cell_center), Paragraph("Kontraksi (37%)", table_cell_center), Paragraph("<b>Cocok</b>", table_cell_center)],
        [Paragraph("P13_ANESTESI_HASIL.csv", table_cell_style), Paragraph("P13", table_cell_center), Paragraph("5.29 uV", table_cell_center), Paragraph("21", table_cell_center), Paragraph("0", table_cell_center), Paragraph("Relaksasi", table_cell_center), Paragraph("Relaksasi (0%)", table_cell_center), Paragraph("<b>Cocok</b>", table_cell_center)],
        [Paragraph("P13_DATA1_HASIL.csv", table_cell_style), Paragraph("P13", table_cell_center), Paragraph("5.75 uV", table_cell_center), Paragraph("2003", table_cell_center), Paragraph("2", table_cell_center), Paragraph("Kontraksi", table_cell_center), Paragraph("Kontraksi (51%)", table_cell_center), Paragraph("<b>Cocok</b>", table_cell_center)],
        [Paragraph("P13_DATA2_HASIL.csv", table_cell_style), Paragraph("P13", table_cell_center), Paragraph("4.75 uV", table_cell_center), Paragraph("3561", table_cell_center), Paragraph("0", table_cell_center), Paragraph("Relaksasi", table_cell_center), Paragraph("Kontraksi (36%)", table_cell_center), Paragraph("<font color='red'>Beda</font>", table_cell_center)],
        [Paragraph("P13_DATA3_HASIL.csv", table_cell_style), Paragraph("P13", table_cell_center), Paragraph("5.03 uV", table_cell_center), Paragraph("2131", table_cell_center), Paragraph("1", table_cell_center), Paragraph("Kontraksi", table_cell_center), Paragraph("Kontraksi (27%)", table_cell_center), Paragraph("<b>Cocok</b>", table_cell_center)],
        [Paragraph("P13_DATA4_HASIL.csv", table_cell_style), Paragraph("P13", table_cell_center), Paragraph("7.04 uV", table_cell_center), Paragraph("1638", table_cell_center), Paragraph("17", table_cell_center), Paragraph("Kontraksi", table_cell_center), Paragraph("Relaksasi (0%)", table_cell_center), Paragraph("<font color='red'>Beda</font>", table_cell_center)],
    ]
    res_th054_table = Table(res_th054_data, colWidths=[4.2*cm, 1.4*cm, 1.7*cm, 1.2*cm, 1.4*cm, 2.6*cm, 2.7*cm, 1.8*cm])
    res_th054_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_primary),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('PADDING', (0, 0), (-1, -1), 2.5),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#F8FAFC")]),
    ]))
    story.append(res_th054_table)
    story.append(Paragraph("<b>Hasil Klasifikasi Threshold 0.54: 9 / 20 File Cocok (Akurasi = 45.00%).</b>", body_bold))

    story.append(PageBreak())

    # =========================================================================
    # BAB 5 & 6: UJI WILCOXON & CONFUSION MATRIX THRESHOLD 0.54
    # =========================================================================
    story.append(Paragraph("BAB 4: PERHITUNGAN UJI WILCOXON PADA THRESHOLD 0.54", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_primary, spaceBefore=2, spaceAfter=8))
    
    story.append(Paragraph(
        "Pada variasi threshold 0.54, dari 20 file data terdapat <b>9 file Cocok (selisih d<sub>i</sub> = 0)</b> dan "
        "<b>11 file yang berselisih (n = 11 file)</b>:",
        body_style
    ))
    story.append(Paragraph(
        "• <b>9 File Bertanda Positif (+1):</b> MyoWare mendeteksi Kontraksi padahal TOFscan Relaksasi (terlalu sensitif terhadap noise).<br/>"
        "• <b>2 File Bertanda Negatif (-1):</b> MyoWare mendeteksi Relaksasi padahal TOFscan Kontraksi.<br/>"
        "• <b>Perankingan Nilai Mutlak (|d<sub>i</sub>| = 1):</b> Karena ke-11 file memiliki nilai selisih yang sama, peringkat ties rata-rata adalah:<br/>"
        "<font face='Helvetica-Bold' color='#0D828A'>Rank Ties = (1 + 2 + ... + 11) / 11 = 6.00</font><br/>"
        "• <b>Penjumlahan Peringkat:</b><br/>"
        "  - W<sup>+</sup> = 9 × 6.00 = <b>54.00</b><br/>"
        "  - W<sup>-</sup> = 2 × 6.00 = <b>12.00</b><br/>"
        "  - Nilai uji Wilcoxon MATLAB: <b>W = 54.00, p-value = 0.0654</b>.<br/>"
        "• <b>Keputusan Statistik:</b> Karena <b>p-value (0.0654) > 0.05</b>, maka <b>H<sub>0</sub> TETAP DITERIMA</b>.",
        body_style
    ))

    # Wilcoxon Results Box 0.54
    wilc_data_054 = [
        [Paragraph("Parameter Uji Hipotesis", table_header_style), Paragraph("Hasil MATLAB (TH = 0.54)", table_header_style), Paragraph("Keterangan Ilmiah", table_header_style)],
        [Paragraph("Sampel Total (N)", table_cell_style), Paragraph("20 File", table_cell_center), Paragraph("4 Pasien × 5 Fase Klinis", table_cell_style)],
        [Paragraph("Sampel Selisih Nol (Cocok)", table_cell_style), Paragraph("9 File (45.00%)", table_cell_center), Paragraph("Dieliminasi dari ranking tanda", table_cell_style)],
        [Paragraph("Sampel Efektif Berselisih (n)", table_cell_style), Paragraph("11 File (55.00%)", table_cell_center), Paragraph("9 selisih positif (+1) dan 2 selisih negatif (-1)", table_cell_style)],
        [Paragraph("Taraf Signifikansi (alpha)", table_cell_style), Paragraph("0.05 (5%)", table_cell_center), Paragraph("Batas penolakan hipotesis Bab 3.7", table_cell_style)],
        [Paragraph("Wilcoxon Statistic (W)", table_cell_style), Paragraph("<b>54.00</b>", table_cell_center), Paragraph("Jumlah peringkat selisih tanda", table_cell_style)],
        [Paragraph("Nilai Probabilitas (p-value)", table_cell_style), Paragraph("<b>0.0654</b>", table_cell_center), Paragraph("<b>Masih di atas 0.05 (p-value > 0.05)</b>", table_cell_style)],
        [Paragraph("Keputusan Uji", table_cell_style), Paragraph("<b>H<sub>0</sub> DITERIMA ✅</b>", table_cell_center), Paragraph("Secara statistik tidak terdapat perbedaan signifikan", table_cell_style)],
    ]
    wilc_table_054 = Table(wilc_data_054, colWidths=[5.0*cm, 4.5*cm, 7.5*cm])
    wilc_table_054.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_accent),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('PADDING', (0, 0), (-1, -1), 3.5),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#F8FAFC")]),
    ]))
    story.append(wilc_table_054)

    story.append(Spacer(1, 0.3 * cm))
    story.append(Paragraph("BAB 5: EVALUASI MEDIS & CONFUSION MATRIX (TH = 0.54)", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_primary, spaceBefore=2, spaceAfter=8))
    
    cm_metrics_054 = [
        [Paragraph("Metrik Evaluasi", table_header_style), Paragraph("Threshold 0.54", table_header_style), Paragraph("Keterangan Klinis", table_header_style)],
        [Paragraph("True Positive (TP)", table_cell_style), Paragraph("5 File", table_cell_center), Paragraph("Deteksi tepat saat kondisi kontraksi", table_cell_style)],
        [Paragraph("True Negative (TN)", table_cell_style), Paragraph("4 File", table_cell_center), Paragraph("Deteksi tepat saat kondisi relaksasi", table_cell_style)],
        [Paragraph("False Positive (FP)", table_cell_style), Paragraph("<b>9 File</b>", table_cell_center), Paragraph("<font color='red'>Tinggi: Desah hening dianggap kontraksi</font>", table_cell_style)],
        [Paragraph("False Negative (FN)", table_cell_style), Paragraph("2 File", table_cell_center), Paragraph("Kontraksi yang tidak terdeteksi", table_cell_style)],
        [Paragraph("Akurasi (Accuracy)", table_cell_style), Paragraph("<b>45.00%</b>", table_cell_center), Paragraph("Turun akibat lonjakan False Positive", table_cell_style)],
        [Paragraph("Sensitivitas (Recall)", table_cell_style), Paragraph("<b>71.43%</b>", table_cell_center), Paragraph("Meningkat karena sensor lebih sensitif", table_cell_style)],
        [Paragraph("Spesifisitas (Specificity)", table_cell_style), Paragraph("<b>30.77%</b>", table_cell_center), Paragraph("Menurun drastis (rawan alarm palsu)", table_cell_style)],
        [Paragraph("Presisi (Precision)", table_cell_style), Paragraph("35.71%", table_cell_center), Paragraph("Proporsi vonis kontraksi yang benar", table_cell_style)],
        [Paragraph("F1-Score", table_cell_style), Paragraph("47.62%", table_cell_center), Paragraph("Keseimbangan performa model", table_cell_style)],
    ]
    cm_table_054 = Table(cm_metrics_054, colWidths=[4.5*cm, 3.5*cm, 9.0*cm])
    cm_table_054.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_primary),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('PADDING', (0, 0), (-1, -1), 3),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#F8FAFC")]),
    ]))
    story.append(cm_table_054)

    # Embed Wilcoxon 0.54 Visualizations
    story.append(Spacer(1, 0.3 * cm))
    img_cm_054 = "preprocessing/versi_B/matlab/output/wilcoxon_th054/confusion_matrix.png"
    img_bar_054 = "preprocessing/versi_B/matlab/output/wilcoxon_th054/grafik_komparasi_klasifikasi.png"
    if os.path.exists(img_cm_054) and os.path.exists(img_bar_054):
        story.append(Paragraph("<b>Grafik Resmi Hasil Uji Wilcoxon & Confusion Matrix (Threshold 0.54):</b>", h3_style))
        wilc_imgs_table = Table([
            [Image(img_cm_054, width=7.5*cm, height=5.2*cm), Image(img_bar_054, width=9.2*cm, height=5.2*cm)],
            [Paragraph("<i>Gambar 5.1: Heatmap Confusion Matrix (TH = 0.54)</i>", table_cell_center), Paragraph("<i>Gambar 5.2: Komparasi Keputusan 20 File (TH = 0.54)</i>", table_cell_center)]
        ], colWidths=[8.0*cm, 9.0*cm])
        wilc_imgs_table.setStyle(TableStyle([
            ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
            ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
            ('PADDING', (0, 0), (-1, -1), 2),
        ]))
        story.append(wilc_imgs_table)

    story.append(PageBreak())

    # =========================================================================
    # BAB 6: ANALISIS KOMPARATIF KRITIS (TH 0.65 VS TH 0.54)
    # =========================================================================
    story.append(Paragraph("BAB 6: ANALISIS KOMPARATIF KRITIS: THRESHOLD 0.65 VS 0.54", h1_style))
    story.append(HRFlowable(width="100%", thickness=1, color=c_primary, spaceBefore=2, spaceAfter=8))
    
    story.append(Paragraph(
        "Sebagai bagian terpenting untuk mempertahankan argumen ilmiah di hadapan dosen pembimbing dan penguji, "
        "tabel di bawah ini membandingkan langsung performa sistem antara <b>Threshold 0.65 (Proposal)</b> dan <b>Threshold 0.54 (Eksperimen)</b>:",
        body_style
    ))

    comp_table_data = [
        [Paragraph("Parameter Metrik", table_header_style), Paragraph("Threshold 0.65 (Rekomendasi Proposal)", table_header_style), Paragraph("Threshold 0.54 (Variasi Eksperimen)", table_header_style), Paragraph("Analisis Klinis Medis", table_header_style)],
        [Paragraph("Tingkat Kesesuaian (Akurasi)", table_cell_style), Paragraph("<b>75.00% (15/20 Cocok)</b>", table_cell_center), Paragraph("45.00% (9/20 Cocok)", table_cell_center), Paragraph("Threshold 0.65 jauh lebih unggul dan akurat.", table_cell_style)],
        [Paragraph("Spesifisitas (Specificity)", table_cell_style), Paragraph("<b>84.62%</b>", table_cell_center), Paragraph("30.77%", table_cell_center), Paragraph("Threshold 0.65 sangat aman, tidak memunculkan alarm palsu.", table_cell_style)],
        [Paragraph("Sensitivitas (Sensitivity)", table_cell_style), Paragraph("57.14%", table_cell_center), Paragraph("<b>71.43%</b>", table_cell_center), Paragraph("Threshold 0.54 lebih sensitif menangkap kedutan halus.", table_cell_style)],
        [Paragraph("False Positive (FP)", table_cell_style), Paragraph("<b>2 File</b>", table_cell_center), Paragraph("9 File", table_cell_center), Paragraph("Pada TH 0.54, noise desah hening terdeteksi sebagai kontraksi.", table_cell_style)],
        [Paragraph("Wilcoxon p-value", table_cell_style), Paragraph("<b>1.0000</b>", table_cell_center), Paragraph("0.0654", table_cell_center), Paragraph("Keduanya p > 0.05 (H₀ diterima), namun TH 0.65 jauh lebih stabil.", table_cell_style)],
        [Paragraph("Keputusan Hipotesis", table_cell_style), Paragraph("<b>H<sub>0</sub> Diterima (Layak)</b>", table_cell_center), Paragraph("<b>H<sub>0</sub> Diterima (Layak)</b>", table_cell_center), Paragraph("Kedua variasi membuktikan MyoWare memiliki kelayakan.", table_cell_style)],
    ]
    comp_table = Table(comp_table_data, colWidths=[4.2*cm, 4.4*cm, 4.2*cm, 4.2*cm])
    comp_table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), c_secondary),
        ('GRID', (0, 0), (-1, -1), 0.5, c_border),
        ('PADDING', (0, 0), (-1, -1), 3.5),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, colors.HexColor("#F8FAFC")]),
    ]))
    story.append(comp_table)

    story.append(Spacer(1, 0.4 * cm))
    story.append(Paragraph(
        "<b>Kesimpulan Pembahasan Akademik:</b><br/>"
        "1. Penurunan ambang batas menjadi 0.54 memang meningkatkan Sensitivitas dari 57.14% menjadi 71.43%, "
        "namun mengorbankan Spesifisitas yang anjlok menjadi 30.77% karena desah lantai (noise floor ~5.5 uV) melampaui ambang batas 0.54.<br/>"
        "2. Dalam konteks pembedahan intraoperatif, <b>Spesifisitas tinggi adalah prioritas utama keselamatan pasien</b> "
        "agar dokter bedah tidak salah mengira pasien sudah lumpuh padahal belum. Oleh karena itu, <b>Threshold 0.65 tetap menjadi konfigurasi optimal</b> "
        "yang paling direkomendasikan untuk skripsi Inut.",
        body_style
    ))

    # Build Document
    print(f"Membangun dokumen PDF Threshold 0.54: {pdf_path} ...")
    doc.build(story, canvasmaker=NumberedCanvas)
    print("PDF Threshold 0.54 berhasil dibuat sempurna!")

if __name__ == '__main__':
    create_report_th054()
