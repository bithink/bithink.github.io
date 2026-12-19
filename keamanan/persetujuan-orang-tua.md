# Persetujuan Orang Tua & Pemberitahuan Privasi — Pelatihan dan Simulasi

Dokumen siap pakai untuk **[Nama Lembaga/Guru]**. Ganti semua placeholder
`[...]` sebelum dipakai. Teks ini disusun mengikuti UU No. 27 Tahun 2022
tentang Pelindungan Data Pribadi (UU PDP), khususnya ketentuan data anak:
pemrosesan data pribadi anak memerlukan persetujuan orang tua/wali dan
dilakukan untuk kepentingan terbaik anak. Teks ini adalah templat
operasional, bukan nasihat hukum; bila lembaga punya penasihat hukum,
minta peninjauan sebelum dipakai massal.

Cara pakai singkat:

1. Kirim **versi WhatsApp** ke orang tua/wali sebelum akun siswa dibuat
   (atau untuk siswa yang sudah berjalan, pada kesempatan pertama).
2. Orang tua membalas setuju/tidak. Catat hasilnya di platform:
   `consent_status` = `sudah`/`belum`, `consent_at` = waktu persetujuan
   (terisi otomatis saat status diubah menjadi `sudah`), `consent_by` =
   nama orang tua/wali yang menyetujui. Kolom ini ada di tabel siswa
   Pelatihan TKA dan Pelatihan TOEFL (lihat `batas-kiriman.sql`).
3. Untuk pendaftaran tatap muka/kelas, gunakan **versi formulir** dan
   simpan tanda tangan/bukti balasannya.
4. Bila orang tua menolak atau menarik persetujuan: hentikan pemrosesan,
   nonaktifkan/hapus akun siswa beserta kehadiran, progres, dan masukan
   terkait (penghapusan siswa menghapus data terkait secara cascade),
   kecuali data yang wajib disimpan menurut hukum.

---

## Versi singkat WhatsApp (siap salin-tempel)

> Assalamu'alaikum Bapak/Ibu, kami dari [Nama Lembaga/Guru].
>
> Untuk mengikuti program pelatihan dan simulasi kami, Ananda [Nama Anak]
> akan memiliki akun belajar pribadi. Data yang kami simpan: nama anak,
> asal sekolah, kelas/track program, nomor WhatsApp orang tua, jadwal
> kehadiran, hasil latihan dan simulasi (skor dan jawaban), serta masukan
> yang dikirim melalui platform.
>
> Data dipakai hanya untuk menjalankan pembelajaran: login siswa,
> mencatat kehadiran dan perkembangan, memberi rekomendasi belajar, dan
> melaporkan perkembangan Ananda kepada Bapak/Ibu. Nama, asal sekolah,
> kelas, dan progres Ananda dapat tampil di Papan Prestasi yang hanya
> dapat dilihat peserta pelatihan yang sudah login, bila Ananda meraih
> badge prestasi. Data disimpan pada server penyedia basis data kami
> (Supabase, region Singapore) dan hanya diakses guru/admin [Nama
> Lembaga/Guru]. Data tidak dijual dan tidak dibagikan untuk iklan.
>
> Bapak/Ibu berhak meminta salinan data Ananda, meminta perbaikan, atau
> meminta penghapusan akun dan datanya kapan saja dengan menghubungi
> [nomor WhatsApp/email kontak]. Data disimpan selama Ananda mengikuti
> program dan paling lama [12 bulan] setelah program berakhir, lalu
> dihapus.
>
> Mohon balas pesan ini dengan **SETUJU** bila Bapak/Ibu menyetujui
> pemrosesan data Ananda seperti di atas, atau **TIDAK** bila tidak
> berkenan. Terima kasih.

Catatan pengiriman: kirim dari nomor resmi lembaga/guru, satu pesan per
orang tua (bukan broadcast berisi data anak lain), dan simpan tangkapan
layar/ekspor balasan sebagai bukti persetujuan.

---

## Versi formulir (pendaftaran / arsip)

### Pemberitahuan Privasi dan Persetujuan Orang Tua/Wali

**Pengendali data:** [Nama Lembaga/Guru], [alamat], kontak privasi:
[nomor WhatsApp] / [email].

**1. Data yang diproses**

- Identitas siswa: nama, asal sekolah, kelas, track/program pelatihan.
- Kontak orang tua/wali: nama dan nomor WhatsApp.
- Aktivitas belajar: jadwal kelas, kehadiran (tanggal membuka sesi),
  progres sesi/aktivitas, skor, jumlah benar/salah, rincian hasil per
  topik/skill, dan jawaban latihan/simulasi.
- Hasil simulasi: nama peserta, kontak yang diisi peserta (bila ada),
  skor, jawaban, dan waktu pengerjaan.
- Masukan dari siswa/orang tua yang dikirim melalui platform.
- Data teknis terbatas: waktu akses/pencatatan di server dan, pada
  kiriman hasil simulasi, jenis peramban (user agent).

Kami **tidak** meminta data sensitif seperti data kesehatan, biometrik,
keuangan, atau identitas kependudukan anak untuk program ini. PIN login
siswa disimpan hanya dalam bentuk hash (tidak dapat dibaca kembali).

**2. Tujuan pemrosesan**

- Membuat dan mengelola akun belajar siswa (ID + PIN).
- Menjalankan pembelajaran: mencatat kehadiran, progres, dan hasil
  latihan/simulasi; memberi rekomendasi topik yang perlu diulang.
- Melaporkan perkembangan anak kepada orang tua/wali, termasuk melalui
  WhatsApp.
- Menampilkan nama, asal sekolah, kelas, dan progres peraih badge pada
  Papan Prestasi yang hanya dapat dilihat peserta yang sudah login.
- Menjaga keamanan platform (mis. membatasi percobaan login) dan
  menindaklanjuti masukan.

Data tidak dijual, tidak dipakai untuk iklan pihak ketiga, dan tidak
dibagikan kepada pihak lain selain penyedia layanan pada poin 3.

**3. Penyimpanan dan pihak pemroses**

Data disimpan pada layanan basis data **Supabase** dengan server di
**region Singapore**; halaman platform dihosting di **GitHub Pages**.
Artinya data diproses/ditransfer ke luar wilayah Indonesia pada penyedia
tersebut, dengan perlindungan kontraktual dan teknis dari penyedia
(enkripsi saat transit, kontrol akses berbasis peran). Akses data siswa
dibatasi untuk guru/admin [Nama Lembaga/Guru] yang berwenang; siswa hanya
dapat mengakses datanya sendiri dan papan prestasi terbatas.

**4. Dasar pemrosesan dan persetujuan**

Pemrosesan data anak dilakukan berdasarkan persetujuan orang tua/wali
sesuai UU PDP dan untuk kepentingan terbaik anak dalam mengikuti program
yang didaftarkan. Persetujuan dapat ditarik kapan saja (poin 6); penarikan
tidak memengaruhi keabsahan pemrosesan sebelum penarikan, tetapi akun
belajar anak akan dinonaktifkan/dihapus karena platform tidak dapat
berjalan tanpa data tersebut.

**5. Masa simpan (retensi)**

Data disimpan selama anak mengikuti program dan paling lama **[12 bulan]**
setelah program berakhir atau akun dinonaktifkan, untuk keperluan laporan
akhir dan audit pembelajaran, lalu dihapus atau dianonimkan. Hasil
simulasi tanpa akun disimpan paling lama **[12 bulan]**. Bukti persetujuan
disimpan selama data terkait masih diproses.

**6. Hak orang tua/wali dan anak**

Sesuai UU PDP, Bapak/Ibu berhak untuk:

- mengetahui dan meminta salinan data pribadi anak yang kami simpan;
- meminta perbaikan data yang tidak akurat;
- meminta penghapusan data/akun anak (penghapusan siswa menghapus
  kehadiran, progres, dan masukan terkait);
- menarik persetujuan dan meminta penghentian pemrosesan;
- mengajukan keberatan atas pemrosesan tertentu;
- mengajukan pengaduan kepada kami dan, bila tidak terselesaikan, kepada
  lembaga pengawas pelindungan data pribadi sesuai peraturan.

Permintaan diajukan ke [nomor WhatsApp/email kontak]. Kami akan
memverifikasi identitas pemohon (untuk mencegah penghapusan oleh pihak
lain) dan menindaklanjuti paling lambat [14 hari kerja].

**7. Keamanan dan insiden**

Kami menerapkan pembatasan akses admin (daftar email admin + autentikasi
dua faktor), verifikasi PIN di server, token sesi siswa berumur pendek,
dan pencatatan waktu server. Apabila terjadi kegagalan pelindungan data
pribadi yang berdampak pada data anak, kami akan memberitahukan orang
tua/wali dan pihak berwenang sesuai kewajiban UU PDP (paling lambat
72 jam sejak diketahui, untuk pemberitahuan kepada lembaga pengawas).

**8. Persetujuan**

Dengan menandatangani formulir ini / membalas SETUJU pada pesan WhatsApp
resmi kami, saya menyatakan:

- saya adalah orang tua/wali sah dari anak bernama **[Nama Anak]**,
  asal sekolah [asal sekolah], kelas [kelas];
- saya telah membaca pemberitahuan di atas dan menyetujui pemrosesan
  data anak saya untuk tujuan-tujuan tersebut, termasuk penyimpanan pada
  server Supabase region Singapore dan penampilan terbatas pada Papan
  Prestasi peserta;
- nomor WhatsApp saya **[nomor WhatsApp]** dapat dihubungi untuk ID/PIN
  siswa dan laporan perkembangan anak.

Nama orang tua/wali: ______________________

Hubungan dengan anak: ______________________

Tanggal: ______________________

Tanda tangan / balasan WhatsApp: ______________________

---

## Catatan operasional untuk admin (tidak dikirim ke orang tua)

- Siswa lama yang belum tercatat persetujuannya berstatus
  `consent_status='belum'`; kejar persetujuan tertulis/balasan WhatsApp,
  lalu ubah menjadi `sudah` dan isi `consent_by` dengan nama orang
  tua/wali. Jangan mengubah status tanpa bukti persetujuan.
- Penarikan persetujuan / permintaan hapus: verifikasi pemohon adalah
  orang tua/wali terdaftar, lalu hapus siswa di studio admin (kehadiran,
  progres, dan masukan ikut terhapus cascade) dan catat tanggal
  penindaklanjutannya di luar platform.
- Laporan perkembangan via WhatsApp hanya ke nomor orang tua anak yang
  bersangkutan; periksa nama anak dan nomor tujuan sebelum mengirim
  ID/PIN atau laporan.
- Tinjau ulang masa simpan [12 bulan] dan hapus data yang melewatinya
  secara berkala; sesuaikan angka placeholder dengan kebijakan lembaga
  sebelum teks ini dipakai.
