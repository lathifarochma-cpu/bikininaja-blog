---
judul: Migrasi Website Tanpa Kehilangan SEO: Panduan Perusahaan
ringkas: Migrasi website bisa menggerus trafik dari Google kalau URL lama hilang. Ini langkah peta URL, redirect 301, Search Console, dan pemantauannya.
slug: migrasi-website-tanpa-kehilangan-seo
tanggal: 2026-12-19 08:00
kategori: Website
tag: seo, redirect 301, google search console, ganti domain, sitemap
kata_kunci: migrasi website
penulis: BikininAja
status: terbit
---

Migrasi website yang aman untuk SEO bertumpu pada satu prinsip: setiap URL lama yang punya nilai harus diarahkan secara permanen ke URL baru yang isinya setara. Caranya dengan membuat peta URL lama ke baru, memasang redirect 301 di server, memperbarui tautan internal dan sitemap, memberi tahu Google lewat Search Console, lalu memantau hasilnya selama berminggu-minggu. Kalau langkah ini dilewati, halaman yang selama ini mendatangkan calon pembeli bisa berubah menjadi halaman error.

Panduan ini untuk perusahaan yang sedang ganti domain, pindah platform (misalnya dari WordPress ke sistem lain), atau mendesain ulang website dengan struktur URL baru. Semua langkah teknis di bawah mengacu pada [panduan resmi Google tentang cara memindahkan situs](https://developers.google.com/search/docs/crawling-indexing/site-move-with-url-changes?hl=id).

## Kenapa migrasi website sering membuat trafik turun

Google menyimpan sinyal untuk setiap URL: halaman mana yang relevan untuk pencarian apa, siapa yang menautkan ke sana, dan seberapa sering halaman itu muncul. Saat alamat berubah tanpa pengalihan, Google melihat URL lama sebagai halaman yang hilang dan URL baru sebagai halaman yang belum dikenal.

Penyebab yang paling sering terjadi:

- Halaman produk atau layanan lama dihapus tanpa redirect.
- Semua URL lama diarahkan ke beranda baru.
- File robots.txt dari masa pengembangan ikut terbawa dan memblokir seluruh situs.
- Tag noindex di situs percobaan lupa dicabut.
- Tautan internal masih menunjuk alamat lama sehingga setiap klik melewati redirect.

Google sendiri menyebut fluktuasi peringkat sementara selama pemindahan memang diperkirakan terjadi. Untuk situs berukuran sedang, menurut panduan yang sama, perlu beberapa minggu atau lebih sampai URL baru menggantikan URL lama di hasil pencarian. Jadi tujuan migrasi yang baik bukan "tanpa guncangan sama sekali", melainkan memastikan guncangannya sementara dan tidak ada halaman penting yang hilang.

## Tahap 1: Siapkan situs baru sebelum hari pindah

Sebelum mengalihkan apa pun, situs baru harus siap dan sudah diuji.

- **Pindahkan semua konten**, termasuk gambar, katalog PDF, dan file unduhan yang selama ini dicari orang.
- **Siapkan sertifikat TLS** kalau situs baru memakai HTTPS.
- **Periksa robots.txt** situs baru. Banyak tim memblokir semua halaman selama pengembangan. Siapkan versi akhirnya dari awal.
- **Catat halaman yang memakai noindex** di situs percobaan, supaya bisa dicabut saat tayang.
- **Tentukan nasib konten yang dihapus.** Google menyarankan halaman yang benar-benar dihapus memberi respons 404 atau 410, bukan diarahkan sembarangan.
- **Verifikasi situs lama dan baru di Search Console**, termasuk semua variannya (dengan dan tanpa www, HTTP dan HTTPS).
- **Cek kapasitas server.** Google akan merayapi situs baru lebih intens selama masa pindah.

## Tahap 2: Buat peta URL lama ke baru

Google menyebut pemetaan URL lama ke URL baru sebagai langkah yang penting. Peta ini berupa tabel dua kolom: alamat lama di kiri, alamat baru yang isinya setara di kanan.

Sumber untuk mengumpulkan URL lama:

- Sitemap situs lama.
- Log server dan data analitik (halaman yang pernah dikunjungi).
- Daftar halaman di CMS.
- Laporan Link di Search Console, untuk melihat halaman yang ditautkan situs lain.

Jangan lupakan URL file pendukung seperti gambar, video, JavaScript, dan CSS yang tertanam di halaman.

Contoh peta sederhana (ilustrasi):

| URL lama | URL baru | Catatan |
|---|---|---|
| /produk/pipa-hdpe | /produk/pipa/hdpe | Isi sama, struktur baru |
| /layanan-instalasi.html | /layanan/instalasi | Pindah platform |
| /promo-2019 | (404 atau 410) | Konten sudah tidak relevan |
| /tentang-kami | /tentang | Isi digabung dengan profil perusahaan |

Kalau migrasinya hanya ganti domain dengan struktur URL yang persis sama, Google menyebut pengalihan wildcard di sisi server bisa cukup. Untuk desain ulang atau pindah platform, biasanya perlu pemetaan per halaman.

## Tahap 3: Rapikan situs baru

Setelah peta jadi, gunakan peta itu untuk membereskan situs baru:

- **Canonical:** setiap URL baru sebaiknya punya tag canonical yang merujuk ke dirinya sendiri.
- **Hreflang:** kalau website Anda punya beberapa bahasa, perbarui anotasinya ke URL baru. Pembahasan versi bahasa ada di artikel [website multi bahasa untuk perusahaan](/website-multi-bahasa-perusahaan/).
- **Tautan internal:** ubah semua tautan di menu, artikel, dan footer agar langsung menunjuk URL baru, bukan URL lama yang kemudian dialihkan.

## Tahap 4: Pasang redirect 301 dengan benar

Inti migrasi website ada di sini. Google menyarankan pengalihan permanen di sisi server, seperti 301 atau 308, bila secara teknis memungkinkan. Pengalihan lewat JavaScript hanya dipakai sebagai upaya terakhir.

Aturan yang perlu dipegang tim teknis atau vendor Anda:

1. **Arahkan langsung ke tujuan akhir.** Hindari rantai seperti A ke B ke C. Google menyebut rantai idealnya tidak lebih dari 3 dan kurang dari 5 lompatan.
2. **Jangan arahkan banyak URL lama ke satu halaman yang tidak relevan**, misalnya beranda. Google bisa menganggapnya soft 404. Pengecualiannya kalau konten memang digabung.
3. **Uji sebelum dan sesudah tayang**, misalnya dengan alat Inspeksi URL di Search Console atau skrip untuk mengecek banyak URL sekaligus.
4. **Pertahankan redirect selama mungkin.** Panduan Google menyebut umumnya minimal 1 tahun, supaya semua sinyal sempat berpindah ke URL baru.

## Tahap 5: Change of Address dan sitemap di Search Console

### Kapan memakai alat Perubahan Alamat

Menurut [halaman bantuan alat Change of Address](https://support.google.com/webmasters/answer/9370220?authuser=1), alat ini dipakai saat situs pindah dari satu domain atau subdomain ke domain lain, misalnya dari namaperusahaan.co.id ke namaperusahaan.com. Alat ini tidak dipakai untuk:

- Pindah dari HTTP ke HTTPS. Google mendeteksinya sendiri.
- Memindahkan halaman di dalam situs yang sama, misalnya /lama/ ke /baru/.
- Memilih versi www atau tanpa www.

Syaratnya, Anda harus menjadi pemilik properti lama dan baru di Search Console dengan akun Google yang sama, dan beranda lama sudah dialihkan 301 ke beranda baru. Alat ini juga tidak otomatis memindahkan subdomain, jadi setiap varian perlu diajukan. Halaman tersebut menyebut efeknya berlaku 180 hari, dan menyarankan domain lama tetap didaftarkan minimal satu tahun agar tidak disalahgunakan pihak lain.

### Kirim sitemap baru

Setelah pindah, kirim sitemap berisi URL baru di Search Console. Peringatan soal redirect di sitemap lama adalah hal yang wajar. Setelah sitemap baru terpakai, sitemap lama boleh dihapus. Kalau situs baru belum muncul sama sekali di Google, cek dasar-dasarnya di panduan [cara agar website muncul di Google](/cara-agar-website-muncul-di-google/).

## Tahap 6: Pantau selama beberapa minggu

Google menggambarkan kondisi ideal: trafik situs lama menurun, trafik situs baru naik. Yang perlu dipantau:

- **Search Console:** jumlah URL terindeks dari sitemap baru, laporan pengindeksan, dan kata kunci yang mendatangkan klik.
- **Log server:** apakah Googlebot merayapi situs baru dan ada kode status yang tidak terduga.
- **Analitik:** trafik pindah dari domain lama ke baru, termasuk dari iklan. Pastikan URL tujuan di Google Ads dan Meta juga sudah diganti.
- **Kecepatan halaman:** platform baru belum tentu lebih cepat. Cara mengujinya ada di artikel [cara cek kecepatan website](/cara-cek-kecepatan-website/).

## Daftar periksa singkat migrasi website

- Semua konten dan file sudah dipindahkan
- Peta URL lama ke baru selesai dan disetujui
- Redirect 301 terpasang langsung ke tujuan akhir, tanpa rantai
- Canonical, hreflang, dan tautan internal memakai URL baru
- robots.txt dan noindex sisa pengembangan sudah dicabut
- Change of Address diajukan (khusus ganti domain)
- Sitemap baru dikirim di Search Console
- URL tujuan iklan diperbarui
- Jadwal pemantauan mingguan selama minimal dua bulan

## Pertanyaan yang sering muncul

**Berapa lama redirect 301 harus dipertahankan?** Panduan Google menyebut umumnya minimal 1 tahun, dan dari sisi pengguna sebaiknya selamanya. Domain lama juga sebaiknya tetap diperpanjang.

**Apakah desain ulang tanpa ganti domain juga butuh redirect?** Ya, kalau alamat halamannya berubah. Alat Change of Address tidak dipakai di sini, tetapi peta URL, redirect 301, dan sitemap baru tetap diperlukan.

**Apakah peringkat pasti kembali seperti semula?** Tidak ada yang bisa menjamin. Google menyebut fluktuasi sementara itu wajar. Migrasi yang rapi memperkecil risiko kehilangan halaman, tetapi peringkat tetap dipengaruhi banyak faktor lain.

## Langkah berikutnya

Sebelum tanggal pindah ditetapkan, minta tim Anda mengekspor daftar 50 halaman yang paling banyak mendapat klik dari Google di Search Console. Pastikan setiap halaman itu sudah punya pasangan di peta URL baru.

Kalau Anda sedang merencanakan website baru dan ingin migrasinya ditangani dari awal, lihat layanan [website dan landing page BikininAja](https://bikininaja.com/layanan/website-landing-page) atau [hubungi kami](https://bikininaja.com/kontak) untuk berdiskusi.
