---
judul: Lookalike Audience Meta: Cara Kerja dan Sumber yang Tepat
ringkas: Lookalike audience Meta mencari orang yang mirip pelanggan terbaik Anda. Pelajari syarat sumber, pilihan persentase, dan hubungannya dengan Advantage+.
slug: lookalike-audience-meta
tanggal: 2026-12-23 15:00
kategori: Iklan
tag: meta ads, audiens serupa, advantage+ audience, custom audience, meta pixel
kata_kunci: lookalike audience meta
penulis: BikininAja
status: terbit
---

Lookalike audience Meta, atau audiens serupa, adalah audiens yang dibuat Meta dengan mencari orang yang karakteristiknya mirip dengan sebuah audiens sumber, misalnya daftar pelanggan atau pengunjung website Anda. Kualitas sumber jauh lebih menentukan daripada jumlahnya: sumber yang berisi pelanggan bernilai tinggi biasanya memberi sinyal yang lebih jelas daripada daftar besar yang campur aduk. Saat ini, lookalike juga semakin sering berperan sebagai saran untuk Advantage+ audience, bukan batas yang kaku.

Artikel ini untuk perusahaan yang beriklan di Facebook dan Instagram dan ingin memakai data pelanggan atau pengunjung untuk menjangkau calon pembeli baru.

## Cara kerja lookalike audience Meta

Alurnya:

1. Anda menyiapkan audiens sumber, biasanya berupa Custom Audience. Contohnya daftar pelanggan dari CRM, pengunjung halaman tertentu di website, atau orang yang mengisi formulir prospek.
2. Meta mencari pola yang sama di antara anggota sumber.
3. Meta membuat audiens baru berisi orang yang mirip dengan pola tersebut di lokasi yang Anda pilih.
4. Audiens itu dipakai di set iklan.

Menurut [dokumentasi Marketing API Meta tentang lookalike audiences](https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/guides/lookalike-audiences), audiens sumber harus berisi minimal 100 anggota. Untuk lookalike berbasis konversi, dokumentasi itu menyebut minimal 100 konversi unik dan merekomendasikan 200 atau lebih.

## Ukuran persentase: sempit atau luas

Saat membuat lookalike, Anda memilih seberapa mirip audiens baru dengan sumbernya, dalam bentuk persentase dari populasi di lokasi yang dipilih. Angka kecil berarti audiens lebih sempit dan lebih mirip sumber. Angka besar berarti audiens lebih luas, tetapi kemiripannya lebih longgar.

Di dokumentasi Marketing API, rasio ini bisa diatur dari 1% sampai 20% dengan kenaikan 1%. Pilihan yang tampil di Ads Manager bisa berbeda, jadi ikuti yang tersedia di akun Anda.

| Pilihan | Karakter | Kapan dipakai |
|---|---|---|
| Persentase kecil | Paling mirip sumber, jangkauan terbatas | Sumber berkualitas tinggi, anggaran terbatas |
| Persentase menengah | Seimbang | Pengujian awal |
| Persentase besar | Jangkauan luas, kemiripan longgar | Anggaran besar atau pasar yang luas |

Untuk B2B yang target pasarnya sempit, misalnya manajer pengadaan di industri tertentu, audiens yang terlalu luas bisa membuang anggaran. Sebaliknya, audiens yang terlalu sempit bisa membuat iklan sulit ditayangkan. Uji beberapa pilihan dan bandingkan kualitas prospeknya, bukan hanya biaya per klik.

## Kualitas sumber lebih penting dari jumlah

Lookalike meniru sumbernya. Kalau sumbernya campur aduk, hasilnya juga campur aduk. Beberapa contoh perbandingan:

| Sumber | Sinyal yang diberikan |
|---|---|
| Semua pengunjung website | Luas, termasuk pencari kerja, pesaing, dan pengunjung tidak sengaja |
| Pengunjung halaman layanan atau produk | Lebih dekat ke minat beli |
| Semua orang yang mengisi formulir | Campuran prospek berkualitas dan tidak |
| Pelanggan yang sudah membeli | Sinyal paling jelas tentang siapa yang benar-benar membeli |
| Pelanggan dengan nilai transaksi tertinggi | Paling relevan kalau tujuan Anda pembeli besar |

Tips menyiapkan sumber:

- **Pilih segmen yang paling bermakna**, misalnya pelanggan yang sudah menandatangani kontrak, bukan semua kontak di CRM.
- **Bersihkan data.** Hapus kontak ganda, karyawan internal, dan data uji.
- **Perbarui secara berkala.** Daftar pelanggan dua tahun lalu mungkin tidak mewakili pembeli sekarang.
- **Pastikan dasar penggunaan datanya jelas.** Mengunggah data pelanggan ke platform iklan menyentuh aturan perlindungan data. Lihat pembahasan [UU PDP untuk website perusahaan](/uu-pdp-untuk-website-perusahaan/) dan konsultasikan dengan konsultan hukum untuk keputusan.

Untuk sumber berbasis pengunjung website atau konversi, Meta Pixel harus terpasang dengan benar. Panduannya ada di artikel [cara pasang Meta Pixel](/cara-pasang-meta-pixel/). Kalau sebagian data hilang karena pemblokir iklan atau browser, [Conversions API Meta](/conversions-api-meta/) membantu mengirim data dari server.

## Hubungannya dengan Advantage+ audience

Meta kini mendorong pengiklan memakai Advantage+ audience. Menurut [halaman Meta tentang Advantage+ audience](https://www.facebook.com/business/ads/meta-advantage-plus/audience), Anda bisa memberi saran audiens, termasuk custom audiences dan lookalike audiences. Sistem akan memprioritaskan orang yang cocok dengan saran itu terlebih dahulu sebelum mencari lebih luas, dan bisa menayangkan iklan ke audiens lain bila itu kemungkinan membantu kinerja.

Artinya, lookalike tidak lagi selalu berfungsi sebagai batas yang ketat. Dokumentasi Marketing API Meta juga menyebut bahwa mulai Marketing API v23.0, pengaturan Advantage+ audience otomatis aktif atau harus ditentukan secara eksplisit saat membuat set iklan baru.

Yang masih bisa Anda kunci, menurut halaman Advantage+ audience tersebut, antara lain pengecualian custom audiences, usia minimum, dan bahasa. Halaman itu menyebut Anda bisa menetapkan kriteria ketat yang tidak boleh dilampaui sistem, berdasarkan batasan bisnis Anda.

Contoh penerapan untuk B2B:

- Masukkan lookalike dari pelanggan terbaik sebagai saran audiens.
- Kecualikan pelanggan aktif dan prospek yang sudah masuk, supaya anggaran fokus ke orang baru.
- Pantau kualitas prospek. Kalau sistem melebar ke audiens yang tidak relevan, perbaiki sinyal konversi, misalnya dengan mengirim data prospek berkualitas, bukan semua pengisian formulir.

## Batasan yang perlu diketahui

Beberapa catatan dari dokumentasi Marketing API Meta tentang lookalike:

- Lookalike yang dipakai di set iklan diperbarui setiap 3 hari.
- Lookalike yang tidak dipakai di iklan aktif selama 90 hari menjadi tidak aktif.
- Sejak 2 September 2025, audiens yang mengisyaratkan kondisi kesehatan atau status keuangan ditandai dan diblokir dari kampanye, dan sumber yang ditandai akan menghalangi pembuatan lookalike.
- Lokasi untuk lookalike kini diatur di tiap set iklan, bukan saat membuat lookalike, untuk pembuatan lewat Marketing API versi terbaru.

## Kesalahan yang sering terjadi

- **Memakai semua pengunjung sebagai sumber**, lalu heran prospeknya tidak relevan.
- **Sumber terlalu kecil atau kualitas datanya buruk**, misalnya banyak email yang salah ketik.
- **Tidak mengecualikan pelanggan lama**, sehingga anggaran habis untuk orang yang sudah membeli.
- **Menilai dari biaya per prospek saja.** Prospek murah belum tentu menjadi penjualan.
- **Tidak memperbarui sumber**, sehingga lookalike meniru profil pembeli yang sudah usang.

## Pertanyaan yang sering muncul

**Berapa minimal ukuran sumber lookalike audience Meta?** Menurut dokumentasi Marketing API Meta, audiens sumber harus berisi minimal 100 anggota. Untuk lookalike berbasis konversi, Meta merekomendasikan 200 konversi atau lebih.

**Apakah lookalike masih berguna kalau sudah memakai Advantage+ audience?** Masih, sebagai saran audiens. Menurut halaman Meta, sistem memprioritaskan orang yang cocok dengan saran sebelum mencari lebih luas.

**Sumber apa yang paling baik untuk perusahaan B2B?** Umumnya daftar pelanggan yang sudah membeli atau prospek yang lolos kualifikasi, karena sinyalnya paling dekat dengan pembeli sebenarnya.

## Langkah berikutnya

Buka CRM Anda dan buat satu daftar berisi pelanggan yang benar-benar sudah membeli dalam setahun terakhir. Bersihkan datanya, lalu jadikan itu kandidat sumber lookalike pertama Anda.

Kalau Anda ingin dibantu menyusun audiens dan kampanye Meta yang terhubung ke data penjualan, lihat [jasa iklan BikininAja](https://bikininaja.com/jasa-iklan) atau [hubungi kami](https://bikininaja.com/kontak).
