---
judul: Email Domain Perusahaan: Pilihan Layanan dan Cara Mengelola
ringkas: Email domain perusahaan membuat tim tampil profesional dan data tetap milik kantor. Bandingkan Google Workspace, Microsoft 365, dan email hosting.
slug: email-domain-perusahaan
tanggal: 2026-12-20 15:00
kategori: Website
tag: email bisnis, google workspace, microsoft 365, record mx, offboarding
kata_kunci: email domain perusahaan
penulis: BikininAja
status: terbit
---

Email domain perusahaan adalah alamat email yang memakai nama domain milik perusahaan, misalnya sales@namaperusahaan.co.id, bukan alamat dari layanan email gratis. Manfaat utamanya dua: pembeli lebih mudah percaya bahwa email benar-benar dari perusahaan Anda, dan akun email beserta isinya dikendalikan perusahaan, bukan oleh masing-masing karyawan. Untuk menjalankannya, Anda perlu domain, layanan email (misalnya Google Workspace, Microsoft 365, atau email bawaan hosting), dan pengaturan record MX di DNS domain.

Artikel ini untuk pemilik dan manajer perusahaan yang ingin mulai memakai email domain, atau ingin merapikan email yang sudah ada, termasuk saat karyawan keluar.

## Mengapa perusahaan perlu email domain

- **Kepercayaan pembeli B2B.** Bagian pengadaan biasanya waspada terhadap penawaran dari alamat email gratis. Alamat dengan nama domain perusahaan sejalan dengan website, kop surat, dan dokumen penawaran.
- **Data tetap milik perusahaan.** Kalau tim sales memakai email pribadi, riwayat percakapan dengan pelanggan ikut pergi saat mereka keluar.
- **Alamat yang konsisten.** Alamat fungsi seperti sales@ atau info@ tetap sama walaupun orang yang memegangnya berganti.
- **Syarat layanan lain.** Beberapa layanan meminta email kantor yang sesuai domain perusahaan, misalnya pendaftaran akun developer aplikasi untuk organisasi.

Email domain paling kuat bila domainnya juga tercatat atas nama perusahaan. Kalau Anda belum memilih domain, baca dulu panduan [website company profile perusahaan](/website-company-profile-perusahaan/).

## Pilihan layanan email domain perusahaan

Ada tiga pilihan yang paling umum. Harga tidak kami cantumkan karena berubah dan berbeda per paket; cek halaman resmi masing-masing penyedia.

| Aspek | Google Workspace | Microsoft 365 | Email bawaan hosting |
|---|---|---|---|
| Aplikasi email | Gmail | Outlook dan Exchange Online | Webmail hosting atau aplikasi email biasa |
| Aplikasi kerja lain | Drive, Docs, Meet, Calendar | OneDrive, Word, Excel, Teams | Umumnya tidak ada |
| Pengelolaan akun | Konsol admin terpusat | Pusat admin Microsoft 365 | Panel hosting |
| Cocok untuk | Tim yang terbiasa dengan ekosistem Google | Tim yang banyak memakai Office | Kebutuhan sederhana dengan sedikit akun |

### Google Workspace

Email berjalan di Gmail, dengan akun dikelola dari konsol admin. Menurut [panduan Google tentang alias email](https://knowledge.workspace.google.com/admin/users/add-or-delete-an-alternate-email-address-email-alias?hl=en-GB), admin bisa menambahkan hingga 30 alias untuk setiap pengguna tanpa biaya tambahan, dan email yang dikirim ke alias masuk ke kotak masuk utama pengguna itu.

### Microsoft 365

Email berjalan di Exchange Online dan dibuka lewat Outlook. Menurut panduan Microsoft tentang alias email, Anda bisa membuat hingga 400 alias untuk satu pengguna tanpa biaya atau lisensi tambahan. Untuk alamat yang dikelola beberapa orang, seperti info@ atau sales@, Microsoft menyarankan memakai shared mailbox.

### Email bawaan hosting

Banyak paket hosting website menyertakan akun email. Pilihan ini bisa cukup untuk perusahaan dengan sedikit akun dan kebutuhan sederhana. Perhatikan kapasitas penyimpanan, kualitas penyaringan spam, dan siapa yang mengelola panel hosting. Kalau hosting dipegang vendor, pastikan perusahaan tetap punya akses.

## Memahami record MX

Record MX adalah pengaturan di DNS domain yang memberi tahu server pengirim ke mana email untuk domain Anda harus dikirim. Saat Anda memakai layanan email baru, record MX harus diarahkan ke layanan itu.

Menurut [panduan Google tentang record MX untuk Google Workspace](https://knowledge.workspace.google.com/admin/domains/set-up-mx-records-for-google-workspace?hl=en&rd=3&visit_id=639332406511280877-4227614302), Anda menambahkan satu record MX dengan nilai smtp.google.com dan prioritas 1, lalu menghapus record MX lain. Google memperingatkan bahwa email bisa tidak berfungsi dengan benar bila record MX lama atau yang salah tetap ada, dan record baru bisa butuh hingga 72 jam untuk dikenali.

Untuk Microsoft 365, panduan Microsoft menyarankan menambahkan pengguna lebih dulu sebelum mengubah record MX agar email tetap berjalan tanpa gangguan. Setelah record MX diubah, semua email baru untuk domain Anda dikirim ke Microsoft 365, sedangkan email lama tetap berada di penyedia sebelumnya. Nilai record yang tepat ditampilkan di pusat admin untuk domain Anda.

### Daftar periksa sebelum memindahkan email

1. Catat semua akun dan alias yang sedang dipakai di layanan lama.
2. Buat akun yang sama di layanan baru sebelum mengubah record MX.
3. Tentukan cara memindahkan email lama, atau biarkan tetap bisa diakses di layanan lama untuk sementara.
4. Ubah record MX sesuai nilai dari layanan baru, dan hapus record MX lama.
5. Tambahkan record SPF, DKIM, dan DMARC sesuai panduan penyedia. Microsoft menyebut SPF membantu mencegah pemalsuan pengirim, sekaligus mengingatkan bahwa beberapa teknik pemalsuan bisa melewati SPF.
6. Uji kirim dan terima dari beberapa alamat di luar perusahaan.

Pilih waktu yang tenang, misalnya akhir pekan, karena perubahan DNS butuh waktu untuk berlaku.

## Akun per karyawan atau alias

Keputusan ini memengaruhi biaya lisensi dan kerapian data.

- **Akun per karyawan** cocok untuk setiap orang yang mengirim dan menerima email atas namanya sendiri. Setiap akun punya kotak masuk, kata sandi, dan riwayat sendiri.
- **Alias** cocok untuk alamat tambahan yang diarahkan ke satu orang, misalnya nama panggilan atau alamat lama. Google menyebut hanya satu pengguna yang bisa menerima email dari satu alias.
- **Alamat bersama** seperti sales@ atau info@ yang dibaca beberapa orang sebaiknya memakai fitur yang memang dirancang untuk itu: shared mailbox di Microsoft 365, atau delegasi Gmail yang disarankan Google untuk alamat yang dipakai beberapa pengguna.

Untuk tim sales, gabungkan akun pribadi tiap sales dengan satu alamat bersama untuk permintaan penawaran. Dengan begitu prospek tidak hilang saat satu orang cuti atau keluar. Kalau prospek juga banyak masuk lewat WhatsApp, prinsip yang sama berlaku di [Lead Router](https://bikininaja.com/layanan/lead-router).

## Offboarding karyawan: jangan langsung hapus akun

Saat karyawan keluar, akun emailnya berisi percakapan dengan pelanggan dan pemasok yang masih dibutuhkan. Menghapus akun terburu-buru bisa membuat data itu hilang.

Menurut [panduan Microsoft tentang menghapus karyawan yang keluar](https://learn.microsoft.com/en-us/microsoft-365/admin/add-users/remove-former-employee?view=o365-worldwide), langkahnya antara lain: blokir akses masuk, simpan isi kotak surat, hapus data perusahaan dari perangkat seluler, teruskan email atau ubah menjadi shared mailbox, beri akses OneDrive dan Outlook ke karyawan lain, lepaskan lisensi, lalu hapus akun. Setelah akun dihapus, isi OneDrive dan Outlook disimpan selama 30 hari dan akun masih bisa dipulihkan dalam masa itu.

Di Google Workspace, panduan Google menyebut data yang dimiliki pengguna perlu dipindahkan ke pengguna lain sebelum akun dihapus. Akun yang dihapus bisa dipulihkan hingga 20 hari, dan data yang hanya dimiliki pengguna itu tidak bisa dipulihkan setelah terhapus. Kalau ingin menyimpan data, Google menyarankan menangguhkan atau mengarsipkan pengguna.

Daftar periksa offboarding yang bisa Anda pakai:

1. Blokir akses masuk pada hari terakhir kerja.
2. Pindahkan file dan kalender penting ke penanggung jawab baru.
3. Atur penerusan email atau ubah menjadi kotak surat bersama agar email dari pelanggan tetap terbaca.
4. Ganti alamat kontak di website, tanda tangan email tim, dan akun layanan lain yang memakai email karyawan tersebut, termasuk akun registrar domain dan iklan.
5. Lepaskan atau alihkan lisensi.
6. Hapus akun hanya setelah semua data penting dipastikan aman.

## Kesalahan yang sering terjadi

- **Email domain dibuat, tetapi domainnya atas nama vendor.** Perusahaan tidak bisa mengubah record MX tanpa vendor.
- **Record MX lama dibiarkan.** Sebagian email masuk ke layanan lama dan terlewat.
- **Satu akun dipakai bersama dengan satu kata sandi.** Tidak jelas siapa mengirim apa, dan kata sandi beredar ke mana-mana.
- **Akun karyawan keluar langsung dihapus.** Riwayat percakapan dengan pelanggan hilang.

## Pertanyaan yang sering muncul

**Apakah email domain perusahaan harus memakai Google Workspace atau Microsoft 365?** Tidak. Email bawaan hosting juga bisa dipakai. Pilih sesuai jumlah akun, aplikasi kerja yang dibutuhkan, dan siapa yang akan mengelolanya.

**Apakah website ikut terganggu saat record MX diubah?** Record MX hanya mengatur pengiriman email. Pengaturan website memakai record lain, jadi ubah hanya record yang dibutuhkan dan catat nilai lama sebelum mengubah apa pun.

**Apa bedanya alias dan akun terpisah?** Alias adalah alamat tambahan yang masuk ke kotak masuk satu pengguna, sedangkan akun terpisah punya kotak masuk dan kata sandi sendiri. Untuk alamat yang dibaca beberapa orang, pakai fitur kotak surat bersama atau delegasi.

## Langkah berikutnya

Buat daftar semua alamat email yang dipakai tim untuk berhubungan dengan pelanggan, lalu tandai mana yang masih memakai email pribadi. Itu titik awal untuk menentukan berapa akun dan alamat bersama yang Anda butuhkan.

Kalau Anda sedang menyiapkan website perusahaan sekaligus email domainnya, lihat [layanan website dan landing page BikininAja](https://bikininaja.com/layanan/website-landing-page) atau [hubungi kami](https://bikininaja.com/kontak).
