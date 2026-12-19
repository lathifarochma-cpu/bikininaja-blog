---
judul: Lead Form Google Ads: Syarat, Pertanyaan, dan Alur Data
ringkas: Lead form Google Ads mengumpulkan prospek langsung dari iklan. Pelajari syaratnya, pertanyaan kualifikasi, dan cara data masuk ke CRM lewat webhook.
slug: lead-form-google-ads
tanggal: 2026-12-25 10:00
kategori: Iklan
tag: google ads, aset formulir prospek, webhook, crm, b2b
kata_kunci: lead form google ads
penulis: BikininAja
status: terbit
---

Lead form Google Ads, atau aset formulir prospek, adalah formulir yang bisa diisi calon pembeli langsung di dalam iklan tanpa harus membuka website Anda. Cocok untuk perusahaan yang ingin mengumpulkan permintaan penawaran dari pencarian Google dengan langkah sesingkat mungkin. Agar berguna, ada tiga hal yang perlu diatur sejak awal: syarat akun dan kebijakan privasi, pertanyaan yang menyaring prospek, dan jalur data agar prospek langsung sampai ke tim sales.

Artikel ini untuk perusahaan B2B seperti kontraktor, pabrik, distributor, dan penyedia jasa yang mengandalkan Google Ads untuk mendapat permintaan penawaran.

## Apa itu lead form Google Ads

Menurut [halaman bantuan Google tentang aset formulir prospek](https://support.google.com/google-ads/answer/9423234?hl=en), aset ini membuat orang bisa mengirim informasinya lewat formulir di dalam iklan. Aset formulir prospek bisa dipasang di kampanye Search dan Performance Max. Kampanye Display juga disebut, tetapi dengan persyaratan tambahan.

Saat membuat kampanye baru, Google mengarahkan Anda memilih tujuan Leads dengan sasaran konversi formulir prospek yang di-hosting Google. Halaman bantuan yang sama menyebut kampanye sebaiknya memakai strategi bidding yang berfokus pada konversi dan dioptimalkan ke sasaran konversi formulir prospek Google.

### Kapan cocok, kapan tidak

| Situasi | Lead form di iklan | Formulir di landing page |
|---|---|---|
| Ingin langkah paling singkat bagi calon pembeli | Cocok | Butuh satu klik tambahan |
| Produk perlu penjelasan panjang sebelum orang yakin | Kurang cocok | Lebih cocok |
| Ingin mengontrol tampilan dan isi halaman sepenuhnya | Terbatas | Bebas |
| Website lambat atau belum siap | Membantu sementara | Perlu dibenahi dulu |

Banyak perusahaan memakai keduanya. Kalau Anda butuh landing page yang lebih meyakinkan, lihat panduan [landing page untuk iklan](/landing-page-untuk-iklan/).

## Syarat memakai lead form Google Ads

Menurut halaman bantuan Google dan [halaman persyaratan formulir prospek di kebijakan iklan Google](https://support.google.com/adspolicy/answer/9472930?hl=en), syarat utamanya:

- **Riwayat kepatuhan kebijakan yang baik** pada akun Google Ads.
- **Bidang usaha yang memenuhi syarat.** Vertikal sensitif tidak bisa memakai formulir prospek. Kebijakan Google juga menyebut konten dewasa, alkohol, perjudian, kesehatan, dan politik tidak diizinkan untuk formulir prospek. Jaringan afiliasi dan bisnis penjual prospek juga dibatasi.
- **Tautan kebijakan privasi.** Wajib diisi saat membuat aset, dan ditampilkan di akhir formulir.
- **Syarat tambahan untuk kampanye tertentu.** Untuk Display dan beberapa jenis kampanye Search, Google menyebut ada syarat tambahan, termasuk riwayat belanja iklan dan verifikasi pengiklan. Cek angka terbarunya langsung di halaman Google karena bisa berubah.

Kebijakan privasi bukan formalitas. Halaman itu menjelaskan data apa yang Anda kumpulkan dan untuk apa. Konteks hukumnya di Indonesia dibahas di artikel [UU PDP untuk website perusahaan](/uu-pdp-untuk-website-perusahaan/).

## Menyusun pertanyaan: volume atau kualitas

Setiap pertanyaan tambahan di formulir adalah pertukaran. Formulir yang pendek cenderung lebih mudah diisi, tetapi tim sales bisa menerima banyak prospek yang tidak sesuai. Formulir yang lebih panjang menyaring lebih ketat, tetapi sebagian orang berhenti di tengah jalan.

Menurut halaman bantuan Google tentang cara membuat aset formulir prospek, pilihan yang tersedia antara lain:

- **Pertanyaan kontak dasar.** Minimal satu dari nama, email, atau nomor telepon.
- **Pertanyaan kustom.** Anda bisa menambah pertanyaan sendiri.
- **Pertanyaan kualifikasi.** Pertanyaan pilihan ganda bisa dijadikan pertanyaan kualifikasi, lalu Anda menandai jawaban mana yang menunjukkan prospek kuat. Kiriman dengan jawaban itu ditandai sebagai prospek berkualitas di data Anda. Pertanyaan kualifikasi tidak boleh dibuat opsional.
- **Pertanyaan opsional.** Bisa dipakai untuk menaikkan jumlah kiriman, tetapi pengguna tetap harus memberi email atau nomor telepon.
- **Verifikasi nomor telepon (OTP).** Menambahkan langkah kode SMS untuk menyaring nomor tidak valid atau spam. Menurut halaman tersebut, fitur ini hanya untuk kampanye Search.
- **Pesan setelah kirim dan ajakan bertindak.** Teks yang dilihat orang setelah formulir terkirim.

### Contoh pertanyaan kualifikasi untuk B2B

Contoh ilustrasi untuk kontraktor bangunan industri:

1. Jenis proyek: gudang baru, renovasi, atau perluasan pabrik.
2. Perkiraan luas bangunan: di bawah 500 m², 500 sampai 2.000 m², atau di atas 2.000 m².
3. Rencana mulai: dalam 3 bulan, 3 sampai 6 bulan, atau belum ditentukan.

Tandai jawaban yang sesuai dengan target Anda sebagai jawaban berkualitas. Hindari pertanyaan yang meminta data sensitif. Kalau pertanyaannya rumit, mungkin itu tanda calon pembeli lebih cocok diarahkan ke landing page.

## Mengambil data prospek: unduh, email, atau webhook

Bagian ini sering terlupakan, padahal prospek yang tidak segera dihubungi cepat dingin. Menurut halaman bantuan Google tentang aset formulir prospek:

- **Unduh CSV.** Anda hanya bisa mengunduh prospek dari 30 hari terakhir, dan Google Ads menyimpan prospek selama 60 hari. Google menyarankan sering mengunduh data.
- **Notifikasi email.** Satu email untuk setiap prospek, kalau alamat email diisi di bagian notifikasi.
- **Google Ads API.** Bisa mengekspor hingga 60 hari data prospek ke CRM secara otomatis.
- **Webhook.** Mengirim prospek langsung ke CRM, ditulis sendiri atau lewat penyedia pihak ketiga.
- **Zapier.** Opsi partner untuk meneruskan prospek ke CRM.

### Cara kerja webhook

Menurut [dokumentasi Google tentang implementasi webhook formulir prospek](https://developers.google.com/google-ads/webhook/docs/implementation), Google mengirim permintaan POST berformat JSON setiap ada prospek. Beberapa hal yang perlu diperhatikan tim IT atau vendor Anda:

- **Cocokkan kunci.** Setiap formulir punya kunci (google_key) yang Anda tentukan. Periksa bahwa kunci di setiap prospek sama dengan yang diatur di Google Ads, dan rahasiakan kunci itu.
- **Bedakan data uji.** Kolom is_test bernilai true berarti prospek uji, bukan prospek sungguhan.
- **Cegah data ganda.** Google menyebut pengiriman tidak dijamin tepat satu kali. Pakai lead_id yang unik untuk menyaring duplikat.
- **Simpan penanda klik.** Data yang dikirim memuat gcl_id. Simpan di CRM agar penjualan bisa dikaitkan ke iklan.
- **Balas dengan kode yang benar.** Kode 200 berarti berhasil, 4XX berarti permintaan tidak valid, dan 5XX berarti gangguan sementara yang bisa dicoba ulang.

Pilihan cara menghubungkan formulir Google dan Meta ke CRM dibandingkan lebih lengkap di artikel [integrasi lead iklan ke CRM](/integrasi-lead-iklan-ke-crm/).

## Dari prospek ke penjualan

Jumlah formulir bukan ukuran akhir. Setelah prospek tercatat di CRM, tandai mana yang lolos kualifikasi dan mana yang menjadi kontrak, lalu kirim kembali ke Google Ads. Halaman praktik terbaik Google menyebut enhanced conversions for leads sebagai versi lanjutan impor konversi offline yang lebih mudah disiapkan. Penjelasan lengkapnya ada di artikel [konversi offline Google Ads](/konversi-offline-google-ads/).

## Kesalahan yang sering terjadi

- **Hanya mengandalkan unduhan manual.** Prospek lewat dari 30 hari tidak bisa diunduh lagi lewat CSV, dan tim sales menghubungi terlambat.
- **Formulir terlalu pendek tanpa penyaring.** Jumlah prospek tinggi, tetapi tim sales menghabiskan waktu untuk pertanyaan yang tidak relevan.
- **Kebijakan privasi seadanya.** Halaman privasi yang tidak menjelaskan penggunaan data bisa merugikan kepercayaan calon pembeli.
- **Webhook tanpa pemantauan.** Integrasi gagal diam-diam dan tidak ada yang sadar sampai prospek hilang.

## Pertanyaan yang sering muncul

**Apakah lead form Google Ads bisa dipakai di semua kampanye?** Halaman bantuan Google menyebut kampanye Search dan Performance Max, sedangkan Display memiliki persyaratan tambahan. Bidang usaha sensitif tidak memenuhi syarat.

**Berapa lama data prospek tersimpan di Google Ads?** Menurut halaman bantuan Google, prospek disimpan 60 hari, dan unduhan CSV hanya mencakup 30 hari terakhir. Karena itu, sambungkan ke CRM atau unduh secara rutin.

**Apa bedanya pertanyaan kustom dan pertanyaan kualifikasi?** Pertanyaan kustom adalah pertanyaan tambahan biasa. Pertanyaan kualifikasi adalah pertanyaan pilihan ganda dengan jawaban yang Anda tandai sebagai tanda prospek kuat, sehingga kirimannya ditandai sebagai prospek berkualitas.

## Langkah berikutnya

Sebelum memasang aset formulir prospek, tulis dulu tiga pertanyaan yang paling membedakan calon pembeli serius dari yang hanya bertanya, dan tentukan siapa yang menghubungi prospek baru beserta target waktunya.

Kalau Anda ingin dibantu menyiapkan kampanye dan alur prospeknya sampai ke tim sales, lihat [jasa iklan BikininAja](https://bikininaja.com/jasa-iklan).
