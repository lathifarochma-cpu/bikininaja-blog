---
judul: Digitalisasi Proses Bisnis: Mulai dari Mana di Awal Tahun
ringkas: Digitalisasi proses bisnis sebaiknya dimulai dari satu proses kecil. Ini urutannya: petakan, ukur, pilih alat yang pas, uji coba, lalu perluas.
slug: digitalisasi-proses-bisnis
tanggal: 2027-01-07 17:00
kategori: Otomatisasi
tag: digitalisasi, otomatisasi, google sheets, appsheet, uu pdp
kata_kunci: digitalisasi proses bisnis
penulis: BikininAja
status: terbit
---

Digitalisasi proses bisnis sebaiknya dimulai dari satu proses, bukan seluruh perusahaan sekaligus. Pilih proses yang banyak pekerjaan manual berulang dan punya penanggung jawab yang jelas, catat berapa lama dan seberapa sering salah prosesnya sekarang, lalu pilih alat paling sederhana yang cukup: Google Sheets dengan Apps Script, AppSheet, Zapier atau Make, atau aplikasi kustom. Uji coba di satu tim, ukur hasilnya, baru perluas. Sejak awal, perhitungkan juga data pribadi yang ikut diproses.

Awal tahun adalah saat yang wajar untuk memulai, karena anggaran dan target baru sedang disusun. Artikel ini untuk pemilik perusahaan dan manajer operasional yang ingin mengurangi pekerjaan manual tanpa proyek besar yang berlarut-larut.

## Langkah 1: Petakan proses yang berjalan sekarang

Sebelum memilih alat, tulis dulu proses yang ada apa adanya, bukan versi idealnya. Cukup di kertas atau spreadsheet, dengan kolom berikut:

- **Pemicu.** Apa yang memulai proses? Misalnya pesanan masuk, permintaan cuti, atau tagihan pemasok datang.
- **Langkah.** Siapa melakukan apa, dengan alat apa (WhatsApp, email, kertas, Excel).
- **Serah terima.** Di titik mana pekerjaan pindah dari satu orang atau divisi ke yang lain.
- **Hasil akhir.** Apa yang dianggap selesai, misalnya barang terkirim atau tagihan dibayar.

Ajak orang yang benar-benar mengerjakan proses itu setiap hari. Mereka yang tahu langkah tidak resmi, misalnya rekap ulang di Excel pribadi atau konfirmasi lewat telepon, yang sering tidak tercatat di SOP.

## Langkah 2: Pilih satu proses untuk digitalisasi proses bisnis pertama

Dari hasil pemetaan, biasanya terlihat beberapa kandidat. Pakai kriteria ini untuk memilih yang pertama:

| Kriteria | Kenapa penting |
|---|---|
| Banyak pekerjaan manual berulang | Di sinilah waktu paling banyak terbuang, misalnya menyalin data dari pesan ke spreadsheet |
| Punya pemilik proses yang jelas | Ada satu orang yang berwenang memutuskan perubahan dan bertanggung jawab atas hasilnya |
| Aturannya bisa ditulis | Langkah yang jelas lebih mudah diotomatiskan dan diuji |
| Dampaknya terasa tetapi tidak kritis | Kalau uji coba bermasalah, operasional inti tidak lumpuh |
| Datanya sudah ada | Data di spreadsheet atau formulir lebih mudah dipakai daripada arsip kertas |

Contoh kandidat yang sering cocok: rekap permintaan penawaran, persetujuan pembelian kecil, laporan harian lapangan, atau input data dari dokumen. Untuk dokumen kertas atau PDF, baca artikel [OCR dokumen otomatis](/ocr-dokumen-otomatis/).

## Langkah 3: Ukur kondisi awal

Tanpa angka awal, Anda tidak bisa menilai apakah digitalisasi berhasil. Selama satu sampai dua minggu, catat:

- Berapa kali proses itu terjadi.
- Berapa lama satu putaran, dari pemicu sampai selesai.
- Berapa kali ada kesalahan, data hilang, atau pekerjaan harus diulang.
- Berapa jam kerja orang yang terpakai.

Angka ini milik perusahaan Anda sendiri, jadi lebih berguna daripada klaim umum dari vendor mana pun. Angka yang sama nanti dipakai untuk membandingkan hasil uji coba.

## Langkah 4: Pilih tingkat alat yang cukup

Mulailah dari alat paling sederhana yang menyelesaikan masalah. Alat yang terlalu canggih untuk proses kecil biasanya mahal dirawat dan jarang dipakai.

| Tingkat | Contoh alat | Cocok untuk |
|---|---|---|
| 1 | Google Sheets dengan Apps Script | Data sudah di Sheets, butuh notifikasi, rekap, atau laporan otomatis |
| 2 | AppSheet | Butuh tampilan aplikasi di ponsel untuk input data dan persetujuan, tanpa menulis kode |
| 3 | Zapier atau Make | Menghubungkan beberapa aplikasi yang berbeda, misalnya formulir, CRM, dan email |
| 4 | Aplikasi kustom | Proses kompleks, pengguna banyak, atau butuh integrasi dan kontrol akses khusus |

Beberapa catatan dari dokumentasi resmi:

- Menurut [ringkasan Apps Script dari Google](https://developers.google.com/apps-script/overview), Apps Script adalah platform untuk membuat aplikasi bisnis yang terhubung dengan Google Workspace. Ia bisa menambahkan menu khusus di Sheets, Docs, dan Forms, membuat fungsi dan makro untuk Sheets, menerbitkan aplikasi web, dan berinteraksi dengan layanan Google lain seperti Gmail, Calendar, dan Drive. Contoh penerapannya ada di artikel [Apps Script Google Sheets](/apps-script-google-sheets/).
- Halaman [AppSheet Automation di Google Cloud](https://cloud.google.com/appsheet/automation) menyebut bot bisa mendeteksi perubahan data, misalnya di Google Sheets, untuk memicu proses dan persetujuan. Google juga menyebut harga AppSheet dihitung berdasarkan jumlah pengguna, bukan jumlah otomatisasi atau aplikasi. Menurut [pusat bantuan AppSheet](https://support.google.com/appsheet/answer/11998993), beberapa fitur seperti mengirim email dan menjalankan bot terjadwal tidak berjalan penuh tanpa langganan berbayar. Pembahasan lengkapnya ada di artikel [AppSheet untuk perusahaan](/appsheet-untuk-perusahaan/).
- Untuk menghubungkan banyak aplikasi, bandingkan cara hitung pemakaiannya di artikel [Zapier atau Make](/zapier-atau-make/).
- Kalau sudah perlu aplikasi sendiri, timbang dulu antara membuat dan memakai SaaS di artikel [aplikasi internal perusahaan](/aplikasi-internal-perusahaan/).

## Langkah 5: Uji coba, lalu perluas

Jalankan versi pertama di satu tim selama periode yang disepakati, misalnya satu bulan. Selama uji coba:

1. **Tetapkan satu penanggung jawab** yang menampung keluhan dan usulan perbaikan.
2. **Jalankan proses lama sebagai cadangan** di minggu-minggu awal, supaya pekerjaan tidak terhenti kalau ada masalah.
3. **Bandingkan dengan angka awal** dari langkah 3: waktu per putaran, jumlah kesalahan, dan jam kerja.
4. **Tanyakan pengguna** apa yang masih merepotkan. Alat yang tidak dipakai karyawan sama saja dengan tidak ada.

Kalau hasilnya jelas lebih baik, perluas ke tim lain atau lanjut ke proses berikutnya dalam daftar. Kalau tidak, perbaiki atau hentikan. Uji coba yang dihentikan tetap berguna karena biayanya kecil dan Anda jadi tahu apa yang tidak cocok.

## Data pribadi dalam digitalisasi proses bisnis

Hampir setiap proses menyentuh data pribadi: nama dan nomor telepon pelanggan, data karyawan, atau kontak pemasok. [UU Nomor 27 Tahun 2022 tentang Pelindungan Data Pribadi](https://peraturan.bpk.go.id/Details/229798/uu-no-27-tahun-2022) diundangkan pada 17 Oktober 2022. Beberapa pasal yang relevan saat memindahkan proses ke sistem digital:

- **Keamanan (Pasal 35).** Pengendali data wajib melindungi dan memastikan keamanan data pribadi yang diprosesnya, melalui langkah teknis dan operasional. Dalam praktik, ini berarti mengatur siapa boleh membuka spreadsheet atau aplikasi, bukan membagikan tautan ke semua orang.
- **Pihak ketiga (Pasal 51).** Kalau pemrosesan diserahkan ke pihak lain, misalnya vendor aplikasi, prosesor wajib memproses data berdasarkan perintah pengendali. Atur hal ini dalam perjanjian dengan vendor.
- **Pemrosesan berisiko tinggi (Pasal 34).** Pengambilan keputusan otomatis yang berdampak signifikan, pemrosesan data pribadi yang bersifat spesifik, dan pemrosesan dalam skala besar termasuk yang mewajibkan penilaian dampak pelindungan data pribadi.

Bahas daftar ini dengan tim legal sebelum uji coba dimulai. Panduan yang lebih rinci untuk sisi website ada di artikel [UU PDP untuk website perusahaan](/uu-pdp-untuk-website-perusahaan/).

## Untuk perusahaan industri: acuan INDI 4.0

Kalau perusahaan Anda bergerak di manufaktur, Kementerian Perindustrian punya acuan pengukuran kesiapan transformasi menuju Industri 4.0. [Peraturan Menteri Perindustrian Nomor 21 Tahun 2020](https://peraturan.go.id/files/bn915-2020.pdf) mengatur penilaian mandiri INDI 4.0 dengan lima pilar: manajemen dan organisasi, orang dan budaya, produk dan layanan pintar, teknologi pintar, serta operasi pabrik. Hasilnya dibagi ke tingkat 0 sampai 4, dari belum siap sampai sudah menerapkan Industri 4.0. Pilar-pilar ini bisa dipakai sebagai daftar periksa untuk melihat bagian mana yang paling tertinggal. Periksa status terbaru peraturannya sebelum dipakai untuk keperluan resmi.

## Kesalahan yang sering terjadi

- **Membeli alat dulu, memetakan proses belakangan.** Alat lalu dipaksakan ke proses yang belum jelas.
- **Mendigitalkan proses yang berantakan apa adanya.** Langkah yang tidak perlu sebaiknya dibuang dulu sebelum diotomatiskan.
- **Tidak ada pemilik proses.** Saat ada masalah, tidak ada yang berwenang memutuskan.
- **Akses data terlalu terbuka.** Spreadsheet berisi data pelanggan dibagikan dengan tautan yang bisa dibuka siapa saja.
- **Tidak mengukur kondisi awal.** Akhirnya sulit membuktikan apakah digitalisasi bermanfaat.

## Pertanyaan yang sering muncul

**Proses apa yang sebaiknya didigitalkan lebih dulu?** Proses dengan banyak pekerjaan manual berulang, pemilik yang jelas, aturan yang bisa ditulis, dan dampak yang terasa tetapi tidak mengganggu operasional inti kalau uji coba bermasalah.

**Apakah digitalisasi proses bisnis harus memakai aplikasi kustom?** Tidak. Banyak proses cukup dengan Google Sheets dan Apps Script atau AppSheet. Aplikasi kustom baru layak kalau prosesnya kompleks, penggunanya banyak, atau butuh kontrol akses dan integrasi khusus.

**Apa hubungan UU PDP dengan digitalisasi?** Saat proses pindah ke sistem digital, data pribadi ikut diproses di sana. UU Nomor 27 Tahun 2022 mewajibkan pengendali data menjaga keamanan data yang diprosesnya dan mengatur kewajiban pihak lain yang memproses data atas perintah perusahaan.

## Langkah berikutnya

Jadwalkan satu sesi di minggu pertama kerja untuk memetakan tiga proses yang paling sering dikeluhkan tim, lalu pilih satu dengan tabel kriteria di atas. Mulai catat angka awalnya minggu itu juga.

Kalau proses yang terpilih sudah berjalan di spreadsheet, lihat [layanan otomatisasi Sheets BikininAja](https://bikininaja.com/layanan/otomatisasi-sheet) sebagai salah satu titik awal.
