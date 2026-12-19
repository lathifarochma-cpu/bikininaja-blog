---
judul: Keamanan Aplikasi Mobile Perusahaan: Panduan OWASP MASVS
ringkas: Keamanan aplikasi mobile perusahaan bisa diukur dengan standar OWASP MASVS. Ini area yang diperiksa, uji sebelum rilis, dan yang perlu diminta dari vendor.
slug: keamanan-aplikasi-mobile
tanggal: 2026-12-23 17:00
kategori: Aplikasi
tag: owasp masvs, mastg, android, aplikasi perusahaan, vendor aplikasi
kata_kunci: keamanan aplikasi mobile
penulis: BikininAja
status: terbit
---

Keamanan aplikasi mobile untuk perusahaan sebaiknya diukur dengan standar yang jelas, bukan sekadar janji vendor bahwa aplikasinya "aman". Standar yang paling banyak dirujuk adalah OWASP MASVS, yang membagi keamanan aplikasi ke beberapa area seperti penyimpanan data, komunikasi jaringan, dan autentikasi, serta OWASP MASTG sebagai panduan pengujiannya. Dengan dua acuan ini, perusahaan bisa menanyakan hal yang tepat ke vendor dan meminta bukti pengujian sebelum aplikasi dirilis.

Artikel ini untuk pemilik dan manajer perusahaan yang sedang membuat atau sudah punya aplikasi untuk pelanggan, mitra, atau karyawan, misalnya aplikasi pemesanan, aplikasi sales lapangan, atau portal distributor.

## Mengapa keamanan aplikasi mobile berbeda dari website

Aplikasi mobile berjalan di perangkat milik pengguna, yang tidak sepenuhnya Anda kendalikan. File aplikasi bisa diunduh dan dibongkar, data bisa tertinggal di perangkat, dan aplikasi berkomunikasi dengan server lewat jaringan yang belum tentu aman, misalnya WiFi publik.

Karena itu, keamanan aplikasi mobile mencakup tiga sisi sekaligus: aplikasi di perangkat, komunikasi ke server, dan server atau API di belakangnya. Kalau aplikasi menyimpan data pribadi pelanggan, kewajiban perlindungan datanya juga ikut berlaku. Gambaran umumnya ada di artikel [UU PDP untuk website perusahaan](/uu-pdp-untuk-website-perusahaan/).

## Mengenal OWASP MASVS, MASTG, dan MASWE

Menurut halaman [proyek OWASP Mobile Application Security (MAS)](https://owasp.org/mas), proyek unggulan OWASP ini terdiri dari tiga bagian:

- **MASVS**: standar keamanan dan privasi untuk aplikasi mobile.
- **MASWE**: kumpulan kelemahan yang khas pada aplikasi mobile.
- **MASTG**: panduan pengujian yang mencakup proses, teknik, alat, dan kasus uji, supaya penguji bisa menghasilkan pengujian yang konsisten dan lengkap.

Sederhananya, MASVS menjawab "apa yang harus aman", MASWE menjawab "kelemahan apa yang sering terjadi", dan MASTG menjawab "bagaimana cara mengujinya".

## Area keamanan aplikasi mobile menurut MASVS

Situs MAS mengelompokkan kontrol MASVS ke dalam delapan kelompok. Penjelasan di kolom kanan adalah ringkasan kami untuk pembaca nonteknis.

| Kelompok MASVS | Nama resmi | Pertanyaan untuk perusahaan |
|---|---|---|
| MASVS-STORAGE | Storage | Data sensitif apa yang disimpan di perangkat, dan bagaimana melindunginya? |
| MASVS-CRYPTO | Cryptography | Apakah enkripsi memakai cara standar yang benar? |
| MASVS-AUTH | Authentication and Authorization | Bagaimana pengguna masuk, dan apakah hak aksesnya diperiksa di server? |
| MASVS-NETWORK | Network Communication | Apakah semua komunikasi ke server terenkripsi? |
| MASVS-PLATFORM | Platform Interaction | Apakah aplikasi berinteraksi aman dengan sistem operasi dan aplikasi lain? |
| MASVS-CODE | Code Quality | Apakah kode dan pustaka pihak ketiga terawat dan diperbarui? |
| MASVS-RESILIENCE | Resilience Against Reverse Engineering and Tampering | Seberapa sulit aplikasi dibongkar atau dimodifikasi? |
| MASVS-PRIVACY | Privacy | Data pribadi apa yang dikumpulkan, dan apakah sesuai kebutuhan? |

Tidak semua aplikasi butuh tingkat perlindungan yang sama. Aplikasi katalog produk berbeda kebutuhannya dengan aplikasi yang menyimpan data transaksi atau data pribadi pelanggan. Diskusikan dengan vendor kelompok mana yang paling relevan untuk aplikasi Anda.

## Praktik dasar dari panduan Android

[Panduan keamanan aplikasi dari Android Developers](https://developer.android.com/privacy-and-security/security-best-practices) memberi contoh praktik yang bisa dijadikan daftar pertanyaan:

### Penyimpanan data

- Simpan data pribadi pengguna di penyimpanan internal perangkat, yang menurut panduan tersebut terisolasi per aplikasi dan terhapus saat aplikasi dicopot.
- Gunakan penyimpanan eksternal hanya untuk file besar yang tidak sensitif. Panduan itu menyebut tidak ada keamanan yang diterapkan pada file di direktori cache eksternal.

### Komunikasi HTTPS

- Gunakan HTTPS untuk komunikasi dengan server.
- Nonaktifkan lalu lintas teks biasa (cleartext) lewat konfigurasi keamanan jaringan.
- Panduan itu mengingatkan bahwa pemeriksa sertifikat TLS tidak boleh menerima semua sertifikat begitu saja.

### Izin, pustaka, dan data sensitif

- Minta izin seminimal mungkin yang dibutuhkan aplikasi agar berfungsi.
- Perbarui pustaka dan dependensi, serta periksa pembaruan keamanan pustaka pihak ketiga sebelum rilis.
- Minta kredensial seperti PIN, kata sandi, pola, atau biometrik sebelum menampilkan informasi sensitif.

## Autentikasi yang perlu diperhatikan

Autentikasi sering menjadi titik lemah karena dikerjakan seadanya. Beberapa prinsip umum yang bisa Anda tanyakan:

- **Pemeriksaan hak akses dilakukan di server**, bukan hanya disembunyikan di tampilan aplikasi.
- **Sesi masuk punya batas waktu** dan bisa dicabut, misalnya saat karyawan keluar atau perangkat hilang.
- **Token atau kredensial tidak disimpan sembarangan** di perangkat.
- **Akun admin dan panel pengelola** di sisi server memakai autentikasi dua langkah.

## Uji keamanan sebelum rilis

Pengujian sebaiknya bukan langkah terakhir yang terburu-buru. Susun alurnya seperti ini:

1. **Tentukan cakupan.** Kelompok MASVS mana yang wajib diuji untuk aplikasi ini.
2. **Uji selama pengembangan.** Periksa kode dan pustaka secara rutin, bukan hanya menjelang rilis.
3. **Uji menyeluruh sebelum rilis** dengan merujuk kasus uji di MASTG, termasuk pengujian sisi server atau API.
4. **Catat temuan dan perbaikannya.** Temuan berisiko tinggi diperbaiki sebelum rilis.
5. **Ulangi setelah perubahan besar**, misalnya fitur pembayaran baru atau integrasi sistem baru.

Untuk aplikasi yang menangani data sangat sensitif, pertimbangkan pengujian oleh pihak independen di luar vendor pembuat. Pengujian mengurangi risiko, tetapi tidak menjamin aplikasi bebas celah.

Setelah lolos pengujian, langkah publikasinya ada di panduan [cara upload aplikasi ke Play Store](/cara-upload-aplikasi-ke-play-store/). Kalau kebutuhan Anda cukup dipenuhi aplikasi berbasis web, baca juga [apa itu PWA](/apa-itu-pwa/).

## Yang perlu diminta perusahaan dari vendor

Gunakan daftar ini saat memilih vendor atau meninjau kontrak:

- [ ] Standar keamanan yang dipakai, misalnya OWASP MASVS, dan kelompok kontrol yang dicakup.
- [ ] Laporan uji keamanan sebelum rilis, berisi temuan dan status perbaikannya.
- [ ] Daftar pustaka pihak ketiga yang dipakai dan rencana pembaruannya.
- [ ] Penjelasan data apa yang disimpan di perangkat dan di server, serta cara melindunginya.
- [ ] Kebijakan penanganan celah: siapa dihubungi, berapa lama perbaikan, dan bagaimana pembaruan dirilis.
- [ ] Kepemilikan akun developer, kode sumber, dan kunci penandatanganan aplikasi atas nama perusahaan.
- [ ] Masa perawatan dan pembaruan keamanan setelah rilis.

Poin kepemilikan sering terlupa. Kalau akun developer atau kunci penandatanganan dipegang vendor, perusahaan bisa kesulitan memperbarui aplikasi saat kerja sama berakhir.

## Kesalahan yang sering terjadi

- **Menganggap keamanan urusan vendor sepenuhnya** tanpa meminta bukti pengujian.
- **Kunci API atau kata sandi ditanam di dalam aplikasi**, padahal file aplikasi bisa dibongkar.
- **Sisi server terlupakan.** Aplikasinya rapi, tetapi API di belakangnya terbuka.
- **Izin aplikasi berlebihan**, misalnya meminta akses kontak atau lokasi tanpa kebutuhan jelas.
- **Tidak ada rencana pembaruan** setelah rilis, sehingga pustaka usang menumpuk.

## Pertanyaan yang sering muncul

**Apa itu OWASP MASVS?** Standar keamanan dan privasi untuk aplikasi mobile dari proyek OWASP Mobile Application Security. Standar ini dilengkapi MASTG sebagai panduan pengujian.

**Apakah keamanan aplikasi mobile cukup diuji sekali sebelum rilis?** Belum cukup. Ulangi pengujian setelah perubahan besar dan perbarui pustaka secara rutin, karena celah baru bisa ditemukan kapan saja.

**Apa yang paling penting diminta dari vendor aplikasi?** Laporan uji keamanan yang merujuk standar jelas, penjelasan data yang disimpan, dan kepastian bahwa akun developer serta kode sumber dimiliki perusahaan.

## Langkah berikutnya

Kalau aplikasi Anda sudah berjalan, minta vendor menjelaskan data apa saja yang disimpan di perangkat pengguna dan bagaimana komunikasi ke server diamankan. Jawabannya akan menunjukkan kelompok MASVS mana yang perlu diprioritaskan.

Kalau Anda sedang merencanakan aplikasi baru untuk pelanggan atau tim, lihat layanan [aplikasi Play Store BikininAja](https://bikininaja.com/layanan/aplikasi-play-store) atau [hubungi kami](https://bikininaja.com/kontak) untuk berdiskusi.
