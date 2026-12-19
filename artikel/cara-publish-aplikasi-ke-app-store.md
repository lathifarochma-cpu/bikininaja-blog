---
judul: Cara Publish Aplikasi ke App Store untuk Perusahaan
ringkas: Cara publish aplikasi ke App Store atas nama perusahaan: daftar Apple Developer Program, siapkan D-U-N-S, uji di TestFlight, dan hindari penolakan umum.
slug: cara-publish-aplikasi-ke-app-store
tanggal: 2026-12-20 17:00
kategori: Aplikasi
tag: app store, apple developer program, testflight, d-u-n-s, aplikasi ios
kata_kunci: cara publish aplikasi ke app store
penulis: BikininAja
status: terbit
---

Cara publish aplikasi ke App Store atas nama perusahaan terdiri dari empat tahap besar: mendaftarkan perusahaan ke Apple Developer Program sebagai organisasi (dengan nomor D-U-N-S), membuat catatan aplikasi di App Store Connect dan mengunggah build, menguji lewat TestFlight, lalu mengirim aplikasi ke App Review. Tahap yang paling sering memakan waktu justru bukan teknis, melainkan verifikasi badan usaha dan perbaikan setelah review.

Artikel ini untuk pemilik dan manajer perusahaan yang ingin aplikasi internal atau aplikasi pelanggannya tersedia di iPhone, dan ingin akun serta aplikasinya tercatat atas nama perusahaan, bukan atas nama vendor atau karyawan.

## Daftar sebagai organisasi di Apple Developer Program

Apple membedakan pendaftaran perorangan dan organisasi. Untuk perusahaan, pendaftaran organisasi membuat nama perusahaan tampil sebagai penjual di App Store dan akun tetap milik perusahaan.

Menurut [halaman bantuan pendaftaran Apple Developer](https://developer.apple.com/support/enrollment/), syarat pendaftaran organisasi antara lain:

- **Badan hukum.** Organisasi harus berbentuk badan hukum agar bisa membuat kontrak dengan Apple. Apple tidak menerima DBA, usaha fiktif, nama dagang, atau kantor cabang.
- **Kewenangan hukum.** Orang yang mendaftarkan harus punya kewenangan hukum untuk mengikat organisasi pada perjanjian.
- **Nomor D-U-N-S** untuk memverifikasi identitas dan status badan hukum organisasi (tidak wajib untuk instansi pemerintah).
- **Website publik yang berfungsi**, dengan nama domain yang terkait dengan organisasi.
- **Email kantor** yang terkait dengan domain organisasi.
- **Apple Account dengan autentikasi dua faktor aktif**, dan pendaftar sudah berusia dewasa menurut hukum di wilayahnya.

Soal biaya, halaman yang sama menyebut biaya tahunan Apple Developer Program adalah 99 USD, dalam mata uang lokal bila tersedia, dan harga bisa berbeda per wilayah. Itu menurut halaman tersebut per Desember 2026; angka final ditampilkan saat proses pendaftaran.

Karena Apple meminta website dan email yang sesuai domain perusahaan, rapikan keduanya lebih dulu. Website perusahaan yang jelas juga dibutuhkan untuk tautan dukungan dan kebijakan privasi aplikasi.

## Menyiapkan nomor D-U-N-S

D-U-N-S adalah nomor identitas bisnis dari Dun & Bradstreet (D&B). Menurut [halaman D-U-N-S di situs Apple Developer](https://developer.apple.com/support/D-U-N-S/), nomor ini dipakai untuk memeriksa identitas dan status badan hukum organisasi saat verifikasi pendaftaran. Poin pentingnya:

- Cari dulu apakah perusahaan Anda sudah punya nomor lewat alat pencarian D-U-N-S yang disediakan Apple. Siapkan nama badan hukum, alamat kantor pusat, alamat surat, dan kontak kerja.
- Bila belum terdaftar, Anda bisa mengajukan data ke D&B untuk nomor D-U-N-S gratis.
- Apple meminta Anda menunggu hingga 5 hari kerja untuk menerima nomor dari D&B, lalu hingga 2 hari kerja sampai data diterima Apple.
- Perwakilan D&B bisa menghubungi Anda untuk meminta informasi tambahan, jadi siapkan dokumen pendaftaran usaha.
- Nama badan hukum harus persis sama. Bila muncul pesan bahwa organisasi tidak terdaftar sebagai badan hukum, bisa jadi D&B mencatat status yang berbeda dan perlu diperbaiki dengan dokumen lengkap.

## Membuat aplikasi di App Store Connect

App Store Connect adalah tempat mengelola aplikasi, build, pengujian, dan pengiriman ke review. Menurut panduan alur kerja App Store Connect dari Apple, urutannya:

1. **Terima perjanjian dan isi data pajak serta bank.** Ini diperlukan bila Anda menjual aplikasi atau pembelian dalam aplikasi.
2. **Tambahkan pengguna dan atur peran.** Beri akses ke tim internal atau vendor sesuai perannya, tanpa menyerahkan akun pemilik.
3. **Buat catatan aplikasi dan unggah build.** Catatan aplikasi berisi nama, kata kunci, dan deskripsi, dan harus dibuat sebelum build diunggah.
4. **Uji dan kirim aplikasi.** Bagikan build lewat TestFlight, lalu pilih build yang siap dan kirim ke App Review.
5. **Pantau status, penggunaan, dan penjualan.** Setelah rilis, gunakan laporan analitik dan tanggapi ulasan pengguna.

Siapkan juga materi pendukung: ikon, tangkapan layar yang akurat, deskripsi, tautan dukungan, dan tautan kebijakan privasi. Kalau aplikasi Anda mengumpulkan data pribadi pelanggan, baca juga pembahasan [UU PDP untuk website perusahaan](/uu-pdp-untuk-website-perusahaan/) sebagai gambaran kewajiban umum.

## Menguji dengan TestFlight

TestFlight dipakai untuk membagikan versi uji sebelum rilis. Menurut ringkasan TestFlight di bantuan App Store Connect:

| Jenis penguji | Siapa | Batas menurut Apple |
|---|---|---|
| Internal | Pengguna App Store Connect di tim Anda | Hingga 100 orang |
| Eksternal | Siapa saja yang diundang lewat email atau tautan publik | Hingga 10.000 orang |

Build bisa diuji hingga 90 hari, setelah itu tidak tersedia lagi bagi penguji. Untuk penguji eksternal, build pertama yang ditambahkan ke grup dikirim ke App Review terlebih dahulu, dan pengujian dimulai setelah disetujui.

Manfaatkan tahap ini untuk menguji alur yang paling penting bagi bisnis: login, formulir, pembayaran bila ada, dan notifikasi. Libatkan pengguna nyata, misalnya beberapa orang tim sales atau pelanggan yang dekat.

## Mengirim ke App Review dan alasan penolakan umum

Menurut [halaman App Review Apple](https://developer.apple.com/distribute/app-review/), App Review biasanya meninjau setidaknya 50% pengajuan dalam waktu kurang dari 24 jam dan 90% dalam waktu kurang dari 48 jam. Pengajuan yang tidak lengkap bisa memperlambat review atau tidak lolos.

Apple juga menyebut lebih dari 40% masalah yang belum terselesaikan berkaitan dengan pedoman 2.1 tentang kelengkapan aplikasi. Masalah umum yang disebut Apple:

- **Aplikasi crash atau penuh bug.** Uji di perangkat dengan perangkat lunak terbaru.
- **Tautan rusak.** Semua tautan harus berfungsi, termasuk tautan dukungan dan kebijakan privasi yang wajib ada.
- **Konten placeholder.** Bagian yang belum selesai tidak akan disetujui.
- **Informasi tidak lengkap.** Bila ada fitur yang memerlukan login, sediakan akun demo yang valid di bagian App Review Information.
- **Masalah kebijakan privasi.** Kebijakan harus menjelaskan data apa yang dikumpulkan, cara mengumpulkannya, penggunaannya, serta kebijakan penyimpanan dan penghapusannya.
- **Permintaan akses data tanpa penjelasan.** Aplikasi yang mengakses data pengguna wajib menyertakan teks tujuan.
- **Tangkapan layar tidak akurat.**
- **Diajukan oleh entitas yang salah.** Aplikasi di bidang yang diatur, seperti perbankan, kesehatan, dan penerbangan, harus diajukan oleh badan hukum penyedia layanannya.

Dari App Review Guidelines, ada dua aturan yang sering mengejutkan perusahaan. Pertama, aplikasi harus punya fitur, konten, dan antarmuka yang lebih dari sekadar website yang dibungkus ulang. Kedua, bila aplikasi mendukung pembuatan akun, aplikasi juga harus menyediakan penghapusan akun di dalam aplikasi.

Poin pertama penting kalau aplikasi Anda sebenarnya hanya menampilkan website. Untuk kebutuhan seperti itu, [PWA](/apa-itu-pwa/) bisa jadi alternatif yang lebih sederhana.

Bila aplikasi ditolak, baca alasan yang diberikan, perbaiki, lalu kirim ulang. Apple menyediakan jalur banding ke App Review Board bila Anda merasa aplikasi disalahpahami, dengan satu banding per pengajuan.

## Daftar periksa sebelum publish

- Akun Apple Developer terdaftar atas nama badan hukum perusahaan.
- Akun pemilik memakai email kantor yang dikelola perusahaan, dengan autentikasi dua faktor.
- Vendor diberi akses lewat peran pengguna, bukan memegang akun pemilik.
- Kebijakan privasi dan halaman dukungan sudah tayang di website perusahaan.
- Akun demo untuk reviewer sudah dibuat dan diuji.
- Tidak ada konten placeholder atau tautan rusak.
- Penghapusan akun tersedia di dalam aplikasi bila ada fitur pendaftaran.

## Pertanyaan yang sering muncul

**Apakah perusahaan wajib punya D-U-N-S untuk publish ke App Store?** Untuk pendaftaran sebagai organisasi, Apple mensyaratkan nomor D-U-N-S yang terdaftar atas badan hukum, kecuali instansi pemerintah. Pendaftaran perorangan tidak memerlukannya.

**Berapa lama review aplikasi di App Store?** Menurut halaman App Review Apple, setidaknya 50% pengajuan ditinjau dalam kurang dari 24 jam dan 90% dalam kurang dari 48 jam. Pengajuan yang tidak lengkap bisa lebih lama.

**Apakah prosesnya sama dengan Play Store?** Tidak sama. Persyaratan akun, pengujian, dan review berbeda. Untuk Android, lihat panduan [cara upload aplikasi ke Play Store](/cara-upload-aplikasi-ke-play-store/).

## Langkah berikutnya

Mulai dari yang paling lama: cek apakah perusahaan Anda sudah punya nomor D-U-N-S dengan nama badan hukum yang persis sama dengan dokumen perusahaan. Sambil menunggu, rapikan website, email kantor, dan kebijakan privasi.

Kalau Anda sedang merencanakan aplikasi untuk tim atau pelanggan, lihat [layanan aplikasi BikininAja](https://bikininaja.com/layanan/aplikasi-play-store) atau [hubungi kami](https://bikininaja.com/kontak) untuk mendiskusikan kebutuhannya.
