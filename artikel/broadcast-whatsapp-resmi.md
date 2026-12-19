---
judul: Broadcast WhatsApp Resmi: Templat, Opt-in, dan Biaya
ringkas: Broadcast WhatsApp resmi memakai templat pemasaran WhatsApp Business Platform. Pahami syarat opt-in, biaya, batas pesan, dan risiko alat tidak resmi.
slug: broadcast-whatsapp-resmi
tanggal: 2026-12-30 12:00
kategori: Otomatisasi
tag: whatsapp business platform, templat pemasaran, opt-in, pesan massal, lead router
kata_kunci: broadcast whatsapp resmi
penulis: BikininAja
status: terbit
---

Broadcast WhatsApp resmi adalah pengiriman pesan ke banyak pelanggan sekaligus lewat WhatsApp Business Platform, memakai templat pesan yang disetujui, kepada orang yang sudah menyatakan setuju (opt-in) menerima pesan dari bisnis Anda. Biayanya dihitung per pesan yang terkirim, dengan tarif menurut kategori pesan dan negara penerima. Jumlah penerima juga dibatasi oleh batas pengiriman dan kualitas pesan Anda, jadi broadcast resmi bukan soal mengirim sebanyak-banyaknya.

Artikel ini untuk perusahaan yang ingin mengirim kabar produk, undangan acara, atau pembaruan harga ke daftar pelanggan dan calon pembeli B2B tanpa mempertaruhkan nomor bisnisnya.

## Beda broadcast resmi dengan alat kirim massal tidak resmi

Masih banyak yang memakai aplikasi pihak ketiga yang mengendalikan WhatsApp di ponsel atau WhatsApp Web untuk kirim massal. Cara ini menggoda karena terlihat gratis, tetapi risikonya besar.

Menurut [Pusat Bantuan WhatsApp tentang aplikasi tidak resmi](https://faq.whatsapp.com/1217634902127718), aplikasi WhatsApp tidak resmi dikembangkan pihak ketiga dan melanggar Ketentuan Layanan WhatsApp. Aplikasi seperti ini bisa membawa malware, dan akun pengguna bisa diblokir sementara atau permanen. Pusat Bantuan WhatsApp juga menyebut pengambilan data otomatis (scraping) sebagai alasan pemblokiran sementara.

| Aspek | Broadcast lewat WhatsApp Business Platform | Alat kirim massal tidak resmi |
|---|---|---|
| Status | Jalur resmi dari Meta | Melanggar Ketentuan Layanan WhatsApp |
| Isi pesan | Templat yang ditinjau | Bebas, tanpa peninjauan |
| Biaya | Per pesan terkirim, sesuai tarif Meta | Terlihat gratis, risiko kehilangan nomor |
| Risiko nomor | Diatur lewat batas dan kualitas | Bisa diblokir sementara atau permanen |

Untuk perusahaan yang nomor WhatsApp-nya tercetak di brosur, katalog, dan kendaraan operasional, kehilangan nomor jauh lebih mahal daripada biaya pesan.

## Syarat utama broadcast WhatsApp resmi

### 1. Templat pemasaran

Di luar jendela layanan pelanggan 24 jam, bisnis hanya boleh mengirim pesan templat. Untuk promosi, kategori yang dipakai adalah templat pemasaran (marketing). Dokumentasi Meta menyebut templat pemasaran umumnya dipakai untuk mendorong interaksi, kesadaran merek, dan penjualan. Ada juga templat khusus seperti kupon, carousel, dan penawaran waktu terbatas.

Penjelasan dasar tentang jendela 24 jam dan jenis templat ada di artikel [WhatsApp Business API untuk perusahaan](/whatsapp-business-api-untuk-perusahaan/).

### 2. Persetujuan penerima (opt-in)

Menurut [dokumentasi Meta tentang opt-in WhatsApp](https://developers.facebook.com/documentation/business-messaging/whatsapp/getting-opt-in), sebelum mengirim pesan, bisnis perlu nomor ponsel dan izin dari orang tersebut. Syarat utamanya:

- Jelaskan dengan tegas bahwa orang itu setuju menerima komunikasi dari bisnis Anda.
- Sebutkan dengan jelas nama bisnis yang akan mengirim pesan.
- Patuhi hukum yang berlaku.

Opt-in boleh dikumpulkan lewat berbagai cara, misalnya SMS, website, telepon dengan IVR, atau langsung di atas kertas. Meta juga menyarankan opt-in yang mencakup kategori pesan yang akan dikirim, opt-in terpisah per kategori untuk mengurangi risiko diblokir pengguna, petunjuk berhenti berlangganan yang jelas, dan pemantauan rating kualitas.

Untuk perusahaan B2B, tempat yang wajar untuk opt-in adalah formulir permintaan penawaran, formulir pendaftaran acara, atau saat serah terima proyek. Untuk urusan perlindungan data, lihat juga [UU PDP untuk website perusahaan](/uu-pdp-untuk-website-perusahaan/).

## Cara biaya broadcast dihitung

Menurut [halaman harga WhatsApp Business Platform dari Meta](https://developers.facebook.com/documentation/business-messaging/whatsapp/pricing), per Desember 2026:

- Meta menagih per pesan, berlaku sejak 1 Juli 2025, menggantikan model per percakapan.
- Bisnis hanya membayar pesan yang terkirim (delivered). Pesan dari pengguna ke bisnis tidak dikenai biaya.
- Ada lima kategori: marketing, utility, authentication, service, dan Meta Business Agent. Kategori Meta Business Agent diperkenalkan 1 Juli 2026.
- Pesan marketing ditagih per pesan terkirim, dengan tarif berbeda menurut negara penerima.
- Di Marketing Messages API, mulai 2026 bisnis bisa menetapkan harga maksimum per pesan.
- Tabel tarif tersedia di halaman tersebut dalam bentuk CSV dan PDF per mata uang.

Artikel ini sengaja tidak mencantumkan angka tarif, karena tarif berubah beberapa kali dalam setahun. Ambil angka terbaru langsung dari tabel tarif Meta saat menyusun anggaran.

### Cara memperkirakan anggaran

Rumusnya sederhana: jumlah penerima yang diperkirakan menerima pesan dikali tarif pesan marketing untuk negara penerima. Contoh ilustrasi: kalau daftar Anda berisi 1.000 kontak yang sudah opt-in dan semuanya nomor Indonesia, anggaran kasarnya adalah 1.000 dikali tarif marketing Indonesia di tabel Meta. Angka 1.000 itu hanya contoh, dan jumlah yang benar-benar terkirim bisa lebih kecil karena batas per pengguna dan preferensi penerima.

## Batas pengiriman dan kualitas pesan

### Batas jumlah penerima

Dokumentasi Meta tentang messaging limits menjelaskan bahwa batas pengiriman menghitung jumlah nomor pengguna unik yang bisa Anda kirimi pesan di luar jendela layanan dalam 24 jam bergulir. Batas ini dihitung di tingkat business portfolio dan dipakai bersama oleh semua nomor di portfolio itu. Tingkatnya dimulai dari 250, lalu 2.000, 10.000, 100.000, sampai tanpa batas. Salah satu jalur naik ke 2.000 adalah verifikasi bisnis.

### Batas per pengguna dan preferensi penerima

Menurut dokumentasi templat pemasaran Meta, WhatsApp bisa membatasi jumlah templat pemasaran yang diterima seseorang dari bisnis mana pun dalam periode tertentu, antara lain berdasarkan tingkat baca pesan pemasaran orang tersebut. Pengguna juga bisa menghentikan pesan pemasaran dari bisnis Anda. Kalau Anda tetap mengirim ke orang yang sudah berhenti, API menerima permintaan tetapi pesan tidak dikirimkan.

### Rating kualitas templat

Meta memberi rating kualitas pada templat: hijau (tinggi), kuning (sedang), merah (rendah), atau belum diketahui untuk templat baru. Sinyal yang disebut Meta adalah umpan balik negatif dari pengguna dan tingkat baca yang rendah. Templat dengan kualitas rendah berisiko dijeda atau dinonaktifkan. Dokumentasi opt-in juga menyebut bisnis bisa dikenai pembatasan kecepatan kirim bila kualitasnya rendah dalam waktu lama.

## Alur broadcast yang sehat untuk perusahaan B2B

1. **Kumpulkan opt-in di titik yang jelas**, misalnya formulir penawaran atau pendaftaran acara, dengan nama perusahaan Anda tertulis.
2. **Kelompokkan daftar**, misalnya pelanggan aktif, calon pembeli, dan peserta acara. Jangan kirim pesan yang sama ke semua.
3. **Buat templat yang relevan**, singkat, dan menjelaskan manfaatnya bagi penerima.
4. **Mulai dari kelompok kecil**, pantau rating kualitas templat dan tingkat baca.
5. **Catat balasan ke CRM**, supaya tim sales tahu siapa yang tertarik. Pola integrasinya dibahas di [integrasi lead iklan ke CRM](/integrasi-lead-iklan-ke-crm/).
6. **Hormati permintaan berhenti**, dan hapus mereka dari daftar.

Kalau sebagian kontak datang dari kampanye [iklan klik ke WhatsApp](/iklan-klik-ke-whatsapp/), perhatikan bahwa menurut halaman harga Meta, balasan bisnis atas pesan dari iklan tersebut di Android atau iOS bisa membuka jendela gratis hingga 7 hari.

## Kesalahan yang sering terjadi

- **Mengirim ke daftar kontak yang tidak pernah opt-in.** Penerima lebih mungkin memblokir atau melaporkan, dan kualitas templat turun.
- **Satu templat untuk semua orang.** Pesan yang tidak relevan menurunkan tingkat baca.
- **Mengira semua pesan pasti terkirim.** Batas per pengguna dan preferensi penerima bisa membuat sebagian pesan tidak dikirimkan.
- **Memakai alat tidak resmi untuk menghemat biaya.** Risikonya adalah nomor bisnis diblokir.

## Pertanyaan yang sering muncul

**Apakah broadcast WhatsApp resmi gratis?** Tidak. Menurut halaman harga Meta, pesan marketing ditagih per pesan terkirim dengan tarif menurut negara penerima. Cek tabel tarif terbaru di halaman Meta.

**Berapa banyak orang yang bisa dikirimi sehari?** Tergantung tingkat batas pengiriman business portfolio Anda, yang dimulai dari 250 pengguna unik per 24 jam bergulir dan bisa naik bertahap.

**Apakah boleh memakai aplikasi kirim massal yang mengendalikan WhatsApp di ponsel?** Pusat Bantuan WhatsApp menyebut aplikasi tidak resmi melanggar Ketentuan Layanan dan akun bisa diblokir sementara atau permanen.

## Langkah berikutnya

Periksa dulu daftar kontak Anda: berapa yang benar-benar pernah menyatakan setuju menerima pesan dari perusahaan Anda, dan lewat apa. Daftar opt-in yang bersih adalah dasar sebelum memilih alat atau menyusun templat.

Kalau Anda ingin satu kotak masuk WhatsApp untuk tim yang mencatat setiap balasan, lihat [Lead Router dari BikininAja](https://bikininaja.com/layanan/lead-router) atau [hubungi kami](https://bikininaja.com/kontak).
