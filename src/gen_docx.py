# -*- coding: utf-8 -*-
import json, os
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

D = json.load(open('/home/claude/build/data.json', encoding='utf-8'))
M, KKA = D['meta'], D['kka']
OUT = '/home/claude/build/out'
os.makedirs(OUT, exist_ok=True)
NOTE = "Catatan penyusun: dokumen ini berisi DATA FIKTIF untuk contoh. Bunyi kriteria berupa parafrase dan wajib diganti dengan kutipan persis dari naskah resmi sebelum dipakai."

def newdoc():
    d = Document()
    s = d.sections[0]
    s.page_width, s.page_height = Cm(21), Cm(29.7)
    s.left_margin = s.right_margin = Cm(2.5); s.top_margin = s.bottom_margin = Cm(2.5)
    st = d.styles['Normal']; st.font.name = 'Arial'; st.font.size = Pt(12); st.font.italic = False
    st.element.rPr.rFonts.set(qn('w:eastAsia'), 'Arial')
    st.paragraph_format.space_after = Pt(6)
    return d

def P(d, text='', bold=False, align=None, indent=0, size=None, after=None, first=None):
    p = d.add_paragraph()
    r = p.add_run(text); r.bold = bold; r.italic = False; r.font.name = 'Arial'
    if size: r.font.size = Pt(size)
    if align == 'c': p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    elif align == 'j': p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    elif align == 'r': p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    if indent: p.paragraph_format.left_indent = Cm(indent)
    if first is not None: p.paragraph_format.first_line_indent = Cm(first)
    if after is not None: p.paragraph_format.space_after = Pt(after)
    return p

def L(d, label, text, left=0.6, hang=0.8, bold=False, boldlabel=True, just=True):
    """butir menggantung: label di kiri, teks rata kiri-kanan, baris lanjutan sejajar teks"""
    p = d.add_paragraph(); pf = p.paragraph_format
    pf.left_indent = Cm(left + hang); pf.first_line_indent = Cm(-hang); pf.tab_stops.add_tab_stop(Cm(left + hang))
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY if just else WD_ALIGN_PARAGRAPH.LEFT
    r = p.add_run(label + '\t'); r.bold = boldlabel; r.italic = False
    r2 = p.add_run(text); r2.bold = bold; r2.italic = False
    return p

def bunyi(d, lab, text, left=1.4):
    lines = text.split('\n')
    p = RP(d, [(lab + ': ', True), (lines[0], False)], left)
    for ln in lines[1:]:
        if '\t' in ln:
            l, t = ln.split('\t', 1); L(d, l, t, left + 0.4, 0.8, boldlabel=False)
        else:
            q = P(d, ln, size=10, indent=left, align='j')

def RP(d, parts, indent=0, align='j'):
    """paragraf dengan potongan tebal: parts = [(teks, tebal)]"""
    p = d.add_paragraph()
    for t, b in parts:
        r = p.add_run(t); r.bold = b; r.italic = False; r.font.name = 'Arial'
    if align == 'j': p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    if indent: p.paragraph_format.left_indent = Cm(indent)
    return p

def shade(cell, color='D9D9D9'):
    tcPr = cell._tc.get_or_add_tcPr(); sh = OxmlElement('w:shd')
    sh.set(qn('w:val'), 'clear'); sh.set(qn('w:color'), 'auto'); sh.set(qn('w:fill'), color); tcPr.append(sh)

def table(d, cols, rows, widths=None, bold_last=False, hdr=True):
    t = d.add_table(rows=0, cols=len(cols)); t.style = 'Table Grid'; t.alignment = WD_TABLE_ALIGNMENT.CENTER
    def fill(cells, vals, b=False, sh=False):
        for c, v in zip(cells, vals):
            c.text = ''; p = c.paragraphs[0]; r = p.add_run(str(v)); r.font.size = Pt(11); r.font.name = 'Arial'; r.bold = b; r.italic = False
            p.paragraph_format.space_after = Pt(2)
            if sh: shade(c)
    if hdr:
        fill(t.add_row().cells, cols, True, True)
    for i, row in enumerate(rows):
        fill(t.add_row().cells, row, bold_last and i == len(rows) - 1)
    if widths:
        for row in t.rows:
            for c, w in zip(row.cells, widths): c.width = Cm(w)
    d.add_paragraph().paragraph_format.space_after = Pt(2)
    return t

def kop(d, judul):
    P(d, M['kementerian'].upper(), True, 'c', after=0)
    P(d, 'INSPEKTORAT JENDERAL', True, 'c', after=10)
    P(d, judul, True, 'c', after=10)

def foot(d):
    P(d, NOTE, size=9, after=0)

JENIS = {'uu': 'Undang-Undang', 'pp': 'Peraturan Pemerintah'}

# ---------------- KKA (Lampiran 14) ----------------
def kka_doc(k, idx):
    d = newdoc(); kop(d, 'KERTAS KERJA TEMUAN HASIL AUDIT')
    h = [['Nama Auditi', M['auditi'], 'No KKA', k['no']],
         ['Disusun oleh', M['disusun'], 'Tanggal', M['tanggal_susun']],
         ['Sasaran Audit', M['sasaran'], 'Paraf', ''],
         ['Direviu oleh', M['direviu'], 'Tanggal', ''],
         ['Masa yang diaudit', M['periode'], 'Paraf', '']]
    t = table(d, ['', '', '', ''], h, [3.6, 5.6, 2.4, 4.4], hdr=False)
    RP(d, [('Judul Temuan: ', True), (k['judul'], True)])
    RP(d, [('1.  Kondisi', True)])
    RP(d, [('a.  Pengantar', True)], 0.6)
    P(d, k['pengantar1'], align='j', indent=1.2); P(d, k['pengantar2'], align='j', indent=1.2)
    RP(d, [('b.  Tujuan Kegiatan', True), (' (' + k['tujuan']['status'] + ')', False)], 0.6)
    P(d, k['tujuan']['teks'], align='j', indent=1.2)
    RP(d, [('c.  Penanggung Jawab Kegiatan', True)], 0.6)
    P(d, 'Jabatan: %s; Nama: %s; NIP: %s.' % (k['pj']['jabatan'], k['pj']['nama'], k['pj']['nip']), align='j', indent=1.2)
    RP(d, [('d.  Data', True)], 0.6)
    P(d, k['data_intro'], align='j', indent=1.2)
    P(d, k['data_judul'], True, indent=1.2, after=2)
    tb = k['data_table']; table(d, tb['cols'], tb['rows'], bold_last=True)
    P(d, k['data_sumber'], size=10, indent=1.2)
    RP(d, [('e.  Kelemahan/Temuan', True)], 0.6)
    P(d, k['kelemahan_intro'], align='j', indent=1.2)
    RP(d, [('Seharusnya: ', True), (k['seharusnya'], False)], 1.2)
    RP(d, [('Kenyataannya: ', True), (k['kenyataannya'], False)], 1.2)
    P(d, k['simpulan'], align='j', indent=1.2)
    RP(d, [('2.  Kriteria', True)])
    P(d, 'Kriteria disusun menurut hierarki peraturan perundang-undangan pada Pasal 7 ayat (1) dan Pasal 8 Undang-Undang Nomor 12 Tahun 2011.', align='j', indent=0.6)
    for n, kr in enumerate(k['kriteria']):
        L(d, chr(97 + n) + '.', '%s tentang %s' % (kr['nomor_tahun'], kr['tentang']), 0.6, 0.8, bold=True, just=False)
        for b in kr['butir']:
            lab = b['pasal'] + (' ' + b['ayat'].lower() if b['ayat'] and b['ayat'].lower() != 'tanpa ayat' else '')
            bunyi(d, lab, b['bunyi'], 1.4)
    RP(d, [('3.  Sebab', True)]); P(d, k['sebab'], align='j', indent=0.6)
    RP(d, [('4.  Akibat', True)]); P(d, k['akibat'], align='j', indent=0.6)
    RP(d, [('5.  Tanggapan Auditi', True)]); P(d, k['tanggapan'], align='j', indent=0.6)
    RP(d, [('6.  Rekomendasi', True)])
    P(d, 'Kepada %s agar:' % M['kepala_e1'], indent=0.6)
    for n, r in enumerate(k['rekomendasi']): L(d, chr(97 + n) + '.', r, 0.6, 0.8, boldlabel=False)
    P(d, 'Kode atribut temuan (Lampiran 21): ' + k['kode'], size=10)
    foot(d)
    d.save('%s/KKA %02d.docx' % (OUT, idx))

# ---------------- DTHA (Lampiran 15) ----------------
def finding_block(d, k, n, lvl=0):
    L(d, '%d.' % n, 'Judul Temuan: ' + k['judul'], lvl, 0.8, bold=True, just=False)
    RP(d, [('Kondisi: ', True), (k['pengantar2'] + ' ' + k['kenyataannya'], False)], lvl + 0.8)
    krit = '; '.join('%s tentang %s, %s' % (x['nomor_tahun'], x['tentang'], ', '.join((b['pasal'] + (' ' + b['ayat'].lower() if b['ayat'] and b['ayat'].lower()!='tanpa ayat' else '')) for b in x['butir'])) for x in k['kriteria'])
    RP(d, [('Kriteria: ', True), (krit + '.', False)], lvl + 0.8)
    RP(d, [('Sebab: ', True), (k['sebab'], False)], lvl + 0.8)
    RP(d, [('Akibat: ', True), (k['akibat'], False)], lvl + 0.8)
    RP(d, [('Tanggapan Auditi: ', True), (k['tanggapan'], False)], lvl + 0.8)
    RP(d, [('Rekomendasi: ', True), ('Kepada %s agar ' % M['kepala_e1'] + '; '.join(r[0].lower() + r[1:] if False else r for r in k['rekomendasi']), False)], lvl + 0.8)

TL_COLS = ['No', 'Nomor dan Tanggal LHA', 'Temuan', 'Rekom', 'KN (Rp)', 'Tuntas', 'Dalam Proses', 'Belum', 'KN (Rp)', 'Sisa Temuan', 'Sisa Dalam Proses', 'Sisa Belum']
def tl_table(d):
    P(d, 'Keterangan kolom: Jumlah (Temuan, Rekom, KN); Progres Tindak Lanjut (Tuntas, Dalam Proses, Belum Ditindaklanjuti, KN); Sisa (Temuan, Dalam Proses, Belum Ditindaklanjuti, KN).', size=10)
    rows = [[str(i + 1)] + r for i, r in enumerate(M['tl_rows'])]
    cols = ['No', 'No dan Tgl LHA', 'Temuan', 'Rekom', 'KN', 'Tuntas', 'Proses', 'Belum', 'KN', 'Sisa Temuan', 'Sisa Proses', 'Sisa Belum', 'KN'][:len(rows[0])]
    # kolom: no, lha, temuan, rekom, kn, tuntas, proses, belum, kn, sisa temuan, sisa proses, sisa belum, sisa kn
    table(d, cols, rows)

def signature(d):
    P(d, 'Jakarta, %s' % M['lha_tgl'], align='r')
    P(d, 'Penanggung Jawab,', align='r', after=0); P(d, M['inspektur']['jabatan'], align='r', after=30)
    P(d, M['inspektur']['nama'], True, 'r', after=0); P(d, 'NIP ' + M['inspektur']['nip'], align='r')

def dtha():
    d = newdoc(); kop(d, 'DAFTAR TEMUAN HASIL AUDIT')
    RP(d, [('Nama Satker: ', True), (M['auditi'], False)], align=None)
    RP(d, [('Tahun: ', True), (M['tahun'], False)], align=None)
    RP(d, [('Surat Tugas: ', True), ('Nomor %s tanggal %s' % (M['st_no'], M['st_tgl']), False)], align=None)
    P(d, 'Berdasarkan Surat Tugas tersebut, tim audit telah melaksanakan audit kinerja pada %s. Hasil audit disajikan menurut kelompok capaian kinerja, temuan kelemahan, perkembangan tindak lanjut, dan hal-hal lain yang perlu diperhatikan.' % M['auditi'], align='j')
    RP(d, [('A.  Capaian Kinerja', True)]); P(d, M['capaian'], align='j', indent=0.6)
    RP(d, [('B.  Temuan Kelemahan', True)])
    RP(d, [('1.  Temuan Kelemahan Tugas dan Fungsi', True)], 0.6)
    P(d, 'Tidak ada temuan pada kelompok ini dalam contoh.', indent=1.2)
    RP(d, [('2.  Temuan Kelemahan Aspek Pendukung', True)], 0.6)
    P(d, 'Temuan berikut berkaitan dengan sistem pengendalian intern dan ketaatan terhadap peraturan.', indent=1.2, align='j')
    for i, k in enumerate(KKA): finding_block(d, k, i + 1, 1.2)
    RP(d, [('C.  Perkembangan Tindak Lanjut Hasil Audit', True)]); tl_table(d)
    RP(d, [('D.  Hal-hal Lainnya yang Perlu Diperhatikan', True)]); P(d, M['hal_lain'], indent=0.6)
    P(d, 'Catatan: Lampiran 15 pada naskah yang terbaca memberi huruf C pada dua bagian; contoh ini memakai C dan D. Cocokkan dengan naskah resmi.', size=10)
    P(d, 'Kepala Satker,  %s' % M['auditi'], after=20)
    P(d, 'Tim Audit:', True, after=2)
    P(d, 'Pengendali Teknis: ' + M['tim']['dalnis'], after=0); P(d, 'Ketua Tim: ' + M['tim']['ketua'], after=0)
    P(d, 'Anggota Tim: ' + '; '.join(M['tim']['anggota']))
    foot(d); d.save(OUT + '/DTHA.docx')

# ---------------- LHA (Lampiran 20) ----------------
def lha():
    d = newdoc(); kop(d, 'LAPORAN HASIL AUDIT KINERJA')
    for a, b in [('Sasaran Audit', M['sasaran']), ('Tahun Audit', M['tahun']), ('Nomor', M['lha_no']), ('Tanggal', M['lha_tgl']),
                 ('Nama Instansi', M['auditi']), ('Alamat', M['alamat']), ('Unit Eselon I', M['e1'])]:
        RP(d, [(a + ': ', True), (b, False)], align=None)
    d.add_page_break()
    RP(d, [('BAB I  SIMPULAN DAN REKOMENDASI', True)])
    RP(d, [('A.  Simpulan', True)])
    P(d, 'Berdasarkan audit yang dilaksanakan, penerapan sistem pengendalian intern pada %s belum sepenuhnya efektif. Kelemahan ditemukan pada pembinaan sumber daya manusia, penilaian risiko, dan penyelesaian tindak lanjut hasil audit sebelumnya.' % M['auditi'], align='j', indent=0.6)
    RP(d, [('B.  Rekomendasi', True)]); P(d, 'Kepada %s agar:' % M['kepala_e1'], indent=0.6)
    n = 0
    for k in KKA:
        for r in k['rekomendasi']:
            n += 1; L(d, '%d.' % n, r, 0.6, 0.8, boldlabel=False)
    RP(d, [('BAB II  PENDAHULUAN', True)])
    for lab, key in [('A.  Dasar Audit', 'dasar'), ('B.  Tujuan dan Sasaran', 'tujuan_audit'), ('C.  Ruang Lingkup', 'ruang'), ('D.  Standar Audit', 'standar'),
                     ('E.  Metode Audit', 'metode'), ('F.  Tanggung Jawab', 'tanggung_jawab'), ('G.  Waktu Pelaksanaan Audit', 'waktu')]:
        RP(d, [(lab, True)]); P(d, M[key], align='j', indent=0.6)
    RP(d, [('H.  Susunan Tim', True)])
    P(d, 'Pengendali Teknis: ' + M['tim']['dalnis'], indent=0.6, after=0); P(d, 'Ketua Tim: ' + M['tim']['ketua'], indent=0.6, after=0)
    P(d, 'Anggota: ' + '; '.join(M['tim']['anggota']), indent=0.6)
    RP(d, [('I.  Uraian Singkat Auditi', True)]); P(d, M['uraian'], align='j', indent=0.6)
    RP(d, [('BAB III  HASIL AUDIT', True)])
    RP(d, [('A.  Capaian Kinerja', True)]); P(d, M['capaian'], align='j', indent=0.6)
    RP(d, [('B.  Temuan Kelemahan', True)])
    RP(d, [('1.  Temuan Kelemahan Tugas dan Fungsi', True)], 0.6); P(d, 'Tidak ada temuan pada kelompok ini dalam contoh.', indent=1.2)
    RP(d, [('2.  Temuan Kelemahan Aspek Pendukung', True)], 0.6)
    for i, k in enumerate(KKA): finding_block(d, k, i + 1, 1.2)
    RP(d, [('C.  Perkembangan Tindak Lanjut Hasil Audit', True)]); tl_table(d)
    RP(d, [('D.  Hal-hal Lainnya yang Perlu Diperhatikan', True)]); P(d, M['hal_lain'], indent=0.6)
    signature(d); foot(d); d.save(OUT + '/LHA.docx')

# ---------------- Routing slip (Lampiran 23) ----------------
def routing():
    d = newdoc(); kop(d, 'LEMBAR KENDALI PROSES PENYUSUNAN SURAT PENGANTAR DAN LAPORAN')
    RP(d, [('1.  Pelaksanaan Audit', True)], align=None)
    P(d, 'Tim Audit: Pengendali Teknis %s; Ketua %s; Anggota %s' % (M['tim']['dalnis'], M['tim']['ketua'], '; '.join(M['tim']['anggota'])), indent=0.6)
    P(d, 'No Kartu Penugasan: %s;  ST Nomor %s tanggal %s' % (M['kartu'], M['st_no'], M['st_tgl']), indent=0.6)
    RP(d, [('2.  Jangka Waktu Audit', True)], align=None)
    P(d, 'Periode yang diaudit (menurut ST): %s. Realisasi pelaksanaan: %s' % (M['periode'], M['waktu']), indent=0.6)
    RP(d, [('3.  Obyek Audit', True)], align=None)
    P(d, 'Instansi/Bidang: %s; Auditi: %s; Alamat auditi: %s' % (M['e1'], M['auditi'], M['alamat']), indent=0.6)
    RP(d, [('4.  Inspektur Wilayah: ', True), (M['inspektur']['jabatan'] + ' – ' + M['inspektur']['nama'], False)], align=None)
    rows = [[str(i + 1), s[0], '', '', '', s[1], ''] for i, s in enumerate(M['routing'])]
    table(d, ['No', 'Jenis Kegiatan', 'Mulai', 'Selesai', 'Jumlah Hari', 'Penanggung Jawab (Jabatan)', 'Paraf'], rows, [1, 6, 1.8, 1.8, 1.6, 3.4, 1.4])
    P(d, 'Arahan Inspektur Jenderal: ............................................................')
    foot(d); d.save(OUT + '/Routing Slip.docx')

# ---------------- Nota dinas ----------------
def nota(fn, dari, kepada, hal, nomor, body, ttd):
    d = newdoc(); P(d, M['kementerian'].upper(), True, 'c', after=0); P(d, 'INSPEKTORAT JENDERAL', True, 'c', after=8)
    P(d, 'NOTA DINAS', True, 'c', after=0); P(d, 'Nomor: ' + nomor, align='c', after=10)
    for a, b in [('Yth.', kepada), ('Dari', dari), ('Hal', hal), ('Tanggal', M['lha_tgl']), ('Sifat', 'Rahasia'), ('Lampiran', '1 (satu) berkas')]:
        RP(d, [('%s  :  ' % a, True), (b, False)], align=None)
    P(d, '_' * 60, after=8)
    for ptxt in body: P(d, ptxt, align='j', first=1.0)
    P(d, ttd[0], align='r', after=40); P(d, ttd[1], True, 'r', after=0); P(d, 'NIP ' + ttd[2], align='r')
    P(d, 'Catatan penyusun: Perirjen P.04/2017 yang terbaca tidak memuat format nota dinas; susunan ini memakai bentuk nota dinas umum dan WAJIB disesuaikan dengan format resmi Itjen.', size=9)
    foot(d); d.save(OUT + '/' + fn + '.docx')

def notas():
    nota('Nota Dinas Inspektur ke Inspektur Jenderal', M['inspektur']['jabatan'], M['irjen']['jabatan'],
         'Penyampaian Laporan Hasil Audit Kinerja pada ' + M['auditi'], 'ND-000/IJ/2026 (fiktif)',
         ['Sehubungan dengan Surat Tugas Nomor %s tanggal %s, bersama ini disampaikan konsep Laporan Hasil Audit Kinerja pada %s untuk periode %s.' % (M['st_no'], M['st_tgl'], M['auditi'], M['periode']),
          'Hasil audit memuat tiga temuan, yaitu belum tersusunnya rencana pengembangan kompetensi pegawai, belum lengkapnya penilaian risiko atas kegiatan prioritas, dan belum tuntasnya tindak lanjut hasil audit sebelumnya.',
          'Mohon arahan Inspektur Jenderal atas konsep laporan tersebut dan persetujuan untuk menyampaikannya kepada %s.' % M['kepala_e1'],
          'Demikian disampaikan, atas perhatian Bapak/Ibu diucapkan terima kasih.'],
         ('Inspektur I', M['inspektur']['nama'], M['inspektur']['nip']))
    nota('Nota Dinas Inspektur Jenderal ke Kepala Eselon I', M['irjen']['jabatan'], M['kepala_e1'],
         'Hasil Audit Kinerja pada ' + M['auditi'], 'ND-001/IJ/2026 (fiktif)',
         ['Sesuai Surat Tugas Nomor %s tanggal %s, Inspektorat Jenderal telah melaksanakan audit kinerja pada %s. Laporan Hasil Audit terlampir.' % (M['st_no'], M['st_tgl'], M['auditi']),
          'Atas temuan dalam laporan tersebut, mohon Saudara memerintahkan Direktur Pengelolaan Contoh untuk melaksanakan seluruh rekomendasi dan menyampaikan hasil tindak lanjutnya kepada Inspektur Jenderal.',
          'Demikian disampaikan untuk dilaksanakan.'],
         ('Inspektur Jenderal', M['irjen']['nama'], M['irjen']['nip']))

if __name__ == '__main__':
    for i, k in enumerate(KKA, 1): kka_doc(k, i)
    dtha(); lha(); routing(); notas()
    print(sorted(os.listdir(OUT)))
