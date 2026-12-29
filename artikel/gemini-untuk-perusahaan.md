---
judul: Gemini untuk Perusahaan: Cara Pakai di Workspace dengan Aman
ringkas: Gemini untuk perusahaan bisa dipakai lewat Google Workspace dengan perlindungan data bisnis. Pelajari beda akun, kontrol admin, dan aturan pakainya.
slug: gemini-untuk-perusahaan
tanggal: 2027-01-02 08:00
kategori: Otomatisasi
tag: gemini, google workspace, ai, keamanan data, admin console
kata_kunci: gemini untuk perusahaan
penulis: BikininAja
status: terbit
---

Gemini untuk perusahaan sebaiknya dipakai lewat akun Google Workspace milik perusahaan, bukan lewat akun Gmail pribadi karyawan. Di edisi Workspace yang memenuhi syarat, Google menyatakan data pelanggan tidak dipakai untuk melatih model tanpa izin, isi kerja tidak ditinjau manusia di luar organisasi, dan admin bisa mengatur siapa yang boleh memakai Gemini. Yang tetap jadi tugas perusahaan: menentukan data apa yang boleh dimasukkan, dan memastikan hasil AI dicek orang sebelum dipakai.

Topik ini sedang dicari banyak orang. "Gemini AI" masuk urutan ketiga daftar Tren Teratas [Google Year in Search 2026 Indonesia](https://ppc.land/dollar-exchange-rate-ranks-second-in-indonesias-2026-google-trends/). Minatnya belum turun: di Google Trends, "gemini" masih masuk daftar Sedang Trending Indonesia dengan lebih dari 20 ribu penelusuran dalam tujuh hari terakhir (dilihat 23 Desember 2026). Artikel ini untuk pemilik dan manajer perusahaan yang karyawannya sudah memakai Gemini, atau sedang menimbang untuk mulai.

## Gemini untuk perusahaan: akun pribadi dan akun kantor berbeda

Banyak karyawan mencoba Gemini dengan akun Gmail pribadi, lalu menempelkan isi email klien, penawaran harga, atau data karyawan. Masalahnya, perlindungan data versi bisnis berlaku untuk akun Workspace dengan edisi yang memenuhi syarat, bukan untuk akun pribadi.

Halaman bantuan admin Google menyebut aplikasi Gemini datang dengan perlindungan data tingkat perusahaan di sebagian besar edisi Workspace. Untuk pengguna di edisi itu, percakapan dan file yang diunggah tidak dipakai untuk meningkatkan model AI dan tidak ditinjau oleh peninjau manusia. Pengguna yang mengakses Gemini tanpa edisi yang memenuhi syarat tidak mendapat perlindungan yang sama.

| Hal | Akun pribadi | Akun Workspace edisi yang memenuhi syarat |
|---|---|---|
| Siapa yang mengatur | Karyawan sendiri | Admin perusahaan |
| Pakai data untuk melatih model | Mengikuti ketentuan akun pribadi | Tidak, tanpa izin pelanggan |
| Ditinjau manusia | Bisa, sesuai ketentuan akun pribadi | Tidak |
| Bisa dimatikan per divisi | Tidak | Bisa, lewat Admin console |
| Jejak saat karyawan keluar | Tetap di akun pribadi | Akun dikelola perusahaan |

## Apa kata Google soal data perusahaan

Komitmen resmi ada di [Generative AI in Google Workspace Privacy Hub](https://knowledge.workspace.google.com/admin/generative-ai/generative-ai-in-google-workspace-privacy-hub). Tiga poin yang paling relevan untuk perusahaan:

- **Tidak dipakai melatih model tanpa izin.** Google menulis bahwa Workspace tidak memakai data pelanggan untuk melatih model tanpa izin atau instruksi pelanggan. Prompt juga dihitung sebagai data pelanggan.
- **Tidak ditinjau manusia.** Isi kerja Anda tidak ditinjau manusia atau dipakai untuk pelatihan AI di luar domain Anda tanpa izin.
- **Tetap di dalam organisasi.** Interaksi dengan Gemini tetap di dalam organisasi Anda dan tidak dibagikan keluar tanpa izin.

Satu hal yang perlu dicatat: Privacy Hub menyebut komitmen ini berlaku untuk edisi Workspace yang memenuhi syarat. Sebelum perusahaan mengandalkannya, cek edisi langganan Anda di Admin console.

## Kabar terbaru: Gemini masuk paket Business Workspace

Pada 16 Desember 2026, Google mengumumkan [Gemini for business untuk paket Business Workspace](https://workspaceupdates.googleblog.com/2026/12/bringing-gemini-agent-and-new-admin-controls-to-Google-Workspace-Business-plans.html). Ringkasnya:

- **Business Standard dan Business Plus** mendapat Gemini di web dan ponsel, serta di dalam Gmail, Docs, Drive, Calendar, Chat pesan langsung, dan Workspace Studio. Di dua paket ini Gemini juga bisa menjalankan tugas bertahap dan tugas terjadwal, serta memakai konektor yang disetujui admin.
- **Business Starter** mendapat Gemini di web dan ponsel saja.
- **Pelanggan lama** dengan langganan langsung tetap dalam posisi mati sampai admin menyalakannya sekali. Pelanggan baru langsung menyala saat peluncuran sampai ke domainnya.
- **Model pihak ketiga dan kredit bayar sesuai pemakaian** mati secara bawaan.
- **Google Vault, Data Regions, dan Google Takeout mandiri** belum berlaku untuk fitur ini saat peluncuran.

Peluncurannya bertahap sampai Januari 2027. Kalau perusahaan Anda memakai Vault untuk keperluan arsip atau hukum, poin terakhir itu penting dibahas dulu dengan tim TI atau legal sebelum Gemini dibuka untuk semua orang.

## Cara admin mengatur akses Gemini

Admin tidak harus membuka Gemini untuk seluruh perusahaan sekaligus. Menurut [panduan admin Google](https://support.google.com/a/answer/14571493?hl=en), langkahnya:

1. Masuk ke Google Admin console.
2. Buka **Menu**, lalu **Generative AI**, lalu **Gemini app**.
3. Di **User access**, pilih apakah semua pengguna boleh memakai, atau atur per unit organisasi atau grup.
4. Di **Service status**, nyalakan atau matikan layanan untuk semua orang atau unit tertentu.

Perubahan bisa butuh sampai 24 jam untuk berlaku. Pola yang biasanya aman: nyalakan dulu untuk satu divisi kecil, misalnya tim marketing atau admin penjualan, lalu buka ke divisi lain setelah aturan pakai jelas.

## Contoh pemakaian Gemini untuk perusahaan

Gemini paling berguna untuk pekerjaan yang hasilnya mudah dicek ulang oleh orang:

- **Merangkum utas email panjang** sebelum rapat dengan klien.
- **Membuat draf penawaran atau surat** dari poin yang ditulis sales, lalu dirapikan manusia.
- **Merapikan data di Sheets**, misalnya menyeragamkan nama kota atau memisahkan kolom.
- **Membuat ringkasan dokumen** di Drive, misalnya spesifikasi teknis dari vendor.

Untuk alur yang harus berjalan sama setiap hari, misalnya kirim notifikasi saat ada pesanan masuk, otomatisasi berbasis aturan sering lebih tepat. Contohnya ada di artikel [Apps Script Google Sheets untuk notifikasi email otomatis](/apps-script-google-sheets/) dan [AppSheet untuk perusahaan](/appsheet-untuk-perusahaan/).

## Aturan internal yang perlu dibuat

Perlindungan dari Google tidak menggantikan aturan di dalam perusahaan. Alat yang aman tetap bisa dipakai dengan cara yang tidak aman, misalnya data dimasukkan lewat akun yang salah. Aturan sederhana yang bisa dimulai:

- **Wajib pakai akun kantor.** Larang memasukkan data perusahaan ke Gemini lewat akun pribadi.
- **Daftar data terlarang.** Misalnya nomor KTP, data gaji, dan data kesehatan karyawan, kecuali ada alasan kerja yang jelas.
- **Cek manusia sebelum kirim.** Semua draf untuk klien, harga, dan angka teknis dibaca ulang oleh penanggung jawab.
- **Catat siapa pemiliknya.** Tunjuk satu orang di TI atau operasional yang mengatur akses dan menjawab pertanyaan karyawan.

Kalau Gemini dipakai untuk mengolah data pelanggan atau karyawan, aturan ini sebaiknya diselaraskan dengan kewajiban di [UU PDP untuk website perusahaan](/uu-pdp-untuk-website-perusahaan/).

## Kesalahan yang sering terjadi

- **Menganggap semua Gemini sama.** Perlindungan data bergantung pada jenis akun dan edisi, bukan pada nama aplikasinya.
- **Membuka akses untuk semua orang di hari pertama.** Lebih aman bertahap per divisi.
- **Memakai hasil AI tanpa dibaca.** Gemini bisa salah, terutama untuk angka, nama, dan detail teknis.
- **Lupa soal arsip.** Cek dulu apakah fitur yang dipakai sudah tercakup Vault kalau perusahaan butuh arsip.

## Pertanyaan yang sering muncul

**Apakah data perusahaan dipakai Google untuk melatih Gemini kalau kami memakai Workspace?** Menurut Privacy Hub Google, untuk edisi yang memenuhi syarat, data pelanggan tidak dipakai melatih model tanpa izin atau instruksi pelanggan.

**Apakah karyawan boleh memakai Gemini dengan akun Gmail pribadi untuk urusan kantor?** Sebaiknya tidak. Akun pribadi tidak mendapat perlindungan data versi bisnis dan tidak bisa diatur admin.

**Bagaimana cara mematikan Gemini untuk divisi tertentu di perusahaan?** Lewat Admin console, menu Generative AI, lalu Gemini app. Atur akses per unit organisasi atau grup.

**Apakah paket Business Starter bisa memakai Gemini di dalam Gmail?** Menurut pengumuman 16 Desember 2026, Business Starter mendapat Gemini di web dan ponsel. Gemini di dalam Gmail, Docs, dan aplikasi lain disebut untuk Business Standard dan Business Plus.

## Langkah berikutnya

Minggu ini, cek dua hal di Admin console: edisi Workspace yang perusahaan pakai, dan status akses Gemini app saat ini. Lalu tulis satu halaman aturan pakai berisi empat poin di atas, dan bagikan ke divisi yang akan memakai pertama.

Kalau Anda ingin Gemini, Sheets, dan alur kerja perusahaan disambungkan jadi proses yang rapi, lihat layanan [otomatisasi Sheet BikininAja](https://bikininaja.com/layanan/otomatisasi-sheet).
