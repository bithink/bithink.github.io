"""Bank soal Bahasa Indonesia — Simulasi TKA SMP.

90 soal orisinal berpembahasan: kelas 7, 8, dan 9 masing-masing 30 soal,
berkelompok per stimulus teks karangan sendiri (teks informasi dan fiksi
dengan perbandingan sekitar 60:40, ditambah puisi pendek dan teks+bagan;
kelas 9 memuat satu teks jamak dua teks informasi yang dibandingkan).
Kuota per kelas: Tekstual 10, Inferensial 12, Evaluasi-Apresiasi 8;
bentuk pg 20, multi 5, bs 5 (multi/bs: 2-3 jawaban benar).
Panjang stimulus prosa: kelas 7 sekitar 130-160 kata, kelas 8 sekitar
165-195 kata, kelas 9 sekitar 200-250 kata per teks (puisi dan teks+bagan
boleh lebih pendek). Tanpa soal menyunting ejaan atau hafalan struktur.
"""

ITEMS = [{'grade': 7,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Mangrove Penjaga Pantai Desa Karang\n'
              'Di pesisir Desa Karang, deretan mangrove tumbuh rapat di tepi laut. Akarnya yang '
              'menjulang dari lumpur menahan gelombang dan memperlambat arus, sehingga tanah '
              'pantai tidak mudah terkikis. Di sela akar itu, ikan kecil dan kepiting berlindung '
              'dari pemangsa. Daun yang gugur membusuk di lumpur dan menjadi makanan hewan kecil, '
              'yang kemudian dimakan ikan lebih besar.\n'
              'Dahulu, sebagian warga menebang mangrove untuk dijadikan tambak. Akibatnya, garis '
              'pantai menyusut dan air laut beberapa kali masuk ke pekarangan saat pasang tinggi. '
              'Pada tahun 2019, kelompok pemuda desa mulai menanam kembali bibit mangrove di lahan '
              'yang kosong. Mereka juga membuat aturan bersama: mangrove tidak boleh ditebang, dan '
              'sampah plastik harus diangkut keluar dari kawasan itu setiap pekan.\n'
              'Tiga tahun kemudian, nelayan lebih mudah menangkap ikan di sekitar pantai. Burung '
              'air pun kembali mencari makan di lumpur. Kini warga membuka wisata edukasi; '
              'pengunjung diajak menanam bibit dan belajar mengapa hutan pantai yang tampak sunyi '
              'itu bekerja menjaga desa setiap hari.',
  'jenis_teks': 'Teks informasi — lingkungan',
  'element': 'Tekstual',
  'topic': 'Informasi tersurat',
  'type': 'pg',
  'stem': 'Menurut teks, apa fungsi akar mangrove bagi pantai Desa Karang?',
  'options': ['Menahan gelombang dan memperlambat arus sehingga tanah pantai tidak mudah terkikis',
              'Menarik air laut masuk ke pekarangan warga saat pasang tinggi',
              'Menjadi tempat tambak bagi ikan-ikan besar',
              'Menghasilkan daun yang langsung dimakan ikan besar'],
  'answer': [0],
  'explanation': 'Teks menyatakan akar mangrove menahan gelombang dan memperlambat arus. Pilihan '
                 'lain membalik isi teks: air masuk ke pekarangan justru akibat penebangan, dan '
                 'daun gugur dimakan hewan kecil lebih dulu.'},
 {'grade': 7,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Mangrove Penjaga Pantai Desa Karang\n'
              'Di pesisir Desa Karang, deretan mangrove tumbuh rapat di tepi laut. Akarnya yang '
              'menjulang dari lumpur menahan gelombang dan memperlambat arus, sehingga tanah '
              'pantai tidak mudah terkikis. Di sela akar itu, ikan kecil dan kepiting berlindung '
              'dari pemangsa. Daun yang gugur membusuk di lumpur dan menjadi makanan hewan kecil, '
              'yang kemudian dimakan ikan lebih besar.\n'
              'Dahulu, sebagian warga menebang mangrove untuk dijadikan tambak. Akibatnya, garis '
              'pantai menyusut dan air laut beberapa kali masuk ke pekarangan saat pasang tinggi. '
              'Pada tahun 2019, kelompok pemuda desa mulai menanam kembali bibit mangrove di lahan '
              'yang kosong. Mereka juga membuat aturan bersama: mangrove tidak boleh ditebang, dan '
              'sampah plastik harus diangkut keluar dari kawasan itu setiap pekan.\n'
              'Tiga tahun kemudian, nelayan lebih mudah menangkap ikan di sekitar pantai. Burung '
              'air pun kembali mencari makan di lumpur. Kini warga membuka wisata edukasi; '
              'pengunjung diajak menanam bibit dan belajar mengapa hutan pantai yang tampak sunyi '
              'itu bekerja menjaga desa setiap hari.',
  'jenis_teks': 'Teks informasi — lingkungan',
  'element': 'Inferensial',
  'topic': 'Sebab-akibat',
  'type': 'pg',
  'stem': 'Mengapa nelayan lebih mudah menangkap ikan setelah mangrove ditanam kembali?',
  'options': ['Karena sela akar mangrove menjadi tempat berlindung dan mencari makan bagi ikan '
              'kecil sehingga rantai makanan pulih',
              'Karena tambak warga diperluas ke kawasan mangrove',
              'Karena warga dilarang lagi menangkap ikan di sekitar pantai',
              'Karena wisata edukasi mendatangkan ikan dari daerah lain'],
  'answer': [0],
  'explanation': 'Teks menyebut ikan kecil berlindung di sela akar dan daun gugur menjadi awal '
                 'rantai makanan; dari situlah disimpulkan ikan bertambah. Larangan menangkap ikan '
                 'dan perluasan tambak tidak disebutkan.'},
 {'grade': 7,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Mangrove Penjaga Pantai Desa Karang\n'
              'Di pesisir Desa Karang, deretan mangrove tumbuh rapat di tepi laut. Akarnya yang '
              'menjulang dari lumpur menahan gelombang dan memperlambat arus, sehingga tanah '
              'pantai tidak mudah terkikis. Di sela akar itu, ikan kecil dan kepiting berlindung '
              'dari pemangsa. Daun yang gugur membusuk di lumpur dan menjadi makanan hewan kecil, '
              'yang kemudian dimakan ikan lebih besar.\n'
              'Dahulu, sebagian warga menebang mangrove untuk dijadikan tambak. Akibatnya, garis '
              'pantai menyusut dan air laut beberapa kali masuk ke pekarangan saat pasang tinggi. '
              'Pada tahun 2019, kelompok pemuda desa mulai menanam kembali bibit mangrove di lahan '
              'yang kosong. Mereka juga membuat aturan bersama: mangrove tidak boleh ditebang, dan '
              'sampah plastik harus diangkut keluar dari kawasan itu setiap pekan.\n'
              'Tiga tahun kemudian, nelayan lebih mudah menangkap ikan di sekitar pantai. Burung '
              'air pun kembali mencari makan di lumpur. Kini warga membuka wisata edukasi; '
              'pengunjung diajak menanam bibit dan belajar mengapa hutan pantai yang tampak sunyi '
              'itu bekerja menjaga desa setiap hari.',
  'jenis_teks': 'Teks informasi — lingkungan',
  'element': 'Tekstual',
  'topic': 'Pernyataan sesuai teks',
  'type': 'bs',
  'stem': 'Pilih semua pernyataan yang SESUAI dengan isi teks.',
  'options': ['Sampah plastik di kawasan mangrove dibiarkan membusuk bersama daun',
              'Sebagian warga dahulu menebang mangrove untuk dijadikan tambak',
              'Pengunjung wisata edukasi diajak menanam bibit mangrove',
              'Penanaman kembali bibit mangrove dimulai kelompok pemuda pada tahun 2019'],
  'answer': [1, 2, 3],
  'explanation': 'Tiga pernyataan yang benar tersurat dalam teks. Pernyataan tentang sampah yang '
                 'dibiarkan membusuk bertentangan dengan teks: sampah plastik harus diangkut '
                 'keluar setiap pekan.'},
 {'grade': 7,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Mangrove Penjaga Pantai Desa Karang\n'
              'Di pesisir Desa Karang, deretan mangrove tumbuh rapat di tepi laut. Akarnya yang '
              'menjulang dari lumpur menahan gelombang dan memperlambat arus, sehingga tanah '
              'pantai tidak mudah terkikis. Di sela akar itu, ikan kecil dan kepiting berlindung '
              'dari pemangsa. Daun yang gugur membusuk di lumpur dan menjadi makanan hewan kecil, '
              'yang kemudian dimakan ikan lebih besar.\n'
              'Dahulu, sebagian warga menebang mangrove untuk dijadikan tambak. Akibatnya, garis '
              'pantai menyusut dan air laut beberapa kali masuk ke pekarangan saat pasang tinggi. '
              'Pada tahun 2019, kelompok pemuda desa mulai menanam kembali bibit mangrove di lahan '
              'yang kosong. Mereka juga membuat aturan bersama: mangrove tidak boleh ditebang, dan '
              'sampah plastik harus diangkut keluar dari kawasan itu setiap pekan.\n'
              'Tiga tahun kemudian, nelayan lebih mudah menangkap ikan di sekitar pantai. Burung '
              'air pun kembali mencari makan di lumpur. Kini warga membuka wisata edukasi; '
              'pengunjung diajak menanam bibit dan belajar mengapa hutan pantai yang tampak sunyi '
              'itu bekerja menjaga desa setiap hari.',
  'jenis_teks': 'Teks informasi — lingkungan',
  'element': 'Inferensial',
  'topic': 'Manfaat tersirat',
  'type': 'multi',
  'stem': 'Manfaat mangrove yang dapat disimpulkan dari teks adalah .... (Pilih semua yang benar)',
  'options': ['Menyediakan kayu bakar utama bagi warga desa',
              'Menjadi tempat hidup dan berlindung bagi hewan pantai',
              'Melindungi pantai dari pengikisan oleh gelombang',
              'Membantu menjaga ketersediaan ikan bagi nelayan'],
  'answer': [1, 2, 3],
  'explanation': 'Ketiga manfaat itu didukung isi teks. Kayu bakar tidak pernah disebut; justru '
                 'ada aturan mangrove tidak boleh ditebang.'},
 {'grade': 7,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Mangrove Penjaga Pantai Desa Karang\n'
              'Di pesisir Desa Karang, deretan mangrove tumbuh rapat di tepi laut. Akarnya yang '
              'menjulang dari lumpur menahan gelombang dan memperlambat arus, sehingga tanah '
              'pantai tidak mudah terkikis. Di sela akar itu, ikan kecil dan kepiting berlindung '
              'dari pemangsa. Daun yang gugur membusuk di lumpur dan menjadi makanan hewan kecil, '
              'yang kemudian dimakan ikan lebih besar.\n'
              'Dahulu, sebagian warga menebang mangrove untuk dijadikan tambak. Akibatnya, garis '
              'pantai menyusut dan air laut beberapa kali masuk ke pekarangan saat pasang tinggi. '
              'Pada tahun 2019, kelompok pemuda desa mulai menanam kembali bibit mangrove di lahan '
              'yang kosong. Mereka juga membuat aturan bersama: mangrove tidak boleh ditebang, dan '
              'sampah plastik harus diangkut keluar dari kawasan itu setiap pekan.\n'
              'Tiga tahun kemudian, nelayan lebih mudah menangkap ikan di sekitar pantai. Burung '
              'air pun kembali mencari makan di lumpur. Kini warga membuka wisata edukasi; '
              'pengunjung diajak menanam bibit dan belajar mengapa hutan pantai yang tampak sunyi '
              'itu bekerja menjaga desa setiap hari.',
  'jenis_teks': 'Teks informasi — lingkungan',
  'element': 'Evaluasi-Apresiasi',
  'topic': 'Penilaian isi teks',
  'type': 'pg',
  'stem': "Penulis menutup teks dengan menyebut hutan pantai 'bekerja menjaga desa setiap hari'. "
          'Ungkapan itu terutama menunjukkan bahwa penulis ....',
  'options': ['ingin pengunjung wisata bekerja menanam bibit setiap hari',
              'berpendapat warga tidak perlu lagi menjaga kawasan mangrove',
              'menganggap mangrove sebagai makhluk yang dapat berbicara',
              'menilai mangrove berperan aktif dan terus-menerus melindungi kehidupan desa'],
  'answer': [3],
  'explanation': 'Ungkapan kias itu menegaskan penilaian penulis atas peran mangrove yang aktif '
                 'dan berkelanjutan, bukan makna harfiah bekerja atau berbicara.'},
 {'grade': 7,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Kotak Bekal untuk Nenek Sari\n'
              'Setiap pagi sebelum sekolah, Dina menyisihkan sebagian uang jajannya ke kaleng '
              'bekas di dapur. Ia ingin membelikan Nenek Sari kotak bekal baru karena kotak lama '
              'nenek retak di tutupnya. Namun, selalu ada godaan: es teh kesukaannya, stiker lucu '
              'di kios depan sekolah, atau ajakan teman membeli bakso sepulang sekolah.\n'
              'Suatu sore, Dina melihat nenek membungkus nasi dan lauk dengan daun pisang untuk ke '
              "sawah. 'Kotak lama sudah tidak rapat, Nak. Nanti lauknya tumpah,' kata nenek "
              'tersenyum. Dina terdiam, teringat kalengnya yang belum cukup karena minggu lalu '
              'sebagian ia pakai membeli stiker.\n'
              'Malam itu Dina menghitung ulang tabungannya dan menempelkan kertas target di '
              'kaleng. Ia menolak ajakan jajan selama dua pekan, membawa bekal dari rumah, dan '
              'membantu Ibu memilah sayur untuk dijual. Pada hari Minggu, ia menyerahkan kotak '
              "bekal biru kepada nenek, yang memeluknya lama. 'Yang membuat Nenek senang bukan "
              "kotaknya,' bisik nenek, 'melainkan hatimu yang belajar menahan keinginan demi orang "
              "lain.'",
  'jenis_teks': 'Teks fiksi — cerpen keluarga',
  'element': 'Tekstual',
  'topic': 'Detail peristiwa',
  'type': 'pg',
  'stem': 'Mengapa tabungan Dina belum cukup ketika ia melihat nenek membungkus nasi dengan daun '
          'pisang?',
  'options': ['Kaleng tabungannya hilang dari dapur',
              'Sebagian tabungan telah ia pakai untuk membeli stiker',
              'Harga kotak bekal naik dua kali lipat',
              'Uang jajannya dihentikan oleh Ibu'],
  'answer': [1],
  'explanation': 'Teks menyebut isi kaleng belum cukup karena minggu sebelumnya Dina memakai '
                 'sebagian untuk membeli stiker.'},
 {'grade': 7,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Kotak Bekal untuk Nenek Sari\n'
              'Setiap pagi sebelum sekolah, Dina menyisihkan sebagian uang jajannya ke kaleng '
              'bekas di dapur. Ia ingin membelikan Nenek Sari kotak bekal baru karena kotak lama '
              'nenek retak di tutupnya. Namun, selalu ada godaan: es teh kesukaannya, stiker lucu '
              'di kios depan sekolah, atau ajakan teman membeli bakso sepulang sekolah.\n'
              'Suatu sore, Dina melihat nenek membungkus nasi dan lauk dengan daun pisang untuk ke '
              "sawah. 'Kotak lama sudah tidak rapat, Nak. Nanti lauknya tumpah,' kata nenek "
              'tersenyum. Dina terdiam, teringat kalengnya yang belum cukup karena minggu lalu '
              'sebagian ia pakai membeli stiker.\n'
              'Malam itu Dina menghitung ulang tabungannya dan menempelkan kertas target di '
              'kaleng. Ia menolak ajakan jajan selama dua pekan, membawa bekal dari rumah, dan '
              'membantu Ibu memilah sayur untuk dijual. Pada hari Minggu, ia menyerahkan kotak '
              "bekal biru kepada nenek, yang memeluknya lama. 'Yang membuat Nenek senang bukan "
              "kotaknya,' bisik nenek, 'melainkan hatimu yang belajar menahan keinginan demi orang "
              "lain.'",
  'jenis_teks': 'Teks fiksi — cerpen keluarga',
  'element': 'Inferensial',
  'topic': 'Watak tokoh',
  'type': 'multi',
  'stem': 'Sifat Dina yang tampak dari tindakannya dalam cerita adalah .... (Pilih semua yang '
          'benar)',
  'options': ['Penyayang, karena ia menabung untuk membelikan kotak bekal neneknya',
              'Pekerja keras, karena ia membantu Ibu memilah sayur untuk dijual',
              'Mudah menyerah, karena ia berhenti menabung setelah membeli stiker',
              'Disiplin, karena ia menolak ajakan jajan dan membawa bekal dari rumah'],
  'answer': [0, 1, 3],
  'explanation': 'Ketiga sifat itu ditunjukkan tindakan Dina. Ia tidak menyerah; justru ia '
                 'menghitung ulang tabungan dan membuat target baru.'},
 {'grade': 7,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Kotak Bekal untuk Nenek Sari\n'
              'Setiap pagi sebelum sekolah, Dina menyisihkan sebagian uang jajannya ke kaleng '
              'bekas di dapur. Ia ingin membelikan Nenek Sari kotak bekal baru karena kotak lama '
              'nenek retak di tutupnya. Namun, selalu ada godaan: es teh kesukaannya, stiker lucu '
              'di kios depan sekolah, atau ajakan teman membeli bakso sepulang sekolah.\n'
              'Suatu sore, Dina melihat nenek membungkus nasi dan lauk dengan daun pisang untuk ke '
              "sawah. 'Kotak lama sudah tidak rapat, Nak. Nanti lauknya tumpah,' kata nenek "
              'tersenyum. Dina terdiam, teringat kalengnya yang belum cukup karena minggu lalu '
              'sebagian ia pakai membeli stiker.\n'
              'Malam itu Dina menghitung ulang tabungannya dan menempelkan kertas target di '
              'kaleng. Ia menolak ajakan jajan selama dua pekan, membawa bekal dari rumah, dan '
              'membantu Ibu memilah sayur untuk dijual. Pada hari Minggu, ia menyerahkan kotak '
              "bekal biru kepada nenek, yang memeluknya lama. 'Yang membuat Nenek senang bukan "
              "kotaknya,' bisik nenek, 'melainkan hatimu yang belajar menahan keinginan demi orang "
              "lain.'",
  'jenis_teks': 'Teks fiksi — cerpen keluarga',
  'element': 'Inferensial',
  'topic': 'Motivasi tokoh',
  'type': 'pg',
  'stem': 'Dina menempelkan kertas target di kaleng tabungannya. Tindakan itu menunjukkan bahwa '
          'Dina ....',
  'options': ['takut kalengnya diambil nenek',
              'berusaha mengingatkan dirinya agar tidak tergoda memakai tabungan lagi',
              'ingin pamer kepada teman-temannya',
              'berencana berhenti menabung setelah dua pekan'],
  'answer': [1],
  'explanation': 'Setelah gagal karena tergoda stiker, kertas target berfungsi sebagai pengingat '
                 'diri agar Dina konsisten mencapai tujuannya.'},
 {'grade': 7,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Kotak Bekal untuk Nenek Sari\n'
              'Setiap pagi sebelum sekolah, Dina menyisihkan sebagian uang jajannya ke kaleng '
              'bekas di dapur. Ia ingin membelikan Nenek Sari kotak bekal baru karena kotak lama '
              'nenek retak di tutupnya. Namun, selalu ada godaan: es teh kesukaannya, stiker lucu '
              'di kios depan sekolah, atau ajakan teman membeli bakso sepulang sekolah.\n'
              'Suatu sore, Dina melihat nenek membungkus nasi dan lauk dengan daun pisang untuk ke '
              "sawah. 'Kotak lama sudah tidak rapat, Nak. Nanti lauknya tumpah,' kata nenek "
              'tersenyum. Dina terdiam, teringat kalengnya yang belum cukup karena minggu lalu '
              'sebagian ia pakai membeli stiker.\n'
              'Malam itu Dina menghitung ulang tabungannya dan menempelkan kertas target di '
              'kaleng. Ia menolak ajakan jajan selama dua pekan, membawa bekal dari rumah, dan '
              'membantu Ibu memilah sayur untuk dijual. Pada hari Minggu, ia menyerahkan kotak '
              "bekal biru kepada nenek, yang memeluknya lama. 'Yang membuat Nenek senang bukan "
              "kotaknya,' bisik nenek, 'melainkan hatimu yang belajar menahan keinginan demi orang "
              "lain.'",
  'jenis_teks': 'Teks fiksi — cerpen keluarga',
  'element': 'Tekstual',
  'topic': 'Urutan peristiwa',
  'type': 'pg',
  'stem': 'Peristiwa yang terjadi paling akhir dalam cerita adalah ....',
  'options': ['Nenek membungkus nasi dengan daun pisang',
              'Dina menyerahkan kotak bekal biru kepada nenek',
              'Dina membeli stiker di kios depan sekolah',
              'Dina menyisihkan uang jajan ke kaleng bekas'],
  'answer': [1],
  'explanation': 'Cerita ditutup dengan penyerahan kotak bekal biru pada hari Minggu, setelah '
                 'semua peristiwa lain terjadi.'},
 {'grade': 7,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Kotak Bekal untuk Nenek Sari\n'
              'Setiap pagi sebelum sekolah, Dina menyisihkan sebagian uang jajannya ke kaleng '
              'bekas di dapur. Ia ingin membelikan Nenek Sari kotak bekal baru karena kotak lama '
              'nenek retak di tutupnya. Namun, selalu ada godaan: es teh kesukaannya, stiker lucu '
              'di kios depan sekolah, atau ajakan teman membeli bakso sepulang sekolah.\n'
              'Suatu sore, Dina melihat nenek membungkus nasi dan lauk dengan daun pisang untuk ke '
              "sawah. 'Kotak lama sudah tidak rapat, Nak. Nanti lauknya tumpah,' kata nenek "
              'tersenyum. Dina terdiam, teringat kalengnya yang belum cukup karena minggu lalu '
              'sebagian ia pakai membeli stiker.\n'
              'Malam itu Dina menghitung ulang tabungannya dan menempelkan kertas target di '
              'kaleng. Ia menolak ajakan jajan selama dua pekan, membawa bekal dari rumah, dan '
              'membantu Ibu memilah sayur untuk dijual. Pada hari Minggu, ia menyerahkan kotak '
              "bekal biru kepada nenek, yang memeluknya lama. 'Yang membuat Nenek senang bukan "
              "kotaknya,' bisik nenek, 'melainkan hatimu yang belajar menahan keinginan demi orang "
              "lain.'",
  'jenis_teks': 'Teks fiksi — cerpen keluarga',
  'element': 'Evaluasi-Apresiasi',
  'topic': 'Amanat cerita',
  'type': 'bs',
  'stem': 'Pilih semua pernyataan yang BENAR tentang amanat atau nilai dalam cerita tersebut.',
  'options': ['Menahan keinginan sesaat dapat membantu mewujudkan tujuan yang lebih berarti',
              'Kesalahan sebelumnya dapat diperbaiki dengan usaha yang lebih teratur',
              'Menabung hanya bermanfaat bagi orang yang berangkat ke sawah',
              'Hadiah yang mahal selalu lebih berharga daripada perhatian'],
  'answer': [0, 1],
  'explanation': 'Cerita menekankan pengendalian diri dan perbaikan diri setelah tergoda. Nilai '
                 'hadiah justru terletak pada ketulusan, bukan harga, dan manfaat menabung tidak '
                 'terbatas pada petani.'},
 {'grade': 7,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Tidur Cukup, Otak pun Siap Belajar\n'
              'Remaja umumnya membutuhkan tidur delapan sampai sepuluh jam setiap malam. Saat '
              'tidur, otak tidak benar-benar berhenti bekerja. Ia memilah dan menyimpan hal yang '
              'dipelajari siang hari, seperti mengarsipkan berkas ke rak yang tepat. Karena itu, '
              'materi yang dipelajari sebelum tidur sering lebih mudah diingat keesokan harinya.\n'
              'Kurang tidur membuat seseorang sulit berkonsentrasi, mudah mengantuk di kelas, dan '
              'lebih cepat marah karena hal sepele. Penelitian pada siswa menunjukkan bahwa mereka '
              'yang tidur kurang dari tujuh jam cenderung memperoleh nilai lebih rendah, terutama '
              'pada pelajaran yang menuntut ingatan dan pemecahan masalah. Tubuh yang lelah juga '
              'lebih mudah terserang flu karena daya tahan menurun.\n'
              'Agar tidur nyenyak, para ahli menyarankan remaja menjauhkan gawai setidaknya satu '
              'jam sebelum tidur. Cahaya layar dan media sosial membuat otak tetap waspada. Kamar '
              'gelap dan sejuk, jadwal tidur teratur, serta menghindari minuman berkafein pada '
              'sore hari juga membantu. Tidur bukan kemalasan; tidur adalah bagian dari belajar '
              'itu sendiri.',
  'jenis_teks': 'Teks informasi — kesehatan',
  'element': 'Tekstual',
  'topic': 'Informasi tersurat',
  'type': 'pg',
  'stem': 'Menurut teks, berapa lama tidur yang umumnya dibutuhkan remaja setiap malam?',
  'options': ['Tepat tujuh jam untuk semua remaja',
              'Enam sampai tujuh jam',
              'Delapan sampai sepuluh jam',
              'Sebelas sampai dua belas jam'],
  'answer': [2],
  'explanation': 'Kalimat pertama teks menyatakan kebutuhan tidur remaja sekitar delapan sampai '
                 'sepuluh jam setiap malam.'},
 {'grade': 7,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Tidur Cukup, Otak pun Siap Belajar\n'
              'Remaja umumnya membutuhkan tidur delapan sampai sepuluh jam setiap malam. Saat '
              'tidur, otak tidak benar-benar berhenti bekerja. Ia memilah dan menyimpan hal yang '
              'dipelajari siang hari, seperti mengarsipkan berkas ke rak yang tepat. Karena itu, '
              'materi yang dipelajari sebelum tidur sering lebih mudah diingat keesokan harinya.\n'
              'Kurang tidur membuat seseorang sulit berkonsentrasi, mudah mengantuk di kelas, dan '
              'lebih cepat marah karena hal sepele. Penelitian pada siswa menunjukkan bahwa mereka '
              'yang tidur kurang dari tujuh jam cenderung memperoleh nilai lebih rendah, terutama '
              'pada pelajaran yang menuntut ingatan dan pemecahan masalah. Tubuh yang lelah juga '
              'lebih mudah terserang flu karena daya tahan menurun.\n'
              'Agar tidur nyenyak, para ahli menyarankan remaja menjauhkan gawai setidaknya satu '
              'jam sebelum tidur. Cahaya layar dan media sosial membuat otak tetap waspada. Kamar '
              'gelap dan sejuk, jadwal tidur teratur, serta menghindari minuman berkafein pada '
              'sore hari juga membantu. Tidur bukan kemalasan; tidur adalah bagian dari belajar '
              'itu sendiri.',
  'jenis_teks': 'Teks informasi — kesehatan',
  'element': 'Inferensial',
  'topic': 'Sebab-akibat',
  'type': 'pg',
  'stem': 'Mengapa materi yang dipelajari sebelum tidur cukup sering lebih mudah diingat?',
  'options': ['Karena saat tidur otak memilah dan menyimpan hal yang dipelajari siang hari',
              'Karena gawai membantu otak mengarsipkan pelajaran',
              'Karena otak berhenti bekerja sepenuhnya saat tidur',
              'Karena tidur membuat nilai pelajaran otomatis naik'],
  'answer': [0],
  'explanation': 'Teks menjelaskan otak memilah dan menyimpan pelajaran saat tidur, diibaratkan '
                 'mengarsipkan berkas. Otak justru tidak berhenti bekerja.'},
 {'grade': 7,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Tidur Cukup, Otak pun Siap Belajar\n'
              'Remaja umumnya membutuhkan tidur delapan sampai sepuluh jam setiap malam. Saat '
              'tidur, otak tidak benar-benar berhenti bekerja. Ia memilah dan menyimpan hal yang '
              'dipelajari siang hari, seperti mengarsipkan berkas ke rak yang tepat. Karena itu, '
              'materi yang dipelajari sebelum tidur sering lebih mudah diingat keesokan harinya.\n'
              'Kurang tidur membuat seseorang sulit berkonsentrasi, mudah mengantuk di kelas, dan '
              'lebih cepat marah karena hal sepele. Penelitian pada siswa menunjukkan bahwa mereka '
              'yang tidur kurang dari tujuh jam cenderung memperoleh nilai lebih rendah, terutama '
              'pada pelajaran yang menuntut ingatan dan pemecahan masalah. Tubuh yang lelah juga '
              'lebih mudah terserang flu karena daya tahan menurun.\n'
              'Agar tidur nyenyak, para ahli menyarankan remaja menjauhkan gawai setidaknya satu '
              'jam sebelum tidur. Cahaya layar dan media sosial membuat otak tetap waspada. Kamar '
              'gelap dan sejuk, jadwal tidur teratur, serta menghindari minuman berkafein pada '
              'sore hari juga membantu. Tidur bukan kemalasan; tidur adalah bagian dari belajar '
              'itu sendiri.',
  'jenis_teks': 'Teks informasi — kesehatan',
  'element': 'Inferensial',
  'topic': 'Kesimpulan tersirat',
  'type': 'pg',
  'stem': 'Siswa yang begadang untuk belajar semalaman sebelum ujian, menurut isi teks, '
          'kemungkinan besar akan ....',
  'options': ['sulit berkonsentrasi dan lebih sulit mengingat materi saat ujian',
              'tidak lagi membutuhkan tidur pada malam berikutnya',
              'mengingat semua materi dengan sempurna',
              'memiliki daya tahan tubuh yang meningkat'],
  'answer': [0],
  'explanation': 'Kurang tidur menyebabkan sulit berkonsentrasi dan ingatan menurun, sehingga '
                 'begadang justru merugikan kesiapan ujian.'},
 {'grade': 7,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Tidur Cukup, Otak pun Siap Belajar\n'
              'Remaja umumnya membutuhkan tidur delapan sampai sepuluh jam setiap malam. Saat '
              'tidur, otak tidak benar-benar berhenti bekerja. Ia memilah dan menyimpan hal yang '
              'dipelajari siang hari, seperti mengarsipkan berkas ke rak yang tepat. Karena itu, '
              'materi yang dipelajari sebelum tidur sering lebih mudah diingat keesokan harinya.\n'
              'Kurang tidur membuat seseorang sulit berkonsentrasi, mudah mengantuk di kelas, dan '
              'lebih cepat marah karena hal sepele. Penelitian pada siswa menunjukkan bahwa mereka '
              'yang tidur kurang dari tujuh jam cenderung memperoleh nilai lebih rendah, terutama '
              'pada pelajaran yang menuntut ingatan dan pemecahan masalah. Tubuh yang lelah juga '
              'lebih mudah terserang flu karena daya tahan menurun.\n'
              'Agar tidur nyenyak, para ahli menyarankan remaja menjauhkan gawai setidaknya satu '
              'jam sebelum tidur. Cahaya layar dan media sosial membuat otak tetap waspada. Kamar '
              'gelap dan sejuk, jadwal tidur teratur, serta menghindari minuman berkafein pada '
              'sore hari juga membantu. Tidur bukan kemalasan; tidur adalah bagian dari belajar '
              'itu sendiri.',
  'jenis_teks': 'Teks informasi — kesehatan',
  'element': 'Inferensial',
  'topic': 'Akibat kurang tidur',
  'type': 'multi',
  'stem': 'Akibat kurang tidur yang disebutkan atau tersirat dalam teks adalah .... (Pilih semua '
          'yang benar)',
  'options': ['Lebih cepat marah karena hal sepele',
              'Lebih mudah terserang flu',
              'Ingatan terhadap pelajaran menjadi semakin tajam',
              'Sulit berkonsentrasi di kelas'],
  'answer': [0, 1, 3],
  'explanation': 'Tiga akibat itu disebutkan dalam teks. Ingatan yang semakin tajam bertentangan '
                 'dengan penjelasan teks.'},
 {'grade': 7,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Tidur Cukup, Otak pun Siap Belajar\n'
              'Remaja umumnya membutuhkan tidur delapan sampai sepuluh jam setiap malam. Saat '
              'tidur, otak tidak benar-benar berhenti bekerja. Ia memilah dan menyimpan hal yang '
              'dipelajari siang hari, seperti mengarsipkan berkas ke rak yang tepat. Karena itu, '
              'materi yang dipelajari sebelum tidur sering lebih mudah diingat keesokan harinya.\n'
              'Kurang tidur membuat seseorang sulit berkonsentrasi, mudah mengantuk di kelas, dan '
              'lebih cepat marah karena hal sepele. Penelitian pada siswa menunjukkan bahwa mereka '
              'yang tidur kurang dari tujuh jam cenderung memperoleh nilai lebih rendah, terutama '
              'pada pelajaran yang menuntut ingatan dan pemecahan masalah. Tubuh yang lelah juga '
              'lebih mudah terserang flu karena daya tahan menurun.\n'
              'Agar tidur nyenyak, para ahli menyarankan remaja menjauhkan gawai setidaknya satu '
              'jam sebelum tidur. Cahaya layar dan media sosial membuat otak tetap waspada. Kamar '
              'gelap dan sejuk, jadwal tidur teratur, serta menghindari minuman berkafein pada '
              'sore hari juga membantu. Tidur bukan kemalasan; tidur adalah bagian dari belajar '
              'itu sendiri.',
  'jenis_teks': 'Teks informasi — kesehatan',
  'element': 'Evaluasi-Apresiasi',
  'topic': 'Gagasan penutup',
  'type': 'pg',
  'stem': "Kalimat penutup 'Tidur bukan kemalasan; tidur adalah bagian dari belajar itu sendiri' "
          'bertujuan ....',
  'options': ['mengubah anggapan bahwa tidur hanya membuang waktu belajar',
              'melarang siswa belajar pada malam hari',
              'menyarankan siswa tidur di kelas saat mengantuk',
              'menyatakan tidur dapat menggantikan seluruh kegiatan belajar'],
  'answer': [0],
  'explanation': 'Penulis menegaskan kembali nilai tidur sebagai bagian dari proses belajar, '
                 'melawan anggapan tidur sebagai kemalasan. Teks tidak menyatakan tidur '
                 'menggantikan belajar.'},
 {'grade': 7,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Kancil dan Jembatan Bambu\n'
              'Di tepi sungai berair deras, hiduplah Kancil yang cerdik. Suatu pagi, ia ingin '
              'menyeberang mengambil buah jambu, tetapi jembatan bambu yang biasa dipakai telah '
              "lapuk dan miring. Buaya yang berjemur di tepian tersenyum licik. 'Naiklah ke "
              "punggungku, Kancil. Aku antar kau menyeberang,' katanya.\n"
              'Kancil tidak langsung menjawab. Ia memperhatikan mata Buaya yang terus melirik ke '
              "arahnya dan ekornya yang bergerak gelisah. 'Terima kasih,' kata Kancil sopan. "
              "'Tetapi sebelum menyeberang, aku harus menghitung jumlah buaya di sungai ini untuk "
              'laporan Raja Hutan. Berbarislah dari tepi ini sampai ke seberang, nanti kuhitung '
              "satu per satu sambil melompat.'\n"
              'Buaya yang sombong segera memanggil kawan-kawannya. Mereka berbaris rapi karena '
              'ingin terhitung paling dulu. Kancil melompat dari punggung ke punggung sambil '
              "berhitung keras-keras. Sesampainya di seberang, ia berkata, 'Terima kasih. Jumlah "
              "kalian sudah kucatat, dan aku sudah sampai.' Buaya hanya bisa menggeram, sedangkan "
              'Kancil memetik jambu sambil mengingat bahwa tawaran yang terdengar manis belum '
              'tentu berniat baik.',
  'jenis_teks': 'Teks fiksi — fabel modern',
  'element': 'Inferensial',
  'topic': 'Motivasi tokoh',
  'type': 'pg',
  'stem': 'Mengapa Kancil tidak langsung menerima tawaran Buaya untuk menyeberang?',
  'options': ['Kancil tidak ingin makan buah jambu lagi',
              'Kancil takut air sungai yang deras',
              'Kancil mencurigai niat Buaya dari gerak mata dan ekornya yang gelisah',
              'Kancil menunggu jembatan bambu diperbaiki'],
  'answer': [2],
  'explanation': 'Kancil memperhatikan mata Buaya yang melirik dan ekornya yang gelisah, tanda ia '
                 'mencurigai niat buruk di balik tawaran itu.'},
 {'grade': 7,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Kancil dan Jembatan Bambu\n'
              'Di tepi sungai berair deras, hiduplah Kancil yang cerdik. Suatu pagi, ia ingin '
              'menyeberang mengambil buah jambu, tetapi jembatan bambu yang biasa dipakai telah '
              "lapuk dan miring. Buaya yang berjemur di tepian tersenyum licik. 'Naiklah ke "
              "punggungku, Kancil. Aku antar kau menyeberang,' katanya.\n"
              'Kancil tidak langsung menjawab. Ia memperhatikan mata Buaya yang terus melirik ke '
              "arahnya dan ekornya yang bergerak gelisah. 'Terima kasih,' kata Kancil sopan. "
              "'Tetapi sebelum menyeberang, aku harus menghitung jumlah buaya di sungai ini untuk "
              'laporan Raja Hutan. Berbarislah dari tepi ini sampai ke seberang, nanti kuhitung '
              "satu per satu sambil melompat.'\n"
              'Buaya yang sombong segera memanggil kawan-kawannya. Mereka berbaris rapi karena '
              'ingin terhitung paling dulu. Kancil melompat dari punggung ke punggung sambil '
              "berhitung keras-keras. Sesampainya di seberang, ia berkata, 'Terima kasih. Jumlah "
              "kalian sudah kucatat, dan aku sudah sampai.' Buaya hanya bisa menggeram, sedangkan "
              'Kancil memetik jambu sambil mengingat bahwa tawaran yang terdengar manis belum '
              'tentu berniat baik.',
  'jenis_teks': 'Teks fiksi — fabel modern',
  'element': 'Tekstual',
  'topic': 'Pernyataan sesuai teks',
  'type': 'bs',
  'stem': 'Pilih semua pernyataan yang SESUAI dengan isi cerita.',
  'options': ['Jembatan bambu yang biasa dipakai Kancil telah lapuk dan miring',
              'Kancil menyeberang dengan melompat dari punggung ke punggung buaya',
              'Raja Hutan datang langsung untuk menghitung jumlah buaya',
              'Buaya menawarkan punggungnya untuk mengantar Kancil menyeberang'],
  'answer': [0, 1, 3],
  'explanation': 'Pernyataan bahwa Raja Hutan datang langsung tidak sesuai: laporan untuk raja '
                 'hanyalah alasan yang dibuat Kancil; raja tidak pernah datang.'},
 {'grade': 7,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Kancil dan Jembatan Bambu\n'
              'Di tepi sungai berair deras, hiduplah Kancil yang cerdik. Suatu pagi, ia ingin '
              'menyeberang mengambil buah jambu, tetapi jembatan bambu yang biasa dipakai telah '
              "lapuk dan miring. Buaya yang berjemur di tepian tersenyum licik. 'Naiklah ke "
              "punggungku, Kancil. Aku antar kau menyeberang,' katanya.\n"
              'Kancil tidak langsung menjawab. Ia memperhatikan mata Buaya yang terus melirik ke '
              "arahnya dan ekornya yang bergerak gelisah. 'Terima kasih,' kata Kancil sopan. "
              "'Tetapi sebelum menyeberang, aku harus menghitung jumlah buaya di sungai ini untuk "
              'laporan Raja Hutan. Berbarislah dari tepi ini sampai ke seberang, nanti kuhitung '
              "satu per satu sambil melompat.'\n"
              'Buaya yang sombong segera memanggil kawan-kawannya. Mereka berbaris rapi karena '
              'ingin terhitung paling dulu. Kancil melompat dari punggung ke punggung sambil '
              "berhitung keras-keras. Sesampainya di seberang, ia berkata, 'Terima kasih. Jumlah "
              "kalian sudah kucatat, dan aku sudah sampai.' Buaya hanya bisa menggeram, sedangkan "
              'Kancil memetik jambu sambil mengingat bahwa tawaran yang terdengar manis belum '
              'tentu berniat baik.',
  'jenis_teks': 'Teks fiksi — fabel modern',
  'element': 'Tekstual',
  'topic': 'Detail peristiwa',
  'type': 'pg',
  'stem': 'Alasan yang dikemukakan Kancil agar para buaya berbaris adalah ....',
  'options': ['ia harus menghitung jumlah buaya untuk laporan Raja Hutan',
              'ia akan membagikan buah jambu kepada para buaya',
              'ia ingin mengajari buaya berenang beriringan',
              'ia ingin memilih buaya terkuat sebagai penjaga sungai'],
  'answer': [0],
  'explanation': 'Kancil berdalih harus menghitung jumlah buaya untuk laporan Raja Hutan sehingga '
                 'mereka mau berbaris.'},
 {'grade': 7,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Kancil dan Jembatan Bambu\n'
              'Di tepi sungai berair deras, hiduplah Kancil yang cerdik. Suatu pagi, ia ingin '
              'menyeberang mengambil buah jambu, tetapi jembatan bambu yang biasa dipakai telah '
              "lapuk dan miring. Buaya yang berjemur di tepian tersenyum licik. 'Naiklah ke "
              "punggungku, Kancil. Aku antar kau menyeberang,' katanya.\n"
              'Kancil tidak langsung menjawab. Ia memperhatikan mata Buaya yang terus melirik ke '
              "arahnya dan ekornya yang bergerak gelisah. 'Terima kasih,' kata Kancil sopan. "
              "'Tetapi sebelum menyeberang, aku harus menghitung jumlah buaya di sungai ini untuk "
              'laporan Raja Hutan. Berbarislah dari tepi ini sampai ke seberang, nanti kuhitung '
              "satu per satu sambil melompat.'\n"
              'Buaya yang sombong segera memanggil kawan-kawannya. Mereka berbaris rapi karena '
              'ingin terhitung paling dulu. Kancil melompat dari punggung ke punggung sambil '
              "berhitung keras-keras. Sesampainya di seberang, ia berkata, 'Terima kasih. Jumlah "
              "kalian sudah kucatat, dan aku sudah sampai.' Buaya hanya bisa menggeram, sedangkan "
              'Kancil memetik jambu sambil mengingat bahwa tawaran yang terdengar manis belum '
              'tentu berniat baik.',
  'jenis_teks': 'Teks fiksi — fabel modern',
  'element': 'Inferensial',
  'topic': 'Strategi tokoh',
  'type': 'multi',
  'stem': 'Keberhasilan rencana Kancil ditopang oleh hal-hal berikut. (Pilih semua yang benar)',
  'options': ['Kancil mengamati tanda-tanda niat buruk sebelum bertindak',
              'Kancil berenang lebih cepat daripada semua buaya',
              'Kancil tetap sopan sehingga Buaya tidak curiga',
              'Kancil memanfaatkan kesombongan buaya yang ingin terhitung paling dulu'],
  'answer': [0, 2, 3],
  'explanation': 'Rencana Kancil ditopang pengamatan tanda niat buruk, kesopanan, dan pemanfaatan '
                 'kesombongan buaya. Ia tidak berenang sama sekali; ia melompat di punggung '
                 'buaya.'},
 {'grade': 7,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Kancil dan Jembatan Bambu\n'
              'Di tepi sungai berair deras, hiduplah Kancil yang cerdik. Suatu pagi, ia ingin '
              'menyeberang mengambil buah jambu, tetapi jembatan bambu yang biasa dipakai telah '
              "lapuk dan miring. Buaya yang berjemur di tepian tersenyum licik. 'Naiklah ke "
              "punggungku, Kancil. Aku antar kau menyeberang,' katanya.\n"
              'Kancil tidak langsung menjawab. Ia memperhatikan mata Buaya yang terus melirik ke '
              "arahnya dan ekornya yang bergerak gelisah. 'Terima kasih,' kata Kancil sopan. "
              "'Tetapi sebelum menyeberang, aku harus menghitung jumlah buaya di sungai ini untuk "
              'laporan Raja Hutan. Berbarislah dari tepi ini sampai ke seberang, nanti kuhitung '
              "satu per satu sambil melompat.'\n"
              'Buaya yang sombong segera memanggil kawan-kawannya. Mereka berbaris rapi karena '
              'ingin terhitung paling dulu. Kancil melompat dari punggung ke punggung sambil '
              "berhitung keras-keras. Sesampainya di seberang, ia berkata, 'Terima kasih. Jumlah "
              "kalian sudah kucatat, dan aku sudah sampai.' Buaya hanya bisa menggeram, sedangkan "
              'Kancil memetik jambu sambil mengingat bahwa tawaran yang terdengar manis belum '
              'tentu berniat baik.',
  'jenis_teks': 'Teks fiksi — fabel modern',
  'element': 'Evaluasi-Apresiasi',
  'topic': 'Amanat fabel',
  'type': 'pg',
  'stem': 'Pelajaran utama yang dapat diambil dari fabel tersebut adalah ....',
  'options': ['tawaran bantuan harus selalu ditolak',
              'hewan yang sombong pasti kalah dari hewan yang kecil',
              'kecerdikan dan kewaspadaan dapat menyelamatkan diri dari niat buruk yang '
              'tersembunyi',
              'berbohong selalu dibenarkan dalam keadaan apa pun'],
  'answer': [2],
  'explanation': 'Cerita menonjolkan kewaspadaan membaca niat dan kecerdikan menyusun jalan '
                 'keluar, bukan penolakan semua bantuan atau pembenaran berbohong secara umum.'},
 {'grade': 7,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Panel Surya di Atap Sekolah\n'
              'Atap SMP Cahaya Bangsa kini dipenuhi panel berwarna biru tua. Panel surya itu '
              'mengubah cahaya matahari menjadi listrik untuk lampu kelas, kipas angin, dan '
              'komputer perpustakaan. Pada hari cerah, sekolah hampir tidak perlu membeli listrik '
              'dari jaringan umum pada siang hari. Kelebihan listrik disimpan dalam baterai untuk '
              'dipakai saat mendung.\n'
              'Kepala sekolah menjelaskan bahwa biaya pemasangan memang tidak murah. Namun, biaya '
              'itu ditanggung bersama oleh pemerintah daerah dan sumbangan alumni. Dalam lima '
              'tahun, penghematan tagihan listrik diperkirakan menutup biaya perawatan panel. '
              'Siswa juga dilibatkan: anggota klub sains mencatat jumlah listrik yang dihasilkan '
              'setiap pekan dan memajangnya di papan pengumuman.\n'
              'Selain menghemat biaya, panel surya mengurangi bahan bakar fosil penghasil gas '
              'penyebab pemanasan bumi. Sekolah itu kini menjadi tempat belajar bagi sekolah lain '
              "di kecamatan yang sama. 'Kami ingin siswa melihat bahwa teknologi ramah lingkungan "
              "bukan sekadar teori di buku,' kata kepala sekolah. 'Ia bekerja di atas kepala "
              "mereka setiap hari.'",
  'jenis_teks': 'Teks informasi — teknologi dan sains populer',
  'element': 'Tekstual',
  'topic': 'Informasi tersurat',
  'type': 'pg',
  'stem': 'Listrik dari panel surya di sekolah tersebut dipakai untuk keperluan berikut, kecuali '
          '....',
  'options': ['menggerakkan bus sekolah', 'lampu kelas', 'komputer di perpustakaan', 'kipas angin'],
  'answer': [0],
  'explanation': 'Teks menyebut lampu kelas, kipas angin, dan komputer perpustakaan. Bus sekolah '
                 'tidak disebutkan.'},
 {'grade': 7,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Panel Surya di Atap Sekolah\n'
              'Atap SMP Cahaya Bangsa kini dipenuhi panel berwarna biru tua. Panel surya itu '
              'mengubah cahaya matahari menjadi listrik untuk lampu kelas, kipas angin, dan '
              'komputer perpustakaan. Pada hari cerah, sekolah hampir tidak perlu membeli listrik '
              'dari jaringan umum pada siang hari. Kelebihan listrik disimpan dalam baterai untuk '
              'dipakai saat mendung.\n'
              'Kepala sekolah menjelaskan bahwa biaya pemasangan memang tidak murah. Namun, biaya '
              'itu ditanggung bersama oleh pemerintah daerah dan sumbangan alumni. Dalam lima '
              'tahun, penghematan tagihan listrik diperkirakan menutup biaya perawatan panel. '
              'Siswa juga dilibatkan: anggota klub sains mencatat jumlah listrik yang dihasilkan '
              'setiap pekan dan memajangnya di papan pengumuman.\n'
              'Selain menghemat biaya, panel surya mengurangi bahan bakar fosil penghasil gas '
              'penyebab pemanasan bumi. Sekolah itu kini menjadi tempat belajar bagi sekolah lain '
              "di kecamatan yang sama. 'Kami ingin siswa melihat bahwa teknologi ramah lingkungan "
              "bukan sekadar teori di buku,' kata kepala sekolah. 'Ia bekerja di atas kepala "
              "mereka setiap hari.'",
  'jenis_teks': 'Teks informasi — teknologi dan sains populer',
  'element': 'Inferensial',
  'topic': 'Sebab-akibat',
  'type': 'pg',
  'stem': 'Mengapa sekolah tetap memiliki listrik saat cuaca mendung?',
  'options': ['Karena panel surya bekerja lebih kuat saat mendung',
              'Karena pemerintah daerah mengirim listrik setiap hari mendung',
              'Karena kelebihan listrik pada hari cerah disimpan dalam baterai',
              'Karena siswa klub sains menghasilkan listrik tambahan'],
  'answer': [2],
  'explanation': 'Teks menyatakan kelebihan listrik disimpan dalam baterai untuk dipakai saat '
                 'mendung.'},
 {'grade': 7,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Panel Surya di Atap Sekolah\n'
              'Atap SMP Cahaya Bangsa kini dipenuhi panel berwarna biru tua. Panel surya itu '
              'mengubah cahaya matahari menjadi listrik untuk lampu kelas, kipas angin, dan '
              'komputer perpustakaan. Pada hari cerah, sekolah hampir tidak perlu membeli listrik '
              'dari jaringan umum pada siang hari. Kelebihan listrik disimpan dalam baterai untuk '
              'dipakai saat mendung.\n'
              'Kepala sekolah menjelaskan bahwa biaya pemasangan memang tidak murah. Namun, biaya '
              'itu ditanggung bersama oleh pemerintah daerah dan sumbangan alumni. Dalam lima '
              'tahun, penghematan tagihan listrik diperkirakan menutup biaya perawatan panel. '
              'Siswa juga dilibatkan: anggota klub sains mencatat jumlah listrik yang dihasilkan '
              'setiap pekan dan memajangnya di papan pengumuman.\n'
              'Selain menghemat biaya, panel surya mengurangi bahan bakar fosil penghasil gas '
              'penyebab pemanasan bumi. Sekolah itu kini menjadi tempat belajar bagi sekolah lain '
              "di kecamatan yang sama. 'Kami ingin siswa melihat bahwa teknologi ramah lingkungan "
              "bukan sekadar teori di buku,' kata kepala sekolah. 'Ia bekerja di atas kepala "
              "mereka setiap hari.'",
  'jenis_teks': 'Teks informasi — teknologi dan sains populer',
  'element': 'Evaluasi-Apresiasi',
  'topic': 'Penilaian kebijakan',
  'type': 'pg',
  'stem': 'Keputusan melibatkan siswa mencatat produksi listrik setiap pekan dinilai tepat '
          'terutama karena ....',
  'options': ['siswa tidak perlu lagi mempelajari teori energi di kelas',
              'catatan siswa membuat panel menghasilkan listrik lebih banyak',
              'siswa belajar langsung memantau manfaat teknologi yang dipakai sekolahnya',
              'siswa dapat menggantikan petugas perawatan panel'],
  'answer': [2],
  'explanation': 'Keterlibatan itu membuat teknologi menjadi bahan belajar nyata, sejalan dengan '
                 'pernyataan kepala sekolah. Catatan tidak menambah produksi listrik.'},
 {'grade': 7,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Panel Surya di Atap Sekolah\n'
              'Atap SMP Cahaya Bangsa kini dipenuhi panel berwarna biru tua. Panel surya itu '
              'mengubah cahaya matahari menjadi listrik untuk lampu kelas, kipas angin, dan '
              'komputer perpustakaan. Pada hari cerah, sekolah hampir tidak perlu membeli listrik '
              'dari jaringan umum pada siang hari. Kelebihan listrik disimpan dalam baterai untuk '
              'dipakai saat mendung.\n'
              'Kepala sekolah menjelaskan bahwa biaya pemasangan memang tidak murah. Namun, biaya '
              'itu ditanggung bersama oleh pemerintah daerah dan sumbangan alumni. Dalam lima '
              'tahun, penghematan tagihan listrik diperkirakan menutup biaya perawatan panel. '
              'Siswa juga dilibatkan: anggota klub sains mencatat jumlah listrik yang dihasilkan '
              'setiap pekan dan memajangnya di papan pengumuman.\n'
              'Selain menghemat biaya, panel surya mengurangi bahan bakar fosil penghasil gas '
              'penyebab pemanasan bumi. Sekolah itu kini menjadi tempat belajar bagi sekolah lain '
              "di kecamatan yang sama. 'Kami ingin siswa melihat bahwa teknologi ramah lingkungan "
              "bukan sekadar teori di buku,' kata kepala sekolah. 'Ia bekerja di atas kepala "
              "mereka setiap hari.'",
  'jenis_teks': 'Teks informasi — teknologi dan sains populer',
  'element': 'Inferensial',
  'topic': 'Pernyataan benar',
  'type': 'bs',
  'stem': 'Pilih semua pernyataan yang BENAR berdasarkan teks.',
  'options': ['Panel surya sekolah menghasilkan listrik terutama pada malam hari',
              'Biaya pemasangan panel ditanggung bersama pemerintah daerah dan alumni',
              'Sekolah lain di kecamatan yang sama belajar dari sekolah tersebut',
              'Penghematan tagihan diperkirakan menutup biaya perawatan dalam lima tahun'],
  'answer': [1, 2, 3],
  'explanation': 'Pernyataan bahwa panel menghasilkan listrik terutama malam hari keliru: panel '
                 'bekerja dari cahaya matahari pada siang hari; malam atau mendung mengandalkan '
                 'baterai.'},
 {'grade': 7,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Panel Surya di Atap Sekolah\n'
              'Atap SMP Cahaya Bangsa kini dipenuhi panel berwarna biru tua. Panel surya itu '
              'mengubah cahaya matahari menjadi listrik untuk lampu kelas, kipas angin, dan '
              'komputer perpustakaan. Pada hari cerah, sekolah hampir tidak perlu membeli listrik '
              'dari jaringan umum pada siang hari. Kelebihan listrik disimpan dalam baterai untuk '
              'dipakai saat mendung.\n'
              'Kepala sekolah menjelaskan bahwa biaya pemasangan memang tidak murah. Namun, biaya '
              'itu ditanggung bersama oleh pemerintah daerah dan sumbangan alumni. Dalam lima '
              'tahun, penghematan tagihan listrik diperkirakan menutup biaya perawatan panel. '
              'Siswa juga dilibatkan: anggota klub sains mencatat jumlah listrik yang dihasilkan '
              'setiap pekan dan memajangnya di papan pengumuman.\n'
              'Selain menghemat biaya, panel surya mengurangi bahan bakar fosil penghasil gas '
              'penyebab pemanasan bumi. Sekolah itu kini menjadi tempat belajar bagi sekolah lain '
              "di kecamatan yang sama. 'Kami ingin siswa melihat bahwa teknologi ramah lingkungan "
              "bukan sekadar teori di buku,' kata kepala sekolah. 'Ia bekerja di atas kepala "
              "mereka setiap hari.'",
  'jenis_teks': 'Teks informasi — teknologi dan sains populer',
  'element': 'Evaluasi-Apresiasi',
  'topic': 'Maksud kutipan',
  'type': 'pg',
  'stem': "Pernyataan kepala sekolah bahwa teknologi ramah lingkungan 'bekerja di atas kepala "
          "mereka setiap hari' maksudnya adalah ....",
  'options': ['teori di buku pelajaran sudah tidak diperlukan lagi',
              'teknologi itu nyata dan berfungsi dalam kehidupan sehari-hari siswa, bukan hanya '
              'teori',
              'panel surya hanya bermanfaat bagi siswa yang duduk di lantai atas',
              'siswa harus naik ke atap setiap hari untuk memeriksa panel'],
  'answer': [1],
  'explanation': 'Kutipan itu menegaskan teknologi ramah lingkungan hadir nyata di lingkungan '
                 'siswa, melengkapi teori di buku.'},
 {'grade': 7,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Pagi di Pemantang Sawah\n'
              'Embun masih menempel di ujung daun,\n'
              'langkah Ayah menyusuri pematang basah.\n'
              'Cangkul di bahu, caping menahan silau,\n'
              'ia menyapa padi yang mulai menguning.\n'
              '\n'
              'Burung-burung kecil beterbangan rendah,\n'
              'mematuk serangga di antara batang.\n'
              'Ibu datang membawa bakul dan termos,\n'
              'aroma teh hangat menyusul angin pagi.\n'
              '\n'
              'Aku berlari kecil di belakang mereka,\n'
              'sepatu belepotan lumpur, hati ringan.\n'
              'Di sawah ini aku belajar pelan-pelan:\n'
              'rezeki tumbuh dari sabar dan tangan yang tekun.',
  'jenis_teks': 'Puisi pendek',
  'element': 'Tekstual',
  'topic': 'Isi puisi',
  'type': 'pg',
  'stem': 'Suasana yang digambarkan pada bait pertama puisi adalah ....',
  'options': ['panen raya yang ramai oleh warga desa',
              'malam yang gelap di tengah sawah',
              'hujan deras yang membanjiri pematang',
              'pagi hari di sawah dengan embun dan padi yang mulai menguning'],
  'answer': [3],
  'explanation': 'Embun di ujung daun, caping menahan silau, dan padi menguning menandai pagi hari '
                 'di sawah.'},
 {'grade': 7,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Pagi di Pemantang Sawah\n'
              'Embun masih menempel di ujung daun,\n'
              'langkah Ayah menyusuri pematang basah.\n'
              'Cangkul di bahu, caping menahan silau,\n'
              'ia menyapa padi yang mulai menguning.\n'
              '\n'
              'Burung-burung kecil beterbangan rendah,\n'
              'mematuk serangga di antara batang.\n'
              'Ibu datang membawa bakul dan termos,\n'
              'aroma teh hangat menyusul angin pagi.\n'
              '\n'
              'Aku berlari kecil di belakang mereka,\n'
              'sepatu belepotan lumpur, hati ringan.\n'
              'Di sawah ini aku belajar pelan-pelan:\n'
              'rezeki tumbuh dari sabar dan tangan yang tekun.',
  'jenis_teks': 'Puisi pendek',
  'element': 'Tekstual',
  'topic': 'Pernyataan sesuai puisi',
  'type': 'bs',
  'stem': 'Pilih semua pernyataan yang SESUAI dengan isi puisi.',
  'options': ['Aku membantu Ayah mencangkul sawah sejak subuh',
              'Ibu membawa bakul dan termos berisi teh hangat',
              'Burung-burung kecil mematuk serangga di antara batang padi',
              'Ayah berjalan menyusuri pematang sambil membawa cangkul'],
  'answer': [1, 2, 3],
  'explanation': "Pernyataan bahwa 'aku' mencangkul sejak subuh tidak sesuai: ia berlari kecil di "
                 'belakang orang tuanya.'},
 {'grade': 7,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Pagi di Pemantang Sawah\n'
              'Embun masih menempel di ujung daun,\n'
              'langkah Ayah menyusuri pematang basah.\n'
              'Cangkul di bahu, caping menahan silau,\n'
              'ia menyapa padi yang mulai menguning.\n'
              '\n'
              'Burung-burung kecil beterbangan rendah,\n'
              'mematuk serangga di antara batang.\n'
              'Ibu datang membawa bakul dan termos,\n'
              'aroma teh hangat menyusul angin pagi.\n'
              '\n'
              'Aku berlari kecil di belakang mereka,\n'
              'sepatu belepotan lumpur, hati ringan.\n'
              'Di sawah ini aku belajar pelan-pelan:\n'
              'rezeki tumbuh dari sabar dan tangan yang tekun.',
  'jenis_teks': 'Puisi pendek',
  'element': 'Inferensial',
  'topic': 'Makna tersirat',
  'type': 'pg',
  'stem': "Baris 'sepatu belepotan lumpur, hati ringan' menunjukkan perasaan aku lirik yang ....",
  'options': ['kesal karena sepatunya kotor',
              'takut tertinggal dari Ayah dan Ibu',
              'gembira dan tidak terbebani meski berjalan di lumpur sawah',
              'lelah setelah bekerja seharian'],
  'answer': [2],
  'explanation': 'Kontras sepatu kotor dan hati ringan menunjukkan kegembiraan aku lirik berada di '
                 'sawah bersama orang tua.'},
 {'grade': 7,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Pagi di Pemantang Sawah\n'
              'Embun masih menempel di ujung daun,\n'
              'langkah Ayah menyusuri pematang basah.\n'
              'Cangkul di bahu, caping menahan silau,\n'
              'ia menyapa padi yang mulai menguning.\n'
              '\n'
              'Burung-burung kecil beterbangan rendah,\n'
              'mematuk serangga di antara batang.\n'
              'Ibu datang membawa bakul dan termos,\n'
              'aroma teh hangat menyusul angin pagi.\n'
              '\n'
              'Aku berlari kecil di belakang mereka,\n'
              'sepatu belepotan lumpur, hati ringan.\n'
              'Di sawah ini aku belajar pelan-pelan:\n'
              'rezeki tumbuh dari sabar dan tangan yang tekun.',
  'jenis_teks': 'Puisi pendek',
  'element': 'Evaluasi-Apresiasi',
  'topic': 'Nilai puisi',
  'type': 'multi',
  'stem': 'Nilai atau pelajaran yang dapat dipetik dari puisi tersebut adalah .... (Pilih semua '
          'yang benar)',
  'options': ['Kebersamaan keluarga dapat menghadirkan kebahagiaan sederhana',
              'Alam pedesaan layak disyukuri dan dijaga',
              'Anak sebaiknya menjauhi pekerjaan orang tuanya di sawah',
              'Rezeki diperoleh melalui kesabaran dan ketekunan bekerja'],
  'answer': [0, 1, 3],
  'explanation': 'Bait terakhir menegaskan sabar dan tekun; kebersamaan keluarga dan keindahan '
                 'alam terasa sepanjang puisi. Menjauhi pekerjaan orang tua bertentangan dengan '
                 'isi puisi.'},
 {'grade': 7,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Pagi di Pemantang Sawah\n'
              'Embun masih menempel di ujung daun,\n'
              'langkah Ayah menyusuri pematang basah.\n'
              'Cangkul di bahu, caping menahan silau,\n'
              'ia menyapa padi yang mulai menguning.\n'
              '\n'
              'Burung-burung kecil beterbangan rendah,\n'
              'mematuk serangga di antara batang.\n'
              'Ibu datang membawa bakul dan termos,\n'
              'aroma teh hangat menyusul angin pagi.\n'
              '\n'
              'Aku berlari kecil di belakang mereka,\n'
              'sepatu belepotan lumpur, hati ringan.\n'
              'Di sawah ini aku belajar pelan-pelan:\n'
              'rezeki tumbuh dari sabar dan tangan yang tekun.',
  'jenis_teks': 'Puisi pendek',
  'element': 'Evaluasi-Apresiasi',
  'topic': 'Apresiasi bahasa',
  'type': 'pg',
  'stem': 'Penggunaan gambaran embun, aroma teh, dan angin pagi dalam puisi berfungsi untuk ....',
  'options': ['menjelaskan cara menanam padi yang benar',
              'membuat pembaca ikut merasakan suasana pagi di sawah',
              'menunjukkan bahwa puisi itu adalah laporan cuaca',
              'menggantikan penjelasan tentang musim panen'],
  'answer': [1],
  'explanation': 'Gambaran indra penglihatan, penciuman, dan peraba menghadirkan suasana sawah '
                 'secara hidup bagi pembaca.'},
 {'grade': 8,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Batik Tulis yang Bertahan di Era Digital\n'
              'Di sebuah gang sempit di Yogyakarta, Bu Lastri masih menggambar motif batik dengan '
              'canting di atas kain mori. Setiap helai kain batik tulis membutuhkan waktu dua '
              'sampai tiga pekan, mulai dari menggambar pola, menutup bagian tertentu dengan malam '
              'atau lilin panas, mencelup warna, hingga melorod atau menghilangkan lilin. Karena '
              'dikerjakan tangan, tidak ada dua kain yang benar-benar sama; goresan kecil yang '
              'berbeda justru menjadi tanda keasliannya.\n'
              'Ketika batik cetak yang murah membanjiri pasar, banyak perajin batik tulis gulung '
              'tikar. Harga kain tulis yang jauh lebih mahal membuat pembeli beralih. Namun, Bu '
              'Lastri dan kelompok perajinnya tidak menyerah. Mereka memanfaatkan media sosial '
              'untuk memperlihatkan proses pembuatan batik melalui video pendek. Penonton dari '
              'berbagai kota, bahkan luar negeri, mulai memahami mengapa kain tulis dihargai '
              'tinggi dan memesan motif khusus.\n'
              'Kini kelompok itu juga mengadakan kelas membatik bagi siswa sekolah. Anak-anak '
              'belajar bahwa motif seperti parang dan kawung menyimpan cerita dan harapan baik '
              'dari leluhur. Bu Lastri berkata, teknologi boleh berubah, tetapi ketekunan tangan '
              'dan makna di balik motif tidak boleh hilang. Batik tulis bertahan bukan karena '
              'menolak zaman, melainkan karena berani memperkenalkan dirinya dengan cara baru.',
  'jenis_teks': 'Teks informasi — budaya',
  'element': 'Tekstual',
  'topic': 'Informasi tersurat',
  'type': 'pg',
  'stem': 'Mengapa tidak ada dua kain batik tulis yang benar-benar sama menurut teks?',
  'options': ['Karena dikerjakan dengan tangan sehingga goresannya sedikit berbeda',
              'Karena motifnya selalu digambar dengan mesin yang berbeda',
              'Karena setiap kain dicelup warna yang sama sekali acak',
              'Karena kain mori yang dipakai selalu berubah warna'],
  'answer': [0],
  'explanation': 'Teks menyatakan pekerjaan tangan membuat goresan kecil berbeda, dan perbedaan '
                 'itu menjadi tanda keaslian.'},
 {'grade': 8,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Batik Tulis yang Bertahan di Era Digital\n'
              'Di sebuah gang sempit di Yogyakarta, Bu Lastri masih menggambar motif batik dengan '
              'canting di atas kain mori. Setiap helai kain batik tulis membutuhkan waktu dua '
              'sampai tiga pekan, mulai dari menggambar pola, menutup bagian tertentu dengan malam '
              'atau lilin panas, mencelup warna, hingga melorod atau menghilangkan lilin. Karena '
              'dikerjakan tangan, tidak ada dua kain yang benar-benar sama; goresan kecil yang '
              'berbeda justru menjadi tanda keasliannya.\n'
              'Ketika batik cetak yang murah membanjiri pasar, banyak perajin batik tulis gulung '
              'tikar. Harga kain tulis yang jauh lebih mahal membuat pembeli beralih. Namun, Bu '
              'Lastri dan kelompok perajinnya tidak menyerah. Mereka memanfaatkan media sosial '
              'untuk memperlihatkan proses pembuatan batik melalui video pendek. Penonton dari '
              'berbagai kota, bahkan luar negeri, mulai memahami mengapa kain tulis dihargai '
              'tinggi dan memesan motif khusus.\n'
              'Kini kelompok itu juga mengadakan kelas membatik bagi siswa sekolah. Anak-anak '
              'belajar bahwa motif seperti parang dan kawung menyimpan cerita dan harapan baik '
              'dari leluhur. Bu Lastri berkata, teknologi boleh berubah, tetapi ketekunan tangan '
              'dan makna di balik motif tidak boleh hilang. Batik tulis bertahan bukan karena '
              'menolak zaman, melainkan karena berani memperkenalkan dirinya dengan cara baru.',
  'jenis_teks': 'Teks informasi — budaya',
  'element': 'Inferensial',
  'topic': 'Sebab-akibat',
  'type': 'pg',
  'stem': 'Mengapa banyak perajin batik tulis gulung tikar ketika batik cetak membanjiri pasar?',
  'options': ['Karena pembeli beralih ke batik cetak yang jauh lebih murah',
              'Karena motif parang dan kawung dilarang dipakai',
              'Karena bahan kain mori tidak lagi diproduksi',
              'Karena pemerintah melarang pembuatan batik tulis'],
  'answer': [0],
  'explanation': 'Harga batik tulis jauh lebih mahal sehingga pembeli beralih ke batik cetak '
                 'murah; itulah sebab perajin gulung tikar.'},
 {'grade': 8,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Batik Tulis yang Bertahan di Era Digital\n'
              'Di sebuah gang sempit di Yogyakarta, Bu Lastri masih menggambar motif batik dengan '
              'canting di atas kain mori. Setiap helai kain batik tulis membutuhkan waktu dua '
              'sampai tiga pekan, mulai dari menggambar pola, menutup bagian tertentu dengan malam '
              'atau lilin panas, mencelup warna, hingga melorod atau menghilangkan lilin. Karena '
              'dikerjakan tangan, tidak ada dua kain yang benar-benar sama; goresan kecil yang '
              'berbeda justru menjadi tanda keasliannya.\n'
              'Ketika batik cetak yang murah membanjiri pasar, banyak perajin batik tulis gulung '
              'tikar. Harga kain tulis yang jauh lebih mahal membuat pembeli beralih. Namun, Bu '
              'Lastri dan kelompok perajinnya tidak menyerah. Mereka memanfaatkan media sosial '
              'untuk memperlihatkan proses pembuatan batik melalui video pendek. Penonton dari '
              'berbagai kota, bahkan luar negeri, mulai memahami mengapa kain tulis dihargai '
              'tinggi dan memesan motif khusus.\n'
              'Kini kelompok itu juga mengadakan kelas membatik bagi siswa sekolah. Anak-anak '
              'belajar bahwa motif seperti parang dan kawung menyimpan cerita dan harapan baik '
              'dari leluhur. Bu Lastri berkata, teknologi boleh berubah, tetapi ketekunan tangan '
              'dan makna di balik motif tidak boleh hilang. Batik tulis bertahan bukan karena '
              'menolak zaman, melainkan karena berani memperkenalkan dirinya dengan cara baru.',
  'jenis_teks': 'Teks informasi — budaya',
  'element': 'Tekstual',
  'topic': 'Pernyataan sesuai teks',
  'type': 'bs',
  'stem': 'Pilih semua pernyataan yang SESUAI dengan isi teks.',
  'options': ['Kelas membatik hanya dibuka untuk pembeli dari luar negeri',
              'Motif parang dan kawung menyimpan cerita dan harapan baik',
              'Satu helai batik tulis membutuhkan waktu dua sampai tiga pekan',
              'Kelompok Bu Lastri memperlihatkan proses membatik melalui video pendek di media '
              'sosial'],
  'answer': [1, 2, 3],
  'explanation': 'Pernyataan bahwa kelas membatik hanya untuk pembeli luar negeri keliru: kelas '
                 'itu diadakan bagi siswa sekolah.'},
 {'grade': 8,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Batik Tulis yang Bertahan di Era Digital\n'
              'Di sebuah gang sempit di Yogyakarta, Bu Lastri masih menggambar motif batik dengan '
              'canting di atas kain mori. Setiap helai kain batik tulis membutuhkan waktu dua '
              'sampai tiga pekan, mulai dari menggambar pola, menutup bagian tertentu dengan malam '
              'atau lilin panas, mencelup warna, hingga melorod atau menghilangkan lilin. Karena '
              'dikerjakan tangan, tidak ada dua kain yang benar-benar sama; goresan kecil yang '
              'berbeda justru menjadi tanda keasliannya.\n'
              'Ketika batik cetak yang murah membanjiri pasar, banyak perajin batik tulis gulung '
              'tikar. Harga kain tulis yang jauh lebih mahal membuat pembeli beralih. Namun, Bu '
              'Lastri dan kelompok perajinnya tidak menyerah. Mereka memanfaatkan media sosial '
              'untuk memperlihatkan proses pembuatan batik melalui video pendek. Penonton dari '
              'berbagai kota, bahkan luar negeri, mulai memahami mengapa kain tulis dihargai '
              'tinggi dan memesan motif khusus.\n'
              'Kini kelompok itu juga mengadakan kelas membatik bagi siswa sekolah. Anak-anak '
              'belajar bahwa motif seperti parang dan kawung menyimpan cerita dan harapan baik '
              'dari leluhur. Bu Lastri berkata, teknologi boleh berubah, tetapi ketekunan tangan '
              'dan makna di balik motif tidak boleh hilang. Batik tulis bertahan bukan karena '
              'menolak zaman, melainkan karena berani memperkenalkan dirinya dengan cara baru.',
  'jenis_teks': 'Teks informasi — budaya',
  'element': 'Inferensial',
  'topic': 'Strategi bertahan',
  'type': 'multi',
  'stem': 'Cara kelompok Bu Lastri bertahan menghadapi persaingan batik cetak adalah .... (Pilih '
          'semua yang benar)',
  'options': ['Memperlihatkan proses pembuatan agar pembeli memahami nilai kain tulis',
              'Menurunkan harga kain tulis menyamai batik cetak',
              'Mengajarkan membatik dan makna motif kepada siswa sekolah',
              'Menerima pesanan motif khusus dari pembeli berbagai kota'],
  'answer': [0, 2, 3],
  'explanation': 'Teks tidak menyebut penurunan harga; strategi mereka adalah edukasi lewat video, '
                 'pesanan khusus, dan kelas membatik.'},
 {'grade': 8,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Batik Tulis yang Bertahan di Era Digital\n'
              'Di sebuah gang sempit di Yogyakarta, Bu Lastri masih menggambar motif batik dengan '
              'canting di atas kain mori. Setiap helai kain batik tulis membutuhkan waktu dua '
              'sampai tiga pekan, mulai dari menggambar pola, menutup bagian tertentu dengan malam '
              'atau lilin panas, mencelup warna, hingga melorod atau menghilangkan lilin. Karena '
              'dikerjakan tangan, tidak ada dua kain yang benar-benar sama; goresan kecil yang '
              'berbeda justru menjadi tanda keasliannya.\n'
              'Ketika batik cetak yang murah membanjiri pasar, banyak perajin batik tulis gulung '
              'tikar. Harga kain tulis yang jauh lebih mahal membuat pembeli beralih. Namun, Bu '
              'Lastri dan kelompok perajinnya tidak menyerah. Mereka memanfaatkan media sosial '
              'untuk memperlihatkan proses pembuatan batik melalui video pendek. Penonton dari '
              'berbagai kota, bahkan luar negeri, mulai memahami mengapa kain tulis dihargai '
              'tinggi dan memesan motif khusus.\n'
              'Kini kelompok itu juga mengadakan kelas membatik bagi siswa sekolah. Anak-anak '
              'belajar bahwa motif seperti parang dan kawung menyimpan cerita dan harapan baik '
              'dari leluhur. Bu Lastri berkata, teknologi boleh berubah, tetapi ketekunan tangan '
              'dan makna di balik motif tidak boleh hilang. Batik tulis bertahan bukan karena '
              'menolak zaman, melainkan karena berani memperkenalkan dirinya dengan cara baru.',
  'jenis_teks': 'Teks informasi — budaya',
  'element': 'Evaluasi-Apresiasi',
  'topic': 'Simpulan penulis',
  'type': 'pg',
  'stem': 'Kalimat terakhir teks menunjukkan penilaian penulis bahwa tradisi dapat bertahan '
          'apabila ....',
  'options': ['hanya dijual kepada pembeli luar negeri',
              'meniru persis cara produksi pabrik modern',
              'menolak semua teknologi baru',
              'berani memperkenalkan diri dengan cara baru tanpa kehilangan makna aslinya'],
  'answer': [3],
  'explanation': 'Penulis menegaskan batik tulis bertahan karena berani memakai cara baru, bukan '
                 'karena menolak zaman atau meniru pabrik.'},
 {'grade': 8,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Robot Kecil Bernama Raka\n'
              'Tim robotik sekolah Nadia hampir bubar. Robot mereka, Raka, selalu berbelok ke kiri '
              'setiap kali melewati garis hitam di lantai arena. Lomba tinggal dua pekan lagi, dan '
              "Bimo, ketua tim, mulai menyalahkan Nadia yang bertugas memprogram sensor. 'Kode "
              "kamu yang salah,' katanya ketus di depan anggota lain. Nadia menunduk, menahan "
              'malu, lalu pulang tanpa membela diri.\n'
              'Malam itu Nadia membuka kembali catatan pengujiannya. Ia menemukan pola: Raka '
              'berbelok hanya ketika cahaya dari jendela arena sangat terang. Keesokan harinya, ia '
              'datang lebih pagi dan menguji robot dengan tirai tertutup, lalu terbuka. Dugaan itu '
              'terbukti; sensor cahaya terganggu pantulan lantai yang mengilap. Nadia menambahkan '
              'penutup kecil pada sensor dan mengatur ulang ambang cahayanya.\n'
              'Saat tim berkumpul, Nadia memperlihatkan hasil uji itu dengan tenang, lengkap '
              'dengan catatan datanya. Bimo terdiam, lalu meminta maaf karena telah menuduh tanpa '
              'memeriksa. Mereka berlatih bersama setiap sore, bergantian menjaga agar tidak ada '
              'lagi yang bekerja sendirian. Pada hari lomba, Raka menyelesaikan lintasan tanpa '
              'keluar garis. Tim Nadia memang hanya meraih juara kedua, tetapi Bimo berkata sambil '
              "tersenyum, 'Kita kalah cepat, tetapi menang sebagai tim.'",
  'jenis_teks': 'Teks fiksi — cerpen remaja',
  'element': 'Tekstual',
  'topic': 'Detail peristiwa',
  'type': 'pg',
  'stem': 'Apa masalah yang dialami robot Raka sebelum lomba?',
  'options': ['Robot kehabisan baterai di tengah arena',
              'Robot tidak dapat menyala sama sekali',
              'Robot berjalan terlalu cepat hingga menabrak dinding',
              'Robot selalu berbelok ke kiri saat melewati garis hitam'],
  'answer': [3],
  'explanation': 'Teks membuka masalah utama: Raka selalu berbelok ke kiri setiap melewati garis '
                 'hitam di lantai arena.'},
 {'grade': 8,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Robot Kecil Bernama Raka\n'
              'Tim robotik sekolah Nadia hampir bubar. Robot mereka, Raka, selalu berbelok ke kiri '
              'setiap kali melewati garis hitam di lantai arena. Lomba tinggal dua pekan lagi, dan '
              "Bimo, ketua tim, mulai menyalahkan Nadia yang bertugas memprogram sensor. 'Kode "
              "kamu yang salah,' katanya ketus di depan anggota lain. Nadia menunduk, menahan "
              'malu, lalu pulang tanpa membela diri.\n'
              'Malam itu Nadia membuka kembali catatan pengujiannya. Ia menemukan pola: Raka '
              'berbelok hanya ketika cahaya dari jendela arena sangat terang. Keesokan harinya, ia '
              'datang lebih pagi dan menguji robot dengan tirai tertutup, lalu terbuka. Dugaan itu '
              'terbukti; sensor cahaya terganggu pantulan lantai yang mengilap. Nadia menambahkan '
              'penutup kecil pada sensor dan mengatur ulang ambang cahayanya.\n'
              'Saat tim berkumpul, Nadia memperlihatkan hasil uji itu dengan tenang, lengkap '
              'dengan catatan datanya. Bimo terdiam, lalu meminta maaf karena telah menuduh tanpa '
              'memeriksa. Mereka berlatih bersama setiap sore, bergantian menjaga agar tidak ada '
              'lagi yang bekerja sendirian. Pada hari lomba, Raka menyelesaikan lintasan tanpa '
              'keluar garis. Tim Nadia memang hanya meraih juara kedua, tetapi Bimo berkata sambil '
              "tersenyum, 'Kita kalah cepat, tetapi menang sebagai tim.'",
  'jenis_teks': 'Teks fiksi — cerpen remaja',
  'element': 'Inferensial',
  'topic': 'Watak tokoh',
  'type': 'multi',
  'stem': 'Sifat Nadia yang tampak dalam cerita adalah .... (Pilih semua yang benar)',
  'options': ['Pendendam, karena ia menolak bekerja sama lagi dengan Bimo',
              'Tekun, karena ia datang lebih pagi untuk menguji robot',
              'Tenang, karena ia membuktikan dugaannya dengan data, bukan emosi',
              'Teliti, karena ia menemukan pola gangguan dari catatan pengujian'],
  'answer': [1, 2, 3],
  'explanation': 'Nadia tidak pendendam; ia tetap bekerja sama dan berlatih bersama tim setelah '
                 'Bimo meminta maaf.'},
 {'grade': 8,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Robot Kecil Bernama Raka\n'
              'Tim robotik sekolah Nadia hampir bubar. Robot mereka, Raka, selalu berbelok ke kiri '
              'setiap kali melewati garis hitam di lantai arena. Lomba tinggal dua pekan lagi, dan '
              "Bimo, ketua tim, mulai menyalahkan Nadia yang bertugas memprogram sensor. 'Kode "
              "kamu yang salah,' katanya ketus di depan anggota lain. Nadia menunduk, menahan "
              'malu, lalu pulang tanpa membela diri.\n'
              'Malam itu Nadia membuka kembali catatan pengujiannya. Ia menemukan pola: Raka '
              'berbelok hanya ketika cahaya dari jendela arena sangat terang. Keesokan harinya, ia '
              'datang lebih pagi dan menguji robot dengan tirai tertutup, lalu terbuka. Dugaan itu '
              'terbukti; sensor cahaya terganggu pantulan lantai yang mengilap. Nadia menambahkan '
              'penutup kecil pada sensor dan mengatur ulang ambang cahayanya.\n'
              'Saat tim berkumpul, Nadia memperlihatkan hasil uji itu dengan tenang, lengkap '
              'dengan catatan datanya. Bimo terdiam, lalu meminta maaf karena telah menuduh tanpa '
              'memeriksa. Mereka berlatih bersama setiap sore, bergantian menjaga agar tidak ada '
              'lagi yang bekerja sendirian. Pada hari lomba, Raka menyelesaikan lintasan tanpa '
              'keluar garis. Tim Nadia memang hanya meraih juara kedua, tetapi Bimo berkata sambil '
              "tersenyum, 'Kita kalah cepat, tetapi menang sebagai tim.'",
  'jenis_teks': 'Teks fiksi — cerpen remaja',
  'element': 'Inferensial',
  'topic': 'Sebab-akibat',
  'type': 'pg',
  'stem': 'Penyebab sebenarnya Raka berbelok ke kiri adalah ....',
  'options': ['sensor cahaya terganggu pantulan lantai mengilap saat cahaya jendela terang',
              'Bimo sengaja mengubah arah roda robot',
              'kode program Nadia yang sepenuhnya salah',
              'garis hitam di arena dicat ulang oleh panitia'],
  'answer': [0],
  'explanation': 'Pengujian Nadia membuktikan sensor terganggu pantulan cahaya, bukan semata kode '
                 'program seperti tuduhan Bimo.'},
 {'grade': 8,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Robot Kecil Bernama Raka\n'
              'Tim robotik sekolah Nadia hampir bubar. Robot mereka, Raka, selalu berbelok ke kiri '
              'setiap kali melewati garis hitam di lantai arena. Lomba tinggal dua pekan lagi, dan '
              "Bimo, ketua tim, mulai menyalahkan Nadia yang bertugas memprogram sensor. 'Kode "
              "kamu yang salah,' katanya ketus di depan anggota lain. Nadia menunduk, menahan "
              'malu, lalu pulang tanpa membela diri.\n'
              'Malam itu Nadia membuka kembali catatan pengujiannya. Ia menemukan pola: Raka '
              'berbelok hanya ketika cahaya dari jendela arena sangat terang. Keesokan harinya, ia '
              'datang lebih pagi dan menguji robot dengan tirai tertutup, lalu terbuka. Dugaan itu '
              'terbukti; sensor cahaya terganggu pantulan lantai yang mengilap. Nadia menambahkan '
              'penutup kecil pada sensor dan mengatur ulang ambang cahayanya.\n'
              'Saat tim berkumpul, Nadia memperlihatkan hasil uji itu dengan tenang, lengkap '
              'dengan catatan datanya. Bimo terdiam, lalu meminta maaf karena telah menuduh tanpa '
              'memeriksa. Mereka berlatih bersama setiap sore, bergantian menjaga agar tidak ada '
              'lagi yang bekerja sendirian. Pada hari lomba, Raka menyelesaikan lintasan tanpa '
              'keluar garis. Tim Nadia memang hanya meraih juara kedua, tetapi Bimo berkata sambil '
              "tersenyum, 'Kita kalah cepat, tetapi menang sebagai tim.'",
  'jenis_teks': 'Teks fiksi — cerpen remaja',
  'element': 'Tekstual',
  'topic': 'Urutan peristiwa',
  'type': 'pg',
  'stem': 'Peristiwa yang terjadi sebelum Nadia menguji robot dengan tirai tertutup dan terbuka '
          'adalah ....',
  'options': ['Nadia menemukan pola gangguan dari catatan pengujiannya pada malam hari',
              'Raka menyelesaikan lintasan tanpa keluar garis',
              'Tim Nadia meraih juara kedua',
              'Bimo meminta maaf kepada Nadia'],
  'answer': [0],
  'explanation': 'Nadia lebih dulu menemukan pola dari catatan pada malam hari, lalu mengujinya '
                 'keesokan paginya.'},
 {'grade': 8,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Robot Kecil Bernama Raka\n'
              'Tim robotik sekolah Nadia hampir bubar. Robot mereka, Raka, selalu berbelok ke kiri '
              'setiap kali melewati garis hitam di lantai arena. Lomba tinggal dua pekan lagi, dan '
              "Bimo, ketua tim, mulai menyalahkan Nadia yang bertugas memprogram sensor. 'Kode "
              "kamu yang salah,' katanya ketus di depan anggota lain. Nadia menunduk, menahan "
              'malu, lalu pulang tanpa membela diri.\n'
              'Malam itu Nadia membuka kembali catatan pengujiannya. Ia menemukan pola: Raka '
              'berbelok hanya ketika cahaya dari jendela arena sangat terang. Keesokan harinya, ia '
              'datang lebih pagi dan menguji robot dengan tirai tertutup, lalu terbuka. Dugaan itu '
              'terbukti; sensor cahaya terganggu pantulan lantai yang mengilap. Nadia menambahkan '
              'penutup kecil pada sensor dan mengatur ulang ambang cahayanya.\n'
              'Saat tim berkumpul, Nadia memperlihatkan hasil uji itu dengan tenang, lengkap '
              'dengan catatan datanya. Bimo terdiam, lalu meminta maaf karena telah menuduh tanpa '
              'memeriksa. Mereka berlatih bersama setiap sore, bergantian menjaga agar tidak ada '
              'lagi yang bekerja sendirian. Pada hari lomba, Raka menyelesaikan lintasan tanpa '
              'keluar garis. Tim Nadia memang hanya meraih juara kedua, tetapi Bimo berkata sambil '
              "tersenyum, 'Kita kalah cepat, tetapi menang sebagai tim.'",
  'jenis_teks': 'Teks fiksi — cerpen remaja',
  'element': 'Evaluasi-Apresiasi',
  'topic': 'Nilai cerita',
  'type': 'bs',
  'stem': 'Pilih semua pernyataan yang BENAR tentang nilai atau pelajaran dalam cerita tersebut.',
  'options': ['Meminta maaf dan memperbaiki cara bekerja memperkuat kekompakan',
              'Data dan pengujian membantu menemukan penyebab masalah yang sebenarnya',
              'Menuduh tanpa memeriksa dapat merusak kerja sama tim',
              'Juara pertama adalah satu-satunya ukuran keberhasilan tim'],
  'answer': [0, 1, 2],
  'explanation': 'Pernyataan bahwa juara pertama satu-satunya ukuran keberhasilan bertentangan '
                 'dengan akhir cerita: tim hanya juara kedua tetapi merasa menang sebagai tim.'},
 {'grade': 8,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Lebah, Penolong Kecil di Kebun Kita\n'
              'Seekor lebah madu dapat mengunjungi ratusan bunga dalam satu perjalanan. Saat '
              'hinggap, serbuk sari menempel di tubuhnya yang berbulu, lalu terbawa ke bunga '
              'berikutnya. Perpindahan serbuk sari inilah yang membantu banyak tanaman berbuah, '
              'termasuk cabai, tomat, semangka, dan kopi. Tanpa penyerbuk seperti lebah, hasil '
              'panen sejumlah tanaman dapat menurun tajam, dan harga pangan berpotensi naik.\n'
              'Namun, populasi lebah di banyak daerah menurun. Penggunaan pestisida yang '
              'berlebihan dapat membunuh lebah, sementara lahan bunga liar yang menjadi sumber '
              'makanannya berubah menjadi bangunan dan jalan. Perubahan iklim juga mengacaukan '
              'jadwal mekar bunga, sehingga lebah yang keluar mencari makan kadang tidak menemukan '
              'bunga yang sedang mekar.\n'
              'Petani dan warga kota dapat membantu dengan cara sederhana. Menanam bunga yang '
              'mekar bergantian sepanjang tahun menyediakan makanan bagi lebah. Mengurangi '
              'pestisida dan menyemprotkannya pada sore hari, ketika lebah sudah kembali ke '
              'sarang, mengurangi risiko lebah terpapar racun. Beberapa sekolah bahkan memelihara '
              'kotak lebah tanpa sengat yang aman diamati siswa. Menjaga lebah berarti menjaga '
              'piring makan kita sendiri, sebab sepertiga makanan manusia bergantung pada jasa '
              'penyerbuk.',
  'jenis_teks': 'Teks informasi — sains populer',
  'element': 'Tekstual',
  'topic': 'Informasi tersurat',
  'type': 'pg',
  'stem': 'Tanaman yang disebut teks terbantu penyerbukannya oleh lebah adalah ....',
  'options': ['kentang, wortel, dan bawang',
              'kelapa, sawit, dan karet',
              'padi, jagung, dan gandum',
              'cabai, tomat, semangka, dan kopi'],
  'answer': [3],
  'explanation': 'Teks secara eksplisit menyebut cabai, tomat, semangka, dan kopi.'},
 {'grade': 8,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Lebah, Penolong Kecil di Kebun Kita\n'
              'Seekor lebah madu dapat mengunjungi ratusan bunga dalam satu perjalanan. Saat '
              'hinggap, serbuk sari menempel di tubuhnya yang berbulu, lalu terbawa ke bunga '
              'berikutnya. Perpindahan serbuk sari inilah yang membantu banyak tanaman berbuah, '
              'termasuk cabai, tomat, semangka, dan kopi. Tanpa penyerbuk seperti lebah, hasil '
              'panen sejumlah tanaman dapat menurun tajam, dan harga pangan berpotensi naik.\n'
              'Namun, populasi lebah di banyak daerah menurun. Penggunaan pestisida yang '
              'berlebihan dapat membunuh lebah, sementara lahan bunga liar yang menjadi sumber '
              'makanannya berubah menjadi bangunan dan jalan. Perubahan iklim juga mengacaukan '
              'jadwal mekar bunga, sehingga lebah yang keluar mencari makan kadang tidak menemukan '
              'bunga yang sedang mekar.\n'
              'Petani dan warga kota dapat membantu dengan cara sederhana. Menanam bunga yang '
              'mekar bergantian sepanjang tahun menyediakan makanan bagi lebah. Mengurangi '
              'pestisida dan menyemprotkannya pada sore hari, ketika lebah sudah kembali ke '
              'sarang, mengurangi risiko lebah terpapar racun. Beberapa sekolah bahkan memelihara '
              'kotak lebah tanpa sengat yang aman diamati siswa. Menjaga lebah berarti menjaga '
              'piring makan kita sendiri, sebab sepertiga makanan manusia bergantung pada jasa '
              'penyerbuk.',
  'jenis_teks': 'Teks informasi — sains populer',
  'element': 'Inferensial',
  'topic': 'Sebab-akibat',
  'type': 'pg',
  'stem': 'Mengapa perubahan iklim dapat membuat lebah kesulitan mencari makan?',
  'options': ['Karena jadwal mekar bunga berubah sehingga lebah kadang tidak menemukan bunga yang '
              'mekar',
              'Karena bunga menghasilkan serbuk sari yang beracun',
              'Karena lebah berhenti terbang saat udara panas',
              'Karena petani berhenti menanam cabai dan tomat'],
  'answer': [0],
  'explanation': 'Teks menjelaskan perubahan iklim mengacaukan jadwal mekar bunga, sehingga lebah '
                 'tidak selalu menemukan bunga mekar.'},
 {'grade': 8,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Lebah, Penolong Kecil di Kebun Kita\n'
              'Seekor lebah madu dapat mengunjungi ratusan bunga dalam satu perjalanan. Saat '
              'hinggap, serbuk sari menempel di tubuhnya yang berbulu, lalu terbawa ke bunga '
              'berikutnya. Perpindahan serbuk sari inilah yang membantu banyak tanaman berbuah, '
              'termasuk cabai, tomat, semangka, dan kopi. Tanpa penyerbuk seperti lebah, hasil '
              'panen sejumlah tanaman dapat menurun tajam, dan harga pangan berpotensi naik.\n'
              'Namun, populasi lebah di banyak daerah menurun. Penggunaan pestisida yang '
              'berlebihan dapat membunuh lebah, sementara lahan bunga liar yang menjadi sumber '
              'makanannya berubah menjadi bangunan dan jalan. Perubahan iklim juga mengacaukan '
              'jadwal mekar bunga, sehingga lebah yang keluar mencari makan kadang tidak menemukan '
              'bunga yang sedang mekar.\n'
              'Petani dan warga kota dapat membantu dengan cara sederhana. Menanam bunga yang '
              'mekar bergantian sepanjang tahun menyediakan makanan bagi lebah. Mengurangi '
              'pestisida dan menyemprotkannya pada sore hari, ketika lebah sudah kembali ke '
              'sarang, mengurangi risiko lebah terpapar racun. Beberapa sekolah bahkan memelihara '
              'kotak lebah tanpa sengat yang aman diamati siswa. Menjaga lebah berarti menjaga '
              'piring makan kita sendiri, sebab sepertiga makanan manusia bergantung pada jasa '
              'penyerbuk.',
  'jenis_teks': 'Teks informasi — sains populer',
  'element': 'Inferensial',
  'topic': 'Kesimpulan tersirat',
  'type': 'pg',
  'stem': 'Jika populasi lebah terus menurun, akibat yang paling mungkin terjadi menurut teks '
          'adalah ....',
  'options': ['harga pangan berpotensi naik karena hasil panen menurun',
              'petani tidak lagi membutuhkan pestisida',
              'lebah tanpa sengat menggantikan seluruh lebah madu',
              'semua tanaman berhenti berbuah selamanya'],
  'answer': [0],
  'explanation': 'Teks menyatakan tanpa penyerbuk hasil panen sejumlah tanaman menurun tajam dan '
                 'harga pangan berpotensi naik; bukan semua tanaman berhenti berbuah.'},
 {'grade': 8,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Lebah, Penolong Kecil di Kebun Kita\n'
              'Seekor lebah madu dapat mengunjungi ratusan bunga dalam satu perjalanan. Saat '
              'hinggap, serbuk sari menempel di tubuhnya yang berbulu, lalu terbawa ke bunga '
              'berikutnya. Perpindahan serbuk sari inilah yang membantu banyak tanaman berbuah, '
              'termasuk cabai, tomat, semangka, dan kopi. Tanpa penyerbuk seperti lebah, hasil '
              'panen sejumlah tanaman dapat menurun tajam, dan harga pangan berpotensi naik.\n'
              'Namun, populasi lebah di banyak daerah menurun. Penggunaan pestisida yang '
              'berlebihan dapat membunuh lebah, sementara lahan bunga liar yang menjadi sumber '
              'makanannya berubah menjadi bangunan dan jalan. Perubahan iklim juga mengacaukan '
              'jadwal mekar bunga, sehingga lebah yang keluar mencari makan kadang tidak menemukan '
              'bunga yang sedang mekar.\n'
              'Petani dan warga kota dapat membantu dengan cara sederhana. Menanam bunga yang '
              'mekar bergantian sepanjang tahun menyediakan makanan bagi lebah. Mengurangi '
              'pestisida dan menyemprotkannya pada sore hari, ketika lebah sudah kembali ke '
              'sarang, mengurangi risiko lebah terpapar racun. Beberapa sekolah bahkan memelihara '
              'kotak lebah tanpa sengat yang aman diamati siswa. Menjaga lebah berarti menjaga '
              'piring makan kita sendiri, sebab sepertiga makanan manusia bergantung pada jasa '
              'penyerbuk.',
  'jenis_teks': 'Teks informasi — sains populer',
  'element': 'Inferensial',
  'topic': 'Upaya pelestarian',
  'type': 'multi',
  'stem': 'Upaya membantu lebah yang disarankan dalam teks adalah .... (Pilih semua yang benar)',
  'options': ['Memelihara kotak lebah tanpa sengat untuk diamati siswa',
              'Menanam bunga yang mekar bergantian sepanjang tahun',
              'Mengurangi penggunaan pestisida yang berlebihan',
              'Menyemprotkan pestisida pada siang hari saat lebah aktif'],
  'answer': [0, 1, 2],
  'explanation': 'Penyemprotan disarankan pada sore hari ketika lebah sudah kembali ke sarang, '
                 'bukan siang hari.'},
 {'grade': 8,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Lebah, Penolong Kecil di Kebun Kita\n'
              'Seekor lebah madu dapat mengunjungi ratusan bunga dalam satu perjalanan. Saat '
              'hinggap, serbuk sari menempel di tubuhnya yang berbulu, lalu terbawa ke bunga '
              'berikutnya. Perpindahan serbuk sari inilah yang membantu banyak tanaman berbuah, '
              'termasuk cabai, tomat, semangka, dan kopi. Tanpa penyerbuk seperti lebah, hasil '
              'panen sejumlah tanaman dapat menurun tajam, dan harga pangan berpotensi naik.\n'
              'Namun, populasi lebah di banyak daerah menurun. Penggunaan pestisida yang '
              'berlebihan dapat membunuh lebah, sementara lahan bunga liar yang menjadi sumber '
              'makanannya berubah menjadi bangunan dan jalan. Perubahan iklim juga mengacaukan '
              'jadwal mekar bunga, sehingga lebah yang keluar mencari makan kadang tidak menemukan '
              'bunga yang sedang mekar.\n'
              'Petani dan warga kota dapat membantu dengan cara sederhana. Menanam bunga yang '
              'mekar bergantian sepanjang tahun menyediakan makanan bagi lebah. Mengurangi '
              'pestisida dan menyemprotkannya pada sore hari, ketika lebah sudah kembali ke '
              'sarang, mengurangi risiko lebah terpapar racun. Beberapa sekolah bahkan memelihara '
              'kotak lebah tanpa sengat yang aman diamati siswa. Menjaga lebah berarti menjaga '
              'piring makan kita sendiri, sebab sepertiga makanan manusia bergantung pada jasa '
              'penyerbuk.',
  'jenis_teks': 'Teks informasi — sains populer',
  'element': 'Evaluasi-Apresiasi',
  'topic': 'Gagasan penutup',
  'type': 'pg',
  'stem': "Kalimat 'Menjaga lebah berarti menjaga piring makan kita sendiri' bertujuan ....",
  'options': ['menyarankan setiap keluarga memelihara lebah di dapur',
              'menegaskan kaitan langsung kelestarian lebah dengan ketersediaan pangan manusia',
              'melarang manusia memanen madu dari sarang lebah',
              'menyatakan lebah adalah makanan utama manusia'],
  'answer': [1],
  'explanation': 'Penulis menghubungkan jasa penyerbuk dengan sepertiga makanan manusia, sehingga '
                 'menjaga lebah sama dengan menjaga pangan.'},
 {'grade': 8,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Jejak Digital yang Tidak Mudah Hilang\n'
              'Setiap kali seseorang mengunggah foto, menulis komentar, atau membagikan lokasi, ia '
              'meninggalkan jejak digital. Jejak itu tersimpan di peladen perusahaan aplikasi dan '
              'dapat disalin oleh orang lain dalam hitungan detik. Menghapus unggahan dari akun '
              'sendiri tidak selalu menghapus salinan yang sudah tersebar. Karena itu, sesuatu '
              'yang dibagikan saat marah atau bercanda dapat muncul kembali bertahun-tahun '
              'kemudian, misalnya ketika seseorang melamar pekerjaan atau beasiswa.\n'
              'Jejak digital tidak selalu buruk. Portofolio karya, prestasi lomba, dan kegiatan '
              'sosial yang dibagikan dengan bijak dapat menunjukkan sisi positif pemiliknya. '
              'Masalah muncul ketika data pribadi seperti alamat rumah, nomor telepon, dan kata '
              'sandi dibagikan sembarangan. Data semacam itu dapat dipakai penipu untuk '
              'berpura-pura menjadi korban atau membobol akun lain yang memakai kata sandi sama.\n'
              'Para ahli keamanan menyarankan tiga kebiasaan sederhana. Pertama, pikirkan dulu '
              'sebelum mengunggah: apakah unggahan ini aman bila dilihat guru, orang tua, dan '
              'orang asing? Kedua, gunakan kata sandi berbeda untuk setiap akun dan aktifkan '
              'verifikasi dua langkah. Ketiga, periksa pengaturan privasi secara berkala. Di dunia '
              'digital, tombol hapus memang ada, tetapi ingatan internet jauh lebih panjang '
              'daripada ingatan manusia.',
  'jenis_teks': 'Teks informasi — teknologi dan kesehatan',
  'element': 'Inferensial',
  'topic': 'Kesimpulan tersirat',
  'type': 'pg',
  'stem': 'Mengapa menghapus unggahan dari akun sendiri belum tentu menyelesaikan masalah?',
  'options': ['Karena peladen perusahaan selalu menolak permintaan hapus',
              'Karena tombol hapus tidak tersedia di aplikasi',
              'Karena salinan unggahan dapat sudah tersebar dan disimpan orang lain',
              'Karena unggahan yang dihapus otomatis menjadi portofolio'],
  'answer': [2],
  'explanation': 'Teks menekankan unggahan dapat disalin dalam hitungan detik, sehingga menghapus '
                 'dari akun sendiri tidak menghapus salinan yang tersebar.'},
 {'grade': 8,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Jejak Digital yang Tidak Mudah Hilang\n'
              'Setiap kali seseorang mengunggah foto, menulis komentar, atau membagikan lokasi, ia '
              'meninggalkan jejak digital. Jejak itu tersimpan di peladen perusahaan aplikasi dan '
              'dapat disalin oleh orang lain dalam hitungan detik. Menghapus unggahan dari akun '
              'sendiri tidak selalu menghapus salinan yang sudah tersebar. Karena itu, sesuatu '
              'yang dibagikan saat marah atau bercanda dapat muncul kembali bertahun-tahun '
              'kemudian, misalnya ketika seseorang melamar pekerjaan atau beasiswa.\n'
              'Jejak digital tidak selalu buruk. Portofolio karya, prestasi lomba, dan kegiatan '
              'sosial yang dibagikan dengan bijak dapat menunjukkan sisi positif pemiliknya. '
              'Masalah muncul ketika data pribadi seperti alamat rumah, nomor telepon, dan kata '
              'sandi dibagikan sembarangan. Data semacam itu dapat dipakai penipu untuk '
              'berpura-pura menjadi korban atau membobol akun lain yang memakai kata sandi sama.\n'
              'Para ahli keamanan menyarankan tiga kebiasaan sederhana. Pertama, pikirkan dulu '
              'sebelum mengunggah: apakah unggahan ini aman bila dilihat guru, orang tua, dan '
              'orang asing? Kedua, gunakan kata sandi berbeda untuk setiap akun dan aktifkan '
              'verifikasi dua langkah. Ketiga, periksa pengaturan privasi secara berkala. Di dunia '
              'digital, tombol hapus memang ada, tetapi ingatan internet jauh lebih panjang '
              'daripada ingatan manusia.',
  'jenis_teks': 'Teks informasi — teknologi dan kesehatan',
  'element': 'Tekstual',
  'topic': 'Pernyataan sesuai teks',
  'type': 'bs',
  'stem': 'Pilih semua pernyataan yang SESUAI dengan isi teks.',
  'options': ['Pengaturan privasi perlu diperiksa secara berkala',
              'Kata sandi yang sama untuk semua akun disarankan para ahli',
              'Portofolio karya dan prestasi termasuk jejak digital yang positif',
              'Jejak digital dapat muncul kembali saat seseorang melamar pekerjaan atau beasiswa'],
  'answer': [0, 2, 3],
  'explanation': 'Pernyataan bahwa kata sandi yang sama disarankan bertentangan dengan teks: '
                 'gunakan kata sandi berbeda untuk setiap akun.'},
 {'grade': 8,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Jejak Digital yang Tidak Mudah Hilang\n'
              'Setiap kali seseorang mengunggah foto, menulis komentar, atau membagikan lokasi, ia '
              'meninggalkan jejak digital. Jejak itu tersimpan di peladen perusahaan aplikasi dan '
              'dapat disalin oleh orang lain dalam hitungan detik. Menghapus unggahan dari akun '
              'sendiri tidak selalu menghapus salinan yang sudah tersebar. Karena itu, sesuatu '
              'yang dibagikan saat marah atau bercanda dapat muncul kembali bertahun-tahun '
              'kemudian, misalnya ketika seseorang melamar pekerjaan atau beasiswa.\n'
              'Jejak digital tidak selalu buruk. Portofolio karya, prestasi lomba, dan kegiatan '
              'sosial yang dibagikan dengan bijak dapat menunjukkan sisi positif pemiliknya. '
              'Masalah muncul ketika data pribadi seperti alamat rumah, nomor telepon, dan kata '
              'sandi dibagikan sembarangan. Data semacam itu dapat dipakai penipu untuk '
              'berpura-pura menjadi korban atau membobol akun lain yang memakai kata sandi sama.\n'
              'Para ahli keamanan menyarankan tiga kebiasaan sederhana. Pertama, pikirkan dulu '
              'sebelum mengunggah: apakah unggahan ini aman bila dilihat guru, orang tua, dan '
              'orang asing? Kedua, gunakan kata sandi berbeda untuk setiap akun dan aktifkan '
              'verifikasi dua langkah. Ketiga, periksa pengaturan privasi secara berkala. Di dunia '
              'digital, tombol hapus memang ada, tetapi ingatan internet jauh lebih panjang '
              'daripada ingatan manusia.',
  'jenis_teks': 'Teks informasi — teknologi dan kesehatan',
  'element': 'Tekstual',
  'topic': 'Informasi tersurat',
  'type': 'pg',
  'stem': 'Data pribadi yang disebut teks berbahaya bila dibagikan sembarangan adalah ....',
  'options': ['judul buku favorit dan nama hewan peliharaan',
              'jadwal pelajaran dan nama sekolah saja',
              'foto pemandangan dan resep masakan',
              'alamat rumah, nomor telepon, dan kata sandi'],
  'answer': [3],
  'explanation': 'Teks secara eksplisit menyebut alamat rumah, nomor telepon, dan kata sandi '
                 'sebagai data yang dapat disalahgunakan penipu.'},
 {'grade': 8,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Jejak Digital yang Tidak Mudah Hilang\n'
              'Setiap kali seseorang mengunggah foto, menulis komentar, atau membagikan lokasi, ia '
              'meninggalkan jejak digital. Jejak itu tersimpan di peladen perusahaan aplikasi dan '
              'dapat disalin oleh orang lain dalam hitungan detik. Menghapus unggahan dari akun '
              'sendiri tidak selalu menghapus salinan yang sudah tersebar. Karena itu, sesuatu '
              'yang dibagikan saat marah atau bercanda dapat muncul kembali bertahun-tahun '
              'kemudian, misalnya ketika seseorang melamar pekerjaan atau beasiswa.\n'
              'Jejak digital tidak selalu buruk. Portofolio karya, prestasi lomba, dan kegiatan '
              'sosial yang dibagikan dengan bijak dapat menunjukkan sisi positif pemiliknya. '
              'Masalah muncul ketika data pribadi seperti alamat rumah, nomor telepon, dan kata '
              'sandi dibagikan sembarangan. Data semacam itu dapat dipakai penipu untuk '
              'berpura-pura menjadi korban atau membobol akun lain yang memakai kata sandi sama.\n'
              'Para ahli keamanan menyarankan tiga kebiasaan sederhana. Pertama, pikirkan dulu '
              'sebelum mengunggah: apakah unggahan ini aman bila dilihat guru, orang tua, dan '
              'orang asing? Kedua, gunakan kata sandi berbeda untuk setiap akun dan aktifkan '
              'verifikasi dua langkah. Ketiga, periksa pengaturan privasi secara berkala. Di dunia '
              'digital, tombol hapus memang ada, tetapi ingatan internet jauh lebih panjang '
              'daripada ingatan manusia.',
  'jenis_teks': 'Teks informasi — teknologi dan kesehatan',
  'element': 'Inferensial',
  'topic': 'Risiko jejak digital',
  'type': 'multi',
  'stem': 'Risiko yang dapat timbul dari jejak digital yang tidak bijak adalah .... (Pilih semua '
          'yang benar)',
  'options': ['Portofolio karya menunjukkan sisi positif pemiliknya',
              'Unggahan lama merugikan saat melamar pekerjaan atau beasiswa',
              'Akun lain dibobol karena memakai kata sandi yang sama',
              'Penipu berpura-pura menjadi korban dengan data pribadinya'],
  'answer': [1, 2, 3],
  'explanation': 'Portofolio karya yang menunjukkan sisi positif adalah manfaat jejak digital, '
                 'bukan risiko.'},
 {'grade': 8,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Jejak Digital yang Tidak Mudah Hilang\n'
              'Setiap kali seseorang mengunggah foto, menulis komentar, atau membagikan lokasi, ia '
              'meninggalkan jejak digital. Jejak itu tersimpan di peladen perusahaan aplikasi dan '
              'dapat disalin oleh orang lain dalam hitungan detik. Menghapus unggahan dari akun '
              'sendiri tidak selalu menghapus salinan yang sudah tersebar. Karena itu, sesuatu '
              'yang dibagikan saat marah atau bercanda dapat muncul kembali bertahun-tahun '
              'kemudian, misalnya ketika seseorang melamar pekerjaan atau beasiswa.\n'
              'Jejak digital tidak selalu buruk. Portofolio karya, prestasi lomba, dan kegiatan '
              'sosial yang dibagikan dengan bijak dapat menunjukkan sisi positif pemiliknya. '
              'Masalah muncul ketika data pribadi seperti alamat rumah, nomor telepon, dan kata '
              'sandi dibagikan sembarangan. Data semacam itu dapat dipakai penipu untuk '
              'berpura-pura menjadi korban atau membobol akun lain yang memakai kata sandi sama.\n'
              'Para ahli keamanan menyarankan tiga kebiasaan sederhana. Pertama, pikirkan dulu '
              'sebelum mengunggah: apakah unggahan ini aman bila dilihat guru, orang tua, dan '
              'orang asing? Kedua, gunakan kata sandi berbeda untuk setiap akun dan aktifkan '
              'verifikasi dua langkah. Ketiga, periksa pengaturan privasi secara berkala. Di dunia '
              'digital, tombol hapus memang ada, tetapi ingatan internet jauh lebih panjang '
              'daripada ingatan manusia.',
  'jenis_teks': 'Teks informasi — teknologi dan kesehatan',
  'element': 'Evaluasi-Apresiasi',
  'topic': 'Penilaian penulis',
  'type': 'pg',
  'stem': 'Kalimat penutup teks menunjukkan penilaian penulis bahwa pengguna internet sebaiknya '
          '....',
  'options': ['berhenti memakai internet sama sekali',
              'berhati-hati sebelum mengunggah karena jejak digital sulit benar-benar hilang',
              'hanya mengunggah foto tanpa keterangan',
              'menghapus semua akun media sosialnya'],
  'answer': [1],
  'explanation': 'Penulis menegaskan ingatan internet lebih panjang daripada ingatan manusia, '
                 'sehingga kehati-hatian sebelum mengunggah adalah sikap yang dianjurkan.'},
 {'grade': 8,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Penjaga Mata Air Bukit Laras\n'
              'Konon, di Bukit Laras terdapat mata air yang tidak pernah kering, bahkan pada musim '
              'kemarau terpanjang. Warga percaya mata air itu dijaga oleh seorang nenek berambut '
              'perak yang hanya menampakkan diri kepada orang yang datang dengan niat baik. '
              'Larangan turun-temurun pun dijaga: tidak boleh menebang pohon di sekitar mata air '
              'dan tidak boleh membuang sampah ke alirannya.\n'
              'Ketika perusahaan air minum kemasan datang menawarkan uang besar untuk menyedot '
              'mata air itu, warga terbelah. Sebagian tergiur janji lapangan kerja, sebagian lain '
              'takut sawah mereka kekeringan. Rani, siswi kelas delapan yang sering membantu '
              'ayahnya mengairi sawah, mengusulkan jalan tengah: perusahaan boleh mengambil air '
              'hanya pada musim hujan dengan jumlah terbatas, dan wajib menanam kembali pohon di '
              'bukit serta membiayai pipa bersih untuk desa.\n'
              'Perundingan berlangsung alot selama tiga malam. Akhirnya kesepakatan ditandatangani '
              'dengan syarat yang diusulkan Rani, ditambah pengawasan warga setiap bulan. Pada '
              'malam penandatanganan, Rani melihat nenek berambut perak berdiri di tepi mata air, '
              'tersenyum, lalu menghilang di antara kabut. Sejak itu warga berkata, penjaga mata '
              'air tidak menolak perubahan; ia hanya menolak keserakahan.',
  'jenis_teks': 'Teks fiksi — legenda modern',
  'element': 'Tekstual',
  'topic': 'Informasi tersurat',
  'type': 'pg',
  'stem': 'Larangan turun-temurun yang dijaga warga di sekitar mata air adalah ....',
  'options': ['tidak boleh menanam pohon di Bukit Laras',
              'tidak boleh mengambil air untuk sawah',
              'tidak boleh mendekati mata air pada malam hari',
              'tidak boleh menebang pohon dan membuang sampah ke aliran mata air'],
  'answer': [3],
  'explanation': 'Teks menyebut dua larangan: menebang pohon di sekitar mata air dan membuang '
                 'sampah ke alirannya.'},
 {'grade': 8,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Penjaga Mata Air Bukit Laras\n'
              'Konon, di Bukit Laras terdapat mata air yang tidak pernah kering, bahkan pada musim '
              'kemarau terpanjang. Warga percaya mata air itu dijaga oleh seorang nenek berambut '
              'perak yang hanya menampakkan diri kepada orang yang datang dengan niat baik. '
              'Larangan turun-temurun pun dijaga: tidak boleh menebang pohon di sekitar mata air '
              'dan tidak boleh membuang sampah ke alirannya.\n'
              'Ketika perusahaan air minum kemasan datang menawarkan uang besar untuk menyedot '
              'mata air itu, warga terbelah. Sebagian tergiur janji lapangan kerja, sebagian lain '
              'takut sawah mereka kekeringan. Rani, siswi kelas delapan yang sering membantu '
              'ayahnya mengairi sawah, mengusulkan jalan tengah: perusahaan boleh mengambil air '
              'hanya pada musim hujan dengan jumlah terbatas, dan wajib menanam kembali pohon di '
              'bukit serta membiayai pipa bersih untuk desa.\n'
              'Perundingan berlangsung alot selama tiga malam. Akhirnya kesepakatan ditandatangani '
              'dengan syarat yang diusulkan Rani, ditambah pengawasan warga setiap bulan. Pada '
              'malam penandatanganan, Rani melihat nenek berambut perak berdiri di tepi mata air, '
              'tersenyum, lalu menghilang di antara kabut. Sejak itu warga berkata, penjaga mata '
              'air tidak menolak perubahan; ia hanya menolak keserakahan.',
  'jenis_teks': 'Teks fiksi — legenda modern',
  'element': 'Inferensial',
  'topic': 'Motivasi tokoh',
  'type': 'pg',
  'stem': 'Mengapa warga terbelah ketika perusahaan air minum kemasan datang?',
  'options': ['Karena nenek penjaga mata air melarang perundingan',
              'Karena Rani menolak semua tawaran perusahaan',
              'Karena perusahaan melarang warga memakai mata air',
              'Karena sebagian tergiur janji lapangan kerja, sebagian takut sawah kekeringan'],
  'answer': [3],
  'explanation': 'Teks menjelaskan dua kubu: yang tergiur lapangan kerja dan yang takut sawah '
                 'kekeringan.'},
 {'grade': 8,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Penjaga Mata Air Bukit Laras\n'
              'Konon, di Bukit Laras terdapat mata air yang tidak pernah kering, bahkan pada musim '
              'kemarau terpanjang. Warga percaya mata air itu dijaga oleh seorang nenek berambut '
              'perak yang hanya menampakkan diri kepada orang yang datang dengan niat baik. '
              'Larangan turun-temurun pun dijaga: tidak boleh menebang pohon di sekitar mata air '
              'dan tidak boleh membuang sampah ke alirannya.\n'
              'Ketika perusahaan air minum kemasan datang menawarkan uang besar untuk menyedot '
              'mata air itu, warga terbelah. Sebagian tergiur janji lapangan kerja, sebagian lain '
              'takut sawah mereka kekeringan. Rani, siswi kelas delapan yang sering membantu '
              'ayahnya mengairi sawah, mengusulkan jalan tengah: perusahaan boleh mengambil air '
              'hanya pada musim hujan dengan jumlah terbatas, dan wajib menanam kembali pohon di '
              'bukit serta membiayai pipa bersih untuk desa.\n'
              'Perundingan berlangsung alot selama tiga malam. Akhirnya kesepakatan ditandatangani '
              'dengan syarat yang diusulkan Rani, ditambah pengawasan warga setiap bulan. Pada '
              'malam penandatanganan, Rani melihat nenek berambut perak berdiri di tepi mata air, '
              'tersenyum, lalu menghilang di antara kabut. Sejak itu warga berkata, penjaga mata '
              'air tidak menolak perubahan; ia hanya menolak keserakahan.',
  'jenis_teks': 'Teks fiksi — legenda modern',
  'element': 'Evaluasi-Apresiasi',
  'topic': 'Penilaian solusi',
  'type': 'pg',
  'stem': 'Usulan Rani dinilai bijaksana terutama karena ....',
  'options': ['ia menyeimbangkan manfaat ekonomi dengan perlindungan mata air dan kebutuhan desa',
              'ia menyerahkan mata air sepenuhnya kepada perusahaan',
              'ia meminta perusahaan membayar uang paling besar',
              'ia menolak seluruh tawaran perusahaan tanpa perundingan'],
  'answer': [0],
  'explanation': 'Jalan tengah Rani membatasi pengambilan air, mewajibkan penanaman pohon dan pipa '
                 'bersih, sehingga ekonomi dan kelestarian sama-sama dijaga.'},
 {'grade': 8,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Penjaga Mata Air Bukit Laras\n'
              'Konon, di Bukit Laras terdapat mata air yang tidak pernah kering, bahkan pada musim '
              'kemarau terpanjang. Warga percaya mata air itu dijaga oleh seorang nenek berambut '
              'perak yang hanya menampakkan diri kepada orang yang datang dengan niat baik. '
              'Larangan turun-temurun pun dijaga: tidak boleh menebang pohon di sekitar mata air '
              'dan tidak boleh membuang sampah ke alirannya.\n'
              'Ketika perusahaan air minum kemasan datang menawarkan uang besar untuk menyedot '
              'mata air itu, warga terbelah. Sebagian tergiur janji lapangan kerja, sebagian lain '
              'takut sawah mereka kekeringan. Rani, siswi kelas delapan yang sering membantu '
              'ayahnya mengairi sawah, mengusulkan jalan tengah: perusahaan boleh mengambil air '
              'hanya pada musim hujan dengan jumlah terbatas, dan wajib menanam kembali pohon di '
              'bukit serta membiayai pipa bersih untuk desa.\n'
              'Perundingan berlangsung alot selama tiga malam. Akhirnya kesepakatan ditandatangani '
              'dengan syarat yang diusulkan Rani, ditambah pengawasan warga setiap bulan. Pada '
              'malam penandatanganan, Rani melihat nenek berambut perak berdiri di tepi mata air, '
              'tersenyum, lalu menghilang di antara kabut. Sejak itu warga berkata, penjaga mata '
              'air tidak menolak perubahan; ia hanya menolak keserakahan.',
  'jenis_teks': 'Teks fiksi — legenda modern',
  'element': 'Inferensial',
  'topic': 'Pernyataan benar',
  'type': 'bs',
  'stem': 'Pilih semua pernyataan yang BENAR berdasarkan cerita.',
  'options': ['Rani melihat nenek berambut perak pada malam penandatanganan',
              'Mata air Bukit Laras kering pada musim kemarau terpanjang',
              'Perusahaan boleh mengambil air hanya pada musim hujan dengan jumlah terbatas',
              'Warga mengawasi pelaksanaan kesepakatan setiap bulan'],
  'answer': [0, 2, 3],
  'explanation': 'Pernyataan bahwa mata air kering pada kemarau terpanjang bertentangan dengan '
                 'awal cerita: mata air itu tidak pernah kering.'},
 {'grade': 8,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Penjaga Mata Air Bukit Laras\n'
              'Konon, di Bukit Laras terdapat mata air yang tidak pernah kering, bahkan pada musim '
              'kemarau terpanjang. Warga percaya mata air itu dijaga oleh seorang nenek berambut '
              'perak yang hanya menampakkan diri kepada orang yang datang dengan niat baik. '
              'Larangan turun-temurun pun dijaga: tidak boleh menebang pohon di sekitar mata air '
              'dan tidak boleh membuang sampah ke alirannya.\n'
              'Ketika perusahaan air minum kemasan datang menawarkan uang besar untuk menyedot '
              'mata air itu, warga terbelah. Sebagian tergiur janji lapangan kerja, sebagian lain '
              'takut sawah mereka kekeringan. Rani, siswi kelas delapan yang sering membantu '
              'ayahnya mengairi sawah, mengusulkan jalan tengah: perusahaan boleh mengambil air '
              'hanya pada musim hujan dengan jumlah terbatas, dan wajib menanam kembali pohon di '
              'bukit serta membiayai pipa bersih untuk desa.\n'
              'Perundingan berlangsung alot selama tiga malam. Akhirnya kesepakatan ditandatangani '
              'dengan syarat yang diusulkan Rani, ditambah pengawasan warga setiap bulan. Pada '
              'malam penandatanganan, Rani melihat nenek berambut perak berdiri di tepi mata air, '
              'tersenyum, lalu menghilang di antara kabut. Sejak itu warga berkata, penjaga mata '
              'air tidak menolak perubahan; ia hanya menolak keserakahan.',
  'jenis_teks': 'Teks fiksi — legenda modern',
  'element': 'Evaluasi-Apresiasi',
  'topic': 'Amanat legenda',
  'type': 'pg',
  'stem': 'Kalimat terakhir cerita menyampaikan pesan bahwa ....',
  'options': ['legenda harus dipercaya tanpa perlu berpikir kritis',
              'pemanfaatan alam dapat diterima asal tidak serakah dan tetap menjaga kelestariannya',
              'perusahaan tidak boleh beroperasi di desa mana pun',
              'perubahan selalu merusak alam'],
  'answer': [1],
  'explanation': 'Penjaga mata air digambarkan tidak menolak perubahan, hanya menolak keserakahan; '
                 'pesannya adalah pemanfaatan yang terbatas dan bertanggung jawab.'},
 {'grade': 8,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Sampah Kantin Sekolah Kami\n'
              'Selama satu pekan, tim adiwiyata mencatat sampah kantin SMP Tunas Bangsa setiap '
              'hari. Hasilnya diringkas dalam bagan berikut.\n'
              'Jenis sampah | Senin | Selasa | Rabu | Kamis | Jumat\n'
              'Plastik (kg) | 6 | 7 | 6 | 8 | 9\n'
              'Sisa makanan (kg) | 4 | 4 | 5 | 4 | 6\n'
              'Kertas (kg) | 2 | 3 | 2 | 3 | 3\n'
              'Catatan tim: Jumat adalah hari bazar kelas, sehingga kantin jauh lebih ramai '
              'daripada hari biasa. Sejak bulan lalu, kantin menyediakan tempat sampah terpilah, '
              'tetapi banyak siswa masih membuang sampah campuran ke tempat terdekat. Tim '
              'adiwiyata mengusulkan kantin mengurangi plastik sekali pakai dengan memberi '
              'potongan harga bagi siswa yang membawa wadah sendiri, serta mengolah sisa makanan '
              'menjadi kompos untuk kebun sekolah.',
  'jenis_teks': 'Teks dan bagan — lingkungan sekolah',
  'element': 'Tekstual',
  'topic': 'Membaca bagan',
  'type': 'pg',
  'stem': 'Berdasarkan bagan, jenis sampah terbanyak pada hari Jumat adalah ....',
  'options': ['kertas sebanyak 3 kg',
              'plastik sebanyak 6 kg',
              'plastik sebanyak 9 kg',
              'sisa makanan sebanyak 6 kg'],
  'answer': [2],
  'explanation': 'Pada kolom Jumat, plastik tercatat 9 kg, lebih banyak daripada sisa makanan 6 kg '
                 'dan kertas 3 kg.'},
 {'grade': 8,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Sampah Kantin Sekolah Kami\n'
              'Selama satu pekan, tim adiwiyata mencatat sampah kantin SMP Tunas Bangsa setiap '
              'hari. Hasilnya diringkas dalam bagan berikut.\n'
              'Jenis sampah | Senin | Selasa | Rabu | Kamis | Jumat\n'
              'Plastik (kg) | 6 | 7 | 6 | 8 | 9\n'
              'Sisa makanan (kg) | 4 | 4 | 5 | 4 | 6\n'
              'Kertas (kg) | 2 | 3 | 2 | 3 | 3\n'
              'Catatan tim: Jumat adalah hari bazar kelas, sehingga kantin jauh lebih ramai '
              'daripada hari biasa. Sejak bulan lalu, kantin menyediakan tempat sampah terpilah, '
              'tetapi banyak siswa masih membuang sampah campuran ke tempat terdekat. Tim '
              'adiwiyata mengusulkan kantin mengurangi plastik sekali pakai dengan memberi '
              'potongan harga bagi siswa yang membawa wadah sendiri, serta mengolah sisa makanan '
              'menjadi kompos untuk kebun sekolah.',
  'jenis_teks': 'Teks dan bagan — lingkungan sekolah',
  'element': 'Tekstual',
  'topic': 'Pernyataan sesuai bagan',
  'type': 'bs',
  'stem': 'Pilih semua pernyataan yang SESUAI dengan bagan dan catatan tim.',
  'options': ['Sampah kertas selalu lebih banyak daripada sisa makanan',
              'Sampah plastik pada hari Kamis lebih banyak daripada hari Senin',
              'Total sampah pada hari Jumat adalah yang terbanyak dalam sepekan',
              'Jumat lebih ramai karena ada bazar kelas'],
  'answer': [1, 2, 3],
  'explanation': 'Kertas selalu lebih sedikit daripada sisa makanan. Total Jumat 18 kg memang '
                 'terbanyak, dan plastik Kamis 8 kg melebihi Senin 6 kg.'},
 {'grade': 8,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Sampah Kantin Sekolah Kami\n'
              'Selama satu pekan, tim adiwiyata mencatat sampah kantin SMP Tunas Bangsa setiap '
              'hari. Hasilnya diringkas dalam bagan berikut.\n'
              'Jenis sampah | Senin | Selasa | Rabu | Kamis | Jumat\n'
              'Plastik (kg) | 6 | 7 | 6 | 8 | 9\n'
              'Sisa makanan (kg) | 4 | 4 | 5 | 4 | 6\n'
              'Kertas (kg) | 2 | 3 | 2 | 3 | 3\n'
              'Catatan tim: Jumat adalah hari bazar kelas, sehingga kantin jauh lebih ramai '
              'daripada hari biasa. Sejak bulan lalu, kantin menyediakan tempat sampah terpilah, '
              'tetapi banyak siswa masih membuang sampah campuran ke tempat terdekat. Tim '
              'adiwiyata mengusulkan kantin mengurangi plastik sekali pakai dengan memberi '
              'potongan harga bagi siswa yang membawa wadah sendiri, serta mengolah sisa makanan '
              'menjadi kompos untuk kebun sekolah.',
  'jenis_teks': 'Teks dan bagan — lingkungan sekolah',
  'element': 'Inferensial',
  'topic': 'Kesimpulan dari data',
  'type': 'pg',
  'stem': 'Kesimpulan yang paling tepat dari data bagan adalah ....',
  'options': ['sisa makanan tidak perlu diolah karena jumlahnya kecil',
              'siswa sudah memilah sampah dengan sempurna',
              'bazar kelas sebaiknya dilarang agar sampah hilang',
              'plastik merupakan sampah dominan dan jumlah sampah meningkat pada hari ramai'],
  'answer': [3],
  'explanation': 'Plastik selalu terbanyak setiap hari dan total sampah melonjak pada Jumat yang '
                 'ramai; kesimpulan lain tidak didukung data.'},
 {'grade': 8,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Sampah Kantin Sekolah Kami\n'
              'Selama satu pekan, tim adiwiyata mencatat sampah kantin SMP Tunas Bangsa setiap '
              'hari. Hasilnya diringkas dalam bagan berikut.\n'
              'Jenis sampah | Senin | Selasa | Rabu | Kamis | Jumat\n'
              'Plastik (kg) | 6 | 7 | 6 | 8 | 9\n'
              'Sisa makanan (kg) | 4 | 4 | 5 | 4 | 6\n'
              'Kertas (kg) | 2 | 3 | 2 | 3 | 3\n'
              'Catatan tim: Jumat adalah hari bazar kelas, sehingga kantin jauh lebih ramai '
              'daripada hari biasa. Sejak bulan lalu, kantin menyediakan tempat sampah terpilah, '
              'tetapi banyak siswa masih membuang sampah campuran ke tempat terdekat. Tim '
              'adiwiyata mengusulkan kantin mengurangi plastik sekali pakai dengan memberi '
              'potongan harga bagi siswa yang membawa wadah sendiri, serta mengolah sisa makanan '
              'menjadi kompos untuk kebun sekolah.',
  'jenis_teks': 'Teks dan bagan — lingkungan sekolah',
  'element': 'Evaluasi-Apresiasi',
  'topic': 'Penilaian usulan',
  'type': 'multi',
  'stem': 'Usulan tim adiwiyata dinilai tepat karena .... (Pilih semua yang benar)',
  'options': ['potongan harga mendorong siswa membawa wadah sendiri sehingga plastik berkurang',
              'usulan itu menyasar dua jenis sampah terbanyak dalam bagan',
              'tempat sampah terpilah tidak lagi diperlukan sama sekali',
              'sisa makanan yang diolah menjadi kompos bermanfaat bagi kebun sekolah'],
  'answer': [0, 1, 3],
  'explanation': 'Tempat sampah terpilah tetap diperlukan; masalahnya siswa belum memanfaatkannya. '
                 'Usulan menyasar plastik dan sisa makanan, dua sampah terbanyak.'},
 {'grade': 8,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Sampah Kantin Sekolah Kami\n'
              'Selama satu pekan, tim adiwiyata mencatat sampah kantin SMP Tunas Bangsa setiap '
              'hari. Hasilnya diringkas dalam bagan berikut.\n'
              'Jenis sampah | Senin | Selasa | Rabu | Kamis | Jumat\n'
              'Plastik (kg) | 6 | 7 | 6 | 8 | 9\n'
              'Sisa makanan (kg) | 4 | 4 | 5 | 4 | 6\n'
              'Kertas (kg) | 2 | 3 | 2 | 3 | 3\n'
              'Catatan tim: Jumat adalah hari bazar kelas, sehingga kantin jauh lebih ramai '
              'daripada hari biasa. Sejak bulan lalu, kantin menyediakan tempat sampah terpilah, '
              'tetapi banyak siswa masih membuang sampah campuran ke tempat terdekat. Tim '
              'adiwiyata mengusulkan kantin mengurangi plastik sekali pakai dengan memberi '
              'potongan harga bagi siswa yang membawa wadah sendiri, serta mengolah sisa makanan '
              'menjadi kompos untuk kebun sekolah.',
  'jenis_teks': 'Teks dan bagan — lingkungan sekolah',
  'element': 'Evaluasi-Apresiasi',
  'topic': 'Evaluasi kebiasaan',
  'type': 'pg',
  'stem': 'Fakta bahwa banyak siswa membuang sampah campuran ke tempat terdekat menunjukkan bahwa '
          '....',
  'options': ['tempat sampah terpilah menyebabkan sampah bertambah',
              'siswa tidak mengetahui letak kantin sekolah',
              'tim adiwiyata tidak perlu mencatat sampah lagi',
              'fasilitas pemilahan saja tidak cukup tanpa perubahan kebiasaan siswa'],
  'answer': [3],
  'explanation': 'Fasilitas sudah tersedia sejak bulan lalu tetapi belum dimanfaatkan; jadi '
                 'perubahan kebiasaan tetap diperlukan.'},
 {'grade': 9,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Dua Pandangan tentang Pohon di Kota\n'
              'Teks 1 — Kota yang Menanam Pohon\n'
              'Pemerintah Kota Arunika menargetkan penanaman dua puluh ribu pohon di sepanjang '
              'jalan dan taman kota dalam tiga tahun. Menurut dinas lingkungan, tajuk pohon yang '
              'rindang menurunkan suhu permukaan jalan hingga beberapa derajat pada siang hari, '
              'sehingga pejalan kaki dan pengendara sepeda merasa lebih nyaman. Akar pohon juga '
              'membantu air hujan meresap ke tanah dan mengurangi genangan yang selama ini muncul '
              'setiap musim hujan. Selain itu, daun pohon menyaring debu dan menyerap sebagian gas '
              'buang kendaraan yang melintas setiap hari.\n'
              'Program ini tidak hanya menanam, tetapi juga merawat. Setiap pohon muda diberi '
              'penopang dan disiram secara berkala oleh petugas, sedangkan warga sekitar diajak '
              'melaporkan pohon yang sakit melalui aplikasi kota. Dinas lingkungan mengakui biaya '
              'perawatan tidak kecil, tetapi berpendapat biaya itu sebanding dengan penghematan '
              'energi pendingin ruangan dan berkurangnya kerusakan jalan akibat genangan. Evaluasi '
              'tahunan juga dilakukan untuk mengganti pohon yang mati dan menyesuaikan jenis '
              'tanaman dengan lebar trotoar di setiap ruas jalan. Pemerintah juga memasang papan '
              'informasi kecil di beberapa taman yang menjelaskan jenis pohon dan manfaatnya bagi '
              'pengunjung. Sekolah-sekolah diundang mengikuti kegiatan menanam agar siswa memahami '
              'bahwa lingkungan kota adalah tanggung jawab bersama, bukan hanya urusan petugas. '
              'Bagi pemerintah kota, pohon adalah infrastruktur hidup yang bekerja diam-diam: '
              'menyejukkan udara, menahan air, dan membuat kota lebih layak huni bagi semua '
              'warganya.\n'
              'Teks 2 — Pedagang di Bawah Pohon Tua\n'
              'Bagi Pak Darma, pedagang kaki lima di Jalan Kenanga, pohon trembesi tua di depan '
              'lapaknya adalah berkah sekaligus masalah. Di bawah naungannya, pembeli betah '
              'berhenti dan dagangannya tidak cepat layu oleh panas. Namun, akar pohon itu telah '
              'mengangkat trotoar hingga retak dan miring, membuat gerobaknya sulit diparkir dan '
              'pejalan kaki tersandung. Setiap musim hujan, daun dan ranting yang gugur menyumbat '
              'saluran air, sehingga lapaknya kebanjiran setinggi mata kaki.\n'
              'Pak Darma tidak ingin pohon itu ditebang. Ia hanya meminta pemerintah memangkas '
              'ranting yang rapuh, memperbaiki trotoar dengan memberi ruang bagi akar, dan '
              'membersihkan saluran air secara rutin. Menurutnya, warga kecil seperti dirinya '
              'sering hanya menerima akibat dari program penghijauan tanpa diajak bicara sejak '
              'awal. Padahal, pedagang dan pejalan kaki adalah pihak yang setiap hari melihat '
              'perubahan kecil di jalan itu dan paling tahu titik mana yang mulai membahayakan. '
              'Masukan mereka, katanya, dapat mencegah masalah menjadi besar dan mahal untuk '
              'diperbaiki. Pohon memang menyejukkan kota, katanya, tetapi kesejukan itu tidak adil '
              'bila yang menanggung repotnya hanya pedagang dan pejalan kaki di sekitarnya. Ia '
              'pernah mengusulkan musyawarah di balai warga agar pedagang, pejalan kaki, dan '
              'petugas dinas dapat membicarakan jalan keluar bersama. Usulan itu belum ditanggapi, '
              'tetapi Pak Darma tetap menyapu daun kering di depan lapaknya setiap pagi agar '
              'pembeli tidak terpeleset. Ia berharap pemerintah mendengar sebelum menanam, bukan '
              'sesudah masalah muncul.',
  'jenis_teks': 'Teks jamak — dua teks informasi lingkungan dibandingkan',
  'element': 'Tekstual',
  'topic': 'Informasi tersurat teks jamak',
  'type': 'pg',
  'stem': 'Menurut Teks 1, manfaat pohon kota yang disebutkan adalah berikut ini, kecuali ....',
  'options': ['membantu air hujan meresap dan mengurangi genangan',
              'menyaring debu dan menyerap sebagian gas buang kendaraan',
              'menghilangkan seluruh biaya perawatan jalan kota',
              'menurunkan suhu permukaan jalan pada siang hari'],
  'answer': [2],
  'explanation': 'Teks 1 menyebut tiga manfaat pertama. Biaya perawatan pohon justru diakui tidak '
                 'kecil, bukan hilang sama sekali.'},
 {'grade': 9,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Dua Pandangan tentang Pohon di Kota\n'
              'Teks 1 — Kota yang Menanam Pohon\n'
              'Pemerintah Kota Arunika menargetkan penanaman dua puluh ribu pohon di sepanjang '
              'jalan dan taman kota dalam tiga tahun. Menurut dinas lingkungan, tajuk pohon yang '
              'rindang menurunkan suhu permukaan jalan hingga beberapa derajat pada siang hari, '
              'sehingga pejalan kaki dan pengendara sepeda merasa lebih nyaman. Akar pohon juga '
              'membantu air hujan meresap ke tanah dan mengurangi genangan yang selama ini muncul '
              'setiap musim hujan. Selain itu, daun pohon menyaring debu dan menyerap sebagian gas '
              'buang kendaraan yang melintas setiap hari.\n'
              'Program ini tidak hanya menanam, tetapi juga merawat. Setiap pohon muda diberi '
              'penopang dan disiram secara berkala oleh petugas, sedangkan warga sekitar diajak '
              'melaporkan pohon yang sakit melalui aplikasi kota. Dinas lingkungan mengakui biaya '
              'perawatan tidak kecil, tetapi berpendapat biaya itu sebanding dengan penghematan '
              'energi pendingin ruangan dan berkurangnya kerusakan jalan akibat genangan. Evaluasi '
              'tahunan juga dilakukan untuk mengganti pohon yang mati dan menyesuaikan jenis '
              'tanaman dengan lebar trotoar di setiap ruas jalan. Pemerintah juga memasang papan '
              'informasi kecil di beberapa taman yang menjelaskan jenis pohon dan manfaatnya bagi '
              'pengunjung. Sekolah-sekolah diundang mengikuti kegiatan menanam agar siswa memahami '
              'bahwa lingkungan kota adalah tanggung jawab bersama, bukan hanya urusan petugas. '
              'Bagi pemerintah kota, pohon adalah infrastruktur hidup yang bekerja diam-diam: '
              'menyejukkan udara, menahan air, dan membuat kota lebih layak huni bagi semua '
              'warganya.\n'
              'Teks 2 — Pedagang di Bawah Pohon Tua\n'
              'Bagi Pak Darma, pedagang kaki lima di Jalan Kenanga, pohon trembesi tua di depan '
              'lapaknya adalah berkah sekaligus masalah. Di bawah naungannya, pembeli betah '
              'berhenti dan dagangannya tidak cepat layu oleh panas. Namun, akar pohon itu telah '
              'mengangkat trotoar hingga retak dan miring, membuat gerobaknya sulit diparkir dan '
              'pejalan kaki tersandung. Setiap musim hujan, daun dan ranting yang gugur menyumbat '
              'saluran air, sehingga lapaknya kebanjiran setinggi mata kaki.\n'
              'Pak Darma tidak ingin pohon itu ditebang. Ia hanya meminta pemerintah memangkas '
              'ranting yang rapuh, memperbaiki trotoar dengan memberi ruang bagi akar, dan '
              'membersihkan saluran air secara rutin. Menurutnya, warga kecil seperti dirinya '
              'sering hanya menerima akibat dari program penghijauan tanpa diajak bicara sejak '
              'awal. Padahal, pedagang dan pejalan kaki adalah pihak yang setiap hari melihat '
              'perubahan kecil di jalan itu dan paling tahu titik mana yang mulai membahayakan. '
              'Masukan mereka, katanya, dapat mencegah masalah menjadi besar dan mahal untuk '
              'diperbaiki. Pohon memang menyejukkan kota, katanya, tetapi kesejukan itu tidak adil '
              'bila yang menanggung repotnya hanya pedagang dan pejalan kaki di sekitarnya. Ia '
              'pernah mengusulkan musyawarah di balai warga agar pedagang, pejalan kaki, dan '
              'petugas dinas dapat membicarakan jalan keluar bersama. Usulan itu belum ditanggapi, '
              'tetapi Pak Darma tetap menyapu daun kering di depan lapaknya setiap pagi agar '
              'pembeli tidak terpeleset. Ia berharap pemerintah mendengar sebelum menanam, bukan '
              'sesudah masalah muncul.',
  'jenis_teks': 'Teks jamak — dua teks informasi lingkungan dibandingkan',
  'element': 'Inferensial',
  'topic': 'Perbandingan dua teks',
  'type': 'pg',
  'stem': 'Perbedaan sudut pandang utama antara Teks 1 dan Teks 2 adalah ....',
  'options': ['Teks 1 ditulis pedagang, Teks 2 ditulis dinas lingkungan',
              'Teks 1 menekankan manfaat pohon bagi kota secara umum, Teks 2 menekankan dampak '
              'nyata pohon bagi warga di sekitarnya',
              'Teks 1 menolak penghijauan, Teks 2 mendukungnya',
              'Teks 1 membahas pohon di hutan, Teks 2 membahas pohon di kebun'],
  'answer': [1],
  'explanation': 'Teks 1 berbicara dari sudut pemerintah kota tentang manfaat umum, sedangkan Teks '
                 '2 dari pengalaman pedagang yang merasakan berkah sekaligus masalahnya.'},
 {'grade': 9,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Dua Pandangan tentang Pohon di Kota\n'
              'Teks 1 — Kota yang Menanam Pohon\n'
              'Pemerintah Kota Arunika menargetkan penanaman dua puluh ribu pohon di sepanjang '
              'jalan dan taman kota dalam tiga tahun. Menurut dinas lingkungan, tajuk pohon yang '
              'rindang menurunkan suhu permukaan jalan hingga beberapa derajat pada siang hari, '
              'sehingga pejalan kaki dan pengendara sepeda merasa lebih nyaman. Akar pohon juga '
              'membantu air hujan meresap ke tanah dan mengurangi genangan yang selama ini muncul '
              'setiap musim hujan. Selain itu, daun pohon menyaring debu dan menyerap sebagian gas '
              'buang kendaraan yang melintas setiap hari.\n'
              'Program ini tidak hanya menanam, tetapi juga merawat. Setiap pohon muda diberi '
              'penopang dan disiram secara berkala oleh petugas, sedangkan warga sekitar diajak '
              'melaporkan pohon yang sakit melalui aplikasi kota. Dinas lingkungan mengakui biaya '
              'perawatan tidak kecil, tetapi berpendapat biaya itu sebanding dengan penghematan '
              'energi pendingin ruangan dan berkurangnya kerusakan jalan akibat genangan. Evaluasi '
              'tahunan juga dilakukan untuk mengganti pohon yang mati dan menyesuaikan jenis '
              'tanaman dengan lebar trotoar di setiap ruas jalan. Pemerintah juga memasang papan '
              'informasi kecil di beberapa taman yang menjelaskan jenis pohon dan manfaatnya bagi '
              'pengunjung. Sekolah-sekolah diundang mengikuti kegiatan menanam agar siswa memahami '
              'bahwa lingkungan kota adalah tanggung jawab bersama, bukan hanya urusan petugas. '
              'Bagi pemerintah kota, pohon adalah infrastruktur hidup yang bekerja diam-diam: '
              'menyejukkan udara, menahan air, dan membuat kota lebih layak huni bagi semua '
              'warganya.\n'
              'Teks 2 — Pedagang di Bawah Pohon Tua\n'
              'Bagi Pak Darma, pedagang kaki lima di Jalan Kenanga, pohon trembesi tua di depan '
              'lapaknya adalah berkah sekaligus masalah. Di bawah naungannya, pembeli betah '
              'berhenti dan dagangannya tidak cepat layu oleh panas. Namun, akar pohon itu telah '
              'mengangkat trotoar hingga retak dan miring, membuat gerobaknya sulit diparkir dan '
              'pejalan kaki tersandung. Setiap musim hujan, daun dan ranting yang gugur menyumbat '
              'saluran air, sehingga lapaknya kebanjiran setinggi mata kaki.\n'
              'Pak Darma tidak ingin pohon itu ditebang. Ia hanya meminta pemerintah memangkas '
              'ranting yang rapuh, memperbaiki trotoar dengan memberi ruang bagi akar, dan '
              'membersihkan saluran air secara rutin. Menurutnya, warga kecil seperti dirinya '
              'sering hanya menerima akibat dari program penghijauan tanpa diajak bicara sejak '
              'awal. Padahal, pedagang dan pejalan kaki adalah pihak yang setiap hari melihat '
              'perubahan kecil di jalan itu dan paling tahu titik mana yang mulai membahayakan. '
              'Masukan mereka, katanya, dapat mencegah masalah menjadi besar dan mahal untuk '
              'diperbaiki. Pohon memang menyejukkan kota, katanya, tetapi kesejukan itu tidak adil '
              'bila yang menanggung repotnya hanya pedagang dan pejalan kaki di sekitarnya. Ia '
              'pernah mengusulkan musyawarah di balai warga agar pedagang, pejalan kaki, dan '
              'petugas dinas dapat membicarakan jalan keluar bersama. Usulan itu belum ditanggapi, '
              'tetapi Pak Darma tetap menyapu daun kering di depan lapaknya setiap pagi agar '
              'pembeli tidak terpeleset. Ia berharap pemerintah mendengar sebelum menanam, bukan '
              'sesudah masalah muncul.',
  'jenis_teks': 'Teks jamak — dua teks informasi lingkungan dibandingkan',
  'element': 'Tekstual',
  'topic': 'Pernyataan sesuai teks jamak',
  'type': 'bs',
  'stem': 'Pilih semua pernyataan yang SESUAI dengan kedua teks tersebut.',
  'options': ['Warga diajak melaporkan pohon yang sakit melalui aplikasi kota',
              'Pak Darma meminta pohon trembesi di depan lapaknya ditebang',
              'Akar pohon tua mengangkat trotoar hingga retak dan miring',
              'Dinas lingkungan mengakui biaya perawatan pohon tidak kecil'],
  'answer': [0, 2, 3],
  'explanation': 'Pernyataan pertama keliru: Pak Darma secara tegas tidak ingin pohon ditebang; ia '
                 'meminta pemangkasan, perbaikan trotoar, dan pembersihan saluran.'},
 {'grade': 9,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Dua Pandangan tentang Pohon di Kota\n'
              'Teks 1 — Kota yang Menanam Pohon\n'
              'Pemerintah Kota Arunika menargetkan penanaman dua puluh ribu pohon di sepanjang '
              'jalan dan taman kota dalam tiga tahun. Menurut dinas lingkungan, tajuk pohon yang '
              'rindang menurunkan suhu permukaan jalan hingga beberapa derajat pada siang hari, '
              'sehingga pejalan kaki dan pengendara sepeda merasa lebih nyaman. Akar pohon juga '
              'membantu air hujan meresap ke tanah dan mengurangi genangan yang selama ini muncul '
              'setiap musim hujan. Selain itu, daun pohon menyaring debu dan menyerap sebagian gas '
              'buang kendaraan yang melintas setiap hari.\n'
              'Program ini tidak hanya menanam, tetapi juga merawat. Setiap pohon muda diberi '
              'penopang dan disiram secara berkala oleh petugas, sedangkan warga sekitar diajak '
              'melaporkan pohon yang sakit melalui aplikasi kota. Dinas lingkungan mengakui biaya '
              'perawatan tidak kecil, tetapi berpendapat biaya itu sebanding dengan penghematan '
              'energi pendingin ruangan dan berkurangnya kerusakan jalan akibat genangan. Evaluasi '
              'tahunan juga dilakukan untuk mengganti pohon yang mati dan menyesuaikan jenis '
              'tanaman dengan lebar trotoar di setiap ruas jalan. Pemerintah juga memasang papan '
              'informasi kecil di beberapa taman yang menjelaskan jenis pohon dan manfaatnya bagi '
              'pengunjung. Sekolah-sekolah diundang mengikuti kegiatan menanam agar siswa memahami '
              'bahwa lingkungan kota adalah tanggung jawab bersama, bukan hanya urusan petugas. '
              'Bagi pemerintah kota, pohon adalah infrastruktur hidup yang bekerja diam-diam: '
              'menyejukkan udara, menahan air, dan membuat kota lebih layak huni bagi semua '
              'warganya.\n'
              'Teks 2 — Pedagang di Bawah Pohon Tua\n'
              'Bagi Pak Darma, pedagang kaki lima di Jalan Kenanga, pohon trembesi tua di depan '
              'lapaknya adalah berkah sekaligus masalah. Di bawah naungannya, pembeli betah '
              'berhenti dan dagangannya tidak cepat layu oleh panas. Namun, akar pohon itu telah '
              'mengangkat trotoar hingga retak dan miring, membuat gerobaknya sulit diparkir dan '
              'pejalan kaki tersandung. Setiap musim hujan, daun dan ranting yang gugur menyumbat '
              'saluran air, sehingga lapaknya kebanjiran setinggi mata kaki.\n'
              'Pak Darma tidak ingin pohon itu ditebang. Ia hanya meminta pemerintah memangkas '
              'ranting yang rapuh, memperbaiki trotoar dengan memberi ruang bagi akar, dan '
              'membersihkan saluran air secara rutin. Menurutnya, warga kecil seperti dirinya '
              'sering hanya menerima akibat dari program penghijauan tanpa diajak bicara sejak '
              'awal. Padahal, pedagang dan pejalan kaki adalah pihak yang setiap hari melihat '
              'perubahan kecil di jalan itu dan paling tahu titik mana yang mulai membahayakan. '
              'Masukan mereka, katanya, dapat mencegah masalah menjadi besar dan mahal untuk '
              'diperbaiki. Pohon memang menyejukkan kota, katanya, tetapi kesejukan itu tidak adil '
              'bila yang menanggung repotnya hanya pedagang dan pejalan kaki di sekitarnya. Ia '
              'pernah mengusulkan musyawarah di balai warga agar pedagang, pejalan kaki, dan '
              'petugas dinas dapat membicarakan jalan keluar bersama. Usulan itu belum ditanggapi, '
              'tetapi Pak Darma tetap menyapu daun kering di depan lapaknya setiap pagi agar '
              'pembeli tidak terpeleset. Ia berharap pemerintah mendengar sebelum menanam, bukan '
              'sesudah masalah muncul.',
  'jenis_teks': 'Teks jamak — dua teks informasi lingkungan dibandingkan',
  'element': 'Inferensial',
  'topic': 'Persamaan dan simpulan',
  'type': 'multi',
  'stem': 'Hal-hal yang sama-sama diakui kedua teks adalah .... (Pilih semua yang benar)',
  'options': ['Pohon memberi kesejukan yang bermanfaat bagi warga kota',
              'Pohon kota sebaiknya ditebang agar trotoar tidak rusak',
              'Program pohon berdampak langsung pada kehidupan sehari-hari warga',
              'Penghijauan memerlukan perawatan dan pengelolaan yang berkelanjutan'],
  'answer': [0, 2, 3],
  'explanation': 'Kedua teks mengakui kesejukan pohon, kebutuhan perawatan, dan dampaknya bagi '
                 'warga. Penebangan tidak diusulkan pihak mana pun.'},
 {'grade': 9,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Dua Pandangan tentang Pohon di Kota\n'
              'Teks 1 — Kota yang Menanam Pohon\n'
              'Pemerintah Kota Arunika menargetkan penanaman dua puluh ribu pohon di sepanjang '
              'jalan dan taman kota dalam tiga tahun. Menurut dinas lingkungan, tajuk pohon yang '
              'rindang menurunkan suhu permukaan jalan hingga beberapa derajat pada siang hari, '
              'sehingga pejalan kaki dan pengendara sepeda merasa lebih nyaman. Akar pohon juga '
              'membantu air hujan meresap ke tanah dan mengurangi genangan yang selama ini muncul '
              'setiap musim hujan. Selain itu, daun pohon menyaring debu dan menyerap sebagian gas '
              'buang kendaraan yang melintas setiap hari.\n'
              'Program ini tidak hanya menanam, tetapi juga merawat. Setiap pohon muda diberi '
              'penopang dan disiram secara berkala oleh petugas, sedangkan warga sekitar diajak '
              'melaporkan pohon yang sakit melalui aplikasi kota. Dinas lingkungan mengakui biaya '
              'perawatan tidak kecil, tetapi berpendapat biaya itu sebanding dengan penghematan '
              'energi pendingin ruangan dan berkurangnya kerusakan jalan akibat genangan. Evaluasi '
              'tahunan juga dilakukan untuk mengganti pohon yang mati dan menyesuaikan jenis '
              'tanaman dengan lebar trotoar di setiap ruas jalan. Pemerintah juga memasang papan '
              'informasi kecil di beberapa taman yang menjelaskan jenis pohon dan manfaatnya bagi '
              'pengunjung. Sekolah-sekolah diundang mengikuti kegiatan menanam agar siswa memahami '
              'bahwa lingkungan kota adalah tanggung jawab bersama, bukan hanya urusan petugas. '
              'Bagi pemerintah kota, pohon adalah infrastruktur hidup yang bekerja diam-diam: '
              'menyejukkan udara, menahan air, dan membuat kota lebih layak huni bagi semua '
              'warganya.\n'
              'Teks 2 — Pedagang di Bawah Pohon Tua\n'
              'Bagi Pak Darma, pedagang kaki lima di Jalan Kenanga, pohon trembesi tua di depan '
              'lapaknya adalah berkah sekaligus masalah. Di bawah naungannya, pembeli betah '
              'berhenti dan dagangannya tidak cepat layu oleh panas. Namun, akar pohon itu telah '
              'mengangkat trotoar hingga retak dan miring, membuat gerobaknya sulit diparkir dan '
              'pejalan kaki tersandung. Setiap musim hujan, daun dan ranting yang gugur menyumbat '
              'saluran air, sehingga lapaknya kebanjiran setinggi mata kaki.\n'
              'Pak Darma tidak ingin pohon itu ditebang. Ia hanya meminta pemerintah memangkas '
              'ranting yang rapuh, memperbaiki trotoar dengan memberi ruang bagi akar, dan '
              'membersihkan saluran air secara rutin. Menurutnya, warga kecil seperti dirinya '
              'sering hanya menerima akibat dari program penghijauan tanpa diajak bicara sejak '
              'awal. Padahal, pedagang dan pejalan kaki adalah pihak yang setiap hari melihat '
              'perubahan kecil di jalan itu dan paling tahu titik mana yang mulai membahayakan. '
              'Masukan mereka, katanya, dapat mencegah masalah menjadi besar dan mahal untuk '
              'diperbaiki. Pohon memang menyejukkan kota, katanya, tetapi kesejukan itu tidak adil '
              'bila yang menanggung repotnya hanya pedagang dan pejalan kaki di sekitarnya. Ia '
              'pernah mengusulkan musyawarah di balai warga agar pedagang, pejalan kaki, dan '
              'petugas dinas dapat membicarakan jalan keluar bersama. Usulan itu belum ditanggapi, '
              'tetapi Pak Darma tetap menyapu daun kering di depan lapaknya setiap pagi agar '
              'pembeli tidak terpeleset. Ia berharap pemerintah mendengar sebelum menanam, bukan '
              'sesudah masalah muncul.',
  'jenis_teks': 'Teks jamak — dua teks informasi lingkungan dibandingkan',
  'element': 'Evaluasi-Apresiasi',
  'topic': 'Evaluasi kebijakan',
  'type': 'pg',
  'stem': 'Berdasarkan kedua teks, kebijakan penghijauan yang paling adil adalah ....',
  'options': ['menyerahkan seluruh perawatan pohon kepada pedagang kaki lima',
              'menanam pohon sebanyak-banyaknya tanpa memikirkan perawatan',
              'melibatkan warga sekitar sejak perencanaan dan menyediakan perawatan serta '
              'perbaikan fasilitas pendukung',
              'melarang pedagang berjualan di bawah pohon kota'],
  'answer': [2],
  'explanation': 'Teks 1 menunjukkan pentingnya perawatan, Teks 2 menunjukkan pentingnya mendengar '
                 'warga sejak awal; kebijakan adil menggabungkan keduanya.'},
 {'grade': 9,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Surat yang Tidak Pernah Terkirim\n'
              'Sejak ayahnya bekerja di kapal dan hanya pulang beberapa bulan sekali, Laras '
              'terbiasa menulis surat yang tidak pernah ia kirim. Surat-surat itu disimpan dalam '
              'kotak sepatu di bawah tempat tidur, berisi cerita tentang nilai ujian, pertengkaran '
              'kecil dengan Ibu, dan rasa rindu yang malu ia ucapkan lewat telepon. Menulis '
              'membuat dadanya lega, seolah Ayah duduk di sampingnya dan mendengarkan sampai '
              'selesai. Kadang ia membaca ulang surat-surat lama itu dan tersenyum melihat betapa '
              'banyak hal kecil yang ternyata berhasil ia lewati tanpa Ayah di rumah.\n'
              'Suatu sore, Ibu menemukan kotak itu ketika membersihkan kamar. Laras yang baru '
              'pulang sekolah membeku di pintu, takut dimarahi karena menyembunyikan sesuatu. '
              "Namun Ibu hanya duduk di tepi tempat tidur dan berkata pelan, 'Ibu juga rindu "
              "Ayahmu, Ras. Bedanya, Ibu tidak pandai menulis.' Malam itu, untuk pertama kalinya, "
              'mereka membaca satu surat bersama dan menangis sambil tertawa mengingat tulisan '
              'Laras yang masih kekanak-kanakan.\n'
              'Ketika Ayah pulang dua bulan kemudian, Laras menyerahkan kotak itu dengan tangan '
              'gemetar. Ayah membaca surat terakhir yang ditulis Laras semalam: tentang '
              'keberaniannya tampil dalam lomba pidato dan keinginannya agar Ayah hadir, meski '
              'hanya lewat rekaman suara. Ayah memeluknya lama sekali. Sejak saat itu, setiap '
              'berlayar, Ayah selalu mengirim rekaman suara berisi cerita dari geladak kapal, dan '
              'Laras membalasnya dengan surat yang kini benar-benar terkirim.',
  'jenis_teks': 'Teks fiksi — cerpen remaja',
  'element': 'Tekstual',
  'topic': 'Detail peristiwa',
  'type': 'pg',
  'stem': 'Mengapa Laras menulis surat yang tidak pernah ia kirim?',
  'options': ['Karena menulis membuatnya lega dan ia malu mengucapkan rasa rindu lewat telepon',
              'Karena Ibu menyembunyikan alamat kapal ayahnya',
              'Karena surat-surat itu berisi rahasia dari teman sekolahnya',
              'Karena ayahnya melarangnya menulis surat'],
  'answer': [0],
  'explanation': 'Teks menyatakan menulis membuat dada Laras lega; rasa rindu malu ia ucapkan '
                 'lewat telepon.'},
 {'grade': 9,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Surat yang Tidak Pernah Terkirim\n'
              'Sejak ayahnya bekerja di kapal dan hanya pulang beberapa bulan sekali, Laras '
              'terbiasa menulis surat yang tidak pernah ia kirim. Surat-surat itu disimpan dalam '
              'kotak sepatu di bawah tempat tidur, berisi cerita tentang nilai ujian, pertengkaran '
              'kecil dengan Ibu, dan rasa rindu yang malu ia ucapkan lewat telepon. Menulis '
              'membuat dadanya lega, seolah Ayah duduk di sampingnya dan mendengarkan sampai '
              'selesai. Kadang ia membaca ulang surat-surat lama itu dan tersenyum melihat betapa '
              'banyak hal kecil yang ternyata berhasil ia lewati tanpa Ayah di rumah.\n'
              'Suatu sore, Ibu menemukan kotak itu ketika membersihkan kamar. Laras yang baru '
              'pulang sekolah membeku di pintu, takut dimarahi karena menyembunyikan sesuatu. '
              "Namun Ibu hanya duduk di tepi tempat tidur dan berkata pelan, 'Ibu juga rindu "
              "Ayahmu, Ras. Bedanya, Ibu tidak pandai menulis.' Malam itu, untuk pertama kalinya, "
              'mereka membaca satu surat bersama dan menangis sambil tertawa mengingat tulisan '
              'Laras yang masih kekanak-kanakan.\n'
              'Ketika Ayah pulang dua bulan kemudian, Laras menyerahkan kotak itu dengan tangan '
              'gemetar. Ayah membaca surat terakhir yang ditulis Laras semalam: tentang '
              'keberaniannya tampil dalam lomba pidato dan keinginannya agar Ayah hadir, meski '
              'hanya lewat rekaman suara. Ayah memeluknya lama sekali. Sejak saat itu, setiap '
              'berlayar, Ayah selalu mengirim rekaman suara berisi cerita dari geladak kapal, dan '
              'Laras membalasnya dengan surat yang kini benar-benar terkirim.',
  'jenis_teks': 'Teks fiksi — cerpen remaja',
  'element': 'Inferensial',
  'topic': 'Watak dan perubahan tokoh',
  'type': 'multi',
  'stem': 'Perubahan yang dialami Laras sepanjang cerita adalah .... (Pilih semua yang benar)',
  'options': ['Dari membenci ayahnya menjadi memaafkannya',
              'Dari menulis surat yang disimpan menjadi mengirim surat yang benar-benar terkirim',
              'Dari takut dimarahi menjadi percaya bahwa perasaannya dapat diterima keluarga',
              'Dari menyimpan rindu sendiri menjadi berani membagikannya kepada Ibu dan Ayah'],
  'answer': [1, 2, 3],
  'explanation': 'Laras tidak pernah membenci ayahnya; ia merindukannya. Tiga perubahan lain '
                 'ditunjukkan alur cerita.'},
 {'grade': 9,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Surat yang Tidak Pernah Terkirim\n'
              'Sejak ayahnya bekerja di kapal dan hanya pulang beberapa bulan sekali, Laras '
              'terbiasa menulis surat yang tidak pernah ia kirim. Surat-surat itu disimpan dalam '
              'kotak sepatu di bawah tempat tidur, berisi cerita tentang nilai ujian, pertengkaran '
              'kecil dengan Ibu, dan rasa rindu yang malu ia ucapkan lewat telepon. Menulis '
              'membuat dadanya lega, seolah Ayah duduk di sampingnya dan mendengarkan sampai '
              'selesai. Kadang ia membaca ulang surat-surat lama itu dan tersenyum melihat betapa '
              'banyak hal kecil yang ternyata berhasil ia lewati tanpa Ayah di rumah.\n'
              'Suatu sore, Ibu menemukan kotak itu ketika membersihkan kamar. Laras yang baru '
              'pulang sekolah membeku di pintu, takut dimarahi karena menyembunyikan sesuatu. '
              "Namun Ibu hanya duduk di tepi tempat tidur dan berkata pelan, 'Ibu juga rindu "
              "Ayahmu, Ras. Bedanya, Ibu tidak pandai menulis.' Malam itu, untuk pertama kalinya, "
              'mereka membaca satu surat bersama dan menangis sambil tertawa mengingat tulisan '
              'Laras yang masih kekanak-kanakan.\n'
              'Ketika Ayah pulang dua bulan kemudian, Laras menyerahkan kotak itu dengan tangan '
              'gemetar. Ayah membaca surat terakhir yang ditulis Laras semalam: tentang '
              'keberaniannya tampil dalam lomba pidato dan keinginannya agar Ayah hadir, meski '
              'hanya lewat rekaman suara. Ayah memeluknya lama sekali. Sejak saat itu, setiap '
              'berlayar, Ayah selalu mengirim rekaman suara berisi cerita dari geladak kapal, dan '
              'Laras membalasnya dengan surat yang kini benar-benar terkirim.',
  'jenis_teks': 'Teks fiksi — cerpen remaja',
  'element': 'Inferensial',
  'topic': 'Makna peristiwa',
  'type': 'pg',
  'stem': 'Reaksi Ibu ketika menemukan kotak surat menunjukkan bahwa Ibu ....',
  'options': ['ingin membaca semua surat tanpa izin Laras',
              'marah karena Laras menyembunyikan sesuatu',
              'memahami kerinduan Laras karena ia sendiri merasakannya',
              'tidak peduli pada hubungan Laras dan Ayah'],
  'answer': [2],
  'explanation': 'Ibu berkata ia juga rindu Ayah, hanya tidak pandai menulis; reaksi itu '
                 'menunjukkan empati, bukan kemarahan.'},
 {'grade': 9,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Surat yang Tidak Pernah Terkirim\n'
              'Sejak ayahnya bekerja di kapal dan hanya pulang beberapa bulan sekali, Laras '
              'terbiasa menulis surat yang tidak pernah ia kirim. Surat-surat itu disimpan dalam '
              'kotak sepatu di bawah tempat tidur, berisi cerita tentang nilai ujian, pertengkaran '
              'kecil dengan Ibu, dan rasa rindu yang malu ia ucapkan lewat telepon. Menulis '
              'membuat dadanya lega, seolah Ayah duduk di sampingnya dan mendengarkan sampai '
              'selesai. Kadang ia membaca ulang surat-surat lama itu dan tersenyum melihat betapa '
              'banyak hal kecil yang ternyata berhasil ia lewati tanpa Ayah di rumah.\n'
              'Suatu sore, Ibu menemukan kotak itu ketika membersihkan kamar. Laras yang baru '
              'pulang sekolah membeku di pintu, takut dimarahi karena menyembunyikan sesuatu. '
              "Namun Ibu hanya duduk di tepi tempat tidur dan berkata pelan, 'Ibu juga rindu "
              "Ayahmu, Ras. Bedanya, Ibu tidak pandai menulis.' Malam itu, untuk pertama kalinya, "
              'mereka membaca satu surat bersama dan menangis sambil tertawa mengingat tulisan '
              'Laras yang masih kekanak-kanakan.\n'
              'Ketika Ayah pulang dua bulan kemudian, Laras menyerahkan kotak itu dengan tangan '
              'gemetar. Ayah membaca surat terakhir yang ditulis Laras semalam: tentang '
              'keberaniannya tampil dalam lomba pidato dan keinginannya agar Ayah hadir, meski '
              'hanya lewat rekaman suara. Ayah memeluknya lama sekali. Sejak saat itu, setiap '
              'berlayar, Ayah selalu mengirim rekaman suara berisi cerita dari geladak kapal, dan '
              'Laras membalasnya dengan surat yang kini benar-benar terkirim.',
  'jenis_teks': 'Teks fiksi — cerpen remaja',
  'element': 'Tekstual',
  'topic': 'Urutan peristiwa',
  'type': 'pg',
  'stem': 'Peristiwa yang terjadi paling awal dalam cerita adalah ....',
  'options': ['Ibu menemukan kotak surat di bawah tempat tidur',
              'Laras terbiasa menulis surat sejak ayahnya bekerja di kapal',
              'Ayah mengirim rekaman suara dari geladak kapal',
              'Ayah pulang dan membaca surat terakhir Laras'],
  'answer': [1],
  'explanation': 'Kebiasaan menulis surat dimulai sejak Ayah bekerja di kapal, sebelum Ibu '
                 'menemukan kotak dan sebelum Ayah pulang.'},
 {'grade': 9,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Surat yang Tidak Pernah Terkirim\n'
              'Sejak ayahnya bekerja di kapal dan hanya pulang beberapa bulan sekali, Laras '
              'terbiasa menulis surat yang tidak pernah ia kirim. Surat-surat itu disimpan dalam '
              'kotak sepatu di bawah tempat tidur, berisi cerita tentang nilai ujian, pertengkaran '
              'kecil dengan Ibu, dan rasa rindu yang malu ia ucapkan lewat telepon. Menulis '
              'membuat dadanya lega, seolah Ayah duduk di sampingnya dan mendengarkan sampai '
              'selesai. Kadang ia membaca ulang surat-surat lama itu dan tersenyum melihat betapa '
              'banyak hal kecil yang ternyata berhasil ia lewati tanpa Ayah di rumah.\n'
              'Suatu sore, Ibu menemukan kotak itu ketika membersihkan kamar. Laras yang baru '
              'pulang sekolah membeku di pintu, takut dimarahi karena menyembunyikan sesuatu. '
              "Namun Ibu hanya duduk di tepi tempat tidur dan berkata pelan, 'Ibu juga rindu "
              "Ayahmu, Ras. Bedanya, Ibu tidak pandai menulis.' Malam itu, untuk pertama kalinya, "
              'mereka membaca satu surat bersama dan menangis sambil tertawa mengingat tulisan '
              'Laras yang masih kekanak-kanakan.\n'
              'Ketika Ayah pulang dua bulan kemudian, Laras menyerahkan kotak itu dengan tangan '
              'gemetar. Ayah membaca surat terakhir yang ditulis Laras semalam: tentang '
              'keberaniannya tampil dalam lomba pidato dan keinginannya agar Ayah hadir, meski '
              'hanya lewat rekaman suara. Ayah memeluknya lama sekali. Sejak saat itu, setiap '
              'berlayar, Ayah selalu mengirim rekaman suara berisi cerita dari geladak kapal, dan '
              'Laras membalasnya dengan surat yang kini benar-benar terkirim.',
  'jenis_teks': 'Teks fiksi — cerpen remaja',
  'element': 'Evaluasi-Apresiasi',
  'topic': 'Nilai cerita',
  'type': 'bs',
  'stem': 'Pilih semua pernyataan yang BENAR tentang nilai atau pelajaran dalam cerita tersebut.',
  'options': ['Rindu sebaiknya selalu disembunyikan agar tidak membebani orang lain',
              'Orang tua selalu memahami perasaan anak tanpa perlu diceritakan',
              'Mengungkapkan perasaan kepada keluarga dapat mempererat hubungan',
              'Komunikasi dapat dijembatani dengan cara kreatif, seperti surat dan rekaman suara'],
  'answer': [2, 3],
  'explanation': 'Cerita menunjukkan keterbukaan dan cara kreatif berkomunikasi mempererat '
                 'keluarga. Menyembunyikan rindu dan anggapan orang tua selalu paham tanpa '
                 'diceritakan justru diluruskan cerita.'},
 {'grade': 9,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Kecerdasan Buatan di Ruang Kelas\n'
              'Aplikasi kecerdasan buatan atau AI kini dapat membantu siswa berlatih soal, '
              'menerjemahkan teks, dan menjelaskan konsep yang sulit dengan bahasa yang lebih '
              'sederhana. Bagi siswa di daerah yang kekurangan guru, bantuan semacam itu terasa '
              'sangat berarti. AI dapat memberi umpan balik seketika pada tengah malam, ketika '
              'guru sedang beristirahat, dan menyesuaikan tingkat kesulitan soal dengan kemampuan '
              'masing-masing siswa.\n'
              'Namun, kemudahan itu menyimpan risiko. AI kadang memberikan jawaban yang terdengar '
              'meyakinkan padahal keliru, karena ia menyusun kata berdasarkan pola, bukan '
              'pemahaman seperti manusia. Siswa yang menyalin jawaban AI tanpa memeriksa dapat '
              'mengumpulkan tugas yang salah sekaligus kehilangan kesempatan melatih kemampuan '
              'berpikirnya sendiri. Guru pun kesulitan menilai apakah sebuah esai benar-benar '
              'hasil pemikiran siswa atau hasil salinan mesin.\n'
              'Karena itu, banyak sekolah mulai menyusun aturan penggunaan AI. Siswa boleh memakai '
              'AI untuk mencari ide, memeriksa ejaan, atau meminta penjelasan tambahan, tetapi '
              'wajib menulis ulang dengan bahasa sendiri dan menyebutkan bantuan AI yang '
              'digunakan. Tugas dirancang lebih menekankan proses, seperti presentasi lisan dan '
              'diskusi, yang sulit digantikan mesin. Sebagian guru bahkan mengajarkan cara '
              'memeriksa jawaban AI dengan membandingkannya pada buku teks dan sumber tepercaya '
              'lain, agar siswa terbiasa bersikap kritis. Teknologi ini, kata para pendidik, '
              'sebaiknya menjadi tangga untuk naik lebih tinggi, bukan kursi roda yang membuat '
              'kaki berhenti melangkah.',
  'jenis_teks': 'Teks informasi — teknologi dan pendidikan',
  'element': 'Tekstual',
  'topic': 'Informasi tersurat',
  'type': 'pg',
  'stem': 'Manfaat AI bagi siswa yang disebutkan dalam teks adalah berikut ini, kecuali ....',
  'options': ['membantu berlatih soal dan menerjemahkan teks',
              'menggantikan seluruh peran guru di kelas',
              'memberi umpan balik seketika di luar jam sekolah',
              'menyesuaikan tingkat kesulitan soal dengan kemampuan siswa'],
  'answer': [1],
  'explanation': 'Teks menyebut tiga manfaat pertama; menggantikan seluruh peran guru tidak pernah '
                 'dinyatakan, justru guru tetap menilai proses belajar.'},
 {'grade': 9,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Kecerdasan Buatan di Ruang Kelas\n'
              'Aplikasi kecerdasan buatan atau AI kini dapat membantu siswa berlatih soal, '
              'menerjemahkan teks, dan menjelaskan konsep yang sulit dengan bahasa yang lebih '
              'sederhana. Bagi siswa di daerah yang kekurangan guru, bantuan semacam itu terasa '
              'sangat berarti. AI dapat memberi umpan balik seketika pada tengah malam, ketika '
              'guru sedang beristirahat, dan menyesuaikan tingkat kesulitan soal dengan kemampuan '
              'masing-masing siswa.\n'
              'Namun, kemudahan itu menyimpan risiko. AI kadang memberikan jawaban yang terdengar '
              'meyakinkan padahal keliru, karena ia menyusun kata berdasarkan pola, bukan '
              'pemahaman seperti manusia. Siswa yang menyalin jawaban AI tanpa memeriksa dapat '
              'mengumpulkan tugas yang salah sekaligus kehilangan kesempatan melatih kemampuan '
              'berpikirnya sendiri. Guru pun kesulitan menilai apakah sebuah esai benar-benar '
              'hasil pemikiran siswa atau hasil salinan mesin.\n'
              'Karena itu, banyak sekolah mulai menyusun aturan penggunaan AI. Siswa boleh memakai '
              'AI untuk mencari ide, memeriksa ejaan, atau meminta penjelasan tambahan, tetapi '
              'wajib menulis ulang dengan bahasa sendiri dan menyebutkan bantuan AI yang '
              'digunakan. Tugas dirancang lebih menekankan proses, seperti presentasi lisan dan '
              'diskusi, yang sulit digantikan mesin. Sebagian guru bahkan mengajarkan cara '
              'memeriksa jawaban AI dengan membandingkannya pada buku teks dan sumber tepercaya '
              'lain, agar siswa terbiasa bersikap kritis. Teknologi ini, kata para pendidik, '
              'sebaiknya menjadi tangga untuk naik lebih tinggi, bukan kursi roda yang membuat '
              'kaki berhenti melangkah.',
  'jenis_teks': 'Teks informasi — teknologi dan pendidikan',
  'element': 'Inferensial',
  'topic': 'Sebab-akibat',
  'type': 'pg',
  'stem': 'Mengapa jawaban AI dapat terdengar meyakinkan padahal keliru?',
  'options': ['Karena AI hanya bekerja pada tengah malam',
              'Karena guru memasukkan jawaban yang salah ke aplikasi',
              'Karena AI sengaja berbohong kepada siswa',
              'Karena AI menyusun kata berdasarkan pola, bukan pemahaman seperti manusia'],
  'answer': [3],
  'explanation': 'Teks menjelaskan AI menyusun kata berdasarkan pola, sehingga jawabannya lancar '
                 'tetapi bisa keliru.'},
 {'grade': 9,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Kecerdasan Buatan di Ruang Kelas\n'
              'Aplikasi kecerdasan buatan atau AI kini dapat membantu siswa berlatih soal, '
              'menerjemahkan teks, dan menjelaskan konsep yang sulit dengan bahasa yang lebih '
              'sederhana. Bagi siswa di daerah yang kekurangan guru, bantuan semacam itu terasa '
              'sangat berarti. AI dapat memberi umpan balik seketika pada tengah malam, ketika '
              'guru sedang beristirahat, dan menyesuaikan tingkat kesulitan soal dengan kemampuan '
              'masing-masing siswa.\n'
              'Namun, kemudahan itu menyimpan risiko. AI kadang memberikan jawaban yang terdengar '
              'meyakinkan padahal keliru, karena ia menyusun kata berdasarkan pola, bukan '
              'pemahaman seperti manusia. Siswa yang menyalin jawaban AI tanpa memeriksa dapat '
              'mengumpulkan tugas yang salah sekaligus kehilangan kesempatan melatih kemampuan '
              'berpikirnya sendiri. Guru pun kesulitan menilai apakah sebuah esai benar-benar '
              'hasil pemikiran siswa atau hasil salinan mesin.\n'
              'Karena itu, banyak sekolah mulai menyusun aturan penggunaan AI. Siswa boleh memakai '
              'AI untuk mencari ide, memeriksa ejaan, atau meminta penjelasan tambahan, tetapi '
              'wajib menulis ulang dengan bahasa sendiri dan menyebutkan bantuan AI yang '
              'digunakan. Tugas dirancang lebih menekankan proses, seperti presentasi lisan dan '
              'diskusi, yang sulit digantikan mesin. Sebagian guru bahkan mengajarkan cara '
              'memeriksa jawaban AI dengan membandingkannya pada buku teks dan sumber tepercaya '
              'lain, agar siswa terbiasa bersikap kritis. Teknologi ini, kata para pendidik, '
              'sebaiknya menjadi tangga untuk naik lebih tinggi, bukan kursi roda yang membuat '
              'kaki berhenti melangkah.',
  'jenis_teks': 'Teks informasi — teknologi dan pendidikan',
  'element': 'Inferensial',
  'topic': 'Kesimpulan tersirat',
  'type': 'pg',
  'stem': 'Aturan sekolah yang mewajibkan siswa menulis ulang dan menyebutkan bantuan AI bertujuan '
          'agar ....',
  'options': ['siswa berhenti menggunakan teknologi sama sekali',
              'guru tidak perlu lagi memeriksa tugas siswa',
              'AI menghasilkan jawaban yang selalu benar',
              'siswa tetap berpikir sendiri dan jujur tentang proses pengerjaan tugasnya'],
  'answer': [3],
  'explanation': 'Kewajiban menulis ulang dan menyebutkan bantuan AI menjaga kejujuran serta '
                 'melatih pemikiran siswa sendiri.'},
 {'grade': 9,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Kecerdasan Buatan di Ruang Kelas\n'
              'Aplikasi kecerdasan buatan atau AI kini dapat membantu siswa berlatih soal, '
              'menerjemahkan teks, dan menjelaskan konsep yang sulit dengan bahasa yang lebih '
              'sederhana. Bagi siswa di daerah yang kekurangan guru, bantuan semacam itu terasa '
              'sangat berarti. AI dapat memberi umpan balik seketika pada tengah malam, ketika '
              'guru sedang beristirahat, dan menyesuaikan tingkat kesulitan soal dengan kemampuan '
              'masing-masing siswa.\n'
              'Namun, kemudahan itu menyimpan risiko. AI kadang memberikan jawaban yang terdengar '
              'meyakinkan padahal keliru, karena ia menyusun kata berdasarkan pola, bukan '
              'pemahaman seperti manusia. Siswa yang menyalin jawaban AI tanpa memeriksa dapat '
              'mengumpulkan tugas yang salah sekaligus kehilangan kesempatan melatih kemampuan '
              'berpikirnya sendiri. Guru pun kesulitan menilai apakah sebuah esai benar-benar '
              'hasil pemikiran siswa atau hasil salinan mesin.\n'
              'Karena itu, banyak sekolah mulai menyusun aturan penggunaan AI. Siswa boleh memakai '
              'AI untuk mencari ide, memeriksa ejaan, atau meminta penjelasan tambahan, tetapi '
              'wajib menulis ulang dengan bahasa sendiri dan menyebutkan bantuan AI yang '
              'digunakan. Tugas dirancang lebih menekankan proses, seperti presentasi lisan dan '
              'diskusi, yang sulit digantikan mesin. Sebagian guru bahkan mengajarkan cara '
              'memeriksa jawaban AI dengan membandingkannya pada buku teks dan sumber tepercaya '
              'lain, agar siswa terbiasa bersikap kritis. Teknologi ini, kata para pendidik, '
              'sebaiknya menjadi tangga untuk naik lebih tinggi, bukan kursi roda yang membuat '
              'kaki berhenti melangkah.',
  'jenis_teks': 'Teks informasi — teknologi dan pendidikan',
  'element': 'Inferensial',
  'topic': 'Risiko dan solusi',
  'type': 'multi',
  'stem': 'Risiko penggunaan AI dalam belajar menurut teks adalah .... (Pilih semua yang benar)',
  'options': ['Siswa mengumpulkan tugas yang salah karena menyalin jawaban keliru',
              'Guru kesulitan menilai keaslian pemikiran siswa dalam esai',
              'Kemampuan berpikir siswa tidak terlatih karena selalu menyalin',
              'Siswa di daerah kekurangan guru memperoleh bantuan belajar'],
  'answer': [0, 1, 2],
  'explanation': 'Bantuan belajar bagi siswa di daerah kekurangan guru adalah manfaat AI, bukan '
                 'risiko.'},
 {'grade': 9,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Kecerdasan Buatan di Ruang Kelas\n'
              'Aplikasi kecerdasan buatan atau AI kini dapat membantu siswa berlatih soal, '
              'menerjemahkan teks, dan menjelaskan konsep yang sulit dengan bahasa yang lebih '
              'sederhana. Bagi siswa di daerah yang kekurangan guru, bantuan semacam itu terasa '
              'sangat berarti. AI dapat memberi umpan balik seketika pada tengah malam, ketika '
              'guru sedang beristirahat, dan menyesuaikan tingkat kesulitan soal dengan kemampuan '
              'masing-masing siswa.\n'
              'Namun, kemudahan itu menyimpan risiko. AI kadang memberikan jawaban yang terdengar '
              'meyakinkan padahal keliru, karena ia menyusun kata berdasarkan pola, bukan '
              'pemahaman seperti manusia. Siswa yang menyalin jawaban AI tanpa memeriksa dapat '
              'mengumpulkan tugas yang salah sekaligus kehilangan kesempatan melatih kemampuan '
              'berpikirnya sendiri. Guru pun kesulitan menilai apakah sebuah esai benar-benar '
              'hasil pemikiran siswa atau hasil salinan mesin.\n'
              'Karena itu, banyak sekolah mulai menyusun aturan penggunaan AI. Siswa boleh memakai '
              'AI untuk mencari ide, memeriksa ejaan, atau meminta penjelasan tambahan, tetapi '
              'wajib menulis ulang dengan bahasa sendiri dan menyebutkan bantuan AI yang '
              'digunakan. Tugas dirancang lebih menekankan proses, seperti presentasi lisan dan '
              'diskusi, yang sulit digantikan mesin. Sebagian guru bahkan mengajarkan cara '
              'memeriksa jawaban AI dengan membandingkannya pada buku teks dan sumber tepercaya '
              'lain, agar siswa terbiasa bersikap kritis. Teknologi ini, kata para pendidik, '
              'sebaiknya menjadi tangga untuk naik lebih tinggi, bukan kursi roda yang membuat '
              'kaki berhenti melangkah.',
  'jenis_teks': 'Teks informasi — teknologi dan pendidikan',
  'element': 'Evaluasi-Apresiasi',
  'topic': 'Maksud kiasan',
  'type': 'pg',
  'stem': "Kiasan 'tangga untuk naik lebih tinggi, bukan kursi roda yang membuat kaki berhenti "
          "melangkah' maksudnya adalah ....",
  'options': ['AI hanya boleh dipakai siswa yang cedera kakinya',
              'sekolah harus menyediakan tangga dan kursi roda di setiap kelas',
              'siswa dilarang memakai AI untuk semua tugas',
              'AI sebaiknya dipakai untuk membantu siswa berkembang, bukan membuat siswa berhenti '
              'berusaha sendiri'],
  'answer': [3],
  'explanation': 'Kiasan itu menegaskan AI sebagai alat bantu kemajuan, bukan pengganti usaha '
                 'berpikir siswa.'},
 {'grade': 9,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Menyelamatkan Naskah Kuno dengan Kamera\n'
              'Di perpustakaan daerah dan rumah-rumah tua, tersimpan ribuan naskah kuno yang '
              'ditulis tangan di atas daun lontar, kulit kayu, dan kertas Eropa. Naskah-naskah itu '
              'memuat cerita rakyat, catatan pengobatan tradisional, silsilah keluarga, hingga '
              'perhitungan musim tanam. Sayangnya, banyak naskah rapuh dimakan rayap, lembap, dan '
              'jamur. Setiap lembar yang hancur berarti hilang pula sepotong ingatan masyarakat '
              'tentang masa lalunya.\n'
              'Sejak beberapa tahun terakhir, tim peneliti dan pustakawan melakukan digitalisasi: '
              'setiap halaman difoto dengan kamera beresolusi tinggi, lalu hasil fotonya disimpan '
              'dalam arsip digital yang dapat diakses peneliti dari berbagai kota. Pemilik naskah '
              'tetap menyimpan benda aslinya, sedangkan salinan digitalnya menjadi cadangan '
              'apabila naskah asli rusak. Teknologi ini juga memungkinkan naskah yang selama ini '
              'hanya boleh dilihat segelintir orang kini dipelajari siswa dan guru tanpa menyentuh '
              'lembaran rapuhnya.\n'
              'Digitalisasi bukan tanpa tantangan. Sebagian pemilik enggan naskahnya difoto karena '
              'menganggapnya pusaka keluarga yang sakral. Tim peneliti harus membangun '
              'kepercayaan, menjelaskan manfaat arsip, dan menjamin salinan digital tidak '
              'disalahgunakan. Selain itu, membaca tulisan kuno memerlukan ahli bahasa yang '
              'jumlahnya terbatas. Beberapa arsip digital bahkan dilengkapi keterangan isi dan '
              'terjemahan ringkas, sehingga siswa dapat mengenal warisan daerahnya tanpa harus '
              'menunggu kunjungan ke perpustakaan. Meski begitu, setiap naskah yang '
              'terdigitalisasi adalah jembatan yang menghubungkan generasi sekarang dengan suara '
              'leluhurnya, sebelum suara itu hilang ditelan waktu.',
  'jenis_teks': 'Teks informasi — budaya dan sains populer',
  'element': 'Inferensial',
  'topic': 'Kesimpulan tersirat',
  'type': 'pg',
  'stem': 'Mengapa digitalisasi dianggap penting bagi naskah kuno?',
  'options': ['Karena semua naskah kuno hanya berisi cerita rakyat',
              'Karena kamera membuat tulisan kuno berubah menjadi bahasa modern',
              'Karena salinan digital menjadi cadangan dan dapat dipelajari tanpa merusak naskah '
              'asli yang rapuh',
              'Karena naskah asli harus segera dibuang setelah difoto'],
  'answer': [2],
  'explanation': 'Teks menekankan salinan digital sebagai cadangan dan akses belajar tanpa '
                 'menyentuh lembaran rapuh.'},
 {'grade': 9,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Menyelamatkan Naskah Kuno dengan Kamera\n'
              'Di perpustakaan daerah dan rumah-rumah tua, tersimpan ribuan naskah kuno yang '
              'ditulis tangan di atas daun lontar, kulit kayu, dan kertas Eropa. Naskah-naskah itu '
              'memuat cerita rakyat, catatan pengobatan tradisional, silsilah keluarga, hingga '
              'perhitungan musim tanam. Sayangnya, banyak naskah rapuh dimakan rayap, lembap, dan '
              'jamur. Setiap lembar yang hancur berarti hilang pula sepotong ingatan masyarakat '
              'tentang masa lalunya.\n'
              'Sejak beberapa tahun terakhir, tim peneliti dan pustakawan melakukan digitalisasi: '
              'setiap halaman difoto dengan kamera beresolusi tinggi, lalu hasil fotonya disimpan '
              'dalam arsip digital yang dapat diakses peneliti dari berbagai kota. Pemilik naskah '
              'tetap menyimpan benda aslinya, sedangkan salinan digitalnya menjadi cadangan '
              'apabila naskah asli rusak. Teknologi ini juga memungkinkan naskah yang selama ini '
              'hanya boleh dilihat segelintir orang kini dipelajari siswa dan guru tanpa menyentuh '
              'lembaran rapuhnya.\n'
              'Digitalisasi bukan tanpa tantangan. Sebagian pemilik enggan naskahnya difoto karena '
              'menganggapnya pusaka keluarga yang sakral. Tim peneliti harus membangun '
              'kepercayaan, menjelaskan manfaat arsip, dan menjamin salinan digital tidak '
              'disalahgunakan. Selain itu, membaca tulisan kuno memerlukan ahli bahasa yang '
              'jumlahnya terbatas. Beberapa arsip digital bahkan dilengkapi keterangan isi dan '
              'terjemahan ringkas, sehingga siswa dapat mengenal warisan daerahnya tanpa harus '
              'menunggu kunjungan ke perpustakaan. Meski begitu, setiap naskah yang '
              'terdigitalisasi adalah jembatan yang menghubungkan generasi sekarang dengan suara '
              'leluhurnya, sebelum suara itu hilang ditelan waktu.',
  'jenis_teks': 'Teks informasi — budaya dan sains populer',
  'element': 'Tekstual',
  'topic': 'Pernyataan sesuai teks',
  'type': 'bs',
  'stem': 'Pilih semua pernyataan yang SESUAI dengan isi teks.',
  'options': ['Membaca tulisan kuno memerlukan ahli bahasa yang jumlahnya terbatas',
              'Pemilik naskah tetap menyimpan benda aslinya setelah digitalisasi',
              'Naskah kuno ditulis di atas daun lontar, kulit kayu, dan kertas Eropa',
              'Semua pemilik naskah langsung setuju naskahnya difoto'],
  'answer': [0, 1, 2],
  'explanation': 'Pernyataan bahwa semua pemilik langsung setuju keliru: sebagian enggan karena '
                 'menganggap naskah pusaka sakral, sehingga tim harus membangun kepercayaan.'},
 {'grade': 9,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Menyelamatkan Naskah Kuno dengan Kamera\n'
              'Di perpustakaan daerah dan rumah-rumah tua, tersimpan ribuan naskah kuno yang '
              'ditulis tangan di atas daun lontar, kulit kayu, dan kertas Eropa. Naskah-naskah itu '
              'memuat cerita rakyat, catatan pengobatan tradisional, silsilah keluarga, hingga '
              'perhitungan musim tanam. Sayangnya, banyak naskah rapuh dimakan rayap, lembap, dan '
              'jamur. Setiap lembar yang hancur berarti hilang pula sepotong ingatan masyarakat '
              'tentang masa lalunya.\n'
              'Sejak beberapa tahun terakhir, tim peneliti dan pustakawan melakukan digitalisasi: '
              'setiap halaman difoto dengan kamera beresolusi tinggi, lalu hasil fotonya disimpan '
              'dalam arsip digital yang dapat diakses peneliti dari berbagai kota. Pemilik naskah '
              'tetap menyimpan benda aslinya, sedangkan salinan digitalnya menjadi cadangan '
              'apabila naskah asli rusak. Teknologi ini juga memungkinkan naskah yang selama ini '
              'hanya boleh dilihat segelintir orang kini dipelajari siswa dan guru tanpa menyentuh '
              'lembaran rapuhnya.\n'
              'Digitalisasi bukan tanpa tantangan. Sebagian pemilik enggan naskahnya difoto karena '
              'menganggapnya pusaka keluarga yang sakral. Tim peneliti harus membangun '
              'kepercayaan, menjelaskan manfaat arsip, dan menjamin salinan digital tidak '
              'disalahgunakan. Selain itu, membaca tulisan kuno memerlukan ahli bahasa yang '
              'jumlahnya terbatas. Beberapa arsip digital bahkan dilengkapi keterangan isi dan '
              'terjemahan ringkas, sehingga siswa dapat mengenal warisan daerahnya tanpa harus '
              'menunggu kunjungan ke perpustakaan. Meski begitu, setiap naskah yang '
              'terdigitalisasi adalah jembatan yang menghubungkan generasi sekarang dengan suara '
              'leluhurnya, sebelum suara itu hilang ditelan waktu.',
  'jenis_teks': 'Teks informasi — budaya dan sains populer',
  'element': 'Tekstual',
  'topic': 'Informasi tersurat',
  'type': 'pg',
  'stem': 'Isi naskah kuno yang disebutkan dalam teks adalah berikut ini, kecuali ....',
  'options': ['cerita rakyat dan silsilah keluarga',
              'ramalan harga saham masa depan',
              'catatan pengobatan tradisional',
              'perhitungan musim tanam'],
  'answer': [1],
  'explanation': 'Teks menyebut cerita rakyat, pengobatan tradisional, silsilah, dan perhitungan '
                 'musim tanam; ramalan saham tidak disebutkan.'},
 {'grade': 9,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Menyelamatkan Naskah Kuno dengan Kamera\n'
              'Di perpustakaan daerah dan rumah-rumah tua, tersimpan ribuan naskah kuno yang '
              'ditulis tangan di atas daun lontar, kulit kayu, dan kertas Eropa. Naskah-naskah itu '
              'memuat cerita rakyat, catatan pengobatan tradisional, silsilah keluarga, hingga '
              'perhitungan musim tanam. Sayangnya, banyak naskah rapuh dimakan rayap, lembap, dan '
              'jamur. Setiap lembar yang hancur berarti hilang pula sepotong ingatan masyarakat '
              'tentang masa lalunya.\n'
              'Sejak beberapa tahun terakhir, tim peneliti dan pustakawan melakukan digitalisasi: '
              'setiap halaman difoto dengan kamera beresolusi tinggi, lalu hasil fotonya disimpan '
              'dalam arsip digital yang dapat diakses peneliti dari berbagai kota. Pemilik naskah '
              'tetap menyimpan benda aslinya, sedangkan salinan digitalnya menjadi cadangan '
              'apabila naskah asli rusak. Teknologi ini juga memungkinkan naskah yang selama ini '
              'hanya boleh dilihat segelintir orang kini dipelajari siswa dan guru tanpa menyentuh '
              'lembaran rapuhnya.\n'
              'Digitalisasi bukan tanpa tantangan. Sebagian pemilik enggan naskahnya difoto karena '
              'menganggapnya pusaka keluarga yang sakral. Tim peneliti harus membangun '
              'kepercayaan, menjelaskan manfaat arsip, dan menjamin salinan digital tidak '
              'disalahgunakan. Selain itu, membaca tulisan kuno memerlukan ahli bahasa yang '
              'jumlahnya terbatas. Beberapa arsip digital bahkan dilengkapi keterangan isi dan '
              'terjemahan ringkas, sehingga siswa dapat mengenal warisan daerahnya tanpa harus '
              'menunggu kunjungan ke perpustakaan. Meski begitu, setiap naskah yang '
              'terdigitalisasi adalah jembatan yang menghubungkan generasi sekarang dengan suara '
              'leluhurnya, sebelum suara itu hilang ditelan waktu.',
  'jenis_teks': 'Teks informasi — budaya dan sains populer',
  'element': 'Inferensial',
  'topic': 'Tantangan digitalisasi',
  'type': 'multi',
  'stem': 'Tantangan digitalisasi naskah kuno menurut teks adalah .... (Pilih semua yang benar)',
  'options': ['Sebagian pemilik menganggap naskah pusaka sakral dan enggan difoto',
              'Ahli bahasa untuk membaca tulisan kuno jumlahnya terbatas',
              'Kamera beresolusi tinggi belum ditemukan',
              'Kepercayaan pemilik harus dibangun dan salinan digital dijamin tidak '
              'disalahgunakan'],
  'answer': [0, 1, 3],
  'explanation': 'Kamera beresolusi tinggi justru sudah dipakai tim peneliti; tantangan terletak '
                 'pada kepercayaan pemilik dan keterbatasan ahli bahasa.'},
 {'grade': 9,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Menyelamatkan Naskah Kuno dengan Kamera\n'
              'Di perpustakaan daerah dan rumah-rumah tua, tersimpan ribuan naskah kuno yang '
              'ditulis tangan di atas daun lontar, kulit kayu, dan kertas Eropa. Naskah-naskah itu '
              'memuat cerita rakyat, catatan pengobatan tradisional, silsilah keluarga, hingga '
              'perhitungan musim tanam. Sayangnya, banyak naskah rapuh dimakan rayap, lembap, dan '
              'jamur. Setiap lembar yang hancur berarti hilang pula sepotong ingatan masyarakat '
              'tentang masa lalunya.\n'
              'Sejak beberapa tahun terakhir, tim peneliti dan pustakawan melakukan digitalisasi: '
              'setiap halaman difoto dengan kamera beresolusi tinggi, lalu hasil fotonya disimpan '
              'dalam arsip digital yang dapat diakses peneliti dari berbagai kota. Pemilik naskah '
              'tetap menyimpan benda aslinya, sedangkan salinan digitalnya menjadi cadangan '
              'apabila naskah asli rusak. Teknologi ini juga memungkinkan naskah yang selama ini '
              'hanya boleh dilihat segelintir orang kini dipelajari siswa dan guru tanpa menyentuh '
              'lembaran rapuhnya.\n'
              'Digitalisasi bukan tanpa tantangan. Sebagian pemilik enggan naskahnya difoto karena '
              'menganggapnya pusaka keluarga yang sakral. Tim peneliti harus membangun '
              'kepercayaan, menjelaskan manfaat arsip, dan menjamin salinan digital tidak '
              'disalahgunakan. Selain itu, membaca tulisan kuno memerlukan ahli bahasa yang '
              'jumlahnya terbatas. Beberapa arsip digital bahkan dilengkapi keterangan isi dan '
              'terjemahan ringkas, sehingga siswa dapat mengenal warisan daerahnya tanpa harus '
              'menunggu kunjungan ke perpustakaan. Meski begitu, setiap naskah yang '
              'terdigitalisasi adalah jembatan yang menghubungkan generasi sekarang dengan suara '
              'leluhurnya, sebelum suara itu hilang ditelan waktu.',
  'jenis_teks': 'Teks informasi — budaya dan sains populer',
  'element': 'Evaluasi-Apresiasi',
  'topic': 'Penilaian penulis',
  'type': 'pg',
  'stem': "Sebutan 'jembatan yang menghubungkan generasi sekarang dengan suara leluhurnya' "
          'menunjukkan penilaian penulis bahwa naskah kuno ....',
  'options': ['tidak lagi relevan bagi kehidupan sekarang',
              'hanya berharga sebagai benda antik yang mahal',
              'sebaiknya disimpan jauh dari siswa dan guru',
              'menghubungkan masa kini dengan pengetahuan dan ingatan masa lalu'],
  'answer': [3],
  'explanation': 'Kiasan jembatan menegaskan nilai naskah sebagai penghubung generasi sekarang '
                 'dengan pengetahuan leluhur.'},
 {'grade': 9,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Warung Kecil di Ujung Gang\n'
              'Setelah pensiun dari pabrik tekstil, Pak Wiryo membuka warung kecil di ujung gang '
              'rumahnya. Modalnya berasal dari pesangon yang tidak seberapa, dan warung itu hanya '
              'menjual kebutuhan harian: beras, gula, minyak, dan sabun. Anaknya, Sari, yang baru '
              'lulus sekolah menengah kejuruan dan bekerja di kota, sempat malu setiap kali '
              'teman-temannya bertanya pekerjaan ayahnya. Ia membayangkan ayahnya seharusnya '
              'beristirahat di rumah, bukan melayani pembeli dari pagi sampai malam.\n'
              'Suatu akhir pekan, Sari pulang dan membantu menjaga warung karena ayahnya demam. Ia '
              'terkejut melihat buku catatan kecil di laci: nama-nama tetangga yang berutang beras '
              "dan minyak, sebagian dicoret dengan keterangan 'lunas, dibayar dengan pisang' atau "
              "'tidak usah ditagih, suaminya sakit'. Ketika seorang ibu muda datang dengan wajah "
              'cemas karena uangnya kurang, Pak Wiryo yang baru bangun berkata dari dalam rumah, '
              "'Ambil saja dulu, Bu. Anakmu harus makan malam ini.'\n"
              'Malam itu Sari menangis diam-diam di kamar. Ia menyadari warung kecil ayahnya bukan '
              'tanda kegagalan masa tua, melainkan cara ayahnya tetap berguna bagi tetangga. Sejak '
              'saat itu, setiap pulang kampung, Sari membantu menata warung dan mengajari ayahnya '
              'mencatat penjualan dengan aplikasi sederhana di telepon genggam. Tetangga yang dulu '
              'berutang pun kini bergantian membantu, ada yang membetulkan atap warung, ada yang '
              "menitipkan hasil kebun untuk dijual. Pak Wiryo tertawa, 'Warung boleh kecil, Nak, "
              "tetapi hati penjaganya jangan ikut kecil.'",
  'jenis_teks': 'Teks fiksi — cerpen keluarga',
  'element': 'Tekstual',
  'topic': 'Detail peristiwa',
  'type': 'pg',
  'stem': 'Modal warung Pak Wiryo berasal dari ....',
  'options': ['pesangon pensiunnya dari pabrik tekstil',
              'tabungan Sari dari bekerja di kota',
              'pinjaman bank yang besar',
              'sumbangan tetangga di ujung gang'],
  'answer': [0],
  'explanation': 'Teks menyatakan modal warung berasal dari pesangon Pak Wiryo yang tidak '
                 'seberapa.'},
 {'grade': 9,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Warung Kecil di Ujung Gang\n'
              'Setelah pensiun dari pabrik tekstil, Pak Wiryo membuka warung kecil di ujung gang '
              'rumahnya. Modalnya berasal dari pesangon yang tidak seberapa, dan warung itu hanya '
              'menjual kebutuhan harian: beras, gula, minyak, dan sabun. Anaknya, Sari, yang baru '
              'lulus sekolah menengah kejuruan dan bekerja di kota, sempat malu setiap kali '
              'teman-temannya bertanya pekerjaan ayahnya. Ia membayangkan ayahnya seharusnya '
              'beristirahat di rumah, bukan melayani pembeli dari pagi sampai malam.\n'
              'Suatu akhir pekan, Sari pulang dan membantu menjaga warung karena ayahnya demam. Ia '
              'terkejut melihat buku catatan kecil di laci: nama-nama tetangga yang berutang beras '
              "dan minyak, sebagian dicoret dengan keterangan 'lunas, dibayar dengan pisang' atau "
              "'tidak usah ditagih, suaminya sakit'. Ketika seorang ibu muda datang dengan wajah "
              'cemas karena uangnya kurang, Pak Wiryo yang baru bangun berkata dari dalam rumah, '
              "'Ambil saja dulu, Bu. Anakmu harus makan malam ini.'\n"
              'Malam itu Sari menangis diam-diam di kamar. Ia menyadari warung kecil ayahnya bukan '
              'tanda kegagalan masa tua, melainkan cara ayahnya tetap berguna bagi tetangga. Sejak '
              'saat itu, setiap pulang kampung, Sari membantu menata warung dan mengajari ayahnya '
              'mencatat penjualan dengan aplikasi sederhana di telepon genggam. Tetangga yang dulu '
              'berutang pun kini bergantian membantu, ada yang membetulkan atap warung, ada yang '
              "menitipkan hasil kebun untuk dijual. Pak Wiryo tertawa, 'Warung boleh kecil, Nak, "
              "tetapi hati penjaganya jangan ikut kecil.'",
  'jenis_teks': 'Teks fiksi — cerpen keluarga',
  'element': 'Inferensial',
  'topic': 'Motivasi dan perubahan tokoh',
  'type': 'pg',
  'stem': 'Sari sempat malu dengan pekerjaan ayahnya karena ia beranggapan bahwa ....',
  'options': ['warung kecil ayahnya merugikan tetangga',
              'ayahnya tidak pandai mencatat penjualan',
              'ayahnya seharusnya beristirahat di rumah setelah pensiun, bukan melayani pembeli',
              'teman-temannya memiliki warung yang lebih besar'],
  'answer': [2],
  'explanation': 'Sari membayangkan ayahnya seharusnya beristirahat, bukan bekerja dari pagi '
                 'sampai malam; itulah sumber rasa malunya.'},
 {'grade': 9,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Warung Kecil di Ujung Gang\n'
              'Setelah pensiun dari pabrik tekstil, Pak Wiryo membuka warung kecil di ujung gang '
              'rumahnya. Modalnya berasal dari pesangon yang tidak seberapa, dan warung itu hanya '
              'menjual kebutuhan harian: beras, gula, minyak, dan sabun. Anaknya, Sari, yang baru '
              'lulus sekolah menengah kejuruan dan bekerja di kota, sempat malu setiap kali '
              'teman-temannya bertanya pekerjaan ayahnya. Ia membayangkan ayahnya seharusnya '
              'beristirahat di rumah, bukan melayani pembeli dari pagi sampai malam.\n'
              'Suatu akhir pekan, Sari pulang dan membantu menjaga warung karena ayahnya demam. Ia '
              'terkejut melihat buku catatan kecil di laci: nama-nama tetangga yang berutang beras '
              "dan minyak, sebagian dicoret dengan keterangan 'lunas, dibayar dengan pisang' atau "
              "'tidak usah ditagih, suaminya sakit'. Ketika seorang ibu muda datang dengan wajah "
              'cemas karena uangnya kurang, Pak Wiryo yang baru bangun berkata dari dalam rumah, '
              "'Ambil saja dulu, Bu. Anakmu harus makan malam ini.'\n"
              'Malam itu Sari menangis diam-diam di kamar. Ia menyadari warung kecil ayahnya bukan '
              'tanda kegagalan masa tua, melainkan cara ayahnya tetap berguna bagi tetangga. Sejak '
              'saat itu, setiap pulang kampung, Sari membantu menata warung dan mengajari ayahnya '
              'mencatat penjualan dengan aplikasi sederhana di telepon genggam. Tetangga yang dulu '
              'berutang pun kini bergantian membantu, ada yang membetulkan atap warung, ada yang '
              "menitipkan hasil kebun untuk dijual. Pak Wiryo tertawa, 'Warung boleh kecil, Nak, "
              "tetapi hati penjaganya jangan ikut kecil.'",
  'jenis_teks': 'Teks fiksi — cerpen keluarga',
  'element': 'Evaluasi-Apresiasi',
  'topic': 'Penilaian tokoh',
  'type': 'pg',
  'stem': 'Tindakan Pak Wiryo membiarkan ibu muda mengambil kebutuhan meski uangnya kurang '
          'menunjukkan bahwa ia ....',
  'options': ['lupa harga barang yang diambil ibu itu',
              'mengutamakan kebutuhan tetangga yang mendesak di atas keuntungan sesaat',
              'tidak peduli pada keuntungan warungnya sama sekali',
              'berharap ibu itu berutang lebih banyak'],
  'answer': [1],
  'explanation': "Ucapan 'Anakmu harus makan malam ini' menunjukkan kepedulian Pak Wiryo "
                 'mendahulukan kebutuhan mendesak tetangga.'},
 {'grade': 9,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Warung Kecil di Ujung Gang\n'
              'Setelah pensiun dari pabrik tekstil, Pak Wiryo membuka warung kecil di ujung gang '
              'rumahnya. Modalnya berasal dari pesangon yang tidak seberapa, dan warung itu hanya '
              'menjual kebutuhan harian: beras, gula, minyak, dan sabun. Anaknya, Sari, yang baru '
              'lulus sekolah menengah kejuruan dan bekerja di kota, sempat malu setiap kali '
              'teman-temannya bertanya pekerjaan ayahnya. Ia membayangkan ayahnya seharusnya '
              'beristirahat di rumah, bukan melayani pembeli dari pagi sampai malam.\n'
              'Suatu akhir pekan, Sari pulang dan membantu menjaga warung karena ayahnya demam. Ia '
              'terkejut melihat buku catatan kecil di laci: nama-nama tetangga yang berutang beras '
              "dan minyak, sebagian dicoret dengan keterangan 'lunas, dibayar dengan pisang' atau "
              "'tidak usah ditagih, suaminya sakit'. Ketika seorang ibu muda datang dengan wajah "
              'cemas karena uangnya kurang, Pak Wiryo yang baru bangun berkata dari dalam rumah, '
              "'Ambil saja dulu, Bu. Anakmu harus makan malam ini.'\n"
              'Malam itu Sari menangis diam-diam di kamar. Ia menyadari warung kecil ayahnya bukan '
              'tanda kegagalan masa tua, melainkan cara ayahnya tetap berguna bagi tetangga. Sejak '
              'saat itu, setiap pulang kampung, Sari membantu menata warung dan mengajari ayahnya '
              'mencatat penjualan dengan aplikasi sederhana di telepon genggam. Tetangga yang dulu '
              'berutang pun kini bergantian membantu, ada yang membetulkan atap warung, ada yang '
              "menitipkan hasil kebun untuk dijual. Pak Wiryo tertawa, 'Warung boleh kecil, Nak, "
              "tetapi hati penjaganya jangan ikut kecil.'",
  'jenis_teks': 'Teks fiksi — cerpen keluarga',
  'element': 'Inferensial',
  'topic': 'Pernyataan benar',
  'type': 'bs',
  'stem': 'Pilih semua pernyataan yang BENAR berdasarkan cerita.',
  'options': ['Sari mengajari ayahnya mencatat penjualan dengan aplikasi sederhana',
              'Sari menyadari warung ayahnya adalah cara ayahnya tetap berguna bagi tetangga',
              'Sebagian utang tetangga dilunasi dengan pisang atau tidak ditagih karena suaminya '
              'sakit',
              'Pak Wiryo menutup warungnya setelah Sari pulang kampung'],
  'answer': [0, 1, 2],
  'explanation': 'Pernyataan bahwa warung ditutup keliru: warung tetap berjalan dan Sari justru '
                 'membantu menatanya setiap pulang kampung.'},
 {'grade': 9,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Warung Kecil di Ujung Gang\n'
              'Setelah pensiun dari pabrik tekstil, Pak Wiryo membuka warung kecil di ujung gang '
              'rumahnya. Modalnya berasal dari pesangon yang tidak seberapa, dan warung itu hanya '
              'menjual kebutuhan harian: beras, gula, minyak, dan sabun. Anaknya, Sari, yang baru '
              'lulus sekolah menengah kejuruan dan bekerja di kota, sempat malu setiap kali '
              'teman-temannya bertanya pekerjaan ayahnya. Ia membayangkan ayahnya seharusnya '
              'beristirahat di rumah, bukan melayani pembeli dari pagi sampai malam.\n'
              'Suatu akhir pekan, Sari pulang dan membantu menjaga warung karena ayahnya demam. Ia '
              'terkejut melihat buku catatan kecil di laci: nama-nama tetangga yang berutang beras '
              "dan minyak, sebagian dicoret dengan keterangan 'lunas, dibayar dengan pisang' atau "
              "'tidak usah ditagih, suaminya sakit'. Ketika seorang ibu muda datang dengan wajah "
              'cemas karena uangnya kurang, Pak Wiryo yang baru bangun berkata dari dalam rumah, '
              "'Ambil saja dulu, Bu. Anakmu harus makan malam ini.'\n"
              'Malam itu Sari menangis diam-diam di kamar. Ia menyadari warung kecil ayahnya bukan '
              'tanda kegagalan masa tua, melainkan cara ayahnya tetap berguna bagi tetangga. Sejak '
              'saat itu, setiap pulang kampung, Sari membantu menata warung dan mengajari ayahnya '
              'mencatat penjualan dengan aplikasi sederhana di telepon genggam. Tetangga yang dulu '
              'berutang pun kini bergantian membantu, ada yang membetulkan atap warung, ada yang '
              "menitipkan hasil kebun untuk dijual. Pak Wiryo tertawa, 'Warung boleh kecil, Nak, "
              "tetapi hati penjaganya jangan ikut kecil.'",
  'jenis_teks': 'Teks fiksi — cerpen keluarga',
  'element': 'Evaluasi-Apresiasi',
  'topic': 'Amanat cerita',
  'type': 'pg',
  'stem': 'Kalimat terakhir Pak Wiryo menyampaikan pesan bahwa ....',
  'options': ['anak harus menggantikan pekerjaan orang tuanya',
              'usaha kecil tidak akan pernah berhasil',
              'keterbatasan usaha tidak boleh membatasi kebaikan hati kepada sesama',
              'penjaga warung harus selalu memberi utang kepada semua orang'],
  'answer': [2],
  'explanation': 'Kiasan warung kecil dan hati yang jangan ikut kecil menekankan kemurahan hati di '
                 'tengah keterbatasan.'},
 {'grade': 9,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Kepada Hujan di Bulan Terakhir Sekolah\n'
              'Hujan turun di halaman sekolah,\n'
              'membasahi bangku tempat kita bercerita.\n'
              'Di papan tulis, rumus dan nama-nama\n'
              'perlahan menjadi kenangan yang rapi.\n'
              '\n'
              'Kita pernah takut pada ujian,\n'
              'pernah tertawa sampai lupa waktu.\n'
              'Kini gerbang itu menunggu langkah kita,\n'
              'dengan jalan yang bercabang ke mana-mana.\n'
              '\n'
              'Jika kelak kita bertemu lagi,\n'
              'bukan lagi dengan seragam yang sama,\n'
              'semoga kita masih saling menyapa\n'
              'seperti hujan menyapa tanah yang rindu.',
  'jenis_teks': 'Puisi pendek',
  'element': 'Tekstual',
  'topic': 'Isi puisi',
  'type': 'pg',
  'stem': 'Peristiwa yang melatarbelakangi puisi tersebut adalah ....',
  'options': ['masa akhir sekolah menjelang perpisahan dengan teman-teman',
              'liburan panjang di kampung halaman',
              'hari pertama masuk sekolah dasar',
              'ujian yang dibatalkan karena hujan'],
  'answer': [0],
  'explanation': 'Judul dan bait terakhir tentang gerbang, jalan bercabang, dan tidak lagi '
                 'berseragam sama menunjukkan masa akhir sekolah.'},
 {'grade': 9,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Kepada Hujan di Bulan Terakhir Sekolah\n'
              'Hujan turun di halaman sekolah,\n'
              'membasahi bangku tempat kita bercerita.\n'
              'Di papan tulis, rumus dan nama-nama\n'
              'perlahan menjadi kenangan yang rapi.\n'
              '\n'
              'Kita pernah takut pada ujian,\n'
              'pernah tertawa sampai lupa waktu.\n'
              'Kini gerbang itu menunggu langkah kita,\n'
              'dengan jalan yang bercabang ke mana-mana.\n'
              '\n'
              'Jika kelak kita bertemu lagi,\n'
              'bukan lagi dengan seragam yang sama,\n'
              'semoga kita masih saling menyapa\n'
              'seperti hujan menyapa tanah yang rindu.',
  'jenis_teks': 'Puisi pendek',
  'element': 'Tekstual',
  'topic': 'Pernyataan sesuai puisi',
  'type': 'bs',
  'stem': 'Pilih semua pernyataan yang SESUAI dengan isi puisi.',
  'options': ['Aku lirik berjanji memakai seragam yang sama selamanya',
              'Aku lirik berharap kelak masih saling menyapa dengan teman-temannya',
              'Aku lirik dan teman-temannya pernah takut pada ujian',
              'Hujan membasahi bangku tempat aku lirik dan teman-temannya bercerita'],
  'answer': [1, 2, 3],
  'explanation': 'Pernyataan berjanji memakai seragam yang sama selamanya bertentangan dengan bait '
                 'ketiga: kelak mereka bertemu bukan lagi dengan seragam yang sama.'},
 {'grade': 9,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Kepada Hujan di Bulan Terakhir Sekolah\n'
              'Hujan turun di halaman sekolah,\n'
              'membasahi bangku tempat kita bercerita.\n'
              'Di papan tulis, rumus dan nama-nama\n'
              'perlahan menjadi kenangan yang rapi.\n'
              '\n'
              'Kita pernah takut pada ujian,\n'
              'pernah tertawa sampai lupa waktu.\n'
              'Kini gerbang itu menunggu langkah kita,\n'
              'dengan jalan yang bercabang ke mana-mana.\n'
              '\n'
              'Jika kelak kita bertemu lagi,\n'
              'bukan lagi dengan seragam yang sama,\n'
              'semoga kita masih saling menyapa\n'
              'seperti hujan menyapa tanah yang rindu.',
  'jenis_teks': 'Puisi pendek',
  'element': 'Inferensial',
  'topic': 'Makna tersirat',
  'type': 'pg',
  'stem': "Baris 'jalan yang bercabang ke mana-mana' menggambarkan ....",
  'options': ['pilihan masa depan yang berbeda-beda bagi setiap siswa setelah lulus',
              'gerbang sekolah yang akan ditutup selamanya',
              'jalan di depan sekolah yang rusak oleh hujan',
              'teman-teman yang tersesat saat pulang sekolah'],
  'answer': [0],
  'explanation': 'Jalan bercabang adalah kiasan pilihan hidup yang beragam setelah meninggalkan '
                 'sekolah.'},
 {'grade': 9,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Kepada Hujan di Bulan Terakhir Sekolah\n'
              'Hujan turun di halaman sekolah,\n'
              'membasahi bangku tempat kita bercerita.\n'
              'Di papan tulis, rumus dan nama-nama\n'
              'perlahan menjadi kenangan yang rapi.\n'
              '\n'
              'Kita pernah takut pada ujian,\n'
              'pernah tertawa sampai lupa waktu.\n'
              'Kini gerbang itu menunggu langkah kita,\n'
              'dengan jalan yang bercabang ke mana-mana.\n'
              '\n'
              'Jika kelak kita bertemu lagi,\n'
              'bukan lagi dengan seragam yang sama,\n'
              'semoga kita masih saling menyapa\n'
              'seperti hujan menyapa tanah yang rindu.',
  'jenis_teks': 'Puisi pendek',
  'element': 'Evaluasi-Apresiasi',
  'topic': 'Nilai puisi',
  'type': 'multi',
  'stem': 'Nilai atau perasaan yang menonjol dalam puisi tersebut adalah .... (Pilih semua yang '
          'benar)',
  'options': ['Penghargaan terhadap kenangan masa sekolah',
              'Kerinduan dan harapan untuk tetap terhubung dengan sahabat',
              'Keikhlasan menghadapi perpisahan dan masa depan',
              'Kemarahan kepada sekolah yang mengadakan ujian'],
  'answer': [0, 1, 2],
  'explanation': 'Puisi bernada rindu, ikhlas, dan menghargai kenangan; tidak ada kemarahan kepada '
                 'sekolah.'},
 {'grade': 9,
  'subject': 'Bahasa Indonesia',
  'stimulus': 'Kepada Hujan di Bulan Terakhir Sekolah\n'
              'Hujan turun di halaman sekolah,\n'
              'membasahi bangku tempat kita bercerita.\n'
              'Di papan tulis, rumus dan nama-nama\n'
              'perlahan menjadi kenangan yang rapi.\n'
              '\n'
              'Kita pernah takut pada ujian,\n'
              'pernah tertawa sampai lupa waktu.\n'
              'Kini gerbang itu menunggu langkah kita,\n'
              'dengan jalan yang bercabang ke mana-mana.\n'
              '\n'
              'Jika kelak kita bertemu lagi,\n'
              'bukan lagi dengan seragam yang sama,\n'
              'semoga kita masih saling menyapa\n'
              'seperti hujan menyapa tanah yang rindu.',
  'jenis_teks': 'Puisi pendek',
  'element': 'Evaluasi-Apresiasi',
  'topic': 'Apresiasi bahasa',
  'type': 'pg',
  'stem': "Perbandingan 'seperti hujan menyapa tanah yang rindu' berfungsi untuk ....",
  'options': ['menunjukkan hujan turun setiap hari di sekolah',
              'menggambarkan sapaan yang hangat dan dirindukan setelah lama berpisah',
              'menyatakan tanah dapat berbicara seperti manusia',
              'menjelaskan proses terjadinya hujan secara ilmiah'],
  'answer': [1],
  'explanation': 'Perbandingan itu menghadirkan kehangatan pertemuan kembali yang dirindukan, '
                 'seperti hujan bagi tanah kering.'}]
