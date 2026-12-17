---
judul: Dashboard Laporan Marketing Otomatis dengan Looker Studio
ringkas: Dashboard laporan marketing di Looker Studio menarik data iklan otomatis dan mengirim PDF terjadwal ke direksi. Ini cara menyusun dan batasnya.
slug: dashboard-laporan-marketing-looker-studio
tanggal: 2026-12-18 12:00
kategori: Otomatisasi
tag: looker studio, data studio, laporan marketing, google ads, dashboard
kata_kunci: dashboard laporan marketing
penulis: BikininAja
status: terbit
---

Dashboard laporan marketing di Looker Studio adalah laporan yang mengambil data langsung dari sumbernya, misalnya Google Ads, lalu memperbaruinya sendiri dan bisa dikirim otomatis sebagai PDF ke email direksi sesuai jadwal. Dengan begitu, tim tidak perlu lagi menyalin angka dari beberapa platform ke spreadsheet setiap minggu. Caranya: sambungkan sumber data, susun halaman laporan sesuai pertanyaan manajemen, lalu atur jadwal pengiriman.

Artikel ini untuk perusahaan yang punya beberapa kanal iklan atau beberapa akun, dan laporan bulanannya masih disusun manual.

Catatan nama: dokumentasi Google kini memakai nama Data Studio untuk produk yang banyak dikenal sebagai Looker Studio. Di artikel ini kami memakai nama Looker Studio karena nama itu yang masih paling sering dicari.

## Kenapa perusahaan butuh dashboard laporan marketing

Laporan manual biasanya punya tiga masalah: terlambat karena menunggu orang sempat menyusunnya, rawan salah salin, dan setiap orang membaca angka yang berbeda versinya. Dashboard yang tersambung ke sumber data mengurangi ketiga masalah itu, karena semua pihak melihat angka dari sumber yang sama.

Yang perlu diingat: dashboard hanya menampilkan data. Ia tidak menggantikan analisis. Tetap perlu ada orang yang membaca angka, menjelaskan penyebab perubahan, dan mengusulkan langkah berikutnya.

## Menyambungkan Google Ads ke Looker Studio

Menurut [panduan Google untuk menyambungkan Google Ads](https://docs.cloud.google.com/looker/docs/studio/connect-to-google-ads?authuser=2), langkahnya:

1. Masuk ke Looker Studio, klik **Create**, lalu pilih **Data Source**.
2. Pilih konektor Google Ads. Kalau diminta, izinkan akses ke akun Anda.
3. Klik **ALL ACCOUNTS**, lalu pilih akun berdasarkan ID atau nama. Anda bisa memilih akun biasa atau akun manajer.
4. Pilih **Overall Account Fields** untuk menggabungkan semua kolom Google Ads dalam satu daftar.
5. Klik **CONNECT**, lalu **CREATE REPORT** untuk mulai menyusun laporan.

Hal penting soal akses dari panduan yang sama:

- Satu sumber data bisa tersambung ke satu akun Google Ads yang Anda punya aksesnya.
- Pemilik akun manajer (MCC) bisa melaporkan hingga 50 sub-akun per sumber data.
- Pembaca laporan juga harus punya akses ke akun manajer dan sub-akun yang dipilih untuk bisa melihat datanya.
- Kalau mata uang antar-akun berbeda, kolom pendapatan dikonversi ke mata uang akun manajer teratas.

Poin akses ini sering terlewat. Direksi yang tidak punya akses ke akun Google Ads bisa melihat laporan kosong. Solusinya diatur saat menyusun izin laporan dan sumber data, jadi bahas dengan orang yang mengelola akun iklan.

## Isi dashboard yang berguna untuk manajemen

Susun dashboard berdasarkan pertanyaan yang biasa diajukan manajemen, bukan berdasarkan semua metrik yang tersedia. Contoh susunan halaman:

| Halaman | Pertanyaan yang dijawab | Contoh isi |
|---|---|---|
| Ringkasan | Berapa yang dibelanjakan dan apa hasilnya? | Biaya, jumlah prospek, biaya per prospek, tren bulanan |
| Per kanal | Kanal mana yang paling efisien? | Perbandingan Google, Meta, dan kanal lain |
| Per kampanye | Kampanye mana yang perlu ditambah atau dikurangi? | Tabel kampanye dengan biaya dan hasil |
| Kualitas prospek | Berapa prospek yang benar-benar diproses sales? | Data dari CRM atau spreadsheet tim penjualan |

Halaman kualitas prospek membutuhkan data penjualan. Kalau konversi offline sudah dikirim ke Google Ads, angka itu bisa ikut tampil. Penjelasannya ada di [konversi offline Google Ads](/konversi-offline-google-ads/). Kalau data penjualan masih di spreadsheet, spreadsheet itu juga bisa dijadikan sumber data, seperti pola di artikel [rekap pesanan Google Form ke Google Sheets](/rekap-pesanan-google-form/).

## Kirim laporan otomatis ke email

Menurut [panduan Google tentang jadwal pengiriman laporan otomatis](https://docs.cloud.google.com/data-studio/schedule-automatic-report-delivery?hl=id), Anda bisa mengirim PDF laporan secara berkala ke diri sendiri dan pemangku kepentingan. Langkahnya: buka laporan, klik **Share**, pilih ikon jadwal, tambahkan penerima dan halaman yang ingin dikirim, atur tanggal mulai dan frekuensi, lalu klik **Schedule**.

Batas yang perlu diketahui dari panduan tersebut:

| Ketentuan | Versi gratis | Versi Pro |
|---|---|---|
| Frekuensi | Paling sering sekali sehari | Hingga sekali per jam |
| Jumlah jadwal per laporan | Satu | Hingga 200 |
| Penerima per jadwal | Hingga 50 alamat email | Hingga 50 alamat email |
| Tujuan pengiriman | Email | Email, Google Chat, atau Slack |

Ada juga kuota email harian dan bulanan untuk akun gratis, dan jadwal berjalan memakai kredensial orang yang terakhir menyimpannya. Kalau orang itu kehilangan akses, misalnya karena keluar dari perusahaan, jadwal akan gagal sampai ada orang lain dengan akses edit yang mengambil alih. Karena itu, simpan laporan penting di akun perusahaan, bukan akun pribadi karyawan.

## Atur akses dan kepemilikan laporan

Dashboard laporan marketing berisi data biaya dan performa yang sensitif bagi perusahaan, jadi pengaturan aksesnya perlu dipikirkan sejak awal:

- **Simpan laporan di akun perusahaan.** Buat laporan dan sumber datanya dengan akun milik perusahaan, bukan akun pribadi karyawan atau vendor.
- **Bedakan hak lihat dan hak ubah.** Direksi dan manajer cukup diberi akses lihat. Hak ubah hanya untuk orang yang bertanggung jawab merawat laporan.
- **Perhatikan kredensial sumber data.** Laporan bisa menampilkan data memakai kredensial pemilik sumber data. Kalau pemilik itu kehilangan akses ke akun iklan, grafik di laporan bisa ikut kosong.
- **Catat siapa perawatnya.** Tulis nama tim atau jabatan yang mengurus laporan di halaman pertama, supaya penerima tahu harus bertanya ke mana kalau angka terlihat janggal.

Dengan aturan ini, laporan tetap bisa dipakai walaupun ada pergantian karyawan atau vendor iklan.

## Kesalahan yang sering terjadi

- **Terlalu banyak grafik.** Direksi butuh jawaban cepat, bukan puluhan grafik. Mulai dari satu halaman ringkasan.
- **Definisi metrik tidak sama.** Sepakati dulu apa yang disebut "prospek" dan "penjualan" sebelum dashboard dibuat.
- **Laporan di akun pribadi.** Saat karyawan pindah, akses laporan ikut hilang.
- **Tidak ada catatan analisis.** Tambahkan kotak teks berisi penjelasan singkat setiap bulan.

## Pertanyaan yang sering muncul

**Berapa halaman dashboard yang ideal untuk direksi?** Mulai dari satu halaman ringkasan yang menjawab tiga pertanyaan utama. Direksi butuh jawaban cepat, bukan puluhan grafik.

**Bisakah laporan dikirim otomatis ke email?** Bisa. Looker Studio punya jadwal pengiriman PDF berkala ke penerima yang Anda tentukan.

**Kenapa laporan sebaiknya tidak dibuat di akun pribadi?** Saat karyawan pindah, akses laporan ikut hilang. Atur kepemilikan dan akses sejak awal.

## Langkah berikutnya

Tulis tiga pertanyaan yang paling sering diajukan direksi tentang iklan, lalu susun satu halaman dashboard yang menjawab ketiganya. Setelah itu baru tambahkan halaman lain.

Kalau Anda ingin dibantu menyusun laporan iklan yang rapi dan otomatis, lihat [jasa iklan BikininAja](https://bikininaja.com/jasa-iklan) atau baca [pertanyaan yang sering diajukan](https://bikininaja.com/faq).
