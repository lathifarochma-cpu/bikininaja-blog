---
judul: Google Tag Manager untuk Perusahaan: Rapi dan Terkendali
ringkas: Google Tag Manager memudahkan pengelolaan tag di website perusahaan. Pahami container, tag, pemicu, pratinjau, izin, versi, dan aturan agar tidak liar.
slug: google-tag-manager-untuk-perusahaan
tanggal: 2026-12-22 15:00
kategori: Website
tag: gtm, tag website, pelacakan konversi, governance, google analytics
kata_kunci: google tag manager
penulis: BikininAja
status: terbit
---

Google Tag Manager (GTM) adalah sistem pengelolaan tag dari Google untuk memasang dan mengelola tag pelacakan di website, misalnya tag Google Analytics, Google Ads, dan Meta Pixel, tanpa harus mengubah kode website setiap kali ada tag baru. Untuk perusahaan, manfaat terbesarnya bukan hanya kecepatan, tetapi kendali: siapa boleh mengubah apa, perubahan apa yang sedang tayang, dan bagaimana kembali ke versi sebelumnya bila ada yang rusak.

Artikel ini untuk pemilik dan manajer perusahaan yang website-nya dikelola beberapa pihak sekaligus, misalnya tim internal, vendor website, dan agensi iklan.

## Komponen dasar Google Tag Manager

Menurut [pengantar Tag Manager dari Google](https://support.google.com/tagmanager/answer/6102821?hl=en), container adalah kumpulan tag, pemicu, variabel, dan konfigurasi terkait yang dipasang di website atau aplikasi. Google juga menyebut bahwa biasanya cukup satu akun Tag Manager per perusahaan atau organisasi, dan satu akun bisa mengelola tag untuk beberapa website.

Setelah dua potong kode container dipasang di setiap halaman, tag dikelola dari antarmuka web GTM. Isi container terdiri dari:

| Komponen | Fungsi | Contoh |
|---|---|---|
| Tag | Potongan kode yang berjalan di halaman, biasanya mengirim data ke pihak ketiga | Tag Google Analytics, tag konversi Google Ads |
| Pemicu (trigger) | Mendengarkan peristiwa dan menentukan kapan tag berjalan | Halaman terima kasih dimuat, klik tombol WhatsApp |
| Variabel | Tempat nilai yang bisa berubah, dipakai di pemicu atau tag | URL halaman, teks tombol yang diklik |
| Data layer | Wadah data sementara yang bisa dibaca tag, pemicu, dan variabel | Jenis formulir yang dikirim |

Definisi di atas merujuk pada halaman bantuan Google tentang komponen Tag Manager. Satu catatan penting dari Google: data layer tidak otomatis bertahan antarhalaman, jadi informasi yang dibutuhkan perlu dikirim ulang di setiap halaman.

## Mode pratinjau: uji sebelum tayang

Kesalahan tag sering tidak terlihat oleh pengunjung, tetapi merusak data. Karena itu, setiap perubahan sebaiknya diuji dulu. Menurut [halaman bantuan Google tentang pratinjau dan debug](https://support.google.com/tagmanager/answer/6107056?hl=en), mode pratinjau memungkinkan Anda menjelajah website seolah-olah draf container sudah dipasang. Website terhubung ke Tag Assistant sehingga Anda bisa melihat tag mana yang berjalan, urutannya, dan pemicu mana yang menjalankannya atau kenapa tag tidak berjalan.

Caranya: dari ruang kerja, klik Preview, masukkan URL website, lalu klik Connect. Sesi pratinjau hanya terlihat di browser tempat pratinjau diaktifkan, tetapi bisa dibagikan ke rekan lewat menu Share di Tag Assistant.

Kebiasaan yang baik: uji setiap tag baru dengan mengisi formulir sungguhan di website, lalu periksa apakah tag konversi berjalan tepat sekali dan hanya di halaman yang benar.

## Ruang kerja, versi, dan rollback

GTM punya mekanisme yang mirip dengan pengelolaan dokumen bersama. Menurut [halaman bantuan Google tentang publikasi dan versi](https://support.google.com/tagmanager/answer/6107163?hl=en):

- **Ruang kerja (workspace)** menyimpan perubahan yang belum diterbitkan. Perubahan baru berlaku di website setelah diterbitkan.
- **Versi** adalah potret konfigurasi container pada waktu tertentu. Setiap penerbitan juga mencatat versi.
- **Riwayat penerbitan** menunjukkan kapan versi tayang dan siapa yang menerbitkannya.
- **Rollback:** buka Versions, pilih versi lama, lalu Action dan Publish. Bisa juga memakai Set as Latest Version untuk menjadikan versi lama sebagai draf yang bisa diedit.

Halaman yang sama menyebut fitur persetujuan (approval) hanya tersedia di Google Tag Manager 360.

### Biasakan nama dan catatan versi

Saat menerbitkan, isi nama versi dan deskripsi yang jelas, misalnya "Tambah tag konversi formulir penawaran". Ketika ada masalah dua bulan kemudian, catatan ini menghemat banyak waktu.

## Izin pengguna di Google Tag Manager

Menurut halaman bantuan Google tentang pengelolaan pengguna, izin di GTM ada di dua tingkat.

**Tingkat akun:**

- **User:** melihat informasi dasar akun.
- **Administrator:** membuat container baru dan mengubah izin pengguna.

**Tingkat container:**

| Izin | Yang bisa dilakukan |
|---|---|
| No access | Tidak melihat container |
| Read | Melihat tag, pemicu, dan variabel tanpa mengubah |
| Edit | Membuat ruang kerja dan mengubah isi, tanpa membuat versi atau menerbitkan |
| Approve | Membuat versi, ruang kerja, dan perubahan, tanpa menerbitkan |
| Publish | Semua di atas, termasuk menerbitkan |

Pembagian ini sangat berguna untuk perusahaan. Agensi iklan bisa diberi Edit untuk menyiapkan tag, sementara izin Publish dipegang tim internal atau satu pihak yang bertanggung jawab atas website.

## Governance: supaya website tidak penuh tag liar

Tanpa aturan, container perusahaan lama-lama penuh tag yang tidak jelas pemiliknya: tag agensi lama, tag uji coba, piksel platform yang sudah tidak dipakai. Akibatnya data membingungkan dan website bisa memuat kode yang tidak perlu. Aturan sederhana yang bisa diterapkan:

1. **Satu pemilik.** Akun GTM dibuat dengan email perusahaan, dan minimal dua orang internal memegang izin Administrator.
2. **Izin bertingkat.** Vendor dan agensi diberi Edit, penerbitan dipegang pihak yang ditunjuk.
3. **Konvensi nama.** Misalnya format "Platform - Jenis - Keterangan", seperti "GA4 - Event - Kirim Formulir". Ini contoh, pilih format yang konsisten.
4. **Wajib pratinjau.** Tidak ada penerbitan tanpa uji di mode pratinjau.
5. **Catatan versi wajib diisi.**
6. **Audit berkala.** Setiap kuartal, tinjau tag yang ada. Tanyakan untuk setiap tag: siapa yang memakai, untuk apa, dan apakah masih aktif.
7. **Cabut akses** ketika kerja sama dengan vendor atau agensi selesai.

Kalau perusahaan memakai Meta Ads, langkah dasar pemasangan piksel ada di panduan [cara pasang Meta Pixel](/cara-pasang-meta-pixel/). Apa pun cara pasangnya, pastikan piksel hanya terpasang satu kali, tidak di kode website dan di GTM sekaligus. Untuk Google Analytics, penyiapan event lead yang rapi akan membuat laporan lebih berguna, dan data itu bisa diteruskan ke [dashboard laporan marketing dengan Looker Studio](/dashboard-laporan-marketing-looker-studio/).

## Kesalahan yang sering terjadi

- **Tag dipasang dobel.** Tag Analytics ada di kode website sekaligus di GTM, sehingga data tercatat ganda.
- **Pemicu terlalu luas.** Tag konversi berjalan di semua halaman, bukan hanya halaman terima kasih.
- **Semua orang punya izin Publish.** Tidak jelas siapa yang mengubah apa.
- **Container milik agensi.** Ketika kerja sama selesai, perusahaan harus membangun ulang dari nol.
- **Tidak pernah dibersihkan.** Tag lama terus berjalan walaupun platformnya sudah tidak dipakai.

## Pertanyaan yang sering muncul

**Apakah Google Tag Manager membuat website lambat?** Selain kode container itu sendiri, setiap tag yang Anda tambahkan ikut berjalan di halaman. Container yang penuh tag tidak terpakai bisa menambah beban. Periksa kecepatan website dengan panduan [cara cek kecepatan website](/cara-cek-kecepatan-website/).

**Apakah agensi iklan perlu izin Publish?** Tidak selalu. Izin Edit sudah cukup untuk menyiapkan tag, lalu penerbitan dilakukan pihak internal setelah dicek di mode pratinjau.

**Bagaimana kalau tag yang baru diterbitkan merusak sesuatu?** Terbitkan ulang versi sebelumnya dari menu Versions. Itu sebabnya catatan versi yang jelas penting.

## Langkah berikutnya

Buka Admin di akun GTM Anda dan lihat daftar pengguna: siapa saja yang memegang izin Publish dan Administrator, dan apakah semuanya masih bekerja sama dengan perusahaan.

Kalau Anda sedang menyiapkan website perusahaan yang pelacakannya rapi sejak awal, lihat layanan [website dan landing page BikininAja](https://bikininaja.com/layanan/website-landing-page).
