import json,glob,os,io,numpy as np
from PIL import Image
from docx import Document
from docx.shared import Inches,Pt,RGBColor,Cm
from docx.enum.section import WD_ORIENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
B=os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")) + "/"
R=json.load(open('res.json')); BA=json.load(open('ba.json'))
def img(k,kind):
    g=glob.glob(B+f"Data_baru/*/{k}_{kind}.*"); im=Image.open(g[0]).convert('RGB'); im.thumbnail((520,520))
    os.makedirs('thumb',exist_ok=True); p=f'thumb/{k}_{kind}.jpg'; im.save(p,quality=72); return p
def shade(cell,hexc):
    tcPr=cell._tc.get_or_add_tcPr(); sh=OxmlElement('w:shd'); sh.set(qn('w:val'),'clear'); sh.set(qn('w:color'),'auto'); sh.set(qn('w:fill'),hexc); tcPr.append(sh)
lab=lambda b:'Kontraksi' if b else 'Relaksasi'
REASON={
'P11_ANESTESI':'TOF 95% (4/4) tetapi MyoWare tidak mendeteksi kontraksi. RMS maks hanya 7,43, setara P10_ANESTESI yang terdeteksi. Penyebab: acuan normalisasi Pasien 11 naik menjadi 74,45 karena lonjakan di P11_DATA3, sehingga threshold menjadi 48,39 dan tidak mungkin dicapai.',
'P11_DATA3':'TOF 0% (0/4) tetapi terdapat 34 window RMS 32–74 secara berurutan di awal rekaman. Pola ini lebih mirip artefak gerak atau kabel daripada kontraksi. SNR rekaman ini termasuk terendah (6,56 dB).',
'P12_DATA4':'TOF 37% (4/4, pemulihan parsial) tetapi RMS maks 6,58 masih di bawah threshold 8,07, dan sebarannya sama dengan fase blok. Kedutan TOF pada rasio 37% masih lemah sehingga tidak terlihat jelas di sinyal MyoWare.',
'P13_DATA2':'TOF 36% (4/4) tetapi RMS maks hanya 5,48, sedangkan threshold 42,50. Acuan Pasien 13 (65,39) terangkat oleh artefak di P13_DATA4, dan kedutan pada rasio 36% juga lemah.',
'P13_DATA4':'TOF 0% (1/4) tetapi 9 window melewati threshold, termasuk window pertama (detik 0,1) dan nilai 192,96. Kemungkinan artefak awal rekaman atau gerakan.',
'P13_DATA1':'Cocok, tetapi hanya karena 2 window bernilai ≥100 (170), yaitu nilai yang oleh kode sendiri dianggap artefak saat menghitung acuan.',
'P13_DATA3':'Cocok, tetapi hanya karena 1 window bernilai ≥100 (193) pada window pertama rekaman (detik 0,1).',
'P12_ANESTESI':'Cocok. 7 window di atas threshold, 3 di antaranya pada detik 0,1–0,3 (awal rekaman) dan 1 bernilai 190,65.',
'P10_ANESTESI':'Cocok. 20 window di atas threshold 6,50 (acuan dipaksa minimal 10). Selisihnya tipis: P10_DATA1 (blok) mencapai 0,648, hampir 0,65.',
}
d=Document()
st=d.styles['Normal']; st.font.name='Calibri'; st.font.size=Pt(11)
d.add_heading('Hasil Revisi Arahan Dosen: Bland-Altman, Tabel Perbandingan, dan Analisis Kesesuaian 75%',0)
p=d.add_paragraph(); r=p.add_run('Versi pertama (draf kerja), 25 November 2026. Disusun dari 20 rekaman di Data_baru dan data hasil preprocessing versi_B. Bagian yang bertanda [ASUMSI] adalah pilihan saya dan perlu dikonfirmasi ke dosen.'); r.italic=True
d.add_heading('Ringkasan',1)
for t in [
 'Perhitungan ulang dari data menghasilkan angka yang sama dengan pipeline MATLAB: 15 dari 20 rekaman cocok (akurasi 75%), TP 4, TN 11, FP 2, FN 3.',
 'Lima rekaman yang tidak cocok: P11_ANESTESI, P12_DATA4, P13_DATA2 (MyoWare melewatkan kontraksi) serta P11_DATA3 dan P13_DATA4 (MyoWare salah mendeteksi kontraksi).',
 'Penyebab utama: (1) acuan normalisasi per pasien ikut terangkat oleh lonjakan artefak, (2) kedutan TOF pada fase pemulihan parsial (rasio 36–37%) terlalu lemah untuk terlihat, dan (3) artefak gerak atau awal rekaman terbaca sebagai kontraksi.',
 'Sebaran RMS kelas Kontraksi dan Relaksasi hampir sepenuhnya tumpang tindih (median 4,69 vs 5,07). Pembeda keduanya hanya beberapa window lonjakan, bukan level RMS secara keseluruhan.',
 'Uji Wilcoxon p = 1,000 (tidak ada perbedaan signifikan), Cohen\'s kappa = 0,43 (kesepakatan sedang), McNemar eksak p = 1,000.']:
    d.add_paragraph(t,style='List Bullet')

d.add_heading('1. Rumusan Masalah 1: Kesesuaian Pembacaan MyoWare terhadap TOFscan',1)
d.add_heading('1.1 Tabel Perbandingan Foto TOFscan, Layar MyoWare, dan Hasil Klasifikasi',2)
d.add_paragraph('Tabel 1 menyandingkan foto monitor IDMed TOFscan dan tangkapan layar aplikasi MyoWare untuk setiap rekaman, beserta hasil klasifikasi keduanya. Nilai RMS dalam satuan keluaran ADC MyoWare [ASUMSI: laporan lama menulis µV, tetapi kode ESP32 mengonversi ke mV].')
sec=d.add_section(); sec.orientation=WD_ORIENT.LANDSCAPE; sec.page_width,sec.page_height=sec.page_height,sec.page_width
for s in d.sections: s.left_margin=s.right_margin=Cm(2); s.top_margin=s.bottom_margin=Cm(2)
hdr=['No','Rekaman','Foto TOFscan','Layar MyoWare','TOFscan (rasio, twitch, status → label)','MyoWare (RMS rata-rata / maks, window ≥ threshold → label)','Hasil']
t=d.add_table(rows=1,cols=len(hdr)); t.style='Table Grid'
for i,h in enumerate(hdr):
    c=t.rows[0].cells[i]; c.text=h; c.paragraphs[0].runs[0].bold=True; shade(c,'D9E2F3')
for n,o in enumerate(R,1):
    k=o['file']; row=t.add_row().cells
    row[0].text=str(n); row[1].text=k
    row[2].paragraphs[0].add_run().add_picture(img(k,'TOFSCAN'),width=Inches(1.45))
    row[3].paragraphs[0].add_run().add_picture(img(k,'SSLAPTOP'),width=Inches(1.75))
    row[4].text=f"{o['tof_ratio']}% ({o['twitch']})\n{o['status']}\n→ {lab(o['tof'])}"
    row[5].text=f"{o['rms_mean']:.2f} / {o['rms_max']:.2f}\nThreshold {o['thr']:.2f}\n{o['nk']} dari {o['nwin']} window\n→ {lab(o['myo'])}"
    ok=o['myo']==o['tof']; row[6].text='COCOK' if ok else 'BEDA'; shade(row[6],'C6EFCE' if ok else 'FFC7CE')
W=[0.35,1.15,1.6,1.9,1.55,1.75,0.7]
t.autofit=False
for i,w in enumerate(W): t.columns[i].width=Inches(w)
for r_ in t.rows:
    for i,w in enumerate(W): r_.cells[i].width=Inches(w)
    for c in r_.cells:
        for p in c.paragraphs:
            for rr in p.runs: rr.font.size=Pt(8.5)
d.add_paragraph('Tabel 1 Perbandingan foto TOFscan, layar MyoWare, dan klasifikasi kondisi otot pada 20 rekaman').alignment=WD_ALIGN_PARAGRAPH.CENTER
sec=d.add_section(); sec.orientation=WD_ORIENT.PORTRAIT; sec.page_width,sec.page_height=sec.page_height,sec.page_width

d.add_heading('1.2 Bland-Altman Plot',2)
d.add_paragraph('[ASUMSI] Bland-Altman membutuhkan dua nilai kontinu pada skala yang sama. Saya memakai rasio TOF (0–1) dan indeks MyoWare = nilai RMS ternormalisasi maksimum per rekaman (dibatasi maksimal 1), karena nilai inilah yang dibandingkan dengan threshold 0,65. Jika dosen menginginkan pasangan nilai lain (misalnya persentase window kontraksi), grafik bisa dibuat ulang.')
d.add_picture('fig/bland_altman.png',width=Inches(6.3))
d.add_paragraph('Gambar 1 Bland-Altman plot sensor MyoWare terhadap IDMed TOFscan').alignment=WD_ALIGN_PARAGRAPH.CENTER
d.add_paragraph(f"Bias rata-rata sebesar {BA['bias']:.3f} dengan batas kesepakatan {BA['loa_lo']:.3f} sampai {BA['loa_hi']:.3f}.".replace('.',',',3)+f" Bias positif berarti indeks MyoWare cenderung lebih tinggi daripada rasio TOF, terutama pada rekaman blok dalam: TOF bernilai 0, sedangkan indeks MyoWare tetap 0,5–0,65 karena derau dasar sensor tidak pernah nol. Batas kesepakatan yang lebar (sekitar 1,7 satuan pada skala 0–1) menunjukkan nilai kontinu MyoWare belum dapat menggantikan angka rasio TOF secara langsung. Hanya {BA['outside']} titik (P11_ANESTESI) berada di luar batas, dan titik-titik yang tidak cocok (tanda X) adalah titik-titik yang paling jauh dari garis bias.")

d.add_heading('1.3 Sebaran Nilai RMS',2)
d.add_picture('fig/sebaran_rms_per_rekaman.png',width=Inches(6.5))
d.add_paragraph('Gambar 2 Sebaran RMS per window untuk setiap rekaman').alignment=WD_ALIGN_PARAGRAPH.CENTER
d.add_picture('fig/sebaran_rms_per_kelas.png',width=Inches(4.2))
d.add_paragraph('Gambar 3 Sebaran RMS berdasarkan label TOFscan').alignment=WD_ALIGN_PARAGRAPH.CENTER
d.add_paragraph('Pada hampir semua rekaman, kotak boxplot berada di kisaran RMS 4–7, baik saat TOF menunjukkan relaksasi maupun kontraksi. Median RMS kelompok kontraksi (4,69) bahkan sedikit lebih rendah daripada kelompok relaksasi (5,07). Artinya, level RMS keseluruhan tidak membedakan kedua kondisi. Keputusan kontraksi hanya ditentukan oleh sedikit window lonjakan (titik di atas garis ungu). Selain itu, garis threshold berbeda jauh antarpasien (6,50 untuk P10, 48,39 untuk P11, 8,07 untuk P12, 42,50 untuk P13) karena acuan normalisasi per pasien ikut terpengaruh oleh lonjakan artefak.')

d.add_heading('1.4 Analisis: Mengapa Kesesuaian 75%',2)
d.add_paragraph('Dari 20 rekaman, 15 cocok dan 5 berbeda. Penjelasan setiap rekaman yang berbeda:')
for k in ['P11_ANESTESI','P12_DATA4','P13_DATA2','P11_DATA3','P13_DATA4']:
    p=d.add_paragraph(style='List Bullet'); p.add_run(k+': ').bold=True; p.add_run(REASON[k])
d.add_paragraph('Beberapa rekaman yang cocok juga perlu dicermati karena kecocokannya rapuh:')
for k in ['P13_DATA1','P13_DATA3','P12_ANESTESI','P10_ANESTESI']:
    p=d.add_paragraph(style='List Bullet'); p.add_run(k+': ').bold=True; p.add_run(REASON[k])
d.add_paragraph('Uji sensitivitas: jika satu detik pertama setiap rekaman diabaikan dan window ≥100 diperlakukan sebagai artefak secara konsisten (seperti saat menghitung acuan), P13_DATA1 dan P13_DATA3 berubah menjadi tidak cocok sehingga kesesuaian turun menjadi 13 dari 20 (65%). Angka 75% sebaiknya disajikan bersama keterbatasan ini.')
d.add_paragraph('Secara ringkas, kesesuaian 75% terutama berasal dari kelas relaksasi (11 dari 13 benar). Untuk kelas kontraksi, hanya 4 dari 7 yang terdeteksi, dan 2 dari 4 deteksi itu bergantung pada satu atau dua window lonjakan.')

d.add_heading('2. Rumusan Masalah 2: Uji Wilcoxon Signed Rank Test',1)
d.add_heading('2.1 Tabel Pasangan Data',2)
t=d.add_table(rows=1,cols=6); t.style='Table Grid'
for i,h in enumerate(['No','Rekaman','TOFscan (1 = Kontraksi)','MyoWare (1 = Kontraksi)','Selisih d = MyoWare − TOF','Keterangan']):
    c=t.rows[0].cells[i]; c.text=h; c.paragraphs[0].runs[0].bold=True; shade(c,'D9E2F3')
for n,o in enumerate(R,1):
    dd=o['myo']-o['tof']; c=t.add_row().cells
    for i,v in enumerate([n,o['file'],o['tof'],o['myo'],f"{dd:+d}" if dd else '0',{0:'Cocok',1:'False Positive',-1:'False Negative'}[dd]]): c[i].text=str(v)
    if dd: shade(c[5],'FFC7CE')
d.add_paragraph('Tabel 2 Pasangan klasifikasi TOFscan dan MyoWare untuk uji Wilcoxon').alignment=WD_ALIGN_PARAGRAPH.CENTER
d.add_heading('2.2 Confusion Matrix dan Hasil Uji',2)
t=d.add_table(rows=3,cols=3); t.style='Table Grid'
for (i,j),v in {(0,0):'',(0,1):'MyoWare Kontraksi',(0,2):'MyoWare Relaksasi',(1,0):'TOF Kontraksi',(1,1):'TP = 4',(1,2):'FN = 3',(2,0):'TOF Relaksasi',(2,1):'FP = 2',(2,2):'TN = 11'}.items(): t.cell(i,j).text=v
d.add_paragraph('Tabel 3 Confusion matrix').alignment=WD_ALIGN_PARAGRAPH.CENTER
t=d.add_table(rows=1,cols=2); t.style='Table Grid'
for a,b in [('Metrik / Uji','Nilai'),('Akurasi','75,00% (15/20)'),('Sensitivitas','57,14% (4/7)'),('Spesifisitas','84,62% (11/13)'),('Presisi','66,67%'),('F1-score','61,54%'),('Wilcoxon signed rank (MATLAB signrank)','W = 6,00; p = 1,000; H0 diterima'),('Jumlah pasangan berbeda (d ≠ 0)','5 dari 20 (2 positif, 3 negatif)'),("Tambahan usulan: Cohen's kappa",'κ = 0,43 (kesepakatan sedang)'),('Tambahan usulan: McNemar eksak','p = 1,000')]:
    c=t.add_row().cells if a!='Metrik / Uji' else t.rows[0].cells; c[0].text=a; c[1].text=b
d.add_paragraph('Tabel 4 Ringkasan metrik dan hasil uji statistik').alignment=WD_ALIGN_PARAGRAPH.CENTER
d.add_heading('2.3 Analisis: Mengapa Kesesuaian 75% tetapi p = 1,000',2)
d.add_paragraph('Uji Wilcoxon hanya memakai pasangan yang selisihnya tidak nol. Dari 20 pasangan, 15 bernilai nol (cocok) dan dibuang, sehingga uji hanya bekerja pada 5 pasangan: 2 false positive (+1) dan 3 false negative (−1). Karena kesalahan ke dua arah hampir seimbang, median selisih tetap nol dan p = 1,000. Jadi p = 1,000 bukan berarti MyoWare sama persis dengan TOFscan. Artinya, MyoWare tidak cenderung condong ke salah satu arah, dan 25% kesalahannya terbagi rata antara "melewatkan kontraksi" dan "kontraksi palsu".')
d.add_paragraph('Dengan hanya 5 pasangan yang berbeda, daya uji Wilcoxon sangat kecil, sehingga hasil "H0 diterima" sebaiknya ditulis sebagai "tidak ditemukan perbedaan yang signifikan", bukan "terbukti setara". Cohen\'s kappa 0,43 memberi gambaran yang lebih jujur: kesepakatan MyoWare dengan TOFscan tergolong sedang. [SARAN, perlu persetujuan dosen]')

d.add_heading('3. Hal yang Bertentangan dengan Laporan Sebelumnya (perlu dicek ke dosen)',1)
for x in [
 'Laporan_Hasil_Penelitian_dan_Jawaban_Rumusan_Masalah.pdf menyebut kesesuaian 100% (20/20) dan menandai P11_DATA3 serta P13_DATA4 sebagai SESUAI. Data menunjukkan 75% (15/20).',
 'Laporan_Pemaparan_Hasil (20 sampel) menulis "13 dari 13 relaksasi (100%)" dan "7 dari 7 kontraksi (100%)", tetapi tabelnya sendiri menandai 5 rekaman BEDA. Angka sebenarnya 11 dari 13 dan 4 dari 7.',
 'Kalimat "spesifisitas tanpa alarm palsu" tidak tepat karena ada 2 false positive.',
 'SNR ditulis berbeda-beda: 5,33 dB (penjelasan.md), 9,55 dB (penjelasan.md dan snr_results.csv, 20 file), dan 9,94 ± 1,25 dB (laporan PDF dan Word). Dari snr_results.csv: rata-rata 9,55 ± 1,28 dB, rentang 6,32–10,49 dB.',
 'Rentang RMS relaksasi "4,86–5,98" menghilangkan P10_DATA3 (4,55), P13_ANESTESI (4,59), P11_DATA4 (9,16), dan P11_DATA3 (19,57).',
 'Satuan RMS ditulis µV, padahal kode ESP32 mengubah nilai ADC ke mV keluaran sensor.',
 'Uji Wilcoxon pada korelasi Spearman RMS/MNF/MDF terhadap waktu tidak membandingkan MyoWare dengan TOFscan. Sesuai arahan dosen, bagian MNF/MDF ini dihapus.',
 'Proposal (Bab 2) menyatakan TOF < 0,90 = relaksasi, sedangkan label data memakai TOF 27–95% = kontraksi. Definisi di Bab 2 perlu disamakan dengan yang di-ACC dosen.',
 'Kode mengasumsikan sampling 1000 Hz, sedangkan laju efektif di CSV sekitar 150–700 Hz dengan jeda Bluetooth. Waktu (detik) pada analisis ini memakai asumsi 1000 Hz, sama seperti kode lama.']:
    d.add_paragraph(x,style='List Bullet')
d.add_heading('4. Cara Membuat Ulang',1)
d.add_paragraph('Semua angka dan gambar dihasilkan oleh tiga skrip Python di subfolder kode (dijalankan berurutan 1, 2, 3). Skrip membaca data preprocessing versi_B (kolom Preprocessed_EMG) dan memakai parameter yang sama dengan tiga_windowing_rms.m: window 200 sampel, overlap 50%, acuan maksimum RMS < 100 per pasien (minimal 10), threshold 0,65, dan aturan "kontraksi jika ≥1 window melewati threshold". Hasilnya identik dengan feature_summary.csv.')
d.save('out.docx')
