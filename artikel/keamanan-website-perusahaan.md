---
judul: Keamanan Website Perusahaan: Daftar Periksa Bulanan
ringkas: Keamanan website perusahaan bukan urusan IT saja. Pelajari HTTPS, pembaruan, akun admin, cadangan, dan daftar periksa bulanan yang bisa dijalankan.
slug: keamanan-website-perusahaan
tanggal: 2026-12-23 08:00
kategori: Website
tag: website perusahaan, owasp, autentikasi dua langkah, backup website, cms
kata_kunci: keamanan website perusahaan
penulis: BikininAja
status: terbit
---

Keamanan website perusahaan pada dasarnya adalah kebiasaan, bukan proyek sekali jadi. Lima hal paling mendasar: website memakai HTTPS, CMS dan plugin selalu diperbarui, akun admin dibatasi dan memakai autentikasi dua langkah, ada cadangan yang benar-benar bisa dipulihkan, dan ada satu orang yang jelas bertanggung jawab memeriksanya setiap bulan. Tidak ada website yang bisa dijamin seratus persen aman, tetapi kebiasaan ini menutup celah yang paling sering dipakai penyerang.

Artikel ini untuk pemilik dan manajer perusahaan yang punya website company profile, katalog produk, atau halaman penangkap prospek, dan ingin tahu apa yang perlu ditanyakan ke tim IT atau vendor.

## Mengapa website perusahaan jadi sasaran

Banyak perusahaan merasa websitenya terlalu kecil untuk diincar. Kenyataannya, banyak serangan berjalan otomatis: program mencari website dengan perangkat lunak lama atau kata sandi lemah, lalu masuk tanpa peduli siapa pemiliknya. Website yang dibobol bisa dipakai untuk menyebar spam, mengarahkan pengunjung ke situs lain, atau mencuri data formulir.

Dampaknya bagi perusahaan B2B bukan hanya teknis. Calon pembeli yang melihat peringatan di browser atau hasil pencarian yang aneh bisa ragu menghubungi Anda. Data prospek yang bocor juga menyentuh kewajiban perlindungan data, yang kami bahas di artikel [UU PDP untuk website perusahaan](/uu-pdp-untuk-website-perusahaan/).

## Cara website biasanya dibobol

Panduan web.dev dari Google tentang [cara paling umum situs dibobol spammer](https://web.dev/articles/top-ways-sites-get-hacked-by-spammers) menyebut beberapa pintu masuk utama:

- **Kata sandi yang bocor atau mudah ditebak.** Kombinasi nama pengguna dan kata sandi yang berhasil dipakai di satu layanan sering dicoba lagi di layanan lain.
- **Pembaruan keamanan yang terlewat.** Penyerang aktif mencari perangkat lunak lama dengan celah yang sudah diketahui.
- **Tema dan plugin yang tidak aman.** Panduan tersebut menyebut tema dan plugin yang usang atau belum ditambal sebagai sumber kerentanan besar, termasuk versi gratis dari plugin berbayar yang diunduh dari situs tidak resmi.
- **Rekayasa sosial.** Misalnya email palsu yang memancing admin memberikan kata sandi.
- **Celah kebijakan keamanan.** Misalnya hak admin yang diberikan terlalu luas atau unggahan file yang tidak diperiksa.
- **Kebocoran data.** Data rahasia terbuka karena salah konfigurasi atau pesan error yang terlalu rinci.

## Risiko umum menurut OWASP Top 10

OWASP adalah komunitas terbuka yang menerbitkan daftar risiko keamanan aplikasi web paling penting. Menurut halaman [OWASP Top 10:2025](https://top10.owasp.org/2025/0x00_2025-Introduction/), urutannya adalah:

| Kode | Risiko | Artinya bagi pemilik website |
|---|---|---|
| A01 | Broken Access Control | Orang bisa membuka halaman atau data yang seharusnya bukan haknya |
| A02 | Security Misconfiguration | Pengaturan server atau CMS dibiarkan bawaan atau salah |
| A03 | Software Supply Chain Failures | Masalah datang dari komponen pihak ketiga, misalnya plugin atau pustaka |
| A04 | Cryptographic Failures | Data sensitif tidak dienkripsi dengan benar |
| A05 | Injection | Input formulir dipakai untuk menyusupkan perintah berbahaya |
| A06 | Insecure Design | Celah sudah ada sejak tahap rancangan |
| A07 | Authentication Failures | Proses masuk akun lemah, misalnya tanpa batas percobaan |
| A08 | Software or Data Integrity Failures | Pembaruan atau data tidak diperiksa keasliannya |
| A09 | Security Logging and Alerting Failures | Serangan terjadi tanpa tercatat atau tanpa peringatan |
| A10 | Mishandling of Exceptional Conditions | Sistem salah bereaksi saat terjadi kondisi tidak normal |

Anda tidak perlu menguasai semuanya. Yang penting, saat membuat atau merawat website, tanyakan ke vendor bagaimana risiko ini ditangani, terutama A01, A02, dan A03 yang paling sering bersinggungan dengan website company profile berbasis CMS.

## Lima dasar keamanan website perusahaan

### 1. HTTPS di semua halaman

HTTPS mengenkripsi data antara browser pengunjung dan server, termasuk isi formulir dan proses masuk admin. Pastikan semua halaman, bukan hanya halaman formulir, memakai HTTPS dan versi HTTP otomatis dialihkan. Periksa juga tanggal kedaluwarsa sertifikat, kecuali penyedia hosting Anda memperbaruinya otomatis.

### 2. CMS, tema, dan plugin selalu diperbarui

Panduan web.dev menyarankan menerapkan pembaruan untuk server web, CMS, dan setiap plugin, menyalakan pembaruan otomatis bila tersedia, dan berlangganan pengumuman keamanan. Hapus plugin yang tidak dipakai atau tidak lagi dirawat pengembangnya. Menurut panduan tersebut, saat menghapus plugin, hapus filenya, jangan hanya dinonaktifkan.

### 3. Akun admin yang rapi dan autentikasi dua langkah

- Setiap orang punya akun sendiri. Jangan berbagi satu akun admin bersama.
- Berikan hak admin hanya kepada yang benar-benar perlu. Penulis konten cukup diberi peran editor.
- Nyalakan autentikasi dua langkah untuk semua akun admin, hosting, domain, dan email yang dipakai untuk memulihkan akun.
- Cabut akses segera saat karyawan atau vendor berhenti bekerja sama.

### 4. Cadangan yang bisa dipulihkan

Cadangan yang tidak pernah diuji belum tentu bisa dipakai. Simpan cadangan file dan database secara rutin, simpan salinannya di tempat terpisah dari server utama, dan coba pulihkan sesekali ke lingkungan uji. Tanyakan ke penyedia hosting berapa lama cadangan disimpan dan bagaimana cara memintanya.

### 5. Pemantauan dan tanda bahaya

Daftarkan website di Google Search Console. Menurut panduan web.dev tentang [cara mengetahui apakah situs dibobol](https://web.dev/articles/how-do-i-know-if-my-site-was-hacked), laporan Masalah Keamanan di Search Console menampilkan contoh URL yang dideteksi Google berisi konten hasil peretasan. Panduan itu juga menyarankan pencarian `site:` dengan domain Anda untuk melihat halaman asing yang mungkin ditambahkan penyerang.

## Daftar periksa bulanan

Jadwalkan 30 menit setiap bulan, lalu catat hasilnya:

- [ ] Semua halaman terbuka dengan HTTPS dan sertifikat belum mendekati kedaluwarsa.
- [ ] CMS, tema, dan plugin sudah versi terbaru. Plugin yang tidak dipakai sudah dihapus.
- [ ] Daftar akun admin sudah ditinjau. Akun orang yang sudah tidak terlibat sudah dicabut.
- [ ] Autentikasi dua langkah aktif di akun admin, hosting, domain, dan email pemulihan.
- [ ] Cadangan terakhir ada dan tanggalnya wajar. Uji pemulihan dilakukan setidaknya beberapa bulan sekali.
- [ ] Laporan Masalah Keamanan di Search Console bersih.
- [ ] Pencarian `site:domainanda` tidak menampilkan halaman asing.
- [ ] Formulir masih berfungsi dan data masuk ke tempat yang benar.
- [ ] Domain dan hosting belum mendekati masa habis.

## Siapa yang bertanggung jawab

Masalah keamanan sering muncul karena semua orang mengira orang lain yang mengurus. Tetapkan pembagian yang jelas:

| Peran | Tanggung jawab |
|---|---|
| Pemilik atau manajemen | Menunjuk penanggung jawab, menyetujui anggaran perawatan, memegang akses domain |
| Penanggung jawab internal | Menjalankan daftar periksa bulanan, menyimpan daftar akun dan vendor |
| Vendor atau tim IT | Pembaruan teknis, cadangan, perbaikan saat ada masalah |
| Penyedia hosting | Keamanan server sesuai layanan yang tertulis di kontrak |

Pastikan akun domain dan hosting terdaftar atas nama perusahaan, bukan akun pribadi karyawan atau vendor. Kalau vendor berganti, akses bisa dialihkan tanpa drama.

## Kesalahan yang sering terjadi

- **Satu kata sandi admin dipakai bersama** dan tidak pernah diganti sejak website dibuat.
- **Website dibiarkan setelah peluncuran.** Tidak ada kontrak perawatan, sehingga plugin bertahun-tahun tidak diperbarui.
- **Plugin bajakan** dipakai untuk menghemat biaya lisensi.
- **Cadangan hanya disimpan di server yang sama.** Kalau server bermasalah, cadangan ikut hilang.
- **Tidak ada yang memantau Search Console**, sehingga peretasan baru ketahuan saat pelanggan bertanya.

Kecepatan website juga sering ikut membaik saat plugin dirapikan. Cara mengukurnya ada di panduan [cara cek kecepatan website](/cara-cek-kecepatan-website/).

## Pertanyaan yang sering muncul

**Apakah HTTPS saja sudah cukup untuk keamanan website perusahaan?** Belum. HTTPS melindungi data saat dikirim, tetapi tidak menutup celah dari plugin usang, kata sandi lemah, atau akun admin yang terlalu banyak.

**Seberapa sering website perlu diperiksa?** Daftar periksa di artikel ini dirancang untuk bulanan. Pembaruan keamanan penting sebaiknya diterapkan secepatnya, tidak menunggu jadwal bulanan.

**Apa yang harus dilakukan kalau website terlanjur dibobol?** Amankan akun dengan mengganti kata sandi dan mengaktifkan autentikasi dua langkah, hubungi vendor atau penyedia hosting, pulihkan dari cadangan yang bersih, lalu cek laporan Masalah Keamanan di Search Console.

## Langkah berikutnya

Mulai minggu ini: buat daftar semua akun admin website, hosting, dan domain perusahaan Anda, lalu cek apakah masing-masing sudah memakai autentikasi dua langkah. Daftar itu menjadi dasar daftar periksa bulanan.

Kalau Anda sedang merencanakan website baru atau ingin merapikan website lama, lihat layanan [website dan landing page BikininAja](https://bikininaja.com/layanan/website-landing-page) atau [hubungi kami](https://bikininaja.com/kontak) untuk berdiskusi.
