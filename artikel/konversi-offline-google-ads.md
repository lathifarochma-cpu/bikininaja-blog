---
judul: Konversi Offline Google Ads: Lacak Lead sampai Closing
ringkas: Konversi offline Google Ads menghubungkan iklan dengan penjualan lewat telepon, rapat, atau kontrak. Ini cara kerja GCLID dan enhanced conversions.
slug: konversi-offline-google-ads
tanggal: 2026-12-17 15:00
kategori: Iklan
tag: google ads, konversi offline, enhanced conversions for leads, crm, b2b
kata_kunci: konversi offline google ads
penulis: BikininAja
status: terbit
---

Konversi offline Google Ads adalah cara memberi tahu Google Ads penjualan mana yang benar-benar terjadi dari iklan, walaupun transaksinya selesai di luar website, misalnya lewat telepon, rapat, kunjungan lokasi, atau penandatanganan kontrak. Caranya, setiap prospek dari iklan disimpan bersama penanda kliknya di CRM, lalu ketika prospek itu menjadi penjualan, datanya dikirim kembali ke Google Ads. Hasilnya, laporan dan strategi tawaran otomatis bisa belajar dari penjualan, bukan hanya dari jumlah formulir.

Artikel ini untuk perusahaan yang siklus penjualannya panjang dan melibatkan tim sales, misalnya kontraktor, pabrik, distributor, dan penyedia jasa B2B.

## Masalahnya: formulir masuk belum tentu penjualan

Kalau konversi di Google Ads hanya dihitung dari pengisian formulir, sistem akan mengejar orang yang paling mudah mengisi formulir. Di B2B, sebagian formulir bisa berasal dari pelajar, pencari kerja, atau pembeli dengan kebutuhan yang terlalu kecil. Di atas kertas jumlah prospek naik, tetapi tim penjualan merasa kualitasnya turun.

Konversi offline menutup celah ini. Google Ads bisa melihat bahwa kata kunci A menghasilkan 20 formulir tanpa kontrak, sedangkan kata kunci B menghasilkan 5 formulir dengan 2 kontrak. Angka itu contoh ilustrasi, bukan data nyata, tetapi pola seperti ini bisa terjadi pada kampanye yang hanya mengukur formulir.

## Cara kerja konversi offline Google Ads dengan GCLID

Menurut [halaman bantuan Google tentang impor konversi offline](https://support.google.com/google-ads/answer/2998031), Google Ads memberikan ID unik bernama Google Click ID (GCLID) untuk setiap klik iklan yang masuk ke website Anda. Alurnya:

1. Pengunjung mengklik iklan, lalu mendarat di website dengan GCLID di URL.
2. Formulir di website menyimpan GCLID bersama data prospek (nama perusahaan, kontak, kebutuhan).
3. Data prospek dan GCLID masuk ke CRM atau spreadsheet tim penjualan.
4. Ketika prospek menjadi penjualan, Anda mengirim GCLID itu kembali ke Google Ads beserta detail konversinya, misalnya nama konversi, waktu, dan nilai.
5. Google Ads mencatat konversi tersebut pada klik dan kata kunci yang sesuai.

Google menyebut contoh penggunaannya antara lain penjualan yang selesai di kantor atau lewat telepon, dan melacak iklan serta kata kunci mana yang menghasilkan panggilan penjualan paling banyak.

## Enhanced conversions for leads: versi yang lebih baru

Google kini merekomendasikan **enhanced conversions for leads**. Menurut [halaman bantuan Google tentang enhanced conversions for leads](https://support.google.com/google-ads/answer/15713840?hl=en), ini adalah versi lanjutan dari impor konversi offline yang memakai data yang diberikan pengguna, misalnya alamat email atau nomor telepon dari formulir.

Cara kerjanya:

1. Tag Google di website menangkap data prospek dari formulir dalam bentuk yang sudah di-hash (diacak satu arah), misalnya email atau nomor telepon.
2. Prospek disimpan di CRM.
3. Ketika prospek menjadi penjualan, Anda mengunggah data hash yang sama bersama konversi offline.
4. Google mencocokkan unggahan itu dengan data formulir dan dengan akun Google yang sedang masuk saat berinteraksi dengan iklan.

Google tetap menyarankan untuk menyertakan GCLID bila tersedia, dan GCLID wajib kalau Anda tidak memakai tag untuk mengumpulkan data pengguna. Halaman impor konversi offline Google juga menyebut bahwa pengiklan yang menggabungkan data pihak pertama dengan GCLID melihat kenaikan median 10% konversi dibandingkan impor konversi offline standar. Itu angka rata-rata dari Google, bukan janji hasil untuk akun Anda.

### Jalur unggah yang berubah

Menurut halaman bantuan Google yang sama, unggahan konversi offline dan enhanced conversions for leads dipindahkan ke Data Manager API, dan sejak 15 Juni 2026 unggahan tersebut diblokir di Google Ads API. Kalau tim IT atau vendor Anda masih memakai integrasi lama, periksa apakah sudah disesuaikan.

## Perbandingan dua pendekatan

| Aspek | Impor dengan GCLID | Enhanced conversions for leads |
|---|---|---|
| Penanda utama | GCLID dari URL klik | Email atau telepon yang di-hash, ditambah GCLID bila ada |
| Yang perlu disiapkan | Formulir menyimpan GCLID | Tag Google mengirim data hash dari formulir |
| Status menurut Google | Cara standar | Versi lanjutan yang direkomendasikan |
| Cocok untuk | Sistem lama yang sudah menyimpan GCLID | Penyiapan baru atau peningkatan sistem |

## Yang perlu disiapkan perusahaan

- **Formulir yang menyimpan penanda klik.** Tambahkan kolom tersembunyi untuk GCLID, dan pastikan data formulir benar-benar masuk ke CRM, bukan hanya ke email.
- **Tahapan penjualan yang jelas di CRM.** Misalnya prospek baru, lolos kualifikasi, penawaran dikirim, kontrak. Pilih tahap mana yang dikirim ke Google Ads sebagai konversi.
- **Nilai konversi.** Kalau nilai kontrak berbeda-beda, kirim nilainya. Kalau nilai bersifat rahasia, gunakan nilai perkiraan yang disepakati internal.
- **Jadwal unggah rutin.** Unggahan otomatis lebih andal daripada unggahan manual yang mudah terlupa.
- **Kebijakan privasi.** Karena data pelanggan dipakai untuk pengukuran, jelaskan hal ini di kebijakan privasi website. Untuk konteks hukum di Indonesia, lihat juga pembahasan kami tentang [UU PDP untuk website perusahaan](/uu-pdp-untuk-website-perusahaan/).

Kalau Anda juga beriklan di Meta, prinsip serupa berlaku lewat Meta Pixel. Dasarnya ada di panduan [cara pasang Meta Pixel](/cara-pasang-meta-pixel/).

## Kesalahan yang sering terjadi

- **GCLID hilang di tengah jalan.** Formulir mengirim email ke tim sales, tetapi GCLID tidak ikut tercatat.
- **Tahap konversi terlalu banyak.** Mengirim setiap perubahan status sebagai konversi bisa membingungkan strategi tawaran. Mulai dari satu atau dua tahap yang paling bermakna.
- **Unggahan berhenti diam-diam.** Integrasi gagal dan tidak ada yang memeriksa. Buat pengecekan rutin bulanan.
- **Data CRM tidak rapi.** Prospek ganda atau status yang tidak diperbarui membuat data yang dikirim ke Google Ads tidak akurat.

## Pertanyaan yang sering muncul

**Apa itu GCLID?** Google Click ID, ID unik yang diberikan Google Ads untuk setiap klik iklan yang masuk ke website Anda. Formulir perlu menyimpannya supaya penjualan bisa dikaitkan ke klik.

**Berapa tahap penjualan yang sebaiknya dikirim sebagai konversi?** Mulai dari satu atau dua tahap yang paling bermakna. Mengirim setiap perubahan status bisa membingungkan strategi tawaran.

**Apa bedanya impor GCLID dengan enhanced conversions for leads?** Impor GCLID memakai ID klik dari URL, sedangkan enhanced conversions for leads memakai data yang diberikan pengguna, seperti email atau telepon yang di-hash. Perbandingannya ada di tabel artikel ini.

## Langkah berikutnya

Cek satu hal hari ini: apakah formulir di website Anda menyimpan GCLID dan mengirimkannya ke tempat tim sales mencatat prospek? Kalau belum, itu langkah pertama sebelum bicara otomatisasi unggahan.

Kalau Anda ingin dibantu menyambungkan iklan dengan data penjualan, lihat [jasa iklan BikininAja](https://bikininaja.com/jasa-iklan) atau baca [pertanyaan yang sering diajukan](https://bikininaja.com/faq).
