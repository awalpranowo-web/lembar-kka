# -*- coding: utf-8 -*-
"""Sumber data tunggal (FIKTIF) untuk aplikasi Lembar KKA dan dokumen Word.
Semua nama, NIP, nomor surat, dan angka adalah CONTOH rekaan.
Bunyi kriteria berupa PARAFRASE dan wajib diganti dengan kutipan persis dari naskah resmi."""
import json

TAG = "CONTOH – belum diverifikasi ke naskah resmi"

class F(float):
    def __str__(self): return ("%.1f" % self).replace(".", ",")
    __repr__ = __str__

def pct(a, b):
    return F(round(a * 100.0 / b, 1))

# ---- Data KKA 1: pelatihan pegawai
k1_rows = [["Subdirektorat Perencanaan", 12, 3], ["Subdirektorat Pelaksanaan", 10, 0],
           ["Subdirektorat Evaluasi", 14, 2], ["Subbagian Umum", 9, 1]]
k1_tot_p = sum(r[1] for r in k1_rows); k1_tot_t = sum(r[2] for r in k1_rows)
k1_table = {"cols": ["No", "Unit Kerja", "Jumlah Pegawai", "Pegawai yang Mengikuti Pelatihan", "Persentase (%)"],
            "rows": [[str(i + 1), r[0], str(r[1]), str(r[2]), str(pct(r[2], r[1]))] for i, r in enumerate(k1_rows)]
                    + [["", "Jumlah", str(k1_tot_p), str(k1_tot_t), str(pct(k1_tot_t, k1_tot_p))]]}

# ---- Data KKA 2: register risiko
k2_rows = [["Penyusunan rencana kerja", "Ada"], ["Pengelolaan anggaran", "Tidak ada"],
           ["Pelaksanaan kegiatan fisik", "Tidak ada"], ["Pengadaan barang dan jasa", "Ada"],
           ["Pengelolaan aset", "Tidak ada"], ["Pelaporan kinerja", "Ada"],
           ["Layanan kepada pemangku kepentingan", "Tidak ada"], ["Pemantauan dan evaluasi", "Tidak ada"]]
k2_ada = sum(1 for r in k2_rows if r[1] == "Ada")
k2_table = {"cols": ["No", "Kegiatan Prioritas", "Register Risiko"],
            "rows": [[str(i + 1), r[0], r[1]] for i, r in enumerate(k2_rows)]
                    + [["", "Kegiatan yang memiliki register risiko", "%d dari %d (%s%%)" % (k2_ada, len(k2_rows), pct(k2_ada, len(k2_rows)))]]}

# ---- Data KKA 3: tindak lanjut
tl = {"rekom": 12, "tuntas": 5, "proses": 4, "belum": 3}
assert tl["tuntas"] + tl["proses"] + tl["belum"] == tl["rekom"]
k3_table = {"cols": ["Nomor dan Tanggal LHA", "Jumlah Temuan", "Jumlah Rekomendasi", "Tuntas", "Dalam Proses", "Belum Ditindaklanjuti"],
            "rows": [["LHA-000/IJ/2025 tanggal 15 Maret 2025", "6", str(tl["rekom"]), str(tl["tuntas"]), str(tl["proses"]), str(tl["belum"])]]}

PJ = {"jabatan": "Direktur Pengelolaan Contoh", "nama": "Budi Santoso (nama fiktif)", "nip": "198001012005011001 (NIP fiktif)"}

REK_E1 = "Direktur Jenderal Contoh"

KKA = [
 {
  "id": "kka1", "no": "KKA-01/2026", "kode": "Kel. 2 Kelemahan sistem pengendalian intern",
  "judul": "Direktorat Pengelolaan Contoh belum menyusun rencana pengembangan kompetensi pegawai sebagai bagian dari kebijakan pembinaan sumber daya manusia pada lingkungan pengendalian.",
  "pengantar1": "Lingkungan pengendalian merupakan unsur pertama sistem pengendalian intern pemerintah dan menjadi dasar bagi unsur-unsur lainnya. Pimpinan instansi pemerintah berkewajiban menciptakan dan memelihara lingkungan tersebut, antara lain melalui kebijakan yang baik mengenai pembinaan sumber daya manusia. Kebijakan itu mencakup perencanaan pengembangan kompetensi agar pegawai mampu melaksanakan tugas dan fungsinya.",
  "pengantar2": "Berdasarkan penelaahan dokumen kepegawaian dan wawancara dengan pengelola kepegawaian, tidak ditemukan dokumen rencana pengembangan kompetensi pegawai. Pelatihan yang diikuti pegawai hanya bersumber dari tawaran pihak luar dan jumlahnya sangat terbatas. Dengan demikian, kebijakan pembinaan sumber daya manusia pada Direktorat Pengelolaan Contoh belum dilaksanakan secara terencana.",
  "tujuan": {"status": "belum dilaksanakan", "teks": "Tujuan penyusunan rencana pengembangan kompetensi pegawai adalah memastikan seluruh pegawai memperoleh kesempatan pengembangan yang sesuai dengan kebutuhan tugas dan fungsi unit kerjanya. Kegiatan ini belum dilaksanakan."},
  "pj": PJ,
  "data_intro": "Data keikutsertaan pegawai dalam pelatihan selama periode yang diaudit disajikan pada Tabel 1.",
  "data_judul": "Tabel 1. Keikutsertaan Pegawai dalam Pelatihan Tahun 2025",
  "data_table": k1_table,
  "data_sumber": "Sumber: data kepegawaian Direktorat Pengelolaan Contoh (data fiktif untuk contoh).",
  "kelemahan_intro": "Hasil analisis atas data tersebut menunjukkan perbedaan antara kondisi dan ketentuan sebagai berikut.",
  "seharusnya": "Pimpinan instansi menciptakan dan memelihara lingkungan pengendalian melalui kebijakan pembinaan sumber daya manusia yang direncanakan.",
  "kenyataannya": "Direktorat tidak memiliki rencana pengembangan kompetensi pegawai. Dari %d pegawai, hanya %d pegawai (%s%%) yang mengikuti pelatihan, dan Subdirektorat Pelaksanaan tidak mengirimkan satu pun pegawai." % (k1_tot_p, k1_tot_t, pct(k1_tot_t, k1_tot_p)),
  "simpulan": "Dengan demikian, Direktorat Pengelolaan Contoh belum menyusun rencana pengembangan kompetensi pegawai sebagai bagian dari kebijakan pembinaan sumber daya manusia.",
  "kriteria": [
    {"jenis": "pp", "nomor_tahun": "Peraturan Pemerintah Nomor 60 Tahun 2008", "tentang": "Sistem Pengendalian Intern Pemerintah",
     "butir": [{"pasal": "Pasal 4", "ayat": "Tanpa ayat", "bunyi": "Pimpinan Instansi Pemerintah wajib menciptakan dan memelihara lingkungan pengendalian yang menimbulkan perilaku positif dan kondusif untuk penerapan Sistem Pengendalian Intern dalam lingkungan kerjanya, melalui:\na.\tpenegakan integritas dan nilai etika;\nb.\tkomitmen terhadap kompetensi;\nc.\tkepemimpinan yang kondusif;\nd.\tpembentukan struktur organisasi yang sesuai dengan kebutuhan;\ne.\tpendelegasian wewenang dan tanggung jawab yang tepat;\nf.\tpenyusunan dan penerapan kebijakan yang sehat tentang pembinaan sumber daya manusia;\ng.\tperwujudan peran aparat pengawasan intern pemerintah yang efektif; dan\nh.\thubungan kerja yang baik dengan instansi pemerintah terkait.\n[Disusun dari ringkasan, belum diverifikasi: samakan dengan naskah resmi. Huruf yang dilanggar: f.]"}]}
  ],
  "sebab": "Pimpinan Direktorat belum menetapkan pengembangan kompetensi pegawai sebagai prioritas dan belum menugaskan unit atau pejabat yang bertanggung jawab menyusun kebutuhan pelatihan. (Analisis tim audit; perlu dikonfirmasi lewat wawancara.)",
  "akibat": "Pegawai berpotensi tidak memiliki kompetensi yang sesuai kebutuhan tugas sehingga pelaksanaan kegiatan Direktorat tidak mencapai mutu yang diharapkan, dan kesempatan pengembangan tidak terdistribusi secara adil antarunit.",
  "tanggapan": "Belum diperoleh. Tanggapan auditi dicantumkan setelah pembahasan temuan dalam pembicaraan akhir.",
  "rekomendasi": ["Memerintahkan Direktur Pengelolaan Contoh agar menetapkan penanggung jawab penyusunan rencana pengembangan kompetensi pegawai.", "Memerintahkan Direktur Pengelolaan Contoh agar menyusun dan menetapkan rencana pengembangan kompetensi pegawai berdasarkan analisis kebutuhan setiap unit kerja."]
 },
 {
  "id": "kka2", "no": "KKA-02/2026", "kode": "Kel. 2 Kelemahan sistem pengendalian intern",
  "judul": "Direktorat Pengelolaan Contoh belum mengidentifikasi dan menganalisis risiko atas seluruh kegiatan prioritas sehingga register risiko tidak tersedia pada sebagian kegiatan.",
  "pengantar1": "Penilaian risiko merupakan unsur kedua sistem pengendalian intern pemerintah. Pimpinan instansi pemerintah wajib melakukan penilaian risiko yang terdiri atas identifikasi risiko dan analisis risiko. Hasil penilaian itu menjadi dasar penentuan kegiatan pengendalian yang tepat.",
  "pengantar2": "Penelaahan atas delapan kegiatan prioritas menunjukkan bahwa hanya tiga kegiatan yang memiliki register risiko. Lima kegiatan lainnya tidak memiliki dokumen identifikasi maupun analisis risiko. Dengan demikian, penilaian risiko pada Direktorat Pengelolaan Contoh belum dilaksanakan atas seluruh kegiatan prioritas.",
  "tujuan": {"status": "telah dilaksanakan sebagian", "teks": "Tujuan penyusunan register risiko adalah mengidentifikasi dan menganalisis risiko yang dapat menghambat pencapaian tujuan kegiatan prioritas. Kegiatan ini baru dilaksanakan pada tiga dari delapan kegiatan prioritas."},
  "pj": PJ,
  "data_intro": "Status register risiko atas kegiatan prioritas Direktorat disajikan pada Tabel 2.",
  "data_judul": "Tabel 2. Status Register Risiko Kegiatan Prioritas Tahun 2025",
  "data_table": k2_table,
  "data_sumber": "Sumber: dokumen manajemen risiko Direktorat Pengelolaan Contoh (data fiktif untuk contoh).",
  "kelemahan_intro": "Hasil analisis atas data tersebut menunjukkan perbedaan antara kondisi dan ketentuan sebagai berikut.",
  "seharusnya": "Pimpinan melakukan penilaian risiko yang terdiri atas identifikasi dan analisis risiko atas seluruh kegiatan prioritas.",
  "kenyataannya": "Register risiko hanya tersedia pada %d dari %d kegiatan prioritas (%s%%). Kegiatan pengelolaan anggaran, pelaksanaan kegiatan fisik, pengelolaan aset, layanan, serta pemantauan dan evaluasi tidak memiliki register risiko." % (k2_ada, len(k2_rows), pct(k2_ada, len(k2_rows))),
  "simpulan": "Dengan demikian, Direktorat Pengelolaan Contoh belum mengidentifikasi dan menganalisis risiko atas seluruh kegiatan prioritas.",
  "kriteria": [
    {"jenis": "pp", "nomor_tahun": "Peraturan Pemerintah Nomor 60 Tahun 2008", "tentang": "Sistem Pengendalian Intern Pemerintah",
     "butir": [
       {"pasal": "Pasal 13", "ayat": "Ayat (1)", "bunyi": "Pimpinan Instansi Pemerintah wajib melakukan penilaian risiko. [Belum diverifikasi: samakan dengan naskah resmi]"},
       {"pasal": "Pasal 13", "ayat": "Ayat (2)", "bunyi": "Penilaian risiko terdiri atas identifikasi risiko dan analisis risiko. [Belum diverifikasi: samakan dengan naskah resmi]"}]}
  ],
  "sebab": "Direktorat belum memiliki pedoman internal dan pejabat penanggung jawab manajemen risiko, serta pimpinan belum memandang penilaian risiko sebagai bagian dari perencanaan kegiatan. (Analisis tim audit; perlu dikonfirmasi lewat wawancara.)",
  "akibat": "Risiko yang dapat menghambat pencapaian tujuan kegiatan berpotensi tidak terdeteksi sehingga kegiatan pengendalian tidak diarahkan pada risiko yang paling berpengaruh.",
  "tanggapan": "Belum diperoleh. Tanggapan auditi dicantumkan setelah pembahasan temuan dalam pembicaraan akhir.",
  "rekomendasi": ["Memerintahkan Direktur Pengelolaan Contoh agar menetapkan pejabat penanggung jawab manajemen risiko.", "Memerintahkan Direktur Pengelolaan Contoh agar menyusun register risiko untuk lima kegiatan prioritas yang belum memilikinya."]
 },
 {
  "id": "kka3", "no": "KKA-03/2026", "kode": "Kel. 1 Ketidakpatuhan terhadap peraturan",
  "judul": "Direktorat Pengelolaan Contoh belum menindaklanjuti sebagian rekomendasi hasil audit tahun sebelumnya sesuai batas waktu yang ditentukan.",
  "pengantar1": "Pemantauan merupakan unsur kelima sistem pengendalian intern pemerintah dan mencakup penyelesaian tindak lanjut atas rekomendasi hasil audit. Pimpinan instansi bertanggung jawab memastikan setiap rekomendasi diselesaikan secara tepat dan tepat waktu. Penyelesaian tersebut menjadi bukti bahwa kelemahan yang ditemukan telah diperbaiki.",
  "pengantar2": "Penelaahan atas laporan hasil audit tahun sebelumnya menunjukkan bahwa dari 12 rekomendasi, hanya 5 rekomendasi yang telah tuntas. Empat rekomendasi masih dalam proses dan tiga rekomendasi belum ditindaklanjuti. Dengan demikian, pemantauan tindak lanjut pada Direktorat Pengelolaan Contoh belum menjamin seluruh rekomendasi diselesaikan.",
  "tujuan": {"status": "telah dilaksanakan sebagian", "teks": "Tujuan tindak lanjut adalah memastikan kelemahan hasil audit sebelumnya diperbaiki. Kegiatan ini baru menyelesaikan 5 dari 12 rekomendasi."},
  "pj": PJ,
  "data_intro": "Perkembangan tindak lanjut atas laporan hasil audit tahun sebelumnya disajikan pada Tabel 3.",
  "data_judul": "Tabel 3. Perkembangan Tindak Lanjut Hasil Audit Tahun Sebelumnya",
  "data_table": k3_table,
  "data_sumber": "Sumber: pemantauan tindak lanjut Inspektorat dan Direktorat Pengelolaan Contoh (data fiktif untuk contoh).",
  "kelemahan_intro": "Hasil analisis atas data tersebut menunjukkan perbedaan antara kondisi dan ketentuan sebagai berikut.",
  "seharusnya": "Pimpinan menindaklanjuti seluruh rekomendasi hasil audit dan menyelesaikannya dalam batas waktu yang ditentukan.",
  "kenyataannya": "Dari %d rekomendasi, %d rekomendasi tuntas, %d rekomendasi dalam proses, dan %d rekomendasi belum ditindaklanjuti. Sebanyak %d rekomendasi (%s%%) belum tuntas." % (tl["rekom"], tl["tuntas"], tl["proses"], tl["belum"], tl["proses"] + tl["belum"], pct(tl["proses"] + tl["belum"], tl["rekom"])),
  "simpulan": "Dengan demikian, Direktorat Pengelolaan Contoh belum menindaklanjuti sebagian rekomendasi hasil audit tahun sebelumnya sesuai batas waktu yang ditentukan.",
  "kriteria": [
    {"jenis": "uu", "nomor_tahun": "Undang-Undang Nomor 1 Tahun 2004", "tentang": "Perbendaharaan Negara",
     "butir": [{"pasal": "Pasal 58", "ayat": "Ayat (1)", "bunyi": "Presiden selaku Kepala Pemerintahan mengatur dan menyelenggarakan sistem pengendalian intern di lingkungan pemerintahan secara menyeluruh untuk meningkatkan kinerja, transparansi, dan akuntabilitas pengelolaan keuangan negara. [Belum diverifikasi: samakan dengan naskah resmi]"}]},
    {"jenis": "pp", "nomor_tahun": "Peraturan Pemerintah Nomor 60 Tahun 2008", "tentang": "Sistem Pengendalian Intern Pemerintah",
     "butir": [{"pasal": "Pasal 43", "ayat": "Ayat (1)", "bunyi": "Pemantauan sistem pengendalian intern dilaksanakan melalui pemantauan berkelanjutan, evaluasi terpisah, dan tindak lanjut rekomendasi hasil audit dan reviu lainnya. [Belum diverifikasi: nomor pasal dan ayat perlu dicek ke naskah resmi]"}]}
  ],
  "sebab": "Direktorat belum memiliki mekanisme internal yang menetapkan penanggung jawab dan tenggat tindak lanjut untuk setiap rekomendasi serta belum memantau kemajuannya secara berkala. (Analisis tim audit; perlu dikonfirmasi lewat wawancara.)",
  "akibat": "Kelemahan yang telah ditemukan pada audit sebelumnya berpotensi terulang dan tetap menghambat pencapaian tujuan Direktorat.",
  "tanggapan": "Belum diperoleh. Tanggapan auditi dicantumkan setelah pembahasan temuan dalam pembicaraan akhir.",
  "rekomendasi": ["Memerintahkan Direktur Pengelolaan Contoh agar menetapkan penanggung jawab dan tenggat penyelesaian untuk setiap rekomendasi yang belum tuntas.", "Memerintahkan Direktur Pengelolaan Contoh agar melaporkan kemajuan tindak lanjut kepada Inspektorat setiap bulan sampai seluruh rekomendasi tuntas."]
 }
]

META = {
 "app": "Lembar KKA",
 "auditi": "Direktorat Pengelolaan Contoh", "e1": "Direktorat Jenderal Contoh", "kementerian": "Kementerian Contoh",
 "alamat": "Jalan Contoh Nomor 1, Jakarta (alamat fiktif)",
 "tahun": "2026", "st_no": "ST-000/IJ/2026", "st_tgl": "5 Januari 2026", "pka": "PKA-000/IJ/2026", "kartu": "KP-000/IJ/2026",
 "sasaran": "Efektivitas penerapan sistem pengendalian intern pada Direktorat Pengelolaan Contoh",
 "periode": "1 Januari sampai dengan 31 Desember 2025", "tanggal_susun": "10 Februari 2026",
 "disusun": "Siti Rahma (auditor fiktif)", "direviu": "Andi Wijaya (ketua tim fiktif)",
 "tim": {"dalnis": "Dewi Lestari (pengendali teknis fiktif)", "ketua": "Andi Wijaya (ketua tim fiktif)", "anggota": ["Siti Rahma (auditor fiktif)", "Rudi Hartono (auditor fiktif)"]},
 "inspektur": {"jabatan": "Inspektur I", "nama": "Hendra Gunawan (fiktif)", "nip": "197501012000121001 (NIP fiktif)"},
 "irjen": {"jabatan": "Inspektur Jenderal", "nama": "Maya Anggraini (fiktif)", "nip": "197001012000032001 (NIP fiktif)"},
 "kepala_e1": "Direktur Jenderal Contoh", "alamat_e1": "Jakarta",
 "lha_no": "LHA-000/IJ/2026 (nomor MERAPI fiktif)", "lha_tgl": "Maret 2026",
 "waktu": "Pelaksanaan audit selama 20 hari kerja, tanggal 12 Januari sampai dengan 6 Februari 2026.",
 "dasar": "Surat Tugas Inspektur Jenderal Nomor ST-000/IJ/2026 tanggal 5 Januari 2026 (nomor fiktif).",
 "tujuan_audit": "Menilai efektivitas penerapan sistem pengendalian intern pada Direktorat Pengelolaan Contoh.",
 "ruang": "Penerapan unsur lingkungan pengendalian, penilaian risiko, dan pemantauan pada periode 1 Januari sampai dengan 31 Desember 2025.",
 "standar": "Standar Audit Intern Pemerintah Indonesia yang berlaku. [wajib diverifikasi ke naskah resmi]",
 "metode": "Penelaahan dokumen, wawancara, dan analisis data kepegawaian, manajemen risiko, serta tindak lanjut.",
 "tanggung_jawab": "Kepala Direktorat bertanggung jawab atas kebenaran data dan informasi yang disampaikan kepada tim audit. Tim audit bertanggung jawab atas simpulan yang diberikan.",
 "uraian": "Direktorat Pengelolaan Contoh merupakan unit kerja pada Direktorat Jenderal Contoh yang melaksanakan fungsi pengelolaan. Uraian singkat berisi dasar pembentukan, tugas dan fungsi, pelaksanaan program prioritas, serta realisasi kegiatan dan keuangan. (Isi dengan data auditi sebenarnya.)",
 "capaian": "Pada periode yang diaudit tidak ditemukan kegiatan yang memenuhi kaidah capaian kinerja untuk dilaporkan dalam contoh ini.",
 "hal_lain": "Tidak ada hal lain yang perlu diperhatikan dalam contoh ini.",
 "tl_rows": [["LHA-000/IJ/2025 tanggal 15 Maret 2025", "6", "12", "-", "5", "4", "3", "-", "-", "4", "3", "-"]],
 "tl_cols_note": "Kolom: Nomor dan tanggal LHA; Jumlah (Temuan, Rekomendasi, KN Rp); Progres (Tuntas, Dalam Proses, Belum Ditindaklanjuti, KN Rp); Sisa (Temuan, Dalam Proses, Belum Ditindaklanjuti, KN Rp).",
 "routing": [
   ["Penyusunan konsep laporan oleh ketua tim", "Ketua Tim"], ["Reviu konsep oleh pengendali teknis", "Pengendali Teknis"],
   ["Perbaikan konsep berdasarkan hasil reviu", "Ketua Tim"], ["Penelaahan oleh Inspektur", "Inspektur"],
   ["Penyampaian kepada Inspektur Jenderal", "Inspektur"], ["Arahan Inspektur Jenderal", "Inspektur Jenderal"],
   ["Penandatanganan laporan", "Inspektur Jenderal"], ["Pemberian nomor laporan", "Sekretariat"], ["Pendistribusian laporan", "Sekretariat"]],
 "catatan": TAG,
}

if __name__ == "__main__":
    json.dump({"meta": META, "kka": KKA}, open("/home/claude/build/data.json", "w"), ensure_ascii=False, indent=1)
    print("ok", len(KKA), "KKA", k1_tot_p, k1_tot_t, pct(k1_tot_t, k1_tot_p), k2_ada, tl)
