---
judul: Conversions API Meta: Cara Kerja dan Deduplikasi Event
ringkas: Conversions API Meta mengirim event dari server ke Meta, melengkapi Pixel. Ini cara kerja, parameter penting, dan cara mencegah event terhitung ganda.
slug: conversions-api-meta
tanggal: 2026-12-18 10:00
kategori: Iklan
tag: conversions api, meta pixel, meta ads, deduplikasi, pelacakan server
kata_kunci: conversions api meta
penulis: BikininAja
status: terbit
---

Conversions API Meta adalah cara mengirim event, misalnya pengisian formulir atau pembelian, langsung dari server atau sistem Anda ke Meta, bukan hanya dari browser pengunjung lewat Meta Pixel. Meta merekomendasikan memakai keduanya bersamaan, yang disebut penyiapan redundan, agar event yang hilang di browser tetap tercatat. Kuncinya ada pada deduplikasi: event yang sama dari Pixel dan dari server harus memakai nama event dan ID event yang sama supaya tidak dihitung dua kali.

Artikel ini untuk perusahaan yang sudah beriklan di Meta dan ingin data konversinya lebih lengkap, terutama yang punya sistem pemesanan, CRM, atau proses penjualan di luar website.

## Kenapa Pixel saja sering tidak cukup

Meta Pixel berjalan di browser pengunjung. Kalau halaman gagal dimuat sempurna, koneksi terputus, atau pengunjung menutup halaman terlalu cepat, event bisa tidak terkirim. Menurut [praktik terbaik Conversions API dari Meta](https://developers.facebook.com/documentation/ads-commerce/conversions-api/best-practices), tujuan penyiapan redundan adalah berbagi event website yang mungkin hilang dari Pixel karena masalah koneksi jaringan atau kesalahan saat memuat halaman.

Ada juga event yang memang tidak pernah terjadi di browser. Contohnya, prospek yang lolos kualifikasi setelah ditelepon tim sales, atau pesanan yang dikonfirmasi setelah pembayaran transfer dicek bagian keuangan. Event seperti ini hanya bisa dikirim dari sistem Anda.

Kalau Pixel Anda belum terpasang, mulai dulu dari panduan [cara pasang Meta Pixel](/cara-pasang-meta-pixel/).

## Cara kerja Conversions API Meta

Alurnya secara umum:

1. Pengunjung melakukan sesuatu di website, misalnya mengirim formulir permintaan penawaran.
2. Pixel di browser mengirim event `Lead` ke Meta dengan sebuah ID event.
3. Server website Anda juga mengirim event `Lead` yang sama ke Meta lewat Conversions API, dengan ID event yang sama dan informasi pelanggan yang tersedia.
4. Meta mengenali bahwa keduanya event yang sama, lalu hanya menghitungnya sekali.

Untuk event yang terjadi belakangan di CRM, misalnya prospek yang menjadi pelanggan, sistem Anda mengirim event tersendiri lewat Conversions API.

## Parameter yang perlu dikirim

Menurut halaman praktik terbaik Meta, beberapa parameter wajib untuk event website:

| Parameter | Keterangan |
|---|---|
| `action_source` | Wajib untuk semua event, menunjukkan asal event (misalnya website) |
| `event_source_url` | Wajib untuk event website, alamat halaman tempat event terjadi |
| `client_user_agent` | Wajib untuk event website, data browser pengunjung |
| `event_id` | Disarankan untuk semua event, dipakai untuk deduplikasi |
| `external_id` | Disarankan untuk semua event, ID pelanggan dari sistem Anda |

Meta juga menyebut contoh informasi pelanggan yang meningkatkan kualitas pencocokan, seperti email, alamat IP, nama, dan nomor telepon. Menurut halaman yang sama, event yang hanya berisi kombinasi parameter yang terlalu umum, misalnya nama depan ditambah jenis kelamin saja, dianggap tidak valid.

### Event Match Quality

Di Events Manager, event server mendapat skor Event Match Quality dengan skala sampai 10. Menambah parameter informasi pelanggan bisa memperbaiki pencocokan. Meta menjelaskan bahwa hanya event yang berhasil dicocokkan yang bisa dipakai untuk atribusi dan optimasi penayangan iklan, sedangkan event yang tidak cocok tetap bisa dipakai untuk pengukuran dasar.

## Deduplikasi: mencegah event dihitung dua kali

Menurut [dokumentasi Meta tentang deduplikasi event Pixel dan Conversions API](https://developers.facebook.com/docs/marketing-api/conversions-api/deduplicate-pixel-and-server-events), ada dua cara.

**1. ID event dan nama event (direkomendasikan).** Tambahkan `event_id` pada event server dan `eventID` yang sama pada event Pixel. Nama event di Pixel harus sama dengan `event_name` di server. Meta menentukan event identik berdasarkan ID dan namanya. Event hanya dideduplikasi kalau diterima dalam 48 jam sejak event pertama dengan ID tersebut diterima.

**2. Penanda browser atau ID eksternal.** Kirim `event_name` beserta `fbp` dan/atau `external_id` secara konsisten di event browser dan server. Cara ini punya keterbatasan: umumnya hanya berhasil kalau event browser tiba lebih dulu, dan tidak menangani aliran event yang hanya dari browser atau hanya dari server.

Contoh kesalahan yang sering terjadi: Pixel mengirim `Lead` dengan ID acak, server mengirim `Lead` dengan ID berbeda. Hasilnya, satu prospek bisa tercatat dua kali dan laporan biaya per prospek terlihat lebih murah dari kenyataan.

## Pilihan cara memasang

| Cara | Cocok untuk |
|---|---|
| Integrasi bawaan platform (misalnya toko online atau CMS yang menyediakannya) | Perusahaan yang memakai platform populer |
| Integrasi CRM yang mendukung Conversions API | Perusahaan dengan proses penjualan di CRM |
| Pemasangan sendiri oleh tim pengembang | Sistem buatan sendiri atau kebutuhan khusus |

Apa pun caranya, uji dulu di Events Manager sebelum dipakai untuk optimasi kampanye.

## Hubungannya dengan privasi

Conversions API mengirim informasi pelanggan dari sistem Anda ke Meta. Pastikan hal ini dijelaskan di kebijakan privasi dan punya dasar pemrosesan yang disetujui tim legal. Pembahasan konteks hukumnya ada di [UU PDP untuk website perusahaan](/uu-pdp-untuk-website-perusahaan/). Untuk Google Ads, pendekatan serupa dibahas di [konversi offline Google Ads](/konversi-offline-google-ads/).

## Siapa yang mengerjakan apa

Conversions API melibatkan lebih dari satu tim, sehingga pembagian peran sebaiknya jelas sejak awal:

- **Tim marketing** menentukan event mana yang penting, misalnya `Lead` saat formulir terkirim atau `Purchase` saat transaksi selesai, dan memeriksa hasilnya di Events Manager.
- **Tim pengembang atau penyedia platform** memasang pengiriman event dari server, termasuk ID event yang sama dengan Pixel untuk deduplikasi.
- **Tim legal atau pemilik data** memastikan data pelanggan yang dikirim, seperti email dan nomor telepon yang di-hash, sudah tercakup dalam kebijakan privasi.

Setelah berjalan, tentukan juga siapa yang memantau. Event server bisa berhenti terkirim tanpa terlihat dari sisi iklan, misalnya setelah website diperbarui atau token akses diganti. Pemeriksaan rutin di Events Manager membantu masalah seperti ini ketahuan lebih cepat.

## Pertanyaan yang sering muncul

**Apakah Conversions API menggantikan Pixel?** Tidak. Keduanya dipakai bersama, dan event yang sama harus diberi ID yang sama supaya Meta bisa menghapus duplikat.

**Apa risikonya kalau event tidak dideduplikasi?** Event bisa dihitung dua kali dan laporan terlihat lebih bagus dari kenyataan.

**Siapa yang biasanya mengerjakan Conversions API?** Pekerjaannya melibatkan lebih dari satu tim, misalnya tim iklan, pengembang, dan legal. Bagi perannya sejak awal.

## Langkah berikutnya

Buka Events Manager dan lihat event apa saja yang sekarang masuk dari Pixel. Pilih satu event yang paling penting untuk bisnis Anda, biasanya `Lead` atau `Purchase`, lalu rencanakan pengirimannya lewat Conversions API dengan ID event yang sama.

Kalau Anda ingin dibantu merapikan pelacakan iklan perusahaan, lihat [jasa iklan BikininAja](https://bikininaja.com/jasa-iklan) atau baca [pertanyaan yang sering diajukan](https://bikininaja.com/faq).
