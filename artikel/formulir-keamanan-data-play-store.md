---
judul: Formulir Keamanan Data Play Store: Panduan Mengisi
ringkas: Formulir keamanan data wajib diisi untuk aplikasi di Google Play. Pahami isinya, data dari SDK pihak ketiga, dan risiko bila jawabannya tidak akurat.
slug: formulir-keamanan-data-play-store
tanggal: 2026-12-27 17:00
kategori: Aplikasi
tag: google play, play console, data safety, kebijakan privasi, aplikasi android
kata_kunci: formulir keamanan data
penulis: BikininAja
status: terbit
---

Formulir keamanan data, yang di Play Console bernama Data safety, adalah pernyataan resmi Anda kepada Google Play tentang data pengguna apa saja yang dikumpulkan dan dibagikan oleh aplikasi, serta bagaimana data itu dilindungi. Isinya ditampilkan di halaman aplikasi Anda di Play Store, sehingga calon pengguna bisa membacanya sebelum memasang. Formulir ini wajib, juga untuk aplikasi yang tidak mengumpulkan data sama sekali, dan jawabannya harus mencakup data yang dikumpulkan oleh SDK pihak ketiga di dalam aplikasi.

Artikel ini untuk perusahaan yang punya atau sedang menyiapkan aplikasi Android, misalnya aplikasi pelanggan, aplikasi pemesanan untuk distributor, atau aplikasi internal tim lapangan yang diterbitkan lewat Google Play.

## Siapa yang wajib mengisi formulir keamanan data

Menurut [halaman bantuan Play Console tentang bagian Data safety](https://support.google.com/googleplay/android-developer/answer/10787469?hl=en), semua developer yang punya aplikasi terbit di Google Play wajib mengisi formulir ini. Beberapa poin dari halaman tersebut:

- **Aplikasi yang tidak mengumpulkan data tetap wajib mengisi.** Jawabannya saja yang berbeda.
- **Aplikasi yang hanya aktif di jalur pengujian internal tidak perlu mengisi.**
- **Layanan sistem dan aplikasi privat juga tidak perlu mengisi.**
- **Kebijakan privasi wajib ada** sebelum formulir bisa diselesaikan.

Formulirnya diisi di halaman **App content** di Play Console.

Kalau Anda baru akan menerbitkan aplikasi pertama, urutan langkah dari pembuatan akun sampai rilis ada di panduan [cara upload aplikasi ke Play Store](/cara-upload-aplikasi-ke-play-store/).

## Apa saja yang diisi

Secara garis besar, formulir keamanan data meminta tiga kelompok informasi.

### 1. Data yang dikumpulkan dan dibagikan

Google membedakan dua istilah:

- **Mengumpulkan (collect):** mengirim data dari aplikasi ke luar perangkat pengguna, misalnya ke server Anda.
- **Membagikan (share):** memindahkan data pengguna yang dikumpulkan aplikasi ke pihak ketiga.

Data yang hanya diproses di perangkat, dan data yang dienkripsi ujung ke ujung sehingga hanya bisa dibaca pengirim dan penerima, tidak termasuk dalam pengertian ini.

Jenis data dikelompokkan ke beberapa kategori, antara lain lokasi, informasi pribadi, informasi keuangan, kesehatan dan kebugaran, pesan, foto dan video, serta ID perangkat. Untuk setiap jenis data, Anda menjelaskan apakah data itu dikumpulkan, dibagikan, atau keduanya, dan untuk tujuan apa.

### 2. Praktik keamanan

Halaman bantuan Google menyarankan developer mengikuti standar industri terbaik untuk mengenkripsi data aplikasi saat dikirim. Formulir juga menanyakan apakah aplikasi menyediakan cara bagi pengguna untuk meminta penghapusan data mereka.

### 3. Konsistensi dengan perilaku aplikasi

Yang dinilai bukan hanya jawaban di formulir, tetapi juga kesesuaiannya dengan perilaku aplikasi. [Panduan Android Developers tentang deklarasi penggunaan data](https://developer.android.com/privacy-and-security/declare-data-use) menyebut bahwa bila Google menemukan perbedaan antara perilaku aplikasi dan deklarasinya, Google bisa mengambil tindakan, termasuk penegakan kebijakan.

## Data dari SDK pihak ketiga

Ini bagian yang paling sering terlewat. Aplikasi perusahaan hampir selalu memakai pustaka atau SDK pihak ketiga, misalnya untuk analitik, laporan error, notifikasi, iklan, peta, atau login.

Menurut panduan Android Developers tersebut, kalau SDK atau pustaka pihak ketiga di aplikasi Anda mengumpulkan atau membagikan data pengguna, Anda wajib mencantumkannya di formulir keamanan data. Halaman bantuan Play Console juga menegaskan bahwa deklarasi harus mencakup data yang dikumpulkan dan ditangani lewat pustaka atau SDK pihak ketiga.

Cara praktis menginventarisasinya:

| Langkah | Yang dilakukan | Siapa |
|---|---|---|
| Daftar SDK | Catat semua pustaka pihak ketiga beserta versinya | Developer |
| Cek dokumentasi SDK | Baca penjelasan data yang dikumpulkan tiap SDK dari penyedianya | Developer |
| Cek izin aplikasi | Bandingkan izin di manifest dengan jenis data di formulir, misalnya izin lokasi atau kontak | Developer |
| Cek alur bisnis | Data apa yang dikirim ke server, CRM, atau pihak lain | Pemilik produk |
| Cocokkan | Pastikan formulir, kebijakan privasi, dan perilaku aplikasi sejalan | Pemilik produk dan legal |

Panduan Android Developers juga memberi contoh penanda yang perlu diperhatikan, seperti izin tertentu yang dideklarasikan, API yang dipakai, dan perilaku seperti menentukan lokasi dari alamat IP. Panduan itu menegaskan daftarnya tidak lengkap, jadi tetap perlu pengecekan oleh tim yang memahami aplikasinya.

## Akibat bila formulir tidak akurat

Halaman bantuan Play Console menyatakan bahwa developer sendiri yang bertanggung jawab atas deklarasi yang lengkap dan akurat di halaman aplikasinya, dan aplikasi yang tidak patuh dapat dikenai penegakan kebijakan. Panduan Android Developers menambahkan bahwa hanya developer yang memiliki semua informasi untuk mengisi formulir ini.

Di luar risiko dari Google, jawaban yang tidak akurat juga merugikan kepercayaan. Calon pelanggan B2B atau tim pengadaan bisa membaca bagian ini sebelum memutuskan memakai aplikasi Anda.

Formulir juga perlu diperbarui setiap kali aplikasi berubah, misalnya saat menambah SDK baru, fitur lokasi, atau integrasi ke sistem lain. Jadikan peninjauan formulir sebagai bagian dari daftar periksa setiap rilis.

## Kaitan dengan kebijakan privasi dan UU PDP

Formulir keamanan data, kebijakan privasi, dan kewajiban hukum adalah tiga hal yang saling terkait:

- **Formulir keamanan data** adalah ringkasan terstruktur untuk Google Play.
- **Kebijakan privasi** adalah penjelasan lengkap untuk pengguna, dan menurut Google wajib ada sebelum formulir bisa diselesaikan.
- **UU Pelindungan Data Pribadi (UU PDP)** mengatur kewajiban perusahaan yang memproses data pribadi di Indonesia.

Ketiganya harus menceritakan hal yang sama. Kalau formulir menyatakan aplikasi tidak membagikan data ke pihak ketiga, kebijakan privasi tidak boleh menyebut sebaliknya. Ringkasan kewajiban UU PDP yang relevan untuk kanal digital perusahaan kami bahas di [UU PDP untuk website perusahaan](/uu-pdp-untuk-website-perusahaan/). Untuk keputusan hukum, misalnya dasar pemrosesan data atau perjanjian dengan pihak ketiga, konsultasikan dengan konsultan hukum.

## Kesalahan yang sering terjadi

- **Menjawab "tidak mengumpulkan data" padahal ada SDK analitik atau laporan error.** Fungsi SDK seperti itu pada dasarnya mengirim data keluar dari perangkat, jadi cek dokumentasinya.
- **Formulir diisi sekali lalu dilupakan.** Rilis berikutnya menambah fitur baru tanpa memperbarui deklarasi.
- **Kebijakan privasi berupa templat umum** yang tidak sesuai dengan data yang sebenarnya dikumpulkan aplikasi.
- **Developer vendor mengisi tanpa melibatkan pemilik produk.** Vendor tahu kodenya, tetapi perusahaan yang tahu ke mana data dikirim setelah masuk server.
- **Tidak menyediakan cara meminta penghapusan data**, padahal formulir menanyakannya secara langsung.

## Pertanyaan yang sering muncul

**Apakah aplikasi yang tidak mengumpulkan data tetap harus mengisi formulir keamanan data?** Ya. Menurut halaman bantuan Play Console, aplikasi yang tidak mengumpulkan data pengguna tetap wajib mengisi formulir ini.

**Bagaimana kalau data dikumpulkan oleh SDK, bukan oleh kode kami sendiri?** Tetap harus dicantumkan. Google menegaskan deklarasi mencakup data yang dikumpulkan lewat pustaka atau SDK pihak ketiga.

**Apakah aplikasi untuk pengujian internal perlu mengisi?** Menurut halaman bantuan Play Console, aplikasi yang hanya aktif di jalur pengujian internal tidak perlu mengisi formulir ini. Begitu aplikasi naik ke jalur lain, formulir perlu dilengkapi.

## Langkah berikutnya

Minta developer Anda membuat daftar semua SDK pihak ketiga di aplikasi beserta data yang dikumpulkan masing-masing, lalu bandingkan dengan jawaban formulir keamanan data yang sekarang tampil di Play Store. Perbedaan sekecil apa pun sebaiknya diperbaiki sebelum rilis berikutnya.

Kalau Anda sedang merencanakan aplikasi Android untuk perusahaan dan ingin dibantu dari pengembangan sampai terbit di Google Play, lihat layanan [aplikasi Play Store BikininAja](https://bikininaja.com/layanan/aplikasi-play-store).
