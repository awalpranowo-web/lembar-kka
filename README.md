# Lembar KKA

Aplikasi web satu halaman untuk menyusun Kertas Kerja Audit (KKA), lalu menghasilkan Daftar Temuan Hasil Audit (DTHA), Laporan Hasil Audit (LHA), routing slip, dan dua nota dinas. Dibuat sebagai final project MBCL Cohort 4.

> Seluruh data dalam repo ini fiktif. Bunyi kriteria berupa parafrase dan wajib diganti dengan kutipan persis dari naskah resmi sebelum dipakai.

## Cara memakai
1. Buka `app/index.html` di peramban (klik dua kali).
2. Masuk dengan NIP 18 digit dan kata sandi `123`. Contoh: `198001012005011001`.
3. Buka tab **Penugasan** dan isi identitas audit.
4. Buka tab **KKA**, pilih **Buat KKA baru**, lalu isi judul, kondisi, kriteria, sebab, akibat, rekomendasi.
5. Lihat kotak **Periksa KKA**. Tanda ✕ berarti ada butir yang belum terpenuhi.
6. Buka tab **DTHA**, **LHA**, **Routing Slip**, **Nota Dinas**, lalu pakai **Salin teks dokumen**.

## Mengunggah data dan kriteria (agar tidak mengetik ulang)
- **Data tabel:** di editor KKA, bagian d, unggah berkas `.csv`, `.tsv`, `.txt`, atau `.xlsx` (sheet pertama). Atau salin sel dari Excel lalu tempel ke kotak isi tabel.
- **Kriteria:** di editor KKA, bagian Impor kriteria, unggah naskah peraturan berformat teks (`.txt`) atau tempel teks dari PDF atau Word. Aplikasi memecahnya per pasal dan ayat (baris yang hanya berisi "Pasal N"), lalu Anda mencentang pasal yang dipakai. Bunyi yang masuk sama dengan teks naskah Anda.
- **Pindah perangkat:** simpan satu KKA ke `.json` dan muat kembali dari berkas itu.
- Membaca `.xlsx` memuat pustaka dari internet (jsDelivr), jadi butuh koneksi. Berkas PDF dan Word belum bisa diunggah langsung: salin teksnya lalu tempel.

## Mengunduh dokumen
Pada tab KKA (Lihat dokumen), DTHA, LHA, Routing Slip, dan Nota Dinas ada tombol **Unduh Word (.doc)** dan **Simpan PDF**. Berkas .doc dapat dibuka di Word; format tabel dan butirnya perlu dicek ulang di Word Anda. Untuk PDF, pilih "Simpan sebagai PDF" pada jendela cetak peramban.

## Isi repo
- `app/index.html`: aplikasi lengkap, tanpa server.
- `src/data.py`: data contoh (fiktif) sebagai sumber tunggal.
- `src/gen_docx.py`: pembuat berkas Word dari data (perlu `python-docx`).
- `src/app.template.html`: templat aplikasi.
- `contoh/`: keluaran Word contoh.

## Batasan
- Akun dan isian disimpan di peramban saja dan tidak diamankan seperti sistem sungguhan.
- Fitur lupa kata sandi hanya contoh tampilan; tidak ada email yang terkirim.
- Format nota dinas belum mengikuti naskah resmi; format lain mengikuti struktur Perirjen P.04/2017 (Lampiran 12, 14, 15, 20, 23).
- Pemeriksa menilai kelengkapan, bukan kebenaran isi.
