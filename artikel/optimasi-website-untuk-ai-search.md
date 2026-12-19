---
judul: Optimasi Website untuk AI Search: Panduan Perusahaan
ringkas: Optimasi website untuk AI search menurut dokumentasi resmi Google dan OpenAI: syarat teknis, robots.txt, llms.txt, dan konten yang mudah dikutip.
slug: optimasi-website-untuk-ai-search
tanggal: 2026-12-25 08:00
kategori: Website
tag: ai overviews, seo, robots.txt, llms.txt, website perusahaan
kata_kunci: optimasi website untuk ai
penulis: BikininAja
status: terbit
---

Optimasi website untuk AI pada dasarnya tetap SEO yang rapi: halaman bisa dirayapi, terindeks, berisi informasi yang jelas dan asli, serta tidak memblokir crawler yang dipakai fitur pencarian AI. Google sendiri menyatakan bahwa fitur seperti AI Overviews dan AI Mode dibangun di atas sistem peringkat dan kualitas Penelusuran yang sama, jadi tidak ada trik khusus yang menggantikan dasar-dasarnya. Yang perlu Anda atur tambahan adalah file robots.txt untuk crawler AI dan beberapa pengaturan di Search Console.

Artikel ini untuk pemilik dan manajer perusahaan B2B yang ingin website perusahaannya ikut muncul ketika calon pembeli bertanya ke mesin pencari atau asisten AI, misalnya "kontraktor gudang di Jawa Timur" atau "pabrik kemasan plastik custom".

## Apa kata Google tentang fitur AI dan website Anda

Menurut [panduan Google tentang fitur AI generatif di Penelusuran](https://developers.google.com/search/docs/appearance/ai-features), ada beberapa poin penting:

- **SEO tetap relevan.** Google menyebut optimasi untuk pencarian AI generatif tetap termasuk SEO. Istilah seperti AEO atau GEO tidak mengubah dasarnya.
- **Syarat teknis.** Halaman harus terindeks dan layak tampil di Penelusuran dengan cuplikan (snippet). Google juga menegaskan bahwa pengindeksan dan penayangan tidak dijamin.
- **Konten yang tidak pasaran.** Google mengutamakan konten dengan keahlian langsung dan sudut pandang asli, bukan ringkasan dari apa yang sudah ada di tempat lain.
- **Akurat dan terbaru.** Periksa kesalahan fakta dan perbarui halaman saat informasinya berubah.
- **Jangan membuat halaman massal.** Membuat halaman untuk setiap variasi pertanyaan demi memanipulasi peringkat bisa melanggar kebijakan spam Google tentang konten berskala besar.
- **Data terstruktur tidak wajib untuk fitur AI**, tetapi tetap berguna untuk hasil kaya (rich results) dan layak dipertahankan.

Untuk perusahaan yang punya lokasi fisik, panduan yang sama menyebut jawaban AI bisa memuat informasi bisnis lokal, dan Google menyarankan Profil Bisnis Google. Langkahnya ada di panduan [cara daftar Google Bisnisku](/cara-daftar-google-bisnisku/).

### Pengaturan di Search Console

Search Console punya pengaturan bernama Search generative AI di menu Settings. Menurut halaman bantuan Search Console tentang kontrol ini, situs disertakan secara bawaan. Kalau Anda memilih mengecualikan situs, tautan dan konten Anda tidak akan muncul di AI Overviews, AI Mode, dan fitur AI generatif di Google Discover. Pengecualian ini tidak memengaruhi pelatihan AI dan tidak mengeluarkan situs dari Penelusuran biasa.

Jadi, kalau tujuan Anda justru ingin muncul, cukup pastikan pengaturan ini tidak diubah ke mode pengecualian.

## Crawler AI dan robots.txt: mana yang perlu dibuka

Banyak website perusahaan memblokir semua bot AI karena khawatir kontennya dipakai melatih model. Masalahnya, pemblokiran yang terlalu luas bisa ikut menutup jalan ke fitur pencarian AI. Kuncinya adalah memahami fungsi tiap crawler.

### Google-Extended

Menurut [dokumentasi resmi Google tentang token Google-Extended](https://developers.google.com/crawling/docs/google-extended), Google-Extended adalah token kontrol untuk mengatur apakah konten yang dirayapi Google dipakai untuk pelatihan dan grounding di produk AI generatif Google di luar Penelusuran. Google menyatakan token ini tidak memengaruhi apakah situs masuk ke Google Search dan tidak dipakai sebagai sinyal peringkat. Untuk AI Overviews dan AI Mode, Google mengarahkan ke kontrol di Search Console yang dibahas di atas.

Google-Extended tidak punya user agent terpisah. Ia hanya dipakai sebagai nama di robots.txt, sedangkan perayapan tetap memakai user agent Google yang biasa.

### Crawler OpenAI

Menurut [dokumentasi OpenAI tentang crawler mereka](https://developers.openai.com/api/docs/bots), ada beberapa bot dengan fungsi berbeda:

| Crawler | Fungsi menurut OpenAI | Dampak jika diblokir |
|---|---|---|
| OAI-SearchBot | Menampilkan website di fitur pencarian ChatGPT | Situs tidak ditampilkan di jawaban pencarian ChatGPT |
| GPTBot | Merayapi konten yang bisa dipakai melatih model | Menandakan konten tidak boleh dipakai untuk pelatihan |
| ChatGPT-User | Membuka halaman saat pengguna meminta | Aturan robots.txt mungkin tidak berlaku karena dipicu pengguna |

OpenAI menyebut setiap pengaturan berdiri sendiri. Anda bisa mengizinkan OAI-SearchBot supaya tampil di pencarian ChatGPT sambil melarang GPTBot. OpenAI juga menyebut perubahan robots.txt bisa butuh sekitar 24 jam untuk diterapkan di sistem mereka.

Contoh robots.txt untuk perusahaan yang ingin tampil di pencarian AI tetapi tidak ingin kontennya dipakai melatih model:

```
User-agent: OAI-SearchBot
Allow: /

User-agent: GPTBot
Disallow: /

User-agent: Google-Extended
Disallow: /
```

Ini contoh ilustrasi. Keputusan membuka atau menutup pelatihan adalah keputusan bisnis Anda, dan nama crawler bisa bertambah. Cek dokumentasi resmi masing-masing penyedia sebelum mengubah file.

## llms.txt: usulan, bukan standar resmi

llms.txt adalah file teks berformat Markdown di alamat /llms.txt yang berisi ringkasan situs dan daftar tautan penting untuk dibaca model bahasa. Menurut situs resmi llms.txt (llmstxt.org), ini adalah usulan (proposal) yang terbuka untuk masukan komunitas, bukan standar yang disepakati semua mesin pencari. Bagian wajibnya hanya judul H1 berisi nama situs, lalu boleh ditambah ringkasan singkat dan daftar tautan.

Penting dicatat: panduan Google tentang fitur AI menyebut Google Search tidak memakai llms.txt. Membuatnya tidak membantu dan tidak merugikan visibilitas di Penelusuran. Jadi anggap llms.txt sebagai pelengkap murah untuk asisten AI lain, bukan prioritas utama.

## Optimasi website untuk AI dari sisi konten

Mesin pencari dan asisten AI perlu memahami siapa Anda, apa yang Anda jual, dan untuk siapa. Website perusahaan B2B sering kalah di sini karena informasinya terlalu umum.

### Halaman Tentang dan kontak yang lengkap

- **Halaman Tentang.** Jelaskan bidang usaha, sejak kapan beroperasi, wilayah layanan, dan jenis klien yang Anda layani. Hindari kalimat promosi tanpa isi.
- **Halaman kontak.** Cantumkan nomor telepon atau WhatsApp kantor, email, alamat atau kota, dan jam operasional. Pastikan sama dengan yang tertulis di Profil Bisnis Google.
- **Identitas yang konsisten.** Nama perusahaan, logo, dan deskripsi singkat sebaiknya sama di website, profil bisnis, dan media sosial.

Struktur halaman perusahaan yang baik dibahas lebih rinci di artikel [website company profile perusahaan](/website-company-profile-perusahaan/).

### Konten yang jelas dan mudah dikutip

- Jawab pertanyaan pembeli secara langsung di awal halaman, lalu jelaskan rinciannya.
- Pakai subjudul yang menggambarkan isi, misalnya "Kapasitas produksi" atau "Area layanan".
- Tulis spesifikasi produk, proses kerja, dan syarat layanan dengan kalimat lengkap, bukan hanya di dalam gambar atau PDF.
- Tambahkan halaman FAQ yang menjawab pertanyaan yang benar-benar sering ditanyakan tim sales.

### Data terstruktur

Walaupun tidak wajib untuk fitur AI, data terstruktur seperti Organization atau LocalBusiness membantu mesin pencari memahami identitas dan konten Anda, sekaligus membuka peluang hasil kaya. Pastikan isinya sesuai dengan yang terlihat di halaman.

## Daftar periksa singkat

1. Halaman penting terindeks di Google. Cek di Search Console.
2. Pengaturan Search generative AI di Search Console tidak dalam mode pengecualian.
3. robots.txt tidak memblokir Googlebot dan OAI-SearchBot untuk halaman publik.
4. Halaman Tentang dan kontak lengkap serta konsisten dengan Profil Bisnis Google.
5. Konten utama berupa teks yang bisa dibaca, bukan hanya gambar.
6. Website cepat dan nyaman di ponsel. Panduannya ada di artikel [cara cek kecepatan website](/cara-cek-kecepatan-website/).

## Kesalahan yang sering terjadi

- **Memblokir semua bot AI sekaligus.** Niatnya melindungi konten, akibatnya situs juga hilang dari pencarian AI.
- **Mengejar trik AEO atau GEO.** Google menyebut konten tidak perlu dipotong-potong atau ditulis ulang khusus untuk AI.
- **Membuat ratusan halaman tipis.** Satu halaman layanan yang lengkap lebih berguna daripada banyak halaman yang isinya mirip.
- **Informasi kontak tidak sama di berbagai tempat.** Ini membingungkan pembeli dan mesin pencari.

## Pertanyaan yang sering muncul

**Apakah memblokir Google-Extended membuat website hilang dari Google?** Tidak. Menurut dokumentasi Google, Google-Extended tidak memengaruhi apakah situs masuk ke Google Search dan bukan sinyal peringkat.

**Apakah llms.txt wajib dibuat?** Tidak. llms.txt masih berupa usulan, dan Google menyatakan Google Search tidak memakainya. Boleh dibuat sebagai pelengkap, tetapi dasar SEO jauh lebih penting.

**Apakah ada jaminan website muncul di AI Overviews atau ChatGPT?** Tidak ada. Google dan OpenAI hanya menjelaskan syarat dan pengaturan. Penayangan tetap ditentukan sistem masing-masing.

## Langkah berikutnya

Buka file robots.txt website Anda hari ini (alamatnya domain Anda ditambah /robots.txt) dan cek apakah ada aturan yang memblokir Googlebot atau OAI-SearchBot. Kalau website belum terindeks sama sekali, mulai dari panduan [cara agar website muncul di Google](/cara-agar-website-muncul-di-google/).

Kalau Anda ingin dibantu merapikan struktur dan konten website perusahaan, lihat [layanan website dan landing page BikininAja](https://bikininaja.com/layanan/website-landing-page).
