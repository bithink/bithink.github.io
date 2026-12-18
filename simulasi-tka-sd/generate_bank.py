#!/usr/bin/env python3
"""Bank soal orisinal Simulasi TKA SD kelas 4,5,6 — 30 soal/kelas.
Kuota per kelas: Bilangan 12, Geometri & Pengukuran 12, Data 6.
Bentuk: pilihan ganda 20, Benar/Salah kompleks 5, jawaban lebih dari satu 5.
Mengikuti CP BSKAP 046/2025 (Fase B akhir & Fase C) dan kerangka TKA SD
047/H/AN/2025. Semua soal orisinal."""
import json, math, random
from fractions import Fraction

rng = random.Random(20261218)
items = []

def fmt(n):
    if isinstance(n, float) and n == int(n): n = int(n)
    s = f"{n:,}".replace(",", ".") if isinstance(n, int) else str(n).replace(".", ",")
    return s

def pg(grade, element, topic, stem, correct, distractors, expl):
    opts = [correct] + distractors
    assert len(set(map(str, opts))) == 4, (stem, opts)
    rng.shuffle(opts)
    items.append(dict(grade=grade, element=element, topic=topic, type="pg",
                      stem=stem, options=[str(o) for o in opts],
                      answer=[opts.index(correct)], explanation=expl))

def bs(grade, element, topic, stem, statements, expl):
    # statements: list of (text, bool)
    items.append(dict(grade=grade, element=element, topic=topic, type="bs",
                      stem=stem, options=[s for s, _ in statements],
                      answer=[i for i, (_, v) in enumerate(statements) if v],
                      explanation=expl))

def multi(grade, element, topic, stem, options, correct_idx, expl):
    items.append(dict(grade=grade, element=element, topic=topic, type="multi",
                      stem=stem, options=options, answer=sorted(correct_idx),
                      explanation=expl))

B, G, D = "Bilangan", "Geometri dan Pengukuran", "Data"

# ---------------- KELAS 4 ----------------
g = 4
a, b, c = 4, 15, 6
pg(g,B,"Operasi hitung",f"Ibu membeli {a} pak buku tulis. Setiap pak berisi {b} buku. Buku itu dibagikan sama banyak kepada {c*2} anak. Berapa buku diterima setiap anak?",
   a*b//(c*2),[a*b//(c*2)+1,a*b//(c*2)-1,a*b//(c*2)+3],f"{a} × {b} = {a*b}; {a*b} : {c*2} = {a*b//(c*2)}.")
pg(g,B,"Nilai tempat","Angka 7 pada bilangan 7.482 menempati nilai tempat …",
   "ribuan",["ratusan","puluhan","satuan"],"7.482 = 7 ribuan + 4 ratusan + 8 puluhan + 2 satuan.")
pg(g,B,"Pecahan senilai","Pecahan yang senilai dengan 2/3 adalah …",
   "4/6",["3/6","2/6","5/6"],"2/3 dikali pembilang dan penyebut dengan 2 menjadi 4/6.")
pg(g,B,"Membandingkan pecahan","Urutan pecahan dari yang terkecil adalah …",
   "1/4, 2/4, 3/4",["3/4, 2/4, 1/4","2/4, 1/4, 3/4","1/4, 3/4, 2/4"],
   "Penyebut sama, bandingkan pembilangnya: 1 < 2 < 3.")
pg(g,B,"Kelipatan dan faktor","Faktor dari 24 adalah …",
   "1, 2, 3, 4, 6, 8, 12, 24",["1, 2, 3, 4, 6, 8, 24","2, 3, 4, 6, 8, 12","1, 2, 4, 6, 12, 24"],
   "Semua bilangan yang membagi habis 24.")
pg(g,B,"Pola bilangan","Pola bilangan 3, 6, 12, 24, … Bilangan berikutnya adalah …",
   48,[30,36,42],"Setiap bilangan dikali 2: 24 × 2 = 48.")
pg(g,B,"Nilai belum diketahui","Nilai □ pada kalimat □ + 37 = 85 adalah …",
   48,[52,42,122],"□ = 85 − 37 = 48.")
pg(g,B,"Uang","Harga sebuah pensil Rp2.500. Rani membayar 4 pensil dengan uang Rp20.000. Kembalian yang diterima Rani adalah …",
   "Rp10.000",["Rp7.500","Rp12.500","Rp15.000"],"4 × Rp2.500 = Rp10.000; kembalian Rp20.000 − Rp10.000 = Rp10.000.")
pg(g,B,"Desimal dan persen","Pecahan 1/2 dinyatakan dalam persen adalah …",
   "50%",["25%","20%","5%"],"1/2 = 50/100 = 50%.")
bs(g,B,"Operasi hitung","Perhatikan pernyataan berikut. Tentukan Benar atau Salah untuk setiap pernyataan.",
   [("6 × 8 = 48",True),("72 : 9 = 7",False),("15 + 27 = 42",True),("100 − 36 = 64",True)],
   "72 : 9 = 8, pernyataan lain benar.")
multi(g,B,"Kelipatan","Pilih semua bilangan yang merupakan kelipatan 6.",
      ["12","18","20","30","42"],[0,1,3,4],"Kelipatan 6: 6, 12, 18, 24, 30, 36, 42, …")
multi(g,B,"Pecahan","Pilih semua pecahan yang lebih besar dari 1/2.",
      ["2/3","1/4","3/5","2/5","4/7"],[0,2,4],"2/3, 3/5, dan 4/7 lebih besar dari 1/2; 1/4 dan 2/5 lebih kecil.")

pg(g,G,"Keliling bangun datar","Sebuah persegi panjang berukuran 12 cm × 7 cm. Kelilingnya adalah …",
   "38 cm",["19 cm","84 cm","26 cm"],"Keliling = 2 × (12 + 7) = 38 cm.")
pg(g,G,"Luas bangun datar","Luas persegi dengan sisi 9 cm adalah …",
   "81 cm²",["36 cm²","18 cm²","72 cm²"],"Luas persegi = 9 × 9 = 81 cm².")
pg(g,G,"Satuan panjang","Panjang pita 2 m 35 cm sama dengan … cm.",
   235,[2035,253,20035],"2 m = 200 cm; 200 + 35 = 235 cm.")
pg(g,G,"Satuan berat","Berat sebuah semangka 3 kg 400 g sama dengan … g.",
   3400,[3040,340,30040],"3 kg = 3.000 g; 3.000 + 400 = 3.400 g.")
pg(g,G,"Durasi waktu","Latihan dimulai pukul 15.30 dan selesai pukul 16.15. Lama latihan adalah …",
   "45 menit",["30 menit","75 menit","1 jam 15 menit"],"Dari 15.30 ke 16.15 adalah 45 menit.")
pg(g,G,"Ciri bangun datar","Bangun datar yang mempunyai 3 sisi dan 3 titik sudut adalah …",
   "segitiga",["persegi","trapesium","segilima"],"Segitiga mempunyai 3 sisi dan 3 titik sudut.")
pg(g,G,"Sudut","Sudut yang besarnya tepat 90° disebut sudut …",
   "siku-siku",["lancip","tumpul","lurus"],"Sudut 90° adalah sudut siku-siku.")
pg(g,G,"Komposisi bangun","Sebuah persegi panjang 8 cm × 4 cm dipotong menjadi dua persegi sama besar. Panjang sisi setiap persegi adalah …",
   "4 cm",["5 cm","10 cm","2 cm"],"Panjang 8 cm terbagi dua menjadi 4 cm, sama dengan lebarnya, jadi setiap potongan persegi bersisi 4 cm.")
bs(g,G,"Ciri bangun datar","Perhatikan pernyataan tentang bangun datar berikut. Tentukan Benar atau Salah.",
   [("Persegi mempunyai 4 sisi sama panjang",True),("Segitiga mempunyai 4 titik sudut",False),
    ("Persegi panjang mempunyai 4 sudut siku-siku",True),("Trapesium selalu mempunyai 5 sisi",False)],
   "Segitiga mempunyai 3 titik sudut dan trapesium 4 sisi.")
bs(g,G,"Pengukuran","Perhatikan pernyataan berikut. Tentukan Benar atau Salah.",
   [("1 m = 100 cm",True),("1 kg = 100 g",False),("1 jam = 60 menit",True),("500 cm = 5 m",True)],
   "1 kg = 1.000 g, pernyataan lain benar.")
multi(g,G,"Bangun datar","Pilih semua bangun datar yang mempunyai 4 sisi.",
      ["persegi","segitiga","trapesium","jajar genjang","segilima"],[0,2,3],
      "Persegi, trapesium, dan jajar genjang bersisi empat.")
multi(g,G,"Keliling dan luas","Sebuah kebun persegi panjang 8 m × 5 m. Pilih semua pernyataan yang benar.",
      ["Keliling kebun 26 m","Luas kebun 40 m²","Keliling kebun 40 m","Luas kebun 26 m²"],[0,1],
      "Keliling = 2 × (8+5) = 26 m; luas = 8 × 5 = 40 m².")

pg(g,D,"Piktogram","Piktogram menunjukkan 1 gambar buku mewakili 4 siswa. Kelas A mempunyai 7 gambar. Banyak siswa kelas A adalah …",
   28,[11,24,32],"7 × 4 = 28 siswa.")
bs(g,D,"Diagram batang","Diagram batang penjualan es: Senin 20, Selasa 35, Rabu 25, Kamis 40. Tentukan Benar atau Salah.",
   [("Penjualan terbanyak hari Kamis",True),("Penjualan Selasa lebih sedikit dari Rabu",False),
    ("Total penjualan 120 es",True),("Selisih Kamis dan Senin 20 es",True)],
   "Total 20+35+25+40 = 120; Selasa 35 lebih banyak dari Rabu 25.")
pg(g,D,"Tabel data","Tabel warna favorit: merah 12, biru 18, hijau 9, kuning 15. Selisih pemilih biru dan hijau adalah …",
   9,[6,27,3],"18 − 9 = 9.")
pg(g,D,"Diagram batang","Data tinggi tanaman (cm): minggu 1 = 5, minggu 2 = 9, minggu 3 = 14, minggu 4 = 20. Pertumbuhan terbesar terjadi antara …",
   "minggu 3 dan 4",["minggu 1 dan 2","minggu 2 dan 3","minggu 1 dan 4"],
   "Pertumbuhan: 4, 5, lalu 6 cm; terbesar antara minggu 3 dan 4.")
bs(g,D,"Membaca data","Data buah di kantin: apel 24, jeruk 18, pisang 30, mangga 12. Tentukan Benar atau Salah.",
   [("Buah terbanyak adalah pisang",True),("Apel lebih sedikit daripada jeruk",False),
    ("Jumlah semua buah 84",True),("Selisih pisang dan mangga 18",True)],
   "24+18+30+12 = 84; apel 24 lebih banyak dari jeruk 18.")
multi(g,D,"Menggunakan data","Data nilai ulangan: 70 ada 5 siswa, 80 ada 8 siswa, 90 ada 7 siswa, 100 ada 3 siswa. Pilih semua pernyataan yang benar.",
      ["Jumlah siswa 23","Nilai terbanyak diperoleh 8 siswa","Siswa bernilai 90 lebih banyak daripada bernilai 80","Siswa bernilai 100 paling sedikit"],
      [0,1,3],"Total 5+8+7+3 = 23; 90 (7 siswa) lebih sedikit dari 80 (8 siswa).")

# ---------------- KELAS 5 ----------------
g = 5
pg(g,B,"KPK","Lampu A berkedip tiap 6 detik, lampu B tiap 8 detik. Keduanya berkedip bersama pada detik ke-0. Kapan keduanya berkedip bersama lagi pertama kali?",
   "24 detik",["14 detik","48 detik","2 detik"],"KPK(6, 8) = 24.")
pg(g,B,"FPB","Ibu mempunyai 36 permen dan 24 cokelat. Keduanya dibagikan sama banyak ke dalam paket terbanyak tanpa sisa. Banyak paket yang dibuat adalah …",
   12,[6,8,18],"FPB(36, 24) = 12.")
pg(g,B,"Operasi pecahan","Hasil 3/4 + 1/6 adalah …",
   "11/12",["4/10","5/12","10/12"],"3/4 = 9/12 dan 1/6 = 2/12; jumlahnya 11/12.")
pg(g,B,"Pecahan campuran","Hasil 2 1/3 − 5/6 adalah …",
   "1 1/2",["1 1/3","2 1/2","1 5/6"],"2 1/3 = 14/6; 14/6 − 5/6 = 9/6 = 1 1/2.")
pg(g,B,"Kali pecahan","Hasil 3/5 × 10 adalah …",
   6,[3,5,15],"3/5 × 10 = 30/5 = 6.")
pg(g,B,"Desimal","Urutan bilangan desimal dari yang terbesar adalah …",
   "0,9; 0,75; 0,7; 0,65",["0,65; 0,7; 0,75; 0,9","0,9; 0,7; 0,75; 0,65","0,75; 0,9; 0,7; 0,65"],
   "0,9 > 0,75 > 0,7 > 0,65.")
pg(g,B,"Uang dan operasi campuran","Sebuah toko menjual 25 kotak pensil seharga Rp18.000 per kotak. Uang yang diterima toko adalah …",
   "Rp450.000",["Rp425.000","Rp475.000","Rp540.000"],"25 × Rp18.000 = Rp450.000.")
pg(g,B,"Rasio satuan","Resep untuk 4 porsi memerlukan 200 g tepung. Tepung yang diperlukan untuk 10 porsi adalah …",
   "500 g",["400 g","800 g","250 g"],"Per porsi 50 g; 10 × 50 = 500 g.")
pg(g,B,"Pola bilangan","Pola bilangan 2, 6, 18, 54, … Bilangan berikutnya adalah …",
   162,[108,72,216],"Setiap bilangan dikali 3: 54 × 3 = 162.")
bs(g,B,"Pecahan dan desimal","Perhatikan pernyataan berikut. Tentukan Benar atau Salah.",
   [("1/2 = 0,5",True),("3/4 = 0,34",False),("0,25 = 25%",True),("2/5 lebih besar dari 1/2",False)],
   "3/4 = 0,75 dan 2/5 = 0,4 lebih kecil dari 0,5.")
multi(g,B,"Faktor persekutuan","Pilih semua faktor persekutuan dari 18 dan 24.",
      ["2","3","4","6","9"],[0,1,3],"Faktor bersama 18 dan 24: 1, 2, 3, 6.")
multi(g,B,"Kelipatan persekutuan","Pilih semua kelipatan persekutuan dari 4 dan 6 yang kurang dari 40.",
      ["12","18","24","36","30"],[0,2,3],"Kelipatan bersama 4 dan 6 adalah kelipatan 12: 12, 24, 36.")

pg(g,G,"Luas gabungan","Sebuah taman berbentuk gabungan persegi panjang 10 m × 6 m dan segitiga beralas 6 m tinggi 4 m di salah satu sisinya. Luas taman adalah …",
   "72 m²",["60 m²","84 m²","66 m²"],"60 + (6 × 4 : 2) = 60 + 12 = 72 m².")
pg(g,G,"Luas segitiga","Sebuah segitiga beralas 14 cm dan tinggi 9 cm. Luasnya adalah …",
   "63 cm²",["126 cm²","23 cm²","46 cm²"],"Luas = 14 × 9 : 2 = 63 cm².")
pg(g,G,"Volume kubus","Sebuah kubus mempunyai rusuk 7 cm. Volumenya adalah …",
   "343 cm³",["49 cm³","294 cm³","21 cm³"],"Volume kubus = 7 × 7 × 7 = 343 cm³.")
pg(g,G,"Volume balok","Sebuah balok berukuran 9 cm × 5 cm × 4 cm. Volumenya adalah …",
   "180 cm³",["90 cm³","140 cm³","200 cm³"],"9 × 5 × 4 = 180 cm³.")
pg(g,G,"Sudut","Dua sudut saling berpelurus. Salah satu sudut besarnya 65°. Besar sudut lainnya adalah …",
   "115°",["25°","125°","95°"],"180° − 65° = 115°.")
pg(g,G,"Visualisasi spasial","Sebuah balok diletakkan di meja. Tampak atas balok itu berbentuk …",
   "persegi panjang",["segitiga","lingkaran","trapesium"],"Tampak atas balok adalah persegi panjang (panjang × lebar).")
pg(g,G,"Peta berpetak","Pada peta berpetak, sekolah berada 3 petak ke kanan dan 2 petak ke atas dari rumah. Jika 1 petak = 100 m, jarak mendatar sekolah dari rumah adalah …",
   "300 m",["200 m","500 m","100 m"],"3 petak × 100 m = 300 m mendatar.")
pg(g,G,"Durasi waktu","Sebuah film mulai pukul 13.45 dan berdurasi 1 jam 50 menit. Film selesai pukul …",
   "15.35",["15.15","14.95","16.35"],"13.45 + 1 jam 50 menit = 15.35.")
bs(g,G,"Bangun ruang","Perhatikan pernyataan tentang kubus dan balok. Tentukan Benar atau Salah.",
   [("Kubus mempunyai 12 rusuk",True),("Semua sisi balok berbentuk persegi",False),
    ("Balok mempunyai 8 titik sudut",True),("Tampak samping balok selalu segitiga",False)],
   "Sisi balok berbentuk persegi panjang; tampak sampingnya persegi panjang.")
bs(g,G,"Keliling dan luas","Sebuah persegi panjang 15 cm × 8 cm. Tentukan Benar atau Salah.",
   [("Kelilingnya 46 cm",True),("Luasnya 120 cm²",True),("Kelilingnya 23 cm",False),("Luasnya 46 cm²",False)],
   "Keliling = 2 × 23 = 46 cm; luas = 15 × 8 = 120 cm².")
multi(g,G,"Satuan pengukuran","Pilih semua kesetaraan yang benar.",
      ["2,5 m = 250 cm","3 kg = 300 g","1,5 jam = 90 menit","4.000 m = 4 km"],[0,2,3],
      "3 kg = 3.000 g, bukan 300 g.")
multi(g,G,"Ciri bangun datar","Pilih semua bangun datar yang mempunyai sepasang sisi sejajar.",
      ["trapesium","jajar genjang","segitiga","persegi panjang"],[0,1,3],
      "Trapesium, jajar genjang, dan persegi panjang mempunyai sisi sejajar.")

pg(g,D,"Rata-rata sederhana","Nilai lima siswa: 70, 80, 90, 80, 80. Rata-rata nilai mereka adalah …",
   80,[75,85,78],"Jumlah 400 : 5 = 80.")
pg(g,D,"Diagram batang","Diagram batang pengunjung perpustakaan: Senin 45, Selasa 60, Rabu 30, Kamis 75, Jumat 50. Selisih pengunjung terbanyak dan tersedikit adalah …",
   45,[30,75,15],"75 − 30 = 45.")
pg(g,D,"Tabel frekuensi","Tabel frekuensi ukuran sepatu: 36 ada 4 siswa, 37 ada 9 siswa, 38 ada 7 siswa, 39 ada 2 siswa. Ukuran sepatu yang paling banyak dipakai adalah …",
   37,[38,36,39],"Frekuensi terbesar 9 siswa pada ukuran 37.")
bs(g,D,"Peluang sederhana","Sebuah kantong berisi 5 kelereng merah dan 3 kelereng biru. Tentukan Benar atau Salah.",
   [("Kelereng merah lebih mungkin terambil",True),("Kelereng biru lebih mungkin terambil",False),
    ("Jumlah kelereng 8",True),("Kedua warna sama mungkin terambil",False)],
   "Merah 5 lebih banyak dari biru 3, jadi merah lebih mungkin terambil.")
bs(g,D,"Membaca data","Data penjualan buku: Senin 40, Selasa 55, Rabu 35, Kamis 60, Jumat 50. Tentukan Benar atau Salah.",
   [("Penjualan terbanyak hari Kamis",True),("Total penjualan 240 buku",True),
    ("Penjualan Selasa lebih sedikit dari Rabu",False),("Rata-rata penjualan 48 buku per hari",True)],
   "Total 240; rata-rata 240 : 5 = 48; Selasa 55 lebih banyak dari Rabu 35.")
multi(g,D,"Menggunakan data","Data tinggi badan (cm) 10 siswa disajikan dalam tabel frekuensi: 130 ada 2, 135 ada 3, 140 ada 4, 145 ada 1. Pilih semua pernyataan yang benar.",
      ["Jumlah siswa 10","Tinggi terbanyak 140 cm","Siswa bertinggi 145 cm paling banyak","Siswa bertinggi kurang dari 140 cm ada 5"],
      [0,1,3],"Total 2+3+4+1 = 10; di bawah 140 cm ada 2+3 = 5 siswa.")

# ---------------- KELAS 6 ----------------
g = 6
pg(g,B,"Pecahan desimal persen","Bentuk persen dari 0,375 adalah …",
   "37,5%",["3,75%","375%","0,375%"],"0,375 × 100% = 37,5%.")
pg(g,B,"Operasi campuran pecahan","Hasil 5/6 − 1/3 + 1/4 adalah …",
   "3/4",["1/2","7/12","5/6"],"5/6 − 2/6 + 1/4 = 1/2 + 1/4 = 3/4.")
pg(g,B,"KPK soal cerita","Dua bus berangkat bersama pukul 06.00. Bus A berangkat tiap 15 menit, bus B tiap 20 menit. Keduanya berangkat bersama lagi pukul …",
   "07.00",["06.30","06.45","07.15"],"KPK(15, 20) = 60 menit; 06.00 + 60 menit = 07.00.")
pg(g,B,"FPB soal cerita","Sebanyak 48 buku dan 36 pensil dibagikan sama banyak kepada sejumlah anak tanpa sisa, sebanyak-banyaknya. Setiap anak menerima …",
   "4 buku dan 3 pensil",["6 buku dan 4 pensil","3 buku dan 4 pensil","8 buku dan 6 pensil"],
   "FPB(48, 36) = 12 anak; tiap anak 48:12 = 4 buku dan 36:12 = 3 pensil.")
pg(g,B,"Diskon","Harga sebuah tas Rp250.000 didiskon 20%. Harga yang harus dibayar adalah …",
   "Rp200.000",["Rp230.000","Rp50.000","Rp225.000"],"Diskon Rp50.000; bayar Rp250.000 − Rp50.000 = Rp200.000.")
pg(g,B,"Perbandingan","Perbandingan uang Ani dan Budi adalah 3 : 5. Jumlah uang mereka Rp160.000. Uang Budi adalah …",
   "Rp100.000",["Rp60.000","Rp96.000","Rp80.000"],"Total bagian 8; Budi 5/8 × Rp160.000 = Rp100.000.")
pg(g,B,"Operasi campuran","Hasil 120 : 8 + 7 × 6 adalah …",
   57,[132,90,51],"120 : 8 = 15; 7 × 6 = 42; 15 + 42 = 57.")
pg(g,B,"Pola bilangan","Pola bilangan 5, 9, 17, 33, … Bilangan berikutnya adalah …",
   65,[49,57,66],"Selisihnya 4, 8, 16, berikutnya 32; 33 + 32 = 65.")
pg(g,B,"Bagi pecahan","Hasil 3/4 : 1/2 adalah …",
   "1 1/2",["3/8","2/3","1 1/4"],"3/4 × 2/1 = 6/4 = 1 1/2.")
bs(g,B,"Bilangan","Perhatikan pernyataan berikut. Tentukan Benar atau Salah.",
   [("0,6 = 60%",True),("5/8 lebih besar dari 1/2",True),("KPK dari 8 dan 12 adalah 24",True),("FPB dari 8 dan 12 adalah 6",False)],
   "FPB(8, 12) = 4, pernyataan lain benar.")
multi(g,B,"Pecahan senilai","Pilih semua yang senilai dengan 3/4.",
      ["0,75","75%","6/8","0,34","9/12"],[0,1,2,4],"3/4 = 0,75 = 75% = 6/8 = 9/12.")
multi(g,B,"Faktor dan kelipatan","Pilih semua pernyataan yang benar tentang bilangan 36.",
      ["36 adalah kelipatan 9","36 mempunyai faktor 8","36 adalah bilangan kuadrat","Faktor prima 36 adalah 2 dan 3"],[0,2,3],
      "36 = 6² = 2² × 3²; 36 tidak habis dibagi 8.")

pg(g,G,"Kecepatan","Sebuah sepeda menempuh 45 km dalam 3 jam. Kecepatan rata-ratanya adalah …",
   "15 km/jam",["12 km/jam","135 km/jam","18 km/jam"],"45 : 3 = 15 km/jam.")
pg(g,G,"Skala peta","Jarak dua kota pada peta 6 cm dengan skala 1 : 500.000. Jarak sebenarnya adalah …",
   "30 km",["3 km","300 km","12 km"],"6 × 500.000 cm = 3.000.000 cm = 30 km.")
pg(g,G,"Volume gabungan","Sebuah bangun gabungan terdiri dari kubus berusuk 5 cm di atas balok 10 cm × 5 cm × 4 cm. Volume gabungannya adalah …",
   "325 cm³",["200 cm³","125 cm³","450 cm³"],"Kubus 125 cm³ + balok 200 cm³ = 325 cm³.")
pg(g,G,"Luas gabungan","Lantai berbentuk huruf L: persegi panjang besar 12 m × 8 m dikurangi persegi 4 m × 4 m di sudutnya. Luas lantai adalah …",
   "80 m²",["96 m²","64 m²","112 m²"],"96 − 16 = 80 m².")
pg(g,G,"Sudut segitiga","Dua sudut segitiga besarnya 50° dan 60°. Besar sudut ketiga adalah …",
   "70°",["110°","60°","80°"],"180° − 50° − 60° = 70°.")
pg(g,G,"Penaksiran","Hasil taksiran terbaik dari 498 × 21 adalah …",
   "10.000",["1.000","9.000","12.000"],"498 ≈ 500 dan 21 ≈ 20; 500 × 20 = 10.000.")
pg(g,G,"Debit","Sebuah keran mengalirkan 60 liter air dalam 5 menit. Debit keran itu adalah …",
   "12 liter/menit",["300 liter/menit","55 liter/menit","6 liter/menit"],"60 : 5 = 12 liter/menit.")
pg(g,G,"Tampak bangun ruang","Susunan kubus: baris belakang 3 kubus, baris depan 2 kubus di kiri, semua satu lapis. Banyak kubus yang terlihat dari atas adalah …",
   5,[3,2,6],"Dari atas terlihat semua 3 + 2 = 5 kubus satu lapis.")
bs(g,G,"Geometri dan pengukuran","Sebuah balok berukuran 8 cm × 5 cm × 3 cm. Tentukan Benar atau Salah.",
   [("Volumenya 120 cm³",True),("Tampak atasnya persegi panjang 8 cm × 5 cm",True),
    ("Jika panjangnya digandakan, volumenya tetap",False),("Keliling tampak depannya 26 cm",True)],
   "Volume 8×5×3 = 120 cm³; keliling tampak depan 2×(8+3) = 22 cm, jadi pernyataan terakhir salah.")
# perbaiki kunci BS terakhir: pernyataan ke-4 salah
items[-1]["answer"] = [0, 1]
items[-1]["explanation"] = "Volume 8×5×3 = 120 cm³; tampak atas 8×5 cm; panjang digandakan membuat volume ikut berlipat; keliling tampak depan 2×(8+3) = 22 cm, bukan 26 cm."
bs(g,G,"Satuan dan kecepatan","Perhatikan pernyataan berikut. Tentukan Benar atau Salah.",
   [("72 km/jam = 20 m/detik",True),("2,5 liter = 2.500 ml",True),("3/4 jam = 40 menit",False),("1,2 m = 120 cm",True)],
   "3/4 jam = 45 menit, pernyataan lain benar.")
multi(g,G,"Bangun ruang","Pilih semua pernyataan yang benar tentang kubus.",
      ["Mempunyai 6 sisi persegi","Mempunyai 12 rusuk sama panjang","Mempunyai 6 titik sudut","Semua sudutnya siku-siku"],[0,1,3],
      "Kubus mempunyai 8 titik sudut, bukan 6.")
multi(g,G,"Keliling dan luas","Sebuah taman persegi panjang 20 m × 12 m akan dipagari sekelilingnya dan ditanami rumput. Pilih semua pernyataan yang benar.",
      ["Panjang pagar 64 m","Luas rumput 240 m²","Panjang pagar 240 m","Luas rumput 64 m²"],[0,1],
      "Keliling = 2 × 32 = 64 m; luas = 20 × 12 = 240 m².")

pg(g,D,"Rata-rata","Penjualan buku lima hari: 40, 55, 35, 60, 50. Rata-rata penjualan per hari adalah …",
   48,[45,50,55],"Jumlah 240 : 5 = 48.")
pg(g,D,"Diagram batang","Diagram batang hasil panen (kuintal): 2022 = 80, 2023 = 95, 2024 = 90, 2025 = 110. Kenaikan terbesar terjadi pada tahun …",
   "2025",["2023","2024","2022"],"Kenaikan: 15, turun 5, naik 20; terbesar menuju 2025.")
pg(g,D,"Tabel frekuensi","Tabel frekuensi nilai: 60 ada 3, 70 ada 6, 80 ada 9, 90 ada 5, 100 ada 2. Banyak siswa yang nilainya di bawah 80 adalah …",
   9,[6,18,3],"3 + 6 = 9 siswa.")
bs(g,D,"Peluang","Sebuah dadu dilempar sekali. Tentukan Benar atau Salah.",
   [("Mata genap dan ganjil sama mungkin muncul",True),("Mata 6 paling mungkin muncul",False),
    ("Ada 3 mata genap",True),("Mata lebih dari 6 mungkin muncul",False)],
   "Mata genap 2,4,6 dan ganjil 1,3,5 sama banyak.")
bs(g,D,"Menggunakan data","Data pengunjung museum: Senin 120, Selasa 90, Rabu 150, Kamis 90, Jumat 180. Tentukan Benar atau Salah.",
   [("Total pengunjung 630 orang",True),("Pengunjung tersedikit hari Selasa dan Kamis",True),
    ("Rata-rata pengunjung 120 orang per hari",False),("Selisih terbanyak dan tersedikit 90 orang",True)],
   "Total 630; rata-rata 630 : 5 = 126, bukan 120.")
multi(g,D,"Keputusan dari data","Data pilihan ekstrakurikuler: futsal 28, tari 18, robotik 22, lukis 12. Pilih semua pernyataan yang benar.",
      ["Ekstrakurikuler terpopuler futsal","Jumlah siswa 80","Robotik lebih populer daripada tari","Lukis dipilih lebih dari 15 siswa"],[0,1,2],
      "Total 28+18+22+12 = 80; lukis hanya 12 siswa.")

# validasi kuota
from collections import Counter
for grade in (4, 5, 6):
    sub = [i for i in items if i["grade"] == grade]
    assert len(sub) == 30, (grade, len(sub))
    assert Counter(i["element"] for i in sub) == {B: 12, G: 12, D: 6}, Counter(i["element"] for i in sub)
    assert Counter(i["type"] for i in sub) == {"pg": 20, "bs": 5, "multi": 5}, Counter(i["type"] for i in sub)
    for i in sub:
        assert i["answer"] and all(0 <= a < len(i["options"]) for a in i["answer"])
        if i["type"] == "pg": assert len(i["answer"]) == 1 and len(i["options"]) == 4
        if i["type"] == "multi": assert len(i["answer"]) >= 2

for n, i in enumerate(items, 1):
    i["id"] = n
out = {"title": "Simulasi TKA SD Kelas 4, 5, 6", "items": items}
with open("bank.js", "w") as f:
    f.write("window.BANK = " + json.dumps(out, ensure_ascii=False) + ";\n")
print("OK", len(items), "soal")
