---
judul: Cara Membuat UTM yang Rapi untuk Iklan dan Kampanye
ringkas: Cara membuat UTM yang konsisten untuk iklan Meta, LinkedIn, email, dan WhatsApp, plus aturan penamaan tim dan cara melihat hasilnya di GA4.
slug: cara-membuat-utm
tanggal: 2026-12-31 10:00
kategori: Iklan
tag: utm, google analytics 4, pelacakan kampanye, auto-tagging, laporan marketing
kata_kunci: cara membuat utm
penulis: BikininAja
status: terbit
---

Cara membuat UTM pada dasarnya sederhana: tambahkan parameter seperti utm_source, utm_medium, dan utm_campaign di belakang URL yang Anda pasang di iklan, email, atau pesan, supaya Google Analytics bisa mencatat dari mana setiap kunjungan berasal. Yang sulit adalah menjaga konsistensinya. Satu orang menulis "Facebook", yang lain "fb", yang lain lagi "meta-ads", dan laporan akhirnya terpecah menjadi tiga baris yang seharusnya satu.

Artikel ini untuk perusahaan yang menjalankan beberapa saluran sekaligus, misalnya iklan Meta, LinkedIn, buletin email, dan pesan WhatsApp ke daftar pelanggan, lalu ingin tahu saluran mana yang benar-benar membawa calon pembeli.

## Apa itu parameter UTM

UTM adalah potongan teks di URL yang memberi label pada kunjungan. Contoh:

`https://namadomain.com/layanan?utm_source=linkedin&utm_medium=paid_social&utm_campaign=pameran_2027`

Menurut [halaman bantuan Google Analytics tentang URL builder](https://support.google.com/analytics/answer/10917952?hl=en), parameter yang tersedia antara lain:

| Parameter | Fungsi menurut Google | Contoh nilai |
|---|---|---|
| utm_source | Mengidentifikasi perujuk | google, newsletter4, billboard |
| utm_medium | Mengidentifikasi jenis saluran pemasaran | cpc, banner, email |
| utm_campaign | Mengidentifikasi produk, slogan, atau promo | spring_sale |
| utm_term | Mengidentifikasi kata kunci berbayar | (opsional) |
| utm_content | Membedakan materi, misalnya dua tautan di satu email | (opsional) |
| utm_id | Mengidentifikasi kampanye atau promo tertentu | (opsional) |

Google juga menyebut utm_source_platform, utm_creative_format, dan utm_marketing_tactic. Dua yang terakhir menurut halaman tersebut saat ini belum dilaporkan di properti Google Analytics.

Google menyarankan untuk selalu memakai utm_source, utm_medium, dan utm_campaign setiap kali menambahkan parameter. Parameter yang hilang akan muncul sebagai "(not set)" di laporan.

## Aturan penting: huruf besar dan kecil dibedakan

Halaman bantuan yang sama menyatakan nilai parameter peka huruf besar dan kecil. utm_source=google berbeda dengan utm_source=Google. Google juga menyarankan memakai huruf kecil sebagai praktik standar.

Ini sumber masalah laporan paling umum. Dua nilai yang terlihat sama bagi manusia dihitung sebagai dua sumber berbeda oleh Analytics.

## Aturan penamaan untuk tim

Sebelum membuat UTM pertama, sepakati aturan tertulis. Contoh aturan yang bisa Anda pakai atau sesuaikan:

1. **Semua huruf kecil.** Tanpa pengecualian.
2. **Pemisah kata memakai garis bawah.** Contoh: pameran_2027, bukan "Pameran 2027" atau pameran-2027 di satu tempat dan pameran_2027 di tempat lain.
3. **Daftar nilai utm_source yang tetap.** Misalnya facebook, instagram, linkedin, newsletter, whatsapp.
4. **Daftar nilai utm_medium yang tetap.** Misalnya paid_social, email, messaging, referral.
5. **Format utm_campaign.** Misalnya tahun_bulan_nama, seperti 2027_01_katalog_baru.
6. **utm_content untuk membedakan materi.** Misalnya video_pabrik dan gambar_produk.
7. **Satu lembar kerja bersama** berisi semua URL ber-UTM yang pernah dibuat, siapa pembuatnya, dan untuk kampanye apa.

Contoh nilai di atas adalah ilustrasi. Yang penting bukan nilainya, tetapi semua orang memakai daftar yang sama.

## Cara membuat UTM untuk tiap saluran

Langkahnya sama untuk semua saluran: ambil URL halaman tujuan, tambahkan tanda tanya, lalu parameter yang dipisah tanda &. Anda bisa menyusunnya di lembar kerja dengan rumus penggabung teks agar tidak salah ketik. Berikut contoh penerapan aturan di atas.

### Iklan Meta (Facebook dan Instagram)

Tempel URL ber-UTM sebagai URL tujuan iklan. Contoh nilai: utm_source=facebook atau instagram, utm_medium=paid_social, utm_campaign sesuai nama kampanye, utm_content untuk membedakan materi iklan.

Untuk pengukuran konversi di sisi Meta sendiri, UTM tidak menggantikan piksel. Dasarnya ada di [cara pasang Meta Pixel](/cara-pasang-meta-pixel/).

### Iklan LinkedIn

Pola yang sama: utm_source=linkedin, utm_medium=paid_social, utm_content membedakan versi iklan, misalnya untuk jabatan target yang berbeda. Strategi target dan anggarannya dibahas di [LinkedIn Ads untuk perusahaan](/linkedin-ads-untuk-perusahaan/).

### Email dan buletin

Setiap tautan di email diberi UTM. utm_source=newsletter, utm_medium=email, utm_campaign sesuai edisi, dan utm_content untuk membedakan tautan di bagian atas dan bawah email. Halaman bantuan Google sendiri memakai contoh dua tautan dalam satu email untuk menjelaskan utm_content.

### WhatsApp

Tautan yang Anda kirim di pesan WhatsApp, misalnya ke katalog atau halaman penawaran, juga bisa diberi UTM: utm_source=whatsapp, utm_medium=messaging. Dengan UTM, kunjungan dari tautan yang dibagikan lewat WhatsApp punya label yang jelas dan bisa dibandingkan dengan saluran lain di laporan.

Gunakan pemendek tautan bila URL terlalu panjang untuk dikirim, tetapi pastikan tautan pendek itu mengarah ke URL lengkap dengan UTM.

## Google Ads: auto-tagging atau UTM?

Untuk Google Ads, ada mekanisme sendiri bernama auto-tagging. Menurut [halaman bantuan Google Ads tentang auto-tagging](https://support.google.com/google-ads/answer/3095550?hl=en), auto-tagging menambahkan parameter bernama GCLID ke tautan yang diklik orang di iklan Anda. Beberapa ketentuan dari halaman tersebut:

- Auto-tagging aktif secara bawaan untuk akun baru.
- Beberapa browser memerlukan auto-tagging untuk melacak konversi.
- Auto-tagging memungkinkan data kampanye dan biaya Google Ads masuk ke laporan Analytics, serta data konversi dari Analytics atau CRM diimpor ke Google Ads.
- Di Google Analytics 4, auto-tagging diprioritaskan di atas tag manual karena tidak ada opsi untuk menimpanya.

Artinya, untuk kampanye Google Ads yang sudah terhubung ke GA4, auto-tagging adalah pilihan utama. UTM manual tetap dibutuhkan untuk saluran lain yang tidak punya mekanisme seperti ini. GCLID yang sama juga menjadi dasar [konversi offline Google Ads](/konversi-offline-google-ads/).

## Cara melihat hasil UTM di GA4

Menurut halaman bantuan Google Analytics tentang URL builder, Anda bisa melihat dimensi Session source/medium, Session medium, Session source, dan Session campaign di laporan Acquisition, lalu Traffic acquisition.

Langkah praktis:

1. Buka GA4, masuk ke Reports, Acquisition, lalu Traffic acquisition.
2. Ganti dimensi utama menjadi Session source/medium untuk melihat kombinasi sumber dan media.
3. Ganti ke Session campaign untuk membandingkan kampanye.
4. Cari baris "(not set)" atau nilai yang mirip tapi berbeda penulisan. Itu tanda aturan penamaan belum dipatuhi.

Halaman yang sama juga menjelaskan bahwa parameter UTM tidak ditampilkan di dimensi Landing page + query string dan Page path + query string, tetapi muncul di dimensi Page location.

Kalau laporan dari banyak saluran ingin dirangkum dalam satu tampilan untuk manajemen, lihat [dashboard laporan marketing dengan Looker Studio](/dashboard-laporan-marketing-looker-studio/).

## Kesalahan yang sering terjadi

- **Huruf besar dan kecil bercampur.** Facebook dan facebook terhitung dua sumber.
- **Memberi UTM pada tautan internal.** Kami menyarankan UTM hanya untuk tautan dari kampanye di luar website, bukan antarhalaman di website Anda sendiri, agar sumber kunjungan tidak tercampur.
- **Menambahkan UTM manual ke iklan Google Ads yang sudah memakai auto-tagging** lalu bingung mengapa laporannya tidak berubah. Di GA4, auto-tagging diprioritaskan.
- **Tidak ada catatan bersama.** Tiga bulan kemudian tidak ada yang ingat arti kode kampanye.
- **Hanya mengisi utm_source.** Google menyarankan selalu memakai source, medium, dan campaign.

## Pertanyaan yang sering muncul

**Parameter UTM mana yang wajib diisi?** Google tidak menyebut satu pun wajib secara teknis, tetapi menyarankan selalu memakai utm_source, utm_medium, dan utm_campaign. Parameter yang hilang muncul sebagai "(not set)".

**Apakah iklan Google Ads perlu diberi UTM?** Kalau akun sudah memakai auto-tagging dan terhubung ke GA4, auto-tagging yang diprioritaskan. UTM manual lebih berguna untuk saluran lain seperti Meta, LinkedIn, email, dan WhatsApp.

**Bolehkah UTM dipasang di tautan antarhalaman website sendiri?** Sebaiknya tidak. Pakai UTM untuk tautan dari kampanye di luar website, supaya sumber kunjungan asli tidak tertimpa dan data tidak tercampur.

## Langkah berikutnya

Buat satu lembar kerja hari ini berisi daftar nilai utm_source dan utm_medium yang boleh dipakai tim, lalu bagikan ke semua orang yang membuat iklan atau mengirim email. Itu langkah paling murah untuk membuat laporan lebih bisa dipercaya.

Kalau Anda ingin dibantu merapikan pelacakan kampanye dari iklan sampai laporan, lihat [jasa iklan BikininAja](https://bikininaja.com/jasa-iklan).
