---
judul: Lead Scoring B2B: Cara Memilah Prospek untuk Tim Sales
ringkas: Lead scoring membantu tim sales B2B mendahulukan prospek paling potensial. Pelajari skor kecocokan, skor perilaku, contoh tabel, dan cara memulainya.
slug: lead-scoring-b2b
tanggal: 2026-12-22 12:00
kategori: Otomatisasi
tag: crm, kualifikasi prospek, tim sales, otomatisasi marketing, b2b
kata_kunci: lead scoring
penulis: BikininAja
status: terbit
---

Lead scoring adalah cara memberi nilai angka pada setiap prospek supaya tim sales tahu siapa yang perlu dihubungi lebih dulu. Nilainya biasanya gabungan dua hal: **skor kecocokan**, yaitu seberapa mirip prospek dengan pembeli ideal Anda (ukuran perusahaan, industri, jabatan), dan **skor perilaku**, yaitu seberapa aktif prospek menunjukkan minat (meminta penawaran, membuka email, mengunjungi halaman harga). Anda tidak perlu langsung membeli sistem mahal. Banyak perusahaan bisa memulainya di spreadsheet, lalu memindahkannya ke CRM ketika aturannya sudah teruji.

Artikel ini untuk perusahaan B2B yang prospeknya datang dari iklan, website, pameran, atau WhatsApp, dan tim sales-nya mulai kewalahan memilah mana yang serius.

## Kenapa perusahaan B2B butuh lead scoring

Ketika prospek masih sedikit, tim sales bisa menghubungi semuanya. Begitu iklan berjalan dan prospek masuk setiap hari, muncul masalah:

- Prospek besar menunggu terlalu lama karena sales sibuk dengan pertanyaan kecil.
- Marketing merasa sudah mengirim banyak prospek, sales merasa kualitasnya buruk.
- Tidak ada kesepakatan kapan prospek dianggap "siap diserahkan" ke sales.

Lead scoring memberi bahasa yang sama antara marketing dan sales. Prospek dengan skor tinggi dihubungi lebih dulu, prospek dengan skor rendah dirawat dulu dengan konten atau pengingat.

## Dua jenis skor: kecocokan dan perilaku

Dokumentasi resmi CRM memakai pembagian yang mirip. Menurut [Knowledge Base HubSpot tentang alat lead scoring](https://knowledge.hubspot.com/scoring/understand-the-lead-scoring-tool), skor keterlibatan (engagement) menilai prospek dari tindakan dan interaksinya, sedangkan skor kecocokan (fit) menilai dari informasi demografis lewat nilai properti. Ada juga skor gabungan yang memakai keduanya.

### Skor kecocokan (fit)

Pertanyaannya: apakah perusahaan dan orang ini mirip dengan pelanggan terbaik Anda? Kriteria yang umum:

- **Ukuran perusahaan:** jumlah karyawan, jumlah cabang, atau kapasitas produksi.
- **Industri:** sektor yang paling sering membeli dari Anda.
- **Jabatan:** pengambil keputusan, pemberi pengaruh, atau staf yang mengumpulkan informasi.
- **Lokasi:** wilayah yang bisa Anda layani.

### Skor perilaku (engagement)

Pertanyaannya: seberapa besar minat yang sedang ditunjukkan? Contohnya:

- Mengisi formulir permintaan penawaran.
- Meminta jadwal rapat atau kunjungan.
- Mengunduh katalog atau spesifikasi teknis.
- Membalas email atau pesan WhatsApp.

Menurut [panduan HubSpot tentang membangun lead score](https://knowledge.hubspot.com/scoring/build-lead-scores), poin bisa ditambah atau dikurangi, aturan perilaku bisa memakai batas waktu dan frekuensi, dan ada peluruhan skor (score decay) supaya aktivitas lama tidak terus membuat prospek terlihat "panas".

## Contoh tabel skor sederhana

Tabel berikut adalah **contoh ilustrasi**, bukan standar. Sesuaikan dengan data penjualan Anda sendiri.

| Kriteria | Kondisi | Poin |
|---|---|---|
| Ukuran perusahaan | Lebih dari 100 karyawan | +20 |
| Ukuran perusahaan | 20 sampai 100 karyawan | +10 |
| Industri | Termasuk 3 industri pembeli utama | +15 |
| Jabatan | Direktur, pemilik, atau kepala pengadaan | +20 |
| Jabatan | Pelajar atau pencari kerja | -30 |
| Perilaku | Mengisi formulir permintaan penawaran | +25 |
| Perilaku | Meminta jadwal rapat | +30 |
| Perilaku | Mengunduh katalog | +5 |
| Perilaku | Tidak ada aktivitas 60 hari | -10 |

Lalu tentukan ambang batas, juga sebagai contoh:

- **70 ke atas:** langsung dihubungi sales dalam hari yang sama.
- **40 sampai 69:** dihubungi dalam beberapa hari, atau dirawat dengan informasi tambahan.
- **Di bawah 40:** masuk daftar perawatan, belum diserahkan ke sales.

HubSpot memakai pendekatan label serupa. Menurut Knowledge Base-nya, skor gabungan diberi label A sampai C untuk kecocokan dan 1 sampai 3 untuk keterlibatan, sehingga prospek yang kurang cocok tetapi sangat aktif berlabel C1.

## Mulai di spreadsheet, lalu pindah ke CRM

### Tahap 1: spreadsheet

Buat satu sheet prospek dengan kolom ukuran perusahaan, industri, jabatan, sumber, dan aktivitas. Tambahkan kolom skor dengan rumus sederhana yang menjumlahkan poin. Kelebihannya, aturan mudah diubah dan semua orang bisa melihat logikanya.

Kalau prospek masuk dari formulir, datanya bisa langsung mengalir ke sheet. Pola dasarnya mirip dengan [rekap pesanan dari Google Form](/rekap-pesanan-google-form/).

### Tahap 2: CRM

Ketika aturannya sudah stabil dan volume prospek naik, pindahkan ke CRM. Keuntungannya: skor dihitung otomatis dari aktivitas email dan website, dan prospek bisa langsung dibagikan ke sales. Panduan HubSpot memberi contoh alur kerja yang membagikan kontak ke sales secara bergilir dan memberi notifikasi begitu skor mencapai ambang tinggi.

Ada juga pendekatan berbasis AI. Menurut [Salesforce Help tentang cara Einstein menilai lead](https://help.salesforce.com/s/articleView?id=sf.einstein_sales_els_how_it_works.htm&language=en_US&type=5), Einstein Lead Scoring menganalisis lead yang pernah dikonversi untuk menemukan pola, lalu membandingkan lead baru dengan pola itu. Model diperbarui setiap 10 hari dan skor diperbarui setidaknya setiap enam jam. Pendekatan seperti ini butuh riwayat konversi yang cukup, jadi data CRM yang rapi tetap jadi syarat utama.

Untuk menyambungkan prospek iklan ke CRM, baca [integrasi lead iklan ke CRM](/integrasi-lead-iklan-ke-crm/).

## Sinkron dengan tim sales

Sistem skor gagal kalau dibuat marketing sendirian. Langkah yang membantu:

1. **Ajak sales menyusun kriteria.** Tanyakan ciri prospek yang akhirnya membeli, dan ciri yang hampir selalu gagal.
2. **Sepakati definisi.** Misalnya, kapan prospek disebut "siap sales" dan berapa lama maksimal sebelum dihubungi.
3. **Beri jalur umpan balik.** Sales bisa menandai prospek skor tinggi yang ternyata tidak relevan.
4. **Kirim hasilnya balik ke iklan.** Prospek yang benar-benar menjadi penjualan bisa dikirim ke Google Ads lewat [konversi offline Google Ads](/konversi-offline-google-ads/).

## Evaluasi berkala lead scoring

Skor bukan rumus sekali jadi. Tinjau setiap kuartal, atau lebih cepat bila pasar berubah:

- Berapa persen prospek skor tinggi yang menjadi penawaran dan penjualan?
- Adakah prospek skor rendah yang ternyata membeli? Kriteria apa yang terlewat?
- Apakah ada kriteria yang tidak pernah berpengaruh dan bisa dihapus?

HubSpot juga menyarankan memantau riwayat dan kinerja skor untuk memperbaiki model. Prinsip ini berlaku walaupun Anda masih memakai spreadsheet.

## Kesalahan yang sering terjadi

- **Terlalu banyak kriteria.** Mulai dari 5 sampai 10 aturan yang paling bermakna.
- **Menghitung semua aktivitas sama.** Membuka email tidak setara dengan meminta rapat.
- **Tanpa poin negatif.** Pencari kerja dan pelajar ikut mendapat skor tinggi.
- **Tanpa peluruhan.** Prospek yang aktif setahun lalu masih terlihat panas hari ini.
- **Tidak pernah ditinjau.** Skor menjauh dari kenyataan penjualan.

## Pertanyaan yang sering muncul

**Apakah lead scoring wajib memakai CRM?** Tidak. Banyak perusahaan memulai di spreadsheet untuk menguji aturan, lalu pindah ke CRM ketika volume prospek naik.

**Berapa skor ideal untuk menyerahkan prospek ke sales?** Tidak ada angka baku. Tentukan bersama sales, lalu uji dan sesuaikan berdasarkan berapa banyak prospek skor tinggi yang benar-benar membeli.

**Apa bedanya skor kecocokan dan skor perilaku?** Skor kecocokan menilai siapa prospeknya, misalnya industri dan jabatan. Skor perilaku menilai apa yang dilakukan prospek, misalnya meminta penawaran atau rapat.

## Langkah berikutnya

Ambil 20 penjualan terakhir dan 20 prospek yang gagal, lalu duduk satu jam dengan tim sales untuk mencari perbedaan cirinya. Dari situ, susun tabel skor pertama Anda.

Kalau Anda ingin skor prospek dihitung otomatis di spreadsheet perusahaan, lihat layanan [otomatisasi sheet BikininAja](https://bikininaja.com/layanan/otomatisasi-sheet), atau [Lead Router](https://bikininaja.com/layanan/lead-router) untuk prospek yang masuk lewat WhatsApp.
