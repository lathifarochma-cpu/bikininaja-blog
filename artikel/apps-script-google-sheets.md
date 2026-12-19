---
judul: Apps Script Google Sheets: Notifikasi Email Otomatis
ringkas: Apps Script Google Sheets bisa mengirim email otomatis saat ada data baru dari formulir. Pelajari pemicu, contoh kode, kuota resmi, dan batasannya.
slug: apps-script-google-sheets
tanggal: 2026-12-27 12:00
kategori: Otomatisasi
tag: google sheets, google apps script, otomatisasi, notifikasi email, google form
kata_kunci: apps script google sheets
penulis: BikininAja
status: terbit
---

Apps Script Google Sheets adalah cara menambahkan otomatisasi ke spreadsheet dengan kode JavaScript yang berjalan di server Google, tanpa perlu server sendiri. Contoh paling umum: setiap ada permintaan penawaran baru dari Google Form yang masuk ke sheet, Apps Script langsung mengirim email ke tim sales berisi detail permintaan tersebut. Untuk tim kecil sampai menengah, ini sering cukup sebelum perusahaan membutuhkan CRM atau sistem khusus.

Artikel ini untuk perusahaan yang sudah memakai Google Sheets untuk mencatat prospek, pesanan, atau permintaan internal, dan ingin mengurangi pekerjaan menyalin dan meneruskan data secara manual.

## Apa itu Apps Script

Menurut [ringkasan Apps Script di Google for Developers](https://developers.google.com/apps-script/overview), Apps Script adalah platform pengembangan aplikasi cepat untuk membuat aplikasi bisnis yang terhubung dengan Google Workspace. Kodenya ditulis di editor langsung dari peramban, disimpan di Drive, dan dijalankan di server Google.

Beberapa hal yang bisa dilakukan menurut halaman tersebut:

- Menambahkan menu khusus, dialog, dan sidebar di Google Sheets, Docs, dan Forms.
- Membuat fungsi khusus dan makro untuk Sheets.
- Berinteraksi dengan layanan Google lain seperti Gmail, Calendar, dan Drive.
- Menerbitkan aplikasi web sederhana.

Untuk spreadsheet, cara termudah adalah skrip yang terikat ke file. Menurut dokumentasi Google tentang skrip terikat, buka spreadsheet lalu klik **Extensions** (Ekstensi) > **Apps Script**. Skrip yang dibuat dari sana melekat pada spreadsheet tersebut.

## Pemicu (trigger) di Apps Script Google Sheets

Pemicu adalah aturan yang membuat fungsi berjalan sendiri saat sesuatu terjadi. Menurut [panduan pemicu yang dapat dipasang (installable triggers)](https://developers.google.com/apps-script/guides/triggers/installable), Google Sheets mendukung beberapa jenis pemicu:

| Pemicu | Kapan berjalan | Contoh pemakaian |
|---|---|---|
| Open | Saat pengguna dengan akses edit membuka spreadsheet | Menampilkan menu khusus |
| Edit | Saat pengguna mengubah nilai di sel | Mencatat waktu perubahan status |
| Change | Saat struktur berubah, misalnya tab atau kolom ditambah | Pemantauan perubahan struktur |
| Form submit | Saat ada jawaban formulir yang masuk ke spreadsheet | Notifikasi permintaan baru |
| Time-driven | Pada waktu atau interval tertentu, dari tiap menit sampai sebulan sekali | Laporan harian otomatis |

Beberapa catatan penting dari halaman yang sama:

- Pemicu yang dapat dipasang bisa memanggil layanan yang butuh otorisasi, misalnya mengirim email.
- Pemicu selalu berjalan atas nama akun orang yang membuatnya, walaupun peristiwanya dipicu orang lain.
- Pemicu tidak berjalan karena perubahan yang dibuat oleh skrip lain atau permintaan API. Artinya, baris yang ditambahkan oleh sistem lain lewat API tidak akan memicu pemicu edit.
- Waktu pemicu berbasis waktu bisa sedikit diacak oleh Apps Script dalam jam yang dipilih.

Poin kedua penting untuk perusahaan: buat pemicu dari akun kerja yang memang bertanggung jawab atas otomatisasi, bukan akun pribadi karyawan yang bisa saja keluar.

## Contoh: kirim email notifikasi saat ada baris baru dari formulir

Misalkan Anda punya Google Form permintaan penawaran yang jawabannya masuk ke Google Sheets. Cara menyambungkannya kami bahas di panduan [rekap pesanan Google Form](/rekap-pesanan-google-form/). Kita ingin tim sales mendapat email berisi semua isian setiap kali ada permintaan baru.

### 1. Tulis fungsinya

Buka spreadsheet tujuan jawaban formulir, klik **Extensions** > **Apps Script**, lalu ganti isi editor dengan kode berikut:

```javascript
function kirimNotifikasi(e) {
  const penerima = 'sales@example.com'; // ganti dengan email tim Anda
  const data = e.namedValues;
  const perusahaan = data['Nama Perusahaan'] ? data['Nama Perusahaan'][0] : '-';
  const isi = Object.keys(data)
    .map(function (kolom) {
      return kolom + ': ' + data[kolom].join(', ');
    })
    .join('\n');
  MailApp.sendEmail(penerima, 'Permintaan baru: ' + perusahaan, isi);
}
```

Penjelasan singkat:

- `e` adalah objek peristiwa yang dikirim pemicu. Menurut dokumentasi Google tentang objek peristiwa, untuk pemicu Form submit di Sheets, `e.namedValues` berisi pasangan nama pertanyaan dan jawabannya, dan setiap jawaban berbentuk array. Karena itu kode memakai `[0]` dan `join`.
- `'Nama Perusahaan'` harus sama persis dengan judul pertanyaan di formulir Anda. Kalau tidak ada, subjek email memakai tanda strip.
- `MailApp.sendEmail(penerima, subjek, isi)` mengirim email teks biasa. Dokumentasi Google menyebut metode ini membutuhkan izin mengirim email atas nama Anda.

### 2. Pasang pemicunya

Fungsi di atas tidak akan berjalan sendiri sebelum pemicunya dipasang. Langkahnya menurut panduan Google:

1. Di editor Apps Script, klik **Triggers** di sisi kiri.
2. Klik **Add Trigger** di kanan bawah.
3. Pilih fungsi `kirimNotifikasi`, sumber peristiwa dari spreadsheet, dan jenis peristiwa pengiriman formulir.
4. Klik **Save**, lalu setujui permintaan izin dari Google.

### 3. Uji coba

Isi formulir sekali dengan data contoh. Jangan menjalankan fungsi langsung dari tombol Run di editor, karena saat dijalankan manual tidak ada objek peristiwa `e`, sehingga kode akan error. Kalau email tidak masuk, periksa riwayat eksekusi dan pesan kesalahan di editor Apps Script, lalu cek apakah judul pertanyaan di kode sudah sama dengan di formulir.

Catatan: pemicu Form submit hanya berjalan untuk jawaban dari formulir. Baris yang Anda ketik manual di sheet tidak akan mengirim notifikasi.

## Kuota dan batasan yang perlu diketahui

Apps Script punya kuota harian yang membatasi seberapa banyak skrip boleh bekerja. Menurut [halaman kuota layanan Google untuk Apps Script](https://developers.google.com/apps-script/guides/services/quotas), angkanya per Desember 2026:

| Kuota | Akun konsumen (gmail.com) | Akun Google Workspace |
|---|---|---|
| Penerima email per hari | 100 | 1.500 |
| Total waktu jalan pemicu per hari | 90 menit | 6 jam |
| Waktu jalan per eksekusi | 6 menit | 6 menit |
| Pemicu per pengguna per skrip | 20 | 20 |
| Panggilan URL Fetch per hari | 20.000 | 100.000 |

Google menyatakan semua kuota bisa dihapus, dikurangi, atau diubah kapan saja tanpa pemberitahuan. Jadi cek ulang halaman tersebut sebelum merancang otomatisasi yang bergantung pada angka ini.

Dua implikasi praktis untuk perusahaan:

- **Pakai akun Google Workspace untuk otomatisasi bisnis.** Batas 100 penerima email per hari di akun gmail.com bisa cepat habis kalau setiap notifikasi dikirim ke beberapa orang.
- **Hitung penerima, bukan email.** Satu email ke lima orang menghabiskan lima jatah penerima. Untuk tim, lebih hemat kirim ke satu alamat grup.

## Kapan perlu solusi lain

Apps Script Google Sheets cocok untuk otomatisasi ringan dengan volume yang terprediksi. Pertimbangkan solusi lain bila:

- **Data harus diolah oleh banyak orang secara bersamaan** dengan hak akses berbeda per baris, misalnya setiap sales hanya boleh melihat prospeknya sendiri.
- **Volume tinggi dan mendekati kuota**, sehingga notifikasi bisa berhenti di tengah hari.
- **Proses kritis yang tidak boleh gagal diam-diam**, misalnya penagihan. Skrip yang error tidak selalu disadari tanpa pemantauan.
- **Prospek datang dari banyak kanal sekaligus**, seperti iklan, WhatsApp, dan website. Di tahap ini, alur seperti yang dibahas di [integrasi lead iklan ke CRM](/integrasi-lead-iklan-ke-crm/) biasanya lebih rapi.
- **Data pribadi pelanggan dalam jumlah besar.** Spreadsheet yang dibagikan terlalu luas berisiko. Tinjau juga kewajiban di [UU PDP untuk website perusahaan](/uu-pdp-untuk-website-perusahaan/).

## Kesalahan yang sering terjadi

- **Pemicu dibuat di akun pribadi.** Saat karyawan itu keluar dan akunnya dinonaktifkan, otomatisasi ikut berhenti.
- **Judul pertanyaan formulir diubah.** Kode yang membaca `namedValues` berdasarkan judul tidak lagi menemukan datanya.
- **Tidak ada yang memantau log eksekusi.** Error berhari-hari tanpa ada yang tahu.
- **Menyimpan kata sandi atau kunci API di dalam kode.** Kode bisa dibaca oleh siapa pun yang punya akses ke proyek skrip, jadi simpan rahasia secara terpisah.

## Pertanyaan yang sering muncul

**Apakah Apps Script berbayar?** Apps Script bisa dipakai dengan akun Google, tetapi tunduk pada kuota harian yang berbeda antara akun gmail.com dan Google Workspace. Angkanya ada di tabel kuota di atas.

**Kenapa skrip error saat saya klik Run?** Fungsi yang memakai objek peristiwa `e` hanya mendapat data saat dipicu oleh pengiriman formulir. Uji dengan mengisi formulir, bukan dengan tombol Run.

**Bisakah notifikasi dikirim ke WhatsApp, bukan email?** Bisa dirancang lewat layanan pihak ketiga atau WhatsApp Business Platform, tetapi butuh integrasi tambahan dan biaya dari penyedianya. Untuk awal, email ke alamat grup adalah cara paling sederhana.

## Langkah berikutnya

Pilih satu laporan atau notifikasi yang paling sering dikerjakan manual oleh tim Anda, misalnya meneruskan permintaan penawaran baru ke sales. Coba otomatisasi itu dulu dengan contoh kode di atas pada salinan spreadsheet, sebelum dipasang di file utama.

Kalau Anda ingin dibantu merancang otomatisasi spreadsheet yang rapi dan mudah dirawat, lihat layanan [otomatisasi Sheet BikininAja](https://bikininaja.com/layanan/otomatisasi-sheet). Untuk menampilkan data yang sudah terkumpul dalam bentuk grafik, baca juga [dashboard laporan marketing dengan Looker Studio](/dashboard-laporan-marketing-looker-studio/).
