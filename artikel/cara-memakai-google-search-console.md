---
judul: Cara Memakai Google Search Console untuk Website Perusahaan
ringkas: Panduan Google Search Console untuk website perusahaan: verifikasi properti, kirim sitemap, baca laporan Performa, cek pengindeksan, rutinitas mingguan.
slug: cara-memakai-google-search-console
tanggal: 2027-01-04 12:00
kategori: Website
tag: google search console, seo, sitemap, pengindeksan, website perusahaan
kata_kunci: google search console
penulis: BikininAja
status: terbit
---

Google Search Console adalah alat gratis dari Google untuk melihat bagaimana website perusahaan tampil di hasil pencarian: berapa kali muncul, berapa kali diklik, untuk kata kunci apa, dan halaman mana yang belum masuk indeks Google. Cara memakainya ada lima langkah: verifikasi properti, kirim sitemap, baca laporan Performa, periksa laporan pengindeksan, lalu pakai Inspeksi URL untuk halaman tertentu. Setelah itu, cukup luangkan waktu singkat setiap minggu untuk memeriksa beberapa angka.

Artikel ini untuk pemilik perusahaan, manajer marketing, dan tim yang bertanggung jawab atas website. Kalau website Anda belum terdaftar sama sekali di Google, baca dulu [cara agar website muncul di Google](/cara-agar-website-muncul-di-google/). Artikel ini melanjutkan dari sana: cara membaca dan memakai datanya.

## Langkah 1: Pilih jenis properti Google Search Console

Properti adalah website yang Anda pantau. Menurut [halaman bantuan Search Console tentang menambahkan properti](https://support.google.com/webmasters/answer/34592?hl=en), ada dua jenis properti website:

| Jenis | Yang tercakup | Cara verifikasi |
|---|---|---|
| Domain (contoh: namaperusahaan.co.id) | Semua subdomain (www, m, dan lainnya), serta http dan https | Hanya lewat catatan DNS |
| Awalan URL (contoh: https://www.namaperusahaan.co.id/) | Hanya URL yang diawali alamat itu persis, termasuk protokolnya | Ada beberapa cara, misalnya file HTML atau tag |

Untuk perusahaan, properti Domain biasanya lebih praktis karena satu properti mencakup semua varian alamat. Syaratnya, Anda atau tim IT punya akses ke pengaturan DNS domain. Kalau akses DNS dipegang vendor dan sulit diminta, properti Awalan URL bisa jadi jalan sementara. Ingat bahwa versi http dan https, juga setiap subdomain, masing-masing butuh properti sendiri kalau memakai jenis ini.

Google juga menyebut data mulai dikumpulkan sejak properti ditambahkan, dan biasanya mulai tampil dalam beberapa hari.

### Atur siapa yang memegang akses

Ini bagian yang sering terlewat di perusahaan. Menurut [halaman bantuan Search Console soal pemilik dan pengguna](https://support.google.com/webmasters/answer/7687615?hl=en), ada beberapa tingkat akses:

- **Pemilik terverifikasi**: memverifikasi lewat token (misalnya file atau tag) dan punya kendali penuh, termasuk menambah dan menghapus pengguna.
- **Pemilik yang didelegasikan**: diberi status pemilik oleh pemilik terverifikasi, dengan hak yang sama.
- **Pengguna penuh**: bisa melihat semua data dan melakukan sebagian tindakan, seperti mengirim sitemap, tetapi tidak bisa mengatur pengguna.
- **Pengguna terbatas**: hanya bisa melihat sebagian besar data.

Sarannya, pemilik terverifikasi sebaiknya akun Google milik perusahaan, bukan akun pribadi karyawan atau vendor. Vendor cukup diberi akses pengguna. Kalau ada karyawan atau vendor yang berhenti, Google menyarankan mencabut aksesnya lalu menghapus semua token verifikasi miliknya. Pembahasan lebih luas soal akun-akun penting website ada di artikel [keamanan website perusahaan](/keamanan-website-perusahaan/).

## Langkah 2: Kirim sitemap

Sitemap adalah daftar halaman website yang ingin Anda tunjukkan ke Google. Menurut [halaman bantuan laporan Sitemap](https://support.google.com/webmasters/answer/7451001?hl=en), caranya:

1. Pastikan sitemap sudah ada di website, biasanya di alamat seperti /sitemap.xml.
2. Uji alamat sitemap dengan Inspeksi URL (uji langsung) dan pastikan pengambilan halaman berhasil.
3. Buka menu **Sitemap**, tempel alamatnya di kolom "Tambahkan sitemap baru", lalu kirim.

Ada tiga status yang perlu Anda kenali: **Berhasil** (sitemap terbaca tanpa error), **Ada error** (terbaca tetapi ada masalah), dan **Tidak dapat mengambil** (Google gagal membuka sitemap). Mengirim sitemap memerlukan izin pemilik. Satu hal penting: Google menegaskan tidak ada jaminan setiap URL di sitemap akan dirayapi atau diindeks. Sitemap membantu Google menemukan halaman, bukan memaksa Google menampilkannya.

## Langkah 3: Baca laporan Performa

Di sinilah angka yang paling sering ditanyakan atasan. Menurut [halaman bantuan laporan Performa](https://support.google.com/webmasters/answer/7576553?hl=en-GB), ada empat metrik utama:

- **Klik**: berapa kali orang mengklik website Anda dari hasil pencarian Google.
- **Tayangan**: berapa kali website Anda muncul di hasil pencarian.
- **CTR**: klik dibagi tayangan.
- **Posisi rata-rata**: rata-rata posisi teratas website Anda di hasil pencarian.

Data bisa dipilah berdasarkan kueri, halaman, negara, perangkat, tampilan penelusuran, dan tanggal. Tampilan bawaannya tiga bulan terakhir. Data paling baru kadang masih sementara dan bisa berubah dalam beberapa jam.

Cara membacanya untuk website perusahaan:

1. **Buka tab Kueri.** Lihat kata kunci yang mendatangkan tayangan. Apakah itu kata kunci yang dipakai calon pembeli, atau justru kata kunci yang tidak relevan?
2. **Cari kueri dengan tayangan tinggi tetapi CTR rendah.** Biasanya judul atau deskripsi halaman kurang menarik, atau halamannya kurang cocok dengan maksud pencarian.
3. **Cari kueri di posisi belasan sampai dua puluhan.** Halaman ini sudah dikenali Google tetapi belum di halaman pertama. Memperkaya isinya sering lebih masuk akal daripada membuat halaman baru.
4. **Buka tab Halaman.** Lihat halaman mana yang paling banyak mendatangkan klik, lalu pastikan halaman itu punya tombol kontak atau formulir yang jelas.

Jangan panik melihat angka posisi naik turun. Google menjelaskan bahwa posisi dan CTR dihitung berbeda antara grafik (seluruh properti) dan tabel (per halaman), jadi totalnya bisa tidak sama.

## Langkah 4: Periksa laporan pengindeksan halaman

Laporan ini menjawab pertanyaan: halaman mana yang sudah masuk indeks Google, dan mana yang belum. Menurut [halaman bantuan laporan pengindeksan halaman](https://support.google.com/webmasters/answer/7440203?hl=en-419), Anda tidak perlu berharap semua URL terindeks. Halaman duplikat atau alternatif memang wajar tidak diindeks, dan status "tidak diindeks" tidak selalu berarti masalah.

Beberapa alasan yang sering muncul:

| Alasan | Artinya | Perlu tindakan? |
|---|---|---|
| Dikecualikan oleh tag noindex | Halaman meminta untuk tidak diindeks | Cek apakah memang disengaja |
| Halaman dengan pengalihan | URL ini mengarah ke halaman lain | Biasanya tidak |
| Tidak ditemukan (404) | Halaman sudah tidak ada | Tidak, kalau memang sengaja dihapus tanpa pengganti |
| Dirayapi, saat ini tidak diindeks | Google sudah membaca tetapi belum memasukkan ke indeks | Perbaiki isi kalau halamannya penting |
| Ditemukan, saat ini tidak diindeks | Google tahu halaman ini tetapi belum merayapinya | Pantau, pastikan ada tautan internal ke halaman itu |
| Halaman alternatif dengan tag kanonis yang tepat | Halaman ini menunjuk ke versi utamanya | Tidak |

Fokuskan perhatian pada halaman penting: halaman layanan, produk, dan kontak. Setelah memperbaiki masalah, Anda bisa menekan tombol **Validasi Perbaikan**. Menurut Google, validasi biasanya memakan waktu sampai sekitar dua minggu. Laporan ini juga punya filter untuk melihat hanya halaman yang ada di sitemap, sehingga Anda bisa fokus pada halaman yang memang ingin diindeks.

## Langkah 5: Pakai Inspeksi URL untuk halaman tertentu

Inspeksi URL berguna saat Anda baru menerbitkan atau memperbarui halaman penting. Menurut [halaman bantuan alat Inspeksi URL](https://support.google.com/webmasters/answer/9012289?hl=en), hasil yang tampil adalah versi halaman yang terakhir diindeks, bukan versi yang sedang tayang. Untuk melihat kondisi saat ini, jalankan **uji URL langsung**.

Kalau halaman belum terindeks, Anda bisa menekan **Minta pengindeksan**. Tiga hal yang perlu diingat:

- Permintaan tidak menjamin halaman masuk indeks.
- Ada batas harian untuk inspeksi dan permintaan pengindeksan per properti.
- Untuk banyak halaman sekaligus, Google menyarankan mengirim sitemap, bukan meminta satu per satu.

Kalau Anda sedang pindah domain atau mengganti struktur website, Inspeksi URL juga dipakai untuk menguji pengalihan. Langkah lengkapnya ada di artikel [migrasi website tanpa kehilangan SEO](/migrasi-website-tanpa-kehilangan-seo/).

## Rutinitas Google Search Console mingguan

Panduan [memulai Search Console dari Google Search Central](https://developers.google.com/search/docs/monitor-debug/search-console-start) menyebut Anda tidak perlu masuk setiap hari. Google akan mengirim email kalau ada masalah baru, dan mengecek sekitar sebulan sekali sudah cukup untuk banyak website. Untuk perusahaan yang aktif menerbitkan konten atau beriklan, rutinitas singkat setiap minggu membantu masalah tertangkap lebih cepat:

| Yang dicek | Di mana | Pertanyaannya |
|---|---|---|
| Klik dan tayangan 7 hari terakhir dibanding periode sebelumnya | Performa | Ada penurunan tajam? |
| Kueri baru yang mulai muncul | Performa, tab Kueri | Ada topik yang perlu dibuatkan atau diperkuat halamannya? |
| Halaman penting | Pengindeksan halaman | Ada halaman layanan yang keluar dari indeks? |
| Status sitemap | Sitemap | Masih berstatus Berhasil? |
| Email dari Search Console | Kotak masuk akun pemilik | Ada masalah keamanan atau tindakan manual? |

Catat angka utamanya di satu lembar kerja setiap minggu. Dalam beberapa bulan, catatan itu menjadi bahan yang jauh lebih berguna daripada kesan sesaat. Untuk strategi konten yang memanfaatkan data kueri ini, lihat artikel [SEO B2B untuk perusahaan](/seo-b2b-perusahaan/).

## Pertanyaan yang sering muncul

**Apakah Google Search Console berbayar?** Tidak. Google menyebut Search Console sebagai alat gratis yang bisa dipakai siapa pun yang punya website.

**Apa bedanya Search Console dengan Google Analytics?** Search Console menunjukkan penampilan website di hasil pencarian Google sebelum orang mengklik: tayangan, klik, kueri, dan pengindeksan. Google Analytics menunjukkan apa yang dilakukan pengunjung setelah masuk ke website. Penjelasannya ada di artikel [Google Analytics 4 untuk perusahaan](/google-analytics-4-untuk-perusahaan/).

**Apakah vendor website perlu dijadikan pemilik properti?** Tidak harus. Jadikan akun perusahaan sebagai pemilik terverifikasi, lalu beri vendor akses pengguna sesuai kebutuhan. Saat kerja sama selesai, cabut aksesnya dan hapus token verifikasinya.

## Langkah berikutnya

Minggu ini, buka Search Console dan cek dua hal: siapa saja yang tercatat sebagai pemilik properti, dan apakah sitemap website Anda masih berstatus Berhasil. Setelah itu, buat lembar kerja sederhana untuk mencatat klik, tayangan, dan kueri utama setiap minggu.

Kalau website perusahaan Anda belum punya sitemap, sulit diperbarui, atau aksesnya masih tersebar di tangan banyak orang, lihat [layanan pembuatan website dan landing page BikininAja](https://bikininaja.com/layanan/website-landing-page).
