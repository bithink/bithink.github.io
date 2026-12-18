# Bank soal Matematika Simulasi TKA SMP — 90 soal orisinal berpembahasan.
# Kelas 7, 8, 9 masing-masing 30 soal.
# Kuota per kelas: Bilangan 8, Aljabar 8, Geometri dan Pengukuran 8,
# Data dan Peluang 6. Bentuk per kelas: pg 20, multi 5, bs 5.
# Posisi kunci diacak deterministik (seed tetap) agar tidak berpola.

import random

_rng = random.Random(20261219)


def _item(grade, element, topic, type_, stem, options, correct_idx,
          explanation, stimulus=""):
    order = list(range(len(options)))
    _rng.shuffle(order)
    shuffled = [options[i] for i in order]
    answer = sorted(order.index(i) for i in correct_idx)
    return {
        "grade": grade,
        "subject": "Matematika",
        "stimulus": stimulus,
        "element": element,
        "topic": topic,
        "type": type_,
        "stem": stem,
        "options": shuffled,
        "answer": answer,
        "explanation": explanation,
    }


def pg(grade, element, topic, stem, correct, distractors, explanation,
       stimulus=""):
    """Pilihan ganda satu jawaban benar."""
    return _item(grade, element, topic, "pg", stem,
                 [correct] + list(distractors), [0], explanation, stimulus)


def multi(grade, element, topic, stem, corrects, wrongs, explanation,
          stimulus=""):
    """Pilih semua jawaban yang benar (2-3 kunci dari 4 opsi)."""
    options = list(corrects) + list(wrongs)
    return _item(grade, element, topic, "multi", stem, options,
                 list(range(len(corrects))), explanation, stimulus)


def bs(grade, element, topic, stem, corrects, wrongs, explanation,
       stimulus=""):
    """Benar/Salah kompleks: opsi adalah pernyataan, pilih semua yang BENAR."""
    options = list(corrects) + list(wrongs)
    return _item(grade, element, topic, "bs", stem, options,
                 list(range(len(corrects))), explanation, stimulus)


BIL = "Bilangan"
ALJ = "Aljabar"
GEO = "Geometri dan Pengukuran"
DAT = "Data dan Peluang"

ITEMS = [
    # ================= KELAS 7 — BILANGAN (8) =================
    pg(7, BIL, "Bilangan bulat",
       "Suhu di sebuah kota pada pagi hari −3°C. Siang hari suhu naik 8°C, "
       "lalu malam hari turun 5°C. Suhu kota itu pada malam hari adalah …",
       "0°C", ["−6°C", "6°C", "10°C"],
       "−3 + 8 − 5 = 0, jadi suhu malam hari 0°C."),
    pg(7, BIL, "Bilangan rasional",
       "Hasil dari 3/4 − 1/2 + 1/8 adalah …",
       "3/8", ["1/8", "5/8", "7/8"],
       "Samakan penyebut 8: 6/8 − 4/8 + 1/8 = 3/8."),
    pg(7, BIL, "Perbandingan",
       "Perbandingan kelereng Andi dan Budi adalah 3 : 5. Jika jumlah "
       "kelereng mereka 40 butir, banyak kelereng Budi adalah …",
       "25 butir", ["15 butir", "20 butir", "24 butir"],
       "Jumlah bagian 3 + 5 = 8, satu bagian = 40 : 8 = 5. "
       "Kelereng Budi = 5 × 5 = 25 butir."),
    pg(7, BIL, "Persen",
       "Sebuah tas berharga Rp200.000,00 dan mendapat diskon 15%. "
       "Harga yang harus dibayar adalah …",
       "Rp170.000,00",
       ["Rp150.000,00", "Rp180.000,00", "Rp185.000,00"],
       "Diskon = 15% × 200.000 = 30.000. Bayar = 200.000 − 30.000 "
       "= Rp170.000,00."),
    pg(7, BIL, "KPK",
       "Lampu A berkedip setiap 6 detik dan lampu B setiap 8 detik. "
       "Jika keduanya berkedip bersama pada awal pengamatan, keduanya "
       "berkedip bersama lagi setelah …",
       "24 detik", ["12 detik", "14 detik", "48 detik"],
       "KPK dari 6 dan 8 adalah 24, jadi bersama lagi setelah 24 detik."),
    multi(7, BIL, "Kelipatan",
          "Pilih semua bilangan yang merupakan kelipatan 6.",
          ["18", "24", "36"], ["32"],
          "18 = 6×3, 24 = 6×4, 36 = 6×6 adalah kelipatan 6; "
          "32 bukan kelipatan 6."),
    multi(7, BIL, "Pecahan senilai",
          "Pilih semua pecahan yang senilai dengan 2/3.",
          ["4/6", "6/9", "8/12"], ["6/10"],
          "4/6, 6/9, dan 8/12 masing-masing dapat disederhanakan menjadi "
          "2/3, sedangkan 6/10 = 3/5."),
    bs(7, BIL, "Bilangan bulat",
       "Pilih semua pernyataan yang BENAR tentang bilangan bulat.",
       ["−5 lebih besar daripada −8", "Nilai mutlak dari −7 adalah 7",
        "0 adalah bilangan bulat"],
       ["−2 + 5 = −7"],
       "−5 > −8 benar, |−7| = 7 benar, 0 termasuk bilangan bulat; "
       "sedangkan −2 + 5 = 3, bukan −7."),

    # ================= KELAS 7 — ALJABAR (8) =================
    pg(7, ALJ, "Bentuk aljabar",
       "Bentuk sederhana dari 3x + 5 − x + 2 adalah …",
       "2x + 7", ["4x + 7", "2x + 3", "4x + 3"],
       "Gabungkan suku sejenis: (3x − x) + (5 + 2) = 2x + 7."),
    pg(7, ALJ, "Persamaan linear satu variabel",
       "Penyelesaian dari 2x + 6 = 20 adalah …",
       "x = 7", ["x = 5", "x = 13", "x = 26"],
       "2x = 20 − 6 = 14, sehingga x = 7."),
    pg(7, ALJ, "Pertidaksamaan linear satu variabel",
       "Penyelesaian dari x − 4 > 5 adalah …",
       "x > 9", ["x > 1", "x < 9", "x > −1"],
       "Tambahkan 4 pada kedua ruas: x > 5 + 4, yaitu x > 9."),
    pg(7, ALJ, "Nilai bentuk aljabar",
       "Jika a = 3 dan b = −2, nilai dari 2a − b adalah …",
       "8", ["4", "−8", "1"],
       "2a − b = 2(3) − (−2) = 6 + 2 = 8."),
    pg(7, ALJ, "Model matematika PLSV",
       "Harga 3 buku tulis ditambah ongkos kirim Rp5.000,00 adalah "
       "Rp26.000,00. Harga satu buku tulis adalah …",
       "Rp7.000,00",
       ["Rp6.000,00", "Rp8.000,00", "Rp21.000,00"],
       "3x + 5.000 = 26.000, maka 3x = 21.000 dan x = Rp7.000,00."),
    multi(7, ALJ, "Pertidaksamaan linear satu variabel",
          "Pilih semua bilangan bulat x yang memenuhi x + 3 < 8.",
          ["x = 2", "x = 4"], ["x = 5", "x = 7"],
          "x + 3 < 8 berarti x < 5, jadi x = 2 dan x = 4 memenuhi; "
          "x = 5 memberi 8 yang tidak kurang dari 8."),
    bs(7, ALJ, "Operasi bentuk aljabar",
       "Pilih semua pernyataan yang BENAR tentang operasi aljabar.",
       ["2(x + 3) = 2x + 6", "5x − 5x = 0"],
       ["x² + x = 2x", "−(x − 4) = −x − 4"],
       "Sifat distributif memberi 2(x + 3) = 2x + 6 dan 5x − 5x = 0; "
       "x² + x tidak dapat digabung menjadi 2x, dan −(x − 4) = −x + 4."),
    bs(7, ALJ, "Persamaan linear satu variabel",
       "Pilih semua persamaan yang dipenuhi oleh x = 4.",
       ["3x = 12", "x + 5 = 9", "x/2 = 2"],
       ["2x − 1 = 9"],
       "Untuk x = 4: 3x = 12, x + 5 = 9, x/2 = 2 benar; "
       "sedangkan 2x − 1 = 7, bukan 9."),

    # ================= KELAS 7 — GEOMETRI DAN PENGUKURAN (8) =================
    pg(7, GEO, "Sudut berpenyiku",
       "Dua sudut saling berpenyiku. Jika salah satu sudut besarnya 35°, "
       "besar sudut lainnya adalah …",
       "55°", ["45°", "65°", "145°"],
       "Sudut berpenyiku berjumlah 90°, jadi sudut lain = 90° − 35° = 55°."),
    pg(7, GEO, "Sudut segitiga",
       "Dua sudut segitiga besarnya 50° dan 60°. Besar sudut ketiga "
       "adalah …",
       "70°", ["60°", "80°", "110°"],
       "Jumlah sudut segitiga 180°, jadi sudut ketiga "
       "= 180° − 50° − 60° = 70°."),
    pg(7, GEO, "Keliling persegi panjang",
       "Sebuah persegi panjang berukuran panjang 12 cm dan lebar 5 cm. "
       "Kelilingnya adalah …",
       "34 cm", ["17 cm", "60 cm", "70 cm"],
       "Keliling = 2 × (12 + 5) = 34 cm."),
    pg(7, GEO, "Luas trapesium",
       "Sebuah trapesium mempunyai dua sisi sejajar 10 cm dan 14 cm "
       "dengan tinggi 6 cm. Luasnya adalah …",
       "72 cm²", ["60 cm²", "84 cm²", "144 cm²"],
       "Luas = ½ × (10 + 14) × 6 = ½ × 24 × 6 = 72 cm²."),
    pg(7, GEO, "Luas persegi",
       "Sebuah ubin berbentuk persegi dengan sisi 9 cm. Luas ubin "
       "tersebut adalah …",
       "81 cm²", ["18 cm²", "36 cm²", "72 cm²"],
       "Luas persegi = sisi × sisi = 9 × 9 = 81 cm²."),
    pg(7, GEO, "Sudut berpelurus",
       "Dua sudut membentuk garis lurus. Jika salah satu sudut besarnya "
       "115°, besar sudut lainnya adalah …",
       "65°", ["55°", "75°", "115°"],
       "Sudut berpelurus berjumlah 180°, jadi sudut lain "
       "= 180° − 115° = 65°."),
    multi(7, GEO, "Sifat jajargenjang",
          "Pilih semua sifat yang dimiliki setiap jajargenjang.",
          ["Sisi-sisi yang berhadapan sama panjang",
           "Sudut-sudut yang berhadapan sama besar",
           "Kedua diagonal saling membagi dua sama panjang"],
          ["Kedua diagonal sama panjang"],
          "Jajargenjang mempunyai sisi berhadapan sama panjang, sudut "
          "berhadapan sama besar, dan diagonal yang saling membagi dua "
          "sama panjang; diagonalnya tidak selalu sama panjang."),
    bs(7, GEO, "Sifat bangun datar",
       "Pilih semua pernyataan yang BENAR tentang bangun datar.",
       ["Semua sudut segitiga sama sisi besarnya 60°",
        "Diameter lingkaran sama dengan dua kali jari-jarinya",
        "Diagonal persegi saling tegak lurus"],
       ["Semua sisi layang-layang sama panjang"],
       "Sudut segitiga sama sisi masing-masing 60°, diameter = 2 × "
       "jari-jari, dan diagonal persegi saling tegak lurus; layang-layang "
       "hanya mempunyai dua pasang sisi berdekatan yang sama panjang."),

    # ================= KELAS 7 — DATA DAN PELUANG (6) =================
    pg(7, DAT, "Mean",
       "Nilai ulangan Dina dalam empat kali ulangan adalah 6, 8, 10, dan "
       "12. Rata-rata nilai Dina adalah …",
       "9", ["8", "9,5", "10"],
       "Rata-rata = (6 + 8 + 10 + 12) : 4 = 36 : 4 = 9."),
    pg(7, DAT, "Median",
       "Median dari data 5, 7, 7, 9, 11 adalah …",
       "7", ["5", "9", "7,8"],
       "Data sudah terurut dan banyaknya ganjil, nilai tengahnya 7."),
    pg(7, DAT, "Modus",
       "Modus dari data pada tabel tersebut adalah …",
       "Sepak bola", ["Basket", "Voli", "Renang"],
       "Sepak bola dipilih 12 siswa, paling banyak dibanding olahraga "
       "lain, jadi modusnya sepak bola.",
       stimulus="Olahraga favorit siswa: Sepak bola 12 siswa, Basket "
                "8 siswa, Voli 7 siswa, Renang 5 siswa."),
    pg(7, DAT, "Peluang sederhana",
       "Sebuah dadu bersisi enam dilempar sekali. Peluang muncul mata "
       "dadu genap adalah …",
       "1/2", ["1/3", "2/3", "1/6"],
       "Mata genap ada 3 (2, 4, 6) dari 6 kemungkinan, jadi peluangnya "
       "3/6 = 1/2."),
    multi(7, DAT, "Ukuran pemusatan data",
          "Data: 4, 6, 6, 10. Pilih semua pernyataan yang benar tentang "
          "data tersebut.",
          ["Modusnya 6", "Mediannya 6", "Jangkauannya 6"],
          ["Mean-nya 6"],
          "Modus data adalah 6, median = (6 + 6) : 2 = 6, jangkauan "
          "= 10 − 4 = 6; sedangkan mean = 26 : 4 = 6,5, bukan 6."),
    bs(7, DAT, "Konsep peluang",
       "Pilih semua pernyataan yang BENAR tentang konsep dasar peluang.",
       ["Peluang kejadian yang pasti terjadi adalah 1",
        "Peluang kejadian yang mustahil terjadi adalah 0",
        "Peluang muncul mata 7 pada dadu bersisi enam adalah 0"],
       ["Peluang suatu kejadian dapat lebih besar dari 1"],
       "Peluang selalu antara 0 dan 1: kejadian pasti berpeluang 1, "
       "kejadian mustahil (termasuk mata 7 pada dadu enam) berpeluang 0."),

    # ================= KELAS 8 — BILANGAN (8) =================
    pg(8, BIL, "Barisan aritmetika",
       "Barisan 3, 7, 11, 15, … Suku ke-10 barisan tersebut adalah …",
       "39", ["35", "40", "43"],
       "Beda barisan 4. Suku ke-10 = 3 + 9 × 4 = 39."),
    pg(8, BIL, "Barisan geometri",
       "Barisan 2, 6, 18, 54, … Suku ke-5 barisan tersebut adalah …",
       "162", ["108", "216", "486"],
       "Rasio barisan 3. Suku ke-5 = 2 × 3⁴ = 2 × 81 = 162."),
    pg(8, BIL, "Pola bilangan",
       "Pola bilangan 1, 3, 6, 10, … Bilangan berikutnya adalah …",
       "15", ["13", "14", "16"],
       "Selisih bertambah 2, 3, 4, berikutnya bertambah 5: 10 + 5 = 15."),
    pg(8, BIL, "Skala",
       "Jarak dua kota pada peta berskala 1 : 50.000 adalah 4 cm. "
       "Jarak sebenarnya kedua kota itu adalah …",
       "2 km", ["0,2 km", "20 km", "200 km"],
       "Jarak sebenarnya = 4 × 50.000 cm = 200.000 cm = 2 km."),
    pg(8, BIL, "Persen perubahan",
       "Harga sebuah barang naik dari Rp80.000,00 menjadi Rp100.000,00. "
       "Persentase kenaikannya adalah …",
       "25%", ["20%", "80%", "125%"],
       "Kenaikan Rp20.000,00 dari harga awal Rp80.000,00, jadi "
       "20.000 : 80.000 × 100% = 25%."),
    multi(8, BIL, "Bilangan prima",
          "Pilih semua bilangan yang merupakan bilangan prima.",
          ["17", "19", "23"], ["21"],
          "17, 19, dan 23 hanya mempunyai faktor 1 dan dirinya sendiri; "
          "21 = 3 × 7 bukan bilangan prima."),
    multi(8, BIL, "Faktor bilangan",
          "Pilih semua bilangan yang merupakan faktor dari 36.",
          ["9", "12", "18"], ["24"],
          "36 habis dibagi 9, 12, dan 18; 36 tidak habis dibagi 24."),
    bs(8, BIL, "Pangkat dan akar",
       "Pilih semua pernyataan yang BENAR tentang pangkat dan akar.",
       ["2³ = 8", "√49 = 7", "1/2 = 0,5"],
       ["(−3)² = −9"],
       "2³ = 8, √49 = 7, dan 1/2 = 0,5 benar; sedangkan (−3)² = 9, "
       "bukan −9."),

    # ================= KELAS 8 — ALJABAR (8) =================
    pg(8, ALJ, "Nilai fungsi",
       "Diketahui f(x) = 2x − 3. Nilai f(5) adalah …",
       "7", ["5", "10", "13"],
       "f(5) = 2 × 5 − 3 = 7."),
    pg(8, ALJ, "Gradien garis",
       "Gradien garis yang melalui titik (0, 2) dan (3, 8) adalah …",
       "2", ["1/2", "3", "6"],
       "Gradien = (8 − 2) : (3 − 0) = 6 : 3 = 2."),
    pg(8, ALJ, "SPLDV",
       "Jika x + y = 10 dan x − y = 2, nilai x adalah …",
       "6", ["4", "5", "8"],
       "Jumlahkan kedua persamaan: 2x = 12, sehingga x = 6."),
    pg(8, ALJ, "Model SPLDV",
       "Harga 2 pensil dan 1 buku adalah Rp13.000,00, sedangkan harga "
       "1 pensil dan 1 buku adalah Rp9.000,00. Harga satu pensil "
       "adalah …",
       "Rp4.000,00",
       ["Rp3.000,00", "Rp5.000,00", "Rp9.000,00"],
       "Selisih kedua pembelian adalah 1 pensil: 13.000 − 9.000 "
       "= Rp4.000,00."),
    pg(8, ALJ, "Fungsi linear",
       "Diketahui f(x) = 3x + 1. Jika f(x) = 16, nilai x adalah …",
       "5", ["4", "6", "17/3"],
       "3x + 1 = 16, maka 3x = 15 dan x = 5."),
    multi(8, ALJ, "Penyelesaian persamaan linear dua variabel",
          "Pilih semua pasangan (x, y) yang memenuhi x + y = 7.",
          ["(3, 4)", "(2, 5)"], ["(1, 7)", "(4, 4)"],
          "3 + 4 = 7 dan 2 + 5 = 7; sedangkan 1 + 7 = 8 dan 4 + 4 = 8."),
    bs(8, ALJ, "Relasi dan fungsi",
       "Pilih semua pernyataan yang BENAR tentang fungsi dan garis lurus.",
       ["Setiap anggota domain fungsi mempunyai tepat satu pasangan",
        "Jika f(x) = x², maka f(−2) = 4",
        "Titik (1, 3) terletak pada garis y = 2x + 1"],
       ["Gradien garis y = −2x + 5 adalah 5"],
       "Definisi fungsi, f(−2) = (−2)² = 4, dan 3 = 2(1) + 1 benar; "
       "gradien y = −2x + 5 adalah −2, bukan 5."),
    bs(8, ALJ, "SPLDV",
       "Diketahui x = 2 dan y = 3. Pilih semua pernyataan yang BENAR.",
       ["x + y = 5", "2x − y = 1", "xy = 6"],
       ["x − y = 1"],
       "2 + 3 = 5, 2(2) − 3 = 1, dan 2 × 3 = 6 benar; sedangkan "
       "x − y = −1, bukan 1."),

    # ================= KELAS 8 — GEOMETRI DAN PENGUKURAN (8) =================
    pg(8, GEO, "Teorema Pythagoras",
       "Sebuah segitiga siku-siku mempunyai sisi siku-siku 6 cm dan "
       "8 cm. Panjang sisi miringnya adalah …",
       "10 cm", ["12 cm", "14 cm", "100 cm"],
       "Sisi miring = √(6² + 8²) = √(36 + 64) = √100 = 10 cm."),
    pg(8, GEO, "Keliling lingkaran",
       "Sebuah lingkaran berjari-jari 7 cm. Kelilingnya adalah … "
       "(gunakan π = 22/7)",
       "44 cm", ["22 cm", "154 cm", "308 cm"],
       "Keliling = 2πr = 2 × 22/7 × 7 = 44 cm."),
    pg(8, GEO, "Luas lingkaran",
       "Sebuah lingkaran berjari-jari 10 cm. Luasnya adalah … "
       "(gunakan π = 3,14)",
       "314 cm²", ["62,8 cm²", "31,4 cm²", "628 cm²"],
       "Luas = πr² = 3,14 × 10² = 314 cm²."),
    pg(8, GEO, "Volume kubus",
       "Sebuah kubus mempunyai rusuk 5 cm. Volumenya adalah …",
       "125 cm³", ["25 cm³", "75 cm³", "150 cm³"],
       "Volume kubus = 5³ = 125 cm³."),
    pg(8, GEO, "Volume balok",
       "Sebuah balok berukuran 8 cm × 5 cm × 4 cm. Volumenya adalah …",
       "160 cm³", ["80 cm³", "120 cm³", "320 cm³"],
       "Volume balok = 8 × 5 × 4 = 160 cm³."),
    pg(8, GEO, "Luas permukaan kubus",
       "Luas permukaan kubus dengan rusuk 4 cm adalah …",
       "96 cm²", ["64 cm²", "48 cm²", "16 cm²"],
       "Luas permukaan = 6 × 4² = 6 × 16 = 96 cm²."),
    multi(8, GEO, "Tripel Pythagoras",
          "Pilih semua kelompok tiga bilangan yang merupakan tripel "
          "Pythagoras.",
          ["3, 4, 5", "5, 12, 13", "8, 15, 17"], ["6, 8, 11"],
          "3² + 4² = 5², 5² + 12² = 13², dan 8² + 15² = 17²; sedangkan "
          "6² + 8² = 100 ≠ 11²."),
    bs(8, GEO, "Lingkaran dan bangun ruang",
       "Pilih semua pernyataan yang BENAR tentang lingkaran dan bangun ruang.",
       ["Sudut pusat besarnya dua kali sudut keliling yang menghadap "
        "busur yang sama",
        "Diameter adalah tali busur terpanjang pada lingkaran",
        "Volume tabung adalah πr²t"],
       ["Luas selimut kerucut adalah πr²"],
       "Ketiga pernyataan pertama benar; luas selimut kerucut adalah "
       "πrs (s = garis pelukis), bukan πr²."),

    # ================= KELAS 8 — DATA DAN PELUANG (6) =================
    pg(8, DAT, "Mean data berkelompok sederhana",
       "Rata-rata nilai pada tabel tersebut adalah …",
       "7,3", ["7,5", "8,0", "8,2"],
       "Jumlah nilai = 6×2 + 7×3 + 8×5 = 12 + 21 + 40 = 73 dan banyak "
       "siswa 2 + 3 + 5 = 10, jadi rata-ratanya 73 : 10 = 7,3.",
       stimulus="Nilai dan frekuensi: nilai 6 sebanyak 2 siswa, nilai 7 "
                "sebanyak 3 siswa, nilai 8 sebanyak 5 siswa."),
    pg(8, DAT, "Median data genap",
       "Median dari data 4, 6, 8, 10 adalah …",
       "7", ["6", "8", "28"],
       "Dua nilai tengah 6 dan 8, median = (6 + 8) : 2 = 7."),
    pg(8, DAT, "Peluang dua koin",
       "Dua koin dilempar bersamaan sekali. Peluang keduanya muncul "
       "sisi angka adalah …",
       "1/4", ["1/2", "3/4", "1/3"],
       "Ruang sampel 4 hasil (AA, AG, GA, GG), yang keduanya angka "
       "hanya 1, jadi peluangnya 1/4."),
    pg(8, DAT, "Peluang pengambilan",
       "Dalam kantong terdapat 3 kelereng merah dan 5 kelereng biru. "
       "Satu kelereng diambil acak. Peluang terambil kelereng merah "
       "adalah …",
       "3/8", ["5/8", "3/5", "1/3"],
       "Ada 3 kelereng merah dari total 8 kelereng, jadi peluangnya 3/8."),
    multi(8, DAT, "Statistika",
          "Data: 5, 5, 7, 9, 9. Pilih semua pernyataan yang benar "
          "tentang data tersebut.",
          ["Mean-nya 7", "Mediannya 7", "Jangkauannya 4"],
          ["Modus tunggalnya 7"],
          "Mean = 35 : 5 = 7, median (nilai tengah) 7, jangkauan "
          "9 − 5 = 4; modusnya ada dua, yaitu 5 dan 9, bukan 7."),
    bs(8, DAT, "Peluang",
       "Pilih semua pernyataan yang BENAR tentang peluang komplemen dan dadu.",
       ["Peluang bukan A sama dengan 1 dikurangi peluang A",
        "Peluang muncul mata dadu kurang dari 3 adalah 1/3",
        "Peluang jumlah mata dua dadu sama dengan 12 adalah 1/36"],
       ["Peluang kejadian mustahil adalah 1"],
       "Peluang komplemen, mata kurang dari 3 ada 2 dari 6 (1/3), dan "
       "jumlah 12 hanya dari (6,6) yaitu 1/36 benar; kejadian mustahil "
       "berpeluang 0, bukan 1."),

    # ================= KELAS 9 — BILANGAN (8) =================
    pg(9, BIL, "Perpangkatan",
       "Hasil dari 2³ × 2⁴ adalah …",
       "128", ["64", "32", "4096"],
       "2³ × 2⁴ = 2⁷ = 128."),
    pg(9, BIL, "Bentuk akar",
       "Bentuk sederhana dari √72 adalah …",
       "6√2", ["3√8", "8√3", "36√2"],
       "√72 = √(36 × 2) = 6√2."),
    pg(9, BIL, "Notasi ilmiah",
       "Bentuk notasi ilmiah dari 0,00045 adalah …",
       "4,5 × 10⁻⁴",
       ["4,5 × 10⁻³", "45 × 10⁻⁵", "4,5 × 10⁴"],
       "0,00045 = 4,5 × 0,0001 = 4,5 × 10⁻⁴."),
    pg(9, BIL, "Pangkat negatif",
       "Nilai dari 3⁻² adalah …",
       "1/9", ["−9", "−6", "9"],
       "3⁻² = 1/3² = 1/9."),
    pg(9, BIL, "Operasi bentuk akar",
       "Hasil dari 3√5 + 2√5 adalah …",
       "5√5", ["5√10", "6√5", "√50"],
       "Suku sejenis: (3 + 2)√5 = 5√5."),
    multi(9, BIL, "Perpangkatan",
          "Pilih semua bentuk yang nilainya sama dengan 16.",
          ["4²", "2⁴", "(−2)⁴"], ["2⁻⁴"],
          "4² = 16, 2⁴ = 16, dan (−2)⁴ = 16; sedangkan 2⁻⁴ = 1/16."),
    multi(9, BIL, "Bilangan irasional",
          "Pilih semua bilangan yang merupakan bilangan irasional.",
          ["√2", "π", "√5"], ["0,75"],
          "√2, π, dan √5 tidak dapat dinyatakan sebagai pecahan dua "
          "bilangan bulat; 0,75 = 3/4 adalah bilangan rasional."),
    bs(9, BIL, "Pangkat dan notasi ilmiah",
       "Pilih semua pernyataan yang BENAR tentang pangkat dan notasi ilmiah.",
       ["10⁰ = 1", "√((−5)²) = 5", "5,2 × 10³ = 5.200"],
       ["2³ + 2³ = 2⁶"],
       "Pangkat nol bernilai 1, √((−5)²) = √25 = 5, dan 5,2 × 10³ "
       "= 5.200 benar; 2³ + 2³ = 16, bukan 2⁶ = 64."),

    # ================= KELAS 9 — ALJABAR (8) =================
    pg(9, ALJ, "Persamaan kuadrat",
       "Akar terbesar dari persamaan x² − 5x + 6 = 0 adalah …",
       "3", ["2", "5", "6"],
       "x² − 5x + 6 = (x − 2)(x − 3), akarnya 2 dan 3, terbesar 3."),
    pg(9, ALJ, "Sumbu simetri fungsi kuadrat",
       "Sumbu simetri grafik fungsi f(x) = x² − 4x + 3 adalah …",
       "x = 2", ["x = −2", "x = 4", "x = 1"],
       "Sumbu simetri x = −b/(2a) = 4/2 = 2."),
    pg(9, ALJ, "Nilai minimum fungsi kuadrat",
       "Nilai minimum fungsi f(x) = x² − 4x + 3 adalah …",
       "−1", ["1", "2", "3"],
       "Minimum dicapai di x = 2: f(2) = 4 − 8 + 3 = −1."),
    pg(9, ALJ, "Diskriminan",
       "Diskriminan persamaan x² + 2x + 1 = 0 adalah …",
       "0", ["4", "8", "−4"],
       "D = b² − 4ac = 2² − 4(1)(1) = 4 − 4 = 0."),
    pg(9, ALJ, "Pemfaktoran",
       "Faktor dari x² − 9 adalah …",
       "(x − 3)(x + 3)",
       ["(x − 9)(x + 1)", "(x − 3)(x − 3)", "(x + 9)(x − 1)"],
       "Selisih dua kuadrat: x² − 9 = x² − 3² = (x − 3)(x + 3)."),
    multi(9, ALJ, "Akar persamaan kuadrat",
          "Pilih semua akar dari persamaan x² − x − 12 = 0.",
          ["x = 4", "x = −3"], ["x = 3", "x = −4"],
          "x² − x − 12 = (x − 4)(x + 3), jadi akarnya x = 4 dan x = −3."),
    bs(9, ALJ, "Fungsi kuadrat",
       "Pilih semua pernyataan yang BENAR tentang fungsi kuadrat.",
       ["Grafik y = x² terbuka ke atas",
        "Grafik y = x² − 1 memotong sumbu x di (1, 0) dan (−1, 0)",
        "Grafik y = 2x² lebih sempit daripada grafik y = x²"],
       ["Persamaan kuadrat dengan diskriminan negatif mempunyai dua "
        "akar real berbeda"],
       "Koefisien x² positif membuat grafik terbuka ke atas, akar "
       "x² − 1 = 0 adalah ±1, dan koefisien lebih besar membuat grafik "
       "lebih sempit; diskriminan negatif berarti tidak ada akar real."),
    bs(9, ALJ, "Fungsi kuadrat",
       "Diketahui f(x) = x². Pilih semua pernyataan yang BENAR.",
       ["f(3) = 9", "f(0) = 0", "Sumbu simetri grafiknya adalah x = 0"],
       ["f(−3) = −9"],
       "f(3) = 9, f(0) = 0, dan sumbu simetrinya sumbu y (x = 0) benar; "
       "f(−3) = (−3)² = 9, bukan −9."),

    # ================= KELAS 9 — GEOMETRI DAN PENGUKURAN (8) =================
    pg(9, GEO, "Kesebangunan",
       "Dua segitiga sebangun dengan perbandingan sisi bersesuaian "
       "2 : 3. Jika sisi segitiga kecil 8 cm, sisi bersesuaian pada "
       "segitiga besar adalah …",
       "12 cm", ["10 cm", "16 cm", "24 cm"],
       "Sisi besar = 8 × 3/2 = 12 cm."),
    pg(9, GEO, "Translasi",
       "Titik (2, 3) ditranslasikan oleh (4, −1). Bayangannya adalah …",
       "(6, 2)", ["(6, 4)", "(−2, 4)", "(2, 2)"],
       "Bayangan = (2 + 4, 3 + (−1)) = (6, 2)."),
    pg(9, GEO, "Refleksi",
       "Bayangan titik (3, −5) setelah dicerminkan terhadap sumbu x "
       "adalah …",
       "(3, 5)", ["(−3, −5)", "(−3, 5)", "(5, 3)"],
       "Pencerminan terhadap sumbu x mengubah tanda ordinat: "
       "(3, −5) menjadi (3, 5)."),
    pg(9, GEO, "Rotasi",
       "Titik (2, 1) dirotasikan 90° berlawanan arah jarum jam dengan "
       "pusat O(0, 0). Bayangannya adalah …",
       "(−1, 2)", ["(1, −2)", "(−2, −1)", "(1, 2)"],
       "Rotasi 90° berlawanan jarum jam: (x, y) menjadi (−y, x), jadi "
       "(2, 1) menjadi (−1, 2)."),
    pg(9, GEO, "Volume bola",
       "Volume bola berjari-jari 3 cm adalah …",
       "36π cm³", ["12π cm³", "27π cm³", "108π cm³"],
       "Volume bola = 4/3 πr³ = 4/3 π × 27 = 36π cm³."),
    pg(9, GEO, "Volume gabungan",
       "Sebuah bangun terdiri dari balok 10 cm × 6 cm × 5 cm dan kubus "
       "dengan rusuk 5 cm yang menempel di atasnya. Volume gabungan "
       "bangun tersebut adalah …",
       "425 cm³", ["300 cm³", "375 cm³", "550 cm³"],
       "Volume balok = 10 × 6 × 5 = 300 cm³, volume kubus = 125 cm³, "
       "total 425 cm³."),
    multi(9, GEO, "Transformasi geometri",
          "Pilih semua transformasi yang mempertahankan bentuk dan ukuran "
          "bangun (menghasilkan bangun yang kongruen).",
          ["Translasi", "Refleksi", "Rotasi"],
          ["Dilatasi dengan faktor skala 2"],
          "Translasi, refleksi, dan rotasi adalah transformasi kaku yang "
          "mempertahankan ukuran; dilatasi skala 2 mengubah ukuran bangun."),
    bs(9, GEO, "Kesebangunan",
       "Pilih semua pernyataan yang BENAR tentang kesebangunan.",
       ["Sudut-sudut bersesuaian pada bangun sebangun sama besar",
        "Sisi-sisi bersesuaian pada bangun sebangun sebanding",
        "Semua segitiga sama sisi sebangun satu sama lain"],
       ["Dua persegi panjang selalu sebangun"],
       "Bangun sebangun mempunyai sudut bersesuaian sama besar dan sisi "
       "bersesuaian sebanding, dan semua segitiga sama sisi sebangun; "
       "dua persegi panjang belum tentu sebangun karena perbandingan "
       "sisinya dapat berbeda."),

    # ================= KELAS 9 — DATA DAN PELUANG (6) =================
    pg(9, DAT, "Kuartil",
       "Data terurut: 3, 5, 7, 9, 11, 13, 15. Kuartil bawah (Q1) data "
       "tersebut adalah …",
       "5", ["3", "7", "9"],
       "Median data adalah 9. Data di bawah median: 3, 5, 7, nilai "
       "tengahnya 5, jadi Q1 = 5."),
    pg(9, DAT, "Mean gabungan",
       "Kelas A berisi 20 siswa dengan rata-rata nilai 75, kelas B "
       "berisi 30 siswa dengan rata-rata 80. Rata-rata gabungan kedua "
       "kelas adalah …",
       "78", ["77,5", "77", "79"],
       "Rata-rata gabungan = (20×75 + 30×80) : 50 = (1.500 + 2.400) : 50 "
       "= 3.900 : 50 = 78."),
    pg(9, DAT, "Peluang dua dadu",
       "Dua dadu dilempar bersamaan sekali. Peluang jumlah mata kedua "
       "dadu sama dengan 7 adalah …",
       "1/6", ["1/36", "7/36", "5/36"],
       "Pasangan berjumlah 7 ada 6: (1,6), (2,5), (3,4), (4,3), (5,2), "
       "(6,1), dari 36 kemungkinan, jadi peluangnya 6/36 = 1/6."),
    pg(9, DAT, "Peluang tanpa pengembalian",
       "Dalam kantong terdapat 4 kelereng merah dan 6 kelereng putih. "
       "Dua kelereng diambil satu per satu tanpa pengembalian. Peluang "
       "keduanya merah adalah …",
       "2/15", ["4/25", "2/5", "1/5"],
       "Peluang = 4/10 × 3/9 = 12/90 = 2/15."),
    multi(9, DAT, "Statistika",
          "Data: 2, 4, 6, 8, 10. Pilih semua pernyataan yang benar "
          "tentang data tersebut.",
          ["Mean-nya 6", "Mediannya 6", "Jangkauannya 8"],
          ["Modusnya 6"],
          "Mean = 30 : 5 = 6, median (nilai tengah) 6, jangkauan "
          "10 − 2 = 8; data tidak mempunyai modus karena semua nilai "
          "muncul sekali."),
    bs(9, DAT, "Peluang dan statistika",
       "Pilih semua pernyataan yang BENAR tentang peluang dan median.",
       ["Peluang komplemen suatu kejadian adalah 1 dikurangi peluang "
        "kejadian itu",
        "Frekuensi harapan sama dengan banyak percobaan dikali peluang "
        "kejadian",
        "Untuk dua kejadian saling lepas, peluang A atau B sama dengan "
        "peluang A ditambah peluang B"],
       ["Median selalu merupakan salah satu nilai dalam data"],
       "Ketiga pernyataan peluang benar; median data berbanyak genap "
       "adalah rata-rata dua nilai tengah sehingga belum tentu termasuk "
       "nilai dalam data."),
]
