#!/usr/bin/env python3
"""Bank soal orisinal Simulasi TKA SD Bahasa Indonesia kelas 4, 5, 6.
90 soal, 30 per kelas: PG biasa 20, MCMA (jawaban benar lebih dari satu) 5,
kategori Benar/Salah 5. Soal berkelompok per stimulus mengikuti blueprint
Perka BSKAP 047/H/AN/2025: teks informasi, teks fiksi, puisi pendek,
teks singkat + bagan/tabel. Semua teks karangan sendiri.
Skema element = kompetensi: Tekstual, Inferensial, Evaluasi.
Jalankan: python3 generate_bank.py  -> menulis bank.js dan memvalidasi."""
import json, random
from collections import Counter

rng = random.Random(20261218)
items = []
T, I, E = "Tekstual", "Inferensial", "Evaluasi"

def add(grade, stimulus, jenis, element, topic, stem, options, answer, expl, typ="pg"):
    items.append(dict(grade=grade, stimulus=stimulus, jenis_teks=jenis,
                      element=element, topic=topic, type=typ, stem=stem,
                      options=options, answer=sorted(answer), explanation=expl))

def pg(grade, stim, jenis, element, topic, stem, correct, distractors, expl):
    opts = [correct] + distractors
    assert len(set(opts)) == 4, (stem, opts)
    rng.shuffle(opts)
    add(grade, stim, jenis, element, topic, stem, opts, [opts.index(correct)], expl, "pg")

def mcma(grade, stim, jenis, element, topic, stem, options, correct_idx, expl):
    add(grade, stim, jenis, element, topic, stem, options, correct_idx, expl, "multi")

def bs(grade, stim, jenis, element, topic, stem, statements, expl):
    add(grade, stim, jenis, element, topic, stem,
        [s for s, _ in statements],
        [i for i, (_, v) in enumerate(statements) if v], expl, "bs")

# ================= KELAS 4 =================
g = 4
S = ("Kebun Kecil di Sekolah Kami\n"
"Di belakang kelas empat ada kebun kecil. Kebun itu ditanami tomat, cabai, "
"dan kangkung. Setiap pagi, dua siswa menyiram tanaman secara bergiliran. "
"Mereka memakai ember kecil dan gayung. Bu Guru mengajarkan cara mencabut "
"rumput liar. Rumput liar membuat tanaman sulit tumbuh. Setelah tiga bulan, "
"tomat mulai berwarna merah. Siswa memetik tomat yang sudah matang. Tomat "
"itu dibagikan kepada semua siswa. Sebagian tomat dijual di kantin sekolah. "
"Uangnya dipakai membeli bibit baru. Siswa merasa senang karena kebun "
"mereka bermanfaat. Mereka berjanji merawat kebun setiap hari. Bu Guru memuji kerja sama mereka. Kebun kecil itu membuat sekolah terasa lebih hijau dan sejuk.")
pg(g,S,"Teks informasi",T,"Informasi tersurat","Tanaman apa saja yang ditanam di kebun sekolah?",
   "Tomat, cabai, dan kangkung",["Tomat, bayam, dan cabai","Kangkung, wortel, dan tomat","Cabai, terong, dan bayam"],
   "Teks menyebut tomat, cabai, dan kangkung.")
pg(g,S,"Teks informasi",T,"Kosakata","Makna kata \"bergiliran\" pada teks adalah …",
   "bergantian",["bersama-sama","terus-menerus","terburu-buru"],
   "Bergiliran berarti bergantian melakukan tugas.")
pg(g,S,"Teks informasi",T,"Urutan peristiwa","Kegiatan yang dilakukan setelah tomat berwarna merah adalah …",
   "memetik tomat yang matang",["menyiram tanaman","menanam bibit baru","mencabut rumput liar"],
   "Setelah tomat merah, siswa memetik tomat yang matang.")
pg(g,S,"Teks informasi",I,"Ide pokok","Ide pokok teks tersebut adalah …",
   "Siswa merawat kebun sekolah dan merasakan manfaatnya",
   ["Tomat berwarna merah setelah tiga bulan","Uang hasil penjualan tomat untuk membeli bibit","Bu Guru mengajarkan cara mencabut rumput"],
   "Seluruh teks bercerita tentang perawatan kebun dan manfaatnya bagi siswa.")
mcma(g,S,"Teks informasi",T,"Informasi tersurat","Pilih semua pernyataan yang sesuai dengan teks.",
     ["Dua siswa menyiram tanaman setiap pagi","Rumput liar membantu tanaman tumbuh",
      "Sebagian tomat dijual di kantin","Uang penjualan dipakai membeli bibit baru",
      "Kebun berada di depan kelas empat"],[0,2,3],
     "Rumput liar justru menghambat pertumbuhan dan kebun berada di belakang kelas.")

S = ("Mencuci Tangan dengan Benar\n"
"Tangan kita sering menyentuh banyak benda. Benda itu mungkin kotor. Kuman "
"tidak dapat dilihat dengan mata. Kuman dapat membuat kita sakit. Karena "
"itu, kita harus mencuci tangan dengan sabun. Cucilah tangan sebelum makan. "
"Cucilah juga setelah bermain dan setelah dari toilet. Basahi tangan dengan "
"air bersih. Gosok telapak dan punggung tangan dengan sabun. Jangan lupa "
"membersihkan sela-sela jari. Gosoklah selama dua puluh detik. Setelah itu, "
"bilas tangan sampai bersih. Keringkan tangan dengan handuk bersih. Tangan "
"yang bersih membuat tubuh tetap sehat. Kita juga harus menjaga kuku tetap pendek. Kuman suka bersembunyi di bawah kuku yang panjang. Biasakan mencuci tangan setiap hari.")
pg(g,S,"Teks informasi",T,"Informasi tersurat","Kapan kita harus mencuci tangan menurut teks?",
   "Sebelum makan dan setelah bermain",["Hanya sebelum tidur","Hanya setelah makan","Saat tangan terlihat kotor saja"],
   "Teks menyebut sebelum makan, setelah bermain, dan setelah dari toilet.")
pg(g,S,"Teks informasi",I,"Sebab-akibat","Mengapa kita harus mencuci tangan dengan sabun?",
   "Karena kuman pada tangan dapat membuat kita sakit",
   ["Karena sabun membuat tangan wangi","Karena air bersih sulit didapat","Karena handuk harus tetap kering"],
   "Kuman yang tidak terlihat dapat menyebabkan sakit.")
pg(g,S,"Teks informasi",T,"Urutan langkah","Langkah setelah menggosok tangan dengan sabun adalah …",
   "membilas tangan sampai bersih",["membasahi tangan","mengeringkan dengan handuk","menyentuh benda lain"],
   "Urutan teks: basahi, gosok, bilas, lalu keringkan.")
pg(g,S,"Teks informasi",I,"Simpulan","Simpulan yang tepat dari teks adalah …",
   "Mencuci tangan dengan benar menjaga tubuh tetap sehat",
   ["Kuman hanya ada di toilet","Sabun lebih penting daripada air","Tangan bersih tidak perlu dikeringkan"],
   "Teks ditutup dengan manfaat tangan bersih bagi kesehatan.")
bs(g,S,"Teks informasi",E,"Kesesuaian informasi","Tentukan Benar atau Salah untuk setiap pernyataan berdasarkan teks.",
   [("Kuman dapat dilihat dengan mata",False),("Tangan digosok dengan sabun selama dua puluh detik",True),
    ("Sela-sela jari juga harus dibersihkan",True),("Tangan dikeringkan dengan handuk bersih",True)],
   "Kuman tidak dapat dilihat dengan mata; pernyataan lain sesuai teks.")

S = ("Layangan Merah Rani\n"
"Rani mempunyai layangan berwarna merah. Layangan itu dibuat oleh ayahnya. "
"Sore itu, Rani bermain di lapangan bersama Dimas. Angin bertiup cukup "
"kencang. Rani memegang benang layangan. Dimas membantu mengangkat layangan. "
"Perlahan-lahan layangan naik ke langit. Rani tertawa senang. Tiba-tiba "
"benang layangan tersangkut di pohon. Rani hampir menangis. Dimas berkata, "
"\"Jangan sedih, kita ambil bersama.\" Mereka menarik benang dengan hati-hati. "
"Akhirnya layangan berhasil turun. Layangan itu tidak rusak. Rani berterima "
"kasih kepada Dimas. Mereka pulang dengan gembira. Di rumah, Rani bercerita kepada ayahnya. Ayah tersenyum mendengar cerita itu. Rani menyimpan layangannya dengan rapi. Besok mereka berjanji bermain lagi di lapangan yang sama.")
pg(g,S,"Teks fiksi",T,"Tokoh dan sifat","Sifat Dimas dalam cerita adalah …",
   "penolong",["pemarah","penakut","pelit"],
   "Dimas membantu Rani mengangkat dan mengambil layangan.")
pg(g,S,"Teks fiksi",T,"Latar tempat","Cerita tersebut terjadi di …",
   "lapangan",["sekolah","pantai","rumah Rani"],
   "Rani dan Dimas bermain layangan di lapangan.")
pg(g,S,"Teks fiksi",I,"Konflik","Masalah yang dialami Rani adalah …",
   "benang layangannya tersangkut di pohon",["layangannya rusak","angin tidak bertiup","Dimas pulang lebih dulu"],
   "Benang layangan tersangkut di pohon sehingga Rani hampir menangis.")
pg(g,S,"Teks fiksi",I,"Amanat","Amanat cerita tersebut adalah …",
   "Saling membantu membuat masalah lebih mudah diselesaikan",
   ["Bermain layangan harus sendirian","Layangan merah adalah yang terbaik","Menangis menyelesaikan masalah"],
   "Rani dan Dimas bekerja sama mengambil layangan.")
mcma(g,S,"Teks fiksi",T,"Informasi tersurat","Pilih semua pernyataan yang sesuai dengan cerita.",
     ["Layangan Rani berwarna merah","Layangan dibuat oleh ibu Rani",
      "Mereka bermain pada sore hari","Layangan akhirnya rusak","Dimas membantu Rani"],[0,2,4],
     "Layangan dibuat ayah Rani dan akhirnya tidak rusak.")
bs(g,S,"Teks fiksi",E,"Kesesuaian antarunsur","Tentukan Benar atau Salah untuk setiap pernyataan berdasarkan cerita.",
   [("Angin bertiup cukup kencang",True),("Rani bermain layangan sendirian",False),
    ("Rani berterima kasih kepada Dimas",True),("Mereka pulang dengan sedih",False)],
   "Rani bermain bersama Dimas dan mereka pulang dengan gembira.")

S = ("Dito Membantu Nenek\n"
"Setiap Minggu pagi, Dito pergi ke rumah nenek. Rumah nenek tidak jauh dari "
"rumah Dito. Nenek tinggal sendirian di rumah itu. Dito membantu menyapu "
"halaman. Ia juga menyiram bunga mawar kesayangan nenek. Setelah bekerja, "
"nenek membuatkan teh hangat. Nenek juga memberi kue pisang. Dito makan kue "
"sambil mendengar cerita nenek. Cerita nenek selalu menarik. Dito senang "
"mendengarnya. Sebelum pulang, Dito mencium tangan nenek. Nenek tersenyum "
"dan berkata, \"Terima kasih, cucuku yang baik.\" Dito pulang dengan hati "
"senang. Ia berjanji datang lagi minggu depan. Di perjalanan pulang, Dito melihat bunga mawar di taman. Ia teringat bunga kesayangan nenek. Dito ingin menanam mawar juga di rumahnya. Ia ingin memberi bunga itu kepada nenek kelak.")
pg(g,S,"Teks fiksi",T,"Informasi tersurat","Kapan Dito pergi ke rumah nenek?",
   "Setiap Minggu pagi",["Setiap sore","Setiap hari libur sekolah","Setiap Sabtu malam"],
   "Teks membuka dengan setiap Minggu pagi.")
pg(g,S,"Teks fiksi",T,"Tokoh dan tindakan","Pekerjaan yang dilakukan Dito di rumah nenek adalah …",
   "menyapu halaman dan menyiram bunga",["memasak kue pisang","membuat teh hangat","menceritakan dongeng"],
   "Dito menyapu halaman dan menyiram bunga mawar.")
pg(g,S,"Teks fiksi",I,"Perasaan tokoh","Perasaan Dito setelah membantu nenek adalah …",
   "senang",["lelah dan marah","sedih","takut"],
   "Dito pulang dengan hati senang.")
pg(g,S,"Teks fiksi",I,"Amanat","Pesan yang dapat diambil dari cerita adalah …",
   "Kita sebaiknya membantu dan menyayangi orang tua",
   ["Rumah nenek harus dekat","Kue pisang paling enak","Cerita nenek selalu menarik"],
   "Dito rajin membantu nenek setiap minggu.")
mcma(g,S,"Teks fiksi",E,"Kesesuaian antarunsur","Pilih semua pernyataan yang sesuai dengan cerita.",
     ["Nenek tinggal sendirian","Dito tinggal bersama nenek",
      "Nenek memberi teh dan kue pisang","Dito berjanji datang lagi","Bunga kesayangan nenek adalah melati"],[0,2,3],
     "Dito hanya berkunjung dan bunga kesayangan nenek adalah mawar.")
bs(g,S,"Teks fiksi",T,"Informasi tersurat","Tentukan Benar atau Salah untuk setiap pernyataan berdasarkan cerita.",
   [("Rumah nenek jauh dari rumah Dito",False),("Dito mendengar cerita sambil makan kue",True),
    ("Dito mencium tangan nenek sebelum pulang",True),("Nenek marah kepada Dito",False)],
   "Rumah nenek tidak jauh dan nenek berterima kasih kepada Dito.")

S = ("Hujan Pagi\n"
"Rintik hujan turun perlahan\n"
"membasahi daun dan jalan\n"
"aku memakai payung merah\n"
"berangkat sekolah dengan cerah\n"
"\n"
"Air mengalir di selokan\n"
"katak bernyanyi kesenangan\n"
"setelah hujan reda nanti\n"
"pelangi datang menghampiri")
pg(g,S,"Puisi",I,"Makna kata","Kata \"rintik\" pada puisi berarti …",
   "hujan yang turun sedikit-sedikit",["hujan sangat deras","angin kencang","awan gelap"],
   "Rintik adalah hujan yang turun perlahan dan sedikit.")
pg(g,S,"Puisi",I,"Perasaan penyair","Perasaan anak dalam puisi adalah …",
   "gembira",["sedih","takut","marah"],
   "Anak berangkat sekolah dengan cerah dan menanti pelangi.")
mcma(g,S,"Puisi",E,"Kesesuaian isi","Pilih semua hal yang disebutkan dalam puisi.",
     ["Daun dan jalan basah","Katak bernyanyi","Petir menyambar","Pelangi datang setelah hujan","Anak memakai jas hujan"],[0,1,3],
     "Petir dan jas hujan tidak disebutkan dalam puisi.")
bs(g,S,"Puisi",E,"Kesesuaian isi","Tentukan Benar atau Salah untuk setiap pernyataan berdasarkan puisi.",
   [("Hujan turun dengan sangat deras",False),("Anak berangkat ke sekolah",True),
    ("Air mengalir di selokan",True),("Pelangi muncul sebelum hujan",False)],
   "Hujan turun perlahan dan pelangi datang setelah hujan reda.")

S = ("Kunjungan ke Perpustakaan Sekolah\n"
"Siswa kelas empat mengunjungi perpustakaan setiap minggu. Berikut catatan "
"buku yang dipinjam selama empat minggu.\n"
"| Minggu | Buku cerita | Buku pelajaran |\n"
"| 1 | 12 | 8 |\n| 2 | 15 | 10 |\n| 3 | 10 | 14 |\n| 4 | 18 | 9 |")
pg(g,S,"Teks dan bagan",T,"Membaca tabel","Buku cerita paling banyak dipinjam pada minggu …",
   "keempat",["pertama","kedua","ketiga"],
   "Minggu keempat buku cerita dipinjam 18, paling banyak.")
pg(g,S,"Teks dan bagan",I,"Membandingkan informasi","Pernyataan yang benar berdasarkan tabel adalah …",
   "Buku cerita lebih banyak dipinjam daripada buku pelajaran pada minggu kedua",
   ["Buku pelajaran selalu lebih banyak dipinjam","Minggu pertama paling banyak meminjam buku","Buku cerita minggu ketiga lebih banyak dari minggu keempat"],
   "Minggu kedua: buku cerita 15, buku pelajaran 10.")
mcma(g,S,"Teks dan bagan",E,"Simpulan dari data","Pilih semua simpulan yang didukung tabel.",
     ["Siswa menyukai buku cerita","Pinjaman buku cerita naik pada minggu keempat",
      "Tidak ada siswa meminjam buku pelajaran","Total pinjaman minggu keempat 27 buku",
      "Perpustakaan tutup pada minggu ketiga"],[0,1,3],
     "Buku pelajaran tetap dipinjam dan perpustakaan tidak disebut tutup.")
bs(g,S,"Teks dan bagan",T,"Membaca tabel","Tentukan Benar atau Salah untuk setiap pernyataan berdasarkan tabel.",
   [("Minggu pertama dipinjam 12 buku cerita",True),("Buku pelajaran minggu keempat ada 18",False),
    ("Total pinjaman minggu kedua 25 buku",True),("Buku cerita minggu ketiga paling banyak",False)],
   "Buku pelajaran minggu keempat 9 dan buku cerita terbanyak pada minggu keempat.")

# ================= KELAS 5 =================
g = 5
S = ("Perpustakaan Keliling di Desa Sukamaju\n"
"Setiap hari Sabtu, sebuah mobil berhenti di balai Desa Sukamaju. Mobil itu "
"adalah perpustakaan keliling dari kabupaten. Di dalamnya tersusun lebih "
"dari lima ratus buku. Ada buku cerita, buku pelajaran, dan buku tentang "
"pertanian. Anak-anak datang sejak pagi. Mereka memilih buku dengan tertib. "
"Petugas mencatat nama peminjam pada kartu anggota. Setiap anak boleh "
"meminjam dua buku. Buku harus dikembalikan pada Sabtu berikutnya. Warga "
"dewasa juga boleh meminjam. Pak Tani sering meminjam buku tentang pupuk. "
"Bu Sari meminjam buku resep masakan. Kepala desa menyediakan tempat duduk "
"di bawah pohon beringin. Anak-anak membaca sambil menunggu giliran. Sejak "
"ada perpustakaan keliling, anak-anak desa semakin gemar membaca. Mereka "
"berharap mobil itu datang dua kali seminggu. Petugas perpustakaan berjanji menyampaikan harapan itu kepada kepala dinas. Sementara itu, anak-anak membuat pojok baca di balai desa. Mereka menyumbangkan buku bekas yang masih bagus. Pojok baca itu dibuka setiap sore. Warga desa kini mempunyai dua tempat untuk membaca dan belajar bersama.")
pg(g,S,"Teks informasi",T,"Informasi tersurat","Kapan perpustakaan keliling datang ke Desa Sukamaju?",
   "Setiap hari Sabtu",["Setiap hari Minggu","Dua kali seminggu","Setiap awal bulan"],
   "Mobil perpustakaan berhenti di balai desa setiap hari Sabtu.")
pg(g,S,"Teks informasi",T,"Kosakata khusus","Makna kata \"tertib\" pada teks adalah …",
   "teratur dan rapi",["cepat dan ramai","diam tanpa suara","berbaris panjang"],
   "Anak-anak memilih buku dengan teratur.")
pg(g,S,"Teks informasi",I,"Sebab-akibat","Anak-anak desa semakin gemar membaca karena …",
   "perpustakaan keliling menyediakan banyak buku setiap minggu",
   ["kepala desa memberi hadiah buku","mereka wajib meminjam dua buku","pohon beringin rindang untuk membaca"],
   "Ketersediaan buku dari perpustakaan keliling menumbuhkan kegemaran membaca.")
pg(g,S,"Teks informasi",I,"Ide pokok","Ide pokok teks tersebut adalah …",
   "Perpustakaan keliling melayani warga Desa Sukamaju dan menumbuhkan kegemaran membaca",
   ["Pak Tani meminjam buku tentang pupuk","Anak-anak menunggu di bawah pohon beringin","Setiap anak boleh meminjam dua buku"],
   "Seluruh teks membahas layanan perpustakaan keliling dan manfaatnya.")
mcma(g,S,"Teks informasi",E,"Kesesuaian informasi","Pilih semua pernyataan yang sesuai dengan teks.",
     ["Mobil perpustakaan membawa lebih dari lima ratus buku","Hanya anak-anak yang boleh meminjam",
      "Buku dikembalikan pada Sabtu berikutnya","Bu Sari meminjam buku pertanian",
      "Petugas mencatat nama peminjam pada kartu anggota"],[0,2,4],
     "Warga dewasa juga boleh meminjam dan Bu Sari meminjam buku resep.")

S = ("Lebah, Bunga, dan Buah\n"
"Lebah terbang dari bunga ke bunga untuk mencari nektar. Nektar adalah cairan "
"manis di dalam bunga. Saat hinggap, serbuk sari menempel pada tubuh lebah. "
"Serbuk sari itu terbawa ke bunga lain. Peristiwa berpindahnya serbuk sari "
"disebut penyerbukan. Penyerbukan membantu bunga menghasilkan biji dan buah. "
"Tanpa lebah, banyak tanaman sulit berbuah. Petani pun akan rugi. Karena "
"itu, kita tidak boleh mengganggu sarang lebah. Kita juga sebaiknya menanam "
"bunga di halaman. Bunga yang beragam membuat lebah betah datang. Lebah "
"tidak akan menyengat bila tidak diganggu. Dengan menjaga lebah, kita ikut "
"menjaga ketersediaan makanan manusia. Di sekolah, guru mengajak siswa membuat taman bunga kecil. Siswa menyiram bunga secara bergiliran. Beberapa minggu kemudian, lebah mulai berdatangan. Siswa mengamati lebah dari kejauhan dengan hati-hati. Mereka mencatat bunga yang paling sering dikunjungi lebah.")
pg(g,S,"Teks informasi",T,"Kosakata khusus","Penyerbukan adalah peristiwa …",
   "berpindahnya serbuk sari ke bunga lain",["lebah mencari nektar","bunga menghasilkan nektar","petani memanen buah"],
   "Teks mendefinisikan penyerbukan sebagai berpindahnya serbuk sari.")
pg(g,S,"Teks informasi",I,"Sebab-akibat","Jika lebah hilang, akibat yang mungkin terjadi adalah …",
   "banyak tanaman sulit berbuah dan petani rugi",
   ["bunga tumbuh lebih cepat","nektar menjadi lebih manis","serbuk sari tidak diperlukan lagi"],
   "Tanpa penyerbukan oleh lebah, tanaman sulit menghasilkan buah.")
pg(g,S,"Teks informasi",T,"Informasi tersurat","Menurut teks, lebah menyengat apabila …",
   "diganggu",["hinggap di bunga","mencari nektar","terbang jauh"],
   "Lebah tidak menyengat bila tidak diganggu.")
pg(g,S,"Teks informasi",E,"Relevansi keseharian","Tindakan yang sesuai dengan anjuran teks adalah …",
   "menanam bunga beragam di halaman",["mengusir lebah dari kebun","membakar sarang lebah","memetik semua bunga di taman"],
   "Teks menganjurkan menanam bunga agar lebah betah datang.")
bs(g,S,"Teks informasi",E,"Kesesuaian informasi","Tentukan Benar atau Salah untuk setiap pernyataan berdasarkan teks.",
   [("Nektar adalah cairan manis di dalam bunga",True),("Serbuk sari menempel pada tubuh lebah",True),
    ("Penyerbukan menghambat bunga berbuah",False),("Menjaga lebah berarti menjaga ketersediaan makanan",True)],
   "Penyerbukan justru membantu bunga menghasilkan biji dan buah.")

S = ("Benih Mangga Sari\n"
"Sari menemukan biji mangga di halaman rumahnya. Biji itu berasal dari "
"mangga yang dimakan keluarganya kemarin. Sari menanam biji itu di pot "
"kecil. Setiap hari ia menyiramnya dengan air secukupnya. Seminggu kemudian, "
"tunas kecil muncul dari tanah. Sari sangat gembira. Ia memindahkan pot ke "
"tempat yang terkena sinar matahari pagi. Daun tunas bertambah satu demi "
"satu. Suatu hari, kucing tetangga menjatuhkan pot itu. Tanahnya tumpah dan "
"tunasnya miring. Sari hampir menangis. Ibu membantunya menegakkan tunas dan "
"menambah tanah baru. Tunas itu tumbuh lagi dengan baik. Sari belajar bahwa "
"merawat tanaman membutuhkan kesabaran. Ia berjanji menjaga pohon mangganya "
"sampai berbuah kelak. Setiap pagi sebelum sekolah, Sari memeriksa daun tunasnya. Ia mencatat pertumbuhannya di buku kecil. Teman-temannya ikut penasaran melihat tanaman itu. Sari bercerita bahwa tanaman juga makhluk hidup yang perlu dirawat. Ia berharap pohonnya kelak memberi buah untuk dibagikan kepada tetangga.")
pg(g,S,"Teks fiksi",T,"Urutan peristiwa","Peristiwa yang terjadi lebih dulu adalah …",
   "Sari menanam biji mangga di pot",["kucing menjatuhkan pot","tunas dipindahkan ke sinar matahari","Ibu menambah tanah baru"],
   "Sari menanam biji sebelum tunas muncul dan pot terjatuh.")
pg(g,S,"Teks fiksi",I,"Tokoh dan sifat","Sifat Sari yang tampak dalam cerita adalah …",
   "sabar dan tekun",["mudah menyerah","ceroboh","tidak peduli"],
   "Sari merawat tunas setiap hari dan tidak menyerah saat pot terjatuh.")
pg(g,S,"Teks fiksi",I,"Konflik dan penyelesaian","Masalah dalam cerita diselesaikan dengan cara …",
   "Ibu membantu menegakkan tunas dan menambah tanah",
   ["Sari membuang tunas yang miring","kucing tetangga diusir","pot diganti yang lebih besar"],
   "Ibu membantu memperbaiki tunas yang miring.")
pg(g,S,"Teks fiksi",I,"Amanat","Amanat cerita tersebut adalah …",
   "Kesabaran dan ketekunan membuahkan hasil yang baik",
   ["Kucing tidak boleh bermain di halaman","Mangga harus ditanam di pot","Biji mangga cepat berbuah"],
   "Sari belajar merawat tanaman membutuhkan kesabaran.")
mcma(g,S,"Teks fiksi",T,"Informasi tersurat","Pilih semua pernyataan yang sesuai dengan cerita.",
     ["Biji mangga ditemukan di halaman","Tunas muncul setelah sebulan",
      "Sari menyiram tanaman setiap hari","Pot dijatuhkan oleh anjing","Ibu membantu Sari memperbaiki tunas"],[0,2,4],
     "Tunas muncul seminggu kemudian dan pot dijatuhkan kucing.")
bs(g,S,"Teks fiksi",E,"Kesesuaian antarunsur","Tentukan Benar atau Salah untuk setiap pernyataan berdasarkan cerita.",
   [("Sari menyerah setelah pot terjatuh",False),("Pot dipindah agar terkena sinar matahari pagi",True),
    ("Tunas tumbuh lagi setelah diperbaiki",True),("Sari berjanji menjaga pohonnya sampai berbuah",True)],
   "Sari tidak menyerah; ia memperbaiki tunas bersama Ibu.")

S = ("Perahu Kertas Raka\n"
"Hujan baru saja reda. Air mengalir deras di selokan depan rumah Raka. Raka "
"melipat kertas bekas menjadi perahu. Ia meletakkan perahu itu di air. "
"Perahu berlayar mengikuti arus. Raka berlari kecil mengikutinya. Adiknya, "
"Nia, ikut berlari sambil tertawa. Perahu melewati jembatan kecil. Tiba-tiba "
"perahu tersangkut ranting. Raka mengambil ranting itu dengan hati-hati. "
"Perahu kembali berlayar. Di ujung jalan, perahu masuk ke genangan besar. "
"Perahu berputar-putar lalu berhenti. Raka mengangkat perahunya. Kertasnya "
"sudah basah dan lembek. Walaupun begitu, Raka dan Nia merasa puas. Mereka "
"bermain tanpa gawai sore itu. Ibu memanggil mereka masuk karena hari mulai "
"gelap. Raka dan Nia berlari masuk sambil tertawa. Ibu sudah menyiapkan minuman hangat di meja. Raka menceritakan perjalanan perahu kertasnya. Nia menambahkan cerita tentang ranting yang menghalangi perahu. Ibu tersenyum mendengarkan. Malam itu, Raka melipat perahu kertas baru untuk dimainkan besok.")
pg(g,S,"Teks fiksi",T,"Latar waktu dan tempat","Latar cerita tersebut adalah …",
   "sore hari di selokan depan rumah setelah hujan",["pagi hari di sungai","siang hari di sekolah","malam hari di halaman"],
   "Cerita terjadi sore setelah hujan reda di selokan depan rumah.")
pg(g,S,"Teks fiksi",I,"Makna ungkapan","Makna ungkapan \"mengikuti arus\" pada cerita adalah …",
   "bergerak searah aliran air",["meniru teman","menyerah pada keadaan","berenang di selokan"],
   "Perahu bergerak searah aliran air selokan.")
pg(g,S,"Teks fiksi",I,"Sebab peristiwa","Perahu kertas berhenti berlayar karena …",
   "masuk ke genangan besar dan kertasnya basah",
   ["Raka mengambilnya di jembatan","Nia menahannya","air selokan kering"],
   "Di genangan besar perahu berputar lalu berhenti, kertasnya lembek.")
pg(g,S,"Teks fiksi",E,"Respons emosional","Perasaan Raka dan Nia pada akhir cerita adalah …",
   "puas dan gembira",["kecewa karena perahu rusak","marah kepada Ibu","takut hari gelap"],
   "Mereka merasa puas bermain tanpa gawai.")
mcma(g,S,"Teks fiksi",T,"Informasi tersurat","Pilih semua pernyataan yang sesuai dengan cerita.",
     ["Perahu dibuat dari kertas bekas","Perahu tersangkut ranting",
      "Nia adalah kakak Raka","Mereka bermain tanpa gawai","Hujan masih deras saat mereka bermain"],[0,1,3],
     "Nia adalah adik Raka dan hujan sudah reda.")
bs(g,S,"Teks fiksi",E,"Kesesuaian antarunsur","Tentukan Benar atau Salah untuk setiap pernyataan berdasarkan cerita.",
   [("Raka berlari mengikuti perahunya",True),("Perahu melewati jembatan kecil",True),
    ("Kertas perahu tetap kering sampai akhir",False),("Ibu memanggil karena hari mulai gelap",True)],
   "Kertas perahu basah dan lembek pada akhir cerita.")

S = ("Senja di Sawah\n"
"Matahari turun perlahan\n"
"langit berwarna keemasan\n"
"padi menguning di sawah\n"
"angin berbisik lemah\n"
"\n"
"Petani pulang membawa cangkul\n"
"burung terbang beriringan\n"
"hatiku terasa teduh\n"
"melihat alam yang ramah")
pg(g,S,"Puisi",I,"Makna ungkapan","Makna ungkapan \"angin berbisik\" adalah …",
   "angin bertiup pelan dan lembut",["angin berbicara keras","angin membawa suara petani","angin berhenti bertiup"],
   "Berbisik menggambarkan tiupan angin yang pelan.")
pg(g,S,"Puisi",I,"Perasaan penyair","Perasaan penyair dalam puisi adalah …",
   "tenang dan kagum",["gelisah","sedih","takut"],
   "Hati penyair terasa teduh melihat alam.")
mcma(g,S,"Puisi",E,"Kesesuaian isi","Pilih semua gambaran yang terdapat dalam puisi.",
     ["Padi menguning","Petani membawa cangkul","Hujan turun deras","Burung terbang beriringan","Anak bermain layangan"],[0,1,3],
     "Hujan dan layangan tidak digambarkan dalam puisi.")
bs(g,S,"Puisi",E,"Kesesuaian isi","Tentukan Benar atau Salah untuk setiap pernyataan berdasarkan puisi.",
   [("Puisi menggambarkan waktu pagi",False),("Matahari sedang turun",True),
    ("Petani pulang dari sawah",True),("Penyair merasa tidak nyaman",False)],
   "Puisi menggambarkan senja dan perasaan yang teduh.")

S = ("Sampah yang Didaur Ulang di Sekolah\n"
"Sekolah kami memilah sampah setiap hari. Sampah plastik, kertas, dan daun "
"dikumpulkan terpisah. Berikut catatan sampah yang didaur ulang selama "
"empat bulan.\n"
"| Bulan | Plastik (kg) | Kertas (kg) | Daun (kg) |\n"
"| Januari | 20 | 35 | 40 |\n| Februari | 25 | 30 | 45 |\n"
"| Maret | 30 | 38 | 50 |\n| April | 28 | 42 | 55 |")
pg(g,S,"Teks dan bagan",T,"Membaca tabel","Sampah daun paling banyak didaur ulang pada bulan …",
   "April",["Januari","Februari","Maret"],
   "Sampah daun April 55 kg, paling banyak.")
pg(g,S,"Teks dan bagan",I,"Membandingkan informasi","Pernyataan yang benar berdasarkan tabel adalah …",
   "Sampah daun selalu lebih banyak daripada sampah plastik",
   ["Sampah kertas selalu paling sedikit","Sampah plastik menurun setiap bulan","Bulan Januari total sampahnya paling banyak"],
   "Daun 40–55 kg selalu di atas plastik 20–30 kg.")
mcma(g,S,"Teks dan bagan",E,"Simpulan dari data","Pilih semua simpulan yang didukung tabel.",
     ["Sampah daun meningkat setiap bulan","Sampah kertas April lebih banyak dari Januari",
      "Sekolah tidak memilah sampah","Total sampah Maret 118 kg","Sampah plastik April paling banyak"],[0,1,3],
     "Sekolah memilah sampah dan plastik terbanyak pada Maret.")
bs(g,S,"Teks dan bagan",T,"Membaca tabel","Tentukan Benar atau Salah untuk setiap pernyataan berdasarkan tabel.",
   [("Sampah kertas Februari 30 kg",True),("Sampah plastik selalu naik setiap bulan",False),
    ("Total sampah Januari 95 kg",True),("Sampah daun Maret 45 kg",False)],
   "Plastik turun pada April dan daun Maret 50 kg.")

# ================= KELAS 6 =================
g = 6
S = ("Mangrove, Penjaga Pantai\n"
"Di sepanjang pantai Desa Karanganyar tumbuh hutan mangrove. Pohon mangrove "
"hidup di air payau, campuran air laut dan air sungai. Akarnya yang "
"menjulang ke atas membantu pohon bernapas saat air pasang. Akar itu juga "
"menahan lumpur agar tidak terbawa ombak. Di sela akar mangrove, ikan kecil "
"dan kepiting berlindung dari pemangsa. Nelayan desa merasakan manfaatnya. "
"Tangkapan ikan mereka bertambah sejak mangrove ditanam kembali. Mangrove "
"juga melindungi desa dari gelombang besar. Ketika badai datang tahun lalu, "
"rumah warga tetap aman. Warga kini rutin menanam bibit mangrove setiap "
"bulan. Siswa sekolah ikut membantu pada hari libur. Mereka belajar bahwa "
"menjaga alam berarti menjaga kehidupan sendiri. Pemerintah desa membuat aturan larangan menebang mangrove. Warga yang melanggar akan diberi teguran. Sebaliknya, warga yang rajin menanam mendapat penghargaan. Kini hutan mangrove Desa Karanganyar semakin luas. Desa lain datang belajar cara merawat mangrove dari warga Karanganyar. Mereka pulang membawa bibit dan semangat baru untuk menjaga pantai mereka.")
pg(g,S,"Teks informasi",T,"Informasi tersurat","Mangrove hidup di air payau, yaitu …",
   "campuran air laut dan air sungai",["air tawar dari gunung","air hujan yang tertampung","air laut yang sangat asin"],
   "Teks menjelaskan air payau sebagai campuran air laut dan sungai.")
pg(g,S,"Teks informasi",T,"Kosakata khusus","Fungsi akar mangrove yang menjulang menurut teks adalah …",
   "membantu pohon bernapas saat air pasang",["menangkap ikan kecil","menahan perahu nelayan","menyerap air hujan"],
   "Akar menjulang membantu pernapasan pohon dan menahan lumpur.")
pg(g,S,"Teks informasi",I,"Sebab-akibat","Tangkapan ikan nelayan bertambah karena …",
   "ikan kecil berlindung dan berkembang di sela akar mangrove",
   ["nelayan memakai perahu baru","ombak menjadi lebih besar","warga menanam bibit setiap bulan"],
   "Akar mangrove menjadi tempat berlindung ikan kecil.")
pg(g,S,"Teks informasi",I,"Ide pokok","Ide pokok teks tersebut adalah …",
   "Mangrove melindungi pantai dan memberi manfaat bagi warga desa",
   ["Siswa membantu menanam mangrove pada hari libur","Badai datang ke Desa Karanganyar tahun lalu","Kepiting berlindung di sela akar mangrove"],
   "Seluruh teks membahas peran dan manfaat mangrove.")
mcma(g,S,"Teks informasi",E,"Kesesuaian informasi","Pilih semua manfaat mangrove yang disebutkan teks.",
     ["Menahan lumpur dari ombak","Melindungi desa dari gelombang besar",
      "Menghasilkan air tawar","Menjadi tempat berlindung ikan kecil","Mengusir nelayan dari pantai"],[0,1,3],
     "Menghasilkan air tawar dan mengusir nelayan tidak disebutkan.")

S = ("Sumur Resapan di Halaman Sekolah\n"
"Setiap musim hujan, halaman sekolah kami tergenang air. Genangan membuat "
"sepatu basah dan halaman licin. Tahun ini, sekolah membuat tiga sumur "
"resapan. Sumur resapan adalah lubang dalam yang diisi batu dan kerikil. Air "
"hujan mengalir masuk ke lubang itu. Air kemudian meresap perlahan ke dalam "
"tanah. Cara ini mengurangi genangan di permukaan. Air tanah pun bertambah "
"cadangannya. Pada musim kemarau, sumur bor sekolah tidak cepat kering. "
"Siswa dilarang membuang sampah ke saluran air. Sampah dapat menyumbat "
"aliran menuju sumur resapan. Setiap bulan, petugas memeriksa lubang sumur. "
"Daun kering yang menumpuk dibersihkan. Sejak ada sumur resapan, halaman "
"sekolah tidak lagi tergenang lama. Kepala sekolah berencana menambah dua sumur resapan lagi. Sumur baru akan dibuat di dekat lapangan upacara. Siswa kelas enam membantu mengukur tempatnya. Mereka juga membuat poster ajakan menghemat air. Poster itu dipasang di dekat keran cuci tangan. Semua siswa berjanji menjaga saluran air tetap bersih setiap hari.")
pg(g,S,"Teks informasi",T,"Kosakata khusus","Sumur resapan adalah …",
   "lubang berisi batu dan kerikil untuk meresapkan air hujan",
   ["sumur untuk mengambil air minum","lubang pembuangan sampah","kolam penampung ikan"],
   "Teks mendefinisikan sumur resapan sebagai lubang berisi batu dan kerikil.")
pg(g,S,"Teks informasi",I,"Sebab-akibat","Sumur bor sekolah tidak cepat kering pada musim kemarau karena …",
   "cadangan air tanah bertambah dari resapan air hujan",
   ["siswa dilarang membuang sampah","halaman tidak lagi licin","petugas memeriksa lubang setiap bulan"],
   "Air hujan yang meresap menambah cadangan air tanah.")
pg(g,S,"Teks informasi",E,"Relevansi keseharian","Tindakan siswa yang mendukung kerja sumur resapan adalah …",
   "tidak membuang sampah ke saluran air",["menutup lubang sumur dengan papan","menyapu halaman setiap hari","memakai sepatu bot saat hujan"],
   "Sampah menyumbat aliran air menuju sumur resapan.")
pg(g,S,"Teks informasi",I,"Simpulan","Simpulan yang tepat dari teks adalah …",
   "Sumur resapan mengurangi genangan dan menambah cadangan air tanah",
   ["Genangan hanya terjadi di sekolah kami","Sumur resapan menggantikan sumur bor","Musim hujan tidak lagi menimbulkan masalah"],
   "Dua manfaat utama sumur resapan disebutkan dalam teks.")
bs(g,S,"Teks informasi",E,"Kesesuaian informasi","Tentukan Benar atau Salah untuk setiap pernyataan berdasarkan teks.",
   [("Sekolah membuat tiga sumur resapan",True),("Air hujan meresap perlahan ke dalam tanah",True),
    ("Sampah membantu aliran air menuju sumur",False),("Halaman masih tergenang lama setelah ada sumur resapan",False)],
   "Sampah menyumbat aliran dan halaman tidak lagi tergenang lama.")

S = ("Jam Dinding Tua Nara\n"
"Di ruang tamu rumah Nara tergantung jam dinding tua. Jam itu peninggalan "
"kakeknya yang dulu bekerja sebagai tukang reparasi jam. Suatu malam, jam "
"berhenti berdetak. Nara merasa ada yang hilang. Biasanya, bunyi detak jam "
"menemaninya belajar. Keesokan harinya, Nara membuka penutup belakang jam "
"dengan obeng kecil. Ia melihat roda gigi yang kotor oleh debu. Dengan "
"kuas lembut, Nara membersihkannya perlahan. Ia teringat pesan kakek, "
"\"Mesin yang dirawat akan setia menemani.\" Setelah dibersihkan, jarum jam "
"bergerak lagi. Detaknya terdengar teratur. Nara tersenyum bangga. Ia "
"menulis jadwal merawat jam itu setiap bulan. Baginya, jam tua itu bukan "
"sekadar penunjuk waktu. Jam itu pengingat kasih sayang kakek. Setiap kali mendengar detaknya, Nara teringat cerita kakek tentang kesabaran. Kakek selalu berkata bahwa benda lama menyimpan kenangan. Nara berjanji akan menjaga jam itu sampai ia dewasa. Kelak, ia ingin menceritakan kisah jam itu kepada adiknya. Detak jam pun terus menemani hari-hari keluarga Nara dengan setia.")
pg(g,S,"Teks fiksi",T,"Informasi tersurat","Pekerjaan kakek Nara dahulu adalah …",
   "tukang reparasi jam",["pembuat jam dinding","penjual obeng","guru di sekolah Nara"],
   "Kakek Nara bekerja sebagai tukang reparasi jam.")
pg(g,S,"Teks fiksi",I,"Konflik dan penyelesaian","Jam dinding berhenti berdetak karena …",
   "roda giginya kotor oleh debu",["baterainya habis","jarumnya patah","Nara lupa memutarnya"],
   "Nara menemukan roda gigi yang kotor oleh debu.")
pg(g,S,"Teks fiksi",I,"Makna ungkapan","Makna pesan kakek \"Mesin yang dirawat akan setia menemani\" adalah …",
   "benda yang dirawat akan awet dan dapat dipakai lama",
   ["mesin tidak boleh dibersihkan","jam tua harus diganti baru","merawat mesin itu melelahkan"],
   "Perawatan membuat mesin tetap berfungsi lama.")
pg(g,S,"Teks fiksi",I,"Amanat","Amanat cerita tersebut adalah …",
   "Rawatlah benda peninggalan keluarga dengan penuh tanggung jawab",
   ["Jam tua lebih baik daripada jam baru","Belajar harus ditemani bunyi detak","Obeng kecil berguna untuk semua mesin"],
   "Nara merawat jam peninggalan kakek dan membuat jadwal perawatan.")
mcma(g,S,"Teks fiksi",E,"Kesesuaian antarunsur","Pilih semua pernyataan yang sesuai dengan cerita.",
     ["Jam tergantung di ruang tamu","Nara membersihkan roda gigi dengan kuas lembut",
      "Jam dibuang karena rusak","Nara membuat jadwal perawatan bulanan","Kakek masih tinggal bersama Nara"],[0,1,3],
     "Jam diperbaiki, bukan dibuang; kakek hanya dikenang lewat peninggalannya.")
bs(g,S,"Teks fiksi",E,"Respons emosional","Tentukan Benar atau Salah untuk setiap pernyataan berdasarkan cerita.",
   [("Nara merasa kehilangan saat jam berhenti",True),("Nara bangga setelah jam bergerak lagi",True),
    ("Bagi Nara jam itu hanya penunjuk waktu",False),("Detak jam menemani Nara belajar",True)],
   "Bagi Nara jam itu juga pengingat kasih sayang kakek.")

S = ("Kegagalan Pertama Galih\n"
"Galih mengikuti lomba robot tingkat kota. Ia merakit robot pengikut garis "
"selama dua minggu. Pada hari lomba, tangannya gemetar saat menekan tombol "
"mulai. Robotnya berjalan lurus, lalu tiba-tiba berbelok keluar jalur. "
"Penonton terdiam. Galih menunduk kecewa. Robotnya dinyatakan gagal "
"menyelesaikan lintasan. Di rumah, Galih memeriksa robotnya. Ternyata sensor "
"cahayanya tertutup stiker nama. Stiker itu ia tempel terburu-buru pagi "
"tadi. Galih tertawa kecil menyadari kesalahannya. Ia mencatat penyebab "
"kegagalan di buku kecil. Setiap latihan berikutnya, ia memeriksa robot "
"dengan daftar periksa. Sebulan kemudian, Galih ikut lomba lagi. Robotnya "
"menyelesaikan lintasan dengan mulus. Ia tidak menjadi juara, tetapi "
"mendapat penghargaan peserta paling gigih. Galih memajang piagam itu di kamarnya. Ia juga menyimpan buku catatan kegagalannya. Menurut Galih, catatan itu sama berharganya dengan piagam. Teman-temannya kini sering bertanya cara memeriksa robot. Galih dengan senang hati membagikan daftar periksanya. Ia percaya kegagalan adalah guru yang baik bagi siapa pun yang mau belajar.")
pg(g,S,"Teks fiksi",T,"Informasi tersurat","Robot Galih adalah robot …",
   "pengikut garis",["pengantar barang","pembersih lantai","penari"],
   "Galih merakit robot pengikut garis.")
pg(g,S,"Teks fiksi",I,"Sebab peristiwa","Robot Galih keluar jalur karena …",
   "sensor cahayanya tertutup stiker nama",["baterainya habis","lintasannya rusak","Galih salah menekan tombol"],
   "Sensor cahaya tertutup stiker yang ditempel terburu-buru.")
pg(g,S,"Teks fiksi",I,"Perubahan tokoh","Perubahan sikap Galih setelah kegagalan adalah …",
   "ia menjadi lebih teliti dengan daftar periksa",
   ["ia berhenti mengikuti lomba","ia menyalahkan penonton","ia membuang robotnya"],
   "Galih mencatat penyebab kegagalan dan memakai daftar periksa.")
pg(g,S,"Teks fiksi",E,"Prediksi lanjutan","Berdasarkan cerita, sikap Galih pada lomba berikutnya kemungkinan …",
   "memeriksa robotnya dengan cermat sebelum mulai",
   ["menempel stiker lebih banyak","datang tanpa persiapan","menyerah sebelum bertanding"],
   "Kebiasaan daftar periksa akan ia lanjutkan.")
mcma(g,S,"Teks fiksi",T,"Informasi tersurat","Pilih semua pernyataan yang sesuai dengan cerita.",
     ["Galih merakit robot selama dua minggu","Robot gagal pada lomba pertama",
      "Galih menjadi juara pada lomba kedua","Galih mendapat penghargaan peserta paling gigih",
      "Sensor robot rusak permanen"],[0,1,3],
     "Galih tidak menjadi juara dan sensor hanya tertutup stiker.")
bs(g,S,"Teks fiksi",E,"Kesesuaian antarunsur","Tentukan Benar atau Salah untuk setiap pernyataan berdasarkan cerita.",
   [("Tangan Galih gemetar saat lomba pertama",True),("Galih mencatat penyebab kegagalan",True),
    ("Robot menyelesaikan lintasan pada lomba pertama",False),("Lomba kedua diikuti sebulan kemudian",True)],
   "Pada lomba pertama robot gagal menyelesaikan lintasan.")

S = ("Pohon di Halaman Sekolah\n"
"Di halaman sekolahku berdiri pohon rindang\n"
"daunnya menari ditiup angin\n"
"di bawahnya kami membaca dan bercerita\n"
"burung kecil bersarang di dahannya\n"
"\n"
"Saat matahari terik menyengat\n"
"bayangmu menjadi payung kami\n"
"pohonku, terima kasih atas teduhmu\n"
"akan kujaga kau setiap hari")
pg(g,S,"Puisi",I,"Makna ungkapan","Makna ungkapan \"daunnya menari\" adalah …",
   "daun bergerak-gerak tertiup angin",["daun jatuh ke tanah","pohon menari seperti manusia","daun berubah warna"],
   "Daun bergerak tertiup angin digambarkan seperti menari.")
pg(g,S,"Puisi",I,"Perasaan penyair","Perasaan penyair terhadap pohon adalah …",
   "berterima kasih dan ingin menjaga",["takut pohon tumbang","ingin menebang pohon","tidak peduli"],
   "Penyair berterima kasih dan berjanji menjaga pohon.")
mcma(g,S,"Puisi",E,"Kesesuaian isi","Pilih semua gambaran yang terdapat dalam puisi.",
     ["Burung bersarang di dahan","Bayangan pohon menjadi peneduh","Pohon berbuah lebat","Anak berjanji menjaga pohon","Hujan membasahi halaman"],[0,1,3],
     "Buah lebat dan hujan tidak digambarkan dalam puisi.")
bs(g,S,"Puisi",E,"Kesesuaian isi","Tentukan Benar atau Salah untuk setiap pernyataan berdasarkan puisi.",
   [("Pohon berada di halaman sekolah",True),("Penyair ingin menebang pohon",False),
    ("Matahari terik digambarkan dalam puisi",True),("Tidak ada hewan dalam puisi",False)],
   "Penyair menjaga pohon dan ada burung kecil bersarang.")

S = ("Pemakaian Air di Rumah Tangga\n"
"Air bersih harus dihemat. Berikut perkiraan pemakaian air satu keluarga "
"dalam sehari.\n"
"| Kegiatan | Pemakaian (liter) |\n"
"| Mandi | 60 |\n| Mencuci pakaian | 50 |\n| Memasak dan minum | 20 |\n"
"| Menyiram tanaman | 15 |\n| Membersihkan rumah | 25 |")
pg(g,S,"Teks dan bagan",T,"Membaca tabel","Kegiatan yang paling banyak memakai air adalah …",
   "mandi",["mencuci pakaian","memasak dan minum","membersihkan rumah"],
   "Mandi memakai 60 liter, paling banyak.")
pg(g,S,"Teks dan bagan",I,"Simpulan dari data","Simpulan yang didukung tabel adalah …",
   "Kebutuhan mandi dan mencuci pakaian adalah pemakaian air terbesar keluarga",
   ["Menyiram tanaman memakai air paling banyak","Keluarga tidak membutuhkan air untuk minum","Total pemakaian air kurang dari 100 liter"],
   "Mandi 60 liter dan mencuci 50 liter adalah dua terbesar.")
mcma(g,S,"Teks dan bagan",E,"Simpulan dari data","Pilih semua simpulan yang didukung tabel.",
     ["Total pemakaian air sehari 170 liter","Memasak dan minum memakai 20 liter",
      "Membersihkan rumah memakai air lebih banyak dari menyiram tanaman",
      "Mencuci pakaian memakai air paling sedikit","Air tidak perlu dihemat"],[0,1,2],
     "Mencuci pakaian bukan yang paling sedikit dan teks menganjurkan hemat air.")
bs(g,S,"Teks dan bagan",T,"Membaca tabel","Tentukan Benar atau Salah untuk setiap pernyataan berdasarkan tabel.",
   [("Menyiram tanaman memakai 15 liter",True),("Mencuci pakaian memakai 60 liter",False),
    ("Total pemakaian air 170 liter",True),("Memasak memakai air lebih banyak dari mandi",False)],
   "Mencuci pakaian 50 liter dan memasak 20 liter, di bawah mandi 60 liter.")

# ================= VALIDASI + KELUARAN =================
for grade in (4, 5, 6):
    sub = [i for i in items if i["grade"] == grade]
    assert len(sub) == 30, (grade, len(sub))
    assert Counter(i["type"] for i in sub) == {"pg": 20, "multi": 5, "bs": 5}, \
        (grade, Counter(i["type"] for i in sub))
    assert set(Counter(i["element"] for i in sub)) <= {T, I, E}
    for i in sub:
        assert i["stimulus"].strip() and i["stem"].strip() and i["explanation"].strip()
        assert i["answer"] and all(0 <= a < len(i["options"]) for a in i["answer"]), i
        assert len(set(i["options"])) == len(i["options"]), i["stem"]
        if i["type"] == "pg":
            assert len(i["answer"]) == 1 and len(i["options"]) == 4, i["stem"]
        if i["type"] == "multi":
            assert len(i["answer"]) >= 2, i["stem"]
        if i["type"] == "bs":
            assert 1 <= len(i["answer"]) < len(i["options"]), i["stem"]

# panjang stimulus (kata) per blok unik; puisi dan bagan dikecualikan dari rentang prosa
seen = {}
for i in items:
    seen[(i["grade"], i["stimulus"])] = i["jenis_teks"]
for (grade, stim), jenis in sorted(seen.items()):
    kata = len(stim.split())
    print(f"kelas {grade} {jenis}: {kata} kata")
    if jenis in ("Teks informasi", "Teks fiksi"):
        lo, hi = (90, 170) if grade == 4 else (120, 210)
        assert lo <= kata <= hi, (grade, jenis, kata)

for n, i in enumerate(items, 1):
    i["id"] = n
out = {"title": "Simulasi TKA SD Bahasa Indonesia Kelas 4, 5, 6", "items": items}
with open("bank.js", "w") as f:
    f.write("window.BANK = " + json.dumps(out, ensure_ascii=False) + ";\n")
for grade in (4, 5, 6):
    sub = [i for i in items if i["grade"] == grade]
    print("kelas", grade, len(sub), dict(Counter(i["type"] for i in sub)),
          dict(Counter(i["element"] for i in sub)))
print("OK", len(items), "soal")
