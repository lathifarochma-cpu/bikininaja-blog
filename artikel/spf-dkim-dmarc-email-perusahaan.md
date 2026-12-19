---
judul: SPF DKIM DMARC: Agar Email Perusahaan Tidak Masuk Spam
ringkas: SPF DKIM DMARC menentukan apakah email perusahaan dipercaya Gmail. Pahami artinya, persyaratan pengirim Google, dan cara menerapkannya bertahap.
slug: spf-dkim-dmarc-email-perusahaan
tanggal: 2026-12-21 08:00
kategori: Website
tag: email perusahaan, deliverability, google workspace, gmail, keamanan domain
kata_kunci: spf dkim dmarc
penulis: BikininAja
status: terbit
---

Kalau penawaran, invoice, atau balasan tim sales sering mendarat di folder spam klien, salah satu penyebab yang paling sering adalah domain email perusahaan belum memasang SPF DKIM DMARC dengan benar. Ketiganya adalah catatan DNS yang membuktikan bahwa email memang dikirim oleh server yang berhak memakai domain Anda. Tanpa bukti itu, penyedia email seperti Gmail bisa menandai email sebagai spam atau menolaknya.

Artikel ini untuk pemilik dan manajer perusahaan yang memakai email dengan domain sendiri (misalnya nama@perusahaananda.co.id), baik lewat Google Workspace maupun layanan lain. Anda tidak perlu menjadi orang IT untuk memahami isinya, tetapi penerapannya sebaiknya dikerjakan bersama orang yang memegang akses DNS.

## Mengapa email perusahaan masuk spam

Penerima email tidak bisa langsung tahu apakah email dari domain Anda benar-benar dikirim oleh Anda atau oleh pihak yang memalsukan alamat. Karena itu penyedia email memeriksa beberapa hal sebelum menaruh email di kotak masuk:

- Apakah server pengirim terdaftar sebagai pengirim resmi domain itu.
- Apakah isi email ditandatangani secara digital dan tidak diubah di tengah jalan.
- Apakah pemilik domain sudah memberi instruksi tentang email yang gagal pemeriksaan.
- Seberapa sering penerima melaporkan email dari domain itu sebagai spam.

Masalah yang umum terjadi di perusahaan: email dikirim dari beberapa sistem sekaligus, misalnya Google Workspace untuk email harian, formulir website, aplikasi invoice, dan alat email marketing. Kalau hanya sebagian sistem yang terdaftar, email dari sistem lain mudah dicurigai.

## Arti SPF, DKIM, dan DMARC

### SPF

SPF (Sender Policy Framework) adalah catatan TXT di DNS yang berisi daftar server atau layanan yang boleh mengirim email atas nama domain Anda. Menurut panduan Google Workspace, kalau Google Workspace satu-satunya pengirim, catatannya berbunyi `v=spf1 include:_spf.google.com ~all`. Setiap layanan pihak ketiga yang mengirim email untuk domain Anda perlu ditambahkan sebagai tag `include:` atau alamat IP. Google juga menyebut satu catatan SPF bisa memuat hingga 10 tag `include:`, dan subdomain memerlukan catatan sendiri.

### DKIM

DKIM (DomainKeys Identified Mail) menambahkan tanda tangan digital pada setiap email. Server penerima mencocokkan tanda tangan itu dengan kunci publik yang Anda pasang di DNS. Kalau cocok, berarti email asli dan tidak diubah. Di Google Workspace, kuncinya dibuat di Admin console lewat menu Gmail, lalu **Authenticate email**. Menurut [panduan menyiapkan DKIM di Google Workspace](https://knowledge.workspace.google.com/admin/security/set-up-dkim), pilih kunci 2048-bit bila penyedia domain Anda mendukungnya, dan pasang catatan TXT dengan host seperti `google._domainkey`.

### DMARC

DMARC adalah kebijakan yang memberi tahu server penerima apa yang harus dilakukan terhadap email dari domain Anda yang gagal pemeriksaan SPF atau DKIM. Catatannya dipasang sebagai TXT di `_dmarc.domainanda.com`. Ada tiga pilihan kebijakan:

| Kebijakan | Yang terjadi pada email yang gagal |
|---|---|
| `p=none` | Tetap dikirim, hanya dicatat dalam laporan |
| `p=quarantine` | Dimasukkan ke folder spam penerima |
| `p=reject` | Ditolak, biasanya pengirim menerima pesan gagal kirim |

DMARC juga bisa mengirim laporan ringkasan lewat tag `rua`. Google menyarankan tag ini selalu diisi dan diarahkan ke kotak surat atau grup khusus, karena volume laporannya bisa besar.

## Persyaratan pengirim Gmail yang perlu diketahui

Menurut halaman [persyaratan pengirim email dari Google](https://support.google.com/mail/answer/81126?hl=en), sejak 1 Februari 2024 semua pengirim ke akun Gmail wajib memenuhi beberapa syarat, antara lain:

- Memasang SPF atau DKIM untuk domain pengirim.
- Memakai kunci DKIM minimal 1024-bit untuk pengiriman ke akun Gmail pribadi, dengan 2048-bit disarankan.
- Punya catatan DNS maju dan balik (PTR) yang valid untuk domain atau IP pengirim.
- Memakai koneksi TLS saat mengirim email.
- Menjaga tingkat spam yang tercatat di Postmaster Tools di bawah 0,3%.

Pengirim massal, yaitu yang mengirim lebih dari 5.000 email per hari ke akun Gmail, punya syarat tambahan:

- Wajib memasang SPF dan DKIM sekaligus, bukan salah satu.
- Wajib punya catatan DMARC. Kebijakannya boleh `p=none`.
- Domain di header From harus selaras dengan domain SPF atau domain DKIM.
- Email marketing dan email langganan harus mendukung berhenti berlangganan sekali klik, plus tautan berhenti berlangganan yang terlihat di isi email.

Google juga menyebut email yang tidak terautentikasi bisa ditandai spam atau ditolak dengan kode galat 5.7.26.

Perusahaan B2B jarang mengirim 5.000 email per hari dari email kantor biasa. Namun kalau Anda memakai alat email marketing atau sistem notifikasi dengan domain yang sama, volumenya bisa terkumpul. Lebih aman menyiapkan ketiganya sejak awal.

## Cara cek SPF DKIM DMARC di email perusahaan

Sebelum mengubah apa pun, lihat dulu kondisi sekarang:

1. **Kirim email uji ke akun Gmail lain**, bukan ke diri sendiri. Panduan DKIM Google menyebut mengirim ke diri sendiri tidak cukup untuk memastikan penyiapan. Di penerima, buka header lengkap pesan dan cari baris Authentication-Results. Yang dicari adalah hasil pass untuk SPF, DKIM, dan DMARC.
2. **Cek di aplikasi Gmail Android.** Menurut bantuan Gmail, buka email, ketuk View details lalu View security details. Email terautentikasi menampilkan Mailed by atau Signed by dengan nama domain pengirim.
3. **Pakai Postmaster Tools.** Dasbor Authentication di Google Postmaster Tools menampilkan informasi autentikasi SPF dan DKIM, dan dasbor Spam Rate menampilkan laporan spam dari pengguna.
4. **Daftar semua sistem yang mengirim email atas nama domain Anda.** Email kantor, formulir website, CRM, aplikasi akuntansi, alat email marketing, dan sistem tiket. Setiap sistem ini perlu tercakup di SPF dan sebaiknya punya DKIM sendiri.

Kalau website perusahaan Anda mengirim notifikasi formulir dari domain yang sama, pastikan sistem itu juga terdaftar. Ini sering terlewat saat website dibuat ulang, seperti yang kami bahas di panduan [website company profile perusahaan](/website-company-profile-perusahaan/).

## Langkah bertahap dari p=none ke quarantine atau reject

Kesalahan paling berbahaya adalah langsung memasang `p=reject` tanpa memantau. Kalau ada sistem resmi yang belum terdaftar, email penting dari sistem itu bisa ditolak tanpa ada yang sadar. Google merekomendasikan [peluncuran DMARC secara bertahap](https://knowledge.workspace.google.com/admin/security/recommended-dmarc-rollout?hl=en), kurang lebih seperti ini:

1. **Pasang SPF dan DKIM lebih dulu.** Google menyarankan jeda minimal 48 jam sebelum memasang DMARC. SPF dan DKIM sendiri bisa memerlukan hingga 48 jam untuk mulai bekerja.
2. **Mulai dengan `p=none`.** Contoh dari Google: `v=DMARC1; p=none; rua=mailto:dmarc@example.com`. Biarkan sekitar satu minggu dan baca laporan DMARC setiap hari. Email tetap terkirim seperti biasa.
3. **Perbaiki sumber yang gagal.** Dari laporan, cari layanan resmi yang belum lolos SPF atau DKIM, lalu tambahkan atau aktifkan autentikasinya.
4. **Naik ke `quarantine` untuk sebagian kecil email.** Contoh dari Google: `v=DMARC1; p=quarantine; pct=5; rua=mailto:dmarc@example.com`. Google menyebut organisasi kecil bisa mulai dari persentase lebih tinggi, misalnya 10%, dan organisasi besar dari persentase lebih kecil, misalnya 1%.
5. **Naikkan `pct` perlahan sampai 100%.** Pantau laporan di setiap tahap.
6. **Pertimbangkan `reject`.** Google mengingatkan bahwa dengan `reject`, email yang gagal tidak pernah terkirim. Pilih ini hanya setelah yakin semua pengirim resmi sudah lolos.

### Kesalahan yang sering terjadi

- **Catatan SPF diubah vendor tanpa koordinasi.** Vendor baru menambahkan layanannya sendiri dan tanpa sengaja menghapus pengirim lain. Simpan catatan perubahan DNS.
- **Lupa mendaftarkan alat pihak ketiga.** Email dari CRM atau alat marketing gagal SPF dan DKIM.
- **Gateway atau sistem yang mengubah isi email**, misalnya menambahkan footer. Google menyebut hal seperti ini bisa merusak DKIM.
- **Laporan DMARC dikirim ke kotak surat pribadi** lalu tidak pernah dibaca.
- **Tidak ada yang memegang akses DNS.** Akun domain dipegang vendor lama, sehingga perubahan kecil memakan waktu berminggu-minggu.

Memasang SPF DKIM DMARC tidak menjamin email selalu masuk kotak masuk, karena isi email dan keluhan penerima tetap dinilai. Tetapi tanpa ketiganya, email perusahaan mulai dari posisi yang lebih lemah.

## Pertanyaan yang sering muncul

**Apakah perusahaan kecil yang hanya kirim email biasa perlu DMARC?** Menurut persyaratan Google, DMARC wajib untuk pengirim lebih dari 5.000 email per hari, sedangkan semua pengirim wajib SPF atau DKIM. Namun Google Workspace merekomendasikan DMARC selalu dipasang, karena membantu melindungi domain dari pemalsuan.

**Berapa lama sampai perubahan DNS berlaku?** Panduan Google menyebut SPF dan DKIM bisa memerlukan hingga 48 jam untuk mulai bekerja, dan menyarankan jeda minimal 48 jam setelah itu sebelum memasang DMARC.

**Apakah langsung pakai p=reject lebih aman?** Tidak disarankan. Google merekomendasikan mulai dari `p=none`, memantau laporan sekitar satu minggu, lalu naik bertahap. Langsung `reject` berisiko menolak email resmi dari sistem yang belum terdaftar.

## Langkah berikutnya

Minggu ini, buat daftar semua sistem yang mengirim email memakai domain perusahaan Anda, lalu kirim satu email uji dari masing-masing ke akun Gmail lain dan catat hasil SPF, DKIM, dan DMARC-nya. Daftar itu menjadi dasar perbaikan DNS.

Kalau website atau formulir perusahaan Anda sekalian perlu dirapikan, lihat layanan [website dan landing page BikininAja](https://bikininaja.com/layanan/website-landing-page) atau hubungi kami lewat [halaman kontak](https://bikininaja.com/kontak).
