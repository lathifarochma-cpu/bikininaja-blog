---
judul: Aksesibilitas Website Perusahaan: Panduan Dasar WCAG
ringkas: Aksesibilitas website membuat situs perusahaan bisa dipakai semua orang. Pelajari prinsip WCAG, hal dasar yang dicek, dan cara cek cepatnya.
slug: aksesibilitas-website-perusahaan
tanggal: 2026-12-27 08:00
kategori: Website
tag: wcag, desain web, ux, website perusahaan, lighthouse
kata_kunci: aksesibilitas website
penulis: BikininAja
status: terbit
---

Aksesibilitas website berarti situs Anda bisa dibaca, dinavigasi, dan dipakai oleh sebanyak mungkin orang, termasuk pengunjung dengan gangguan penglihatan, pendengaran, gerak, atau kognitif. Acuan yang dipakai secara internasional adalah WCAG (Web Content Accessibility Guidelines) dari W3C. Kabar baiknya, sebagian besar perbaikan dasarnya sederhana: kontras warna yang cukup, teks alt pada gambar, navigasi dengan keyboard, label pada formulir, dan teks yang bisa diperbesar.

Artikel ini untuk pemilik dan manajer perusahaan yang ingin memastikan website company profile, katalog produk, atau halaman penawaran mereka tidak menyulitkan calon pembeli.

## Apa itu WCAG dan versi mana yang berlaku

Menurut [halaman ringkasan WCAG dari W3C](https://www.w3.org/WAI/standards-guidelines/wcag/), versi terbaru yang sudah final adalah WCAG 2.2, yang diterbitkan 5 Oktober 2023 dan diperbarui 12 Desember 2024. W3C juga menyebut WCAG 2.2 sudah disetujui sebagai standar ISO, yaitu ISO/IEC 40500:2025.

Beberapa hal penting dari halaman tersebut:

- **WCAG 2.2 kompatibel ke belakang.** Konten yang memenuhi WCAG 2.2 juga memenuhi WCAG 2.1 dan 2.0. Jadi kalau tim Anda masih memakai daftar periksa 2.1, itu tetap berguna.
- **Ada tiga tingkat kepatuhan:** A, AA, dan AAA. Untuk website perusahaan, kami menyarankan tingkat AA sebagai target kerja yang realistis, dengan tingkat A sebagai dasar minimum.
- **WCAG 3 masih draf.** W3C menyebutnya sebagai draf awal W3C Accessibility Guidelines 3.0. Belum perlu dijadikan acuan proyek.

### Empat prinsip dasar

WCAG disusun di atas empat prinsip. Konten harus:

1. **Dapat dipersepsi (perceivable).** Informasi bisa ditangkap lewat lebih dari satu indra, misalnya gambar punya deskripsi teks dan video punya teks.
2. **Dapat dioperasikan (operable).** Semua fungsi bisa dipakai, termasuk tanpa mouse.
3. **Dapat dipahami (understandable).** Bahasa jelas, navigasi konsisten, pesan kesalahan mudah dimengerti.
4. **Tangguh (robust).** Kode cukup rapi sehingga bisa dibaca berbagai peramban dan teknologi bantu seperti pembaca layar.

## Hal dasar aksesibilitas website yang perlu dicek

Anda tidak perlu menghafal semua kriteria WCAG untuk mulai. Lima hal di bawah ini mencakup banyak masalah yang sering ditemukan di website perusahaan.

### 1. Kontras warna teks

Teks abu-abu muda di atas latar putih memang terlihat elegan di layar desainer, tetapi sulit dibaca di ponsel saat siang hari atau oleh orang dengan penglihatan rendah. Menurut [penjelasan W3C tentang kriteria kontras minimum](https://w3.org/WAI/WCAG22/Understanding/contrast-minimum.html), teks biasa perlu rasio kontras minimal 4.5:1, sedangkan teks besar (minimal 18 point, atau 14 point tebal) minimal 3:1. Teks yang menjadi bagian logo tidak terkena syarat ini.

Perhatikan juga teks di atas foto, tombol dengan warna merek yang pucat, dan tulisan kecil di footer.

### 2. Teks alt pada gambar

Teks alt adalah deskripsi singkat gambar yang dibacakan oleh pembaca layar dan muncul bila gambar gagal dimuat. Untuk website perusahaan, ini paling penting pada:

- Foto produk dan proyek, misalnya "Rangka atap baja ringan terpasang di gudang".
- Gambar yang berisi teks, misalnya banner promosi atau infografik.
- Ikon yang berfungsi sebagai tombol.

Gambar yang hanya hiasan sebaiknya diberi alt kosong supaya tidak dibacakan.

### 3. Navigasi dengan keyboard

Coba buka website Anda, lalu tekan tombol Tab berulang kali tanpa menyentuh mouse. Semua menu, tombol, dan kolom formulir harus bisa dicapai, dan harus selalu terlihat elemen mana yang sedang aktif. W3C menyebut penanda ini sebagai fokus keyboard yang terlihat. Menu dropdown yang hanya terbuka saat disorot mouse sering gagal di tes ini.

### 4. Label pada formulir

Formulir permintaan penawaran adalah halaman yang paling berharga bagi perusahaan B2B. Setiap kolom perlu label teks yang jelas di dekatnya, bukan hanya teks contoh di dalam kolom yang hilang saat pengguna mulai mengetik. Kolom wajib juga perlu ditandai sebelum formulir dikirim, bukan baru diberi tahu setelah gagal.

### 5. Ukuran teks yang bisa diperbesar

Menurut penjelasan W3C tentang kriteria ubah ukuran teks (Resize Text), teks perlu bisa diperbesar hingga 200 persen tanpa teknologi bantu dan tanpa kehilangan konten atau fungsi. Cek dengan memperbesar tampilan peramban: apakah teks bertumpuk, terpotong, atau tombol menjadi tidak bisa diklik?

## Cara cek cepat aksesibilitas website

Berikut urutan yang bisa dilakukan tim internal dalam satu sore.

| Langkah | Cara | Yang dicari |
|---|---|---|
| Tes keyboard | Tekan Tab dari atas sampai bawah halaman | Elemen yang terlewat, fokus yang tidak terlihat |
| Tes zoom | Perbesar tampilan peramban sampai 200 persen | Teks terpotong, tata letak rusak |
| Tes kontras | Pakai alat pemeriksa kontras pada pasangan warna utama | Rasio di bawah 4.5:1 untuk teks biasa |
| Tes gambar | Periksa atribut alt pada gambar penting | Alt kosong pada gambar informatif |
| Tes otomatis | Jalankan audit aksesibilitas Lighthouse di Chrome | Daftar masalah yang terdeteksi otomatis |

W3C menyediakan panduan [Easy Checks untuk tinjauan awal aksesibilitas](https://www.w3.org/WAI/test-evaluate/easy-checks/), yang mencakup judul halaman, struktur heading, kontras, fokus keyboard, bahasa halaman, zoom, teks video, dan label formulir. W3C sendiri mengingatkan bahwa pengecekan ini cepat dan tidak menyeluruh. Halaman bisa lolos semua cek ini dan tetap punya hambatan berarti.

### Catatan soal skor Lighthouse

Menurut dokumentasi Chrome tentang skor aksesibilitas Lighthouse, skornya adalah rata-rata berbobot dari audit otomatis, dan setiap audit dinilai lulus atau gagal tanpa nilai sebagian. Audit manual tidak masuk ke skor. Artinya, skor tinggi adalah awal yang baik, bukan bukti situs sudah sepenuhnya aksesibel. Kalau Anda sudah pernah menjalankan Lighthouse untuk kecepatan, langkahnya sama seperti di panduan [cara cek kecepatan website](/cara-cek-kecepatan-website/), cukup lihat kategori aksesibilitas.

## Manfaatnya untuk semua pengunjung

Aksesibilitas sering dianggap hanya untuk penyandang disabilitas. Kenyataannya, perbaikan yang sama membantu banyak pengunjung lain:

- **Manajer pengadaan yang membuka website di ponsel saat di lapangan.** Kontras yang baik dan teks yang bisa diperbesar membantu dibaca di bawah sinar matahari.
- **Pengunjung yang lebih senior.** Ukuran teks yang nyaman dan tombol yang jelas mengurangi salah klik.
- **Pengguna yang mengisi formulir dengan cepat.** Label yang jelas mengurangi formulir gagal kirim.
- **Mesin pencari dan asisten AI.** Struktur heading yang rapi dan teks alt yang deskriptif membantu sistem lain memahami isi halaman. Dasarnya kami bahas di [cara agar website muncul di Google](/cara-agar-website-muncul-di-google/).

Untuk website yang melayani pembeli dari beberapa negara, jangan lupa menandai bahasa halaman dengan benar. Ini juga dibahas di panduan [website multi bahasa untuk perusahaan](/website-multi-bahasa-perusahaan/).

## Kesalahan yang sering terjadi

- **Mengandalkan warna saja.** Misalnya kolom yang salah hanya ditandai merah tanpa pesan teks.
- **Tombol berupa ikon tanpa nama.** Ikon WhatsApp, telepon, atau keranjang tanpa label teks tidak bisa dipahami pembaca layar.
- **Teks penting di dalam gambar.** Spesifikasi produk atau daftar harga yang diunggah sebagai gambar tidak bisa dibaca teknologi bantu, sulit diperbesar, dan tidak terbaca mesin pencari.
- **Pop-up yang tidak bisa ditutup dengan keyboard.** Pengunjung terjebak dan meninggalkan halaman.
- **Mengejar skor, bukan pengalaman.** Lulus audit otomatis tetapi tetap sulit dipakai saat dites manual.

## Pertanyaan yang sering muncul

**Apakah website perusahaan wajib memenuhi WCAG?** Kewajibannya tergantung negara, sektor, dan kontrak. Untuk kepastian hukum di bisnis Anda, konsultasikan dengan konsultan hukum. Terlepas dari itu, WCAG tetap acuan praktis yang baik untuk kualitas website.

**Tingkat WCAG mana yang sebaiknya dijadikan target?** Kami menyarankan tingkat AA sebagai target kerja. Tingkat A adalah dasar minimum, sedangkan AAA adalah tingkat paling ketat.

**Apakah skor Lighthouse 100 berarti website sudah aksesibel?** Belum tentu. Skor itu hanya menghitung audit otomatis, sedangkan banyak hal seperti urutan fokus dan kejelasan teks alt tetap perlu dicek manual.

## Langkah berikutnya

Lakukan tes keyboard hari ini pada halaman formulir penawaran Anda: tekan Tab dari atas sampai tombol kirim, dan catat setiap elemen yang terlewat atau fokusnya tidak terlihat. Itu biasanya titik perbaikan paling berdampak.

Kalau Anda sedang menyiapkan website baru atau merombak yang lama, baca panduan [website company profile perusahaan](/website-company-profile-perusahaan/) atau lihat layanan [website dan landing page BikininAja](https://bikininaja.com/layanan/website-landing-page).
