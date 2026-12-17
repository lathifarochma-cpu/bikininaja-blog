---
judul: Cara Cek Kecepatan Website dengan PageSpeed Insights
ringkas: Cara cek kecepatan website gratis lewat PageSpeed Insights, arti LCP, INP, CLS, batas nilai yang dianggap baik, dan apa yang perlu diperbaiki dulu.
slug: cara-cek-kecepatan-website
tanggal: 2026-12-16 08:00
kategori: Website
tag: kecepatan website, pagespeed insights, core web vitals, website umkm, search console
kata_kunci: cara cek kecepatan website
penulis: BikininAja
status: terbit
---

Cara cek kecepatan website paling mudah dan gratis adalah memakai PageSpeed Insights dari Google: buka alatnya, tempel alamat halaman Anda, lalu baca dua bagian hasilnya, yaitu data pengunjung asli dan hasil uji simulasi. Yang perlu Anda perhatikan pertama bukan skor besar di tengah layar, melainkan tiga ukuran Core Web Vitals: LCP, INP, dan CLS. Kalau ketiganya masuk kategori baik, halaman Anda sudah dianggap cukup cepat oleh standar Google.

Artikel ini menjelaskan cara membaca hasilnya tanpa istilah teknis yang berlebihan, batas nilai yang dipakai Google, dan urutan perbaikan yang paling masuk akal untuk website usaha kecil.

## Kenapa kecepatan website penting untuk UMKM

Calon pembeli biasanya membuka website dari HP, sering kali dengan sinyal yang tidak stabil. Halaman yang lama terbuka, tombol yang telat bereaksi, atau tata letak yang meloncat saat dimuat membuat orang menutup halaman sebelum sempat membaca penawaran Anda.

Ini makin terasa kalau website dipakai sebagai tujuan iklan. Anda sudah membayar klik, tapi pengunjung pergi sebelum halaman selesai dimuat. Itulah kenapa kecepatan masuk daftar cek di artikel [landing page untuk iklan](/landing-page-untuk-iklan/).

Dari pengalaman kami merapikan website usaha kecil, penyebab lambat biasanya bukan hal yang rumit. Yang paling sering kami temukan adalah foto produk berukuran besar yang langsung diunggah dari kamera, terlalu banyak skrip tambahan, dan video yang otomatis diputar di bagian atas halaman.

## Cara cek kecepatan website dengan PageSpeed Insights

Langkahnya:

1. Buka PageSpeed Insights di browser (cari "PageSpeed Insights" di Google).
2. Tempel alamat lengkap halaman yang ingin dicek, misalnya halaman utama atau halaman produk yang paling sering dikunjungi.
3. Tekan **Analyze** dan tunggu beberapa detik.
4. Pilih tab **Mobile** dulu, karena kebanyakan pengunjung UMKM datang dari HP. Setelah itu cek tab **Desktop**.

Cek per halaman, bukan hanya halaman utama. Halaman yang menjadi tujuan iklan atau yang paling banyak foto biasanya justru yang paling lambat.

## Dua jenis data di hasil PageSpeed Insights

Menurut [penjelasan resmi tentang PageSpeed Insights](https://developers.google.com/speed/docs/insights/v5/about), hasilnya berisi dua jenis data yang berbeda sifatnya.

| Jenis data | Asalnya | Kegunaannya |
|---|---|---|
| Data lapangan (pengunjung asli) | Chrome User Experience Report, dari pengunjung nyata selama 28 hari terakhir | Menunjukkan pengalaman yang benar-benar dirasakan pengunjung |
| Data lab (simulasi) | Uji Lighthouse di lingkungan simulasi | Membantu mencari penyebab masalah dan mengecek perbaikan |

Website baru atau yang pengunjungnya masih sedikit sering tidak punya data lapangan. Itu normal. Dalam kondisi itu, pakai data lab sebagai patokan sambil menunggu pengunjung bertambah.

Skor angka di bagian data lab dibagi tiga: 90 ke atas dianggap baik, 50 sampai 89 perlu perbaikan, dan di bawah 50 dianggap buruk. Skor ini berguna sebagai gambaran, tapi bisa naik turun antarpengujian. Jangan panik kalau hasilnya berbeda beberapa poin saat Anda mengujinya ulang.

## Arti LCP, INP, dan CLS dalam bahasa sederhana

Core Web Vitals terdiri dari tiga ukuran:

- **LCP (Largest Contentful Paint):** seberapa cepat elemen terbesar di layar, biasanya foto utama atau judul besar, selesai tampil.
- **INP (Interaction to Next Paint):** seberapa cepat halaman bereaksi saat pengunjung mengetuk tombol atau membuka menu.
- **CLS (Cumulative Layout Shift):** seberapa sering tata letak bergeser saat dimuat, misalnya tombol yang tiba-tiba turun karena gambar di atasnya baru muncul.

Batas nilai yang dipakai PageSpeed Insights:

| Ukuran | Baik | Perlu perbaikan | Buruk |
|---|---|---|---|
| LCP | sampai 2,5 detik | 2,5 sampai 4 detik | di atas 4 detik |
| INP | sampai 200 milidetik | 200 sampai 500 milidetik | di atas 500 milidetik |
| CLS | sampai 0,1 | 0,1 sampai 0,25 | di atas 0,25 |

Angka yang dilaporkan adalah persentil ke-75, artinya nilai yang dialami tiga perempat pengunjung atau lebih baik. Google memakai angka ini supaya pengalaman pengunjung yang paling terganggu tetap terlihat. Halaman dianggap lolos Core Web Vitals kalau ketiganya masuk kategori baik.

## Pantau seluruh website lewat Search Console

PageSpeed Insights mengecek satu alamat sekali uji. Untuk melihat gambaran seluruh website, pakai laporan Core Web Vitals di Google Search Console. Menurut [panduan laporan Core Web Vitals](https://support.google.com/webmasters/answer/9205520?hl=en), laporan ini mengelompokkan halaman yang mirip, memisahkan hasil HP dan desktop, dan memakai sumber data pengunjung asli yang sama.

Kalau website Anda belum terdaftar di Search Console, ikuti dulu langkah di artikel [cara agar website muncul di Google](/cara-agar-website-muncul-di-google/). Laporan ini hanya berisi halaman yang sudah diindeks dan punya cukup data, jadi website yang masih sepi mungkin belum menampilkan apa pun.

## Urutan perbaikan untuk website usaha kecil

Bagian bawah hasil PageSpeed Insights berisi daftar saran yang panjang. Tidak semuanya perlu dikerjakan. Mulailah dari yang paling sering berdampak:

### 1. Kecilkan ukuran foto

Foto dari kamera HP bisa berukuran beberapa megabyte, padahal di layar hanya tampil selebar beberapa ratus piksel. Ubah ukurannya sesuai kebutuhan tampil dan kompres sebelum diunggah. Format modern seperti WebP biasanya menghasilkan berkas yang lebih kecil. Langkah ini sering memperbaiki LCP.

### 2. Kurangi skrip tambahan

Setiap widget, plugin, dan kode pelacak menambah beban. Simpan yang memang dipakai, misalnya pelacak iklan yang Anda pasang lewat panduan [cara pasang Meta Pixel](/cara-pasang-meta-pixel/), dan hapus yang sudah tidak terpakai. Skrip yang berat juga sering memperburuk INP.

### 3. Beri ruang untuk gambar dan banner

CLS sering terjadi karena gambar tidak punya ukuran tetap, atau banner promosi muncul belakangan dan mendorong isi ke bawah. Tentukan lebar dan tinggi gambar di kode, dan siapkan ruang untuk elemen yang muncul belakangan.

### 4. Hindari video berat di bagian atas

Video latar yang otomatis diputar terlihat menarik, tapi memperlambat tampilan awal di HP. Pertimbangkan foto diam dengan tombol putar, atau taruh videonya lebih ke bawah.

### 5. Uji ulang setelah setiap perubahan

Setelah satu perbaikan, jalankan ulang PageSpeed Insights. Ingat, data lab langsung berubah, sedangkan data lapangan butuh waktu karena dihitung dari 28 hari terakhir.

## Kesalahan yang sering terjadi saat mengecek kecepatan

- **Mengejar skor 100.** Skor sempurna bukan tujuan. Yang penting pengunjung bisa membaca dan menghubungi usaha Anda dengan lancar.
- **Hanya mengecek di desktop.** Hasil desktop biasanya lebih bagus. Pengunjung Anda kemungkinan besar memakai HP.
- **Mengecek dari Wi-Fi kantor saja.** Coba juga buka halaman Anda dari HP dengan data seluler untuk merasakan sendiri pengalamannya.
- **Mengubah banyak hal sekaligus.** Kalau ada yang rusak, sulit melacak penyebabnya. Ubah sedikit demi sedikit.

## Pertanyaan yang sering muncul

**Apakah skor PageSpeed harus 100?** Tidak. Skor sempurna bukan tujuan. Yang penting pengunjung bisa membaca dan menghubungi usaha Anda dengan lancar.

**Kenapa hasil di tab Mobile lebih penting?** Calon pembeli biasanya membuka website dari HP, sering dengan sinyal tidak stabil. Hasil desktop biasanya lebih bagus, jadi jangan hanya mengecek di desktop.

**Apa yang sebaiknya diperbaiki lebih dulu?** Mulailah dari yang paling sering berdampak, terutama foto yang terlalu besar. Setelah halaman cepat, pastikan pengunjung mudah menghubungi Anda.

## Langkah berikutnya

Cek tiga halaman terpenting di website Anda hari ini: halaman utama, halaman produk atau layanan utama, dan halaman yang menjadi tujuan iklan. Catat nilai LCP, INP, dan CLS di tab Mobile, lalu mulai dari perbaikan foto. Setelah halaman cepat, pastikan pengunjung mudah menghubungi Anda, misalnya dengan [tombol WhatsApp di website](/tombol-whatsapp-di-website/).

Kalau Anda ingin website yang dari awal dibangun ringan dan siap dipakai untuk iklan, lihat [layanan website dan landing page BikininAja](https://bikininaja.com/layanan/website-landing-page) atau baca dulu [pertanyaan yang sering diajukan](https://bikininaja.com/faq).
