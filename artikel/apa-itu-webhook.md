---
judul: Apa Itu Webhook? Penjelasan untuk Pemilik Bisnis
ringkas: Apa itu webhook dan kenapa penting agar lead iklan langsung masuk ke CRM atau WhatsApp sales? Penjelasan tanpa istilah rumit, plus soal keamanan.
slug: apa-itu-webhook
tanggal: 2026-12-19 12:00
kategori: Otomatisasi
tag: otomatisasi, integrasi, crm, lead iklan, keamanan data
kata_kunci: apa itu webhook
penulis: BikininAja
status: terbit
---

Apa itu webhook? Webhook adalah cara sebuah aplikasi mengirim kabar otomatis ke aplikasi lain begitu sesuatu terjadi. Misalnya, saat calon pembeli mengisi formulir iklan, platform iklan langsung mengirim data prospek itu ke alamat milik sistem Anda, lalu sistem meneruskannya ke CRM atau WhatsApp tim sales. Tidak ada yang perlu mengunduh file atau mengecek dashboard setiap jam.

Artikel ini untuk pemilik dan manajer yang tidak harus menulis kode, tetapi perlu memahami istilah ini saat berdiskusi dengan tim IT atau vendor, terutama ketika lead dari iklan sering terlambat ditindaklanjuti.

## Webhook dengan bahasa sehari-hari

Bayangkan dua cara mengetahui apakah paket sudah sampai di kantor:

- **Cara pertama:** Anda menelepon resepsionis setiap 30 menit untuk bertanya. Ini mirip **polling lewat API**: sistem Anda bertanya berulang kali ke aplikasi lain, "ada data baru belum?"
- **Cara kedua:** resepsionis langsung mengirim pesan begitu paket datang. Ini **webhook**: aplikasi sumber yang mengabari Anda saat kejadian terjadi.

Stripe, penyedia pembayaran, menjelaskan di [dokumentasi webhook Stripe](https://docs.stripe.com/webhooks) bahwa setelah alamat penerima (endpoint) didaftarkan, Stripe mengirim data secara real-time ke alamat itu saat suatu kejadian terjadi, dalam format JSON lewat HTTPS. Meta menggambarkan hal serupa: saat kolom yang Anda langgani berubah, Meta mengirim permintaan ke alamat endpoint Anda berisi data perubahan itu.

## Apa itu webhook dibanding API polling

| Aspek | Webhook | Polling lewat API |
|---|---|---|
| Siapa yang memulai | Aplikasi sumber mengirim saat ada kejadian | Sistem Anda bertanya secara berkala |
| Kecepatan data sampai | Segera setelah kejadian | Tergantung jarak antarpengecekan |
| Beban sistem | Hanya saat ada data | Tetap bertanya walau tidak ada data baru |
| Yang perlu disiapkan | Alamat penerima yang selalu aktif dan aman | Jadwal pengecekan dan kunci akses API |
| Risiko utama | Data palsu kalau tidak diverifikasi, data terlewat kalau server mati | Data terlambat, kuota API habis |

Keduanya tidak saling meniadakan. Banyak integrasi memakai webhook untuk kabar cepat, lalu API untuk mengambil detail lengkap atau mencocokkan data yang mungkin terlewat.

## Contoh alur: lead iklan langsung ke sales

Ini contoh alur umum untuk perusahaan yang memakai formulir prospek di iklan:

1. Calon pembeli mengisi formulir prospek di iklan.
2. Platform iklan mengirim webhook ke alamat penerima milik Anda, berisi penanda prospek baru.
3. Sistem penerima memverifikasi bahwa kiriman itu memang dari platform tersebut.
4. Sistem mengambil detail prospek bila perlu, lalu menyimpannya ke CRM atau spreadsheet.
5. Sistem mengirim notifikasi ke WhatsApp tim sales yang bertugas, lengkap dengan nama perusahaan dan kebutuhannya.

Hasilnya, sales bisa menghubungi prospek dalam hitungan menit, bukan menunggu rekap harian. Alur lengkap dari iklan ke CRM kami bahas di artikel [integrasi lead iklan ke CRM](/integrasi-lead-iklan-ke-crm/). Kalau notifikasi dikirim lewat WhatsApp resmi perusahaan, dasar-dasarnya ada di [WhatsApp Business API untuk perusahaan](/whatsapp-business-api-untuk-perusahaan/).

## Keamanan: kenapa tanda tangan harus diperiksa

Alamat penerima webhook bisa diakses dari internet. Artinya, siapa pun yang mengetahui alamatnya bisa mencoba mengirim data palsu. Stripe menulis bahwa tanpa verifikasi, penyerang bisa mengirim kejadian palsu untuk memicu tindakan seperti memproses pesanan, memberi akses akun, atau mengubah data.

Karena itu, platform besar menandatangani setiap kiriman:

- **Meta** menandatangani notifikasi dengan header `X-Hub-Signature-256` berbasis SHA256 dan App Secret aplikasi Anda. Di [panduan memulai webhook Meta](https://developers.facebook.com/docs/graph-api/webhooks/getting-started), Meta menyebut Anda tidak wajib memvalidasi kiriman, tetapi sebaiknya melakukannya.
- **GitHub** memakai header yang sama dan meminta perbandingan tanda tangan dilakukan dengan metode "constant time", bukan perbandingan biasa, untuk mengurangi risiko serangan tertentu.
- **Stripe** menyertakan stempel waktu di tanda tangan agar kiriman lama yang disadap tidak bisa diputar ulang. Pustaka resminya memakai toleransi bawaan 5 menit.

Prinsip lain yang muncul di dokumentasi resmi tersebut:

- **Wajib HTTPS dengan sertifikat valid.** Meta menyebut sertifikat self-signed tidak didukung.
- **Balas cepat.** Stripe meminta endpoint segera mengembalikan status sukses sebelum menjalankan proses yang berat. Meta meminta balasan `200 OK`.
- **Siap menerima data ganda.** Meta mencoba kirim ulang kiriman yang gagal selama 36 jam, Stripe hingga tiga hari di mode live. Sistem Anda perlu mengenali data yang sama agar prospek tidak tercatat dua kali.
- **Jangan bergantung pada urutan.** Stripe menyebut urutan kiriman tidak dijamin.
- **Simpan kunci rahasia dengan aman.** GitHub mengingatkan agar token rahasia tidak ditulis langsung di kode atau disimpan di repositori.

Data prospek berisi nama, nomor telepon, dan email, jadi juga terkait perlindungan data pribadi. Konteks hukumnya kami bahas umum di [UU PDP untuk website perusahaan](/uu-pdp-untuk-website-perusahaan/). Untuk keputusan kepatuhan, konsultasikan dengan konsultan hukum.

## Pertanyaan untuk vendor sebelum memakai webhook

Anda tidak perlu memahami kodenya. Cukup ajukan pertanyaan berikut dan minta jawaban tertulis:

1. **Data apa saja yang dikirim, dan ke mana disimpan?** Minta daftar kolomnya.
2. **Apakah setiap kiriman diverifikasi tanda tangannya?** Jawaban yang Anda cari: ya, dengan kunci rahasia dari platform.
3. **Apa yang terjadi kalau server penerima mati?** Apakah ada antrean, pencatatan error, atau pengecekan ulang lewat API?
4. **Bagaimana mencegah prospek tercatat ganda?**
5. **Siapa yang menerima peringatan kalau integrasi berhenti?** Integrasi yang gagal diam-diam sering baru ketahuan berhari-hari kemudian.
6. **Di mana kunci rahasia disimpan, dan siapa yang punya akses?**
7. **Bagaimana cara menguji tanpa mengganggu data asli?** Stripe dan Meta sama-sama menyediakan cara mengirim kejadian uji.

## Kesalahan yang sering terjadi

- **Endpoint tanpa verifikasi.** Integrasi berjalan, tetapi siapa pun bisa menyuntikkan prospek palsu.
- **Proses berat sebelum membalas.** Platform menganggap pengiriman gagal, lalu mengirim ulang, dan data jadi ganda.
- **Tidak ada pemantauan.** Token kedaluwarsa atau server pindah, dan lead berhenti masuk tanpa ada yang tahu sampai sales bertanya.
- **Semua kejadian dilanggani.** Stripe menyarankan hanya menerima jenis kejadian yang dibutuhkan agar server tidak terbebani.

## Pertanyaan yang sering muncul

**Apakah webhook sama dengan API?** Tidak persis. Webhook adalah kiriman otomatis dari aplikasi sumber saat ada kejadian, sedangkan API biasanya dipanggil oleh sistem Anda untuk meminta atau mengirim data. Keduanya sering dipakai bersama.

**Apakah perusahaan perlu server sendiri untuk menerima webhook?** Perlu alamat penerima yang selalu aktif dan memakai HTTPS. Bisa berupa server sendiri, layanan cloud, atau alat otomatisasi yang menyediakan alamat penerima.

**Apakah webhook pasti aman?** Tidak otomatis. Keamanannya bergantung pada verifikasi tanda tangan, HTTPS, penyimpanan kunci rahasia, dan pemantauan. Tanyakan hal-hal itu ke vendor Anda.

## Langkah berikutnya

Catat berapa lama rata-rata jeda antara prospek mengisi formulir iklan dan sales pertama kali menghubunginya. Kalau jedanya dihitung dalam jam atau hari, itu tanda alur lead Anda layak diotomatiskan.

Kalau Anda ingin lead dari iklan langsung sampai ke WhatsApp tim sales, lihat [Lead Router dari BikininAja](https://bikininaja.com/layanan/lead-router) atau layanan [otomatisasi sheet](https://bikininaja.com/layanan/otomatisasi-sheet) untuk pencatatan prospek.
