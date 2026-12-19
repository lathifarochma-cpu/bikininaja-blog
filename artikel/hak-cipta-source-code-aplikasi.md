---
judul: Hak Cipta Source Code Aplikasi: Siapa Pemiliknya?
ringkas: Hak cipta source code aplikasi buatan vendor tidak otomatis milik perusahaan. Pahami UU Hak Cipta, klausul pengalihan, akses repositori, dan pencatatan.
slug: hak-cipta-source-code-aplikasi
tanggal: 2026-12-28 17:00
kategori: Aplikasi
tag: hak cipta, program komputer, kontrak vendor, pencatatan ciptaan, djki
kata_kunci: hak cipta source code
penulis: BikininAja
status: terbit
---

Hak cipta source code aplikasi yang dibuat vendor tidak otomatis menjadi milik perusahaan yang membayar. Menurut Undang-Undang Hak Cipta, program komputer adalah ciptaan yang dilindungi, dan untuk ciptaan yang dibuat berdasarkan pesanan, pihak yang membuatnya dianggap sebagai pencipta dan pemegang hak cipta, kecuali diperjanjikan lain. Karena itu, kontrak dengan vendor perlu mengatur pengalihan hak cipta dan akses ke repositori kode secara tertulis.

Artikel ini untuk pemilik dan manajer perusahaan yang sedang memesan aplikasi internal, aplikasi pelanggan, atau sistem khusus dari pihak luar. Isinya penjelasan umum, bukan nasihat hukum. Untuk keputusan dan penyusunan kontrak, konsultasikan dengan konsultan hukum.

## Program komputer dilindungi hak cipta

Dasar hukumnya adalah [Undang-Undang Nomor 28 Tahun 2014 tentang Hak Cipta](https://peraturan.go.id/files/uu28-2014bt.pdf). Beberapa ketentuan yang relevan:

- **Pasal 1 angka 1** menyebut hak cipta sebagai hak eksklusif pencipta yang timbul secara otomatis berdasarkan prinsip deklaratif setelah ciptaan diwujudkan dalam bentuk nyata.
- **Pasal 1 angka 9** mendefinisikan program komputer sebagai seperangkat instruksi yang diekspresikan dalam bentuk bahasa, kode, skema, atau dalam bentuk apa pun, yang ditujukan agar komputer bekerja melakukan fungsi tertentu atau mencapai hasil tertentu.
- **Pasal 40 ayat (1) huruf s** memasukkan program komputer dalam daftar ciptaan yang dilindungi.
- **Pasal 59 ayat (1)** mengatur bahwa pelindungan hak cipta atas program komputer berlaku selama 50 tahun sejak pertama kali dilakukan pengumuman.

Artinya, source code aplikasi Anda sudah dilindungi sejak dibuat, tanpa harus didaftarkan lebih dulu. Pertanyaan yang lebih penting bagi perusahaan adalah: dilindungi atas nama siapa?

## Siapa pemegang hak cipta source code bila aplikasi dibuat vendor

**Pasal 36** UU Hak Cipta mengatur bahwa, kecuali diperjanjikan lain, pencipta dan pemegang hak cipta atas ciptaan yang dibuat dalam hubungan kerja atau berdasarkan pesanan adalah pihak yang membuat ciptaan.

Dalam praktik, ini berarti:

- Kalau kontrak tidak mengatur apa pun soal hak cipta, vendor yang membuat aplikasi bisa dianggap sebagai pemegang hak ciptanya.
- Perusahaan yang membayar mungkin hanya memegang hak memakai, tergantung isi kontrak.
- Kata kunci dalam pasal tersebut adalah "kecuali diperjanjikan lain". Jadi kontrak tertulis menentukan.

**Pasal 16 ayat (2)** juga menyebut bahwa hak cipta dapat beralih atau dialihkan, baik seluruhnya maupun sebagian, salah satunya karena perjanjian tertulis. Inilah dasar klausul pengalihan hak cipta dalam kontrak pengembangan aplikasi.

Untuk karyawan internal yang menulis kode dalam hubungan kerja, Pasal 36 juga berlaku dengan prinsip yang sama. Perjanjian kerja sebaiknya ikut mengatur hal ini. Bahas dengan konsultan hukum Anda untuk situasi yang spesifik.

## Klausul yang perlu ada dalam kontrak dengan vendor

Berikut hal-hal yang umumnya dibahas. Rumusan akhirnya serahkan ke konsultan hukum.

### Pengalihan hak cipta

- Sebutkan dengan jelas bahwa hak cipta atas source code, desain, dan dokumentasi yang dibuat khusus untuk perusahaan dialihkan kepada perusahaan.
- Tentukan kapan pengalihan berlaku, misalnya setelah pelunasan.
- Bedakan kode yang dibuat khusus dengan komponen milik vendor yang sudah ada sebelumnya. Untuk komponen milik vendor, biasanya perusahaan mendapat lisensi pemakaian.

### Komponen pihak ketiga dan sumber terbuka

Hampir semua aplikasi memakai pustaka (library) pihak ketiga, banyak di antaranya berlisensi sumber terbuka. Minta vendor menyerahkan daftar komponen pihak ketiga beserta lisensinya, agar perusahaan tahu kewajiban apa yang ikut melekat.

### Akses repositori dan serah terima

Hak cipta di atas kertas tidak banyak membantu kalau perusahaan tidak memegang kodenya. Atur dalam kontrak:

- **Repositori atas nama perusahaan.** Idealnya kode disimpan di akun repositori milik perusahaan sejak awal, dan vendor diberi akses sebagai kolaborator.
- **Serah terima lengkap.** Source code, petunjuk instalasi dan build, konfigurasi server, serta daftar akun layanan yang dipakai.
- **Akun layanan atas nama perusahaan.** Hosting, domain, basis data, akun developer toko aplikasi, dan layanan pihak ketiga. Untuk aplikasi Android, lihat juga panduan [cara upload aplikasi ke Play Store](/cara-upload-aplikasi-ke-play-store/).
- **Pencabutan akses.** Prosedur saat kerja sama berakhir.

### Kerahasiaan dan data

Kontrak juga perlu mengatur kerahasiaan kode dan data. Kalau aplikasi memproses data pribadi pelanggan atau karyawan, kewajiban pelindungan data ikut berlaku. Pembahasan umumnya ada di [UU PDP untuk website perusahaan](/uu-pdp-untuk-website-perusahaan/).

## Pencatatan ciptaan di DJKI

Hak cipta timbul otomatis, tetapi ciptaan bisa dicatatkan. **Pasal 64 ayat (2)** UU Hak Cipta menegaskan bahwa pencatatan ciptaan bukan merupakan syarat untuk mendapatkan hak cipta. Pencatatan diurus di Direktorat Jenderal Kekayaan Intelektual (DJKI) Kementerian Hukum.

Tata caranya diatur dalam [Peraturan Pemerintah Nomor 16 Tahun 2020 tentang Pencatatan Ciptaan dan Produk Hak Terkait](https://peraturan.go.id/files/pp16-2020bt.pdf). Menurut Pasal 6 PP tersebut, permohonan dilengkapi antara lain dengan:

- contoh ciptaan atau penggantinya;
- surat pernyataan kepemilikan ciptaan;
- surat pengalihan hak, bila hak ekonomi dialihkan dari pencipta kepada pemegang hak cipta;
- salinan akta pendirian, bila pemohon adalah badan hukum.

Poin surat pengalihan hak ini relevan untuk aplikasi buatan vendor. Kalau perusahaan ingin tercatat sebagai pemegang hak cipta, dokumen pengalihan dari vendor perlu disiapkan. Menurut Pasal 19 PP yang sama, permohonan bisa diajukan secara elektronik dan/atau nonelektronik. Untuk persyaratan teknis dan biaya terbaru, cek langsung layanan resmi DJKI.

Karena hak cipta sudah timbul otomatis, pencatatan berfungsi sebagai catatan administratif resmi, bukan pemberi hak. Diskusikan dengan konsultan hukum apakah pencatatan bermanfaat untuk aplikasi Anda.

## Daftar periksa untuk perusahaan

| Pertanyaan | Kalau jawabannya belum |
|---|---|
| Apakah kontrak mengatur siapa pemegang hak cipta? | Minta adendum, konsultasikan dengan konsultan hukum |
| Apakah kode ada di repositori milik perusahaan? | Minta pemindahan atau salinan lengkap |
| Apakah akun hosting, domain, dan toko aplikasi atas nama perusahaan? | Pindahkan kepemilikan akun |
| Apakah ada daftar komponen pihak ketiga dan lisensinya? | Minta vendor menyusun |
| Apakah ada dokumentasi build dan instalasi? | Jadikan syarat serah terima |

## Kesalahan yang sering terjadi

- **Mengira membayar berarti memiliki.** Tanpa klausul tertulis, Pasal 36 bisa menempatkan vendor sebagai pemegang hak cipta.
- **Kode hanya ada di laptop atau akun vendor.** Saat vendor sulit dihubungi, perusahaan tidak bisa memperbaiki atau mengembangkan aplikasi.
- **Akun toko aplikasi atas nama vendor.** Memindahkan aplikasi ke akun perusahaan belakangan bisa merepotkan.
- **Mengabaikan lisensi komponen pihak ketiga.** Beberapa lisensi punya kewajiban yang perlu dipenuhi.

## Pertanyaan yang sering muncul

**Apakah source code harus didaftarkan agar dilindungi?** Tidak. Menurut UU Hak Cipta, hak cipta timbul otomatis, dan Pasal 64 ayat (2) menyebut pencatatan bukan syarat untuk mendapatkan hak cipta.

**Kalau kontrak tidak menyebut hak cipta, siapa pemiliknya?** Pasal 36 mengatur bahwa, kecuali diperjanjikan lain, pihak yang membuat ciptaan berdasarkan pesanan adalah pencipta dan pemegang hak cipta. Konsultasikan dengan konsultan hukum untuk menilai kontrak Anda.

**Berapa lama hak cipta program komputer berlaku?** Menurut Pasal 59 ayat (1) UU Hak Cipta, 50 tahun sejak pertama kali dilakukan pengumuman.

## Langkah berikutnya

Ambil kontrak pengembangan aplikasi yang sedang berjalan, lalu cari kata "hak cipta" dan "source code". Kalau keduanya tidak muncul, bawa kontrak itu ke konsultan hukum sebelum proyek berikutnya dimulai.

Kalau Anda sedang merencanakan aplikasi dan ingin serah terima kode serta akun yang jelas sejak awal, lihat [layanan aplikasi Play Store BikininAja](https://bikininaja.com/layanan/aplikasi-play-store).
