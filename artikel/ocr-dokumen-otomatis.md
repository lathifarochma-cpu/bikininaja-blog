---
judul: OCR Dokumen: Ubah Faktur dan PO Hasil Scan Jadi Data
ringkas: OCR dokumen mengubah faktur, surat jalan, dan PO hasil scan menjadi data di spreadsheet. Ini pilihan alat Google, tinjauan manusia, dan alurnya.
slug: ocr-dokumen-otomatis
tanggal: 2026-12-28 12:00
kategori: Otomatisasi
tag: otomatisasi dokumen, google document ai, google drive, faktur, spreadsheet
kata_kunci: ocr dokumen
penulis: BikininAja
status: terbit
---

OCR dokumen (optical character recognition) adalah teknologi yang membaca teks dari gambar atau PDF hasil scan, sehingga faktur, surat jalan, atau purchase order (PO) tidak perlu diketik ulang. Untuk perusahaan, manfaat terbesarnya bukan sekadar mengubah gambar menjadi teks, tetapi mengubah dokumen menjadi data terstruktur: nomor dokumen, tanggal, pemasok, dan nilai, yang langsung masuk ke spreadsheet atau sistem. Kuncinya ada tiga: memilih alat yang sesuai jenis dokumen, menyiapkan tinjauan manusia, dan merancang alur data sampai tujuan akhirnya.

Artikel ini untuk manajer keuangan, admin gudang, dan pemilik perusahaan distribusi, pabrik, atau kontraktor yang setiap hari menerima tumpukan dokumen kertas atau PDF dari pemasok dan pelanggan.

## Kenapa input manual dokumen jadi masalah

Admin yang mengetik ulang puluhan faktur per hari menghadapi tiga risiko: salah ketik angka, keterlambatan rekap, dan ketergantungan pada satu orang. Kalau admin itu cuti, rekap tertunda. Kalau ada salah ketik nilai faktur, selisihnya baru ketahuan saat rekonsiliasi.

OCR tidak menghilangkan semua pekerjaan manusia. Yang berubah adalah peran admin: dari mengetik menjadi memeriksa. Untuk volume dokumen yang besar, perubahan peran ini biasanya terasa.

## Pilihan alat OCR dokumen dari Google

### OCR bawaan Google Drive

Pilihan paling sederhana. Menurut [halaman bantuan Google Drive tentang konversi PDF dan foto ke teks](https://support.google.com/drive/answer/176692?hl=en), Anda bisa mengonversi PDF multi-halaman dan foto berformat JPEG, PNG, dan GIF. Caranya: klik kanan file di Google Drive, pilih Buka dengan, lalu Google Dokumen.

Beberapa batasan penting dari halaman yang sama:

- Ukuran file sebaiknya 2 MB atau lebih kecil.
- Tinggi teks sebaiknya minimal 10 piksel, dokumen harus tegak, dan gambar harus tajam dengan pencahayaan merata.
- Format seperti tebal, miring, ukuran huruf, dan baris baru kemungkinan dipertahankan. Tetapi daftar, **tabel**, kolom, catatan kaki, dan catatan akhir kemungkinan tidak terdeteksi.

Batasan tabel ini penting. Faktur dan PO hampir selalu berisi tabel barang. Jadi OCR Google Drive cocok untuk sesekali mengambil teks, bukan untuk rekap rutin yang butuh kolom rapi.

### Google Document AI

Untuk kebutuhan rutin dan volume besar, Google Cloud menyediakan Document AI. Menurut [dokumentasi Document AI](https://docs.cloud.google.com/document-ai/docs/overview), layanan ini mengubah data tidak terstruktur dari dokumen menjadi data terstruktur. Kemampuannya antara lain digitalisasi dengan OCR, ekstraksi teks dan tata letak, mengenali pasangan kunci dan nilai pada formulir serta tabel, dan mengklasifikasi jenis dokumen.

Document AI bekerja lewat **processor**. Setiap processor dipakai untuk jenis pekerjaan tertentu. Menurut [daftar processor Document AI](https://docs.cloud.google.com/document-ai/docs/invoice-parser), beberapa yang relevan:

| Processor | Kegunaan | Catatan bahasa Indonesia |
|---|---|---|
| Enterprise Document OCR | Ekstraksi teks dari dokumen | Bahasa Indonesia tercantum |
| Form Parser | Pasangan kunci dan nilai, tabel, entitas umum | Bahasa Indonesia tercantum |
| Custom Extractor | Ekstraksi kolom sesuai kebutuhan Anda | Tercantum, tetapi untuk ekstraksi dengan AI generatif hanya bahasa Inggris yang didukung resmi |
| Invoice Parser | Kolom faktur seperti nomor, pemasok, nilai, jatuh tempo | Bahasa Indonesia tidak tercantum dalam daftar bahasanya |

Catatan kolom terakhir penting untuk perusahaan di Indonesia. Halaman itu juga tidak mencantumkan processor khusus untuk PO atau surat jalan. Untuk dokumen berbahasa Indonesia, Form Parser atau Custom Extractor lebih masuk akal untuk diuji lebih dulu. Daftar bahasa bisa berubah, jadi cek halaman resminya saat Anda mulai.

Document AI adalah layanan Google Cloud dan butuh penyiapan teknis: proyek Google Cloud, pembuatan processor, dan integrasi. Menurut dokumentasinya, setiap processor yang dibuat mendapat endpoint tempat Anda mengirim dokumen. Periksa ketentuan biaya terbarunya di halaman resmi Google Cloud sebelum menyusun anggaran.

### Perbandingan singkat

| Aspek | OCR Google Drive | Google Document AI |
|---|---|---|
| Penyiapan | Langsung pakai | Perlu akun Google Cloud dan integrasi |
| Hasil | Teks di Google Dokumen | Data terstruktur per kolom |
| Tabel | Kemungkinan tidak terdeteksi | Form Parser mengenali tabel |
| Cocok untuk | Sesekali, volume kecil | Rutin, volume besar |

## Jangan lewatkan tinjauan manusia

OCR tidak selalu benar. Hasil scan miring, cap basah di atas angka, atau tulisan tangan bisa terbaca keliru. Karena itu, rancang tinjauan manusia sebagai bagian dari alur, bukan tambahan.

Praktik yang bisa diterapkan:

- **Tandai kolom kritis.** Nilai total, nomor faktur, dan tanggal jatuh tempo wajib diperiksa manusia sebelum diproses lebih lanjut.
- **Cocokkan dengan data lain.** Misalnya, nomor PO di faktur harus ada di daftar PO yang pernah Anda terbitkan. Kalau tidak cocok, masuk antrean periksa.
- **Simpan tautan ke file asli.** Setiap baris data sebaiknya punya tautan ke scan aslinya, supaya pemeriksa tidak perlu mencari.
- **Catat siapa yang menyetujui.** Kolom status seperti "perlu dicek", "sudah dicek", dan "ditolak" memudahkan audit.

## Alur OCR dokumen ke spreadsheet atau sistem

Contoh alur sederhana untuk faktur pemasok:

1. **Penerimaan.** Faktur masuk lewat email atau dipindai di kantor, lalu disimpan di satu folder Google Drive bersama.
2. **Pembacaan.** Sistem mengirim file baru ke processor OCR dan menerima hasilnya.
3. **Penulisan ke spreadsheet.** Kolom seperti nomor faktur, tanggal, pemasok, dan nilai ditulis ke Google Sheets, bersama tautan file asli dan status "perlu dicek".
4. **Tinjauan.** Admin memeriksa baris yang ditandai, memperbaiki bila perlu, lalu mengubah status.
5. **Lanjutan.** Data yang sudah dicek dipakai untuk rekap utang, laporan, atau diteruskan ke sistem akuntansi.

Kalau data sudah rapi di spreadsheet, membuat laporan menjadi jauh lebih mudah. Contohnya ada di panduan [dashboard laporan marketing Looker Studio](/dashboard-laporan-marketing-looker-studio/), yang prinsipnya juga berlaku untuk laporan operasional. Untuk gambaran otomatisasi berbasis formulir dan spreadsheet, lihat juga [rekap pesanan Google Form](/rekap-pesanan-google-form/).

## Daftar periksa sebelum mulai

- Kumpulkan 20 sampai 50 contoh dokumen nyata dari berbagai pemasok, termasuk yang kualitas scan-nya buruk.
- Tentukan kolom yang benar-benar dibutuhkan. Jangan mengekstrak semuanya.
- Uji alat pilihan pada contoh itu dan catat kolom mana yang sering salah.
- Tentukan siapa pemeriksa dan berapa lama batas waktu pemeriksaan.
- Atur hak akses folder dan spreadsheet. Dokumen keuangan sebaiknya hanya bisa dibuka tim terkait. Bila dokumen memuat data pribadi, perhatikan juga [UU PDP untuk website perusahaan](/uu-pdp-untuk-website-perusahaan/).

## Kesalahan yang sering terjadi

- **Langsung otomatis penuh tanpa pemeriksaan.** Satu angka keliru bisa ikut terbawa ke laporan dan pembayaran.
- **Kualitas scan diabaikan.** Halaman bantuan Google Drive sendiri menyarankan gambar tajam, tegak, dan kontras tinggi.
- **Memakai OCR biasa untuk dokumen bertabel.** Hasilnya teks berantakan yang tetap harus dirapikan manual.
- **Tidak menyimpan file asli.** Saat ada selisih, tim kesulitan menelusuri sumbernya.

## Pertanyaan yang sering muncul

**Apakah OCR dokumen bisa membaca tulisan tangan?** Hasilnya bervariasi dan sangat bergantung pada kerapian tulisan serta kualitas gambar. Untuk kolom penting yang ditulis tangan, siapkan pemeriksaan manusia.

**Apakah OCR Google Drive cukup untuk faktur?** Untuk sesekali mengambil teks, bisa. Untuk rekap rutin, kurang cocok karena menurut halaman bantuan Google, tabel kemungkinan tidak terdeteksi.

**Apakah Document AI mendukung bahasa Indonesia?** Menurut daftar processor Google, Enterprise Document OCR dan Form Parser mencantumkan bahasa Indonesia, sedangkan Invoice Parser tidak. Cek kembali halaman resmi karena daftar ini bisa berubah.

## Langkah berikutnya

Ambil 20 faktur atau PO dari bulan lalu, lalu coba konversi beberapa di antaranya dengan OCR Google Drive. Dari situ Anda bisa melihat seberapa jauh teks terbaca dan apakah perlu alat yang mengenali tabel.

Kalau Anda ingin alur dokumen ke spreadsheet yang rapi dan bisa diperiksa, lihat [layanan otomatisasi sheet BikininAja](https://bikininaja.com/layanan/otomatisasi-sheet).
