---
judul: Google Analytics 4 untuk Perusahaan: Penyiapan yang Benar
ringkas: Panduan Google Analytics 4 untuk website perusahaan: properti, aliran data, peristiwa utama lead, retensi data, tautan Google Ads, dan akses pengguna.
slug: google-analytics-4-untuk-perusahaan
tanggal: 2026-12-22 08:00
kategori: Website
tag: ga4, analitik website, key events, google ads, akses pengguna
kata_kunci: google analytics 4
penulis: BikininAja
status: terbit
---

Google Analytics 4 (GA4) yang disiapkan dengan benar untuk website perusahaan setidaknya punya lima hal: properti dan aliran data web yang rapi, peristiwa utama (key events) untuk setiap jenis lead, retensi data yang sudah diatur, tautan ke Google Ads, dan akses pengguna yang dipegang oleh perusahaan sendiri. Banyak perusahaan sudah memasang tag GA4, tetapi melewatkan beberapa langkah ini, sehingga laporan ada tetapi tidak menjawab pertanyaan penting: dari mana prospek datang.

Artikel ini untuk pemilik dan manajer perusahaan B2B, misalnya pabrik, distributor, kontraktor, dan penyedia jasa, yang ingin website-nya bisa diukur, bukan sekadar online.

## Struktur dasar: akun, properti, dan aliran data

GA4 punya tiga lapis:

- **Akun:** wadah paling atas, sebaiknya satu untuk perusahaan.
- **Properti:** tempat data dan laporan untuk satu website atau aplikasi.
- **Aliran data (data stream):** sumber data di dalam properti, misalnya aliran web untuk domain perusahaan.

Menurut [panduan Google tentang penyiapan Analytics untuk website](https://support.google.com/analytics/answer/9304153?hl=en), saat membuat properti Anda memilih zona waktu dan mata uang laporan. Google mencatat bahwa perubahan zona waktu hanya berlaku untuk data ke depan, jadi pilih zona waktu Indonesia yang sesuai sejak awal. Setelah itu, Anda menambah aliran data web dengan mengisi URL website dan nama aliran. Setiap aliran punya Measurement ID yang diawali "G-".

### Tiga cara memasang tag

Halaman bantuan yang sama menyebut tiga cara memasang tag Google:

1. Menempelkan Measurement ID di kolom Google Analytics yang disediakan CMS atau pembuat website.
2. Menempelkan kode gtag.js langsung setelah tag pembuka head di setiap halaman.
3. Lewat Google Tag Manager.

Untuk perusahaan yang punya banyak tag iklan, Google Tag Manager biasanya lebih mudah dikelola dalam jangka panjang. Saat membuat aliran data, aktifkan juga enhanced measurement agar tampilan halaman dan beberapa interaksi umum tercatat otomatis. Google menyebut data bisa butuh hingga 30 menit untuk muncul, dan Anda bisa memeriksanya di laporan Realtime.

## Peristiwa utama (key events) untuk lead

Di GA4, semua interaksi dicatat sebagai peristiwa (event). Peristiwa yang penting bagi bisnis ditandai sebagai **peristiwa utama** atau key events. Untuk website perusahaan B2B, contoh yang biasanya relevan:

| Interaksi | Contoh nama peristiwa | Kenapa penting |
|---|---|---|
| Kirim formulir permintaan penawaran | generate_lead | Lead paling jelas |
| Klik tombol WhatsApp | klik_whatsapp | Banyak prospek Indonesia memilih chat |
| Klik nomor telepon | klik_telepon | Prospek yang ingin bicara langsung |
| Unduh katalog atau company profile | unduh_katalog | Tanda minat, biasanya belum siap beli |

Nama peristiwa di tabel adalah contoh ilustrasi. Pilih nama yang konsisten dan mudah dipahami tim.

Menurut [halaman bantuan Google tentang menandai peristiwa utama](https://support.google.com/analytics/answer/13128484?hl=en), Anda butuh akses Marketer atau lebih tinggi di tingkat properti. Caranya: buka Admin, lalu Events, cari peristiwanya, dan klik ikon bintang. Properti standar bisa punya hingga 30 peristiwa utama. Penandaan hanya berlaku ke depan dan tidak mengubah data lama, dan laporan standar bisa butuh hingga 24 jam untuk menampilkannya.

Saran praktis: jangan tandai semua klik sebagai peristiwa utama. Kalau unduh katalog dan kirim formulir sama-sama dihitung sebagai "konversi", laporan akan terlihat bagus tetapi sulit dipakai untuk keputusan. Tombol WhatsApp yang dipasang dengan benar akan membantu di sini, lihat panduan [tombol WhatsApp di website](/tombol-whatsapp-di-website/).

## Atur retensi data sejak hari pertama

Retensi data menentukan berapa lama data tingkat pengguna dan peristiwa disimpan untuk analisis mendalam. Menurut [halaman bantuan Google tentang retensi data](https://support.google.com/analytics/answer/7667196?hl=en), properti standar bisa memilih 2 bulan atau 14 bulan. Pengaturan ini hanya memengaruhi laporan eksplorasi dan funnel, bukan laporan standar.

Untuk B2B dengan siklus penjualan panjang, 2 bulan sering terlalu pendek. Anda mungkin ingin membandingkan perilaku prospek kuartal ini dengan kuartal lalu di eksplorasi. Ubah di Admin, lalu Data Settings, lalu Data Retention. Perlu peran Editor.

## Menautkan Google Analytics 4 ke Google Ads

Kalau perusahaan beriklan di Google Ads, tautkan kedua akun. Menurut halaman bantuan Google tentang menghubungkan Google Ads ke Analytics, Anda perlu peran Editor atau Administrator di properti GA4, dan akses admin di akun Google Ads. Tautan dibuat dari Admin, bagian Product links, lalu Google Ads links.

Setelah tertaut, Anda bisa:

- Membuat konversi Google Ads dari peristiwa utama GA4.
- Memakai audiens GA4 untuk iklan remarketing, bila Google Signals atau pengumpulan data yang diberikan pengguna aktif.
- Melihat data Google Ads di laporan Analytics.

Ingat bahwa angka di GA4 dan Google Ads bisa berbeda karena model atribusi dan jendela konversi yang berbeda. Itu wajar, selama Anda tahu angka mana yang dipakai untuk keputusan apa. Untuk menyambungkan iklan sampai ke penjualan yang terjadi lewat sales, baca juga [konversi offline Google Ads](/konversi-offline-google-ads/).

## Akses pengguna dan kepemilikan akun

Ini bagian yang paling sering bermasalah di perusahaan. GA4 sering dibuat oleh vendor website atau staf yang memakai email pribadi. Ketika vendor berganti atau staf keluar, perusahaan kehilangan akses ke data bertahun-tahun.

GA4 punya beberapa peran. Menurut halaman bantuan Google tentang manajemen akses:

| Peran | Yang bisa dilakukan |
|---|---|
| Administrator | Kendali penuh, termasuk menambah dan menghapus pengguna |
| Editor | Kendali penuh atas pengaturan properti, tanpa mengelola pengguna |
| Marketer | Membuat dan mengubah audiens, peristiwa, dan peristiwa utama |
| Analyst | Berbagi eksplorasi dengan pengguna lain |
| Viewer | Melihat pengaturan dan data |

GA4 juga punya batasan data seperti "No Cost Metrics" dan "No Revenue Metrics" untuk menyembunyikan metrik biaya atau pendapatan dari pengguna tertentu.

### Aturan praktis kepemilikan

- Buat akun dengan email perusahaan yang dikelola internal, bukan email pribadi.
- Pastikan minimal dua orang internal memegang peran Administrator.
- Beri vendor atau agensi peran secukupnya, misalnya Editor atau Marketer, dan cabut ketika kerja sama selesai.
- Pakai batasan data bila ada pihak yang tidak perlu melihat biaya iklan atau pendapatan.
- Tinjau daftar pengguna setiap beberapa bulan.

## Daftar periksa penyiapan Google Analytics 4

- Akun dan properti atas nama perusahaan, zona waktu dan mata uang benar.
- Aliran data web aktif, enhanced measurement menyala.
- Tag terpasang di semua halaman, terverifikasi di Realtime.
- Peristiwa utama hanya untuk aksi yang benar-benar lead.
- Retensi data sudah ditinjau.
- Tautan Google Ads aktif bila beriklan.
- Minimal dua Administrator internal.

Kalau data GA4 sudah rapi, langkah berikutnya biasanya merangkumnya untuk manajemen. Contohnya ada di artikel [dashboard laporan marketing dengan Looker Studio](/dashboard-laporan-marketing-looker-studio/).

## Kesalahan yang sering terjadi

- **Tag terpasang dua kali.** Lewat CMS dan lewat Tag Manager sekaligus, sehingga tampilan halaman tercatat ganda.
- **Formulir sukses tidak tercatat.** Website hanya mencatat kunjungan halaman, tanpa peristiwa saat formulir berhasil dikirim.
- **Semua hal dijadikan peristiwa utama.** Laporan penuh angka tetapi tidak membedakan minat dan lead.
- **Akses hanya di satu orang.** Risiko kehilangan akses ketika orang itu tidak lagi bekerja sama.

## Pertanyaan yang sering muncul

**Berapa lama data muncul setelah tag dipasang?** Menurut Google, data bisa butuh hingga 30 menit untuk muncul. Periksa laporan Realtime sambil membuka website Anda sendiri untuk memastikan tag bekerja.

**Apa bedanya peristiwa utama dan konversi?** Peristiwa utama adalah aksi penting yang Anda ukur di GA4. Konversi adalah peristiwa yang dipakai untuk pengukuran iklan di Google Ads, dibuat dari peristiwa utama setelah akun tertaut.

**Apakah vendor website boleh memegang akun GA4?** Boleh membantu, tetapi kepemilikan sebaiknya di perusahaan. Beri vendor peran yang dibutuhkan saja dan simpan peran Administrator di internal.

## Langkah berikutnya

Buka Admin di GA4 hari ini dan lihat daftar pengguna: siapa saja yang memegang peran Administrator, dan apakah semuanya masih bagian dari perusahaan? Itu pemeriksaan lima menit yang mencegah masalah besar.

Kalau website perusahaan Anda perlu dibangun ulang dengan pelacakan lead yang rapi sejak awal, lihat layanan [website dan landing page BikininAja](https://bikininaja.com/layanan/website-landing-page).
