---
judul: Integrasi Lead Iklan ke CRM: Google dan Meta Lead Form
ringkas: Integrasi lead iklan ke CRM membuat prospek dari formulir Google Ads dan Meta langsung masuk ke tim sales. Ini pilihan cara dan batas unduhannya.
slug: integrasi-lead-iklan-ke-crm
tanggal: 2026-12-18 15:00
kategori: Otomatisasi
tag: integrasi crm, lead form, google ads, meta lead ads, webhook
kata_kunci: integrasi lead iklan ke crm
penulis: BikininAja
status: terbit
---

Integrasi lead iklan ke CRM adalah penyambungan formulir prospek di iklan, seperti formulir prospek Google Ads dan Meta Lead Ads, ke sistem yang dipakai tim penjualan, sehingga setiap prospek masuk otomatis dalam hitungan menit tanpa diunduh manual. Pilihannya ada tiga: integrasi partner yang sudah tersedia, webhook yang dibangun tim pengembang, atau penghubung pihak ketiga. Unduhan manual masih bisa dipakai, tetapi ada batas waktunya dan mudah terlupa.

Artikel ini untuk perusahaan yang menjalankan iklan formulir prospek dan punya tim penjualan yang menindaklanjuti lewat telepon, email, atau WhatsApp.

## Kenapa integrasi lead iklan ke CRM penting

Formulir prospek di dalam iklan memudahkan calon pembeli karena mereka tidak perlu membuka website. Tetapi kemudahan itu ada harganya: data prospek tersimpan di platform iklan, bukan di sistem Anda. Kalau tidak ada yang mengunduhnya secara rutin, prospek bisa terlambat dihubungi atau bahkan hilang.

Di penjualan B2B, kecepatan tindak lanjut ikut membentuk kesan pertama. Kalau calon pembeli juga menghubungi vendor lain, vendor yang membalas lebih dulu dengan jawaban relevan punya kesempatan lebih awal untuk menjelaskan penawarannya. Integrasi otomatis memastikan prospek langsung sampai ke orang yang tepat.

## Formulir prospek Google Ads

Menurut [panduan Google tentang aset formulir prospek](https://support.google.com/googleads/answer/9423235?hl=en), formulir prospek bisa dipakai di kampanye Search dan Performance Max. Beberapa hal penting:

- **Unduhan manual terbatas.** Prospek bisa diunduh sebagai file CSV, tetapi hanya untuk 30 hari terakhir. Google Ads menyimpan prospek selama 60 hari, jadi unduhan harus rutin.
- **Notifikasi email.** Google bisa mengirim email untuk setiap prospek baru kalau alamatnya diisi saat menyiapkan aset.
- **Google Ads API.** Bisa mengekspor hingga 60 hari data prospek ke CRM, tetapi memerlukan akses API.
- **Webhook.** Mengirim prospek langsung ke CRM. Bisa dibuat sendiri atau memakai penyedia pihak ketiga.
- **Zapier.** Integrasi partner yang menghubungkan akun ke CRM setelah Anda memberi izin.

Menurut [dokumentasi webhook formulir prospek Google Ads](https://developers.google.com/google-ads/webhook/docs/overview?authuser=0), setelah pengguna mengirim formulir, Google mengirim permintaan HTTP POST ke URL yang Anda atur, disertai kunci yang bisa dipakai untuk memvalidasi bahwa prospek benar dari Google.

Syarat lain yang disebut panduan Google: akun dengan riwayat kepatuhan kebijakan yang baik, berada di kategori bisnis yang memenuhi syarat, dan punya tautan kebijakan privasi bisnis yang ditampilkan di akhir formulir.

## Formulir prospek Meta (Lead Ads)

Menurut [panduan Meta untuk menghubungkan CRM dengan Lead Ads](https://developers.facebook.com/docs/marketing-api/conversions-api/conversion-leads-integration/crm-integration/1-connecting-your-crm-with-lead-ads), pilihannya:

| Cara | Keterangan |
|---|---|
| Integrasi partner | Memakai CRM atau vendor yang sudah didukung Meta |
| Webhook kustom | Untuk CRM yang belum didukung atau butuh kontrol lebih; memerlukan pengembang dan aplikasi developer Meta; prospek dikirim mendekati waktu nyata |
| Graph API Bulk Read | Sistem Anda menarik data prospek; memerlukan pengembang dan ada batas laju permintaan |
| Unduhan manual | Tidak direkomendasikan Meta, hanya cadangan sementara |

Meta juga meminta setiap data yang diunduh menyertakan Lead ID Meta yang terdiri dari 15 sampai 17 digit. ID ini penting kalau nanti Anda ingin mengirim status penjualan kembali ke Meta, sehingga iklan bisa belajar prospek mana yang benar-benar menjadi pelanggan. Pembahasan pengiriman event dari server ada di [Conversions API Meta](/conversions-api-meta/).

## Yang perlu dicatat di CRM untuk setiap prospek

Integrasi bukan hanya soal memindahkan nama dan nomor telepon. Simpan juga informasi yang dibutuhkan untuk mengukur iklan:

- **Sumber dan kampanye.** Google atau Meta, nama kampanye, dan nama formulir.
- **ID dari platform.** Lead ID Meta atau penanda klik Google, untuk pelaporan balik.
- **Waktu masuk.** Untuk mengukur kecepatan tindak lanjut.
- **Status penjualan.** Prospek baru, sudah dihubungi, lolos kualifikasi, penawaran, kontrak, atau tidak cocok.
- **Pemilik prospek.** Siapa di tim sales yang bertanggung jawab.

Dengan data ini, laporan bisa menunjukkan bukan hanya berapa prospek yang masuk, tetapi berapa yang menjadi penjualan. Untuk Google Ads, data status ini bisa dikirim kembali lewat [konversi offline Google Ads](/konversi-offline-google-ads/), dan untuk laporan manajemen bisa ditampilkan di [dashboard laporan marketing](/dashboard-laporan-marketing-looker-studio/). Daftar pelanggan di CRM yang dikumpulkan dengan izin juga bisa dipakai di Google Ads lewat [Customer Match](/customer-match-google-ads/).

## Kalau belum punya CRM

Tidak semua perusahaan siap memakai CRM penuh. Spreadsheet bersama yang rapi bisa menjadi langkah awal, asalkan kolomnya konsisten dan hanya tim terkait yang punya akses. Prinsipnya sama dengan pola di artikel [rekap pesanan Google Form ke Google Sheets](/rekap-pesanan-google-form/). Pindah ke CRM bisa dilakukan setelah volume prospek dan jumlah tim penjualan bertambah.

## Hal yang perlu dicek setelah integrasi berjalan

1. **Uji dengan prospek percobaan.** Kirim formulir uji dan pastikan masuk lengkap ke CRM.
2. **Cek kolom yang hilang.** Pertanyaan tambahan di formulir kadang tidak terpetakan ke kolom CRM.
3. **Pasang peringatan kalau integrasi berhenti.** Misalnya pemeriksaan harian jumlah prospek baru dibandingkan laporan platform iklan.
4. **Batasi akses data.** Data prospek adalah data pribadi. Pertimbangan hukumnya dibahas di [UU PDP untuk website perusahaan](/uu-pdp-untuk-website-perusahaan/).

## Tetapkan aturan tindak lanjut di tim sales

Integrasi lead iklan ke CRM hanya memindahkan data. Hasilnya tetap bergantung pada cara tim penjualan menindaklanjuti. Beberapa aturan yang sebaiknya disepakati sebelum integrasi dinyalakan:

- **Siapa menerima prospek apa.** Misalnya pembagian berdasarkan wilayah, produk, atau ukuran perusahaan calon pembeli.
- **Batas waktu kontak pertama.** Tentukan target internal yang realistis, lalu pantau apakah tercapai.
- **Status prospek yang seragam.** Gunakan pilihan status yang sama untuk semua sales, misalnya baru, sudah dihubungi, rapat, penawaran, menang, dan kalah, beserta alasan kalah.
- **Umpan balik ke tim iklan.** Status ini yang nantinya bisa dikirim kembali ke platform iklan, sehingga kampanye belajar dari prospek yang benar-benar berkualitas.

Tanpa aturan ini, CRM hanya menjadi tempat penyimpanan baru dan prospek tetap bisa terlewat.

## Pertanyaan yang sering muncul

**Apa risiko kalau formulir prospek iklan tidak diunduh rutin?** Data prospek tersimpan di platform iklan, bukan di sistem Anda. Kalau tidak diunduh rutin, prospek bisa terlambat dihubungi atau hilang.

**Bagaimana kalau belum punya CRM?** Spreadsheet bersama yang rapi bisa menjadi langkah awal, asalkan kolomnya konsisten dan hanya tim terkait yang punya akses.

**Apa yang perlu dicek setelah integrasi berjalan?** Uji dengan prospek percobaan, cek kolom yang hilang, dan pasang peringatan kalau integrasi berhenti.

## Langkah berikutnya

Cek dulu bagaimana prospek dari formulir iklan sampai ke tim sales hari ini: siapa yang mengunduh, seberapa sering, dan ke mana datanya disimpan. Kalau jawabannya masih manual, mulai dari integrasi partner atau penghubung yang paling sederhana sebelum membangun webhook sendiri.

Kalau Anda ingin dibantu menyambungkan iklan, formulir, dan tim penjualan, lihat [layanan BikininAja](https://bikininaja.com/) atau baca [pertanyaan yang sering diajukan](https://bikininaja.com/faq).
