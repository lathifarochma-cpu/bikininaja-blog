---
judul: Halaman Karier di Website Perusahaan: Isi dan Cara Kerjanya
ringkas: Halaman karier membantu lowongan Anda ditemukan di Google dan menyaring pelamar. Ini isi wajibnya, data terstruktur JobPosting, dan urusan data pelamar.
slug: halaman-karier-website-perusahaan
tanggal: 2026-12-30 08:00
kategori: Website
tag: website perusahaan, lowongan kerja, data terstruktur, google search, rekrutmen
kata_kunci: halaman karier
penulis: BikininAja
status: terbit
---

Halaman karier adalah bagian website perusahaan yang memuat lowongan yang sedang dibuka, informasi tentang bekerja di perusahaan Anda, dan cara melamar. Kalau setiap lowongan punya halaman sendiri yang ditandai dengan data terstruktur JobPosting, lowongan itu bisa memenuhi syarat untuk tampil di pengalaman pencarian lowongan Google. Hasilnya, kandidat bisa menemukan lowongan langsung dari pencarian, bukan hanya dari portal lowongan pihak ketiga.

Artikel ini untuk pemilik dan manajer perusahaan, pabrik, distributor, atau kontraktor yang rutin merekrut dan ingin website-nya ikut bekerja, bukan sekadar menampilkan profil.

## Mengapa perusahaan B2B perlu halaman lowongan sendiri

Banyak perusahaan hanya memasang lowongan di portal atau media sosial. Itu tetap berguna, tetapi ada beberapa alasan untuk punya halaman lowongan di website sendiri:

- **Kandidat memeriksa website Anda.** Sebelum melamar, kandidat yang serius biasanya membuka website perusahaan untuk menilai apakah perusahaan itu nyata dan sehat.
- **Informasi lengkap di satu tempat.** Anda tidak dibatasi format portal. Anda bisa menjelaskan lokasi kerja, jenis proyek, dan proses seleksi dengan rinci.
- **Data pelamar ada di sistem Anda.** Anda yang menentukan formulir, siapa yang bisa melihat data, dan berapa lama data disimpan.
- **Tambahan sinyal kepercayaan.** Halaman lowongan yang aktif melengkapi isi [website company profile perusahaan](/website-company-profile-perusahaan/), karena menunjukkan perusahaan sedang tumbuh.

## Isi halaman karier yang sebaiknya ada

Pisahkan dua jenis halaman: satu halaman induk berisi daftar lowongan, dan satu halaman terpisah untuk setiap lowongan.

### Halaman induk

- Ringkasan tentang bekerja di perusahaan Anda: bidang usaha, lokasi kantor dan pabrik, budaya kerja.
- Daftar lowongan yang masih dibuka, dengan tautan ke halaman tiap lowongan.
- Gambaran proses rekrutmen, misalnya seleksi berkas, wawancara, tes teknis, dan pemeriksaan kesehatan bila relevan.
- Kontak untuk pertanyaan seputar rekrutmen, terpisah dari kontak penjualan.

### Halaman tiap lowongan

- Nama jabatan yang jelas, misalnya "Teknisi Maintenance Mesin Injeksi", bukan "Dicari Segera!!".
- Uraian tugas dan tanggung jawab.
- Kualifikasi wajib dan kualifikasi tambahan.
- Lokasi kerja, termasuk apakah kerja dari lokasi, hibrida, atau sepenuhnya jarak jauh.
- Jenis hubungan kerja, misalnya karyawan tetap, kontrak, atau magang.
- Tanggal lowongan dibuka dan batas akhir lamaran.
- Cara melamar yang jelas, dengan formulir atau tombol yang benar-benar berfungsi.

## Data terstruktur JobPosting untuk halaman karier

Data terstruktur adalah kode tambahan di halaman yang membantu Google memahami isi halaman. Menurut [dokumentasi Google Search Central tentang data terstruktur JobPosting](https://developers.google.com/search/docs/data-types/job-posting), pengalaman pencarian lowongan Google tersedia di sejumlah negara, dan Indonesia termasuk dalam daftar negara di wilayah Asia saat artikel ini ditulis. Google juga menyatakan tidak menjamin fitur yang memakai data terstruktur akan muncul di hasil penelusuran.

### Properti wajib menurut Google

| Properti | Isi |
|---|---|
| title | Nama jabatan saja, bukan judul iklan lowongan |
| description | Uraian lengkap lowongan dalam HTML, tidak boleh sama dengan title |
| datePosted | Tanggal pertama kali lowongan dipasang, format ISO 8601 |
| hiringOrganization | Nama perusahaan yang merekrut |
| jobLocation | Lokasi fisik tempat kerja |

Untuk pekerjaan yang sepenuhnya jarak jauh, Google meminta jobLocationType bernilai TELECOMMUTE, dan uraian lowongan harus menyebut bahwa pekerjaan itu 100% jarak jauh. Kalau ada batasan negara atau wilayah tempat pekerja boleh tinggal, gunakan applicantLocationRequirements.

### Properti yang disarankan

- **validThrough**, tanggal lowongan berakhir. Menurut Google, properti ini wajib untuk lowongan yang punya tanggal kedaluwarsa.
- **baseSalary**, gaji pokok yang diberikan pemberi kerja, bukan perkiraan. Kalau perusahaan memutuskan tidak mencantumkan gaji, jangan isi angka karangan.
- **employmentType**, misalnya FULL_TIME, PART_TIME, CONTRACTOR, atau INTERN.
- **directApply**, penanda apakah pelamar bisa langsung melamar dari halaman itu.

### Aturan konten yang sering dilanggar

Dokumentasi yang sama memuat beberapa pedoman penting:

- Markup JobPosting hanya untuk halaman yang berisi satu lowongan. Jangan pasang di halaman daftar lowongan.
- Lowongan yang meminta pelamar membayar tidak diizinkan.
- Harus ada cara untuk melamar.
- Detail lowongan harus terlihat tanpa perlu masuk akun.
- Lowongan yang sudah kedaluwarsa tidak boleh tetap ditandai sebagai lowongan aktif.

## Menghapus lowongan yang sudah ditutup

Ini bagian yang paling sering terlupa. Menurut Google, ada tiga cara membuat halaman lowongan yang sudah ditutup tidak lagi memenuhi syarat:

1. Ubah validThrough ke tanggal yang sudah lewat.
2. Hapus halaman sehingga server mengembalikan kode status 404 atau 410.
3. Hapus markup JobPosting dari halaman.

Google juga menyarankan memberi tahu perubahan lewat Indexing API, bukan hanya lewat peta situs. Menurut [panduan penggunaan Indexing API dari Google](https://developers.google.com/search/apis/indexing-api/v3/using-api), API ini hanya untuk halaman berisi JobPosting atau BroadcastEvent di dalam VideoObject. Notifikasi URL_DELETED dipakai untuk meminta penghapusan, dan halamannya harus sudah mengembalikan 404 atau 410, atau memakai tag noindex. Google menyebut akan mencoba merayapi ulang, tanpa menjanjikan waktunya.

Dokumentasi JobPosting juga memperingatkan bahwa lowongan kedaluwarsa yang dibiarkan aktif bisa berujung pada tindakan manual dari Google. Buat kebiasaan sederhana: setiap kali lowongan ditutup di tim HR, halaman lowongan di website ikut diperbarui hari itu juga.

## Data pelamar dan UU PDP

Formulir lamaran mengumpulkan data pribadi: nama, kontak, riwayat pendidikan, riwayat kerja, kadang foto dan dokumen identitas. Di Indonesia, pengelolaan data seperti ini terkait dengan Undang-Undang Pelindungan Data Pribadi. Pembahasan umumnya ada di artikel kami tentang [UU PDP untuk website perusahaan](/uu-pdp-untuk-website-perusahaan/).

Beberapa praktik dasar untuk formulir lamaran:

- **Minta yang perlu saja.** Kalau nomor identitas belum dibutuhkan di tahap awal, jangan diminta di formulir.
- **Jelaskan tujuan dan masa simpan.** Tulis singkat untuk apa data dipakai dan berapa lama disimpan, lalu tautkan ke kebijakan privasi.
- **Batasi akses.** Berkas pelamar sebaiknya hanya bisa dibuka tim rekrutmen, bukan dikirim ke grup chat umum.
- **Jangan kirim lewat email terbuka ke banyak orang.** Simpan di sistem atau folder dengan akses terbatas.

Untuk keputusan yang menyangkut kewajiban hukum, misalnya dasar pemrosesan atau pemindahan data ke luar negeri, konsultasikan dengan konsultan hukum.

## Kesalahan yang sering terjadi

- **Semua lowongan di satu halaman panjang.** Tidak bisa ditandai JobPosting per lowongan dan sulit dibagikan.
- **Lowongan lama tidak dihapus.** Kandidat melamar posisi yang sudah terisi, dan ini melanggar pedoman Google.
- **Formulir rusak di ponsel.** Banyak kandidat membuka lowongan dari ponsel. Uji formulir sebelum lowongan dipublikasikan.
- **Gaji dikarang di markup.** baseSalary harus angka dari pemberi kerja. Kalau belum diputuskan, kosongkan.

## Pertanyaan yang sering muncul

**Apakah lowongan saya pasti muncul di pencarian lowongan Google?** Tidak. Google menyatakan tidak menjamin fitur yang memakai data terstruktur akan tampil, walaupun markup sudah benar.

**Bolehkah memasang markup JobPosting di halaman daftar lowongan?** Tidak. Menurut pedoman Google, markup ini hanya untuk halaman yang berisi satu lowongan.

**Apa yang harus dilakukan saat posisi sudah terisi?** Ubah validThrough ke tanggal yang sudah lewat, hapus markup, atau hapus halaman dengan status 404 atau 410, lalu beri tahu Google lewat Indexing API bila tersedia.

## Langkah berikutnya

Ambil satu lowongan yang sedang Anda buka, lalu cek: apakah sudah punya halaman sendiri, apakah ada tanggal batas lamaran, dan apakah formulirnya hanya meminta data yang perlu. Mulai dari satu lowongan itu sebagai contoh untuk lowongan berikutnya.

Kalau Anda ingin dibantu menyusun halaman karier dan formulir lamaran di website perusahaan, lihat [layanan website BikininAja](https://bikininaja.com/layanan/website-landing-page) atau [hubungi kami](https://bikininaja.com/kontak).
