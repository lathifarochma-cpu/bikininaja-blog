---
judul: Cloudflare untuk Website Perusahaan: Fungsi dan Cara Pakai
ringkas: Cloudflare bisa mengelola DNS, mempercepat, dan melindungi website perusahaan. Pahami fungsinya, cara menyambungkan domain, dan jebakan mode Flexible.
slug: cloudflare-untuk-website-perusahaan
tanggal: 2026-12-29 08:00
kategori: Website
tag: dns, ssl, keamanan website, ddos, website perusahaan
kata_kunci: cloudflare
penulis: BikininAja
status: terbit
---

Cloudflare adalah layanan yang duduk di antara pengunjung dan server website Anda. Setelah domain disambungkan, layanan ini bisa mengelola DNS, menyimpan salinan konten agar halaman lebih cepat dimuat, memasang enkripsi HTTPS, dan menyaring lalu lintas berbahaya seperti serangan DDoS. Untuk website perusahaan, manfaatnya besar, asalkan pengaturannya benar, terutama mode enkripsi SSL/TLS dan siapa yang memegang akunnya.

Artikel ini untuk pemilik dan manajer perusahaan yang website-nya dikelola vendor atau tim IT kecil, dan ingin paham apa yang sebenarnya terjadi ketika seseorang berkata "domainnya sudah dipindah ke Cloudflare".

## Apa yang dilakukan Cloudflare untuk website Anda

Fungsinya bisa dibagi menjadi lima bagian. Tidak semua perusahaan memakai kelimanya, tetapi penting tahu mana yang aktif.

### 1. DNS: buku alamat domain

DNS menerjemahkan nama domain menjadi alamat server. Dengan pengaturan penuh (full setup), layanan ini menjadi pengelola DNS domain Anda. Semua catatan seperti alamat website, `www`, dan catatan email (MX, SPF, DKIM, DMARC) diatur dari dasbornya.

### 2. Proxy dan CDN: oranye atau abu-abu

Setiap catatan DNS punya status proxy. Menurut [dokumentasi Cloudflare tentang status proxy](https://developers.cloudflare.com/dns/proxy-status/), catatan yang di-proxy (ikon awan oranye) berarti layanan ini berada di antara pengunjung dan server, sehingga bisa mengoptimalkan, menyimpan cache, dan melindungi permintaan ke website. Catatan DNS-only (awan abu-abu) langsung menjawab dengan alamat IP server asli.

Hal penting dari halaman yang sama:

- Hanya catatan A, AAAA, dan CNAME yang bisa di-proxy. Catatan lain seperti MX dan TXT selalu DNS-only.
- Untuk catatan web yang DNS-only, alamat IP server asli terlihat oleh siapa pun yang menanyakannya, sehingga server bisa jadi sasaran serangan.
- Dokumentasinya menyarankan tidak mem-proxy catatan untuk email atau verifikasi pihak ketiga.

### 3. SSL/TLS: gembok HTTPS dan mode enkripsi

Layanan ini bisa memberi HTTPS untuk pengunjung. Yang sering terlewat adalah koneksi kedua: dari jaringan proxy ke server Anda. Bagian ini diatur oleh mode enkripsi.

### 4. Perlindungan DDoS

Menurut dokumentasi resminya, perlindungan DDoS diberikan untuk semua pelanggan di semua paket, tanpa batas pemakaian, pada lapisan 3, 4, dan 7. Perlindungan ini bekerja otomatis untuk lalu lintas yang melewati jaringannya, artinya catatan yang di-proxy.

### 5. WAF: penyaring permintaan

WAF (Web Application Firewall) memeriksa permintaan yang masuk dan menyaring lalu lintas yang tidak diinginkan berdasarkan kumpulan aturan. Menurut dokumentasi WAF-nya, paket gratis mendapat Free Managed Ruleset, aturan khusus (custom rules), dan satu aturan pembatasan laju (rate limiting). Managed rules versi lengkap tersedia di paket berbayar.

## Mode enkripsi SSL/TLS dan jebakan mode Flexible

Berikut ringkasan mode enkripsi berdasarkan [dokumentasi resmi tentang mode enkripsi SSL/TLS](https://developers.cloudflare.com/ssl/origin-configuration/ssl-modes/):

| Mode | Pengunjung ke proxy | Proxy ke server | Syarat sertifikat di server |
|---|---|---|---|
| Off | Tidak terenkripsi | Tidak terenkripsi | Tidak ada |
| Flexible | HTTPS | HTTP (tidak terenkripsi) | Tidak perlu |
| Full | Mengikuti pengunjung | HTTPS tanpa validasi sertifikat | Boleh sertifikat yang tidak valid |
| Full (strict) | Mengikuti pengunjung | HTTPS dengan validasi sertifikat | Harus valid |

Ada juga pengaturan Automatic SSL/TLS yang menjadi bawaan. Menurut halaman yang sama, pengaturan ini tidak akan menurunkan mode Anda ke mode yang kurang aman, dan Anda tetap wajib menjaga sertifikat di server tetap valid.

### Kenapa mode Flexible sering jadi masalah

Mode Flexible terlihat aman karena pengunjung melihat gembok HTTPS. Padahal, koneksi dari proxy ke server memakai HTTP biasa. Dokumentasi resmi tentang mode Flexible menyebut dua peringatan:

- **Pengalihan berulang (redirect loop).** Kalau server sudah memaksa HTTPS dengan mengalihkan HTTP ke HTTPS, jangan pakai Flexible. Proxy datang lewat HTTP, server mengalihkan ke HTTPS, dan seterusnya, sampai website tidak bisa dibuka.
- **Data sensitif.** Dokumentasinya menyarankan tidak memakai Flexible untuk aplikasi yang memuat informasi sensitif, seperti data pribadi atau halaman login. Gunakan Full atau Full (strict).

Untuk website perusahaan yang punya formulir kontak, halaman login, atau dasbor pelanggan, sasaran yang wajar adalah Full (strict) dengan sertifikat valid di server.

## Cara menyambungkan domain ke Cloudflare

Langkah berikut merangkum panduan pengaturan penuh (full setup) di dokumentasi resminya:

1. **Tambahkan domain.** Masuk ke dasbor, pilih tambah domain, masukkan domain utama (misalnya `namaperusahaan.co.id`), lalu pilih paket.
2. **Periksa catatan DNS.** Sistem bisa memindai catatan yang ada, tetapi pemindaian bisa melewatkan sebagian. Periksa manual catatan domain utama, `www`, subdomain lain, dan semua catatan email.
3. **Matikan DNSSEC di registrar bila aktif.** Dokumentasinya memperingatkan bahwa mengganti nameserver saat DNSSEC aktif bisa membuat domain tidak bisa diakses.
4. **Ganti nameserver di registrar.** Hapus nameserver lama dan masukkan dua nameserver baru yang diberikan. Salin persis, karena salah ketik membuat DNS tidak berfungsi.
5. **Tunggu aktivasi.** Menurut dokumentasi tersebut, registrar bisa membutuhkan hingga 24 jam untuk memperbarui nameserver. Status domain berubah menjadi Active dan Anda menerima email.
6. **Aktifkan lagi DNSSEC** dari dasbor setelah domain aktif.
7. **Atur mode SSL/TLS** dan pastikan website, formulir, dan email tetap berjalan.

Kalau email perusahaan ikut memakai domain yang sama, langkah kedua adalah yang paling menentukan. Catatan MX yang terlewat bisa membuat email masuk berhenti tanpa ada yang sadar.

## Siapa yang seharusnya memegang akunnya

Ini bagian yang jarang dibahas, tetapi paling sering menimbulkan masalah. Setelah nameserver pindah, siapa pun yang memegang akun tersebut memegang kendali atas website dan email perusahaan Anda.

Menurut dokumentasi resmi tentang pengelolaan anggota akun, pengelolaan anggota membutuhkan peran Super Administrator. Anggota lain diundang lewat email dengan kebijakan izin tertentu, dan aksesnya bisa dicabut kapan saja.

Praktik yang kami sarankan:

- **Akun atas nama perusahaan**, memakai email perusahaan yang dipegang pengurus, bukan email pribadi vendor atau mantan karyawan.
- **Lebih dari satu Super Administrator** dari pihak perusahaan, supaya akses tidak hilang ketika satu orang keluar.
- **Vendor diundang sebagai anggota**, bukan sebagai pemilik akun. Ketika kerja sama selesai, cukup cabut aksesnya.
- **Catat akses registrar domain** di tempat yang sama dengan akses DNS, karena keduanya saling terkait.

Prinsip yang sama berlaku untuk aset digital lain. Kami membahasnya juga di artikel [website company profile perusahaan](/website-company-profile-perusahaan/).

## Kesalahan yang sering terjadi

- **Memakai mode Flexible untuk website dengan formulir atau login.** Pengunjung melihat gembok, tetapi koneksi ke server tidak terenkripsi.
- **Redirect loop setelah pindah.** Biasanya karena mode Flexible bertemu server yang sudah memaksa HTTPS.
- **Catatan email ikut di-proxy atau terlewat.** Email masuk berhenti atau masuk spam.
- **Mengganti nameserver saat DNSSEC aktif.** Domain bisa tidak bisa diakses.
- **Akun atas nama pribadi vendor.** Perusahaan kesulitan mengubah DNS ketika vendor sulit dihubungi.
- **Mengira CDN otomatis mempercepat segalanya.** Cache membantu, tetapi website yang berat tetap perlu dioptimalkan. Cara mengukurnya ada di panduan [cara cek kecepatan website](/cara-cek-kecepatan-website/).

## Daftar periksa singkat

- [ ] Akun memakai email perusahaan
- [ ] Minimal dua orang dari perusahaan punya akses Super Administrator
- [ ] Catatan email (MX, SPF, DKIM, DMARC) lengkap dan DNS-only
- [ ] Catatan website di-proxy (awan oranye)
- [ ] Mode SSL/TLS Full (strict) dengan sertifikat valid di server
- [ ] Tidak ada redirect loop di halaman utama dan formulir

## Pertanyaan yang sering muncul

**Apakah Cloudflare gratis?** Ada paket gratis. Menurut dokumentasinya, perlindungan DDoS tersedia di semua paket, sedangkan sebagian fitur WAF seperti managed rules lengkap hanya ada di paket berbayar.

**Apakah layanan ini membuat website kebal serangan?** Tidak ada layanan yang menjamin website kebal. Lapisan proxy menambah lapisan perlindungan, tetapi server, plugin, dan kata sandi admin tetap harus dijaga.

**Apakah email perusahaan terganggu saat pindah DNS?** Tidak, selama catatan MX, SPF, DKIM, dan DMARC disalin lengkap sebelum nameserver diganti. Periksa catatan ini satu per satu, jangan hanya mengandalkan pemindaian otomatis.

## Langkah berikutnya

Buka dasbor Cloudflare perusahaan Anda hari ini dan cek dua hal: mode SSL/TLS yang aktif, dan siapa saja yang tercantum di halaman Members. Kalau ternyata tidak ada yang tahu siapa pemegang akunnya, itu prioritas pertama.

Kalau Anda ingin website perusahaan dibangun atau dirapikan dengan pengaturan domain yang jelas sejak awal, lihat layanan [website dan landing page BikininAja](https://bikininaja.com/layanan/website-landing-page).
