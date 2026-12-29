---
judul: Hosting Website Perusahaan: Jenis dan Cara Memilihnya
ringkas: Hosting website perusahaan: beda shared, VPS, cloud, dan hosting statis, hal yang dicek sebelum memilih, dan siapa yang sebaiknya memegang akunnya.
slug: hosting-website-perusahaan
tanggal: 2027-01-14 08:00
kategori: Website
tag: hosting website perusahaan, vps, cloud hosting, ssl, kecepatan website
kata_kunci: hosting website perusahaan
penulis: BikininAja
status: terbit
---

Hosting website perusahaan dipilih berdasarkan jenis website dan siapa yang akan merawatnya, bukan berdasarkan paket termurah atau paling mahal. Company profile yang isinya jarang berubah bisa jalan di hosting statis dengan CDN. Website dengan CMS seperti WordPress cocok di shared hosting yang layak atau VPS. Aplikasi web dengan banyak pengguna dan data biasanya butuh cloud atau server sendiri. Apa pun jenisnya, pastikan ada cadangan otomatis, SSL, dukungan teknis yang bisa dihubungi, dan akun yang terdaftar atas nama perusahaan.

Artikel ini untuk pemilik dan manajer perusahaan yang sedang memilih hosting untuk website baru, atau merasa website yang ada lambat dan sering bermasalah.

## Jenis hosting website perusahaan

Hosting adalah tempat file dan data website disimpan di server agar bisa dibuka orang lewat internet. Ada empat jenis yang paling sering ditemui:

| Jenis | Cara kerja singkat | Cocok untuk | Yang perlu diperhatikan |
|---|---|---|---|
| Shared hosting | Satu server dipakai bersama banyak website | Website CMS dengan pengunjung tidak terlalu besar | Kinerja bisa terpengaruh website lain di server yang sama |
| VPS | Satu server dibagi menjadi beberapa server virtual dengan jatah sumber daya sendiri | Website yang butuh pengaturan server lebih bebas | Perlu orang yang paham mengurus server, kecuali paketnya dikelola penyedia |
| Cloud | Sumber daya server bisa ditambah atau dikurangi sesuai kebutuhan | Aplikasi web, toko online, sistem dengan lonjakan pengunjung | Biaya mengikuti pemakaian, perlu pemantauan dan keahlian teknis |
| Hosting statis + CDN | File HTML, CSS, dan gambar disajikan dari banyak lokasi tanpa server aplikasi | Company profile, landing page, blog yang dibangun jadi file statis | Tidak bisa menjalankan CMS atau basis data langsung di server |

Panduan [web.dev tentang mengoptimalkan Time to First Byte](https://web.dev/articles/optimize-ttfb) menyebut shared hosting umumnya lebih lambat, dan itu masih wajar untuk website kecil yang kebanyakan menyajikan file statis. Untuk aplikasi yang lebih besar, dipersonalisasi, atau banyak memakai basis data, pilihan hosting menjadi sangat penting.

### Hosting statis untuk company profile

Banyak website perusahaan sebenarnya hanya berisi profil, layanan, portofolio, dan kontak. Untuk website seperti ini, hosting statis layak dipertimbangkan karena tidak ada panel admin dan basis data di server publik. Pembahasan lebih lengkap soal pilihan teknologinya ada di artikel [WordPress atau website custom](/wordpress-atau-website-custom/).

Tetap baca ketentuan layanannya. Sebagai contoh, [dokumentasi batas GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits) menyebut layanan itu tidak dimaksudkan sebagai hosting gratis untuk menjalankan bisnis online yang ditujukan untuk transaksi komersial, tidak boleh dipakai untuk transaksi sensitif seperti mengirim kata sandi atau nomor kartu kredit, dan punya batas ukuran situs 1 GB serta batas lunak bandwidth 100 GB per bulan. Layanan lain punya ketentuan sendiri, jadi cek halaman resminya sebelum memutuskan.

## Hal yang dicek sebelum memilih hosting

### Uptime dan SLA

SLA (service level agreement) adalah janji tertulis penyedia soal ketersediaan layanan dan kompensasinya kalau janji itu tidak terpenuhi. Baca tiga hal di halaman SLA penyedia: angka ketersediaan yang dijanjikan, bagaimana gangguan diukur, dan apa kompensasinya. Untuk gambaran, ketersediaan 99,9% dalam sebulan 30 hari masih memberi ruang henti sekitar 43 menit. Periksa bentuk kompensasinya. Jangan menganggap SLA sebagai asuransi atas penjualan yang hilang saat website mati.

### Cadangan dan pemulihan

Tanyakan seberapa sering cadangan dibuat, berapa lama disimpan, di mana disimpan, dan bagaimana cara memulihkannya. Simpan juga salinan cadangan di luar akun hosting yang sama. Daftar pekerjaan rutinnya ada di artikel [maintenance website perusahaan](/maintenance-website-perusahaan/).

### Lokasi server dan kecepatan

Jarak antara pengunjung dan server memengaruhi kecepatan. Menurut panduan web.dev yang sama, pengguna yang jauh dari server asal bisa mengalami TTFB tinggi, dan CDN membantu dengan menyimpan salinan konten di server yang lebih dekat dengan pengunjung. Web.dev menyarankan sebagian besar situs menargetkan TTFB 0,8 detik atau kurang, dan menyebut hosting sebagai hal pertama yang perlu dipertimbangkan sebelum optimasi lain. Kalau calon pembeli Anda kebanyakan di Indonesia, tanyakan lokasi server atau apakah ada CDN. Cara mengukur kecepatan website ada di artikel [cara cek kecepatan website](/cara-cek-kecepatan-website/), dan pembahasan CDN ada di artikel [Cloudflare untuk website perusahaan](/cloudflare-untuk-website-perusahaan/).

### SSL dan HTTPS

Semua halaman website perusahaan sebaiknya memakai HTTPS. Salah satu sumber sertifikat yang umum adalah Let's Encrypt, lembaga sertifikat nirlaba yang gratis dan otomatis. Menurut [FAQ Let's Encrypt](https://letsencrypt.org/docs/faq/), mereka tidak memungut biaya untuk sertifikatnya, tetapi integrator seperti penyedia hosting kadang mengenakan biaya kecil untuk mengurusnya. Tanyakan ke calon penyedia hosting sertifikat apa yang dipakai dan apakah termasuk dalam paket. Sertifikat bawaannya berlaku 90 hari, dan Let's Encrypt menyarankan memperbaruinya setiap 60 hari. Jadi pastikan perpanjangan berjalan otomatis di hosting Anda, bukan menunggu diingat orang.

### Dukungan teknis

Tanyakan lewat saluran apa dukungan bisa dihubungi, apakah tersedia di luar jam kerja, dan apakah paketnya termasuk bantuan mengurus server (managed) atau hanya menyediakan server kosong (unmanaged). Untuk perusahaan tanpa tim IT yang menangani server, paket yang dikelola biasanya lebih aman.

### Akses dan kemudahan pindah

Pastikan perusahaan bisa mengakses panel hosting, mengunduh semua file dan basis data, dan mengatur DNS. Tanyakan juga apakah penyedia membantu migrasi masuk, dan bagaimana caranya kalau suatu hari ingin pindah. Kalau pindah hosting sekaligus mengganti alamat, ikuti langkah di artikel [migrasi website tanpa kehilangan SEO](/migrasi-website-tanpa-kehilangan-seo/).

## Siapa yang sebaiknya memegang akun hosting

Akun hosting, domain, dan DNS sebaiknya terdaftar atas nama perusahaan dengan email perusahaan, misalnya alamat bersama tim IT atau marketing, bukan email pribadi karyawan atau vendor. Vendor cukup diberi akses sesuai kebutuhan. Aktifkan autentikasi dua langkah di akun hosting dan email pemulihannya.

Alasannya sederhana: kalau karyawan berhenti atau vendor berganti, akses bisa dialihkan tanpa harus meminta-minta. Tagihan dan pengingat perpanjangan juga masuk ke alamat yang terus dibaca. Daftar akun yang perlu diamankan ada di artikel [keamanan website perusahaan](/keamanan-website-perusahaan/).

## Daftar cek hosting website perusahaan

- [ ] Jenis hosting sesuai jenis website (statis, CMS, atau aplikasi).
- [ ] Halaman SLA sudah dibaca, termasuk cara klaim kompensasi.
- [ ] Cadangan otomatis aktif, dan ada salinan di luar akun hosting.
- [ ] Pemulihan cadangan pernah diuji.
- [ ] Lokasi server atau CDN sesuai lokasi calon pembeli.
- [ ] SSL aktif di semua halaman dan diperpanjang otomatis.
- [ ] Saluran dukungan teknis jelas, termasuk di luar jam kerja.
- [ ] Akun atas nama perusahaan, dengan autentikasi dua langkah.
- [ ] Perusahaan bisa mengunduh semua file dan basis data sendiri.

## Pertanyaan yang sering muncul

**Apakah website perusahaan harus memakai VPS?** Tidak harus. Company profile yang isinya jarang berubah bisa berjalan baik di hosting statis atau shared hosting yang layak. VPS dan cloud lebih masuk akal untuk aplikasi web, toko online, atau website dengan banyak pengunjung dan pengolahan data.

**Apakah hosting gratis aman untuk website perusahaan?** Bisa untuk website statis, asalkan ketentuan layanannya mengizinkan pemakaian Anda. Baca halaman batas dan ketentuannya. Sebagai contoh, GitHub Pages tidak dimaksudkan untuk menjalankan bisnis online yang berisi transaksi komersial.

**Kapan perlu pindah hosting?** Saat website sering tidak bisa dibuka, lambat padahal halaman sudah dioptimalkan, dukungan teknis sulit dihubungi, atau perusahaan tidak punya akses penuh ke file dan basis datanya sendiri.

## Langkah berikutnya

Buka panel hosting website Anda minggu ini dan cek empat hal: atas nama siapa akunnya, kapan cadangan terakhir dibuat, apakah SSL diperpanjang otomatis, dan siapa yang bisa dihubungi kalau website mati. Catat jawabannya di satu dokumen bersama tim.

Kalau Anda sedang menyiapkan website baru dan ingin hosting dipilih sesuai jenis websitenya, lihat [layanan website dan landing page BikininAja](https://bikininaja.com/layanan/website-landing-page).
