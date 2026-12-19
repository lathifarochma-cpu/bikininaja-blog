---
judul: Cara Menghitung Cost per Lead dan Kapan Angkanya Menyesatkan
ringkas: Cost per lead adalah biaya iklan dibagi jumlah prospek. Pelajari rumusnya, bedanya dengan biaya per prospek berkualitas dan per penjualan, dan data CRM.
slug: menghitung-cost-per-lead
tanggal: 2026-12-30 17:00
kategori: Iklan
tag: google ads, meta ads, cpl, crm, b2b
kata_kunci: cost per lead
penulis: BikininAja
status: terbit
---

Cost per lead (CPL) adalah total biaya iklan dibagi jumlah prospek yang dihasilkan dalam periode yang sama. Sebagai contoh ilustrasi, biaya Rp10.000.000 yang menghasilkan 100 prospek berarti CPL Rp100.000. Angka ini berguna untuk membandingkan kampanye, tetapi di B2B CPL saja tidak cukup. Anda juga perlu menghitung biaya per prospek berkualitas dan biaya per penjualan, karena CPL murah bisa saja berasal dari prospek yang tidak pernah membeli.

Angka dalam artikel ini adalah contoh ilustrasi, bukan data dari akun mana pun.

## Rumus dasar cost per lead

Rumusnya:

**CPL = total biaya iklan ÷ jumlah prospek**

Yang dihitung sebagai prospek harus jelas sejak awal. Misalnya formulir permintaan penawaran yang terisi, panggilan telepon dari iklan dengan durasi tertentu, atau chat WhatsApp pertama dari iklan.

### Istilah resmi di Google Ads dan Meta

Platform iklan tidak selalu memakai istilah CPL. Mereka memakai istilah yang lebih umum:

- **Google Ads.** Menurut [definisi Average CPA di bantuan Google Ads](https://support.google.com/google-ads/answer/6396841?hl=en), Average CPA adalah rata-rata biaya yang ditagihkan untuk satu konversi dari iklan Anda, dihitung dari total biaya konversi dibagi jumlah konversi. Di laporan, kolomnya juga muncul sebagai Cost / conv. Menurut [halaman bantuan Google tentang data pelacakan konversi](https://support.google.com/google-ads/answer/6270625?hl=en), kolom ini menunjukkan rata-rata biaya setiap konversi.
- **Meta.** Menurut [definisi cost per result di Pusat Bantuan Bisnis Meta](https://en-gb.facebook.com/business/help/762109693832964), cost per result adalah rata-rata biaya per hasil dari iklan Anda, dihitung dari jumlah yang dibelanjakan dibagi hasil. Meta juga menyebut, dalam beberapa kasus metrik ini bisa merupakan perkiraan, dan pemodelan statistik bisa dipakai bila data tidak lengkap.

Jadi angka CPL di Google Ads atau Meta sangat bergantung pada apa yang Anda tetapkan sebagai konversi atau hasil. Kalau konversinya klik tombol WhatsApp, angka itu adalah biaya per klik tombol, bukan biaya per prospek yang sudah bicara dengan sales.

## Tiga angka yang perlu dibedakan

| Metrik | Rumus | Pertanyaan yang dijawab |
|---|---|---|
| CPL | Biaya ÷ jumlah prospek | Berapa biaya untuk mendapat satu kontak? |
| Biaya per prospek berkualitas | Biaya ÷ jumlah prospek yang lolos kualifikasi | Berapa biaya untuk mendapat satu calon pembeli yang layak ditindaklanjuti? |
| Biaya per penjualan | Biaya ÷ jumlah penjualan | Berapa biaya iklan untuk satu kontrak atau pesanan? |

Prospek berkualitas perlu definisi tertulis yang disepakati tim marketing dan sales. Contohnya: perusahaan sesuai target, kebutuhan sesuai produk, ada perkiraan volume atau anggaran, dan pengambil keputusan bisa dihubungi.

## Contoh hitungan: mengapa CPL murah bisa menyesatkan

Contoh ilustrasi berikut memakai dua kampanye dengan biaya yang sama, masing-masing Rp10.000.000 dalam satu bulan.

| | Kampanye A | Kampanye B |
|---|---|---|
| Jumlah prospek | 100 | 40 |
| CPL | Rp100.000 | Rp250.000 |
| Prospek berkualitas | 10 | 16 |
| Biaya per prospek berkualitas | Rp1.000.000 | Rp625.000 |
| Penjualan | 0 | 2 |
| Biaya per penjualan | Tidak bisa dihitung | Rp5.000.000 |

Kalau hanya melihat CPL, Kampanye A terlihat jauh lebih efisien. Setelah dicek di CRM, Kampanye B ternyata memberi lebih banyak prospek berkualitas dan menghasilkan penjualan. Pola seperti ini bisa terjadi di B2B karena beberapa alasan:

- **Formulir terlalu mudah diisi.** Pelajar, pencari kerja, atau pembeli eceran ikut mengisi.
- **Target terlalu luas.** Iklan menjangkau banyak orang yang tidak punya wewenang membeli.
- **Kata kunci terlalu umum.** Pencarian informasi ikut masuk, bukan pencarian dengan niat membeli. Penyaringannya dibahas di [kata kunci negatif Google Ads](/kata-kunci-negatif-google-ads/).
- **Sistem iklan belajar dari sinyal yang salah.** Kalau konversi yang dilaporkan hanya jumlah formulir, strategi tawaran otomatis cenderung mengejar formulir yang paling mudah didapat.

## Data apa yang perlu dari CRM

Untuk menghitung tiga angka di atas, iklan dan data penjualan harus tersambung. Minimal, setiap prospek di CRM atau spreadsheet perlu kolom berikut:

- **Tanggal masuk.**
- **Sumber dan kampanye**, misalnya Google Ads kampanye merek, Meta kampanye prospek.
- **Penanda klik**, misalnya GCLID untuk Google Ads, supaya bisa dikirim balik sebagai konversi offline.
- **Status kualifikasi**, lolos atau tidak, dengan alasan singkat bila tidak lolos.
- **Tahap penjualan**, misalnya penawaran dikirim, negosiasi, menang, kalah.
- **Nilai penjualan**, atau nilai perkiraan yang disepakati internal bila nilai kontrak bersifat rahasia.

Cara menyambungkan formulir iklan ke CRM dibahas di [integrasi lead iklan ke CRM](/integrasi-lead-iklan-ke-crm/). Setelah datanya rapi, Anda bisa mengirim penjualan kembali ke Google Ads lewat [konversi offline Google Ads](/konversi-offline-google-ads/), sehingga sistem iklan belajar dari penjualan, bukan hanya dari jumlah formulir.

## Cara memakai angka ini dalam keputusan anggaran

1. **Tentukan definisi prospek dan prospek berkualitas** secara tertulis.
2. **Ambil periode yang cukup panjang.** Siklus penjualan B2B bisa berminggu-minggu atau berbulan-bulan, jadi penjualan dari iklan bulan ini mungkin baru terjadi bulan depan.
3. **Hitung ketiga angka per kampanye**, bukan hanya total akun.
4. **Bandingkan biaya per penjualan dengan margin.** Biaya per penjualan yang masuk akal bergantung pada nilai kontrak dan margin perusahaan Anda.
5. **Baru setelah itu atur anggaran.** Cara kerja anggaran harian dan bulanan di Google Ads ada di artikel [biaya iklan Google Ads](/biaya-iklan-google-ads/).

Laporan seperti ini lebih mudah dipantau kalau dirangkum dalam satu tampilan, misalnya dengan [dashboard laporan marketing di Looker Studio](/dashboard-laporan-marketing-looker-studio/).

## Kesalahan yang sering terjadi

- **Menghitung CPL dari konversi yang berbeda-beda.** Satu kampanye menghitung formulir, kampanye lain menghitung klik tombol, lalu keduanya dibandingkan.
- **Menilai kampanye terlalu cepat.** Penjualan B2B sering terjadi jauh setelah prospek masuk.
- **Status prospek tidak diperbarui.** Tanpa status, biaya per prospek berkualitas dan per penjualan tidak bisa dihitung.
- **Mengejar CPL serendah mungkin.** Menekan CPL bisa menurunkan kualitas prospek.

## Pertanyaan yang sering muncul

**Apa bedanya cost per lead dengan CPA di Google Ads?** CPL adalah biaya per prospek. Average CPA di Google Ads adalah biaya rata-rata per konversi, apa pun konversi yang Anda tetapkan. Kalau konversinya adalah prospek, keduanya sama.

**Berapa CPL yang wajar untuk B2B?** Tidak ada satu angka yang berlaku untuk semua. Lebih berguna membandingkan biaya per penjualan dengan nilai kontrak dan margin perusahaan Anda sendiri.

**Apakah CPL di laporan Meta selalu akurat?** Menurut Meta, cost per result dalam beberapa kasus bisa berupa perkiraan, dan pemodelan statistik dapat dipakai bila data tidak lengkap. Cocokkan dengan data prospek di CRM Anda.

## Langkah berikutnya

Ambil data iklan satu bulan terakhir, lalu cocokkan dengan daftar prospek di CRM atau spreadsheet tim sales. Hitung CPL, biaya per prospek berkualitas, dan biaya per penjualan untuk setiap kampanye. Selisih ketiganya sering langsung menunjukkan kampanye mana yang perlu dibenahi.

Kalau Anda ingin dibantu menyambungkan data iklan dengan data penjualan, lihat [jasa iklan BikininAja](https://bikininaja.com/jasa-iklan) atau baca [studi kasus kami](https://bikininaja.com/studi-kasus).
