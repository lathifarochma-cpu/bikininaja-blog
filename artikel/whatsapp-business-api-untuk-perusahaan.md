---
judul: WhatsApp Business API di Indonesia: Cara Kerja dan Biaya
ringkas: WhatsApp Business API untuk perusahaan memungkinkan banyak agen, integrasi CRM, dan pesan template. Ini cara kerja, kategori biaya, dan kapan beralih.
slug: whatsapp-business-api-untuk-perusahaan
tanggal: 2026-12-17 12:00
kategori: Otomatisasi
tag: whatsapp business api, whatsapp business platform, cloud api, crm, layanan pelanggan
kata_kunci: whatsapp business api
penulis: BikininAja
diperbarui: 2026-12-23 21:30
status: terbit
---

WhatsApp Business API untuk perusahaan, yang resminya bernama WhatsApp Business Platform, adalah cara memakai WhatsApp lewat sistem, bukan lewat aplikasi di satu ponsel. Dengan API, banyak agen bisa membalas dari satu nomor, percakapan bisa masuk ke CRM, dan pesan seperti konfirmasi pesanan atau pengingat bisa dikirim otomatis. Biayanya dihitung per pesan yang terkirim, dengan tarif berbeda menurut kategori pesan dan kode negara penerima.

Artikel ini untuk perusahaan yang volume percakapan WhatsApp-nya sudah melewati kemampuan aplikasi WhatsApp Business biasa, misalnya tim sales dan layanan pelanggan dengan beberapa orang yang memegang satu nomor.

## Aplikasi WhatsApp Business atau WhatsApp Business API

Banyak perusahaan memulai dari aplikasi WhatsApp Business di ponsel. Fitur seperti [pesan otomatis WhatsApp Business](/pesan-otomatis-whatsapp-business/) dan [katalog WhatsApp Business](/katalog-whatsapp-business/) sudah cukup untuk volume kecil. Tanda-tanda perusahaan perlu beralih ke API:

| Situasi | Aplikasi WhatsApp Business | WhatsApp Business API |
|---|---|---|
| Satu nomor dipegang banyak orang | Terbatas, rawan bentrok | Dirancang untuk banyak agen lewat sistem |
| Integrasi dengan CRM atau sistem pesanan | Manual | Lewat API dan webhook |
| Pesan otomatis dari sistem (notifikasi pesanan) | Tidak tersedia | Lewat pesan template |
| Laporan kinerja tim | Terbatas | Bisa dibangun di sistem Anda |

Menurut [dokumentasi Meta tentang WhatsApp Business Platform](https://developers.facebook.com/documentation/business-messaging/whatsapp/about-the-platform), platform ini memungkinkan bisnis berkomunikasi dengan pelanggan dalam skala besar. Inti teknisnya adalah Cloud API yang dibangun di atas Graph API dan memakai HTTP, JSON, serta webhook.

## Cara kerja WhatsApp Business API untuk perusahaan

Beberapa konsep yang perlu dipahami sebelum memulai, menurut dokumentasi Meta:

- **Business portfolio.** Wadah untuk akun WhatsApp dan akun pesan Anda. Business portfolio wajib dimiliki untuk memakai platform ini, dan verifikasi bisnis bisa membuka fungsi yang lebih baik.
- **Nomor bisnis dan nama tampilan.** Nama tampilan melekat pada nomor telepon, bukan pada portfolio.
- **Jendela layanan pelanggan (customer service window).** Saat pengguna mengirim pesan atau menelepon bisnis Anda, jendela 24 jam terbuka. Selama jendela terbuka, Anda boleh membalas dengan pesan biasa (non-template).
- **Pesan template.** Di luar jendela 24 jam, bisnis hanya boleh mengirim pesan template. Template umumnya perlu disetujui sebelum dikirim dan memerlukan persetujuan (opt-in) dari pengguna.
- **Batas pengiriman.** Ada batas jumlah pengguna unik yang bisa Anda kirimi pesan di luar jendela layanan dalam periode 24 jam bergulir. Kualitas nomor dan template ikut menentukan kenaikan tingkat batasnya.
- **Official Business Account.** Nomor bisnis bisa mendapat status akun bisnis resmi, dengan status verifikasi sebagai salah satu pertimbangan.

## Kategori pesan dan cara biaya dihitung

Menurut [halaman harga WhatsApp Business Platform dari Meta](https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing), Meta menagih per pesan yang terkirim, bukan per percakapan. Harga per pesan berlaku sejak 1 Juli 2025 menggantikan harga per percakapan. Pesan dari pengguna ke bisnis tidak dikenai biaya.

| Kategori | Kegunaan |
|---|---|
| Marketing | Template untuk promosi |
| Utility | Template untuk transaksi atau informasi, misalnya konfirmasi pesanan |
| Authentication | Template untuk verifikasi identitas, misalnya kode masuk |
| Service | Balasan non-template, misalnya dari agen manusia |

Beberapa ketentuan penting dari halaman yang sama:

- Setiap nomor bisnis mendapat 1.000 pesan service gratis per bulan, tidak bisa diakumulasi ke bulan berikutnya. Meta mulai menagih sejak pesan service ke-1.001 dalam bulan itu. Ketentuan penagihan pesan service ini berlaku sejak 1 Oktober 2026.
- Kalau pengguna mengirim pesan dari iklan klik ke WhatsApp di Android atau iOS, lalu bisnis membalas, terbuka jendela free entry point yang bisa bertahan hingga 7 hari. Selama periode itu, pesan marketing, utility, authentication, dan service tidak dikenai biaya.
- Tarif per kategori berbeda menurut kode negara penerima dan bisa berubah. Cek tabel tarif terbaru di halaman Meta sebelum menyusun anggaran.

Ketentuan jendela 7 hari ini membuat API dan iklan saling terkait. Kalau Anda menjalankan kampanye seperti di panduan [iklan klik ke WhatsApp](/iklan-klik-ke-whatsapp/), percakapan dari iklan bisa ditangani tim lewat sistem yang sama.

## Contoh alur untuk perusahaan B2B

Berikut contoh alur yang bisa dibangun di atas API. Detailnya menyesuaikan sistem dan penyedia yang Anda pakai.

1. Calon pembeli mengirim pesan dari website atau iklan. Jendela layanan 24 jam terbuka.
2. Sistem membalas otomatis dengan pertanyaan singkat: kebutuhan, lokasi proyek, dan nama perusahaan.
3. Percakapan diteruskan ke agen sesuai wilayah atau lini produk, lalu tercatat di CRM sebagai prospek baru.
4. Agen mengirim penawaran selama jendela layanan masih terbuka.
5. Kalau calon pembeli tidak membalas lebih dari 24 jam, tindak lanjut dikirim memakai template yang sudah disetujui dan sesuai kategorinya.
6. Status prospek diperbarui sampai kontrak, sehingga Anda tahu sumber iklan mana yang menghasilkan penjualan.

## Cara memulai

Ada dua jalur umum:

1. **Langsung lewat Cloud API.** Cocok kalau perusahaan punya tim pengembang yang bisa membangun dan merawat integrasi sendiri.
2. **Lewat penyedia atau partner.** Banyak penyedia menyediakan kotak masuk tim, chatbot, dan integrasi CRM di atas API. Dokumentasi Meta juga menyebut partner dan agensi bisa terhubung ke akun WhatsApp klien.

Sebelum memilih, siapkan:

- Business portfolio di Meta dan dokumen untuk verifikasi bisnis.
- Nomor telepon yang akan dipakai sebagai nomor bisnis.
- Daftar alur percakapan: siapa menangani pertanyaan baru, penawaran, dan keluhan.
- Daftar pesan template yang dibutuhkan, misalnya konfirmasi permintaan penawaran dan pengingat jadwal.
- Kebijakan opt-in: bagaimana pelanggan menyatakan setuju menerima pesan.

## Kesalahan yang sering terjadi

- **Memakai API hanya untuk broadcast promosi.** Pesan marketing berbayar dan kualitas nomor bisa turun kalau banyak penerima merasa terganggu.
- **Tidak menghitung biaya per kategori.** Pesan yang dikirim sistem di luar jendela 24 jam selalu memakai template berbayar sesuai kategorinya.
- **Percakapan tidak tercatat ke CRM.** Manfaat terbesar API ada pada data, bukan hanya pada kotak masuk bersama.
- **Tanpa aturan penanganan.** Banyak agen di satu nomor tetap butuh pembagian tugas dan standar waktu respons.

## Pertanyaan yang sering muncul

**Berapa biaya WhatsApp Business API di Indonesia?** Biaya dihitung per pesan yang terkirim, menurut kategori pesan dan kode negara nomor penerima. Untuk penerima bernomor Indonesia (+62), lihat tarif Indonesia di halaman harga resmi Meta, karena angkanya bisa berubah.

**Kapan perusahaan perlu pindah ke WhatsApp Business API?** Saat aplikasi WhatsApp Business di ponsel tidak lagi cukup untuk volume, tim pembalas, atau otomatisasi. Tanda-tandanya dibahas di bagian awal artikel.

**Bagaimana biaya pesannya dihitung?** Menurut halaman harga Meta, penagihan dihitung per pesan yang terkirim berdasarkan kategori pesan, bukan per percakapan. Cek halaman harga resmi Meta untuk angka terbaru.

**Apakah API cocok hanya untuk broadcast promosi?** Tidak disarankan. Pesan marketing berbayar, dan kualitas nomor bisa turun kalau banyak penerima merasa terganggu.

## Langkah berikutnya

Hitung dulu kebutuhan Anda: berapa orang yang membalas WhatsApp, berapa percakapan per hari, dan pesan otomatis apa yang ingin dikirim sistem. Dari situ, tentukan apakah cukup aplikasi WhatsApp Business atau sudah perlu API.

Kalau Anda ingin dibantu merancang alur WhatsApp perusahaan, termasuk kotak masuk tim, lihat [layanan BikininAja](https://bikininaja.com/) atau baca [pertanyaan yang sering diajukan](https://bikininaja.com/faq).
