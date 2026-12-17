---
judul: Rekap Pesanan Google Form Otomatis ke Google Sheets
ringkas: Rekap pesanan Google Form bisa masuk otomatis ke Google Sheets, lengkap dengan notifikasi email. Ini cara menyusun formulir, sheet, dan alur kerjanya.
slug: rekap-pesanan-google-form
tanggal: 2026-12-15 17:00
kategori: Otomatisasi
tag: google form, google sheets, otomatisasi, pencatatan pesanan, umkm
kata_kunci: rekap pesanan google form
penulis: BikininAja
status: terbit
---

Rekap pesanan Google Form bisa berjalan otomatis: pelanggan mengisi formulir pesanan, jawabannya langsung masuk ke satu Google Sheets, dan Anda mendapat email setiap ada pesanan baru. Semua fitur itu sudah tersedia di Google Forms dan Google Sheets tanpa aplikasi tambahan. Cocok untuk usaha yang pesanannya masih dicatat manual dari chat, misalnya katering, kue pesanan, sablon, atau jasa servis.

Kalau sebagian besar pesanan Anda masuk lewat WhatsApp, cara ini bisa dipasangkan dengan [pesan otomatis WhatsApp Business](/pesan-otomatis-whatsapp-business/): balasan otomatis mengirim tautan formulir, pelanggan mengisi sendiri, dan datanya rapi di sheet.

## Kenapa rekap pesanan dari chat sering berantakan

Pesanan yang datang lewat chat biasanya tersebar: ada yang menulis alamat di pesan pertama, ada yang menyebut jumlah di pesan ketiga, ada yang mengganti pilihan rasa keesokan harinya. Saat pesanan menumpuk, admin harus menyalin ulang semua itu ke buku atau spreadsheet. Di situlah salah ketik, pesanan terlewat, dan tanggal kirim tertukar sering terjadi.

Formulir memaksa setiap pesanan datang dalam format yang sama. Kolom yang wajib diisi tidak bisa terlewat, dan admin tidak perlu menyalin ulang.

## Langkah membuat rekap pesanan Google Form

### 1. Susun pertanyaan formulir

Buat formulir baru di Google Forms. Untuk pesanan, isi minimal seperti ini:

| Pertanyaan | Jenis jawaban | Catatan |
|---|---|---|
| Nama pemesan | Jawaban singkat | Wajib |
| Nomor WhatsApp | Jawaban singkat | Wajib, untuk konfirmasi |
| Produk | Pilihan ganda atau kotak centang | Sesuaikan dengan katalog |
| Jumlah | Jawaban singkat | Wajib |
| Tanggal kirim atau ambil | Tanggal | Wajib |
| Alamat pengiriman | Paragraf | Kosongkan jika ambil sendiri |
| Catatan | Paragraf | Opsional, misalnya tulisan di kue |

Gunakan pilihan ganda atau dropdown untuk produk, bukan isian bebas. Dengan begitu, nama produk di sheet selalu sama dan mudah dihitung.

Jangan minta data yang tidak perlu. Formulir pesanan cukup berisi data untuk memproses dan mengirim pesanan.

### 2. Sambungkan jawaban ke Google Sheets

Menurut [Pusat Bantuan Google Docs Editors](https://support.google.com/docs/answer/2917686?hl=en), caranya:

1. Buka formulir, klik **Responses** (Jawaban), lalu **Summary** (Ringkasan).
2. Klik ikon **More** (titik tiga) di kanan atas, lalu pilih **Select destination for responses** (Pilih tujuan jawaban).
3. Pilih **Create a new spreadsheet** untuk sheet baru, atau **Select existing spreadsheet** untuk sheet yang sudah ada.
4. Klik **Create** atau **Select**.

Sejak itu, setiap jawaban baru masuk sebagai baris baru di sheet, dengan kolom stempel waktu di depan. Google mencatat bahwa formulir dan sheet adalah dua file terpisah di Drive. Kolaborator formulir otomatis mendapat akses ke sheet baru, tetapi perubahan izin berikutnya tidak tersinkron. Kalau Anda menambah atau mencabut akses seseorang, ubah di kedua file.

### 3. Nyalakan notifikasi email untuk pesanan baru

Di tab **Responses**, klik **More**, lalu pilih **Get email notifications for new responses** (Dapatkan notifikasi email untuk jawaban baru). Panduan [melihat dan mengelola jawaban formulir](https://support.google.com/docs/answer/139706?rd=1) menjelaskan pengaturan ini. Kalau butuh email lanjutan yang lebih lengkap, Google menyebut ada add-on notifikasi formulir terpisah.

### 4. Tambahkan kolom kerja di sheet

Sheet jawaban sebaiknya tidak diubah strukturnya. Tambahkan kolom kerja di sebelah kanan kolom jawaban, misalnya:

- **Status:** Baru, Diproses, Dikirim, Selesai. Pakai dropdown supaya isiannya seragam.
- **Sudah bayar:** Ya atau Belum.
- **Admin:** siapa yang menangani pesanan.

Lalu pakai filter untuk melihat hanya pesanan berstatus Baru, atau urutkan berdasarkan tanggal kirim. Untuk ringkasan harian, buat tab terpisah yang mengambil data dari tab jawaban, jadi tab aslinya tetap bersih.

## Alur kerja harian yang sederhana

Setelah semuanya tersambung, alurnya bisa seperti ini:

1. Pelanggan bertanya lewat chat atau Instagram.
2. Admin, atau balasan otomatis, mengirim tautan formulir.
3. Pelanggan mengisi formulir. Pesanan masuk ke sheet dan email notifikasi terkirim.
4. Admin membuka sheet, mengecek pesanan berstatus Baru, lalu mengonfirmasi lewat WhatsApp.
5. Status diperbarui sampai Selesai.

Kalau Anda memakai formulir untuk pre-order dengan kuota, Google Forms bisa berhenti menerima jawaban secara manual, pada tanggal tertentu, atau setelah mencapai batas jumlah jawaban. Google mencatat bahwa jawaban yang masuk bersamaan masih mungkin diterima melewati batas itu, jadi sisakan sedikit ruang pada kuota.

## Hal yang perlu diperhatikan

- **Jawaban yang dihapus di formulir tidak bisa dikembalikan.** Kalau perlu merapikan, rapikan di sheet atau unduh salinan CSV dulu.
- **Memutus sambungan tidak menghapus data.** Kalau Anda memilih **Unlink form**, jawaban baru berhenti masuk ke sheet, tapi data lama tetap aman.
- **Ada batas kapasitas.** Google mengumumkan batas baru mulai September 2026, yaitu total penyimpanan 1 GB dan 500 ribu jawaban per formulir. Untuk usaha kecil, batas ini jarang tersentuh, tapi formulir yang dipakai bertahun-tahun sebaiknya diarsipkan berkala.
- **Jaga data pelanggan.** Nomor dan alamat pelanggan ada di sheet. Bagikan hanya ke orang yang memang memproses pesanan.

## Kapan perlu lebih dari Google Form

Google Form dan Sheets cukup untuk banyak usaha. Anda mungkin butuh sistem yang lebih lengkap kalau:

- Pesanan perlu stok yang berkurang otomatis.
- Pelanggan ingin melacak status pesanannya sendiri.
- Anda butuh pesan WhatsApp otomatis setiap status berubah.
- Beberapa cabang atau admin mencatat pesanan di tempat yang sama.

Untuk kebutuhan seperti itu, formulir bisa dikembangkan menjadi aplikasi pencatatan pesanan sederhana yang tetap memakai Google Sheets sebagai datanya, atau aplikasi web yang lebih lengkap.

## Pertanyaan yang sering muncul

**Apakah jawaban Google Form yang dihapus bisa dikembalikan?** Tidak. Kalau perlu merapikan, rapikan di sheet atau unduh salinan CSV dulu.

**Apa yang terjadi kalau sambungan formulir diputus?** Jawaban baru berhenti masuk ke sheet, tetapi data lama tetap aman.

**Kapan perlu sistem lebih lengkap dari Google Form?** Saat pesanan, tim, atau kebutuhan pelacakan makin banyak. Pakai dulu dua minggu dan catat kolom apa yang masih kurang.

## Langkah berikutnya

Mulai dengan satu formulir pesanan dan satu sheet hari ini. Pakai selama dua minggu, lalu catat kolom apa yang masih kurang. Perbaikan kecil berdasarkan pesanan nyata lebih berguna daripada formulir panjang yang dirancang sekali jadi.

Kalau Anda ingin alur pesanan dibikinkan, mulai dari formulir, sheet, sampai pengingat dan aplikasi sederhana, ceritakan kebutuhan Anda lewat [BikininAja](https://bikininaja.com/). Pertanyaan soal proses dan pengerjaan ada di [halaman FAQ BikininAja](https://bikininaja.com/faq). Kalau pesanan datang dari iklan, pastikan juga halaman tujuannya siap, seperti yang dibahas di [landing page untuk iklan](/landing-page-untuk-iklan/).
