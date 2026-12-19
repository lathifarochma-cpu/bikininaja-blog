---
judul: Mobile First Indexing: Daftar Periksa Website Perusahaan
ringkas: Mobile first indexing berarti Google menilai versi seluler website Anda. Pakai daftar periksa ini agar konten dan metadata seluler tidak dipangkas.
slug: mobile-first-indexing
tanggal: 2026-12-31 08:00
kategori: Website
tag: seo teknis, website seluler, desain responsif, data terstruktur, search console
kata_kunci: mobile first indexing
penulis: BikininAja
status: terbit
---

Mobile first indexing artinya Google memakai versi seluler website Anda, yang dirayapi dengan Googlebot versi ponsel, untuk mengindeks dan menentukan peringkat halaman. Jadi yang dinilai bukan tampilan di laptop direksi, tetapi apa yang muncul di layar ponsel. Kalau versi seluler website perusahaan Anda lebih ringkas, kehilangan tabel spesifikasi, atau tidak punya judul dan deskripsi yang sama, bagian yang hilang itu ikut hilang dari penilaian Google.

Artikel ini untuk pemilik dan manajer perusahaan yang websitenya dibuat beberapa tahun lalu, misalnya dengan versi seluler terpisah atau tema yang menyembunyikan banyak bagian di ponsel.

## Apa kata Google tentang mobile first indexing

Menurut [panduan praktik terbaik pengindeksan seluler dari Google Search Central](https://developers.google.com/search/mobile-sites/faq), Google memakai versi seluler konten sebuah situs, yang dirayapi dengan agen smartphone, untuk pengindeksan dan peringkat. Website tidak wajib punya versi seluler agar bisa muncul di hasil penelusuran, tetapi Google menyatakan hal itu sangat disarankan.

Panduan yang sama menyebut tiga cara menyajikan website untuk ponsel:

| Cara | Ciri | Catatan dari Google |
|---|---|---|
| Desain responsif | HTML dan URL sama, tampilan menyesuaikan ukuran layar | Direkomendasikan karena paling mudah diterapkan dan dirawat |
| Penyajian dinamis | URL sama, HTML berbeda menurut perangkat | Perlu deteksi user agent dan header Vary |
| URL terpisah | HTML dan URL berbeda, misalnya subdomain m. | Paling banyak hal yang harus dijaga agar setara |

Kalau website Anda sudah responsif, konten dan metadata otomatis sama di semua perangkat. Risiko terbesar justru ada pada website dengan versi seluler terpisah atau tema yang sengaja menyembunyikan bagian tertentu di layar kecil.

## Dampaknya bagi website perusahaan yang versi selulernya dipangkas

Banyak website perusahaan memangkas versi seluler supaya terlihat rapi: daftar produk dipotong, tabel spesifikasi dihapus, halaman sertifikasi tidak ditampilkan, atau teks panjang diganti satu kalimat. Di bawah mobile first indexing, pemangkasan seperti ini berarti Google hanya membaca versi yang pendek.

Panduan Google menyarankan agar situs seluler memuat konten yang sama dengan situs desktop. Google juga menyebut bahwa kalau versi seluler berisi konten lebih sedikit, situs bisa mengalami penurunan lalu lintas setelah pengindeksan seluler diaktifkan.

Perubahan desain tetap boleh. Menurut panduan tersebut, menaruh konten di akordeon atau tab untuk ponsel tidak masalah, selama kontennya tetap ada di halaman. Yang bermasalah adalah konten yang benar-benar dihapus, atau konten yang baru dimuat setelah pengguna mengeklik, menggeser, atau mengetik. Google menyatakan tidak akan memuat konten yang membutuhkan interaksi pengguna seperti itu.

Untuk perusahaan B2B, bagian yang sering hilang di versi seluler antara lain:

- tabel spesifikasi teknis dan kapasitas produksi,
- daftar sertifikasi dan standar mutu,
- deskripsi proyek di halaman portofolio,
- teks penjelasan di bawah galeri foto,
- tautan ke halaman layanan di menu yang dipotong.

## Daftar periksa mobile first indexing

Gunakan daftar ini untuk mengaudit website Anda. Semua poin di bawah diringkas dari panduan Google Search Central.

### 1. Konten utama

- Konten utama di ponsel sama dengan di desktop, termasuk teks, tabel, dan daftar.
- Subjudul yang dipakai sama di kedua versi.
- Konten tidak dimuat secara lambat (lazy load) di balik klik atau geser. Pemuatan lambat yang terjadi otomatis saat terlihat di layar berbeda dengan konten yang menunggu interaksi.
- Iklan atau banner di bagian atas halaman ponsel tidak menutupi konten. Google mengaitkan hal ini dengan Better Ads Standard.

### 2. Akses perayapan

- Tag meta robots sama di versi seluler dan desktop. Kalau versi seluler memakai noindex, halaman itu bisa gagal diindeks.
- File CSS, JavaScript, dan gambar versi seluler tidak diblokir oleh robots.txt.
- Server mampu menangani perayapan dari Googlebot versi ponsel.

### 3. Data terstruktur

- Data terstruktur yang ada di desktop juga ada di seluler. Google menyebut prioritasnya antara lain Breadcrumb, Product, dan VideoObject.
- Kalau memakai URL terpisah, URL di dalam data terstruktur versi seluler diarahkan ke URL seluler.

### 4. Metadata

- Elemen title dan meta description setara di kedua versi.
- Judul halaman tidak dipendekkan khusus untuk ponsel sampai kehilangan nama produk atau layanan.

### 5. Gambar dan video

- Gambar berkualitas tinggi dan format yang didukung, bukan versi kecil yang buram.
- URL gambar stabil. Menurut Google, mengganti URL gambar bisa menyebabkan penurunan sementara lalu lintas dari pencarian gambar karena URL baru belum punya riwayat.
- Teks alt, judul gambar, keterangan, dan nama file sama dengan versi desktop.
- Video memakai URL stabil, format yang didukung, dan mudah ditemukan di halaman seluler.

### 6. Khusus website dengan URL terpisah (m.)

- Halaman error punya status yang sama di kedua versi.
- Tidak memakai fragmen URL (bagian setelah tanda #) untuk membedakan halaman.
- Setiap halaman desktop punya padanan seluler. Jangan arahkan banyak halaman desktop ke beranda seluler, karena halaman itu bisa hilang dari indeks.
- Kedua versi diverifikasi di Search Console.
- Anotasi hreflang menghubungkan seluler dengan seluler dan desktop dengan desktop. Topik bahasa ini dibahas di [website multi bahasa perusahaan](/website-multi-bahasa-perusahaan/).
- URL desktop menjadi kanonis, versi seluler menjadi alternatifnya.

## Cara memeriksa apa yang dilihat Google

Alat utama untuk mengecek adalah Inspeksi URL di Google Search Console. Menurut [halaman bantuan Search Console tentang alat Inspeksi URL](https://support.google.com/webmasters/answer/9012289?hl=en), alat ini menampilkan informasi tentang versi halaman yang diindeks Google, termasuk jenis user agent yang dipakai saat perayapan, desktop atau seluler. Ada juga tes langsung yang mengambil halaman secara real time dan menampilkan tangkapan layar hasil render, HTML mentah, serta sumber daya yang dimuat.

Langkah praktis:

1. Buka Search Console, masukkan URL halaman penting, misalnya halaman layanan utama.
2. Lihat keterangan perayapan untuk memastikan halaman dirayapi dengan agen seluler.
3. Jalankan tes URL langsung, lalu buka tangkapan layar dan HTML hasil render.
4. Bandingkan dengan halaman desktop: apakah tabel, teks, dan tautan yang sama ada?
5. Kalau ada yang hilang, perbaiki di template seluler, lalu uji lagi.

Selain kelengkapan konten, kecepatan di ponsel juga perlu dipantau. Panduan dasarnya ada di [cara cek kecepatan website](/cara-cek-kecepatan-website/).

## Kesalahan yang sering terjadi

- **Menganggap versi seluler hanya pelengkap.** Di bawah mobile first indexing, versi seluler adalah versi yang dinilai.
- **Menghapus konten demi tampilan ringkas.** Lebih aman memakai akordeon atau tab daripada menghapus.
- **Data terstruktur hanya dipasang di template desktop.** Ini sering terjadi pada website dengan tema seluler terpisah.
- **Gambar seluler beresolusi rendah dengan teks alt kosong.** Gambar produk jadi sulit dipahami Google.
- **Noindex tertinggal di versi seluler** setelah tahap pengembangan.

Kalau website Anda masih memakai versi seluler terpisah dan perawatannya merepotkan, pindah ke desain responsif biasanya mengurangi pekerjaan ganda. Rencanakan dengan hati-hati karena perubahan URL bisa berdampak ke SEO. Pertimbangan umumnya dibahas di [cara agar website muncul di Google](/cara-agar-website-muncul-di-google/).

## Pertanyaan yang sering muncul

**Apakah website tanpa versi seluler tetap bisa muncul di Google?** Bisa. Menurut Google, versi seluler tidak wajib untuk masuk hasil penelusuran, tetapi sangat disarankan karena Google mengindeks dengan agen smartphone.

**Bolehkah konten disembunyikan di akordeon atau tab di ponsel?** Boleh. Panduan Google menyebut perubahan desain seperti akordeon atau tab tidak masalah, selama kontennya tetap ada dan tidak menunggu interaksi untuk dimuat.

**Apakah mobile first indexing menjamin peringkat naik kalau versi seluler diperbaiki?** Tidak ada jaminan. Perbaikan ini memastikan Google membaca konten lengkap Anda, sedangkan peringkat tetap dipengaruhi banyak faktor lain.

## Langkah berikutnya

Pilih tiga halaman terpenting di website Anda, misalnya beranda, halaman layanan utama, dan halaman kontak. Buka masing-masing di ponsel dan di laptop, lalu catat bagian apa saja yang hanya ada di salah satu versi.

Kalau hasilnya banyak perbedaan dan Anda ingin website yang konsisten di semua perangkat, lihat layanan [website dan landing page BikininAja](https://bikininaja.com/layanan/website-landing-page) atau baca [pertanyaan yang sering diajukan](https://bikininaja.com/faq).
