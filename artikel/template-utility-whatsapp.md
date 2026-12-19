---
judul: Template Utility WhatsApp: Notifikasi Pesanan Otomatis
ringkas: Template utility WhatsApp dipakai untuk notifikasi pesanan, pengiriman, tagihan, dan servis. Pahami aturan kategori Meta, cara biaya, dan contoh alurnya.
slug: template-utility-whatsapp
tanggal: 2026-12-31 12:00
kategori: Otomatisasi
tag: whatsapp business platform, templat pesan, notifikasi pesanan, otomatisasi, cloud api
kata_kunci: template utility whatsapp
penulis: BikininAja
status: terbit
---

Template utility WhatsApp adalah templat pesan di WhatsApp Business Platform untuk pesan transaksional, misalnya konfirmasi pesanan, jadwal pengiriman, pengingat tagihan, atau status servis. Syarat utamanya: isinya tidak boleh promosi dan harus berkaitan dengan pesanan, akun, layanan, atau transaksi milik penerima. Kalau templat utility diselipi penawaran, Meta bisa mengubah kategorinya menjadi pemasaran, dan cara penagihannya ikut berubah.

Artikel ini untuk perusahaan yang ingin mengirim notifikasi otomatis dari sistem pesanan, gudang, atau servis ke pelanggan lewat WhatsApp, misalnya distributor, pabrik dengan pesanan ulang, atau penyedia jasa perawatan.

## Kapan memakai template utility WhatsApp

Di WhatsApp Business Platform, bisnis boleh membalas bebas selama jendela layanan pelanggan 24 jam masih terbuka. Di luar jendela itu, pesan harus memakai templat yang disetujui. Konsep dasarnya kami bahas di [WhatsApp Business API untuk perusahaan](/whatsapp-business-api-untuk-perusahaan/).

Menurut [dokumentasi Meta tentang templat utility](https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/utility-templates/utility-templates), templat utility biasanya dikirim sebagai respons atas tindakan atau permintaan pengguna. Contoh yang disebut Meta antara lain konfirmasi dan pembaruan pesanan, serta konfirmasi reservasi dengan tombol untuk mengubah atau membatalkan.

Contoh penerapan untuk perusahaan:

| Kebutuhan | Contoh isi templat utility |
|---|---|
| Notifikasi pesanan | Pesanan nomor sekian sudah kami terima dan sedang diproses |
| Jadwal pengiriman | Barang untuk pesanan nomor sekian dijadwalkan dikirim pada tanggal sekian |
| Pengingat pembayaran | Tagihan nomor sekian jatuh tempo pada tanggal sekian |
| Status servis | Unit Anda dengan nomor tiket sekian sudah selesai diperbaiki |

Semua contoh di atas berkaitan dengan transaksi atau layanan milik penerima, dan tidak berisi ajakan membeli.

## Beda templat utility dan templat pemasaran

Menurut [dokumentasi Meta tentang kategorisasi templat](https://developers.facebook.com/documentation/business-messaging/whatsapp/templates/template-categorization), ada tiga kategori templat: marketing untuk tujuan bisnis yang luas, utility untuk tindak lanjut atas tindakan pengguna, dan authentication untuk kode sekali pakai verifikasi identitas.

Agar masuk kategori utility, templat harus tidak bersifat promosi, dan memenuhi salah satu syarat berikut:

- spesifik untuk pengguna atau diminta pengguna, berkaitan dengan pesanan, akun, layanan, atau transaksi pengguna tersebut, atau
- penting atau kritis bagi pengguna, misalnya terkait keselamatan.

Meta memberi contoh yang mudah dipahami. Kalimat konfirmasi pesanan yang menyebut nomor pesanan dan janji kabar pengiriman termasuk utility. Kalimat ucapan terima kasih yang disertai diskon untuk pesanan berikutnya termasuk marketing. Templat dengan isi campuran, atau isi yang tidak jelas seperti hanya berisi satu variabel, juga dianggap marketing.

| Aspek | Templat utility | Templat pemasaran |
|---|---|---|
| Tujuan | Informasi transaksi atau layanan penerima | Promosi, kesadaran merek, penjualan |
| Pemicu | Tindakan atau permintaan pengguna | Keputusan bisnis |
| Boleh berisi penawaran | Tidak | Ya |

## Aturan kategorisasi Meta yang perlu diwaspadai

Dokumentasi kategorisasi Meta menjelaskan beberapa ketentuan penting:

- **Perubahan kategori otomatis.** Meta bisa mengubah templat utility yang sudah disetujui menjadi marketing bila isinya dinilai promosi. Statusnya tetap disetujui dan masih bisa dipakai, tetapi kategorinya menjadi marketing. Sejak 9 April 2025, templat utility yang seharusnya marketing langsung disetujui sebagai marketing.
- **Tanpa pemberitahuan untuk bisnis yang sudah diperingatkan.** Sejak 16 April 2025, bisnis yang pernah diperingatkan atas penyalahgunaan tidak lagi mendapat pemberitahuan sebelum perubahan kategori.
- **Pembatasan.** Penyalahgunaan berujung peringatan, lalu pembatasan pengiriman pesan utility selama 7 hari. Pelanggaran berulang bisa dibatasi 30 hari.
- **Peninjauan ulang.** Permintaan tinjauan dilakukan di WhatsApp Manager melalui Business Support. Meta menyebut ada waktu 60 hari untuk meninjau dan mengajukan banding atas perubahan ini.

Selain itu, dokumentasi templat utility menyebut bahwa kalau templat utility berisi materi pemasaran, templat itu otomatis dikategorikan ulang sebagai marketing.

## Isi dan komponen templat utility

Menurut dokumentasi templat utility Meta, komponen yang tersedia:

- **Header** opsional, satu buah.
- **Body** wajib, satu buah, boleh berisi parameter bernama, maksimal 1.024 karakter.
- **Footer** opsional, maksimal 60 karakter.
- **Tombol** opsional, hingga 10, dengan jenis seperti balasan cepat, URL, nomor telepon, salin kode, dan permintaan panggilan.

Templat dibuat lewat API templat dengan kategori utility. Setelah dibuat, statusnya menunggu persetujuan dan baru bisa dipakai setelah disetujui.

Tips menulis agar tetap masuk utility:

1. Sebut identitas transaksi: nomor pesanan, nomor tagihan, atau nomor tiket servis.
2. Tulis informasi yang dibutuhkan penerima saja: status, tanggal, langkah berikutnya.
3. Hindari kata promosi, diskon, atau ajakan membeli produk lain.
4. Pisahkan pesan promosi ke templat pemasaran tersendiri.

## Aturan biaya saat ini

Menurut [halaman harga WhatsApp Business Platform dari Meta](https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing), per Desember 2026:

- Meta menagih per pesan yang terkirim, berlaku sejak 1 Juli 2025.
- Pesan utility yang dikirim sebagai balasan saat jendela layanan pelanggan terbuka sempat gratis sejak 1 Juli 2025, tetapi sejak 1 Oktober 2026 Meta menagih pesan tersebut.
- Pesan utility tetap gratis di jendela free entry point, yaitu percakapan yang dimulai dari iklan klik ke WhatsApp di Android atau iOS. Jendela ini bisa terbuka hingga 7 hari.
- Ada tingkatan volume: tarif utility yang lebih rendah bisa berlaku sesuai volume bulanan per pasar. Hanya pesan yang ditagih yang dihitung, dan tingkatan diatur ulang setiap bulan.
- Tarif berbeda menurut kode negara nomor penerima dan bisa berubah.

Kami tidak mencantumkan angka tarif di sini karena berubah per pasar dan per periode. Cek tabel tarif di halaman Meta sebelum menyusun anggaran. Kalau Anda juga menjalankan iklan yang mengarah ke WhatsApp, ketentuan jendela gratis di atas berkaitan dengan [iklan klik ke WhatsApp](/iklan-klik-ke-whatsapp/).

## Contoh alur otomatis dari sistem pesanan

Contoh berikut menggambarkan alur umum. Detailnya menyesuaikan sistem dan penyedia yang Anda pakai.

1. Admin penjualan mencatat pesanan baru di sistem pesanan atau lembar kerja.
2. Sistem mengirim templat utility "pesanan diterima" berisi nomor pesanan ke nomor pelanggan yang sudah memberi izin.
3. Saat gudang mengubah status menjadi "siap kirim", sistem mengirim templat jadwal pengiriman.
4. Saat tagihan terbit, sistem menjadwalkan templat pengingat pembayaran beberapa hari sebelum jatuh tempo.
5. Kalau pelanggan membalas, percakapan masuk ke kotak masuk tim dan jendela layanan 24 jam terbuka untuk balasan agen.
6. Status pengiriman pesan dicatat kembali ke sistem, sehingga tim tahu pesan mana yang gagal terkirim.

Untuk perusahaan yang pesanannya masih dicatat di Google Sheets, alur semacam ini bisa dimulai dari lembar kerja yang sudah ada, lalu dikembangkan. Contoh dasar pencatatan otomatis ada di [rekap pesanan Google Form](/rekap-pesanan-google-form/).

## Kesalahan yang sering terjadi

- **Menyelipkan promo di notifikasi pesanan.** Templat bisa dikategorikan ulang menjadi marketing.
- **Templat terlalu umum,** misalnya hanya berisi satu variabel tanpa konteks. Meta menganggapnya marketing.
- **Mengirim tanpa izin penerima.** Pastikan pelanggan sudah setuju menerima pesan dari bisnis Anda.
- **Tidak memantau status templat dan peringatan** di WhatsApp Manager, sehingga perubahan kategori atau pembatasan terlambat diketahui.
- **Menganggap pesan utility selalu gratis.** Aturan biaya berubah, termasuk penagihan pesan utility di jendela layanan sejak 1 Oktober 2026.

## Pertanyaan yang sering muncul

**Apakah pengingat pembayaran boleh memakai template utility WhatsApp?** Boleh, selama berkaitan dengan tagihan milik penerima dan tidak berisi promosi. Itu termasuk informasi transaksi atau akun pengguna.

**Apa yang terjadi kalau templat utility saya diubah menjadi marketing?** Templat tetap disetujui dan bisa dipakai, tetapi kategorinya menjadi marketing. Anda bisa meminta tinjauan lewat Business Support dalam 60 hari.

**Apakah pesan utility gratis?** Tidak selalu. Menurut halaman harga Meta, pesan utility gratis di jendela free entry point, tetapi sejak 1 Oktober 2026 pesan utility di jendela layanan pelanggan ditagih.

## Langkah berikutnya

Daftar semua notifikasi yang saat ini dikirim manual oleh tim, misalnya konfirmasi pesanan dan pengingat tagihan. Tandai mana yang murni informasi transaksi dan mana yang berisi promosi. Daftar itu menjadi dasar templat utility pertama Anda.

Kalau Anda ingin notifikasi seperti ini terhubung dengan kotak masuk tim dan data pesanan, lihat [Lead Router dari BikininAja](https://bikininaja.com/layanan/lead-router) atau [otomatisasi Google Sheets](https://bikininaja.com/layanan/otomatisasi-sheet).
