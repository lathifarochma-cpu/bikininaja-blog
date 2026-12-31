---
judul: Login Dua Langkah untuk Akun Perusahaan: Mulai dari Mana
ringkas: Login dua langkah melindungi akun email, iklan, dan website perusahaan. Ini urutan akun yang diamankan dulu, metode yang dianjurkan, dan cara menerapkan.
slug: login-dua-langkah-akun-perusahaan
tanggal: 2027-01-06 17:00
kategori: Website
tag: login dua langkah, verifikasi dua langkah, keamanan akun, google workspace, meta business
kata_kunci: login dua langkah
penulis: BikininAja
status: terbit
---

Login dua langkah (sering disebut verifikasi dua langkah, 2FA, atau MFA) berarti akun tidak cukup dibuka dengan kata sandi saja: setelah sandi, pengguna harus mengonfirmasi lewat langkah kedua, misalnya kunci keamanan, notifikasi di ponsel, atau kode dari aplikasi autentikator. Untuk perusahaan, mulailah dari akun yang paling berbahaya kalau dibobol: email perusahaan, akun admin website dan hosting, akun iklan, serta akun domain. Wajibkan dulu untuk admin, lalu untuk semua karyawan yang memegang data penting.

Awal tahun adalah waktu yang tepat untuk merapikannya. Menjelang libur Natal dan Tahun Baru, Kepala BSSN meminta pengelola sistem digital memperkuat keamanan, termasuk menerapkan autentikasi multifaktor dan membatasi akses pengguna, admin, dan pihak ketiga, seperti [diberitakan CNN Indonesia pada 25 Desember 2026](https://www.cnnindonesia.com/teknologi/20261225085540-185-1442800/bssn-minta-pengelola-sistem-digital-perkuat-keamanan-saat-nataru). Artikel ini untuk pemilik perusahaan, manajer, dan tim IT yang ingin menjalankan imbauan itu dengan langkah yang jelas.

## Apa yang diminta BSSN

Dalam pemberitaan tersebut, BSSN menyampaikan delapan langkah. Tiga di antaranya paling dekat dengan pekerjaan sehari-hari tim website dan marketing:

- **Menambal celah keamanan:** memperbarui perangkat lunak, mengganti teknologi yang sudah tidak didukung, dan membatasi akses ke sistem yang belum bisa diperbaiki.
- **Mengamankan akun dan akses:** menerapkan autentikasi multifaktor, membatasi akses, menonaktifkan akun yang tidak diperlukan, dan menangani akun yang menunjukkan tanda penyalahgunaan.
- **Menyiapkan pemulihan:** mengamankan cadangan data dan menguji pemulihan sistem.

Penambalan dan cadangan sudah dibahas di artikel [keamanan website perusahaan](/keamanan-website-perusahaan/). Artikel ini fokus pada poin kedua, karena akun yang dibobol sering menjadi pintu masuk paling mudah: penyerang tidak perlu membobol server kalau bisa masuk dengan sandi yang bocor.

## Kenapa login dua langkah penting untuk perusahaan

Sandi bisa bocor lewat banyak jalan: dipakai ulang di layanan lain, tertipu halaman login palsu, atau tersimpan di perangkat yang hilang. Dengan login dua langkah, sandi yang bocor belum cukup untuk masuk.

Google menulis di [panduan admin Google Workspace tentang verifikasi 2 langkah](https://knowledge.workspace.google.com/admin/security/protect-your-business-with-2-step-verification) bahwa verifikasi 2 langkah dapat mengurangi pengambilalihan akun hingga 50%. Google juga menyebut sedang mewajibkan verifikasi 2 langkah untuk akun administrator, dan menganjurkan admin mewajibkannya untuk pengguna yang menangani data sensitif.

## Urutan akun yang perlu diamankan lebih dulu

Jangan mencoba semuanya dalam sehari. Urutkan dari dampak terbesar kalau akun itu jatuh ke tangan orang lain.

| Urutan | Akun | Kenapa didahulukan |
|---|---|---|
| 1 | Email perusahaan (admin dan direksi) | Email dipakai untuk mereset sandi akun lain |
| 2 | Registrar domain dan DNS | Siapa yang memegang domain bisa mengalihkan website dan email |
| 3 | Hosting, CMS, dan panel admin website | Akses penuh ke isi dan data website |
| 4 | Akun iklan dan Business Manager | Anggaran iklan dan data pelanggan |
| 5 | CRM, spreadsheet lead, dan aplikasi internal | Data calon pembeli dan pelanggan |
| 6 | Akun media sosial perusahaan | Reputasi dan saluran komunikasi |

Pemetaan ini juga menjawab langkah pertama BSSN, yaitu inventarisasi aset: daftar layanan yang dipakai, siapa pemiliknya, dan siapa saja yang punya akses.

## Metode login dua langkah: mana yang dianjurkan

Tidak semua langkah kedua sama kuatnya. Panduan Google Workspace yang sama membedakan beberapa metode:

- **Kunci keamanan:** disebut sebagai bentuk verifikasi 2 langkah yang paling aman dan melindungi dari phishing. Bisa berupa kunci fisik atau kunci keamanan bawaan ponsel.
- **Passkey:** menggabungkan langkah pertama dan kedua, dan bisa dipakai dengan ponsel, kunci keamanan, atau kunci layar komputer.
- **Notifikasi Google di ponsel:** pengguna cukup mengetuk konfirmasi di perangkatnya.
- **Aplikasi autentikator:** menghasilkan kode sekali pakai dan tetap bekerja tanpa internet.
- **Kode cadangan:** dicetak di awal untuk keadaan darurat, misalnya ponsel hilang.
- **SMS atau telepon:** tidak dianjurkan oleh Google karena bergantung pada jaringan operator dan bisa disadap.

Untuk admin dan akun yang paling penting, pilih kunci keamanan atau passkey. Untuk karyawan lain, notifikasi ponsel atau aplikasi autentikator sudah jauh lebih baik daripada sandi saja.

## Login dua langkah di akun iklan

Akun iklan sering terlupa, padahal di dalamnya ada metode pembayaran dan data pelanggan.

- **Google Ads.** Menurut [bantuan Google Ads tentang verifikasi 2 langkah](https://support.google.com/google-ads/answer/12864186), Google sangat menganjurkan semua pengiklan memakainya, dan verifikasi 2 langkah sering diperlukan untuk membuktikan identitas saat menghubungi dukungan Google Ads. Pengaturannya ada di menu Admin, bagian Akses dan keamanan, tab Keamanan.
- **Meta.** Menurut [halaman bantuan Meta tentang Advanced Protection](https://www.meta.com/help/meta-account/1791497342067051/), akun di business portfolio yang beriklan di Meta termasuk yang wajib mengaktifkan perlindungan ini, dengan menyalakan autentikasi dua faktor atau membuat passkey.

Sekalian rapikan siapa saja yang punya akses. Panduan meninjau pengguna dan tingkat aksesnya ada di artikel [audit akun Google Ads](/audit-akun-google-ads/), dan verifikasi bisnis di Meta dibahas di artikel [verifikasi bisnis Meta](/verifikasi-bisnis-meta/).

## Cara menerapkan di perusahaan tanpa membuat tim terkunci

Kebijakan yang dipaksakan tiba-tiba biasanya membuat orang terkunci di hari kerja. Urutan yang lebih aman:

1. **Umumkan dulu.** Jelaskan alasannya, akun apa saja, dan tenggatnya.
2. **Mulai dari admin.** Admin mengaktifkan lebih dulu dan menyimpan kode cadangan di tempat aman.
3. **Beri masa pendaftaran.** Biarkan karyawan mengaktifkan sendiri dalam periode tertentu sebelum diwajibkan.
4. **Wajibkan lewat pengaturan admin.** Di Google Workspace dan Meta, kewajiban bisa diatur dari sisi admin, sehingga tidak bergantung pada kesadaran masing-masing orang.
5. **Siapkan prosedur ponsel hilang.** Tentukan siapa yang bisa memulihkan akses, dan pastikan setidaknya ada dua admin untuk tiap layanan penting.
6. **Hapus akses yang tidak dipakai.** Mantan karyawan, vendor yang kontraknya selesai, dan akun bersama yang tidak jelas pemiliknya.

Akun bersama dengan satu sandi untuk banyak orang sebaiknya diganti dengan akun per orang. Dengan begitu, login dua langkah bisa dipasang, dan setiap tindakan tercatat atas nama yang jelas.

## Kesalahan yang sering terjadi

- **Nomor ponsel verifikasi milik satu karyawan.** Kalau orang itu keluar, perusahaan kehilangan akses. Pakai beberapa admin dan simpan kode cadangan.
- **Hanya mengandalkan SMS.** Lebih baik daripada tidak sama sekali, tetapi bukan pilihan terkuat.
- **Vendor memegang akun utama.** Akun domain, hosting, dan iklan sebaiknya milik perusahaan. Vendor cukup diberi akses sebagai pengguna. Hal ini juga dibahas di artikel [memilih jasa pembuatan website](/memilih-jasa-pembuatan-website/).
- **Lupa akun lama.** Akun uji coba, aplikasi yang sudah tidak dipakai, dan email lama tetap bisa jadi pintu masuk.

## Pertanyaan yang sering muncul

**Apa bedanya login dua langkah, verifikasi dua langkah, 2FA, dan MFA?** Dalam praktik sehari-hari maksudnya sama: masuk ke akun memerlukan lebih dari sandi. MFA adalah istilah umum untuk dua faktor atau lebih.

**Metode login dua langkah apa yang paling aman?** Menurut panduan Google Workspace, kunci keamanan adalah bentuk paling aman dan melindungi dari phishing. SMS justru tidak dianjurkan.

**Akun mana yang harus diamankan pertama kali?** Email perusahaan untuk admin dan direksi, karena email dipakai untuk mereset sandi akun lain. Setelah itu domain, hosting, dan akun iklan.

## Langkah berikutnya

Buat daftar enam jenis akun di tabel di atas, tulis siapa admin tiap akun, lalu cek apakah login dua langkah sudah aktif. Mulai wajibkan dari admin minggu ini.

Kalau Anda ingin website perusahaan dibangun atau dirapikan dengan akses yang tertata sejak awal, lihat [layanan website dan landing page BikininAja](https://bikininaja.com/layanan/website-landing-page).
