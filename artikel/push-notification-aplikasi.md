---
judul: Push Notification Aplikasi: Cara Kerja, Izin, dan Etika
ringkas: Push notification aplikasi lewat Firebase Cloud Messaging dan APNs, aturan izin di Android 13 ke atas dan iOS, serta contoh notifikasi yang berguna.
slug: push-notification-aplikasi
tanggal: 2026-12-25 17:00
kategori: Aplikasi
tag: firebase cloud messaging, android, ios, aplikasi internal, notifikasi
kata_kunci: push notification aplikasi
penulis: BikininAja
status: terbit
---

Push notification aplikasi adalah pesan singkat yang dikirim server Anda ke ponsel pengguna dan muncul di layar walaupun aplikasi sedang tidak dibuka. Di balik layar, pesan itu biasanya dikirim lewat Firebase Cloud Messaging (FCM), yang meneruskannya ke Android lewat layanan Google Play dan ke iPhone lewat Apple Push Notification service (APNs). Sejak Android 13, dan sejak lama di iOS, pengguna harus memberi izin dulu, jadi kapan dan bagaimana Anda meminta izin sama pentingnya dengan isi notifikasinya.

Artikel ini untuk perusahaan yang punya atau sedang membangun aplikasi, baik aplikasi internal untuk tim lapangan maupun aplikasi untuk pelanggan B2B, misalnya pemesanan ulang, pelacakan pengiriman, atau portal servis.

## Cara kerja push notification aplikasi

Menurut [gambaran arsitektur Firebase Cloud Messaging](https://firebase.google.com/docs/cloud-messaging/fcm-architecture), alurnya terdiri dari beberapa komponen:

1. **Pembuatan pesan.** Pesan bisa disusun lewat Notifications composer di konsol Firebase. Untuk otomatisasi penuh dan semua jenis pesan, Firebase menyebut permintaan pesan harus dibuat di lingkungan server tepercaya, misalnya Cloud Functions atau server aplikasi Anda sendiri dengan Firebase Admin SDK.
2. **Backend FCM.** Menerima permintaan, menyebarkan pesan ke banyak perangkat lewat topik, dan membuat metadata seperti ID pesan.
3. **Lapisan transportasi platform.** Meneruskan pesan ke perangkat. Untuk Android, lapisan ini terbatas pada perangkat Android dengan Google Play Services. Untuk perangkat Apple memakai APNs, dan untuk aplikasi web memakai protokol web push.
4. **SDK di perangkat.** Menampilkan notifikasi atau memproses pesan sesuai kondisi aplikasi, sedang dibuka atau di latar belakang.

Setiap aplikasi yang terpasang mendaftar ke FCM dan mendapat **registration token**, yaitu penanda unik untuk instalasi aplikasi itu. Server Anda menyimpan token ini untuk mengirim pesan ke perangkat yang tepat.

### Apa artinya untuk perusahaan

- **Butuh server atau fungsi cloud.** Notifikasi otomatis, misalnya "pesanan Anda sudah dikirim", dipicu dari sistem Anda, bukan diketik manual.
- **Token harus dikelola.** Token disimpan per pengguna dan diperbarui saat berubah, supaya notifikasi tidak salah alamat.
- **Topik untuk pesan massal.** Misalnya semua teknisi wilayah tertentu berlangganan satu topik.

## Izin notifikasi di Android 13 ke atas

Menurut [dokumentasi Android Developers tentang izin runtime notifikasi](https://developer.android.com/develop/ui/views/notifications/notification-permission), Android 13 (API level 33) menambahkan izin runtime POST_NOTIFICATIONS untuk mengirim notifikasi yang tidak dikecualikan. Poin pentingnya:

- **Aplikasi yang menargetkan Android 13 ke atas** punya kendali penuh kapan dialog izin muncul. Untuk pemasangan baru, notifikasi mati secara bawaan sampai Anda meminta izin dan pengguna menyetujuinya.
- **Aplikasi yang masih menargetkan 12L atau lebih rendah** akan memunculkan dialog izin secara otomatis, biasanya saat aplikasi pertama dibuka. Kalau pengguna menekan "Jangan izinkan" sekali saja, mereka tidak akan ditanya lagi sampai aplikasi dipasang ulang atau aplikasi diperbarui agar menargetkan Android 13 ke atas.
- **Kalau ditolak,** aplikasi tidak bisa mengirim notifikasi kecuali termasuk pengecualian, misalnya notifikasi sesi media.
- **Cek sebelum mengirim.** Dokumentasi menyarankan memeriksa apakah notifikasi aktif sebelum mengirim, dan mengingatkan bahwa pengguna bisa melihat berapa banyak notifikasi yang dikirim aplikasi per hari serta mencabut izin kapan saja.

### Kapan sebaiknya meminta izin

Dokumentasi Android menyarankan membiarkan pengguna mengenal aplikasi dulu, lalu meminta izin dalam konteks yang jelas, dipicu oleh tindakan pengguna. Contoh yang disebut antara lain saat pengguna mengetuk tombol lonceng notifikasi, atau saat mengirim pesanan. Untuk aplikasi B2B, contohnya:

- Setelah pelanggan membuat pesanan: "Aktifkan notifikasi untuk menerima kabar pengiriman?"
- Saat teknisi pertama kali menerima tugas: "Aktifkan notifikasi agar tugas baru langsung masuk."

## Izin notifikasi di iOS

Di iPhone, notifikasi juga harus diizinkan pengguna. Menurut [panduan Firebase untuk aplikasi platform Apple](https://firebase.google.com/docs/cloud-messaging/ios/certs), langkah utamanya:

- **Unggah kunci autentikasi APNs** ke konsol Firebase. Minimal satu kunci diperlukan, dan kunci dibuat di Apple Developer Member Center.
- **Daftarkan aplikasi untuk notifikasi jarak jauh,** saat aplikasi dibuka atau di titik alur yang Anda pilih.
- **Minta izin pengguna** untuk menampilkan peringatan, lencana (badge), dan suara.
- **Uji di perangkat sungguhan.** Panduan Firebase menyebut pengguna harus menerima permintaan izin notifikasi jarak jauh di perangkat Apple.

Prinsip konteks yang sama berlaku: jelaskan manfaatnya dulu sebelum dialog sistem muncul.

## Notifikasi yang berguna vs yang mengganggu

| Berguna | Mengganggu |
|---|---|
| Status pesanan berubah: dikonfirmasi, dikirim, tiba | Promosi umum setiap hari |
| Tugas baru ditugaskan ke teknisi | Pengingat membuka aplikasi tanpa alasan |
| Persetujuan menunggu, misalnya penawaran atau pengajuan biaya | Notifikasi yang sama dikirim berkali-kali |
| Tagihan jatuh tempo besok | Pesan di tengah malam yang tidak mendesak |

Pertanyaan sederhana sebelum mengirim: apakah penerima perlu tahu ini sekarang, dan apakah mereka bisa langsung bertindak dari notifikasi ini? Kalau jawabannya tidak, mungkin lebih cocok sebagai ringkasan harian atau email.

## Contoh untuk aplikasi internal dan pelanggan B2B

### Aplikasi internal

- **Tim lapangan:** tugas survei atau pemasangan baru, perubahan jadwal, pengingat laporan foto.
- **Gudang:** stok bahan mencapai batas minimum, permintaan barang keluar menunggu persetujuan.
- **Manajer:** pengajuan cuti atau biaya menunggu persetujuan.

### Aplikasi pelanggan B2B

- **Pemesanan ulang:** pesanan dikonfirmasi, barang dikirim, nomor resi tersedia.
- **Servis dan perawatan:** jadwal kunjungan teknisi besok, laporan servis siap diunduh.
- **Keuangan:** faktur baru terbit, pembayaran sudah diterima.

Kalau aplikasi Anda berbentuk web, sebagian kebutuhan ini juga bisa dicapai lewat PWA. Perbedaannya dibahas di artikel [apa itu PWA](/apa-itu-pwa/). Untuk aplikasi Android yang dirilis di toko resmi, langkahnya ada di panduan [cara upload aplikasi ke Play Store](/cara-upload-aplikasi-ke-play-store/).

## Daftar periksa sebelum mengaktifkan notifikasi

1. Aplikasi menargetkan Android 13 ke atas agar Anda bisa memilih waktu meminta izin.
2. Ada layar penjelasan singkat sebelum dialog izin sistem.
3. Server atau fungsi cloud siap mengirim pesan dan menyimpan registration token.
4. Setiap jenis notifikasi punya alasan dan pemicu yang jelas.
5. Pengguna bisa mengatur jenis notifikasi di dalam aplikasi.
6. Ada jam tenang untuk notifikasi yang tidak mendesak.

## Kesalahan yang sering terjadi

- **Meminta izin di layar pertama.** Pengguna belum tahu manfaatnya dan cenderung menolak.
- **Satu saluran untuk semua pesan.** Promosi bercampur dengan notifikasi penting, akhirnya semua dimatikan.
- **Token tidak diperbarui.** Notifikasi gagal terkirim tanpa ada yang sadar.
- **Isi notifikasi terlalu umum.** "Ada info baru untuk Anda" tidak memberi alasan untuk membuka aplikasi.

## Pertanyaan yang sering muncul

**Apakah push notification aplikasi bisa dikirim tanpa izin pengguna?** Untuk aplikasi yang menargetkan Android 13 ke atas, notifikasi mati secara bawaan sampai pengguna memberi izin, kecuali untuk jenis yang dikecualikan. Di iPhone, pengguna juga harus menyetujui permintaan izin.

**Apakah Firebase Cloud Messaging bisa untuk Android dan iPhone sekaligus?** Bisa. Menurut dokumentasi Firebase, FCM meneruskan pesan lewat lapisan transportasi Android, APNs untuk perangkat Apple, dan web push untuk aplikasi web. Untuk iPhone, Anda perlu mengunggah kunci autentikasi APNs ke Firebase.

**Seberapa sering sebaiknya mengirim notifikasi?** Tidak ada angka baku. Kirim saat penerima perlu tahu dan bisa bertindak. Dokumentasi Android mengingatkan bahwa pengguna bisa melihat jumlah notifikasi harian aplikasi dan mencabut izin kapan saja.

## Langkah berikutnya

Tulis daftar kejadian di bisnis Anda yang benar-benar perlu diketahui pengguna saat itu juga, misalnya pesanan dikirim atau tugas baru. Daftar itu menjadi dasar jenis notifikasi dan pemicunya sebelum ada satu baris kode pun.

Kalau Anda sedang merencanakan aplikasi internal atau aplikasi pelanggan, lihat [layanan aplikasi Play Store dari BikininAja](https://bikininaja.com/layanan/aplikasi-play-store).
