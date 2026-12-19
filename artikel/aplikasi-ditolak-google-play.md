---
judul: Aplikasi Ditolak Google Play: Penyebab dan Cara Banding
ringkas: Aplikasi ditolak Google Play biasanya karena metadata, izin, data safety, fungsi minim, atau akses peninjau. Ini cara membaca dan memperbaikinya.
slug: aplikasi-ditolak-google-play
tanggal: 2026-12-31 17:00
kategori: Aplikasi
tag: google play console, kebijakan google play, keamanan data, izin aplikasi, banding
kata_kunci: aplikasi ditolak google play
penulis: BikininAja
status: terbit
---

Aplikasi ditolak Google Play berarti aplikasi baru atau pembaruan yang Anda kirim tidak diterbitkan karena dinilai melanggar kebijakan program developer. Kabar baiknya, penolakan tidak sama dengan penangguhan: kalau yang ditolak adalah pembaruan, versi terakhir yang sudah terbit tetap tersedia, dan menurut Google penolakan tidak memengaruhi reputasi akun developer. Langkahnya adalah membaca alasan penolakan, memperbaiki semua pelanggaran, lalu mengirim ulang atau mengajukan banding bila Anda yakin ada kekeliruan.

Artikel ini untuk perusahaan yang sedang menerbitkan aplikasi internal atau aplikasi pelanggan di Google Play, misalnya aplikasi pemesanan, aplikasi teknisi lapangan, atau aplikasi katalog distributor.

## Beda ditolak, dihapus, dan ditangguhkan

Menurut [halaman proses penegakan kebijakan Google Play](https://support.google.com/googleplay/android-developer/answer/9899234), ada beberapa jenis tindakan:

| Tindakan | Artinya menurut Google | Dampak ke akun |
|---|---|---|
| Penolakan (rejection) | Aplikasi baru atau pembaruan tidak diterbitkan. Versi sebelumnya tetap tersedia | Tidak memengaruhi reputasi akun |
| Penghapusan (removal) | Aplikasi dan versi sebelumnya dihapus dari Google Play | Tidak langsung, tetapi penghapusan berulang bisa berujung penangguhan |
| Penangguhan (suspension) | Aplikasi dihapus dan tidak bisa diunduh atau dipakai | Dihitung sebagai pelanggaran terhadap reputasi akun |
| Visibilitas terbatas | Aplikasi tetap ada, tetapi sulit ditemukan | Tidak memengaruhi reputasi akun |
| Penghentian akun | Untuk pelanggaran berulang atau serius, semua aplikasi di akun dihapus | Akun dihentikan |

Jadi, sikapi penolakan dengan serius tetapi tenang. Yang perlu dihindari adalah mengirim ulang tanpa memperbaiki, karena penolakan atau penghapusan berulang bisa berujung penangguhan.

## Alasan umum aplikasi ditolak Google Play

Berikut penyebab yang sering ditemui, diringkas dari Pusat Kebijakan Developer Google Play dan bantuan Play Console.

### 1. Metadata tidak sesuai

Menurut kebijakan metadata Google Play, judul, ikon, dan deskripsi aplikasi harus jujur, relevan, dan sesuai untuk semua umur. Beberapa ketentuannya:

- judul aplikasi maksimal 30 karakter,
- tidak boleh ada emoji atau karakter khusus berulang di judul, ikon, dan nama developer,
- tidak boleh menumpuk kata kunci yang berulang atau tidak relevan,
- tidak boleh menampilkan peringkat, penghargaan, harga, atau promo di metadata,
- testimoni pengguna di deskripsi harus jelas sumbernya, bukan anonim.

Untuk aplikasi perusahaan, kesalahan yang sering muncul adalah judul yang dijejali kata kunci dan deskripsi yang menjanjikan fitur yang belum ada.

### 2. Izin yang tidak perlu

Kebijakan izin dan API yang mengakses informasi sensitif meminta aplikasi hanya meminta yang benar-benar dibutuhkan, dengan cakupan paling kecil, misalnya lokasi perkiraan alih-alih lokasi tepat. Beberapa izin, seperti SMS, log panggilan, dan lokasi latar belakang, memerlukan formulir deklarasi di Play Console. Google juga menyatakan bisa menolak aplikasi yang meminta lokasi latar belakang tanpa alasan kuat.

Contoh untuk perusahaan: aplikasi absensi atau teknisi lapangan yang meminta lokasi latar belakang perlu alasan fitur yang jelas, pengungkapan di dalam aplikasi, dan deklarasi yang sesuai.

### 3. Formulir data safety tidak akurat

Menurut [bantuan Play Console tentang bagian Data safety](https://support.google.com/googleplay/android-developer/answer/10787469?hl=en), semua developer dengan aplikasi yang terbit di Google Play wajib mengisi formulir Data safety, termasuk aplikasi di jalur pengujian tertutup, terbuka, dan produksi. Kebijakan privasi juga wajib ada. Kalau Google menemukan ketidaksesuaian antara perilaku aplikasi dan deklarasi, Google bisa mengambil tindakan penegakan.

Google juga menegaskan bahwa developer sendiri yang bertanggung jawab atas kelengkapan dan ketepatan deklarasi. Untuk aplikasi yang mengumpulkan data pelanggan, pertimbangkan juga kewajiban di [UU PDP](/uu-pdp-untuk-website-perusahaan/), dan konsultasikan keputusan hukum dengan konsultan hukum.

### 4. Fungsi terlalu minim atau rusak

Kebijakan fungsionalitas Google Play meminta aplikasi memberi pengalaman yang stabil, responsif, dan menarik. Contoh pelanggaran yang disebut Google:

- aplikasi statis tanpa fungsi khusus, misalnya hanya berisi teks atau file PDF,
- aplikasi dengan konten sangat sedikit,
- aplikasi yang tidak punya fungsi,
- aplikasi yang gagal dipasang, gagal dimuat, atau tidak merespons masukan.

Aplikasi company profile yang hanya menampilkan brosur berisiko masuk kategori ini. Kalau kebutuhannya memang hanya informasi, website atau [PWA](/apa-itu-pwa/) bisa lebih tepat.

### 5. Peninjau tidak bisa masuk ke aplikasi

Banyak aplikasi perusahaan memerlukan login. Menurut bantuan Play Console tentang akses aplikasi, Anda harus memberikan informasi agar tim peninjau bisa masuk dan mengakses semua fungsi aplikasi. Ketentuannya antara lain:

- kredensial bisa dipakai kapan saja, dapat dipakai ulang, dan berlaku dari lokasi mana pun,
- kalau aplikasi memakai verifikasi dua langkah atau kode sekali pakai, sediakan kredensial yang bisa melewatinya,
- kalau akses dibatasi wilayah, sediakan akses yang berfungsi dari lokasi mana pun,
- instruksi ditulis dalam bahasa Inggris.

Kalau kata sandi akun uji kedaluwarsa, Google mungkin tidak bisa meninjau aplikasi dan aplikasi bisa ditolak. Buat akun uji khusus peninjau dengan data contoh, bukan akun karyawan atau data pelanggan sungguhan.

## Cara membaca pemberitahuan di Play Console

Google mengirim informasi tentang tindakan yang diambil melalui email. Menurut [bantuan Play Console tentang status kebijakan](https://support.google.com/googleplay/android-developer/answer/9842754?hl=en), Anda juga bisa memeriksanya langsung:

1. Buka Play Console dan pilih aplikasi.
2. Di menu kiri, pilih **Policy status**.
3. Baca hasilnya. Kalau ditolak, versi terakhir yang berhasil terbit tetap tersedia. Kalau dihapus, aplikasi tidak tersedia sampai pembaruan yang patuh dikirim. Kalau ditangguhkan, tersedia tombol banding.

Saat membaca email atau status kebijakan, catat tiga hal: kebijakan mana yang dilanggar, bagian aplikasi atau listing mana yang disebut, dan versi atau jalur rilis mana yang terdampak.

## Cara memperbaiki dan mengirim ulang

Google menegaskan: jangan menerbitkan ulang aplikasi yang ditolak atau dihapus sampai pelanggarannya diperbaiki. Menurut bantuan Play Console tentang penegakan kebijakan, langkah pengiriman ulang umumnya:

1. Tinjau kebijakan yang disebut dalam pemberitahuan.
2. Perbarui semua jalur rilis, bukan hanya produksi.
3. Unggah bundle aplikasi yang sudah patuh.
4. Nonaktifkan bundle lama yang tidak patuh.
5. Luncurkan rilis baru.

Google memperingatkan bahwa lupa menonaktifkan bundle lama bisa membuat pengiriman ulang gagal. Ini sering terjadi pada perusahaan yang punya jalur pengujian internal dan tertutup yang terlupakan.

Kalau Anda baru pertama kali menerbitkan aplikasi, alur dasarnya ada di [cara upload aplikasi ke Play Store](/cara-upload-aplikasi-ke-play-store/).

## Cara mengajukan banding

Banding cocok bila Anda yakin keputusan Google keliru, bukan sebagai jalan pintas. Menurut bantuan Play Console:

- email pemberitahuan berisi petunjuk cara mengajukan banding,
- untuk aplikasi yang ditangguhkan, pilih tombol Appeal di halaman Policy status,
- Anda bisa mengajukan satu banding untuk setiap penghapusan, penangguhan, atau tindakan penegakan lainnya,
- banding hanya bisa dijawab dalam bahasa Mandarin, Inggris, Jepang, dan Korea,
- Google akan memulihkan aplikasi dalam kondisi yang sesuai, termasuk bila Google keliru.

Karena kesempatannya satu kali per tindakan, susun banding dengan rapi dalam bahasa Inggris: jelaskan fungsi aplikasi, alasan setiap izin, dan bukti bahwa aplikasi sudah patuh.

## Pertanyaan yang sering muncul

**Apakah aplikasi ditolak Google Play merusak akun developer?** Menurut Google, penolakan tidak memengaruhi reputasi akun. Yang dihitung sebagai pelanggaran adalah penangguhan, dan penghapusan berulang bisa berujung penangguhan.

**Bolehkah langsung mengirim ulang setelah ditolak?** Jangan sebelum semua pelanggaran diperbaiki. Google menegaskan aplikasi yang ditolak tidak boleh diterbitkan ulang sebelum diperbaiki.

**Bagaimana kalau aplikasi perusahaan butuh login karyawan?** Sediakan akun uji khusus peninjau yang bisa dipakai kapan saja dari lokasi mana pun, dan cantumkan petunjuknya di Play Console dalam bahasa Inggris.

## Langkah berikutnya

Sebelum mengirim versi berikutnya, cocokkan lima hal di atas dengan aplikasi Anda: metadata, izin, formulir Data safety, kelengkapan fungsi, dan akun uji peninjau. Daftar periksa sederhana ini mengurangi risiko bolak-balik penolakan.

Kalau Anda ingin dibantu menyiapkan dan menerbitkan aplikasi perusahaan di Google Play, lihat layanan [aplikasi Play Store BikininAja](https://bikininaja.com/layanan/aplikasi-play-store).
