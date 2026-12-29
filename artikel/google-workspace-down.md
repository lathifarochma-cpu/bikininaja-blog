---
judul: Google Workspace Down: Rencana Cadangan untuk Perusahaan
ringkas: Saat Google Workspace down, Gmail dan Drive ikut berhenti. Siapkan cek status, Gmail offline, jalur kontak cadangan, dan pembagian tugas sebelum terjadi.
slug: google-workspace-down
tanggal: 2027-01-02 15:00
kategori: Website
tag: google workspace, gmail, gangguan layanan, rencana cadangan, it perusahaan
kata_kunci: google workspace down
penulis: BikininAja
status: terbit
---

Saat Google Workspace down, perusahaan yang semua emailnya di Gmail dan semua dokumennya di Drive bisa berhenti bekerja dalam hitungan menit. Gangguan seperti ini tidak bisa dicegah dari sisi Anda, tetapi dampaknya bisa diperkecil: tahu di mana mengecek status resmi, mengaktifkan Gmail offline sebelum dibutuhkan, menyiapkan jalur kontak di luar Google, dan menentukan siapa melakukan apa selama gangguan berlangsung.

Pertanyaan ini bukan teori. Pada Senin sore, 21 Desember 2026, banyak pengguna di Indonesia melaporkan Google Search, Gmail, Drive, dan Gemini tidak bisa diakses. Di Google Trends, pencarian "layanan google down" masuk daftar Sedang Trending Indonesia kategori Teknologi dengan lebih dari 10 ribu penelusuran (dilihat 23 Desember 2026). Artikel ini untuk pemilik dan manajer perusahaan yang ingin tim tetap bisa bekerja saat kejadian seperti itu terulang.

## Apa yang terjadi pada 21 Desember 2026

Menurut [ANTARA](https://www.antaranews.com/berita/5932796/respons-kemkomdigi-terkait-akses-google-indonesia-yang-sempat-down), laporan gangguan di Downdetector mulai muncul sekitar pukul 15.30 WIB dan mencapai 801 laporan pada pukul 16.17 WIB. Sebagian pengguna melaporkan diarahkan ke halaman Internet Positif. Kementerian Komunikasi dan Digital menyatakan masih menelusuri penyebabnya, dan Google belum memberi pernyataan resmi saat berita ditulis.

[CNN Indonesia](https://www.cnnindonesia.com/teknologi/20261222142055-185-1441849/google-search-hingga-gmail-sempat-down-ini-kata-komdigi) mencatat, pada pukul 16.45 WIB, Downdetector menerima hampir 1.300 laporan untuk Google Search, lebih dari 200 untuk Gmail, sekitar 80 untuk Gemini, 90 untuk Drive, 48 untuk Sheets, dan 24 untuk Docs. Layanan kemudian kembali normal.

Penyebab pastinya belum diumumkan. Untuk perusahaan, yang penting bukan menebak penyebabnya, melainkan menyadari satu hal: kalau email, dokumen, kalender, dan rapat online semuanya bergantung pada satu penyedia, gangguan sesaat sudah cukup untuk menghentikan pekerjaan.

## Langkah pertama saat Google Workspace down: pastikan sumber masalahnya

Gangguan bisa berasal dari tiga tempat: layanan Google sendiri, jaringan internet kantor atau penyedia internet, atau perangkat dan akun tertentu. Cara menanganinya berbeda, jadi cek dulu sebelum semua orang panik.

1. **Buka Google Workspace Status Dashboard** di google.com/appsstatus. Menurut [halaman bantuan admin Google](https://knowledge.workspace.google.com/admin/reports/check-the-status-of-a-google-workspace-service), dashboard ini menampilkan status terkini dan riwayat layanan inti seperti Gemini, Gmail, Google Calendar, dan Google Meet, termasuk perkiraan kapan masalah selesai.
2. **Coba dari jaringan lain.** Kalau Gmail bisa dibuka lewat data seluler tetapi tidak lewat Wi-Fi kantor, masalahnya kemungkinan ada di jaringan, bukan di Google.
3. **Tanya beberapa orang di lokasi berbeda.** Jika hanya satu karyawan yang terkena, biasanya masalahnya ada di perangkat atau akunnya.

Catat jam mulai, layanan yang terkena, dan hasil pengecekan. Catatan ini berguna saat melapor ke penyedia internet atau ke dukungan Google Workspace.

### Pasang peringatan sebelum dibutuhkan

Halaman bantuan yang sama menyarankan berlangganan RSS dari Status Dashboard untuk peringatan tercepat, karena peringatan lewat email bisa terlambat jika Gmail sendiri yang terganggu. Admin juga bisa memakai aturan bawaan **Apps outage alert** di halaman Rules agar notifikasi gangguan masuk ke pusat peringatan atau email, dengan catatan Google bahwa peringatan ini bisa datang lebih lambat daripada RSS. Untuk tim IT yang memakai sistem pemantauan, tersedia riwayat dalam format JSON.

## Aktifkan Gmail offline untuk tim inti

Gmail offline menyimpan email yang sudah tersinkron di perangkat, sehingga tim masih bisa membuka email penting ketika Gmail tidak bisa dijangkau. Fitur ini harus disiapkan sebelum gangguan, bukan saat gangguan.

Ringkasan dari [panduan Gmail offline untuk Google Workspace](https://knowledge.workspace.google.com/admin/gmail/use-gmail-offline-with-google-workspace):

| Hal | Ketentuan |
|---|---|
| Peramban | Chrome versi 61 ke atas, Gmail dibuka di satu tab |
| Siapa yang mengaktifkan | Admin di Admin console: Apps > Google Workspace > Gmail > User settings, opsi "Gmail web offline" |
| Waktu berlaku | Bisa sampai 24 jam setelah disimpan, biasanya lebih cepat |
| Data yang disimpan | Bawaan 30 hari terakhir, bisa dipilih 7, 30, atau 90 hari |
| Keamanan perangkat | Admin bisa memaksa data offline terhapus saat pengguna keluar dari akun |

Setelah admin mengaktifkan, tiap pengguna tetap perlu menyalakannya di pengaturan Gmail masing-masing. Untuk laptop yang dibawa keluar kantor, nyalakan opsi hapus data saat keluar akun supaya isi email tidak tertinggal di perangkat.

Prioritaskan orang yang paling sering berhubungan dengan pelanggan: sales, layanan pelanggan, dan bagian keuangan.

## Siapkan jalur kontak di luar Google

Kalau semua pengumuman internal dikirim lewat Gmail atau Google Chat, tim tidak akan tahu ada gangguan justru saat gangguan terjadi. Siapkan minimal satu jalur yang tidak bergantung pada Google:

- **Grup darurat internal** di aplikasi pesan lain, berisi kepala divisi dan admin IT.
- **Daftar nomor telepon** penanggung jawab tiap divisi, disimpan juga dalam bentuk cetak atau di perangkat.
- **Jalur pelanggan yang tetap hidup**: tombol WhatsApp dan formulir kontak di website. Formulir yang hasilnya hanya dikirim ke Gmail sebaiknya juga mencatat data ke tempat lain, misalnya basis data website atau CRM, supaya lead yang masuk selama gangguan tidak hilang. Kami membahas alurnya di artikel [integrasi lead iklan ke CRM](/integrasi-lead-iklan-ke-crm/).

Satu catatan penting: email domain perusahaan tetap milik Anda meskipun Gmail sedang bermasalah. Penjelasan soal record MX dan pilihan layanan ada di artikel [email domain perusahaan](/email-domain-perusahaan/).

## Dokumen yang wajib bisa dibuka tanpa internet

Tentukan sejak sekarang dokumen apa yang harus tetap bisa dibuka saat Drive tidak bisa diakses. Contoh yang biasanya masuk daftar:

- daftar harga dan katalog terbaru untuk sales,
- template penawaran dan kontrak,
- daftar kontak pelanggan aktif dan pemasok,
- prosedur kerja darurat itu sendiri.

Simpan salinannya di lokasi yang bisa diakses saat layanan cloud terganggu, dan tunjuk satu orang yang bertanggung jawab memperbaruinya. Salinan yang tidak pernah diperbarui sama berbahayanya dengan tidak punya salinan, karena harga atau syarat yang dikirim ke pelanggan bisa sudah tidak berlaku.

## Siapa melakukan apa saat gangguan

Rencana cadangan gagal bukan karena teknologinya, tetapi karena tidak ada yang tahu urutannya. Tuliskan alur singkat seperti ini dan bagikan ke kepala divisi:

| Peran | Tugas saat gangguan |
|---|---|
| Admin IT | Cek Status Dashboard dan jaringan kantor, kirim kabar pertama di grup darurat |
| Kepala divisi | Teruskan kabar ke timnya, tentukan pekerjaan yang ditunda dan yang dialihkan |
| Sales dan layanan pelanggan | Pindah ke WhatsApp atau telepon untuk pelanggan yang sedang menunggu jawaban |
| Admin iklan | Cek apakah halaman tujuan iklan dan formulir masih berjalan |

Setelah layanan pulih, lakukan dua hal: cek email dan formulir yang masuk selama gangguan, lalu catat apa yang kurang dari rencana. Lima belas menit evaluasi setelah kejadian biasanya lebih berguna daripada rapat panjang sebelum kejadian.

## Kesalahan yang sering terjadi

- **Semua akun admin hanya bisa masuk lewat Gmail atau aplikasi Google.** Saat gangguan, admin sendiri kesulitan mengecek.
- **Pengumuman gangguan dikirim lewat email.** Orang yang paling perlu membaca justru tidak bisa membukanya.
- **Formulir website hanya mengirim notifikasi ke Gmail.** Lead tetap masuk, tetapi tidak ada yang tahu sampai layanan pulih.
- **Gmail offline baru dicari caranya saat gangguan.** Pengaktifannya bisa butuh waktu sampai 24 jam.

## Pertanyaan yang sering muncul

**Bagaimana tahu Google Workspace down atau hanya internet kantor yang bermasalah?** Buka Status Dashboard di google.com/appsstatus, lalu coba akses dari jaringan lain seperti data seluler. Jika dashboard normal dan layanan bisa dibuka dari jaringan lain, masalahnya kemungkinan ada di jaringan kantor atau penyedia internet.

**Apakah email yang dikirim pelanggan saat Gmail down hilang?** Tidak ada jaminan umum yang bisa kami berikan untuk setiap kasus. Yang bisa Anda lakukan adalah mengecek kotak masuk setelah layanan pulih dan meminta pelanggan penting menghubungi lewat jalur cadangan selama gangguan.

**Apakah perlu pindah dari Google Workspace?** Tidak harus. Gangguan bisa terjadi di layanan mana pun. Yang lebih penting adalah tidak menggantungkan semua jalur komunikasi dan dokumen penting pada satu layanan tanpa cadangan.

## Langkah berikutnya

Minggu ini, cukup tiga langkah: berlangganan RSS Status Dashboard, aktifkan Gmail offline untuk tim yang berhubungan langsung dengan pelanggan, dan buat grup darurat di luar Google. Setelah itu, cek apakah formulir di website Anda mencatat lead di tempat selain email.

Kalau website atau formulir perusahaan Anda masih hanya bergantung pada notifikasi email, lihat [layanan website dan landing page BikininAja](https://bikininaja.com/layanan/website-landing-page) atau baca [pertanyaan yang sering diajukan](https://bikininaja.com/faq).
