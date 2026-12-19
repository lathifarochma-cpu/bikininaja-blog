---
judul: Model Atribusi Google Ads: Berbasis Data vs Klik Terakhir
ringkas: Model atribusi Google Ads menentukan iklan mana yang dapat kredit konversi. Pahami berbasis data vs klik terakhir dan dampaknya ke bidding B2B.
slug: model-atribusi-google-ads
tanggal: 2026-12-22 10:00
kategori: Iklan
tag: google ads, atribusi, data-driven attribution, smart bidding, b2b
kata_kunci: model atribusi google ads
penulis: BikininAja
status: terbit
---

Model atribusi Google Ads adalah aturan yang menentukan klik iklan mana yang mendapat kredit ketika terjadi konversi. Saat ini Google Ads hanya menyediakan dua pilihan: **berbasis data** (data-driven), yang membagi kredit ke beberapa interaksi berdasarkan data akun Anda, dan **klik terakhir** (last click), yang memberikan seluruh kredit ke klik terakhir. Model lama berbasis aturan seperti klik pertama, linear, peluruhan waktu, dan berbasis posisi sudah tidak didukung Google.

Pilihan ini bukan sekadar urusan laporan. Model atribusi juga memengaruhi cara strategi tawaran otomatis bekerja, dan dampaknya terasa pada perusahaan B2B yang prospeknya biasanya mencari beberapa kali sebelum menghubungi.

## Kenapa atribusi penting untuk B2B

Bayangkan calon pembeli dari sebuah pabrik. Minggu pertama ia mencari istilah umum, misalnya jenis produk. Minggu kedua ia mencari dengan spesifikasi. Minggu ketiga ia mencari nama perusahaan Anda, lalu mengisi formulir permintaan penawaran.

Dengan klik terakhir, seluruh kredit jatuh ke pencarian nama perusahaan. Kata kunci umum di minggu pertama terlihat tidak menghasilkan apa-apa, padahal tanpa itu prospek mungkin tidak pernah mengenal Anda. Contoh ini ilustrasi, tetapi pola seperti ini wajar di pembelian B2B yang melibatkan riset dan perbandingan.

## Pilihan model atribusi Google Ads saat ini

Menurut [halaman bantuan Google tentang model atribusi](https://support.google.com/google-ads/answer/6259715?hl=en), statusnya seperti ini:

| Model | Cara kerja | Status menurut Google |
|---|---|---|
| Berbasis data (data-driven) | Membagi kredit berdasarkan data historis akun untuk konversi tersebut | Default untuk sebagian besar tindakan konversi |
| Klik terakhir (last click) | Seluruh kredit ke iklan dan kata kunci yang terakhir diklik | Masih didukung |
| Klik pertama, linear, peluruhan waktu, berbasis posisi | Pembagian kredit dengan aturan tetap | Tidak lagi didukung; tindakan konversi yang memakainya sudah ditingkatkan ke berbasis data |

Halaman tersebut tidak mencantumkan tanggal penghentian model berbasis aturan di bagian yang kami baca. Kalau Anda melihat laporan lama dengan model linear atau posisi, itu peninggalan dari pengaturan sebelumnya.

## Cara kerja atribusi berbasis data

Menurut [halaman bantuan Google tentang atribusi berbasis data](https://support.google.com/google-ads/answer/7003286), model ini membandingkan jalur pelanggan yang berkonversi dengan yang tidak. Pola interaksi iklan yang sering mendahului konversi mendapat kredit lebih besar. Setiap pengiklan mendapat model khusus untuk akunnya sendiri.

Beberapa hal yang disebut Google di halaman itu:

- Semua tindakan konversi memenuhi syarat untuk atribusi berbasis data, berapa pun volumenya.
- Model bekerja lebih baik dengan data lebih banyak. Google merekomendasikan minimal 200 konversi dan 2.000 interaksi iklan di jaringan yang didukung dalam 30 hari. Dengan data lebih sedikit, model tetap berjalan tetapi pembagian kreditnya bisa kurang tepat.
- Konversi yang didukung meliputi konversi website, kunjungan toko, dan konversi Google Analytics.
- Jenis iklan yang didukung meliputi Penelusuran (termasuk Shopping), YouTube, Display, dan Demand Gen.

Untuk perusahaan B2B dengan volume konversi kecil, angka rekomendasi itu sering belum tercapai. Artinya, model berbasis data tetap bisa dipakai, tetapi jangan terlalu cepat menyimpulkan dari pergeseran kredit di bulan-bulan awal.

## Dampak ke laporan dan bidding

Menurut halaman bantuan model atribusi, pengaturan model berlaku per tindakan konversi dan mengubah cara kolom "Conversions" dan "All conversions" menghitung konversi ke depan. Pengaturan ini juga memengaruhi strategi tawaran yang memakai data di kolom "Conversions", seperti Target CPA, Target ROAS, dan ECPC.

Dalam praktik, artinya:

- **Laporan:** setelah beralih ke berbasis data, kredit satu konversi bisa terbagi ke beberapa klik, sehingga jumlah konversi per kata kunci ikut bergeser dibanding saat memakai klik terakhir.
- **Bidding:** strategi tawaran otomatis mulai memberi nilai lebih pada kata kunci yang membantu di awal perjalanan, bukan hanya kata kunci terakhir.
- **Perbandingan periode:** perubahan model hanya berlaku ke depan, jadi hati-hati membandingkan angka sebelum dan sesudah perubahan.

### Cara mengubah model

Masih menurut halaman yang sama, buka Goals, lalu Summary, pilih tindakan konversi, klik Edit settings, pilih Attribution model, lalu simpan. Untuk pelacakan konversi lintas akun, model diatur di akun manajer.

## Jangan lupa jendela konversi untuk siklus B2B panjang

Model atribusi hanya membagi kredit untuk konversi yang tercatat. Konversi yang terjadi setelah jendela konversi habis tidak tercatat sama sekali. Menurut [halaman bantuan Google tentang jendela konversi](https://support.google.com/google-ads/answer/3123169?hl=en), jendela klik bisa diatur dari 1 hingga 30, 60, atau 90 hari untuk kampanye Penelusuran dan Display, dengan default 30 hari. Google menyarankan memilih jendela yang mencakup siklus pembelian dan memakai laporan jeda waktu (time lag) untuk melihat berapa lama konversi biasanya terjadi.

Untuk B2B, ini sering lebih penting daripada memilih model. Kalau prospek rata-rata baru mengisi formulir lima minggu setelah klik pertama, jendela 30 hari akan memotong sebagian kontribusi iklan. Anda bisa memeriksa jedanya lewat segmen "Days to conversion" di laporan kampanye.

## Langkah praktis memilih model atribusi Google Ads

1. **Pastikan konversinya benar dulu.** Model sebaik apa pun tidak berguna kalau yang dihitung adalah klik tombol yang tidak berarti. Untuk B2B, pertimbangkan mengirim data penjualan lewat [konversi offline Google Ads](/konversi-offline-google-ads/).
2. **Periksa model setiap tindakan konversi.** Buka daftar konversi dan lihat kolom model atribusi. Pastikan konversi utama memakai model yang Anda pilih dengan sadar.
3. **Sesuaikan jendela konversi** dengan siklus penjualan nyata.
4. **Beri waktu.** Setelah mengubah model atau jendela, amati beberapa minggu sebelum mengubah anggaran besar-besaran.
5. **Rangkum untuk manajemen** dengan catatan model yang dipakai, supaya angka tidak disalahartikan. Contoh penyajian ada di [dashboard laporan marketing dengan Looker Studio](/dashboard-laporan-marketing-looker-studio/).

## Kesalahan yang sering terjadi

- **Membandingkan angka Google Ads dan Google Analytics mentah-mentah.** Keduanya bisa memakai model dan jendela berbeda, jadi selisih angka itu wajar.
- **Mematikan kata kunci umum karena "tidak ada konversi".** Di klik terakhir, kata kunci awal perjalanan sering terlihat tidak berguna.
- **Mengubah model di tengah evaluasi kampanye.** Data sebelum dan sesudah tidak lagi sebanding.
- **Jendela konversi terlalu pendek** untuk siklus penjualan yang panjang.

## Pertanyaan yang sering muncul

**Model mana yang sebaiknya dipakai perusahaan B2B?** Google menjadikan berbasis data sebagai default untuk sebagian besar konversi. Klik terakhir masih bisa dipakai bila Anda ingin laporan yang sederhana, tetapi kata kunci di awal perjalanan akan terlihat lebih lemah.

**Apakah volume konversi kecil bisa memakai atribusi berbasis data?** Bisa. Menurut Google, semua tindakan konversi memenuhi syarat, tetapi pembagian kredit lebih tepat dengan data lebih banyak.

**Apakah mengubah model memengaruhi data lama?** Tidak. Perubahan model berlaku untuk penghitungan konversi ke depan, jadi catat tanggal perubahannya.

## Langkah berikutnya

Buka daftar tindakan konversi di akun Google Ads Anda, lalu catat model atribusi dan jendela konversi tiap konversi utama. Bandingkan jendelanya dengan berapa lama tim sales biasanya menutup prospek.

Kalau Anda ingin pengukuran iklan disesuaikan dengan siklus penjualan perusahaan, lihat [jasa iklan BikininAja](https://bikininaja.com/jasa-iklan).
