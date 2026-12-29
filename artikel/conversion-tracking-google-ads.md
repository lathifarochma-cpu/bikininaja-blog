---
judul: Conversion Tracking Google Ads: Panduan untuk Situs Lead
ringkas: Cara menyiapkan dan mengecek conversion tracking Google Ads untuk formulir, klik WhatsApp, dan telepon: Google tag, GTM, impor GA4, dan konversi utama.
slug: conversion-tracking-google-ads
tanggal: 2027-01-07 12:00
kategori: Iklan
tag: google ads, pelacakan konversi, google tag, enhanced conversions, lead b2b
kata_kunci: conversion tracking google ads
penulis: BikininAja
status: terbit
---

Conversion tracking Google Ads adalah cara memberi tahu Google Ads tindakan apa yang dianggap berhasil di website Anda, misalnya formulir permintaan penawaran terkirim, tombol WhatsApp diklik, atau nomor telepon ditekan. Untuk situs yang tujuannya mencari lead, penyiapannya ada tiga bagian: pasang Google tag di semua halaman, buat aksi konversi untuk setiap tindakan penting, lalu tandai mana yang jadi konversi utama untuk bidding. Setelah itu, cek statusnya dengan Tag Assistant sebelum anggaran dinaikkan.

Tanpa pelacakan yang benar, laporan hanya menunjukkan klik dan biaya. Smart Bidding juga tidak punya sinyal yang jelas untuk dikejar. Artikel ini adalah panduan dasar penyiapan. Topik lanjutan seperti konversi offline, panggilan telepon, dan atribusi dibahas di artikel terpisah yang ditautkan di bawah.

## Cara kerja conversion tracking Google Ads

Menurut [bantuan Google Ads tentang Google tag](https://support.google.com/google-ads/answer/7548399?hl=en), Google tag bekerja bersama potongan kode lain, yaitu event snippet atau phone snippet. Google tag dipasang di semua halaman website, sedangkan event snippet memberi tahu Google tag kapan sebuah konversi dicatat. Untuk konversi website, event snippet dipasang di halaman konversinya sendiri.

Jadi secara sederhana:

- **Google tag** = kode dasar di semua halaman.
- **Event snippet** = penanda kejadian, misalnya halaman terima kasih terbuka atau tombol diklik.
- **Aksi konversi** = pengaturan di akun Google Ads yang menerima data itu.

## Tiga cara memasang: Google tag, GTM, atau impor GA4

Menurut [panduan Google Ads untuk menyiapkan konversi web](https://support.google.com/google-ads/answer/16560108?hl=en-GB), penyiapan dimulai dari menu Tujuan > Ringkasan, lalu memilih sumber data untuk konversi di website dan memindai domain Anda. Pemindaian itu mendeteksi apakah sudah ada Google tag atau properti Google Analytics yang tertaut.

| Cara | Cocok untuk | Catatan |
|---|---|---|
| Google tag berbasis URL | Konversi berupa halaman yang terbuka, misalnya halaman terima kasih setelah formulir | Tanpa kode tambahan, tetapi tidak untuk klik tombol |
| Google tag berbasis kode | Klik tombol atau tautan, nilai konversi, atau parameter khusus | Perlu orang yang bisa mengedit kode website |
| Google Tag Manager | Website yang tag-nya sudah dikelola lewat GTM | Ada tombol untuk mengimpor konfigurasi ke workspace GTM |
| Impor dari Google Analytics 4 | Perusahaan yang sudah rapi mengatur GA4 | Hanya event yang ditandai sebagai key event yang bisa diimpor |

Dua catatan dari halaman yang sama. Pertama, opsi impor dari Google Analytics bisa butuh 24 sampai 48 jam untuk muncul setelah akun ditautkan. Kedua, jangan memasang tag dua kali, misalnya lewat kode manual sekaligus plugin CMS, karena bisa menyebabkan konversi tercatat ganda.

Kalau website Anda sudah memakai GTM, ikuti aturan rapi yang dibahas di artikel [Google Tag Manager untuk perusahaan](/google-tag-manager-untuk-perusahaan/). Kalau ingin memakai key event GA4, penyiapannya ada di artikel [Google Analytics 4 untuk perusahaan](/google-analytics-4-untuk-perusahaan/).

## Konversi yang perlu dilacak di situs lead

### Formulir permintaan penawaran

Cara paling sederhana adalah mengarahkan formulir ke halaman terima kasih dengan alamat sendiri, lalu memakai metode berbasis URL. Panduan Google menyebut pemicu konversi bisa berupa membuka halaman tertentu atau menyelesaikan formulir. Pastikan halaman terima kasih hanya bisa dibuka setelah formulir benar-benar terkirim, supaya tidak tercatat dari kunjungan biasa.

### Klik tombol WhatsApp

Klik tombol tidak membuka halaman baru di website Anda, jadi perlu metode berbasis kode. Menurut [bantuan Google Ads tentang pelacakan klik](https://support.google.com/google-ads/answer/6331304?hl=en), Anda membuat aksi konversi jenis klik, memasang event snippet setelah Google tag, lalu menambahkan atribut onclick pada tombol atau tautan yang dilacak. Keduanya harus dipakai bersama agar konversi hanya tercatat saat tombol diklik.

Ingat, klik WhatsApp belum tentu jadi percakapan. Tandai konversi ini apa adanya, yaitu klik, dan cocokkan dengan jumlah chat yang benar-benar masuk. Cara membuat tombolnya dibahas di artikel [tombol WhatsApp di website](/tombol-whatsapp-di-website/).

### Klik nomor telepon

Untuk klik nomor telepon di versi seluler, [bantuan Google Ads tentang klik nomor telepon](https://support.google.com/adwords/answer/6095878?hl=en) menjelaskan alurnya: buat aksi konversi panggilan telepon, pilih opsi saat seseorang menelepon dengan mengklik nomor di website, lalu pasang Google tag dan event tag sesuai instruksi di akhir alur. Pilihan lain seperti panggilan dari iklan dibahas di artikel [konversi panggilan Google Ads](/konversi-panggilan-google-ads/).

## Konversi utama vs sekunder

Ini bagian yang paling sering salah diatur. Menurut [bantuan Google Ads tentang konversi utama dan sekunder](https://support.google.com/google-ads/answer/11461796?hl=en):

- **Konversi utama (primary)** dilaporkan di kolom Konversi dan dipakai untuk bidding, selama tujuan standarnya dipakai untuk bidding.
- **Konversi sekunder (secondary)** dilaporkan di kolom Semua konversi dan tidak dipakai untuk bidding. Pengecualiannya, konversi sekunder yang masuk tujuan kustom tetap dipakai untuk bidding.

Untuk situs B2B, jadikan tindakan yang paling dekat dengan penjualan sebagai konversi utama, misalnya formulir permintaan penawaran. Tindakan ringan seperti membuka halaman kontak atau mengunduh katalog lebih aman dijadikan sekunder, supaya Smart Bidding tidak mengejar tindakan yang murah tetapi jarang jadi penjualan.

## Enhanced conversions dan enhanced conversions for leads

Di langkah akhir penyiapan, panduan Google menyediakan tombol untuk menyalakan enhanced conversions di akun. Untuk bisnis yang penjualannya terjadi di luar website, ada versi khusus lead.

Menurut [bantuan Google Ads tentang enhanced conversions for leads](https://support.google.com/google-ads/answer/15713840?hl=en), fitur ini adalah versi lebih baru dari impor konversi offline yang memakai data yang diberikan pengguna, seperti alamat email. Website mengirim data lead yang sudah di-hash ke Google, lalu saat lead menjadi penjualan, Anda mengimpor data hash yang sama. Halaman itu juga menyebut bahwa mulai 15 Juni 2026, unggahan konversi offline dan enhanced conversions for leads dipindahkan ke Data Manager API.

Penjelasan lengkap tentang menghubungkan lead dengan penjualan di CRM ada di artikel [konversi offline Google Ads](/konversi-offline-google-ads/).

## Cara mengecek apakah pelacakan sudah jalan

Menurut [bantuan Google Ads tentang Tag Assistant](https://support.google.com/google-ads/answer/10989978?hl=en), Anda bisa memecahkan masalah aksi konversi yang berstatus Unverified, Tag inactive, atau Needs attention:

1. Buka Tujuan > Ringkasan, lalu pilih Semua konversi.
2. Arahkan kursor ke status, pilih Troubleshoot, lalu Continue.
3. Masukkan alamat halaman, pilih Connect, lalu buka halaman konversi.
4. Lakukan tindakan konversinya, misalnya kirim formulir uji.
5. Tinjau hasilnya, lalu tutup Tag Assistant.

Halaman yang sama menyebut aksi konversi yang terverifikasi dalam sesi itu akan muncul di akun setelah sekitar 30 menit, dan statusnya berubah menjadi Recording saat halaman menerima konversi. Laporan sendiri bisa butuh 3 sampai 24 jam untuk diperbarui, menurut [halaman pemecahan masalah status pelacakan](https://support.google.com/google-ads/answer/12674892?hl=en).

Setelah status beres, lakukan satu cek manual: bandingkan jumlah konversi di Google Ads dengan jumlah formulir atau chat yang benar-benar masuk dalam seminggu. Kalau angkanya jauh berbeda, kemungkinan ada tag ganda atau halaman terima kasih yang bisa dibuka tanpa mengisi formulir.

## Pertanyaan yang sering muncul

**Lebih baik pakai Google tag langsung atau impor dari GA4?** Keduanya bisa. Impor dari GA4 menjaga angka tetap sama di dua produk, tetapi hanya key event yang bisa diimpor. Google tag langsung memberi kendali lebih untuk klik tombol dan nilai konversi.

**Kenapa konversi di Google Ads lebih banyak dari lead di CRM?** Penyebab umum adalah tag terpasang dua kali, halaman terima kasih bisa dibuka langsung, atau klik WhatsApp dihitung sebagai lead padahal tidak jadi percakapan.

**Apakah conversion tracking Google Ads wajib sebelum memakai Smart Bidding?** Strategi bid yang mengejar konversi butuh data konversi untuk bekerja. Pembahasannya ada di artikel [strategi bidding Google Ads](/strategi-bidding-google-ads/), dan cara konversi diberi kredit dibahas di artikel [model atribusi Google Ads](/model-atribusi-google-ads/).

## Langkah berikutnya

Buat daftar semua tindakan di website Anda yang menandakan calon pembeli serius, tentukan satu atau dua sebagai konversi utama, lalu uji satu per satu dengan Tag Assistant.

Kalau halaman tujuan Anda belum punya halaman terima kasih atau tombol yang mudah dilacak, lihat [layanan website dan landing page BikininAja](https://bikininaja.com/layanan/website-landing-page).
