---
judul: Aplikasi Absensi Karyawan: Lokasi, Foto, dan Data Pribadi
ringkas: Aplikasi absensi karyawan berbasis lokasi dan foto perlu izin Android yang tepat, cek lokasi palsu, dan pengelolaan data pribadi. Ini yang perlu dipahami.
slug: aplikasi-absensi-karyawan
tanggal: 2026-12-29 17:00
kategori: Aplikasi
tag: absensi, android, izin lokasi, play integrity, data pribadi
kata_kunci: aplikasi absensi karyawan
penulis: BikininAja
status: terbit
---

Aplikasi absensi karyawan berbasis lokasi dan foto bekerja dengan mencatat posisi ponsel dan swafoto saat karyawan menekan tombol masuk atau pulang, lalu mengirimkannya ke server bersama waktu kejadian. Agar adil dan aman, aplikasi seperti ini perlu tiga hal: izin lokasi Android yang sesuai kebutuhan (biasanya cukup saat aplikasi digunakan), lapisan pengecekan untuk lokasi palsu dan perangkat yang dimodifikasi, serta pengelolaan data pribadi karyawan yang jelas.

Artikel ini untuk pemilik dan manajer perusahaan dengan karyawan lapangan, proyek di banyak lokasi, atau beberapa cabang, yang sedang menimbang apakah membeli aplikasi absensi jadi atau membuat sendiri.

## Cara kerja aplikasi absensi karyawan berbasis lokasi dan foto

Alur umumnya:

1. Karyawan membuka aplikasi dan menekan tombol absen.
2. Aplikasi mengambil lokasi ponsel saat itu.
3. Aplikasi meminta swafoto dari kamera depan.
4. Data lokasi, foto, dan identitas perangkat dikirim ke server. Waktu dicatat oleh server, bukan oleh jam ponsel yang bisa diubah.
5. Server membandingkan lokasi dengan area kerja yang diizinkan, misalnya radius tertentu dari kantor atau proyek.
6. Atasan atau HR melihat rekap di dasbor dan menindaklanjuti yang janggal.

Bagian yang paling sering bermasalah adalah langkah kedua dan kelima: izin lokasi dan keandalan data lokasinya.

## Izin lokasi di Android: saat digunakan vs latar belakang

Android membedakan dua jenis akses lokasi. Menurut [dokumentasi Android Developers tentang izin lokasi](https://developer.android.com/develop/sensors-and-location/location/permissions):

- **Lokasi latar depan (foreground):** fitur yang memakai lokasi sekali atau dalam periode tertentu, saat aplikasi terlihat atau menjalankan foreground service.
- **Lokasi latar belakang (background):** fitur yang terus memakai lokasi di luar kondisi tersebut, misalnya berbagi lokasi terus-menerus atau memakai geofencing.

Absensi dengan tombol masuk dan pulang termasuk pemakaian sekali, jadi umumnya cukup dengan lokasi latar depan. Ini lebih ringan bagi karyawan dan lebih mudah lolos peninjauan Google Play.

### Lokasi perkiraan vs tepat

Dokumentasi yang sama menjelaskan dua tingkat ketelitian:

| Izin | Ketelitian menurut dokumentasi Android |
|---|---|
| Perkiraan (ACCESS_COARSE_LOCATION) | Sekitar 3 kilometer persegi |
| Tepat (ACCESS_FINE_LOCATION) | Biasanya sekitar 50 meter, kadang hanya beberapa meter |

Pengguna bisa memilih hanya memberi lokasi perkiraan, dan dalam kondisi itu aplikasi hanya mendapat lokasi perkiraan. Untuk absensi dengan radius area kerja, lokasi perkiraan tidak cukup. Aplikasi perlu menjelaskan alasannya dan meminta lokasi tepat dengan sopan, bukan memaksa.

### Kalau benar-benar butuh lokasi latar belakang

Beberapa perusahaan ingin memantau posisi karyawan lapangan sepanjang jam kerja. Itu masuk kategori lokasi latar belakang, dan aturannya jauh lebih ketat:

- Menurut dokumentasi Android tentang lokasi latar belakang, mulai Android 11 (API level 30) dialog sistem tidak lagi menampilkan pilihan "Allow all the time"; pengguna harus mengaktifkannya di halaman pengaturan.
- Menurut [kebijakan Google Play tentang lokasi latar belakang](https://support.google.com/googleplay/android-developer/answer/9799150?hl=en), akses ini hanya boleh dipakai bila memberi manfaat signifikan dan relevan dengan fungsi inti aplikasi. Pengembang harus mengisi formulir deklarasi di Play Console, menyertakan video maksimal 30 detik, dan menampilkan pemberitahuan yang jelas di dalam aplikasi sebelum meminta izin.

Pertimbangkan baik-baik apakah pelacakan sepanjang hari memang perlu. Selain beban teknis dan kebijakan, ini juga menyangkut privasi dan kepercayaan karyawan.

## Mendeteksi lokasi palsu dan perangkat yang dimodifikasi

Kekhawatiran klasik absensi berbasis lokasi adalah aplikasi lokasi palsu (fake GPS). Tidak ada satu cara yang menutup semua celah, tetapi beberapa lapisan bisa dipakai bersama.

### Penanda lokasi tiruan dari Android

Menurut referensi kelas `Location` di Android Developers, metode `isMock()` yang ditambahkan pada API level 31 mengembalikan nilai benar bila lokasi ditandai sebagai lokasi tiruan, yaitu berasal dari penyedia lokasi uji sehingga mungkin tidak terkait dengan lokasi perangkat yang sebenarnya. Aplikasi bisa memakai penanda ini sebagai salah satu sinyal.

### Play Integrity API

Menurut [dokumentasi Play Integrity API](https://developer.android.com/google/play/integrity/overview), API ini membantu server Anda memastikan permintaan datang dari aplikasi asli yang dipasang dari Google Play dan berjalan di perangkat Android asli yang tersertifikasi. Hasilnya berupa beberapa penilaian, antara lain:

- **appIntegrity:** apakah aplikasi yang dipakai adalah versi asli yang tidak dimodifikasi.
- **deviceIntegrity:** apakah aplikasi berjalan di perangkat Android asli yang tersertifikasi, dengan label seperti MEETS_DEVICE_INTEGRITY.
- **accountDetails:** apakah pengguna memasang aplikasi dari Google Play.

Catatan penting dari dokumentasi tersebut:

- Penilaian dievaluasi di server Anda, bukan hanya di aplikasi.
- Google menyebut Play Integrity API paling baik dipakai bersama sinyal lain, bukan sebagai satu-satunya mekanisme anti-penyalahgunaan.
- Secara bawaan, aplikasi bisa membuat hingga 10.000 permintaan per hari untuk semua pemasangan, dan batas ini bisa diajukan untuk dinaikkan.

Perlu dicatat, dokumentasi Play Integrity yang kami baca tidak menyebut secara khusus deteksi aplikasi lokasi palsu. Fungsinya lebih ke memastikan aplikasi dan perangkatnya asli.

### Sinyal tambahan di sisi server

- **Swafoto saat absen** untuk memastikan orangnya hadir. Jelaskan ke karyawan untuk apa foto dipakai.
- **Waktu dari server**, bukan dari jam ponsel.
- **Konsistensi lokasi**, misalnya lokasi yang berpindah terlalu jauh dalam waktu terlalu singkat ditandai untuk dicek manual.
- **Satu perangkat per karyawan** yang terdaftar, supaya absen titipan lebih sulit.
- **Peninjauan manusia** untuk kasus yang ditandai, bukan sanksi otomatis.

## Data pribadi karyawan dan UU PDP

Aplikasi absensi mengumpulkan lokasi, foto wajah, dan identitas perangkat karyawan. Semua itu data pribadi, dan foto wajah bisa termasuk data yang perlu perlakuan lebih hati-hati. Hal yang perlu diputuskan sejak awal:

- Untuk apa data dipakai, dan hanya itu.
- Siapa yang boleh melihat foto dan riwayat lokasi.
- Berapa lama data disimpan, dan kapan dihapus.
- Di mana server berada dan siapa pengelolanya.
- Bagaimana karyawan diberi tahu, misalnya lewat peraturan perusahaan atau pemberitahuan di aplikasi.

Konteks hukumnya kami bahas di artikel [UU PDP untuk website perusahaan](/uu-pdp-untuk-website-perusahaan/). Untuk kebijakan internal yang mengikat karyawan, diskusikan dengan konsultan hukum atau tim HR perusahaan.

## Beli SaaS atau bikin sendiri

| Pertimbangan | Beli aplikasi jadi (SaaS) | Bikin sendiri |
|---|---|---|
| Waktu mulai | Cepat, biasanya tinggal daftar | Perlu waktu pengembangan |
| Kesesuaian alur | Mengikuti fitur yang tersedia | Bisa disesuaikan, misalnya dengan shift proyek atau aturan cabang |
| Data | Disimpan di server penyedia | Di server yang Anda tentukan |
| Biaya | Langganan rutin, biasanya per karyawan | Biaya pembuatan dan pemeliharaan |
| Integrasi | Terbatas pada integrasi yang disediakan | Bisa disambungkan ke spreadsheet, payroll, atau sistem internal |
| Pemeliharaan | Ditangani penyedia | Perlu pihak yang memelihara, termasuk pembaruan versi Android |

Aturan praktisnya: kalau alur absensi Anda standar dan karyawan tidak terlalu banyak variasi shift, aplikasi jadi biasanya cukup. Kalau alurnya khas, misalnya absensi per lokasi proyek yang berganti-ganti dan harus masuk ke rekap biaya proyek, membuat sendiri bisa lebih masuk akal.

Kalau memilih membuat sendiri dan ingin rilis lewat Google Play, prosesnya kami jelaskan di artikel [cara upload aplikasi ke Play Store](/cara-upload-aplikasi-ke-play-store/). Untuk kebutuhan sederhana yang hanya dipakai internal, [PWA](/apa-itu-pwa/) kadang bisa jadi alternatif, dengan catatan aksesnya ke fitur perangkat lebih terbatas dibanding aplikasi Android biasa.

## Kesalahan yang sering terjadi

- **Meminta lokasi latar belakang padahal hanya perlu saat absen.** Aplikasi lebih sulit lolos peninjauan dan karyawan enggan memberi izin.
- **Mengandalkan jam ponsel.** Waktu bisa diubah di pengaturan.
- **Menganggap satu pengecekan cukup** untuk menghentikan lokasi palsu.
- **Foto dan lokasi bisa dilihat semua admin** tanpa pembatasan peran.
- **Tidak ada aturan masa simpan data.** Data menumpuk tanpa alasan.
- **Sanksi otomatis tanpa peninjauan.** Sinyal teknis bisa keliru, misalnya karena GPS lemah di dalam gedung.

## Pertanyaan yang sering muncul

**Apakah aplikasi absensi karyawan perlu izin lokasi latar belakang?** Umumnya tidak. Absensi dengan tombol masuk dan pulang memakai lokasi sekali, yang menurut dokumentasi Android termasuk lokasi latar depan.

**Apakah Play Integrity API bisa mendeteksi fake GPS?** Dokumentasi Play Integrity menjelaskan fungsinya untuk memastikan aplikasi dan perangkat asli, bukan deteksi lokasi palsu secara khusus. Gabungkan dengan penanda lokasi tiruan dari Android dan pengecekan di server.

**Berapa ketelitian lokasi di ponsel Android?** Menurut dokumentasi Android, lokasi tepat biasanya sekitar 50 meter dan kadang hanya beberapa meter, sedangkan lokasi perkiraan sekitar 3 kilometer persegi.

## Langkah berikutnya

Tulis alur absensi perusahaan Anda dalam satu halaman: siapa yang absen, dari lokasi mana, kapan, dan data apa yang benar-benar diperlukan. Dokumen ini berguna baik untuk membandingkan aplikasi jadi maupun untuk membuat sendiri.

Kalau Anda mempertimbangkan aplikasi absensi yang disesuaikan dengan alur perusahaan, lihat layanan [aplikasi Play Store BikininAja](https://bikininaja.com/layanan/aplikasi-play-store).
