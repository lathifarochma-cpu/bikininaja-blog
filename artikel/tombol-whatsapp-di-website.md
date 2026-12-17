---
judul: Tombol WhatsApp di Website: Cara Pasang untuk UMKM
ringkas: Tombol WhatsApp di website cukup memakai tautan wa.me resmi. Ini format nomor yang benar, pesan otomatis, kode tombol, dan cara mengecek kliknya.
slug: tombol-whatsapp-di-website
tanggal: 2026-12-14 13:20
kategori: Website
tag: whatsapp, website umkm, wa.me, click to chat, google analytics
kata_kunci: tombol whatsapp di website
penulis: BikininAja
status: terbit
---

Tombol WhatsApp di website bisa dipasang tanpa aplikasi tambahan dan tanpa biaya: cukup buat tautan resmi `wa.me` berisi nomor WhatsApp usaha Anda, lalu jadikan tautan itu sebuah tombol. Saat pengunjung mengetuknya, WhatsApp terbuka dan langsung mengarah ke chat dengan nomor Anda, bisa sekaligus dengan pesan pembuka yang sudah terisi. Yang sering salah justru hal kecil: format nomor, pesan yang tidak di-encode, dan tombol yang tidak pernah dicek apakah benar-benar diklik.

Artikel ini membahas langkahnya dari awal sampai tombol bisa dipantau. Cocok untuk Anda yang sudah punya website atau [landing page untuk iklan](/landing-page-untuk-iklan/) dan ingin calon pembeli langsung chat, bukan sekadar melihat-lihat.

## Kenapa tombol WhatsApp penting untuk website UMKM

Untuk banyak usaha kecil, pertanyaan calon pembeli datang lewat chat, bukan lewat formulir. Website yang hanya mencantumkan nomor dalam bentuk teks memaksa pengunjung menyalin nomor, membuka WhatsApp, menyimpan kontak, lalu mengetik dari nol. Setiap langkah tambahan adalah kesempatan bagi calon pembeli untuk berhenti.

Tombol yang tepat memotong semua langkah itu menjadi satu ketukan. Ditambah pesan pembuka yang sudah terisi, admin juga langsung tahu konteksnya, misalnya produk apa yang ditanyakan atau dari halaman mana orang itu datang.

Dari pengalaman kami merapikan website usaha kecil, masalah yang paling sering ditemukan bukan "belum ada tombol", tapi tombol yang mengarah ke nomor salah, nomor pribadi yang sudah tidak aktif, atau tautan yang rusak di HP tertentu. Jadi selain memasang, Anda juga perlu mengujinya.

## Format tautan wa.me yang benar

WhatsApp menyediakan fitur bernama *click to chat*. Menurut [panduan resmi WhatsApp tentang click to chat](https://whatsapp.com/faq/en/general/26000030), formatnya adalah:

```
https://wa.me/<nomor>
```

Nomor ditulis lengkap dalam format internasional. Aturannya:

- Awali dengan kode negara. Untuk Indonesia, kode negaranya 62.
- Buang angka nol di depan nomor lokal. Jadi `0812...` menjadi `62812...`.
- Jangan pakai tanda plus, tanda kurung, spasi, atau tanda hubung.

Contoh penulisan:

| Nomor yang biasa ditulis | Di tautan wa.me |
|---|---|
| 0812-3456-7890 | `https://wa.me/6281234567890` |
| +62 812 3456 7890 | `https://wa.me/6281234567890` |
| (031) 123-4567 | Tidak cocok, karena nomor telepon rumah biasanya tidak memakai WhatsApp |

Nomor di atas hanya contoh. Pakai nomor WhatsApp usaha Anda sendiri, dan pastikan nomor itu aktif di WhatsApp atau WhatsApp Business. Panduan WhatsApp menyebut tautan ini hanya bekerja kalau nomor tujuan punya akun WhatsApp yang aktif.

## Menambahkan pesan otomatis di tombol

Tautan wa.me bisa membawa pesan yang langsung terisi di kolom chat. Formatnya:

```
https://wa.me/6281234567890?text=pesan-yang-sudah-di-encode
```

"Di-encode" artinya karakter khusus diubah ke format yang aman untuk alamat web. Contoh paling umum: spasi menjadi `%20`. Jadi pesan "Halo, saya mau tanya harga" ditulis:

```
https://wa.me/6281234567890?text=Halo%2C%20saya%20mau%20tanya%20harga
```

Tanda koma menjadi `%2C`. Kalau tidak mau repot, ketik pesan Anda di situs pengubah URL encoding mana saja, atau minta pembuat website menyiapkannya.

Beberapa tips menulis pesan pembuka:

- **Sebut konteksnya.** "Halo, saya lihat paket katering harian di website" lebih membantu admin daripada sekadar "Halo".
- **Bedakan per halaman.** Tombol di halaman produk A dan produk B sebaiknya membawa pesan berbeda, supaya admin langsung tahu yang ditanyakan.
- **Jangan terlalu panjang.** Pengunjung bisa menghapus atau mengubahnya sebelum mengirim, jadi cukup satu kalimat.

Kalau pesan masuk sudah rapi, Anda bisa melanjutkannya dengan [pesan otomatis WhatsApp Business](/pesan-otomatis-whatsapp-business/) untuk menyambut pelanggan atau membalas di luar jam kerja.

## Cara pasang tombol WhatsApp di website

Caranya tergantung platform website Anda, tapi intinya sama: buat tombol, lalu isi tautannya dengan alamat wa.me tadi.

### Pembuat website (Wix, WordPress, Google Sites, dan sejenisnya)

Hampir semua pembuat website punya elemen tombol. Tambahkan tombol, beri tulisan yang jelas, lalu tempel tautan wa.me di kolom tautan. Kalau ada pilihan "buka di tab baru", aktifkan, supaya halaman website Anda tetap terbuka di belakang.

### Website dengan kode HTML

Kalau website Anda ditulis dengan HTML, tombol paling sederhana bisa seperti ini:

```html
<a href="https://wa.me/6281234567890?text=Halo%2C%20saya%20mau%20tanya%20harga"
   target="_blank" rel="noopener" class="tombol-wa">
  Chat via WhatsApp
</a>
```

Ganti nomor dan pesannya. `rel="noopener"` adalah kebiasaan baik untuk tautan yang dibuka di tab baru.

### Tombol melayang di pojok layar

Banyak website memasang tombol bulat yang selalu terlihat di pojok kanan bawah. Contoh CSS dasarnya:

```css
.tombol-wa {
  position: fixed;
  right: 16px;
  bottom: 16px;
  padding: 12px 18px;
  border-radius: 999px;
  background: #25D366;
  color: #fff;
  font-weight: 600;
  text-decoration: none;
}
```

Tombol melayang praktis, tapi cek di HP: jangan sampai menutupi tombol lain, misalnya tombol beli atau menu.

### Pakai tulisan, bukan hanya ikon

Ikon WhatsApp saja kadang membingungkan, apalagi untuk pembaca layar dan pengunjung yang lebih tua. Tulisan seperti "Chat via WhatsApp" atau "Tanya stok lewat WhatsApp" lebih jelas. Kalau memakai ikon tanpa tulisan, tambahkan label yang bisa dibaca mesin, misalnya atribut `aria-label`.

## Cek klik tombol WhatsApp di Google Analytics

Tombol yang tidak diukur sulit dinilai. Kalau website Anda memakai Google Analytics 4, ada kabar baik: menurut [panduan Google Analytics tentang pengukuran yang disempurnakan](https://support.google.com/analytics/answer/9216061?hl=en), setiap klik pada tautan yang mengarah ke domain lain otomatis tercatat sebagai event `click`. Karena `wa.me` adalah domain milik WhatsApp, klik tombol Anda ikut tercatat, lengkap dengan parameter seperti `link_domain` dan `link_url`.

Syaratnya, fitur *enhanced measurement* (pengukuran yang disempurnakan) menyala. Cara mengeceknya di GA4:

1. Buka **Admin**, lalu **Data streams** (aliran data).
2. Pilih aliran data website Anda.
3. Pastikan sakelar **Enhanced measurement** dalam posisi aktif.

Setelah itu, Anda bisa melihat event `click` dengan `link_domain` bernilai `wa.me` di laporan event. Angka ini menunjukkan berapa kali tombol diklik, bukan berapa pesan yang benar-benar terkirim, karena pengunjung masih bisa batal setelah WhatsApp terbuka. Untuk menghitung chat yang benar-benar masuk, cocokkan dengan catatan admin.

Kalau website Anda dipakai sebagai tujuan iklan, data klik ini juga bisa dijadikan dasar konversi. Untuk iklan Meta yang langsung membuka chat tanpa lewat website, pelajari juga [iklan klik ke WhatsApp](/iklan-klik-ke-whatsapp/).

## Daftar cek sebelum tombol dinyatakan beres

| Yang dicek | Cara cek | Tanda beres |
|---|---|---|
| Nomor | Klik tombol dari HP | Chat terbuka ke nomor usaha yang benar |
| Pesan pembuka | Lihat kolom chat setelah terbuka | Kalimat tampil utuh, tanpa kode aneh |
| Tampilan di HP | Buka website di HP | Tombol terlihat dan tidak menutupi tombol lain |
| WhatsApp Web | Klik dari laptop | WhatsApp Web atau aplikasi desktop terbuka |
| Pengukuran | Klik sekali, lalu cek laporan realtime GA4 | Ada event `click` ke `wa.me` |
| Admin | Kirim pesan uji | Admin menerima dan tahu cara membalas |

Lakukan cek ini setiap kali nomor admin berganti. Nomor lama yang lupa diganti di website membuat calon pembeli menghubungi nomor yang tidak lagi dipantau, dan pemilik usaha sering tidak menyadarinya.

## Pertanyaan yang sering muncul

**Seperti apa format tautan wa.me yang benar?** Format click to chat dari WhatsApp memakai alamat wa.me diikuti nomor dalam format internasional. Panduan resmi dan contohnya ada di artikel ini.

**Bisakah pesan pembuka terisi otomatis?** Bisa. Tautan wa.me bisa membawa pesan yang langsung terisi di kolom chat.

**Bagaimana mengecek klik tombol WhatsApp?** Kalau memakai Google Analytics 4, klik pada tautan ke domain lain otomatis tercatat lewat pengukuran yang disempurnakan. Daftar cek ada di bagian akhir artikel.

## Langkah berikutnya

Mulailah dari satu tombol di halaman yang paling sering dikunjungi, pastikan nomor dan pesannya benar, lalu pantau kliknya selama beberapa minggu. Kalau klik tinggi tapi chat sedikit, periksa pesan pembuka dan kecepatan balasan admin. Kalau klik rendah, periksa posisi tombol dan isi halamannya.

Kalau Anda ingin dibantu menyiapkan website yang rapi lengkap dengan tombol WhatsApp dan pengukurannya, lihat [layanan website dan landing page BikininAja](https://bikininaja.com/layanan/website-landing-page) atau baca dulu [pertanyaan yang sering diajukan](https://bikininaja.com/faq).
