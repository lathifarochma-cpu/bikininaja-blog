---
judul: Cara Pasang Meta Pixel di Website untuk Iklan UMKM
ringkas: Cara pasang Meta Pixel: buat di Events Manager, tempel kode dasar di semua halaman, pilih event yang tepat, lalu cek datanya sebelum iklan jalan.
slug: cara-pasang-meta-pixel
tanggal: 2026-12-15 12:00
kategori: Iklan
tag: meta ads, meta pixel, iklan facebook, iklan instagram, pelacakan konversi
kata_kunci: cara pasang meta pixel
penulis: BikininAja
status: terbit
---

Cara pasang Meta Pixel ada tiga langkah inti: ambil kode dasar Pixel di Events Manager, tempel kode itu di bagian `<head>` setiap halaman website, lalu pastikan event `PageView` muncul di Events Manager. Setelah itu, tambahkan event untuk tindakan yang penting bagi usaha Anda, misalnya klik tombol WhatsApp atau isi formulir. Tanpa Pixel, iklan Facebook dan Instagram yang mengarah ke website hanya bisa melaporkan klik, tidak bisa melaporkan apa yang terjadi setelah orang tiba di halaman Anda.

Artikel ini untuk pemilik usaha yang sudah atau akan beriklan di Meta dengan tujuan website. Kalau iklan Anda langsung membuka chat, baca juga panduan [iklan klik ke WhatsApp](/iklan-klik-ke-whatsapp/).

## Apa itu Meta Pixel dan kenapa perlu dipasang

Menurut [dokumentasi resmi Meta](https://developers.facebook.com/documentation/meta-pixel/get-started), Meta Pixel adalah potongan kode JavaScript yang melacak aktivitas pengunjung website yang datang dari iklan. Datanya masuk ke Ads Manager, sehingga Anda bisa melihat alur konversi dan mengoptimalkan kampanye.

Secara bawaan, Pixel mencatat alamat halaman, domain, dan perangkat pengunjung. Dari situ Anda bisa:

- **Melacak konversi:** berapa orang dari iklan yang benar-benar menghubungi, mendaftar, atau membeli.
- **Membuat audiens khusus:** misalnya menampilkan iklan lagi kepada orang yang sudah membuka halaman produk.
- **Membantu sistem iklan:** Meta bisa mengarahkan iklan ke orang yang lebih mungkin melakukan tindakan yang Anda pilih.

Pixel tidak menjamin iklan jadi laku. Fungsinya membuat data lebih jujur, sehingga keputusan menaikkan atau menghentikan anggaran berdasarkan hasil, bukan tebakan.

## Yang perlu disiapkan sebelum memasang

Meta menyebut beberapa syarat:

1. Akses ke kode website, atau ke menu pengaturan platform website yang menyediakan kolom Meta Pixel.
2. Kode dasar Pixel atau ID Pixel.
3. Akses ke Ads Manager.

Kalau website Anda dibuat dengan platform seperti WordPress, Shopify, Framer, atau pembuat website lain, biasanya tersedia kolom khusus untuk ID Pixel atau tempat menempel kode di `<head>`. Cek dokumentasi platform Anda dulu, karena cara ini lebih aman daripada mengubah kode langsung.

## Cara pasang Meta Pixel langkah demi langkah

### 1. Buat atau buka Pixel di Events Manager

Masuk ke Ads Manager, buka **Events Manager**, lalu buat sumber data baru untuk website atau buka Pixel yang sudah ada. Ambil kode dasarnya. Satu bisnis sebaiknya memakai satu Pixel untuk satu website, supaya datanya tidak terpecah.

### 2. Tempel kode dasar di semua halaman

Meta meminta kode dasar ditempel di antara tag pembuka dan penutup `<head>` di setiap halaman yang ingin dilacak. Cara paling mudah adalah menaruhnya di template atau pengaturan global, supaya otomatis ada di semua halaman.

Kode dasar itu berisi baris `fbq('track', 'PageView')`. Biarkan baris ini apa adanya, karena dari sinilah setiap kunjungan halaman tercatat.

### 3. Cek apakah Pixel sudah aktif

Buka website Anda, lalu lihat Events Manager. Event `PageView` baru seharusnya muncul. Kalau belum ada, Meta menyarankan menunggu beberapa menit lalu memuat ulang. Untuk masalah yang terus berlanjut, Meta merekomendasikan ekstensi Chrome **Meta Ads Data Advisor**.

## Pilih event yang sesuai dengan usaha Anda

`PageView` saja belum cukup. Anda perlu memberi tahu Meta tindakan mana yang berarti "berhasil". Meta menyediakan event standar. Berikut yang paling relevan untuk UMKM, dengan arti menurut [referensi event standar Meta](https://developers.facebook.com/documentation/meta-pixel/reference):

| Event standar | Arti menurut Meta | Cocok untuk |
|---|---|---|
| Contact | Orang memulai kontak lewat telepon, SMS, email, chat, dan sejenisnya | Klik tombol WhatsApp atau telepon |
| Lead | Pendaftaran selesai | Formulir minta penawaran atau konsultasi |
| ViewContent | Kunjungan ke halaman yang penting, misalnya halaman produk atau landing page | Halaman produk unggulan |
| Schedule | Orang membuat janji untuk datang ke lokasi Anda | Booking jadwal servis atau survei |
| AddToCart | Produk dimasukkan ke keranjang | Toko online |
| Purchase | Pembelian selesai | Halaman terima kasih setelah bayar |

Untuk event `Purchase`, Meta mewajibkan parameter nilai (value) dan mata uang (currency) bila Anda memakai optimasi berbasis nilai. Untuk rupiah, mata uangnya `IDR`.

### Dua cara memicu event

- **Saat halaman dimuat:** cocok untuk halaman terima kasih. Kode event ditaruh di halaman itu, jadi hanya orang yang sampai ke sana yang tercatat.
- **Saat tombol diklik:** cocok untuk tombol WhatsApp. Kode event dipasang pada aksi klik tombol.

Contoh sederhana untuk tombol WhatsApp:

```html
<a href="https://wa.me/62xxxxxxxxxx" onclick="fbq('track', 'Contact');">Chat via WhatsApp</a>
```

Ganti nomor dengan nomor bisnis Anda. Kalau tidak bisa mengubah kode sama sekali, Meta juga menyediakan **konversi khusus** yang dibuat di Events Manager berdasarkan alamat halaman, misalnya halaman yang alamatnya mengandung kata `terima-kasih`. Syaratnya, tindakan itu harus bisa dikenali dari alamat halaman yang unik. Meta membatasi maksimal 100 konversi khusus per akun iklan.

## Bagaimana dengan Conversions API?

Anda mungkin pernah mendengar istilah Conversions API. Menurut dokumentasi Meta untuk pengembang, ini adalah sambungan untuk mengirim data dari server, website, aplikasi, chat bisnis, atau CRM ke Meta. Data server diproses seperti event dari Pixel.

Untuk UMKM yang baru mulai, Pixel di website biasanya sudah cukup sebagai langkah pertama. Kalau nanti Anda memakai keduanya, Meta meminta agar event yang sama tidak terhitung dua kali (deduplikasi). Pengaturannya lebih teknis, jadi kerjakan setelah dasar-dasarnya rapi.

## Kesalahan umum saat memasang Pixel

- **Kode hanya ada di halaman utama.** Akibatnya kunjungan ke halaman produk tidak tercatat.
- **Satu event dipasang dua kali.** Misalnya kode `Contact` ada di plugin dan di kode manual. Laporan jadi terlihat lebih bagus dari kenyataan.
- **Memakai event yang tidak sesuai.** Menandai setiap kunjungan sebagai `Lead` membuat sistem iklan mencari orang yang sekadar membuka halaman, bukan yang benar-benar mendaftar.
- **Tidak mengecek sebelum iklan jalan.** Anggaran sudah terpakai, baru ketahuan datanya kosong.
- **Halaman tujuan lambat atau membingungkan.** Pixel hanya mencatat. Kalau halamannya tidak jelas, data yang tercatat pun sedikit. Cek dulu [7 hal yang wajib ada di landing page untuk iklan](/landing-page-untuk-iklan/).

## Pertanyaan yang sering muncul

**Apakah memasang PageView saja cukup?** Belum. Anda perlu memberi tahu Meta tindakan mana yang berarti berhasil, misalnya event yang sesuai dengan usaha Anda. Satu event yang benar lebih berguna daripada lima event yang asal pasang.

**Kenapa laporan Pixel bisa terlihat lebih bagus dari kenyataan?** Salah satu penyebabnya event yang dipasang dua kali, misalnya kode yang sama ada di plugin dan di kode manual.

**Apakah Pixel cukup tanpa Conversions API?** Pixel berjalan di browser pengunjung, jadi sebagian event bisa tidak terkirim. Conversions API mengirim data dari server sebagai pelengkap. Penjelasannya ada di artikel Conversions API Meta di blog ini.

## Langkah berikutnya

Pasang kode dasar, pastikan `PageView` muncul, lalu tambahkan satu event yang paling penting untuk usaha Anda. Satu event yang benar lebih berguna daripada lima event yang asal pasang.

Kalau Anda ingin Pixel dan iklannya dipasang sekaligus, tim [jasa iklan BikininAja](https://bikininaja.com/jasa-iklan) bisa membantu menyiapkan pelacakan, halaman tujuan, dan kampanye Meta. Ceritakan dulu kebutuhan Anda lewat [bikininaja.com](https://bikininaja.com/).
