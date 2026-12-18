#!/usr/bin/env python3
"""Generator data pelatihan TKA multi-user (lokal).

Silabus disusun dari riset prediksi TKA SMA/SD 18 Des 2026 dan riset TKA SMP 19 Des 2026
(~/workspace/research_notes/riset-prediksi-tka-sma-sd-20261218-0725/report.md):
- SD: BI tekstual-inferensial-evaluasi (teks informasi/fiksi/puisi/bagan);
  Matematika bilangan (pecahan-desimal-persen, KPK/FPB), geometri-pengukuran
  (keliling-luas-volume, satuan, kecepatan), dan data.
- SMA: BI teks jamak/bagan/inferensi/evaluasi; Matematika aljabar kontekstual,
  fungsi-barisan, data-peluang, geometri-transformasi-trigonometri;
  B.Inggris exposition/procedure/narrative A2-B1; pilihan berbasis data/kasus.
Urutan topik per pekan dan proporsi level adalah INFERENSI persiapan
(proporsi resmi per elemen tidak dipublikasikan), ditandai di field catatan.

Soal SD memakai ulang/mengadaptasi bank simulasi lama (PG langsung;
PGK kompleks/kategori diubah menjadi PG satu kunci "yang tidak sesuai/salah"),
kekurangannya dilengkapi templat berparameter orisinal. Soal SMA orisinal:
hitungan/teks dari templat berparameter, konsep dari bank manual per topik.
Keluaran: data.js dengan kontrak window.PELATIHAN.
"""
import json
import math
import random
from datetime import date, timedelta
from fractions import Fraction
from pathlib import Path

BASE = Path(__file__).resolve().parent
ROOT = BASE.parent
START = date(2026, 12, 22)  # Selasa pekan 1
NAMES = ["Rani", "Bima", "Sinta", "Dimas", "Putri", "Andi", "Maya", "Rizki",
         "Dewi", "Fajar", "Laras", "Bagas", "Intan", "Yoga", "Nadia", "Galih"]
PLACES = ["sekolah", "perpustakaan desa", "taman kota", "pasar pagi",
          "balai warga", "kebun sekolah", "posyandu", "sanggar belajar"]


def fmt(x):
    """Format bilangan gaya Indonesia: ribuan titik, desimal koma."""
    if isinstance(x, Fraction):
        return f"{x.numerator}/{x.denominator}" if x.denominator != 1 else str(x.numerator)
    if isinstance(x, float):
        if abs(x - round(x)) < 1e-9:
            x = int(round(x))
        else:
            s = f"{x:.2f}".rstrip("0").rstrip(".")
            return s.replace(".", ",")
    return f"{int(x):,}".replace(",", ".")


def rp(x):
    return "Rp" + fmt(x)


class Factory:
    """Membuat soal PG 4 opsi 1 kunci; menjaga keunikan stem+stimulus per track."""

    def __init__(self, seed):
        self.rng = random.Random(seed)
        self.seen = set()
        self.reused_old = 0

    def q(self, stem, correct, distractors, explanation, topik, mapel, level, stimulus=""):
        opts = [str(correct)] + [str(d) for d in distractors]
        if len(opts) != 4 or len(set(opts)) != 4:
            raise ValueError(f"opsi tidak valid: {opts}")
        order = list(range(4))
        self.rng.shuffle(order)
        options = [opts[i] for i in order]
        return {"stem": stem, "stimulus": stimulus, "options": options,
                "answer": [options.index(str(correct))], "explanation": explanation,
                "level": level, "topik": topik, "mapel": mapel}

    def num(self, stem, value, explanation, topik, mapel, level, stimulus="",
            unit="", step=None, money=False):
        if step is None:
            step = max(1, round(abs(value) * 0.1)) if value else 1
        cands = [value + step, value - step, value + 2 * step, value - 2 * step,
                 value + 3 * step, value * 2 if value else 5]
        ds = []
        for c in cands:
            if c != value and c not in ds and (value <= 0 or c > 0):
                ds.append(c)
            if len(ds) == 3:
                break
        f = (lambda v: rp(v)) if money else (lambda v: fmt(v) + (f" {unit}" if unit else ""))
        return self.q(stem, f(value), [f(d) for d in ds], explanation,
                      topik, mapel, level, stimulus)

    def collect(self, gen, n, level):
        """gen(factory, level) -> satu soal; ulangi sampai n soal unik."""
        out, attempts = [], 0
        while len(out) < n and attempts < 4000:
            attempts += 1
            try:
                item = gen(self, level)
            except (ValueError, ZeroDivisionError, IndexError):
                continue
            key = (item["stimulus"], item["stem"])
            if key in self.seen:
                continue
            self.seen.add(key)
            out.append(item)
        if len(out) < n:
            raise RuntimeError(f"generator kehabisan soal unik ({len(out)}/{n})")
        return out


def bank_q(f, item, topik, mapel, level, stimulus=""):
    stem, correct, d1, d2, d3, expl = item
    return f.q(stem, correct, [d1, d2, d3], expl, topik, mapel, level, stimulus)


def pick_bank(f, bank, topik, mapel, level, stimulus=""):
    item = f.rng.choice(bank)
    return bank_q(f, item, topik, mapel, level, stimulus)


# ---------------------------------------------------------------- bank lama SD
def load_old_bank(folder):
    text = (ROOT / folder / "bank.js").read_text(encoding="utf-8")
    return json.loads(text[text.index("{"):].rstrip().rstrip(";"))["items"]


def convert_old(item, mapel):
    """Ubah butir bank lama menjadi PG 4 opsi 1 kunci, atau None bila tak bersih.

    PG dipakai apa adanya. PGK kompleks/kategori diadaptasi menjadi pertanyaan
    'yang TIDAK sesuai/salah' dengan 3 pernyataan benar + 1 yang salah.
    """
    opts, ans = item["options"], set(item["answer"])
    true_opts = [o for i, o in enumerate(opts) if i in ans]
    false_opts = [o for i, o in enumerate(opts) if i not in ans]
    base = {"stimulus": item.get("stimulus", ""), "explanation": item["explanation"],
            "topik": item["topic"], "mapel": mapel, "_element": item.get("element", "")}
    if item["type"] == "pg" and len(opts) == 4 and len(ans) == 1:
        return {**base, "stem": item["stem"], "options": list(opts),
                "answer": list(item["answer"])}
    if item["type"] in ("multi", "bs") and len(true_opts) >= 3 and false_opts:
        if mapel == "Bahasa Indonesia":
            stem = "Berdasarkan teks, pernyataan yang TIDAK sesuai adalah …"
        else:
            stem = "Pernyataan yang salah adalah …"
        options = true_opts[:3] + [false_opts[0]]
        expl = (item["explanation"] +
                " (Soal diadaptasi dari bentuk kompleks bank lama menjadi PG satu kunci.)")
        return {**base, "stem": stem, "options": options, "answer": [3],
                "explanation": expl, "_adapted": True}
    return None


def old_pool(grade, mapel):
    folder = "simulasi-tka-sd" if mapel == "Matematika" else "simulasi-tka-sd-bahasa-indonesia"
    pool = []
    for item in load_old_bank(folder):
        if item["grade"] != grade:
            continue
        conv = convert_old(item, mapel)
        if conv:
            pool.append(conv)
    return pool


# ------------------------------------------------------------------ SD Matematika
def sd_mat_gen(grade, key):
    g = grade - 3  # 1..3 skala kesulitan
    M = "Matematika"

    def gen(f, level):
        r, hard = f.rng, level == "lebih-sulit"
        k = key
        if k == "campuran":
            k = r.choice(["bilangan_dasar", "pecahan_persen", "kpk_fpb",
                          "keliling_luas", "volume_satuan", "data", "kontekstual"])
        if k == "bilangan_dasar":
            kind = r.choice(["operasi", "nilai_tempat", "pola", "belum_diketahui"])
            if kind == "operasi":
                a, b, c = r.randint(6, 9 + 6 * g), r.randint(11, 15 + 10 * g), r.randint(4, 12)
                total = a * b
                if hard:
                    return f.num(f"{r.choice(NAMES)} membeli {a} pak stiker, tiap pak berisi {b} stiker. "
                                 f"Stiker itu dibagikan sama banyak kepada {c} teman dan sisanya disimpan. "
                                 f"Jika pembagian harus habis tanpa sisa, berapa stiker yang harus ditambah paling sedikit?",
                                 (c - total % c) % c,
                                 f"Total {a} × {b} = {total}. {total} : {c} bersisa {total % c}, "
                                 f"jadi perlu ditambah {(c - total % c) % c} agar habis dibagi.",
                                 "Operasi hitung penalaran", M, level)
                return f.num(f"Ibu membeli {a} pak buku. Setiap pak berisi {b} buku. "
                             f"Berapa buku seluruhnya?", total, f"{a} × {b} = {fmt(total)}.",
                             "Operasi hitung", M, level)
            if kind == "nilai_tempat":
                n = r.randint(1000, 9000) * (10 if grade == 6 else 1) + r.randint(111, 999)
                s = str(n)
                pos = r.randrange(len(s))
                names = ["satuan", "puluhan", "ratusan", "ribuan", "puluh ribuan"][::-1][-len(s):]
                digit = s[pos]
                if s.count(digit) > 1:
                    raise ValueError("digit berulang")
                others = [x for x in names if x != names[pos]][:3]
                return f.q(f"Angka {digit} pada bilangan {fmt(n)} menempati nilai tempat …",
                           names[pos], others,
                           f"Pada {fmt(n)}, angka {digit} berada di tempat {names[pos]}.",
                           "Nilai tempat", M, level)
            if kind == "pola":
                start, step = r.randint(3, 30), r.randint(3, 9 + 3 * g)
                seq = [start + i * step for i in range(5)]
                ask = 7 if hard else 5
                val = start + ask * step
                return f.num(f"Pola bilangan {', '.join(map(str, seq))}, … "
                             f"Bilangan ke-{ask + 1} pada pola itu adalah …", val,
                             f"Selisih tetap {step}. Bilangan ke-{ask + 1} = {start} + {ask} × {step} = {val}.",
                             "Pola bilangan", M, level)
            a, b = r.randint(12, 60 * g), r.randint(8, 40 * g)
            return f.num(f"Sebuah bilangan ditambah {a} hasilnya {a + b}. Bilangan itu adalah …",
                         b, f"{a + b} − {a} = {b}.", "Nilai belum diketahui", M, level)
        if k == "pecahan_persen":
            kind = r.choice(["senilai", "banding", "desimal_persen", "operasi", "diskon"])
            if kind == "senilai":
                d = r.choice([2, 3, 4, 5, 6, 8])
                n = r.randint(1, d - 1)
                m = r.randint(2, 5)
                correct = Fraction(n * m, d * m)
                ds = [Fraction(n * m + 1, d * m), Fraction(n, d * m), Fraction(n * m, d)]
                return f.q(f"Pecahan yang senilai dengan {n}/{d} adalah …",
                           fmt(correct) if correct.denominator != 1 else f"{n*m}/{d*m}",
                           [f"{x.numerator}/{x.denominator}" if x.denominator != 1 else str(x.numerator) for x in ds],
                           f"Pembilang dan penyebut {n}/{d} dikali {m} menjadi {n*m}/{d*m}.",
                           "Pecahan senilai", M, level)
            if kind == "banding":
                d = r.choice([6, 8, 10, 12])
                nums = r.sample(range(1, d), 4)
                fracs = [f"{n}/{d}" for n in nums]
                correct = f"{max(nums)}/{d}"
                return f.q(f"Pecahan terbesar di antara {', '.join(fracs)} adalah …",
                           correct, [x for x in fracs if x != correct],
                           "Penyebut sama, jadi pembilang terbesar menunjukkan pecahan terbesar.",
                           "Membandingkan pecahan", M, level)
            if kind == "desimal_persen":
                p = r.choice([10, 20, 25, 40, 50, 60, 75, 80])
                dec = fmt(p / 100)
                return f.q(f"Bentuk desimal dari {p}% adalah …", dec,
                           [fmt(p / 10), fmt(p / 1000), fmt((p + 5) / 100)],
                           f"{p}% = {p}/100 = {dec}.", "Pecahan, desimal, persen", M, level)
            if kind == "operasi":
                d = r.choice([4, 5, 8, 10])
                a, b = r.randint(1, d - 1), r.randint(1, d - 1)
                if hard:
                    val = Fraction(a, d) + Fraction(b, d) - Fraction(1, d)
                    stem = f"Hasil dari {a}/{d} + {b}/{d} − 1/{d} adalah …"
                    expl = f"({a} + {b} − 1)/{d} = {a+b-1}/{d}."
                else:
                    val = Fraction(a, d) + Fraction(b, d)
                    stem = f"Hasil dari {a}/{d} + {b}/{d} adalah …"
                    expl = f"Penyebut sama: ({a} + {b})/{d} = {a+b}/{d}."
                # tampilkan tak disederhanakan agar sejajar pembahasan
                num = a + b - (1 if hard else 0)
                correct = f"{num}/{d}"
                ds = [f"{num+1}/{d}", f"{num}/{d+1}", f"{abs(num-1)}/{d}"]
                return f.q(stem, correct, ds, expl, "Operasi pecahan", M, level)
            price = r.choice([20000, 40000, 50000, 80000, 100000, 120000])
            disc = r.choice([10, 20, 25, 50])
            pay = price * (100 - disc) // 100
            return f.num(f"Harga sebuah tas {rp(price)}. Tas itu didiskon {disc}%. "
                         f"Berapa yang harus dibayar?", pay,
                         f"Diskon = {disc}% × {rp(price)} = {rp(price*disc//100)}; "
                         f"bayar = {rp(price)} − {rp(price*disc//100)} = {rp(pay)}.",
                         "Persen dan diskon", M, level, money=True, step=price // 10)
        if k == "kpk_fpb":
            a, b = r.choice([(4, 6), (6, 8), (8, 12), (9, 12), (10, 15), (12, 18),
                             (15, 20), (6, 9), (8, 10), (14, 21)])
            if grade == 4:
                a, b = a // 2 + 2, b // 2 + 2
            kpk = a * b // math.gcd(a, b)
            fpb = math.gcd(a, b)
            if r.random() < 0.5:
                if hard:
                    return f.num(f"Lampu A berkedip tiap {a} detik dan lampu B tiap {b} detik. "
                                 f"Keduanya berkedip bersama pukul 08.00. Berapa detik lagi keduanya "
                                 f"berkedip bersama untuk kedua kalinya setelah itu?", 2 * kpk,
                                 f"KPK({a},{b}) = {kpk}; bersama lagi tiap {kpk} detik, kedua kalinya {2*kpk} detik.",
                                 "KPK soal cerita", M, level)
                return f.num(f"Kelipatan persekutuan terkecil (KPK) dari {a} dan {b} adalah …",
                             kpk, f"Kelipatan {a} dan {b} pertama yang sama adalah {kpk}.",
                             "KPK", M, level)
            if hard:
                n = r.randint(2, 5)
                return f.num(f"Ada {a*n} permen dan {b*n} cokelat yang akan dimasukkan ke kantong-kantong "
                             f"dengan isi sama banyak tanpa sisa. Kantong terbanyak yang dapat dibuat adalah …",
                             fpb * n,
                             f"FPB({a*n},{b*n}) = {fpb*n}, jadi kantong terbanyak {fpb*n}.",
                             "FPB soal cerita", M, level)
            return f.num(f"Faktor persekutuan terbesar (FPB) dari {a} dan {b} adalah …",
                         fpb, f"Faktor bersama terbesar {a} dan {b} adalah {fpb}.",
                         "FPB", M, level)
        if k == "keliling_luas":
            kind = r.choice(["persegi_panjang", "segitiga", "gabungan", "keliling"])
            p, l = r.randint(6, 12 + 6 * g), r.randint(4, 10 + 4 * g)
            if kind == "persegi_panjang":
                return f.num(f"Sebuah taman berbentuk persegi panjang berukuran {p} m × {l} m. "
                             f"Luas taman itu adalah …", p * l,
                             f"Luas = panjang × lebar = {p} × {l} = {p*l} m².",
                             "Luas bangun datar", M, level, unit="m²")
            if kind == "segitiga":
                alas, tinggi = 2 * r.randint(3, 10), r.randint(4, 12)
                return f.num(f"Segitiga dengan alas {alas} cm dan tinggi {tinggi} cm mempunyai luas …",
                             alas * tinggi // 2,
                             f"Luas segitiga = ½ × {alas} × {tinggi} = {alas*tinggi//2} cm².",
                             "Luas segitiga", M, level, unit="cm²")
            if kind == "gabungan":
                s = r.randint(3, 8)
                val = p * l + s * s
                return f.num(f"Sebuah lantai terdiri atas persegi panjang {p} m × {l} m dan persegi "
                             f"bersisi {s} m yang menempel di sisinya. Luas lantai seluruhnya adalah …",
                             val, f"{p}×{l} + {s}×{s} = {p*l} + {s*s} = {val} m².",
                             "Luas gabungan", M, level, unit="m²")
            if hard:
                return f.num(f"Keliling persegi panjang adalah {2*(p+l)} cm dan panjangnya {p} cm. "
                             f"Lebarnya adalah …", l,
                             f"Panjang + lebar = {2*(p+l)} : 2 = {p+l}; lebar = {p+l} − {p} = {l} cm.",
                             "Keliling bangun datar", M, level, unit="cm")
            return f.num(f"Persegi panjang berukuran {p} cm × {l} cm mempunyai keliling …",
                         2 * (p + l), f"Keliling = 2 × ({p} + {l}) = {2*(p+l)} cm.",
                         "Keliling bangun datar", M, level, unit="cm")
        if k == "volume_satuan":
            kind = r.choice(["volume", "satuan", "waktu", "kecepatan", "sudut"])
            if kind == "volume":
                p, l, t = r.randint(3, 9), r.randint(2, 7), r.randint(2, 8)
                if hard:
                    s = r.randint(2, 5)
                    return f.num(f"Sebuah bangun gabungan terdiri atas balok {p}×{l}×{t} cm dan kubus "
                                 f"bersisi {s} cm. Volume gabungan itu adalah …",
                                 p * l * t + s ** 3,
                                 f"Balok {p*l*t} cm³ + kubus {s**3} cm³ = {p*l*t+s**3} cm³.",
                                 "Volume gabungan", M, level, unit="cm³")
                return f.num(f"Balok berukuran {p} cm × {l} cm × {t} cm mempunyai volume …",
                             p * l * t, f"Volume = {p} × {l} × {t} = {p*l*t} cm³.",
                             "Volume balok", M, level, unit="cm³")
            if kind == "satuan":
                return _satuan(f, level, r.randint(2, 9))
            if kind == "waktu":
                jam, menit = r.randint(1, 3), r.choice([15, 20, 30, 40, 45])
                return f.num(f"Sebuah kegiatan berlangsung {jam} jam {menit} menit. "
                             f"Berapa menit lama kegiatan itu?", jam * 60 + menit,
                             f"{jam} jam = {jam*60} menit; ditambah {menit} = {jam*60+menit} menit.",
                             "Durasi waktu", M, level, unit="menit")
            if kind == "kecepatan":
                v, t = r.choice([30, 40, 45, 50, 60]), r.randint(2, 5)
                if hard:
                    return f.num(f"Sebuah bus menempuh {v*t} km dalam {t} jam, lalu berhenti 30 menit. "
                                 f"Jika berangkat pukul 07.00, pukul berapa bus tiba di tujuan akhir "
                                 f"setelah berhenti itu? (tulis jamnya saja, misalnya 10)",
                                 7 + t, f"Waktu jalan {t} jam; 07.00 + {t} jam = {7+t}.00, "
                                 f"ditambah berhenti 30 menit menjadi {7+t}.30, jadi jamnya {7+t}.",
                                 "Kecepatan dan waktu", M, level)
                return f.num(f"Sepeda motor melaju {v} km/jam selama {t} jam. Jarak yang ditempuh adalah …",
                             v * t, f"Jarak = kecepatan × waktu = {v} × {t} = {v*t} km.",
                             "Kecepatan", M, level, unit="km")
            a = r.choice([30, 45, 60, 75, 90, 120])
            return f.num(f"Pelurus sudut {a}° adalah …", 180 - a,
                         f"Sudut berpelurus berjumlah 180°; 180° − {a}° = {180-a}°.",
                         "Sudut", M, level, unit="°")
        if k == "data":
            labels = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat"]
            vals = [r.randint(4, 20) for _ in labels]
            tabel = "Data pengunjung perpustakaan:\n" + "\n".join(
                f"{lab}: {v} anak" for lab, v in zip(labels, vals))
            kind = r.choice(["total", "selisih", "terbanyak", "rata"])
            if kind == "total":
                return f.num("Jumlah pengunjung perpustakaan selama lima hari adalah …",
                             sum(vals), f"{' + '.join(map(str, vals))} = {sum(vals)}.",
                             "Membaca tabel data", M, level, stimulus=tabel, unit="anak")
            if kind == "selisih":
                return f.num("Selisih pengunjung terbanyak dan tersedikit adalah …",
                             max(vals) - min(vals),
                             f"Terbanyak {max(vals)}, tersedikit {min(vals)}; selisih {max(vals)-min(vals)}.",
                             "Menggunakan data", M, level, stimulus=tabel, unit="anak")
            if kind == "terbanyak":
                i = vals.index(max(vals))
                if vals.count(max(vals)) > 1:
                    raise ValueError("seri")
                others = [x for x in labels if x != labels[i]][:3]
                return f.q("Pengunjung perpustakaan paling banyak datang pada hari …",
                           labels[i], others,
                           f"Nilai terbesar {max(vals)} anak pada hari {labels[i]}.",
                           "Membaca diagram/tabel", M, level, stimulus=tabel)
            # rata-rata dibuat bulat
            base = r.randint(6, 15)
            vals = [base + d for d in r.sample([-4, -2, 0, 2, 4], 5)]
            tabel = "Nilai ulangan lima siswa:\n" + "\n".join(
                f"{n}: {v}" for n, v in zip(r.sample(NAMES, 5), vals))
            return f.num("Rata-rata nilai kelima siswa itu adalah …", base,
                         f"Jumlah nilai {sum(vals)}; rata-rata {sum(vals)} : 5 = {base}.",
                         "Rata-rata sederhana", M, level, stimulus=tabel)
        # kontekstual: uang, perbandingan, operasi campuran
        kind = r.choice(["uang", "banding", "campuran"])
        if kind == "uang":
            price, qty = r.choice([2500, 3000, 4000, 5000, 7500]), r.randint(3, 8)
            pay = r.choice([50000, 100000])
            if price * qty >= pay:
                raise ValueError("uang kurang")
            return f.num(f"{r.choice(NAMES)} membeli {qty} buku seharga {rp(price)} per buku "
                         f"dan membayar dengan {rp(pay)}. Kembaliannya adalah …",
                         pay - price * qty,
                         f"Total {qty} × {rp(price)} = {rp(price*qty)}; "
                         f"kembali {rp(pay)} − {rp(price*qty)} = {rp(pay-price*qty)}.",
                         "Uang dan operasi campuran", M, level, money=True, step=2500)
        if kind == "banding":
            a, b = r.choice([(2, 3), (3, 4), (2, 5), (3, 5), (4, 5)])
            unit = r.randint(3, 12)
            total = (a + b) * unit
            return f.num(f"Perbandingan kelereng {NAMES[0]} dan {NAMES[1]} adalah {a} : {b}. "
                         f"Jumlah kelereng mereka {total}. Kelereng {NAMES[1]} ada …",
                         b * unit,
                         f"Jumlah bagian {a+b}; satu bagian {total} : {a+b} = {unit}; "
                         f"kelereng {NAMES[1]} = {b} × {unit} = {b*unit}.",
                         "Perbandingan", M, level, unit="butir")
        a, b, c = r.randint(20, 90), r.randint(3, 9), r.randint(4, 12)
        return f.num(f"Hasil dari {a} + {b} × {c} adalah …", a + b * c,
                     f"Perkalian dulu: {b} × {c} = {b*c}; lalu {a} + {b*c} = {a+b*c}.",
                     "Operasi campuran", M, level)
    return gen


def _satuan(f, level, m):
    cm = f.rng.choice([50, 150, 250, 350, 450])
    return f.num(f"{m} m + {cm} cm = … cm", m * 100 + cm,
                 f"{m} m = {m*100} cm; {m*100} + {cm} = {m*100+cm} cm.",
                 "Satuan panjang", "Matematika", level, unit="cm")


# ------------------------------------------------------------ SD Bahasa Indonesia
SD_SINONIM = [
    ("Kata yang maknanya sama dengan 'gembira' adalah …", "senang", "sedih", "marah", "lelah", "'Gembira' bersinonim dengan 'senang'."),
    ("Kata yang maknanya sama dengan 'cepat' adalah …", "lekas", "lambat", "pelan", "diam", "'Cepat' bersinonim dengan 'lekas'."),
    ("Lawan kata 'rajin' adalah …", "malas", "tekun", "giat", "semangat", "Antonim 'rajin' adalah 'malas'."),
    ("Lawan kata 'terang' adalah …", "gelap", "cerah", "bersih", "luas", "Antonim 'terang' adalah 'gelap'."),
    ("Kata yang maknanya sama dengan 'besar' adalah …", "raya", "kecil", "sempit", "rendah", "'Besar' bersinonim dengan 'raya' (mis. jalan raya)."),
    ("Lawan kata 'naik' adalah …", "turun", "berangkat", "tiba", "jalan", "Antonim 'naik' adalah 'turun'."),
    ("Kata 'sungai' termasuk kosakata khusus bidang …", "alam dan lingkungan", "olahraga", "musik", "kendaraan", "Sungai adalah bagian lingkungan alam."),
    ("Kata 'dokter', 'pasien', dan 'obat' termasuk kosakata bidang …", "kesehatan", "pertanian", "perdagangan", "transportasi", "Ketiganya berkaitan dengan kesehatan."),
    ("Kata 'padi', 'sawah', dan 'petani' termasuk kosakata bidang …", "pertanian", "kesehatan", "olahraga", "teknologi", "Ketiganya berkaitan dengan pertanian."),
    ("Kata yang maknanya sama dengan 'melihat' adalah …", "memandang", "mendengar", "meraba", "mencium", "'Melihat' bersinonim dengan 'memandang'."),
    ("Lawan kata 'awal' adalah …", "akhir", "mula", "pertama", "permulaan", "Antonim 'awal' adalah 'akhir'."),
    ("Kata 'perpustakaan' berarti tempat untuk …", "menyimpan dan meminjam buku", "menjual sayur", "memperbaiki kendaraan", "berlatih berenang", "Perpustakaan adalah tempat menyimpan dan meminjam buku."),
]
SD_UNGKAPAN = [
    ("Ungkapan 'ringan tangan' berarti …", "suka menolong", "tangannya kecil", "cepat marah", "suka memukul", "'Ringan tangan' berarti suka menolong orang lain."),
    ("Ungkapan 'besar hati' berarti …", "bangga dan gembira", "hatinya besar", "mudah marah", "sangat sedih", "'Besar hati' berarti merasa bangga/gembira."),
    ("Ungkapan 'buah tangan' berarti …", "oleh-oleh", "tangan yang berbuah", "hasil kebun", "pekerjaan tangan", "'Buah tangan' berarti oleh-oleh dari perjalanan."),
    ("Ungkapan 'kutu buku' berarti …", "orang yang gemar membaca", "serangga di buku", "penjual buku", "penulis buku", "'Kutu buku' adalah sebutan orang yang sangat gemar membaca."),
    ("Ungkapan 'panjang tangan' berarti …", "suka mencuri", "tangannya panjang", "suka menolong", "rajin bekerja", "'Panjang tangan' berarti suka mencuri."),
    ("Ungkapan 'naik daun' berarti …", "menjadi terkenal", "memanjat pohon", "daunnya naik", "menjadi layu", "'Naik daun' berarti mulai terkenal/populer."),
    ("Ungkapan 'tangan kanan' dalam kalimat 'Ia menjadi tangan kanan kepala sekolah' berarti …", "orang kepercayaan", "tangan sebelah kanan", "penulis surat", "penjaga pintu", "'Tangan kanan' berarti orang kepercayaan/pembantu utama."),
    ("Ungkapan 'mata air' berarti …", "sumber air", "mata yang berair", "air mata", "sumur besar", "'Mata air' adalah sumber air yang keluar dari tanah."),
    ("Ungkapan 'keras kepala' berarti …", "sulit dinasihati", "kepalanya keras", "pandai berpikir", "cepat mengerti", "'Keras kepala' berarti tidak mau menurut nasihat."),
    ("Ungkapan 'lapang dada' berarti …", "sabar menerima", "dadanya lebar", "mudah tersinggung", "sangat gembira", "'Lapang dada' berarti sabar dan ikhlas menerima."),
]
SD_PUISI = [
    ("Pagi di Sawah\nMentari naik perlahan,\nembun berkilau di daun padi.\nPetani berjalan membawa cangkul,\nsenyumnya menyambut hari.",
     "suasana pagi yang cerah dan penuh semangat", "hujan deras di malam hari",
     "kesedihan petani", "kebakaran di sawah"),
    ("Hujan Kecil\nRintik turun di atap rumah,\njalan basah berkilau cahaya.\nKami berlari sambil tertawa,\nsepatu kecil terciprat airnya.",
     "kegembiraan anak saat hujan kecil", "kemarahan karena banjir",
     "ketakutan pada petir", "kesunyian tengah malam"),
    ("Pohon Mangga\nDi halaman tumbuh pohon mangga,\ndahannya rindang menaungi kami.\nBuahnya manis saat musim tiba,\nburung kecil bernyanyi di pagi hari.",
     "keindahan dan manfaat pohon mangga", "bahaya menebang pohon",
     "kesedihan musim kemarau", "keramaian pasar buah"),
    ("Sungai Kami\nAir mengalir jernih sekali,\nikat kecil berenang di tepi.\nKami menjaga sungai tetap bersih,\nagar tetap indah setiap hari.",
     "menjaga kebersihan sungai", "membuang sampah ke sungai",
     "menangkap semua ikan", "membangun jembatan besar"),
]


def sd_bi_gen(grade, key):
    B = "Bahasa Indonesia"

    def info_text(f):
        r = f.rng
        tema = r.choice(["bank sampah", "kebun sekolah", "perpustakaan keliling", "posyandu"])
        nama = r.choice(NAMES)
        hari = r.choice(["Senin", "Rabu", "Jumat", "Sabtu"])
        jumlah = r.randint(12, 60)
        jumlah2 = jumlah + r.randint(3, 25)
        teks = (f"Setiap {hari}, {nama} dan teman-temannya berkumpul di {r.choice(PLACES)} "
                f"untuk kegiatan {tema}. Pada minggu pertama, peserta yang datang ada {jumlah} anak. "
                f"Minggu berikutnya peserta bertambah menjadi {jumlah2} anak karena banyak anak "
                f"mengajak temannya. Kegiatan dimulai pukul {r.choice(['07.00','08.00','15.30'])} "
                f"dan dipandu oleh {r.choice(['Bu Guru','Pak RT','Kak Sari','Bu Bidan'])}. "
                f"Anak-anak belajar bekerja sama dan menjaga kebersihan lingkungan.")
        return teks, tema, nama, hari, jumlah, jumlah2

    def fiksi_text(f):
        r = f.rng
        nama, teman = r.sample(NAMES, 2)
        sifat, tindakan, masalah, hasil = r.choice([
            ("penolong", f"membantu {teman} membawa buku yang jatuh", "buku-buku berserakan di lantai",
             f"{teman} berterima kasih dan mereka menjadi sahabat"),
            ("jujur", "mengembalikan dompet yang ia temukan kepada guru", "ia menemukan dompet di halaman",
             "pemilik dompet memuji kejujurannya"),
            ("tekun", "berlatih membaca setiap sore", "ia belum lancar membaca cerita",
             "ia akhirnya berani membaca di depan kelas"),
            ("peduli", "menyiram tanaman yang layu setiap pagi", "tanaman kelas mulai layu",
             "tanaman tumbuh segar kembali"),
        ])
        teks = (f"{nama} adalah anak yang {sifat}. Suatu hari, {masalah}. "
                f"Tanpa menunggu disuruh, {nama} segera {tindakan}. "
                f"Akhirnya, {hasil}. Guru dan teman-temannya merasa bangga kepada {nama}.")
        return teks, nama, sifat, masalah, hasil

    def gen(f, level):
        r, hard = f.rng, level == "lebih-sulit"
        k = key
        if k == "teks_jamak":
            k = r.choice(["tekstual_info", "evaluasi", "sebab_ungkapan"])
            if r.random() < 0.5:
                # membandingkan dua teks pendek (teks jamak sederhana)
                a, b = r.sample(["taman baca", "kebun sekolah", "bank sampah", "sanggar tari"], 2)
                ja, jb = r.randint(10, 40), r.randint(10, 40)
                if ja == jb:
                    raise ValueError("seri")
                teks = (f"Teks 1: Kegiatan {a} diikuti {ja} anak setiap Sabtu.\n"
                        f"Teks 2: Kegiatan {b} diikuti {jb} anak setiap Minggu.")
                lebih = a if ja > jb else b
                return f.q("Berdasarkan kedua teks, kegiatan yang pesertanya lebih banyak adalah …",
                           lebih, [x for x in [a, b, "keduanya sama banyak", "tidak dapat diketahui"]
                                   if x != lebih][:3],
                           f"{a} diikuti {ja} anak dan {b} diikuti {jb} anak; yang lebih banyak adalah {lebih}.",
                           "Membandingkan dua teks", B, level, stimulus=teks)
        if k == "tekstual_info":
            teks, tema, nama, hari, j1, j2 = info_text(f)
            kind = r.choice(["hari", "jumlah", "sebab_bertambah", "ide_pokok"])
            if kind == "hari":
                return f.q(f"Kegiatan {tema} dilaksanakan setiap hari …", hari,
                           [d for d in ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu"] if d != hari][:3],
                           f"Teks menyebut kegiatan dilakukan setiap {hari}.",
                           "Informasi tersurat", B, level, stimulus=teks)
            if kind == "jumlah":
                return f.num("Berapa peserta kegiatan pada minggu kedua?", j2,
                             f"Teks menyebut peserta minggu kedua ada {j2} anak.",
                             "Informasi tersurat", B, level, stimulus=teks, unit="anak")
            if kind == "sebab_bertambah":
                return f.q("Mengapa peserta kegiatan bertambah pada minggu kedua?",
                           "Banyak anak mengajak temannya",
                           ["Kegiatan dipindah tempatnya", "Peserta diberi hadiah uang",
                            "Kegiatan dilakukan lebih pagi"],
                           "Teks menyatakan peserta bertambah karena banyak anak mengajak temannya.",
                           "Sebab-akibat tersurat", B, level, stimulus=teks)
            return f.q("Ide pokok teks tersebut adalah …",
                       f"Kegiatan {tema} yang diikuti anak-anak",
                       ["Cara membuat kerajinan tangan", "Liburan ke pantai bersama keluarga",
                        "Pertandingan olahraga antarsekolah"],
                       f"Seluruh teks menceritakan kegiatan {tema} dan pesertanya.",
                       "Ide pokok", B, level, stimulus=teks)
        if k == "inferensial_fiksi":
            teks, nama, sifat, masalah, hasil = fiksi_text(f)
            kind = r.choice(["sifat", "amanat", "sebab", "prediksi"])
            sifat_lain = [s for s in ["penolong", "jujur", "tekun", "peduli", "pemalas", "sombong"]
                          if s != sifat][:3]
            if kind == "sifat":
                return f.q(f"Sifat {nama} dalam cerita adalah …", sifat, sifat_lain,
                           f"Tindakan {nama} menunjukkan sifat {sifat}.",
                           "Tokoh dan sifat", B, level, stimulus=teks)
            if kind == "amanat":
                return f.q("Amanat cerita tersebut adalah …",
                           f"Kita hendaknya bersikap {sifat} seperti {nama}",
                           ["Kita boleh menunggu disuruh guru", "Kita tidak perlu membantu teman",
                            "Kita harus selalu menang sendiri"],
                           f"Cerita meneladankan sikap {sifat} melalui tokoh {nama}.",
                           "Amanat", B, level, stimulus=teks)
            if kind == "sebab":
                return f.q(f"Mengapa guru dan teman-teman bangga kepada {nama}?",
                           f"Karena {nama} bersikap {sifat}",
                           ["Karena ia datang paling pagi", "Karena ia memakai baju baru",
                            "Karena ia memenangkan lomba lari"],
                           f"Kebanggaan itu muncul setelah {nama} menunjukkan sikap {sifat}.",
                           "Sebab peristiwa", B, level, stimulus=teks)
            return f.q("Peristiwa yang paling mungkin terjadi setelah cerita berakhir adalah …",
                       f"Teman-teman meniru sikap {sifat} {nama}",
                       [f"{nama} dimarahi guru tanpa sebab", "Sekolah ditutup selamanya",
                        "Semua anak berhenti berteman"],
                       f"Keteladanan {nama} yang {sifat} wajar ditiru teman-temannya.",
                       "Prediksi lanjutan", B, level, stimulus=teks)
        if k == "kosakata_bagan":
            if r.random() < 0.5:
                return pick_bank(f, SD_SINONIM, "Kosakata", B, level)
            hari = ["Senin", "Selasa", "Rabu", "Kamis"]
            kegiatan = r.sample(["membaca cerita", "berlatih menari", "bermain bola",
                                 "menggambar", "bernyanyi", "berkebun"], 4)
            tabel = "Jadwal kegiatan sore:\n" + "\n".join(
                f"{h}: {kg}" for h, kg in zip(hari, kegiatan))
            i = r.randrange(4)
            return f.q(f"Kegiatan pada hari {hari[i]} adalah …", kegiatan[i],
                       [x for x in kegiatan if x != kegiatan[i]],
                       f"Tabel jadwal menunjukkan {hari[i]}: {kegiatan[i]}.",
                       "Membaca bagan/tabel", B, level, stimulus=tabel)
        if k == "sebab_ungkapan":
            if r.random() < 0.55:
                return pick_bank(f, SD_UNGKAPAN, "Makna ungkapan", B, level)
            teks, nama, sifat, masalah, hasil = fiksi_text(f)
            return f.q("Akibat dari tindakan tokoh utama dalam cerita adalah …",
                       hasil[0].upper() + hasil[1:],
                       ["Semua teman menjauhinya", "Guru menghukum seluruh kelas",
                        "Kegiatan sekolah dibatalkan"],
                       "Teks menutup cerita dengan akibat tersebut.",
                       "Sebab-akibat", B, level, stimulus=teks)
        if k == "evaluasi":
            teks, tema, nama, hari, j1, j2 = info_text(f)
            kind = r.choice(["tidak_sesuai", "relevansi", "simpulan"])
            if kind == "tidak_sesuai":
                return f.q("Pernyataan yang TIDAK sesuai dengan teks adalah …",
                           f"Peserta kegiatan berkurang menjadi {j1 - 2} anak",
                           [f"Kegiatan dilakukan setiap {hari}",
                            f"Peserta minggu pertama ada {j1} anak",
                            f"Peserta minggu kedua ada {j2} anak"],
                           f"Teks menyebut peserta justru bertambah dari {j1} menjadi {j2} anak.",
                           "Kesesuaian informasi", B, level, stimulus=teks)
            if kind == "relevansi":
                return f.q("Sikap yang dapat ditiru dari teks untuk kehidupan sehari-hari adalah …",
                           "Bekerja sama dan menjaga kebersihan lingkungan",
                           ["Mengajak teman membolos", "Membuang sampah sembarangan",
                            "Datang terlambat setiap kegiatan"],
                           "Teks menekankan kerja sama dan kebersihan lingkungan.",
                           "Relevansi keseharian", B, level, stimulus=teks)
            return f.q("Simpulan yang tepat dari teks adalah …",
                       f"Kegiatan {tema} makin diminati anak-anak",
                       [f"Kegiatan {tema} akan segera dihentikan",
                        "Anak-anak tidak suka berkumpul",
                        "Peserta kegiatan hanya orang dewasa"],
                       f"Peserta bertambah dari {j1} menjadi {j2} anak, tanda kegiatan makin diminati.",
                       "Simpulan", B, level, stimulus=teks)
        # puisi_fiksi
        if r.random() < 0.6:
            puisi, isi, d1, d2, d3 = r.choice(SD_PUISI)
            kind = r.choice(["isi", "perasaan"])
            if kind == "isi":
                return f.q("Isi puisi tersebut adalah …", isi, [d1, d2, d3],
                           "Baris-baris puisi menggambarkan hal tersebut.",
                           "Isi puisi", B, level, stimulus=puisi)
            return f.q("Perasaan yang terasa dalam puisi tersebut adalah …",
                       "gembira dan bersemangat",
                       ["marah dan kecewa", "takut dan cemas", "sedih dan menyesal"],
                       "Pilihan kata dalam puisi menunjukkan suasana gembira.",
                       "Respons emosional puisi", B, level, stimulus=puisi)
        teks, nama, sifat, masalah, hasil = fiksi_text(f)
        return f.q(f"Perasaan {nama} pada akhir cerita kemungkinan besar adalah …",
                   "senang dan bangga",
                   ["marah dan kecewa", "takut dan bingung", "sedih dan menyesal"],
                   f"Setelah {hasil}, {nama} wajar merasa senang dan bangga.",
                   "Perasaan tokoh", B, level, stimulus=teks)
    return gen


# ------------------------------------------------------------- kurikulum SD
# (kunci generator, mapel, topik, kompetensi, target, materi, contoh, elemen bank lama)
SD_WEEKS = {
    1: ("bilangan_dasar", "Matematika", "Bilangan: operasi hitung, nilai tempat, pola",
        "Pengetahuan-pemahaman dan aplikasi bilangan cacah",
        "Menghitung operasi campuran sederhana dan membaca nilai tempat dengan tepat.",
        "<strong>Bilangan cacah</strong> dibaca menurut nilai tempat: satuan, puluhan, ratusan, ribuan.<br>"
        "Operasi hitung dikerjakan dengan urutan: <strong>kali/bagi dulu</strong>, lalu tambah/kurang.<br>"
        "Pola bilangan dicari dari selisih tetap antarsuku.",
        [("4 pak × 15 buku, dibagikan ke 12 anak", "4 × 15 = 60; 60 : 12 = 5 buku per anak."),
         ("Nilai tempat angka 7 pada 7.482", "7 berada di tempat ribuan.")],
        ["Bilangan"]),
    2: ("tekstual_info", "Bahasa Indonesia", "Teks informasi: informasi tersurat dan ide pokok",
        "Tekstual: menemukan informasi tersurat; Inferensial: ide pokok",
        "Menemukan siapa, kapan, dan berapa dalam teks informasi serta menentukan ide pokoknya.",
        "Teks informasi menyampaikan fakta. <strong>Informasi tersurat</strong> tertulis jelas di teks: "
        "nama, hari, jumlah, tempat.<br><strong>Ide pokok</strong> adalah gagasan utama yang dibahas "
        "seluruh teks, bukan rincian kecilnya.",
        [("Teks tentang bank sampah tiap Sabtu", "Hari kegiatan = Sabtu (tersurat); ide pokok = kegiatan bank sampah anak-anak.")],
        ["Tekstual", "Inferensial"]),
    3: ("pecahan_persen", "Matematika", "Pecahan, desimal, dan persen",
        "Bilangan: pecahan senilai, membandingkan pecahan, relasi pecahan-desimal-persen",
        "Mengubah pecahan ke desimal/persen dan menghitung diskon sederhana.",
        "<strong>Pecahan senilai</strong>: pembilang dan penyebut dikali/dibagi bilangan yang sama.<br>"
        "Persen berarti per seratus: 25% = 25/100 = 0,25.<br>"
        "Diskon = persen × harga awal; bayar = harga awal − diskon.",
        [("Pecahan senilai 2/3", "2/3 × 2/2 = 4/6."),
         ("Diskon 25% dari Rp80.000", "Diskon Rp20.000; bayar Rp60.000.")],
        ["Bilangan"]),
    4: ("inferensial_fiksi", "Bahasa Indonesia", "Teks fiksi: tokoh, sifat, amanat",
        "Inferensial: menyimpulkan sifat tokoh, sebab peristiwa, amanat",
        "Menyimpulkan sifat tokoh dari tindakannya dan menentukan amanat cerita.",
        "Dalam teks fiksi, <strong>sifat tokoh</strong> disimpulkan dari tindakan dan ucapannya, "
        "tidak selalu tertulis langsung.<br><strong>Amanat</strong> adalah pesan baik yang dapat "
        "diteladani dari cerita.",
        [("Tokoh mengembalikan dompet temuan", "Sifatnya jujur; amanatnya: bersikap jujur.")],
        ["Inferensial", "Tekstual"]),
    5: ("kpk_fpb", "Matematika", "Kelipatan, faktor, KPK, dan FPB",
        "Bilangan: kelipatan/faktor, KPK dan FPB dalam konteks jadwal dan pengelompokan",
        "Menentukan KPK untuk kejadian bersama dan FPB untuk pengelompokan sama banyak.",
        "<strong>KPK</strong> dipakai untuk kejadian yang berulang bersama (jadwal, kedipan lampu).<br>"
        "<strong>FPB</strong> dipakai membagi benda ke kelompok sama banyak terbanyak tanpa sisa.",
        [("KPK 6 dan 8", "Kelipatan bersama pertama 24."),
         ("FPB 12 dan 18", "Faktor bersama terbesar 6.")],
        ["Bilangan"]),
    6: ("kosakata_bagan", "Bahasa Indonesia", "Kosakata dan membaca bagan/tabel",
        "Tekstual: kosakata umum-khusus, ikhtisar/bagan, informasi dari tabel",
        "Memahami makna kata dan membaca jadwal/tabel dengan teliti.",
        "<strong>Sinonim</strong> = kata bermakna sama; <strong>antonim</strong> = kata berlawanan makna.<br>"
        "Membaca tabel: cocokkan baris dan kolomnya, jangan tertukar hari/kegiatannya.",
        [("Sinonim 'gembira'", "Senang. Antonim 'rajin' adalah 'malas'.")],
        ["Tekstual"]),
    7: ("keliling_luas", "Matematika", "Keliling dan luas bangun datar",
        "Geometri dan pengukuran: keliling-luas persegi panjang, segitiga, gabungan",
        "Menghitung keliling dan luas, termasuk bangun gabungan, dengan satuan yang benar.",
        "Keliling persegi panjang = 2 × (p + l). Luas = p × l.<br>"
        "Luas segitiga = ½ × alas × tinggi.<br>"
        "Bangun gabungan dipecah menjadi bangun-bangun sederhana lalu dijumlahkan.",
        [("Taman 12 m × 8 m", "Luas = 96 m²; keliling = 40 m.")],
        ["Geometri dan Pengukuran"]),
    8: ("sebab_ungkapan", "Bahasa Indonesia", "Sebab-akibat dan makna ungkapan",
        "Inferensial: hubungan sebab-akibat, makna ungkapan dalam konteks",
        "Menjelaskan mengapa peristiwa terjadi dan memahami ungkapan bahasa.",
        "Peristiwa dalam teks sering berhubungan <strong>sebab-akibat</strong>: cari kata 'karena', "
        "'sehingga', 'akibatnya'.<br><strong>Ungkapan</strong> bermakna kiasan, misalnya 'ringan tangan' "
        "berarti suka menolong.",
        [("Ungkapan 'buah tangan'", "Berarti oleh-oleh, bukan tangan yang berbuah.")],
        ["Inferensial"]),
    9: ("volume_satuan", "Matematika", "Volume, satuan, waktu, dan kecepatan",
        "Geometri dan pengukuran: volume kubus-balok-gabungan, konversi satuan, durasi, kecepatan",
        "Menghitung volume dan mengubah satuan panjang/waktu dengan benar.",
        "Volume balok = p × l × t; volume kubus = s × s × s.<br>"
        "1 m = 100 cm; 1 jam = 60 menit.<br>Jarak = kecepatan × waktu.",
        [("Balok 5×4×3 cm", "Volume = 60 cm³."),
         ("2 m + 50 cm", "= 200 cm + 50 cm = 250 cm.")],
        ["Geometri dan Pengukuran"]),
    10: ("evaluasi", "Bahasa Indonesia", "Evaluasi teks: kesesuaian dan relevansi",
         "Evaluasi-apresiasi: kesesuaian antarunsur/informasi, relevansi dengan keseharian",
         "Menilai pernyataan yang sesuai/tidak sesuai dengan teks dan menarik simpulan.",
         "Saat mengevaluasi teks, <strong>periksa setiap pernyataan</strong> terhadap isi teks: "
         "sesuai, bertentangan, atau tidak dibahas.<br>Simpulan harus didukung bukti dalam teks.",
         [("Peserta naik 20 menjadi 35", "Simpulan: kegiatan makin diminati; pernyataan 'peserta berkurang' tidak sesuai.")],
         ["Evaluasi"]),
    11: ("data", "Matematika", "Data: tabel, diagram, dan rata-rata",
         "Data: membaca tabel/diagram batang/piktogram, total, selisih, rata-rata sederhana",
         "Membaca data dan mengambil kesimpulan yang didukung data.",
         "Data dibaca dari tabel/diagram: cari nilai terbesar, terkecil, total, dan selisih.<br>"
         "<strong>Rata-rata</strong> = jumlah semua data : banyak data.",
         [("Nilai 6, 8, 7, 9, 10", "Jumlah 40; rata-rata 40 : 5 = 8.")],
         ["Data"]),
    12: ("puisi_fiksi", "Bahasa Indonesia", "Puisi dan perasaan tokoh",
         "Evaluasi-apresiasi: isi puisi, respons emosional; Inferensial: perasaan tokoh",
         "Menentukan isi dan suasana puisi serta perasaan tokoh dalam cerita.",
         "Puisi menyampaikan perasaan lewat pilihan kata dan gambaran.<br>"
         "Perasaan tokoh disimpulkan dari peristiwa yang dialaminya di akhir cerita.",
         [("Puisi tentang pagi di sawah", "Isinya suasana pagi yang cerah; perasaannya gembira.")],
         ["Evaluasi", "Inferensial"]),
    13: ("kontekstual", "Matematika", "Soal cerita: uang, perbandingan, operasi campuran",
         "Aplikasi-penalaran: operasi campuran kontekstual, uang, perbandingan sederhana",
         "Menerjemahkan soal cerita menjadi operasi hitung yang tepat.",
         "Baca soal cerita perlahan: apa yang diketahui, apa yang ditanya.<br>"
         "Perbandingan a : b berarti jumlah bagian a + b; cari nilai satu bagian dulu.",
         [("Perbandingan 2 : 3, jumlah 25", "Satu bagian 5; bagian kedua 3 × 5 = 15.")],
         ["Bilangan", "Data"]),
    14: ("teks_jamak", "Bahasa Indonesia", "Membandingkan dua teks dan simpulan",
         "Tekstual-inferensial-evaluasi terpadu: teks jamak sederhana, simpulan dari data",
         "Membandingkan informasi dari dua teks pendek dan menyimpulkannya.",
         "Dua teks pendek dapat dibandingkan: apa yang sama, apa yang berbeda, mana yang lebih besar/"
         "lebih banyak.<br>Simpulan harus menyebut bukti angka/fakta dari kedua teks.",
         [("Teks 1: 25 anak; Teks 2: 18 anak", "Kegiatan teks 1 pesertanya lebih banyak.")],
         ["Tekstual", "Inferensial", "Evaluasi"]),
    15: ("campuran", "Matematika", "Penalaran campuran: bilangan, geometri, data",
         "Penalaran terpadu tiga elemen Matematika SD (simulasi mini)",
         "Menyelesaikan soal campuran dua-tiga langkah dengan strategi dan pemeriksaan satuan.",
         "Pekan penutup: campuran bilangan, geometri-pengukuran, dan data.<br>"
         "Strategi: tandai soal sulit, kerjakan yang mudah dulu, periksa satuan dan kewajaran jawaban.",
         [("Soal dua langkah", "Tulis langkah 1 dan 2 sebelum memilih jawaban.")],
         ["Bilangan", "Geometri dan Pengukuran", "Data"]),
}
SD_FOKUS = {
    4: "Fokus kelas 4: fondasi konsep dan hitungan satu-dua langkah dengan bilangan lebih kecil.",
    5: "Fokus kelas 5: teks 150–200 kata dan soal dua langkah; mulai menilai pernyataan benar/salah.",
    6: "Fokus kelas 6: kesiapan TKA (30 soal/75 menit per mapel pada ujian resmi); latihan berwaktu dan strategi menandai ragu.",
}


# ------------------------------------------------------------------ SMA Matematika
def sma_mat_gen(key):
    M = "Matematika"

    def gen(f, level):
        r, hard = f.rng, level == "lebih-sulit"
        if key == "aljabar":
            kind = r.choice(["spl", "program", "pertidaksamaan", "spl"])
            if kind == "spl":
                x, y = r.randint(3, 15), r.randint(2, 12)  # ribu rupiah
                a, b = r.randint(2, 5), r.randint(1, 4)
                c, d = r.randint(1, 4), r.randint(2, 5)
                if a * d == b * c:
                    raise ValueError("singular")
                t1, t2 = a * x + b * y, c * x + d * y
                barang = r.choice([("buku tulis", "pulpen"), ("roti", "susu kotak"),
                                   ("kaos", "topi"), ("apel", "jeruk")])
                stim = (f"Harga {a} {barang[0]} dan {b} {barang[1]} adalah {rp(t1*1000)}. "
                        f"Harga {c} {barang[0]} dan {d} {barang[1]} adalah {rp(t2*1000)}.")
                if hard:
                    e, g2 = r.randint(2, 6), r.randint(2, 6)
                    return f.num(f"Harga {e} {barang[0]} dan {g2} {barang[1]} adalah …",
                                 (e * x + g2 * y) * 1000,
                                 f"Dari SPL diperoleh harga {barang[0]} {rp(x*1000)} dan {barang[1]} "
                                 f"{rp(y*1000)}; total {e}×{rp(x*1000)} + {g2}×{rp(y*1000)} = {rp((e*x+g2*y)*1000)}.",
                                 "SPL kontekstual", M, level, stimulus=stim, money=True, step=5000)
                return f.num(f"Harga satu {barang[0]} adalah …", x * 1000,
                             f"Eliminasi/substitusi SPL memberi harga {barang[0]} {rp(x*1000)} "
                             f"dan {barang[1]} {rp(y*1000)}.",
                             "SPL kontekstual", M, level, stimulus=stim, money=True, step=2000)
            if kind == "program":
                # maks z = px + qy, x+y<=S, x<=X, y<=Y ; optimum di pojok
                S = r.choice([40, 50, 60, 80])
                X = S - r.choice([10, 15, 20])
                p, q = r.choice([(3, 5), (4, 6), (5, 4), (6, 4), (2, 5)])
                # q>p: y sebanyak mungkin -> y=S-X? batas y<=S, x<=X, x+y<=S
                if q > p:
                    xo, yo = 0, S
                else:
                    xo, yo = X, S - X
                z = p * xo + q * yo
                return f.num(f"Sebuah kios membuat dua produk dengan keuntungan {p} ribu dan {q} ribu rupiah per unit. "
                             f"Total produksi paling banyak {S} unit dan produk pertama paling banyak {X} unit. "
                             f"Keuntungan maksimum (ribu rupiah) adalah …", z,
                             f"Uji titik pojok daerah layak; optimum di ({xo},{yo}) memberi "
                             f"{p}×{xo} + {q}×{yo} = {z} ribu rupiah.",
                             "Program linear", M, level, step=20)
            a, b = r.randint(2, 6), r.randint(5, 30)
            batas = a * r.randint(3, 12)
            return f.num(f"Batas nilai x yang memenuhi {a}x + {b} ≤ {batas + b} adalah x ≤ …",
                         batas // a,
                         f"{a}x ≤ {batas}; x ≤ {batas//a}.",
                         "Pertidaksamaan linear", M, level)
        if key == "fungsi_barisan":
            kind = r.choice(["fungsi", "komposisi", "aritmetika", "geometri", "bunga"])
            if kind == "fungsi":
                a, b, x = r.randint(2, 7), r.randint(-5, 9), r.randint(2, 9)
                if hard:
                    return f.num(f"Jika f(x) = {a}x + {b}, nilai x yang membuat f(x) = {a*x+b} adalah …",
                                 x, f"{a}x + {b} = {a*x+b} → {a}x = {a*x} → x = {x}.",
                                 "Fungsi linear (invers)", M, level)
                return f.num(f"Jika f(x) = {a}x + {b}, maka f({x}) = …", a * x + b,
                             f"f({x}) = {a}×{x} + {b} = {a*x+b}.", "Fungsi linear", M, level)
            if kind == "komposisi":
                a, b, c, x = r.randint(2, 5), r.randint(1, 6), r.randint(1, 8), r.randint(1, 6)
                # f(x)=ax+b, g(x)=x+c ; (f∘g)(x)
                val = a * (x + c) + b
                return f.num(f"Jika f(x) = {a}x + {b} dan g(x) = x + {c}, maka (f∘g)({x}) = …",
                             val, f"g({x}) = {x+c}; f({x+c}) = {a}×{x+c} + {b} = {val}.",
                             "Komposisi fungsi", M, level)
            if kind == "aritmetika":
                a, d, n = r.randint(3, 20), r.randint(2, 9), r.randint(8, 20)
                if hard:
                    sn = n * (2 * a + (n - 1) * d) // 2
                    return f.num(f"Barisan aritmetika suku pertama {a} dan beda {d}. "
                                 f"Jumlah {n} suku pertama adalah …", sn,
                                 f"S{n} = {n}/2 × (2×{a} + {n-1}×{d}) = {sn}.",
                                 "Deret aritmetika", M, level, step=10)
                return f.num(f"Produksi minggu pertama {a} unit dan bertambah {d} unit tiap minggu. "
                             f"Produksi minggu ke-{n} adalah …", a + (n - 1) * d,
                             f"U{n} = {a} + {n-1}×{d} = {a+(n-1)*d}.",
                             "Barisan aritmetika kontekstual", M, level)
            if kind == "geometri":
                a, rasio, n = r.randint(2, 9), r.choice([2, 3]), r.randint(4, 7)
                return f.num(f"Barisan geometri suku pertama {a} dan rasio {rasio}. "
                             f"Suku ke-{n} adalah …", a * rasio ** (n - 1),
                             f"U{n} = {a} × {rasio}^{n-1} = {a*rasio**(n-1)}.",
                             "Barisan geometri", M, level, step=a * rasio ** (n - 2))
            modal = r.choice([1000000, 2000000, 5000000])
            persen, tahun = r.choice([5, 10, 20]), r.randint(2, 3)
            akhir = modal * (1 + persen / 100) ** tahun
            return f.num(f"Modal {rp(modal)} disimpan dengan bunga majemuk {persen}% per tahun. "
                         f"Setelah {tahun} tahun, modal menjadi …", int(round(akhir)),
                         f"{rp(modal)} × (1,{persen:02d})^{tahun} = {rp(int(round(akhir)))}.",
                         "Bunga majemuk", M, level, money=True, step=modal // 10)
        if key == "data_peluang":
            kind = r.choice(["mean", "median", "kombinasi", "peluang", "modus"])
            if kind in ("mean", "median", "modus"):
                base = r.randint(60, 85)
                data = sorted(base + d for d in r.sample([-15, -10, -5, 0, 5, 10, 15], 5))
                stim = "Nilai ulangan lima siswa: " + ", ".join(map(str, data)) + "."
                if kind == "mean":
                    if sum(data) % 5:
                        raise ValueError("mean tak bulat")
                    return f.num("Rata-rata nilai kelima siswa adalah …", sum(data) // 5,
                                 f"Jumlah {sum(data)} : 5 = {sum(data)//5}.",
                                 "Pemusatan data", M, level, stimulus=stim)
                if kind == "median":
                    return f.num("Median nilai kelima siswa adalah …", data[2],
                                 f"Data terurut {data}; nilai tengah {data[2]}.",
                                 "Pemusatan data", M, level, stimulus=stim)
                # modus: buat data berulang
                m = r.randint(55, 90)
                data = sorted([m, m, m + 5, m - 5, m + 10])
                stim = "Nilai ulangan lima siswa: " + ", ".join(map(str, data)) + "."
                return f.num("Modus nilai kelima siswa adalah …", m,
                             f"Nilai {m} muncul dua kali, paling sering.",
                             "Pemusatan data", M, level, stimulus=stim)
            if kind == "kombinasi":
                n, k = r.choice([(6, 2), (7, 2), (8, 2), (8, 3), (9, 2), (10, 2), (10, 3)])
                val = math.comb(n, k)
                return f.num(f"Dari {n} siswa akan dipilih {k} siswa sebagai perwakilan. "
                             f"Banyak cara memilih adalah …", val,
                             f"Kombinasi C({n},{k}) = {val} cara (urutan tidak penting).",
                             "Kombinasi", M, level, step=max(2, val // 5))
            merah, biru = r.randint(3, 8), r.randint(2, 7)
            if hard:
                # dua bola merah tanpa pengembalian, jawab pembilang dari pecahan sederhana? pakai persen bulat tidak selalu.
                # gunakan peluang satu bola bukan merah setelah satu merah terambil
                sisa_m, total = merah - 1, merah + biru - 1
                frac = Fraction(biru, total)
                return f.q(f"Sebuah kantong berisi {merah} bola merah dan {biru} bola biru. "
                           f"Satu bola merah sudah diambil dan tidak dikembalikan. "
                           f"Peluang bola berikutnya biru adalah …",
                           f"{frac.numerator}/{frac.denominator}",
                           [f"{biru}/{merah+biru}", f"{sisa_m}/{total}", f"{biru}/{total+1}"],
                           f"Sisa bola {total}, bola biru tetap {biru}; peluang {biru}/{total}.",
                           "Peluang majemuk", M, level)
            frac = Fraction(merah, merah + biru)
            return f.q(f"Sebuah kantong berisi {merah} bola merah dan {biru} bola biru. "
                       f"Peluang terambil bola merah adalah …",
                       f"{frac.numerator}/{frac.denominator}",
                       [f"{biru}/{merah+biru}", f"{merah}/{biru}", f"{merah+1}/{merah+biru}"],
                       f"Peluang = {merah}/({merah}+{biru}) = {merah}/{merah+biru}.",
                       "Peluang tunggal", M, level)
        # geometri_trig
        kind = r.choice(["transformasi", "pythagoras", "trig", "pangkat", "luas_volume"])
        if kind == "transformasi":
            x, y = r.randint(-6, 8), r.randint(-6, 8)
            a, b = r.randint(-5, 5), r.randint(-5, 5)
            if hard:
                # refleksi terhadap sumbu-x lalu translasi
                hx, hy = x + a, -y + b
                correct = f"({hx}, {hy})"
                ds = [f"({x+a}, {y+b})", f"({-x+a}, {y+b})", f"({hx}, {hy+2})"]
                return f.q(f"Titik P({x}, {y}) dicerminkan terhadap sumbu-x, lalu digeser "
                           f"sejauh ({a}, {b}). Bayangan akhirnya adalah …", correct, ds,
                           f"Cermin sumbu-x: ({x}, {-y}); digeser ({a},{b}) menjadi ({hx}, {hy}).",
                           "Transformasi geometri", M, level)
            correct = f"({x+a}, {y+b})"
            ds = [f"({x-a}, {y-b})", f"({x+b}, {y+a})", f"({x+a}, {y-b})"]
            return f.q(f"Titik P({x}, {y}) digeser sejauh ({a}, {b}). Bayangannya adalah …",
                       correct, ds, f"({x}+{a}, {y}+{b}) = ({x+a}, {y+b}).",
                       "Translasi", M, level)
        if kind == "pythagoras":
            a, b, c = r.choice([(3, 4, 5), (6, 8, 10), (5, 12, 13), (9, 12, 15), (8, 15, 17)])
            skala = r.randint(1, 4)
            return f.num(f"Sebuah tangga bersandar pada dinding. Kaki tangga berjarak {a*skala} m dari dinding "
                         f"dan ujung tangga mencapai tinggi {b*skala} m. Panjang tangga adalah …",
                         c * skala,
                         f"Pythagoras: √({a*skala}² + {b*skala}²) = {c*skala} m.",
                         "Pythagoras kontekstual", M, level, unit="m")
        if kind == "trig":
            sudut, nilai = r.choice([(30, "1/2"), (45, "√2/2"), (60, "√3/2")])
            fungsi = r.choice(["sin", "cos"])
            tabel = {("sin", 30): "1/2", ("sin", 45): "√2/2", ("sin", 60): "√3/2",
                     ("cos", 30): "√3/2", ("cos", 45): "√2/2", ("cos", 60): "1/2"}
            correct = tabel[(fungsi, sudut)]
            ds = [v for v in ["1/2", "√2/2", "√3/2", "1"] if v != correct][:3]
            return f.q(f"Nilai {fungsi} {sudut}° adalah …", correct, ds,
                       f"Perbandingan trigonometri sudut istimewa: {fungsi} {sudut}° = {correct}.",
                       "Trigonometri sudut istimewa", M, level)
        if kind == "pangkat":
            a, m, n = r.randint(2, 5), r.randint(2, 5), r.randint(2, 4)
            if hard:
                return f.num(f"Nilai dari {a}^{m} × {a}^{n} : {a}^{n} adalah …", a ** m,
                             f"Pangkat dijumlah lalu dikurang: {a}^({m}+{n}−{n}) = {a}^{m} = {a**m}.",
                             "Bilangan berpangkat", M, level, step=a ** (m - 1))
            k = r.choice([2, 3, 4, 5])
            return f.num(f"Nilai dari √{(a*k)**2} adalah …", a * k,
                         f"√{(a*k)**2} = {a*k} karena {a*k}² = {(a*k)**2}.",
                         "Bentuk akar", M, level)
        p, l, t = r.randint(4, 12), r.randint(3, 9), r.randint(3, 10)
        return f.num(f"Sebuah akuarium berbentuk balok {p} dm × {l} dm × {t} dm diisi air penuh. "
                     f"Volume airnya adalah …", p * l * t,
                     f"Volume = {p} × {l} × {t} = {p*l*t} dm³ (= liter).",
                     "Volume bangun ruang", M, level, unit="liter")
    return gen



# ------------------------------------------------------- SMA Bahasa Indonesia
SMA_SERAPAN = [
    ("Kata serapan yang baku dari 'activity' adalah …", "aktivitas", "aktifitas", "aktipitas", "aktivita", "Bentuk baku serapan activity adalah aktivitas."),
    ("Kata serapan yang baku dari 'system' adalah …", "sistem", "sistim", "system", "sisteme", "Bentuk baku serapan system adalah sistem."),
    ("Kata serapan yang baku dari 'quality' adalah …", "kualitas", "kwalitas", "kualita", "qualitas", "Bentuk baku serapan quality adalah kualitas."),
    ("Kata serapan yang baku dari 'analysis' adalah …", "analisis", "analisa", "analisisme", "analise", "Bentuk baku serapan analysis adalah analisis."),
    ("Kata serapan yang baku dari 'technique' adalah …", "teknik", "tehnik", "tekhnik", "teknike", "Bentuk baku serapan technique adalah teknik."),
    ("Kata serapan yang baku dari 'schedule' adalah …", "jadwal", "skedul", "jadual", "scedule", "Padanan baku schedule adalah jadwal."),
    ("Kata serapan yang baku dari 'effective' adalah …", "efektif", "efektip", "epektif", "effectif", "Bentuk baku serapan effective adalah efektif."),
    ("Kata serapan yang baku dari 'risk' adalah …", "risiko", "resiko", "risiku", "riskoe", "Bentuk baku serapan risk adalah risiko."),
    ("Kata serapan yang baku dari 'photo' adalah …", "foto", "photo", "poto", "foth o".replace(" ", ""), "Bentuk baku serapan photo adalah foto."),
    ("Kata serapan yang baku dari 'certificate' adalah …", "sertifikat", "sertipikat", "certifikat", "sertifikate", "Bentuk baku serapan certificate adalah sertifikat."),
]
SMA_KALIMAT = [
    ("Kalimat yang paling efektif adalah …", "Para siswa mengikuti upacara dengan tertib.",
     "Para siswa-siswa mengikuti upacara dengan tertib sekali.", "Siswa-siswa pada mengikuti upacara dengan tertibnya.",
     "Para siswa mengikuti upacara secara tertib sekali.", "Kata 'para' sudah menunjukkan jamak; kalimat pertama ringkas dan baku."),
    ("Kalimat yang paling efektif adalah …", "Ia pergi ke sekolah naik sepeda.",
     "Ia pergi ke sekolah dengan naik sepeda.", "Ia pergi menuju ke sekolah naik sepeda.",
     "Ia pergi ke sekolahnya naik sepeda.", "Kata 'dengan' dan 'menuju' mubazir pada pilihan lain."),
    ("Konjungsi yang tepat untuk menyatakan pertentangan adalah …", "namun", "karena", "sehingga", "agar",
     "'Namun' menyatakan pertentangan; 'karena' sebab, 'sehingga' akibat, 'agar' tujuan."),
    ("Konjungsi yang tepat untuk menyatakan sebab adalah …", "karena", "tetapi", "melainkan", "padahal",
     "'Karena' menyatakan sebab; pilihan lain menyatakan pertentangan."),
    ("Kalimat yang menggunakan kata baku adalah …", "Jadwal ujian diumumkan melalui situs resmi sekolah.",
     "Jadual ujian diumumkan melalui situs resmi sekolah.", "Skedul ujian diumumkan melalui situs resmi sekolah.",
     "Jadwal ujian diumumkan lewat situs resmi sekolahnya.", "'Jadwal' adalah bentuk baku."),
    ("Penulisan kata depan yang benar terdapat pada kalimat …", "Buku itu ada di atas meja.",
     "Buku itu ada diatas meja.", "Buku itu ada di-atas meja.", "Buku itu ada diatas-meja.",
     "Kata depan 'di' ditulis terpisah dari kata yang mengikutinya."),
]


def sma_bi_gen(key):
    B = "Bahasa Indonesia"

    def info_pair(f):
        r = f.rng
        topik_data = r.choice([
            ("pengguna perpustakaan digital", "siswa"), ("peserta bank sampah", "warga"),
            ("pengunjung taman baca", "anak"), ("anggota koperasi sekolah", "siswa")])
        a = r.randint(120, 480)
        b = a + r.choice([-60, -40, 50, 80, 120])
        if b <= 0:
            raise ValueError("negatif")
        teks = (f"Teks 1: Pada tahun 2024, {topik_data[0]} tercatat {a} {topik_data[1]}. "
                f"Program ini berjalan setiap pekan dengan pendampingan guru dan relawan.\n"
                f"Teks 2: Pada tahun 2025, jumlahnya menjadi {b} {topik_data[1]}. "
                f"Kenaikan/penurunan ini dikaitkan dengan jadwal kegiatan yang lebih teratur "
                f"dan promosi melalui kelas-kelas.")
        return teks, topik_data, a, b

    def gen(f, level):
        r, hard = f.rng, level == "lebih-sulit"
        if key == "teks_jamak":
            teks, (nama, satuan), a, b = info_pair(f)
            kind = r.choice(["banding", "selisih", "simpulan", "bagan"])
            if kind == "banding":
                benar = "bertambah" if b > a else "berkurang"
                return f.q(f"Berdasarkan kedua teks, jumlah {nama} pada 2025 dibandingkan 2024 adalah …",
                           benar, [x for x in ["bertambah", "berkurang", "tetap", "tidak dapat diketahui"]
                                   if x != benar],
                           f"2024: {a} {satuan}; 2025: {b} {satuan}; jumlahnya {benar}.",
                           "Sintesis teks jamak", B, level, stimulus=teks)
            if kind == "selisih":
                return f.num(f"Selisih jumlah {nama} tahun 2025 dan 2024 adalah …", abs(b - a),
                             f"|{b} − {a}| = {abs(b-a)} {satuan}.",
                             "Membaca data teks jamak", B, level, stimulus=teks, unit=satuan)
            if kind == "simpulan":
                arah = "meningkat" if b > a else "menurun"
                return f.q("Simpulan yang didukung kedua teks adalah …",
                           f"Jumlah {nama} {arah} dari 2024 ke 2025",
                           ["Program dihentikan pada 2025", "Semua peserta adalah guru",
                            "Jadwal kegiatan tidak berpengaruh sama sekali"],
                           f"Data berubah dari {a} menjadi {b} {satuan}.",
                           "Simpulan teks jamak", B, level, stimulus=teks)
            return f.q("Bagan yang paling tepat merangkum kedua teks adalah …",
                       f"2024: {a} {satuan} → 2025: {b} {satuan}",
                       [f"2024: {b} {satuan} → 2025: {a} {satuan}",
                        f"2024 dan 2025 sama-sama {a} {satuan}",
                        f"2025: {a+b} {satuan}"],
                       "Bagan harus memuat angka tahun dan jumlah yang sesuai teks.",
                       "Kerangka/bagan teks", B, level, stimulus=teks)
        if key == "inferensi":
            tema, sebab, akibat = r.choice([
                ("menanam pohon di halaman sekolah", "akar pohon menahan air hujan",
                 "genangan di halaman berkurang"),
                ("membaca 15 menit sebelum pelajaran", "kosakata siswa bertambah",
                 "siswa lebih mudah memahami soal cerita"),
                ("memilah sampah organik dan anorganik", "sampah organik dapat dikomposkan",
                 "volume sampah ke TPA menurun"),
                ("berangkat lebih awal ke sekolah", "jalan belum terlalu ramai",
                 "siswa tiba sebelum bel masuk"),
            ])
            nama = r.choice(NAMES)
            teks = (f"{nama} dan teman-temannya membiasakan {tema}. Kebiasaan ini dilakukan "
                    f"teratur setiap pekan. Karena {sebab}, perlahan-lahan {akibat}. "
                    f"Guru menilai kebiasaan kecil yang konsisten memberi hasil nyata.")
            kind = r.choice(["ide_pokok", "sebab", "prediksi", "hubungan"])
            if kind == "ide_pokok":
                return f.q("Ide pokok teks tersebut adalah …",
                           f"Manfaat kebiasaan {tema}",
                           ["Cara membuat jadwal pelajaran", "Sejarah berdirinya sekolah",
                            "Pertandingan antarkelas"],
                           "Seluruh paragraf membahas kebiasaan itu dan manfaatnya.",
                           "Ide pokok", B, level, stimulus=teks)
            if kind == "sebab":
                return f.q(f"Mengapa {akibat}?",
                           f"Karena {sebab}",
                           ["Karena guru memberi hukuman", "Karena kegiatan dihentikan",
                            "Karena musim berganti tiba-tiba"],
                           "Hubungan sebab-akibat dinyatakan eksplisit dalam teks.",
                           "Hubungan sebab-akibat", B, level, stimulus=teks)
            if kind == "prediksi":
                return f.q("Prediksi yang paling masuk akal bila kebiasaan itu diteruskan adalah …",
                           "Manfaatnya akan makin terasa",
                           ["Kebiasaan itu pasti gagal", "Tidak ada perubahan apa pun",
                            "Sekolah akan ditutup"],
                           "Teks menunjukkan hasil nyata dari konsistensi.",
                           "Prediksi lanjutan", B, level, stimulus=teks)
            return f.q("Hubungan antarkalimat dalam teks tersebut adalah …",
                       "sebab-akibat",
                       ["pertentangan", "perbandingan dua tokoh", "urutan resep masakan"],
                       "Kalimat sebab ('karena …') diikuti akibatnya.",
                       "Hubungan antarkalimat", B, level, stimulus=teks)
        if key == "fiksi":
            nama, teman = r.sample(NAMES, 2)
            sifat, konflik, selesai = r.choice([
                ("pantang menyerah", "gagal dalam seleksi lomba pidato pertama",
                 "berlatih tiap sore hingga lolos seleksi berikutnya"),
                ("setia kawan", f"berselisih dengan {teman} soal tugas kelompok",
                 "meminta maaf dan membagi tugas dengan adil"),
                ("berani jujur", "menemukan jawaban bocoran sebelum ulangan",
                 "melaporkannya kepada guru"),
            ])
            teks = (f"{nama} dikenal {sifat}. Suatu hari ia {konflik}. Ia sempat kecewa, "
                    f"tetapi kemudian {selesai}. Sejak itu teman-temannya makin menghargainya.")
            kind = r.choice(["tokoh", "konflik", "nilai", "emosi"])
            if kind == "tokoh":
                return f.q(f"Sifat {nama} yang ditunjukkan cerita adalah …", sifat,
                           [s for s in ["pantang menyerah", "setia kawan", "berani jujur", "sombong"]
                            if s != sifat][:3],
                           "Tindakan tokoh menunjukkan sifat tersebut.",
                           "Tokoh dan karakter", B, level, stimulus=teks)
            if kind == "konflik":
                return f.q("Konflik dalam cerita tersebut adalah …",
                           konflik[0].upper() + konflik[1:],
                           ["Tokoh kehilangan sepeda di pasar", "Tokoh pindah ke kota lain",
                            "Tokoh memenangkan hadiah besar"],
                           "Konflik adalah masalah yang dihadapi tokoh.",
                           "Konflik cerita", B, level, stimulus=teks)
            if kind == "nilai":
                return f.q("Nilai yang dapat diteladani dari cerita adalah …",
                           f"Bersikap {sifat} dalam menghadapi masalah",
                           ["Menyerah pada kegagalan pertama", "Menyembunyikan kesalahan",
                            "Menghindari teman saat susah"],
                           "Cerita meneladankan sikap tokoh utama.",
                           "Nilai cerita", B, level, stimulus=teks)
            return f.q(f"Perasaan {nama} di akhir cerita kemungkinan besar adalah …",
                       "lega dan bangga", ["marah dan dendam", "takut dan bingung",
                                            "sedih dan putus asa"],
                       "Masalah terselesaikan dengan baik di akhir cerita.",
                       "Respons emosional", B, level, stimulus=teks)
        # evaluasi_bahasa
        if r.random() < 0.55:
            return pick_bank(f, SMA_SERAPAN + SMA_KALIMAT, "Kata serapan dan ketepatan bahasa",
                             B, level)
        teks, (nama, satuan), a, b = info_pair(f)
        kind = r.choice(["akurasi", "kecukupan", "relevansi"])
        if kind == "akurasi":
            return f.q("Pernyataan yang AKURAT berdasarkan teks adalah …",
                       f"Jumlah {nama} tahun 2025 adalah {b} {satuan}",
                       [f"Jumlah {nama} tahun 2024 adalah {b} {satuan}",
                        f"Jumlah {nama} tidak berubah sama sekali",
                        "Program berjalan tanpa pendamping"],
                       "Cocokkan tahun dan angkanya dengan teks.",
                       "Akurasi informasi", B, level, stimulus=teks)
        if kind == "kecukupan":
            return f.q("Informasi yang TIDAK cukup dijawab dari teks adalah …",
                       "Nama setiap peserta program",
                       ["Jumlah peserta tahun 2024", "Jumlah peserta tahun 2025",
                        "Siapa pendamping program"],
                       "Teks memberi jumlah dan pendamping, bukan nama peserta.",
                       "Kecukupan informasi", B, level, stimulus=teks)
        return f.q("Sikap yang relevan ditiru dari teks adalah …",
                   "Mengikuti program sekolah secara teratur",
                   ["Mengabaikan jadwal kegiatan", "Menolak pendampingan guru",
                    "Berhenti mengikuti kegiatan"],
                   "Teks menekankan keteraturan jadwal dan pendampingan.",
                   "Relevansi teks", B, level, stimulus=teks)
    return gen


# --------------------------------------------------------- SMA Bahasa Inggris
EN_VOCAB = [
    ("The word 'reduce' is closest in meaning to …", "make smaller", "make bigger", "keep forever", "throw away", "'Reduce' means make smaller/less."),
    ("The word 'important' is closest in meaning to …", "significant", "ordinary", "hidden", "temporary", "'Important' = significant."),
    ("The word 'finally' signals …", "the last step", "a contrast", "a cause", "an example", "'Finally' marks the final step in a sequence."),
    ("The word 'however' signals …", "a contrast", "a result", "an addition", "a sequence", "'However' introduces a contrast."),
    ("The word 'because' signals …", "a reason", "a contrast", "a conclusion", "a sequence", "'Because' introduces a reason."),
    ("The word 'healthy' is closest in meaning to …", "good for the body", "expensive", "delicious", "colorful", "'Healthy' means good for health."),
    ("The word 'brave' is closest in meaning to …", "not afraid", "very tired", "very quiet", "not careful", "'Brave' means not afraid."),
    ("The word 'journey' is closest in meaning to …", "a long trip", "a small room", "a daily meal", "a school subject", "'Journey' means a long trip."),
    ("The word 'protect' is closest in meaning to …", "keep safe", "make dirty", "take away", "forget", "'Protect' means keep safe."),
    ("The word 'ancient' is closest in meaning to …", "very old", "very new", "very bright", "very small", "'Ancient' means very old."),
]


def sma_en_gen(key):
    E = "Bahasa Inggris"

    def gen(f, level):
        r = f.rng
        if key == "exposition":
            tema, alasan1, alasan2 = r.choice([
                ("students should read every day", "reading builds vocabulary",
                 "reading improves concentration"),
                ("schools should plant more trees", "trees make the air cleaner",
                 "shade makes students comfortable"),
                ("teenagers should limit screen time", "too much screen time hurts the eyes",
                 "it reduces time for exercise"),
                ("we should bring our own water bottles", "it reduces plastic waste",
                 "it saves money"),
            ])
            teks = (f"In my opinion, {tema}. First, {alasan1}. "
                    f"Second, {alasan2}. Therefore, this habit should start now, "
                    f"both at school and at home.")
            kind = r.choice(["purpose", "main", "reason", "fact_opinion", "vocab"])
            if kind == "purpose":
                return f.q("What is the purpose of the text?",
                           "To persuade readers to agree with the writer",
                           ["To tell a past experience", "To explain how to make something",
                            "To describe a place in detail"],
                           "Analytical exposition persuades readers with arguments.",
                           "Exposition: purpose", E, level, stimulus=teks)
            if kind == "main":
                return f.q("What is the writer's main opinion?",
                           tema[0].upper() + tema[1:],
                           ["Reading is a waste of time", "Trees should be cut down",
                            "Plastic bottles are always better"],
                           "The thesis is stated in the first sentence.",
                           "Exposition: thesis", E, level, stimulus=teks)
            if kind == "reason":
                return f.q("Which of the following is a reason given by the writer?",
                           alasan1[0].upper() + alasan1[1:],
                           ["It makes students lazy", "It is very expensive",
                            "It takes a whole year"],
                           "The first argument is stated after 'First'.",
                           "Exposition: argument", E, level, stimulus=teks)
            if kind == "fact_opinion":
                return f.q("The sentence 'In my opinion …' shows that the text contains …",
                           "the writer's opinion",
                           ["only proven facts", "a set of instructions", "a story plot"],
                           "'In my opinion' marks an opinion, not a fact.",
                           "Fact vs opinion", E, level, stimulus=teks)
            return pick_bank(f, EN_VOCAB, "Vocabulary in context", E, level)
        if key == "procedure":
            judul, bahan, langkah = r.choice([
                ("How to Make a Cup of Tea", "tea bag, hot water, sugar, a cup",
                 ["Put a tea bag into the cup", "Pour hot water into the cup",
                  "Wait for three minutes", "Add sugar and stir well"]),
                ("How to Plant a Chili Seed", "seeds, soil, a pot, water",
                 ["Fill the pot with soil", "Put the seeds on the soil",
                  "Cover the seeds with a little soil", "Water the pot every morning"]),
                ("How to Wash Hands Properly", "clean water and soap",
                 ["Wet your hands with clean water", "Rub soap over all parts of your hands",
                  "Scrub for twenty seconds", "Rinse and dry your hands"]),
            ])
            teks = (f"{judul}\nMaterials: {bahan}.\nSteps:\n" +
                    "\n".join(f"{i+1}. {s}." for i, s in enumerate(langkah)))
            kind = r.choice(["purpose", "order", "materials", "last", "vocab"])
            if kind == "purpose":
                return f.q("What is the purpose of the text?",
                           "To explain how to do something step by step",
                           ["To persuade readers", "To entertain with a story",
                            "To report past events"],
                           "A procedure text explains steps to achieve a goal.",
                           "Procedure: purpose", E, level, stimulus=teks)
            if kind == "order":
                i = r.randrange(3)
                return f.q(f"What should we do after we {langkah[i][0].lower() + langkah[i][1:]}?",
                           langkah[i + 1], [s for s in langkah if s != langkah[i + 1]],
                           "Follow the numbered steps in order.",
                           "Procedure: sequence", E, level, stimulus=teks)
            if kind == "materials":
                return f.q("What do we need to prepare?", bahan,
                           ["A bicycle and a helmet", "Books and a school bag",
                            "Rice and cooking oil"],
                           "Materials are listed at the beginning of the text.",
                           "Procedure: materials", E, level, stimulus=teks)
            if kind == "last":
                return f.q("What is the last step?", langkah[-1],
                           [s for s in langkah if s != langkah[-1]],
                           "The last numbered step ends the procedure.",
                           "Procedure: sequence", E, level, stimulus=teks)
            return pick_bank(f, EN_VOCAB, "Vocabulary in context", E, level)
        # narrative / recount
        nama = r.choice(["Rani", "Bima", "Sinta", "Dimas", "Putri"])
        sifat, masalah, akhir, moral = r.choice([
            ("kind", "found a lost wallet on the road", "returned it to its owner",
             "Honesty is always the best choice"),
            ("brave", "had to cross a dark bridge at night", "walked slowly and reached home safely",
             "Courage helps us face our fears"),
            ("hardworking", "failed the first mathematics test", "studied every evening and passed the next test",
             "Hard work brings success"),
        ])
        teks = (f"One day, {nama}, a {sifat} student, {masalah}. "
                f"At first, {nama} felt worried. Then, {nama} took a deep breath and "
                f"{akhir}. From that day, {nama} believed that effort and good character matter.")
        kind = r.choice(["character", "moral", "sequence", "feeling", "vocab"])
        if kind == "character":
            return f.q(f"What is {nama} like?", sifat,
                       [s for s in ["kind", "brave", "hardworking", "lazy"] if s != sifat][:3],
                       "The text describes the character directly and through actions.",
                       "Narrative: character", E, level, stimulus=teks)
        if kind == "moral":
            return f.q("What is the moral value of the story?", moral,
                       ["We should give up easily", "We must avoid helping others",
                        "Studying is not important"],
                       "The ending shows the lesson of the story.",
                       "Narrative: moral", E, level, stimulus=teks)
        if kind == "sequence":
            return f.q("What happened first in the story?",
                       f"{nama} {masalah}",
                       [f"{nama} felt proud at the end", f"{nama} believed in good character",
                        f"{nama} took a deep breath"],
                       "The problem appears at the beginning of the story.",
                       "Narrative: sequence", E, level, stimulus=teks)
        if kind == "feeling":
            return f.q(f"How did {nama} feel at first?", "worried",
                       ["proud", "angry", "sleepy"],
                       "The text says the character felt worried at first.",
                       "Narrative: feeling", E, level, stimulus=teks)
        return pick_bank(f, EN_VOCAB, "Vocabulary in context", E, level)
    return gen


# ------------------------------------------------------- SMA pilihan IPA
FISIKA_KONSEP = [
    ("Benda yang bergerak lurus beraturan mempunyai …", "kecepatan tetap", "percepatan tetap bukan nol", "kecepatan nol", "arah selalu berubah", "GLB: kecepatan tetap, percepatan nol."),
    ("Hukum I Newton menyatakan benda cenderung …", "mempertahankan keadaan geraknya", "selalu berhenti", "selalu dipercepat", "bergerak melingkar", "Hukum I Newton adalah hukum kelembaman."),
    ("Satuan gaya dalam SI adalah …", "newton", "joule", "watt", "pascal", "Gaya diukur dalam newton (N)."),
    ("Energi kinetik benda bergantung pada …", "massa dan kecepatan", "massa dan ketinggian", "suhu dan volume", "tekanan dan luas", "Ek = ½mv²."),
    ("Gelombang bunyi termasuk gelombang …", "longitudinal", "transversal", "elektromagnetik", "stasioner saja", "Bunyi merambat sebagai rapatan-renggangan (longitudinal)."),
    ("Tekanan hidrostatis bertambah bila …", "kedalaman bertambah", "luas permukaan bertambah", "suhu turun", "wadah diperlebar", "P = ρgh; makin dalam makin besar."),
    ("Benda terapung bila massa jenisnya …", "lebih kecil dari fluida", "lebih besar dari fluida", "sama dengan nol", "tidak berpengaruh", "Syarat terapung: ρ benda < ρ fluida."),
    ("Momentum adalah hasil kali …", "massa dan kecepatan", "gaya dan waktu saja", "massa dan percepatan", "energi dan waktu", "p = mv."),
    ("Pada cermin datar, bayangan bersifat …", "maya, tegak, sama besar", "nyata, terbalik, diperkecil", "maya, terbalik, diperbesar", "nyata, tegak, sama besar", "Cermin datar membentuk bayangan maya tegak sama besar."),
    ("Kalor yang diterima benda untuk menaikkan suhu bergantung pada …", "massa, kalor jenis, dan perubahan suhu", "warna benda saja", "bentuk wadah saja", "tekanan udara saja", "Q = mcΔT."),
]
KIMIA_KONSEP = [
    ("Partikel terkecil unsur yang masih memiliki sifat unsur adalah …", "atom", "molekul senyawa", "ion saja", "campuran", "Atom adalah partikel terkecil unsur."),
    ("Rumus kimia air adalah …", "H₂O", "CO₂", "O₂", "H₂O₂", "Air tersusun dari 2 atom H dan 1 atom O."),
    ("Larutan dengan pH kurang dari 7 bersifat …", "asam", "basa", "netral", "garam", "pH < 7 asam, pH = 7 netral, pH > 7 basa."),
    ("Ikatan ion terbentuk karena …", "serah terima elektron", "pemakaian bersama elektron", "gaya gravitasi", "ikatan hidrogen saja", "Ikatan ion: transfer elektron antaratom."),
    ("Unsur golongan gas mulia sukar bereaksi karena …", "konfigurasi elektronnya stabil", "massanya besar", "berwujud gas", "tidak berwarna", "Kulit terluar penuh membuat gas mulia stabil."),
    ("Reaksi pembakaran selalu melibatkan …", "oksigen", "nitrogen", "hidrogen saja", "karbon dioksida sebagai pereaksi utama", "Pembakaran adalah reaksi dengan oksigen."),
    ("Satuan jumlah zat dalam SI adalah …", "mol", "gram", "liter", "kelvin", "Jumlah zat diukur dalam mol."),
    ("Perubahan wujud cair menjadi gas disebut …", "menguap", "membeku", "mengembun", "menyublim", "Cair → gas adalah menguap."),
    ("Indikator lakmus merah berubah biru dalam larutan …", "basa", "asam", "netral", "garam dapur pekat", "Lakmus merah menjadi biru dalam basa."),
    ("Hukum kekekalan massa menyatakan massa zat sebelum dan sesudah reaksi …", "tetap", "selalu bertambah", "selalu berkurang", "menjadi nol", "Hukum Lavoisier: massa total tetap."),
]
BIOLOGI_KONSEP = [
    ("Organel penghasil energi utama sel adalah …", "mitokondria", "ribosom", "vakuola", "dinding sel", "Mitokondria tempat respirasi sel penghasil ATP."),
    ("Fotosintesis terjadi di organel …", "kloroplas", "mitokondria", "nukleus", "lisosom", "Kloroplas mengandung klorofil untuk fotosintesis."),
    ("Variabel bebas dalam percobaan adalah variabel yang …", "sengaja diubah peneliti", "diukur hasilnya", "dijaga tetap", "tidak dicatat", "Variabel bebas dimanipulasi; variabel terikat diukur."),
    ("Produsen dalam rantai makanan berperan sebagai …", "penghasil makanan melalui fotosintesis", "pemakan herbivora", "pengurai sisa makhluk hidup", "pemangsa puncak", "Produsen (tumbuhan) membuat makanan sendiri."),
    ("Ciri makhluk hidup yang membedakannya dari benda mati antara lain …", "bermetabolisme dan berkembang biak", "berwarna cerah", "dapat berpindah karena angin", "berukuran besar", "Metabolisme dan reproduksi adalah ciri kehidupan."),
    ("Klasifikasi makhluk hidup berdasarkan persamaan ciri bertujuan …", "memudahkan mempelajari keanekaragaman hayati", "mengurangi jumlah spesies", "mengubah sifat makhluk hidup", "menentukan harga jual", "Klasifikasi mengelompokkan makhluk hidup agar mudah dipelajari."),
    ("Enzim bekerja mempercepat reaksi dengan cara …", "menurunkan energi aktivasi", "menambah suhu tubuh", "mengubah produk menjadi pereaksi", "menghentikan metabolisme", "Enzim adalah biokatalis penurun energi aktivasi."),
    ("Dalam ekosistem, pengurai berperan …", "menguraikan sisa makhluk hidup menjadi zat hara", "membuat makanan dari cahaya", "memangsa herbivora", "menyimpan air tanah", "Pengurai (bakteri/jamur) mengembalikan zat hara ke tanah."),
    ("DNA terdapat terutama di dalam …", "inti sel (nukleus)", "dinding sel", "vakuola besar", "sitoplasma saja tanpa inti", "Materi genetik utama berada di nukleus."),
    ("Adaptasi morfologi adalah penyesuaian pada …", "bentuk/struktur tubuh", "perilaku saja", "fungsi organ dalam saja", "warna lingkungan", "Morfologi berkaitan dengan bentuk dan struktur."),
    ("Populasi adalah kumpulan individu …", "sejenis di tempat dan waktu tertentu", "berbeda jenis di satu tempat", "sejenis di seluruh dunia", "berbeda jenis dan tempat", "Populasi: individu sejenis, satu wilayah, satu waktu."),
    ("Respirasi sel bertujuan menghasilkan …", "energi (ATP)", "oksigen sebagai produk utama", "glukosa", "klorofil", "Respirasi sel melepaskan energi dari glukosa menjadi ATP."),
    ("Jaringan pengangkut air pada tumbuhan adalah …", "xilem", "floem", "kambium", "epidermis", "Xilem mengangkut air dan mineral dari akar."),
    ("Keanekaragaman hayati tingkat gen tampak pada …", "perbedaan warna bunga dalam satu spesies", "perbedaan spesies burung", "perbedaan ekosistem hutan dan laut", "perbedaan iklim wilayah", "Variasi dalam satu spesies adalah keanekaragaman gen."),
    ("Simbiosis mutualisme adalah hubungan yang …", "menguntungkan kedua pihak", "merugikan kedua pihak", "menguntungkan satu pihak dan merugikan pihak lain", "tidak berpengaruh apa pun", "Mutualisme: kedua pihak untung."),
    ("Faktor abiotik dalam ekosistem contohnya …", "cahaya matahari dan air", "tumbuhan dan hewan", "bakteri pengurai", "jamur", "Abiotik adalah komponen tak hidup seperti cahaya dan air."),
]


def sma_pilihan_gen(mapel, key):
    def gen(f, level):
        r, hard = f.rng, level == "lebih-sulit"
        if mapel == "Fisika":
            kind = r.choice(["glb", "newton", "energi", "tekanan", "gelombang", "konsep", "listrik"])
            if kind == "glb":
                v, t = r.choice([10, 15, 20, 25]), r.randint(4, 12)
                return f.num(f"Sebuah mobil bergerak lurus beraturan {v} m/s selama {t} sekon. "
                             f"Jarak yang ditempuh adalah …", v * t,
                             f"s = v × t = {v} × {t} = {v*t} m.", "Kinematika GLB", mapel,
                             level, unit="m")
            if kind == "newton":
                m, a = r.randint(2, 20), r.randint(2, 9)
                return f.num(f"Benda bermassa {m} kg mengalami percepatan {a} m/s². "
                             f"Gaya resultan yang bekerja adalah …", m * a,
                             f"F = m × a = {m} × {a} = {m*a} N.", "Dinamika Newton", mapel,
                             level, unit="N")
            if kind == "energi":
                m, v = r.choice([2, 4, 6, 10]), r.choice([4, 6, 10, 20])
                return f.num(f"Benda bermassa {m} kg bergerak {v} m/s. Energi kinetiknya adalah …",
                             m * v * v // 2,
                             f"Ek = ½ × {m} × {v}² = {m*v*v//2} J.", "Energi kinetik",
                             mapel, level, unit="J")
            if kind == "tekanan":
                rho, h = 1000, r.randint(2, 10)
                return f.num(f"Tekanan hidrostatis pada kedalaman {h} m di air "
                             f"(ρ = 1.000 kg/m³, g = 10 m/s²) adalah …", rho * 10 * h,
                             f"P = ρgh = 1.000 × 10 × {h} = {fmt(rho*10*h)} Pa.",
                             "Fluida statis", mapel, level, unit="Pa", step=5000)
            if kind == "gelombang":
                lam, freq = r.choice([2, 4, 5, 10]), r.choice([5, 10, 20, 50])
                return f.num(f"Gelombang berpanjang gelombang {lam} m dan frekuensi {freq} Hz "
                             f"merambat dengan cepat rambat …", lam * freq,
                             f"v = λ × f = {lam} × {freq} = {lam*freq} m/s.",
                             "Gelombang", mapel, level, unit="m/s")
            if kind == "listrik":
                # dasar kelistrikan: catatan konflik cakupan di catatan sesi
                volt, ohm = r.choice([6, 9, 12, 24]), r.choice([2, 3, 4, 6])
                return f.num(f"Rangkaian sederhana bertegangan {volt} V dan hambatan {ohm} Ω. "
                             f"Kuat arusnya adalah …", volt // ohm if volt % ohm == 0 else volt / ohm,
                             f"I = V/R = {volt}/{ohm} = {fmt(volt/ohm)} A.",
                             "Dasar kelistrikan", mapel, level, unit="A", step=1)
            return pick_bank(f, FISIKA_KONSEP, "Konsep fisika", mapel, level)
        if mapel == "Kimia":
            kind = r.choice(["mol", "ph", "larutan", "konsep", "konsep"])
            if kind == "mol":
                mr, mol = r.choice([(18, "air"), (44, "CO₂"), (58, "NaCl"), (40, "NaOH")]), r.randint(2, 6)
                return f.num(f"Massa {mol} mol {mr[1]} (Mr = {mr[0]}) adalah …", mr[0] * mol,
                             f"Massa = mol × Mr = {mol} × {mr[0]} = {mr[0]*mol} gram.",
                             "Stoikiometri", mapel, level, unit="gram")
            if kind == "ph":
                ph = r.choice([1, 2, 3, 5, 7, 9, 11, 13])
                sifat = "asam" if ph < 7 else ("netral" if ph == 7 else "basa")
                return f.q(f"Larutan dengan pH {ph} bersifat …", sifat,
                           [s for s in ["asam", "basa", "netral", "garam"] if s != sifat],
                           "pH < 7 asam, = 7 netral, > 7 basa.", "Asam-basa", mapel, level)
            if kind == "larutan":
                gram, vol = r.choice([10, 20, 25, 50]), r.choice([100, 200, 250, 500])
                persen = gram * 100 // (gram + vol) if (gram + vol) and (gram * 100) % (gram + vol) == 0 else None
                if persen is None:
                    raise ValueError("persen tak bulat")
                return f.num(f"Sebanyak {gram} gram gula dilarutkan dalam {vol} gram air. "
                             f"Kadar gula dalam larutan adalah …", persen,
                             f"Kadar = {gram}/({gram}+{vol}) × 100% = {persen}%.",
                             "Larutan", mapel, level, unit="%")
            return pick_bank(f, KIMIA_KONSEP, "Konsep kimia", mapel, level)
        # Biologi: konsep + data percobaan
        if r.random() < 0.45:
            cahaya = ["redup", "sedang", "terang"]
            tumbuh = sorted(r.sample(range(4, 30), 3))
            tabel = "Data pertumbuhan kecambah (cm):\n" + "\n".join(
                f"Cahaya {c}: {t} cm" for c, t in zip(cahaya, tumbuh))
            kind = r.choice(["tertinggi", "variabel", "simpulan"])
            if kind == "tertinggi":
                return f.q("Kecambah tumbuh paling tinggi pada cahaya …", "terang",
                           ["redup", "sedang", "tidak dapat ditentukan"],
                           f"Nilai terbesar {tumbuh[-1]} cm pada cahaya terang.",
                           "Interpretasi data percobaan", mapel, level, stimulus=tabel)
            if kind == "variabel":
                return f.q("Variabel bebas pada percobaan tersebut adalah …",
                           "intensitas cahaya", ["tinggi kecambah", "jenis kecambah",
                                                  "lama pengamatan"],
                           "Intensitas cahaya sengaja diubah peneliti.",
                           "Keterampilan proses", mapel, level, stimulus=tabel)
            return f.q("Simpulan yang didukung data adalah …",
                       "Cahaya lebih terang berkaitan dengan pertumbuhan lebih tinggi",
                       ["Cahaya tidak berpengaruh apa pun",
                        "Kecambah tumbuh tanpa air", "Semua kecambah mati"],
                       "Tinggi bertambah seiring intensitas cahaya pada data.",
                       "Simpulan data biologi", mapel, level, stimulus=tabel)
        return pick_bank(f, BIOLOGI_KONSEP, "Konsep biologi", mapel, level)
    return gen


# ------------------------------------------------------- SMA pilihan IPS
EKONOMI_KONSEP = [
    ("Kelangkaan terjadi karena …", "kebutuhan tak terbatas sedangkan sumber daya terbatas", "harga selalu naik", "uang beredar terlalu banyak", "pemerintah melarang perdagangan", "Kelangkaan lahir dari kebutuhan tak terbatas dan sumber daya terbatas."),
    ("Biaya peluang adalah …", "nilai alternatif terbaik yang dikorbankan", "biaya produksi total", "harga jual barang", "keuntungan maksimum", "Biaya peluang = alternatif terbaik yang dilepas."),
    ("Jika harga naik, jumlah yang diminta cenderung …", "turun (ceteris paribus)", "naik", "tetap", "menjadi nol selalu", "Hukum permintaan: harga naik, permintaan turun."),
    ("Inflasi adalah …", "kenaikan harga umum secara terus-menerus", "penurunan nilai tukar saja", "kenaikan satu harga barang", "bertambahnya jumlah penduduk", "Inflasi adalah kenaikan tingkat harga umum berkelanjutan."),
    ("Kebijakan moneter dijalankan oleh …", "bank sentral", "pemerintah daerah", "bank umum saja", "koperasi", "Bank sentral mengatur jumlah uang beredar dan suku bunga."),
    ("Dalam persamaan akuntansi, Aset = …", "Liabilitas + Ekuitas", "Pendapatan − Beban saja", "Kas + Utang saja", "Modal − Prive", "Persamaan dasar akuntansi: Aset = Liabilitas + Ekuitas."),
    ("Pasar persaingan sempurna ditandai …", "banyak penjual dan produk homogen", "satu penjual", "produk sangat berbeda", "harga ditentukan penjual", "Persaingan sempurna: banyak pelaku, produk homogen, penerima harga."),
    ("Ekspor adalah …", "menjual barang/jasa ke luar negeri", "membeli barang dari luar negeri", "menukar uang di bank", "meminjam dari luar negeri", "Ekspor = penjualan ke luar negeri; impor sebaliknya."),
]
GEOGRAFI_KONSEP = [
    ("SIG (Sistem Informasi Geografis) berguna untuk …", "mengolah dan menganalisis data keruangan", "mengukur suhu tubuh", "mencetak uang", "mengatur lalu lintas udara saja", "SIG mengolah data spasial untuk analisis wilayah."),
    ("Mitigasi bencana gempa yang tepat adalah …", "membangun bangunan tahan gempa dan jalur evakuasi", "menebang semua pohon", "membangun di tepi sungai", "mengabaikan peta rawan", "Mitigasi mengurangi risiko sebelum bencana terjadi."),
    ("Fenomena La Niña di Indonesia umumnya berkaitan dengan …", "curah hujan lebih tinggi", "kemarau sangat panjang", "salju di dataran rendah", "gempa bumi", "La Niña cenderung meningkatkan curah hujan di Indonesia."),
    ("Interaksi manusia-lingkungan yang merusak contohnya …", "penebangan hutan tanpa reboisasi", "menanam mangrove", "membuat terasering", "menghemat air", "Penebangan tanpa reboisasi merusak lingkungan."),
    ("Peta dengan skala 1 : 50.000 berarti 1 cm di peta mewakili …", "500 m di lapangan", "50 m di lapangan", "5 km di lapangan", "50 km di lapangan", "50.000 cm = 500 m."),
    ("Lapisan atmosfer tempat cuaca terjadi adalah …", "troposfer", "stratosfer", "mesosfer", "termosfer", "Cuaca terjadi di troposfer."),
    ("Urbanisasi adalah perpindahan penduduk dari …", "desa ke kota", "kota ke desa", "negara ke negara", "pulau ke pulau saja", "Urbanisasi: desa → kota."),
    ("Sumber daya alam yang dapat diperbarui contohnya …", "energi surya", "minyak bumi", "batu bara", "gas alam", "Energi surya tidak habis dipakai."),
    ("Wilayah rawan banjir dapat dipetakan dengan memperhatikan …", "ketinggian lahan dan jarak ke sungai", "warna bangunan", "jumlah kendaraan", "nama jalan", "Lahan rendah dekat sungai lebih rawan banjir."),
    ("Proses pengikisan tanah oleh air disebut …", "erosi", "sedimentasi", "vulkanisme", "tektonisme", "Erosi adalah pengikisan oleh air/angin/es."),
    ("Garis lintang 0° disebut …", "khatulistiwa (ekuador)", "meridian utama", "garis balik utara", "garis tanggal", "Lintang 0° adalah khatulistiwa."),
    ("Kepadatan penduduk dihitung dari …", "jumlah penduduk dibagi luas wilayah", "luas wilayah dibagi jumlah penduduk", "jumlah kelahiran dikurangi kematian", "jumlah kota dalam provinsi", "Kepadatan = penduduk / luas wilayah."),
    ("Hutan mangrove bermanfaat untuk …", "melindungi pantai dari abrasi dan menjadi habitat biota", "menambah polusi laut", "mengeringkan rawa", "menghalangi nelayan melaut", "Mangrove menahan abrasi dan menjadi tempat hidup biota pesisir."),
    ("Citra satelit dapat dimanfaatkan untuk …", "memantau perubahan tutupan lahan dan kebakaran hutan", "mengukur kedalaman sumur", "menentukan harga tanah", "mengatur jadwal kereta", "Penginderaan jauh memantau perubahan permukaan bumi."),
    ("Daerah aliran sungai (DAS) yang rusak dapat menyebabkan …", "banjir dan erosi di hilir", "curah hujan berhenti", "air tanah selalu bertambah", "suhu udara menurun drastis", "DAS rusak mengurangi resapan dan meningkatkan aliran permukaan."),
    ("Interaksi desa-kota yang menguntungkan desa contohnya …", "pemasaran hasil pertanian desa ke kota", "urbanisasi tanpa keterampilan", "pencemaran sungai desa", "alih fungsi sawah tanpa kendali", "Kota menjadi pasar hasil pertanian desa."),
]
SOSIOLOGI_KONSEP = [
    ("Norma sosial berfungsi …", "mengatur perilaku anggota masyarakat", "menghilangkan semua perbedaan", "menentukan harga barang", "mengatur cuaca", "Norma adalah pedoman perilaku dalam masyarakat."),
    ("Stratifikasi sosial adalah …", "pelapisan masyarakat berdasarkan status", "perpindahan penduduk", "perubahan budaya", "konflik antarkelompok", "Stratifikasi = lapisan sosial berjenjang."),
    ("Dalam penelitian survei, sampel adalah …", "sebagian populasi yang diteliti", "seluruh populasi", "alat ukur penelitian", "hasil akhir penelitian", "Sampel mewakili populasi yang diteliti."),
    ("Globalisasi ditandai antara lain oleh …", "arus informasi dan budaya lintas negara yang cepat", "tertutupnya semua negara", "berhentinya perdagangan", "hilangnya bahasa daerah seketika", "Globalisasi mempercepat arus lintas negara."),
    ("Konflik sosial dapat diredakan melalui …", "mediasi dan musyawarah", "provokasi", "pengabaian masalah", "kekerasan", "Mediasi membantu pihak bertikai mencapai kesepakatan."),
    ("Kelompok primer contohnya …", "keluarga", "partai politik", "perusahaan besar", "negara", "Keluarga adalah kelompok primer yang intim."),
    ("Nilai sosial adalah …", "gagasan tentang yang dianggap baik dan penting", "harga barang di pasar", "aturan tertulis negara saja", "kebiasaan satu orang", "Nilai adalah ukuran baik/buruk dalam masyarakat."),
    ("Perubahan sosial yang direncanakan contohnya …", "program pembangunan desa", "bencana alam", "wabah penyakit", "krisis ekonomi mendadak", "Perubahan terencana dilakukan lewat program/kebijakan."),
    ("Interaksi sosial asosiatif contohnya …", "kerja sama", "pertikaian", "persaingan tidak sehat", "konflik terbuka", "Asosiatif mengarah pada kesatuan, misalnya kerja sama."),
    ("Mobilitas sosial vertikal adalah perpindahan status …", "naik atau turun lapisan sosial", "antarwilayah", "antarbudaya", "antarpekerjaan setara", "Mobilitas vertikal mengubah lapisan status."),
    ("Kuesioner dalam penelitian sosial digunakan untuk …", "mengumpulkan data dari responden", "mengukur suhu ruangan", "menggambar peta", "menentukan sampel acak saja", "Kuesioner berisi pertanyaan untuk responden."),
    ("Kesetaraan gender berarti …", "perempuan dan laki-laki memperoleh kesempatan yang adil", "semua orang harus sama persis", "perempuan tidak boleh bekerja", "laki-laki selalu memimpin", "Kesetaraan gender adalah keadilan kesempatan dan hak."),
    ("Sosialisasi adalah proses …", "mempelajari nilai dan norma masyarakat", "mencari pekerjaan", "berpindah tempat tinggal", "membentuk partai politik", "Sosialisasi menanamkan nilai/norma kepada individu."),
    ("Masyarakat multikultural ditandai oleh …", "keberagaman budaya yang hidup berdampingan", "satu budaya yang dominan mutlak", "larangan berinteraksi antarkelompok", "keseragaman bahasa dan adat", "Multikultural: beragam budaya hidup bersama."),
    ("Wawancara mendalam dalam penelitian kualitatif bertujuan …", "menggali pengalaman dan makna dari informan", "menghitung persen populasi", "mengukur variabel secara statistik", "membuat peta wilayah", "Wawancara mendalam menggali makna secara kualitatif."),
    ("Perilaku menyimpang adalah perilaku yang …", "melanggar norma yang berlaku", "selalu melanggar hukum pidana", "dilakukan banyak orang", "berbeda dari kebiasaan pribadi", "Penyimpangan dinilai terhadap norma masyarakat."),
]
SEJARAH_KONSEP = [
    ("Kerajaan Hindu tertua di Indonesia yang diketahui dari prasasti adalah …", "Kutai", "Majapahit", "Sriwijaya", "Demak", "Prasasti Yupa menunjukkan Kerajaan Kutai di Kalimantan Timur."),
    ("Sumpah Pemuda diikrarkan pada …", "28 Oktober 1928", "17 Agustus 1945", "20 Mei 1908", "1 Juni 1945", "Sumpah Pemuda: 28 Oktober 1928."),
    ("Proklamasi Kemerdekaan Indonesia dibacakan oleh …", "Soekarno didampingi Mohammad Hatta", "Sutan Sjahrir", "Jenderal Sudirman", "Ki Hajar Dewantara", "Proklamasi dibacakan Soekarno-Hatta, 17 Agustus 1945."),
    ("Politik Etis pada masa kolonial Belanda meliputi …", "irigasi, emigrasi, edukasi", "kerja paksa dan tanam paksa", "monopoli dan pelayaran hongi", "blokade dan embargo", "Trilogi Van Deventer: irigasi, emigrasi, edukasi."),
    ("Organisasi pergerakan nasional pertama adalah …", "Budi Utomo (1908)", "Sarekat Islam (1911)", "Indische Partij (1912)", "PNI (1927)", "Budi Utomo berdiri 20 Mei 1908."),
    ("Kerajaan maritim Buddha besar di Sumatra adalah …", "Sriwijaya", "Kutai", "Tarumanegara", "Singasari", "Sriwijaya adalah kerajaan maritim Buddha di Sumatra."),
    ("Perlawanan Diponegoro terjadi pada …", "1825–1830", "1908–1912", "1945–1949", "1965–1966", "Perang Jawa Diponegoro berlangsung 1825–1830."),
    ("Demokrasi Terpimpin diterapkan pada masa pemerintahan …", "Presiden Soekarno", "Presiden Soeharto", "Presiden B.J. Habibie", "Presiden Megawati", "Demokrasi Terpimpin adalah era Soekarno (1959–1966)."),
    ("Reformasi 1998 ditandai dengan …", "mundurnya Presiden Soeharto", "Proklamasi Kemerdekaan", "Sumpah Pemuda", "berdirinya Budi Utomo", "Reformasi dimulai dengan mundurnya Soeharto, Mei 1998."),
    ("Sumber sejarah primer contohnya …", "prasasti dan dokumen sezaman", "buku teks masa kini", "novel sejarah", "film dokumenter modern", "Sumber primer berasal dari masa peristiwa itu sendiri."),
    ("Majapahit mencapai puncak kejayaan pada masa …", "Hayam Wuruk dengan Mahapatih Gajah Mada", "Raden Wijaya", "Ken Arok", "Sultan Agung", "Puncak Majapahit: Hayam Wuruk–Gajah Mada, abad ke-14."),
    ("Kesultanan Islam pertama di Jawa adalah …", "Demak", "Mataram Islam", "Banten", "Cirebon", "Demak adalah kesultanan Islam pertama di Jawa."),
    ("Tanam Paksa (Cultuurstelsel) diterapkan oleh Gubernur Jenderal …", "Van den Bosch", "Daendels", "Raffles", "Van Deventer", "Tanam Paksa diterapkan Van den Bosch sejak 1830."),
    ("Jalan Raya Pos Anyer–Panarukan dibangun pada masa …", "Daendels", "Van den Bosch", "Raffles", "J.P. Coen", "Daendels membangun Jalan Raya Pos pada 1808–1811."),
    ("Peristiwa Rengasdengklok berkaitan dengan …", "desakan pemuda agar proklamasi segera dilaksanakan", "perundingan dengan Belanda", "pembentukan BPUPKI", "Serangan Umum 1 Maret", "Pemuda mendesak Soekarno-Hatta memproklamasikan kemerdekaan."),
    ("Konferensi Asia-Afrika pertama diselenggarakan di …", "Bandung (1955)", "Jakarta (1945)", "Yogyakarta (1949)", "Surabaya (1950)", "KAA pertama berlangsung di Bandung, April 1955."),
    ("Kerajaan Islam di Sumatra yang terkenal dengan rempah dan pelabuhannya adalah …", "Aceh Darussalam", "Demak", "Banten", "Gowa", "Aceh Darussalam adalah kesultanan besar di Sumatra."),
    ("Sebab khusus meletusnya Perang Diponegoro adalah …", "pemasangan patok jalan Belanda melewati makam leluhur Diponegoro", "kenaikan harga beras", "penutupan pelabuhan Semarang", "larangan berdagang rempah", "Patok jalan Belanda di Tegalrejo memicu perlawanan Diponegoro."),
]


def sma_ips_gen(mapel, key):
    def gen(f, level):
        r = f.rng
        if mapel == "Ekonomi":
            kind = r.choice(["keseimbangan", "inflasi", "konsep", "konsep", "kasus"])
            if kind == "keseimbangan":
                # Qd = a - bP, Qs = c + dP ; pilih P* bulat
                p_star = r.choice([4, 5, 6, 8, 10])
                b, d = r.choice([(2, 3), (3, 2), (4, 1), (1, 4)])
                q_star = r.randint(20, 60)
                a, c = q_star + b * p_star, q_star - d * p_star
                if c < 0:
                    raise ValueError("intersep negatif")
                return f.num(f"Fungsi permintaan Qd = {a} − {b}P dan penawaran Qs = {c} + {d}P "
                             f"(P dalam ribu rupiah). Harga keseimbangan adalah … ribu rupiah",
                             p_star,
                             f"Qd = Qs → {a} − {b}P = {c} + {d}P → P = {p_star}.",
                             "Keseimbangan pasar", mapel, level)
            if kind == "inflasi":
                awal = r.choice([100, 200, 500])
                persen = r.choice([4, 5, 8, 10, 12, 20])
                akhir = awal * (100 + persen) // 100
                if awal * (100 + persen) % 100:
                    raise ValueError("tak bulat")
                return f.num(f"Indeks harga naik dari {awal} menjadi {akhir}. "
                             f"Laju inflasinya adalah …", persen,
                             f"({akhir} − {awal})/{awal} × 100% = {persen}%.",
                             "Inflasi", mapel, level, unit="%")
            if kind == "kasus":
                nama = r.choice(NAMES)
                return f.q(f"{nama} memilih membuka warung kopi daripada bekerja dengan gaji tetap. "
                           f"Biaya peluang keputusannya adalah …",
                           "gaji tetap yang dikorbankan",
                           ["modal warung kopi", "keuntungan warung kopi", "harga kopi per gelas"],
                           "Biaya peluang adalah alternatif terbaik yang dilepas.",
                           "Biaya peluang (kasus)", mapel, level)
            return pick_bank(f, EKONOMI_KONSEP, "Konsep ekonomi", mapel, level)
        bank = {"Geografi": GEOGRAFI_KONSEP, "Sosiologi": SOSIOLOGI_KONSEP,
                "Sejarah": SEJARAH_KONSEP}[mapel]
        if r.random() < 0.3 and mapel == "Geografi":
            jarak_peta, skala = r.randint(2, 9), r.choice([25000, 50000, 100000])
            km = jarak_peta * skala / 100000
            return f.num(f"Jarak dua kota pada peta berskala 1 : {fmt(skala)} adalah {jarak_peta} cm. "
                         f"Jarak sebenarnya adalah …", km,
                         f"{jarak_peta} × {fmt(skala)} cm = {fmt(jarak_peta*skala)} cm = {fmt(km)} km.",
                         "Skala peta", mapel, level, unit="km", step=1)
        if r.random() < 0.3 and mapel == "Sosiologi":
            n = r.choice([40, 50, 80, 100, 200])
            persen = r.choice([25, 40, 50, 60, 75])
            return f.num(f"Survei terhadap {n} siswa menunjukkan {persen}% setuju program literasi. "
                         f"Banyak siswa yang setuju adalah …", n * persen // 100,
                         f"{persen}% × {n} = {n*persen//100} siswa.",
                         "Data survei sosial", mapel, level, unit="siswa")
        return pick_bank(f, bank, f"Konsep {mapel.lower()}", mapel, level)
    return gen


# ------------------------------------------------------------- kurikulum SMA
# pekan -> (mapel, kunci, topik, kompetensi, target, materi, contoh)
SMA_WAJIB = {
    1: ("Bahasa Indonesia", "teks_jamak", "Teks informasi jamak dan bagan",
        "Tekstual-inferensial: sintesis teks jamak, kerangka/bagan, data dalam teks",
        "Mensintesis dua teks/data dan memilih bagan/simpulan yang akurat.",
        "Teks jamak harus <strong>disintesis</strong>: bandingkan angka, tahun, dan klaim kedua teks.<br>"
        "Bagan yang benar memuat data persis seperti teks, tidak tertukar tahunnya.",
        [("Teks 1: 200 siswa (2024); Teks 2: 260 siswa (2025)", "Jumlah bertambah 60; bagan 2024:200 → 2025:260.")]),
    2: ("Matematika", "aljabar", "Aljabar kontekstual: SPL dan program linear",
        "Aljabar: SPL multivariabel kontekstual, pertidaksamaan, program linear",
        "Memodelkan soal cerita menjadi SPL/program linear dan menyelesaikannya.",
        "Soal harga dua barang dimodelkan sebagai <strong>SPL dua variabel</strong>, diselesaikan "
        "dengan eliminasi/substitusi.<br>Program linear: uji <strong>titik pojok</strong> daerah layak.",
        [("2 buku + 1 pulpen = Rp17.000; 1 buku + 2 pulpen = Rp13.000",
          "Eliminasi memberi buku Rp7.000, pulpen Rp3.000.")]),
    3: None,  # pilihan 1
    4: ("Bahasa Inggris", "exposition", "Analytical exposition (A2–B1)",
        "Tekstual-inferensial-evaluasi: tesis, argumen, fakta vs opini",
        "Menemukan tesis, argumen, dan tujuan teks exposition.",
        "Analytical exposition: <strong>thesis</strong> (opini penulis) + <strong>arguments</strong> "
        "(alasan) + reiteration.<br>Penanda: <em>in my opinion, first, second, therefore, however</em>.",
        [("'In my opinion, students should read daily. First, …'",
          "Tesis: siswa harus membaca tiap hari; argumen pertama sesudah 'First'.")]),
    5: ("Bahasa Indonesia", "inferensi", "Inferensi: ide pokok dan hubungan antarparagraf",
        "Inferensial: ide pokok, sebab-akibat, prediksi, hubungan antarkalimat/paragraf",
        "Menarik inferensi yang didukung teks, bukan dugaan bebas.",
        "<strong>Inferensi</strong> adalah simpulan dari bukti teks.<br>"
        "Hubungan sebab-akibat ditandai 'karena, sehingga, akibatnya'; pertentangan ditandai "
        "'namun, tetapi, padahal'.",
        [("Kebiasaan membaca → kosakata bertambah", "Sebab: membaca teratur; akibat: kosakata bertambah.")]),
    6: ("Matematika", "fungsi_barisan", "Fungsi, barisan-deret, bunga dan peluruhan",
        "Aljabar: fungsi linear/komposisi, barisan-deret, pertumbuhan/bunga majemuk",
        "Menghitung nilai/komposisi fungsi dan suku/jumlah barisan kontekstual.",
        "Fungsi f(x) dievaluasi dengan substitusi; komposisi (f∘g)(x) = f(g(x)).<br>"
        "Aritmetika: Un = a + (n−1)d. Geometri: Un = a·r^(n−1).<br>"
        "Bunga majemuk: modal akhir = modal × (1 + i)^n.",
        [("f(x)=2x+3, g(x)=x+1; (f∘g)(2)", "g(2)=3; f(3)=9.")]),
    7: None,  # pilihan 2
    8: ("Bahasa Inggris", "procedure", "Procedure dan descriptive (A2–B1)",
        "Tekstual-inferensial: tujuan, bahan, urutan langkah procedure",
        "Mengikuti urutan langkah dan menemukan bahan/tujuan teks procedure.",
        "Procedure text: <strong>goal – materials – steps</strong>.<br>"
        "Penanda urutan: <em>first, then, after that, finally</em>. Kata kerja perintah (imperative) "
        "dipakai pada langkah-langkahnya.",
        [("'First, wet your hands. Then, rub soap …'", "Langkah sesudah membasahi tangan: menggosok sabun.")]),
    9: ("Bahasa Indonesia", "fiksi", "Teks fiksi: konflik, tokoh, nilai",
        "Inferensial-evaluasi: tokoh/konflik/nilai, prediksi, respons emosional",
        "Menganalisis konflik dan nilai cerita serta perasaan tokoh.",
        "Unsur fiksi: <strong>tokoh, konflik</strong> (masalah), penyelesaian, <strong>nilai/amanat</strong>.<br>"
        "Sifat tokoh disimpulkan dari tindakan; perasaan akhir mengikuti penyelesaian konflik.",
        [("Tokoh gagal seleksi lalu berlatih hingga lolos", "Sifat pantang menyerah; nilai: ketekunan.")]),
    10: ("Matematika", "data_peluang", "Data dan peluang",
         "Data & peluang: pemusatan data, pencacahan kombinasi, peluang tunggal-majemuk",
         "Menghitung mean/median/modus, kombinasi, dan peluang dari tabel/konteks.",
         "Mean = jumlah : banyak data; median = nilai tengah data terurut; modus = paling sering.<br>"
         "Kombinasi C(n,k) untuk pemilihan tanpa urutan.<br>"
         "Peluang = kejadian yang diharapkan : seluruh kemungkinan; tanpa pengembalian, penyebut berkurang.",
         [("Memilih 2 dari 6 siswa", "C(6,2) = 15 cara.")]),
    11: None,  # pilihan 3
    12: ("Bahasa Inggris", "narrative", "Narrative dan recount (A2–B1)",
         "Inferensial-evaluasi: karakter, urutan peristiwa, moral narrative/recount",
         "Menentukan karakter, urutan peristiwa, dan pesan moral teks naratif.",
         "Narrative: <strong>orientation – complication – resolution</strong>, ditutup moral value.<br>"
         "Recount menceritakan pengalaman lampau berurutan (past tense).",
         [("Tokoh menemukan dompet lalu mengembalikannya", "Karakter jujur; moral: kejujuran adalah pilihan terbaik.")]),
    13: ("Bahasa Indonesia", "evaluasi_bahasa", "Evaluasi teks dan ketepatan bahasa",
         "Evaluasi-apresiasi: akurasi/kecukupan informasi, kata serapan, kalimat efektif",
         "Menilai akurasi/kecukupan informasi dan memakai kata baku/serapan yang tepat.",
         "Evaluasi teks: periksa <strong>akurasi</strong> (cocok dengan data) dan <strong>kecukupan</strong> "
        "(cukup untuk menjawab pertanyaan).<br>Kata serapan baku: aktivitas, sistem, kualitas, analisis, risiko.",
        [("'Aktifitas' atau 'aktivitas'?", "Bentuk baku: aktivitas.")]),
    14: ("Matematika", "geometri_trig", "Geometri, transformasi, trigonometri, bilangan",
         "Geometri & pengukuran + trigonometri + bilangan pangkat/akar (penalaran campuran)",
         "Menyelesaikan transformasi titik, Pythagoras, trig sudut istimewa, pangkat/akar.",
         "Translasi (a,b): (x,y) → (x+a, y+b). Cermin sumbu-x: (x,y) → (x,−y).<br>"
         "Pythagoras untuk jarak/panjang miring. Trig istimewa 30°/45°/60° dihafal nilainya.<br>"
         "Pangkat sejenis: kali → pangkat dijumlah, bagi → dikurang.",
         [("P(2,3) digeser (1,−2)", "Bayangan (3,1).")]),
    15: None,  # pilihan 4
}
SMA_PILIHAN = {
    "sma-ipa": {
        3: ("Fisika", "fisika1", "Fisika: kinematika dan dinamika",
            "Kinematika gerak, hukum Newton, energi, momentum berbasis grafik/data",
            "Menghitung jarak GLB, gaya Newton, dan energi kinetik dari konteks.",
            "GLB: s = v × t. Hukum II Newton: F = m × a.<br>Energi kinetik Ek = ½mv²; momentum p = mv.",
            [("Mobil 20 m/s selama 5 s", "Jarak = 100 m.")]),
        7: ("Kimia", "kimia", "Kimia: stoikiometri, larutan, asam-basa",
            "Kimia dasar-analitik: mol, kadar larutan, pH, ikatan dan struktur atom",
            "Menghitung mol/massa, kadar larutan, dan menentukan sifat asam-basa.",
            "Mol = massa : Mr. Kadar = massa zat : massa larutan × 100%.<br>"
            "pH &lt; 7 asam, = 7 netral, &gt; 7 basa.",
            [("2 mol air (Mr 18)", "Massa = 36 gram.")]),
        11: ("Biologi", "biologi", "Biologi: sel, ekosistem, data percobaan",
             "Sel & metabolisme, keanekaragaman, ekosistem, keterampilan proses (variabel, data)",
             "Menginterpretasikan data percobaan dan konsep sel-ekosistem.",
             "Mitokondria penghasil energi; kloroplas tempat fotosintesis.<br>"
             "Dalam percobaan, <strong>variabel bebas</strong> diubah, variabel terikat diukur; "
             "simpulan harus didukung data.",
             [("Cahaya terang → kecambah tertinggi", "Variabel bebas: intensitas cahaya.")]),
        15: ("Fisika", "fisika2", "Fisika: fluida, gelombang, dasar kalor-listrik",
             "Fluida statis, gelombang-bunyi-cahaya; dasar kalor/listrik sebagai cadangan",
             "Menghitung tekanan hidrostatis, cepat rambat gelombang, arus sederhana.",
             "Tekanan hidrostatis P = ρgh. Gelombang v = λ × f.<br>"
             "Arus I = V/R. Catatan: cakupan kalor/listrik dalam kerangka dilaporkan berbeda "
             "oleh sumber sekunder (inferensi persiapan: pelajari dasarnya).",
             [("λ = 2 m, f = 10 Hz", "v = 20 m/s.")]),
    },
    "sma-ips": {
        3: ("Ekonomi", "ekonomi", "Ekonomi: pasar, inflasi, kebijakan, akuntansi dasar",
            "Konsep dasar, mikro-makro: kelangkaan/biaya peluang, keseimbangan pasar, inflasi",
            "Menghitung keseimbangan pasar dan inflasi dari fungsi/data.",
            "Keseimbangan pasar saat Qd = Qs.<br>Inflasi = (indeks baru − indeks lama) : indeks lama × 100%.<br>"
            "Biaya peluang = alternatif terbaik yang dikorbankan.",
            [("Qd = 40 − 2P, Qs = 10 + 3P", "40 − 2P = 10 + 3P → P = 6.")]),
        7: ("Geografi", "geografi", "Geografi: peta/SIG, lingkungan, mitigasi bencana",
            "Wilayah-lingkungan, proses fisik-sosial, interaksi manusia-lingkungan, mitigasi",
            "Membaca skala peta dan menganalisis kasus lingkungan/mitigasi Indonesia.",
            "Skala 1 : 50.000 berarti 1 cm di peta = 500 m di lapangan.<br>"
            "Mitigasi mengurangi risiko sebelum bencana: bangunan tahan gempa, jalur evakuasi, peta rawan.",
            [("4 cm pada skala 1:50.000", "Jarak sebenarnya 2 km.")]),
        11: ("Sosiologi", "sosiologi", "Sosiologi: interaksi, kelompok, penelitian sosial",
             "Hubungan/gejala sosial, penelitian sosial, kelompok/kesetaraan/konflik, globalisasi",
             "Menganalisis kasus sosial dan membaca data survei sederhana.",
             "Norma mengatur perilaku; stratifikasi adalah pelapisan status.<br>"
             "Survei: sampel mewakili populasi; persen data diubah menjadi jumlah responden.",
             [("60% dari 50 siswa", "= 30 siswa.")]),
        15: ("Sejarah", "sejarah", "Sejarah: Nusantara sampai Reformasi, analisis sumber",
             "Hindu-Buddha-Islam, kolonial, pergerakan nasional, Proklamasi, Orde Baru-Reformasi",
             "Menghubungkan sebab-akibat peristiwa dan menilai sumber sejarah.",
             "Urutkan kronologi: Kutai/Sriwijaya → Majapahit → Demak → kolonial → Budi Utomo 1908 → "
             "Sumpah Pemuda 1928 → Proklamasi 1945 → Reformasi 1998.<br>"
             "Sumber primer berasal dari masa peristiwa itu sendiri.",
             [("Sumpah Pemuda", "28 Oktober 1928.")]),
    },
}

# ------------------------------------------------------------------ SMP Matematika
# Basis: riset TKA SMP 19 Des 2026 (Perka BSKAP 047/H/AN/2025): kelas 9 resmi,
# BI + Matematika 30 soal/75 menit (sekunder konsisten); elemen Matematika
# Bilangan, Aljabar, Geometri-Pengukuran, Data-Peluang; level Knowing/
# Applying/Reasoning. Kelas 7-8 fondasi berjenjang (inferensi §5.4 riset).
def smp_mat_gen(grade, key):
    g = grade - 6  # 1..3 skala kesulitan
    M = "Matematika"

    def gen(f, level):
        r, hard = f.rng, level == "lebih-sulit"
        k = key
        if k == "campuran":
            k = r.choice(["bilangan", "aljabar1", "geometri1", "data",
                          "aljabar2", "geometri2", "peluang_rasio"])
        nama = r.choice(NAMES)
        if k == "bilangan":
            kind = r.choice(["negatif", "pecahan", "persen", "rasio", "fpb_kpk",
                             "pangkat", "estimasi"] + (["notasi", "akar"] if g == 3 else []))
            if kind == "negatif":
                a, b, c = r.randint(3, 9 + 4 * g), r.randint(4, 15), r.randint(2, 9)
                v = -a + b * c if not hard else (-a - b) * c + a
                stem = (f"Hasil dari −{a} + {b} × {c} adalah …" if not hard
                        else f"Hasil dari (−{a} − {b}) × {c} + {a} adalah …")
                return f.num(stem, v, f"Kerjakan kali dulu, perhatikan tanda negatif: hasilnya {fmt(v)}.",
                             "Bilangan: operasi bilangan bulat", M, level)
            if kind == "pecahan":
                d1, d2 = r.sample([2, 3, 4, 6, 8, 12], 2)
                n1, n2 = r.randint(1, d1 - 1), r.randint(1, d2 - 1)
                v = Fraction(n1, d1) + Fraction(n2, d2)
                if hard:
                    v = Fraction(n1, d1) * Fraction(d2, n2)
                    stem = f"Hasil dari {n1}/{d1} × {d2}/{n2} dalam bentuk paling sederhana adalah …"
                else:
                    stem = f"Hasil dari {n1}/{d1} + {n2}/{d2} dalam bentuk paling sederhana adalah …"
                ds = [v + Fraction(1, d1), v + Fraction(1, d2), abs(v - Fraction(1, d1))]
                return f.q(stem, fmt(v), [fmt(d) for d in ds],
                           f"Samakan penyebut/sederhanakan: hasilnya {fmt(v)}.",
                           "Bilangan: operasi pecahan", M, level)
            if kind == "persen":
                harga = r.choice([80, 120, 150, 200, 250, 400]) * 1000
                p = r.choice([10, 15, 20, 25, 30, 40])
                if hard:
                    p2 = r.choice([5, 10, 20])
                    v = harga * (100 - p) // 100 * (100 - p2) // 100
                    return f.num(f"Sebuah tas seharga {rp(harga)} didiskon {p}%, lalu kasir memberi "
                                 f"diskon tambahan {p2}% dari harga setelah diskon pertama. "
                                 f"Harga yang dibayar {nama} adalah …", v,
                                 f"Setelah diskon {p}%: {rp(harga*(100-p)//100)}; "
                                 f"diskon lagi {p2}% menjadi {rp(v)} (bukan diskon {p+p2}%).",
                                 "Bilangan: persen bertingkat", M, level, money=True)
                v = harga * (100 - p) // 100
                return f.num(f"Sepatu seharga {rp(harga)} didiskon {p}%. Harga yang dibayar adalah …",
                             v, f"Bayar = {100-p}% × {rp(harga)} = {rp(v)}.",
                             "Bilangan: persen dan diskon", M, level, money=True)
            if kind == "rasio":
                a, b = r.sample([2, 3, 4, 5, 6, 7, 8], 2)
                unit = r.randint(3, 12 + 4 * g)
                total = (a + b) * unit
                return f.num(f"Perbandingan kelereng {nama} dan temannya adalah {a} : {b}. "
                             f"Jumlah kelereng mereka {total}. Kelereng {nama} ada … butir.",
                             a * unit,
                             f"Satu bagian = {total} : {a+b} = {unit}; bagian {nama} = {a} × {unit} = {a*unit}.",
                             "Bilangan: rasio dan perbandingan", M, level, unit="butir")
            if kind == "fpb_kpk":
                x, y = r.sample([12, 15, 18, 20, 24, 30, 36], 2)
                if hard:
                    v = math.lcm(x, y)
                    return f.num(f"Lampu A berkedip tiap {x} detik dan lampu B tiap {y} detik. "
                                 f"Keduanya berkedip bersama lagi setelah … detik.", v,
                                 f"KPK({x},{y}) = {v}.", "Bilangan: KPK terapan", M, level, unit="detik")
                v = math.gcd(x, y)
                return f.num(f"{x} permen dan {y} cokelat dibagikan ke beberapa anak sama banyak "
                             f"tanpa sisa. Anak terbanyak yang dapat menerima adalah … anak.", v,
                             f"FPB({x},{y}) = {v}.", "Bilangan: FPB terapan", M, level, unit="anak")
            if kind == "pangkat":
                a, b = r.randint(2, 5), r.randint(2, 4)
                v = a ** b
                if hard:
                    c = r.randint(2, 3)
                    v = a ** b * a ** c
                    return f.num(f"Hasil dari {a}^{b} × {a}^{c} adalah …", v,
                                 f"{a}^{b} × {a}^{c} = {a}^{b+c} = {fmt(v)}.",
                                 "Bilangan: sifat pangkat", M, level)
                return f.num(f"Nilai dari {a}^{b} adalah …", v,
                             f"{a}^{b} berarti {a} dikalikan sebanyak {b} kali = {fmt(v)}.",
                             "Bilangan: bilangan berpangkat", M, level)
            if kind == "notasi":
                a = r.choice([12, 15, 24, 36, 45, 72])
                e = r.randint(4, 7)
                v = a * 10 ** (e - 1)
                return f.q(f"Bentuk notasi ilmiah dari {fmt(v)} adalah …",
                           f"{fmt(a/10)} × 10^{e}",
                           [f"{a} × 10^{e}", f"{fmt(a/10)} × 10^{e-1}", f"{fmt(a/100)} × 10^{e}"],
                           f"Geser koma sampai satu angka di depan: {fmt(a/10)} × 10^{e}.",
                           "Bilangan: notasi ilmiah", M, level)
            if kind == "akar":
                a = r.randint(6, 20)
                return f.num(f"Nilai √{a*a} + √{ (a+1)*(a+1) } adalah …", 2 * a + 1,
                             f"√{a*a} = {a} dan √{(a+1)*(a+1)} = {a+1}; jumlahnya {2*a+1}.",
                             "Bilangan: bentuk akar", M, level)
            a = r.randint(18, 48) * 1000
            n = r.randint(6, 15)
            return f.num(f"Estimasi terbaik untuk {n} × {rp(a)} adalah …", n * round(a, -4),
                         f"{rp(a)} ≈ {rp(round(a,-4))}; {n} × {rp(round(a,-4))} = {rp(n*round(a,-4))}.",
                         "Bilangan: estimasi", M, level, money=True)
        if k == "aljabar1":
            kind = r.choice(["substitusi", "sederhanakan", "plsv", "pola", "ptlsv"])
            if kind == "substitusi":
                a, b, x = r.randint(2, 6 + 2 * g), r.randint(1, 12), r.randint(2, 9)
                v = a * x - b if not hard else a * x * x - b * x
                stem = (f"Jika x = {x}, nilai {a}x − {b} adalah …" if not hard
                        else f"Jika x = {x}, nilai {a}x² − {b}x adalah …")
                return f.num(stem, v, f"Substitusikan x = {x}: hasilnya {fmt(v)}.",
                             "Aljabar: substitusi bentuk aljabar", M, level)
            if kind == "sederhanakan":
                a, b, c = r.randint(2, 9), r.randint(1, 9), r.randint(1, 9)
                return f.q(f"Bentuk paling sederhana dari {a}x + {b} + {c}x − {b} adalah …",
                           f"{a+c}x", [f"{a+c}x + {2*b}", f"{a*c}x", f"{a+c}"],
                           f"Gabungkan suku sejenis: {a}x + {c}x = {a+c}x; {b} − {b} = 0.",
                           "Aljabar: operasi bentuk aljabar", M, level)
            if kind == "plsv":
                a, x, b = r.randint(2, 7), r.randint(3, 15), r.randint(1, 20)
                rhs = a * x + b
                if hard:
                    return f.num(f"Umur {nama} {a} tahun lebih tua dari {b} kali umur adiknya. "
                                 f"Jumlah umur mereka {x + a * x + b} tahun. Umur adik adalah … tahun.",
                                 x, f"Misal adik = x, {nama} = {a}x + {b}; jumlah {a+1}x + {b} = "
                                    f"{x + a*x + b} sehingga x = {x}.",
                                 "Aljabar: PLSV kontekstual", M, level, unit="tahun")
                return f.num(f"Penyelesaian dari {a}x + {b} = {rhs} adalah x = …", x,
                             f"{a}x = {rhs-b}; x = {x}.", "Aljabar: persamaan linear satu variabel",
                             M, level)
            if kind == "pola":
                a, d = r.randint(2, 9), r.randint(2, 7)
                n = r.randint(8, 20) if not hard else r.randint(25, 60)
                v = a + (n - 1) * d
                barisan = ", ".join(str(a + i * d) for i in range(4))
                return f.num(f"Barisan {barisan}, … Suku ke-{n} barisan itu adalah …", v,
                             f"Beda tetap {d}; suku ke-{n} = {a} + {n-1} × {d} = {v}.",
                             "Aljabar: pola dan barisan", M, level)
            a, b = r.randint(2, 6), r.randint(3, 15)
            return f.q(f"Penyelesaian pertidaksamaan {a}x − {b} > {a*b} adalah …",
                       f"x > {b + b//a if b % a == 0 else fmt(Fraction(a*b+b, a))}",
                       [f"x < {b}", f"x > {b}", f"x ≥ {a*b}"],
                       f"{a}x > {a*b+b}; x > {fmt(Fraction(a*b+b, a))}.",
                       "Aljabar: pertidaksamaan linear", M, level)
        if k == "geometri1":
            kind = r.choice(["sudut", "segitiga", "pythagoras", "sebangun", "kongruen"])
            if kind == "sudut":
                a = r.choice([35, 40, 45, 55, 65, 70, 80, 110, 125])
                return f.num(f"Dua sudut saling berpelurus. Salah satu sudutnya {a}°. "
                             f"Besar sudut lainnya adalah …°.", 180 - a,
                             f"Berpelurus jumlahnya 180°; 180 − {a} = {180-a}.",
                             "Geometri: hubungan antarsudut", M, level, unit="°")
            if kind == "segitiga":
                a, b = r.sample([30, 40, 45, 50, 60, 70, 80], 2)
                return f.num(f"Segitiga memiliki sudut {a}° dan {b}°. Sudut ketiga adalah …°.",
                             180 - a - b, f"Jumlah sudut segitiga 180°; 180 − {a} − {b} = {180-a-b}.",
                             "Geometri: sudut segitiga", M, level, unit="°")
            if kind == "pythagoras":
                trip = r.choice([(3, 4, 5), (6, 8, 10), (5, 12, 13), (9, 12, 15), (8, 15, 17)])
                s = r.randint(1, 2 + g)
                a, b, c = [t * s for t in trip]
                if hard:
                    return f.num(f"Tangga sepanjang {c} m bersandar pada dinding. Kaki tangga "
                                 f"{a} m dari dinding. Tinggi ujung tangga pada dinding adalah … m.",
                                 b, f"√({c}² − {a}²) = √{c*c-a*a} = {b}.",
                                 "Geometri: Pythagoras terapan", M, level, unit="m")
                return f.num(f"Segitiga siku-siku dengan sisi tegak {a} cm dan {b} cm. "
                             f"Panjang sisi miringnya adalah … cm.", c,
                             f"√({a}² + {b}²) = √{a*a+b*b} = {c}.",
                             "Geometri: Teorema Pythagoras", M, level, unit="cm")
            if kind == "sebangun":
                skala = r.choice([2, 3, 4, 5])
                tinggi = r.randint(3, 9)
                return f.num(f"Foto berukuran {3*skala} cm × {4*skala} cm diperkecil sebangun "
                             f"dengan lebar menjadi 3 cm. Tinggi foto setelah diperkecil adalah … cm.",
                             4, f"Perbandingan lebar {3*skala}:3 = {skala}:1; tinggi {4*skala} : {skala} = 4.",
                             "Geometri: kesebangunan", M, level, unit="cm")
            a = r.choice([40, 50, 60, 70])
            return f.q("Dua segitiga kongruen. Pernyataan yang benar adalah …",
                       "Sisi dan sudut yang bersesuaian sama besar",
                       ["Hanya luasnya yang sama", "Kelilingnya pasti berbeda",
                        "Sudutnya sama tetapi sisinya selalu berbeda"],
                       "Kongruen berarti bentuk dan ukuran sama persis.",
                       "Geometri: kekongruenan", M, level)
        if k == "data":
            kind = r.choice(["mean", "median", "modus", "jangkauan", "tabel", "hilang"])
            data = sorted(r.randint(4, 10) for _ in range(5))
            stim = "Nilai kuis lima siswa: " + ", ".join(map(str, data)) + "."
            if kind == "mean":
                v = Fraction(sum(data), 5)
                return f.q("Rata-rata (mean) nilai kelima siswa adalah …", fmt(v),
                           [fmt(v + 1), fmt(v - 1), fmt(Fraction(data[2]))],
                           f"Jumlah {sum(data)} : 5 = {fmt(v)}.",
                           "Data: mean", M, level, stimulus=stim)
            if kind == "median":
                return f.num("Median nilai kelima siswa adalah …", data[2],
                             f"Data terurut {data}; nilai tengahnya {data[2]}.",
                             "Data: median", M, level, stimulus=stim)
            if kind == "modus":
                m = r.randint(5, 9)
                data = sorted([m, m, m, r.randint(4, 10), r.randint(4, 10)])
                stim = "Nilai kuis lima siswa: " + ", ".join(map(str, data)) + "."
                return f.num("Modus nilai kelima siswa adalah …", m,
                             f"Nilai {m} muncul paling sering.",
                             "Data: modus", M, level, stimulus=stim)
            if kind == "jangkauan":
                return f.num("Jangkauan (range) nilai kelima siswa adalah …", data[-1] - data[0],
                             f"Terbesar {data[-1]} − terkecil {data[0]} = {data[-1]-data[0]}.",
                             "Data: jangkauan", M, level, stimulus=stim)
            if kind == "tabel":
                hari = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat"]
                vals = [r.randint(10, 45) for _ in hari]
                stim = "Pengunjung perpustakaan:\n" + "\n".join(
                    f"{h}: {v} siswa" for h, v in zip(hari, vals))
                i = vals.index(max(vals))
                return f.q("Pengunjung perpustakaan terbanyak terjadi pada hari …", hari[i],
                           [h for h in hari if h != hari[i]][:3],
                           f"Nilai terbesar {max(vals)} siswa pada hari {hari[i]}.",
                           "Data: membaca diagram/tabel", M, level, stimulus=stim)
            target = r.randint(6, 9)
            empat = [r.randint(4, 10) for _ in range(4)]
            hilang = target * 5 - sum(empat)
            if not (0 <= hilang <= 10):
                raise ValueError("di luar rentang")
            stim = "Nilai empat siswa: " + ", ".join(map(str, empat)) + "."
            return f.num(f"Rata-rata lima siswa adalah {target}. Nilai siswa kelima adalah …",
                         hilang, f"Jumlah lima siswa = {target} × 5 = {target*5}; "
                                 f"nilai kelima = {target*5} − {sum(empat)} = {hilang}.",
                         "Data: mean nilai yang hilang", M, level, stimulus=stim)
        if k == "aljabar2":
            kind = r.choice(["fungsi", "spldv", "barisan_jumlah", "relasi", "geometri_barisan"])
            if kind == "fungsi":
                a, b, x = r.randint(2, 6), r.randint(1, 9), r.randint(2, 10)
                return f.num(f"Fungsi f(x) = {a}x + {b}. Nilai f({x}) adalah …", a * x + b,
                             f"f({x}) = {a} × {x} + {b} = {a*x+b}.",
                             "Aljabar: nilai fungsi", M, level)
            if kind == "spldv":
                x, y = r.randint(2, 9), r.randint(2, 9)
                h1, h2 = (x + y) * 1000, (2 * x + y) * 1000
                tanya = r.choice(["buku", "pensil", "total"])
                if tanya == "total":
                    v, label = (x + y) * 1000, "harga 1 buku dan 1 pensil"
                elif tanya == "buku":
                    v, label = x * 1000, "harga 1 buku"
                else:
                    v, label = y * 1000, "harga 1 pensil"
                return f.num(f"Harga 1 buku dan 1 pensil {rp(h1)}. Harga 2 buku dan 1 pensil "
                             f"{rp(h2)}. {label.capitalize()} adalah …", v,
                             f"Selisih kedua struk = harga 1 buku = {rp(x*1000)}; "
                             f"pensil = {rp(y*1000)}.",
                             "Aljabar: SPLDV kontekstual", M, level, money=True)
            if kind == "barisan_jumlah":
                a, d, n = r.randint(2, 8), r.randint(2, 6), r.randint(5, 12)
                v = n * (2 * a + (n - 1) * d) // 2
                return f.num(f"Barisan aritmetika suku pertama {a} dan beda {d}. "
                             f"Jumlah {n} suku pertama adalah …", v,
                             f"S{n} = {n}/2 × (2×{a} + {n-1}×{d}) = {v}.",
                             "Aljabar: deret aritmetika", M, level)
            if kind == "geometri_barisan":
                a, rasio, n = r.randint(2, 6), r.choice([2, 3]), r.randint(4, 7)
                v = a * rasio ** (n - 1)
                barisan = ", ".join(str(a * rasio ** i) for i in range(3))
                return f.num(f"Barisan {barisan}, … Suku ke-{n} adalah …", v,
                             f"Rasio tetap {rasio}; suku ke-{n} = {a} × {rasio}^{n-1} = {v}.",
                             "Aljabar: barisan geometri", M, level)
            xs = sorted(r.sample(range(1, 10), 4))
            stim = "Relasi dari A ke B: " + ", ".join(f"({x}, {2*x})" for x in xs) + "."
            return f.q("Domain relasi tersebut adalah …",
                       "{" + ", ".join(map(str, xs)) + "}",
                       ["{" + ", ".join(str(2*x) for x in xs) + "}",
                        "{" + ", ".join(map(str, xs[:3])) + "}",
                        "{" + ", ".join(map(str, xs[1:])) + "}"],
                       "Domain adalah himpunan nilai x (anggota pertama pasangan).",
                       "Aljabar: relasi dan fungsi", M, level, stimulus=stim)
        if k == "geometri2":
            kind = r.choice(["lingkaran", "gabungan", "volume", "jaring", "transformasi"])
            if kind == "lingkaran":
                rad = r.choice([7, 14, 21, 10, 20])
                if hard:
                    v = Fraction(22, 7) * rad * rad if rad % 7 == 0 else Fraction(314, 100) * rad * rad
                    return f.q(f"Luas lingkaran berjari-jari {rad} cm adalah … cm²", fmt(v),
                               [fmt(v * 2), fmt(Fraction(22, 7) * 2 * rad), fmt(v / 2)],
                               f"Luas = πr² = {fmt(v)} cm².",
                               "Geometri: luas lingkaran", M, level)
                v = Fraction(22, 7) * 2 * rad if rad % 7 == 0 else Fraction(314, 100) * 2 * rad
                return f.q(f"Keliling lingkaran berjari-jari {rad} cm adalah … cm", fmt(v),
                           [fmt(v * 2), fmt(v / 2), fmt(Fraction(22, 7) * rad * rad)],
                           f"Keliling = 2πr = {fmt(v)} cm.",
                           "Geometri: keliling lingkaran", M, level)
            if kind == "gabungan":
                p, l, s = r.randint(6, 14), r.randint(4, 9), r.randint(2, 5)
                v = p * l - s * s
                return f.num(f"Sebuah taman persegi panjang {p} m × {l} m memiliki kolam persegi "
                             f"bersisi {s} m di tengahnya. Luas taman di luar kolam adalah … m².", v,
                             f"Luas taman {p*l} − luas kolam {s*s} = {v}.",
                             "Geometri: luas gabungan", M, level, unit="m²")
            if kind == "volume":
                p, l, t = r.randint(4, 12), r.randint(3, 9), r.randint(3, 10)
                if hard:
                    v = Fraction(p * l * t, 3)
                    return f.q(f"Volume limas beralas persegi panjang {p} cm × {l} cm dan "
                               f"tinggi {t} cm adalah … cm³", fmt(v),
                               [fmt(v * 3), fmt(v * 2), fmt(v / 2)],
                               f"Volume limas = ⅓ × luas alas × tinggi = {fmt(v)}.",
                               "Geometri: volume limas", M, level)
                return f.num(f"Volume prisma segitiga dengan alas segitiga {p} cm, tinggi segitiga "
                             f"{l} cm, dan panjang prisma {t} cm adalah … cm³",
                             p * l * t // 2 if (p * l) % 2 == 0 else p * l * t,
                             f"Luas alas segitiga × panjang prisma = {fmt(Fraction(p*l*t,2))} cm³.",
                             "Geometri: volume prisma", M, level, unit="cm³")
            if kind == "jaring":
                bangun, sisi = r.choice([("kubus", 6), ("balok", 6), ("prisma segitiga", 5),
                                         ("limas segi empat", 5), ("tabung", 3)])
                return f.num(f"Banyak sisi pada {bangun} adalah …", sisi,
                             f"{bangun.capitalize()} memiliki {sisi} sisi.",
                             "Geometri: jaring-jaring bangun ruang", M, level)
            x, y = r.randint(-6, 6), r.randint(-6, 6)
            jenis = r.choice(["sumbu-x", "sumbu-y", "translasi"])
            if jenis == "translasi":
                a, b = r.randint(1, 5), r.randint(1, 5)
                return f.q(f"Titik P({x}, {y}) ditranslasikan oleh ({a}, {b}). Bayangannya adalah …",
                           f"P'({x+a}, {y+b})", [f"P'({x-a}, {y-b})", f"P'({x+b}, {y+a})",
                                                 f"P'({-x}, {-y})"],
                           f"Tambahkan vektor translasi: ({x}+{a}, {y}+{b}).",
                           "Geometri: translasi", M, level)
            benar = f"P'({x}, {-y})" if jenis == "sumbu-x" else f"P'({-x}, {y})"
            return f.q(f"Titik P({x}, {y}) dicerminkan terhadap {jenis}. Bayangannya adalah …",
                       benar, [f"P'({-x}, {-y})", f"P'({y}, {x})",
                               f"P'({x}, {-y})" if jenis == "sumbu-y" else f"P'({-x}, {y})"],
                       f"Refleksi terhadap {jenis} mengubah tanda satu koordinat.",
                       "Geometri: refleksi", M, level)
        # peluang_rasio
        kind = r.choice(["peluang", "frekuensi", "skala", "laju", "campuran_rasio"])
        if kind == "peluang":
            merah, total = r.randint(2, 8), r.randint(10, 20)
            if merah >= total:
                raise ValueError("rentang")
            v = Fraction(merah, total)
            return f.q(f"Dalam kantong ada {merah} kelereng merah dari {total} kelereng. "
                       f"Peluang terambil kelereng merah adalah …", fmt(v),
                       [fmt(Fraction(total - merah, total)), fmt(Fraction(merah, total - merah)),
                        fmt(Fraction(1, total))],
                       f"Peluang = {merah}/{total} = {fmt(v)}.",
                       "Data dan Peluang: peluang kejadian tunggal", M, level)
        if kind == "frekuensi":
            n = r.choice([50, 100, 200])
            muncul = r.randint(10, n - 10)
            v = Fraction(muncul, n)
            return f.q(f"Sebuah koin dilempar {n} kali dan sisi angka muncul {muncul} kali. "
                       f"Frekuensi relatif munculnya sisi angka adalah …", fmt(v),
                       [fmt(Fraction(n - muncul, n)), fmt(Fraction(muncul, n - muncul)),
                        fmt(Fraction(1, 2))],
                       f"Frekuensi relatif = {muncul}/{n} = {fmt(v)}.",
                       "Data dan Peluang: frekuensi relatif", M, level)
        if kind == "skala":
            cm = r.randint(2, 12)
            skala = r.choice([100000, 200000, 500000, 1000000])
            v = cm * skala // 100000
            return f.num(f"Jarak dua kota pada peta berskala 1 : {fmt(skala)} adalah {cm} cm. "
                         f"Jarak sebenarnya adalah … km.", v,
                         f"{cm} × {fmt(skala)} cm = {fmt(cm*skala)} cm = {v} km.",
                         "Bilangan: skala peta", M, level, unit="km")
        if kind == "laju":
            v_kecepatan = r.choice([40, 50, 60, 80])
            jam = Fraction(r.randint(3, 9), 2)
            jarak = v_kecepatan * jam
            return f.q(f"Sebuah bus melaju {v_kecepatan} km/jam selama {fmt(jam)} jam. "
                       f"Jarak yang ditempuh adalah … km", fmt(jarak),
                       [fmt(jarak + 20), fmt(jarak - 20), fmt(Fraction(v_kecepatan) / jam)],
                       f"Jarak = kecepatan × waktu = {v_kecepatan} × {fmt(jam)} = {fmt(jarak)} km.",
                       "Bilangan: laju perubahan", M, level)
        a, b = r.sample([2, 3, 4, 5], 2)
        unit = r.randint(2, 9)
        return f.num(f"Campuran sirup dan air berbanding {a} : {b}. Jika sirup yang dipakai "
                     f"{a*unit} gelas, air yang dibutuhkan adalah … gelas.", b * unit,
                     f"Satu bagian = {unit} gelas; air = {b} × {unit} = {b*unit}.",
                     "Bilangan: perbandingan senilai", M, level, unit="gelas")
    return gen


# ------------------------------------------------------------------ SMP Bahasa Indonesia
SMP_ISTILAH = [
    ("Istilah 'fotosintesis' dalam teks sains berarti …", "proses tumbuhan membuat makanan dengan cahaya matahari",
     "proses penguapan air laut", "cara hewan mencari makan", "perubahan wujud benda padat",
     "Fotosintesis adalah proses tumbuhan menghasilkan makanan menggunakan cahaya matahari."),
    ("Kata 'konservasi' dalam teks lingkungan berarti …", "pelestarian atau perlindungan alam",
     "pembangunan gedung baru", "penebangan hutan besar-besaran", "perdagangan hasil hutan",
     "Konservasi berarti usaha pelestarian dan perlindungan sumber daya alam."),
    ("Istilah 'inflasi' dalam teks ekonomi berarti …", "kenaikan harga barang secara umum",
     "penurunan jumlah penduduk", "bertambahnya lapangan kerja", "naiknya nilai tukar mata uang",
     "Inflasi adalah kenaikan harga barang dan jasa secara umum dan terus-menerus."),
    ("Kata 'evakuasi' berarti …", "pemindahan penduduk dari daerah berbahaya ke tempat aman",
     "pembangunan tempat pengungsian baru", "pemeriksaan kesehatan warga", "pembagian bantuan makanan",
     "Evakuasi adalah pemindahan orang dari tempat berbahaya ke tempat yang aman."),
    ("Istilah 'vaksinasi' dalam teks kesehatan berarti …", "pemberian vaksin untuk membentuk kekebalan tubuh",
     "pengobatan penyakit dengan operasi", "pemeriksaan darah di laboratorium", "pemberian vitamin setiap hari",
     "Vaksinasi adalah pemberian vaksin agar tubuh memiliki kekebalan terhadap penyakit."),
    ("Kata 'digitalisasi' berarti …", "pengubahan proses/layanan menjadi berbasis teknologi digital",
     "penambahan jumlah komputer di kantor", "penghapusan semua dokumen kertas", "pembuatan akun media sosial",
     "Digitalisasi adalah peralihan cara kerja menjadi berbasis teknologi digital."),
    ("Istilah 'habitat' berarti …", "tempat hidup alami makhluk hidup",
     "makanan utama hewan", "kelompok hewan sejenis", "musim berkembang biak hewan",
     "Habitat adalah lingkungan tempat makhluk hidup tinggal secara alami."),
    ("Kata 'toleransi' berarti …", "sikap menghargai perbedaan",
     "sikap memaksakan pendapat", "kebiasaan mengikuti mayoritas", "keinginan menjadi pemimpin",
     "Toleransi adalah sikap menghargai perbedaan pendapat, keyakinan, atau kebiasaan."),
    ("Istilah 'daur ulang' berarti …", "mengolah kembali barang bekas menjadi barang berguna",
     "membuang sampah ke tempatnya", "membakar sampah plastik", "menimbun sampah di tanah",
     "Daur ulang adalah mengolah kembali limbah/barang bekas agar dapat digunakan lagi."),
    ("Kata 'kredibel' untuk sebuah sumber informasi berarti …", "dapat dipercaya kebenarannya",
     "paling banyak dibaca orang", "ditulis dengan bahasa sulit", "berasal dari media sosial",
     "Kredibel berarti dapat dipercaya; sumber kredibel informasinya dapat dipertanggungjawabkan."),
    ("Istilah 'mitigasi' dalam teks kebencanaan berarti …", "upaya mengurangi risiko dan dampak bencana",
     "bantuan setelah bencana terjadi", "peringatan cuaca dari pemerintah", "pembangunan kembali rumah rusak",
     "Mitigasi adalah upaya mengurangi risiko/dampak sebelum bencana terjadi."),
    ("Kata 'apresiasi' berarti …", "penghargaan atau penilaian positif terhadap karya/seseorang",
     "kritik tajam terhadap karya", "peniruan karya orang lain", "penjualan karya seni",
     "Apresiasi adalah penghargaan/penilaian positif terhadap sesuatu."),
]
SMP_KIAS = [
    ("Makna ungkapan 'tulang punggung keluarga' adalah …", "orang yang menjadi penopang utama nafkah keluarga",
     "tulang belakang manusia", "anak tertua dalam keluarga", "kepala keluarga yang galak",
     "'Tulang punggung' bermakna kias penopang utama."),
    ("Ungkapan 'memeras keringat' berarti …", "bekerja keras",
     "mengeluarkan keringat dengan diperas", "berolahraga sampai lelah", "meminta upah lebih",
     "'Memeras keringat' berarti bekerja dengan sangat keras."),
    ("Makna 'buah bibir' dalam kalimat 'Kemenangannya menjadi buah bibir' adalah …",
     "bahan pembicaraan banyak orang", "buah yang dimakan", "bibir yang merah",
     "ucapan yang manis", "'Buah bibir' berarti bahan pembicaraan."),
    ("Ungkapan 'turun tangan' berarti …", "ikut bertindak langsung menangani",
     "tangannya turun ke bawah", "menyerah pada keadaan", "meminta bantuan orang lain",
     "'Turun tangan' berarti ikut campur bertindak langsung."),
    ("Makna kias 'api semangat' adalah …", "semangat yang membara/kuat",
     "api yang menyala besar", "kemarahan yang meledak", "cahaya lampu semangat",
     "'Api' di sini menggambarkan semangat yang kuat membara."),
    ("Ungkapan 'mata pencaharian' berarti …", "pekerjaan untuk memenuhi kebutuhan hidup",
     "mata yang mencari sesuatu", "penglihatan yang tajam", "tempat mencari pekerjaan",
     "'Mata pencaharian' adalah pekerjaan/sumber nafkah."),
    ("Makna 'ringan mulut' adalah …", "mudah berkata-kata/ramah menyapa",
     "mulutnya ringan", "suka berbohong", "pendiam dan pemalu",
     "'Ringan mulut' berarti mudah berbicara dan ramah."),
    ("Ungkapan 'gelap mata' berarti …", "hilang kesabaran hingga bertindak nekat",
     "mata tidak dapat melihat", "mengantuk berat", "tidak tahu arah jalan",
     "'Gelap mata' berarti hilang akal sehat karena emosi."),
    ("Makna kias 'jembatan ilmu' adalah …", "penghubung menuju pengetahuan",
     "jembatan tempat belajar", "buku yang sangat tebal", "guru yang galak",
     "'Jembatan' menggambarkan penghubung; ilmu adalah pengetahuan."),
    ("Ungkapan 'besar kepala' berarti …", "sombong",
     "kepalanya besar", "pandai berpikir", "pemimpin kelompok",
     "'Besar kepala' berarti sombong atau merasa paling hebat."),
]
SMP_PUISI = [
    ("Senja di Pelabuhan\nPerahu pulang membawa hari,\nombak kecil menepuk dermaga.\nNelayan tersenyum menatap langit,\nlelahnya luruh bersama jingga.",
     "ketenangan dan syukur nelayan sepulang melaut", "kemarahan nelayan pada ombak besar",
     "keramaian pasar ikan pagi hari", "ketakutan menghadapi badai"),
    ("Hujan di Kota\nGedung-gedung basah berkilau,\nlampu jalan berpendar di aspal.\nOrang bergegas menutup payung,\nkota tetap berdenyut tak kenal lelah.",
     "kesibukan kota yang terus berjalan meski hujan", "keheningan desa saat hujan",
     "kegembiraan anak bermain hujan", "kesedihan karena banjir besar"),
    ("Buku Tua\nDi rak berdebu kau menunggu,\nhalamanmu menguning dimakan waktu.\nNamun kata-katamu tetap hidup,\nmenemani siapa pun yang membukamu.",
     "nilai buku yang tetap hidup meski tua", "keinginan membuang buku lama",
     "kesulitan membaca buku tebal", "perpustakaan yang sepi pengunjung"),
    ("Pahlawan Tanpa Nama\nIa bangun sebelum fajar,\nmenyapu jalan yang lengang.\nTak ada tepuk tangan untuknya,\nnamun kota bersih karenanya.",
     "penghargaan pada pekerja sederhana yang berjasa", "keberanian prajurit di medan perang",
     "kesibukan petugas di kantor", "kemeriahan perayaan hari pahlawan"),
]


def _pad_teks(teks, target_min, r):
    """Tambah kalimat rincian sampai panjang teks mencapai target_min kata."""
    pengisi = [
        "Kegiatan itu dicatat rapi oleh pengurus agar perkembangannya dapat dipantau dari waktu ke waktu.",
        "Warga sekitar menyambut baik kegiatan tersebut karena manfaatnya terasa langsung dalam kehidupan sehari-hari.",
        "Para peserta diajak berdiskusi dan menyampaikan usul agar kegiatan berikutnya berjalan lebih baik.",
        "Selain memberi manfaat, kegiatan ini juga mempererat hubungan antarpeserta yang berasal dari berbagai latar belakang.",
        "Pengurus menekankan pentingnya kedisiplinan dan tanggung jawab selama kegiatan berlangsung.",
        "Beberapa peserta mengaku memperoleh pengetahuan baru yang sebelumnya belum mereka ketahui.",
        "Kegiatan serupa direncanakan berlanjut pada bulan berikutnya dengan peserta yang lebih banyak.",
        "Dukungan dari berbagai pihak membuat kegiatan ini dapat berjalan lancar tanpa hambatan berarti.",
        "Orang tua dan guru turut memantau kegiatan ini agar peserta tetap bersemangat mengikuti setiap pertemuan.",
        "Setiap pertemuan ditutup dengan refleksi singkat tentang hal yang telah dipelajari dan rencana berikutnya.",
        "Panitia menyiapkan daftar hadir dan dokumentasi sederhana untuk keperluan laporan kepada pihak terkait.",
        "Peserta yang berhalangan hadir dapat mengikuti pertemuan pengganti yang dijadwalkan pengurus.",
        "Suasana kegiatan berlangsung tertib dan menyenangkan sehingga peserta merasa betah berlama-lama.",
        "Ke depan, pengurus berencana menambah jumlah pendamping agar perhatian kepada peserta lebih merata.",
    ]
    r.shuffle(pengisi)
    i = 0
    while len(teks.split()) < target_min and i < len(pengisi):
        teks += " " + pengisi[i]
        i += 1
    return teks


def smp_bi_gen(grade, key):
    B = "Bahasa Indonesia"
    # Panjang stimulus berjenjang: resmi kelas 9 200-250 kata (Perka 047/2025);
    # kelas 7-8 lebih pendek sebagai fondasi (inferensi persiapan).
    target = {7: 125, 8: 165, 9: 205}[grade]

    def info_text(f):
        r = f.rng
        tema, manfaat = r.choice([
            ("bank sampah sekolah", "mengurangi sampah plastik dan melatih memilah sampah"),
            ("perpustakaan keliling", "mendekatkan buku kepada warga yang jauh dari perpustakaan"),
            ("kebun hidroponik warga", "menyediakan sayuran segar dengan lahan sempit"),
            ("kelas literasi digital lansia", "membantu lansia menggunakan layanan digital dengan aman"),
            ("posyandu remaja", "memantau kesehatan dan gizi remaja sejak dini"),
            ("sanggar tari daerah", "melestarikan tarian tradisional di kalangan anak muda"),
        ])
        nama = r.choice(NAMES)
        hari = r.choice(["Senin", "Rabu", "Jumat", "Sabtu", "Minggu"])
        j1 = r.randint(18, 70)
        j2 = j1 + r.randint(5, 35)
        tempat = r.choice(["balai warga", "aula sekolah", "taman kota", "perpustakaan desa"])
        teks = (f"Program {tema} diadakan setiap {hari} di {tempat}. Pada bulan pertama, "
                f"peserta yang tercatat ada {j1} orang. Memasuki bulan kedua, jumlah peserta "
                f"bertambah menjadi {j2} orang setelah banyak peserta mengajak keluarga dan "
                f"tetangganya. Menurut {nama}, salah seorang pengurus, program ini bertujuan "
                f"{manfaat}. Kegiatan dimulai pukul {r.choice(['07.30','08.00','15.30','16.00'])} "
                f"dan berlangsung sekitar dua jam. Peserta tidak dipungut biaya, tetapi diminta "
                f"membawa perlengkapan sendiri sesuai kebutuhan kegiatan.")
        return _pad_teks(teks, target, r), tema, manfaat, hari, j1, j2

    def fiksi_text(f):
        r = f.rng
        nama, teman = r.sample(NAMES, 2)
        sifat, konflik, tindakan, akhir = r.choice([
            ("pantang menyerah", "gagal terpilih dalam seleksi tim olimpiade sekolah",
             "berlatih soal setiap sore dan meminta bimbingan guru",
             "tahun berikutnya ia lolos seleksi dan mewakili sekolahnya"),
            ("jujur", "menemukan dompet berisi uang di koridor sekolah",
             "menyerahkan dompet itu kepada guru piket tanpa mengambil isinya",
             "pemilik dompet berterima kasih dan kejujurannya dipuji di upacara"),
            ("peduli", "melihat temannya selalu menyendiri dan tampak murung",
             "mengajak temannya bergabung dalam kelompok belajar dan mendengarkan ceritanya",
             "temannya kembali ceria dan berani tampil di depan kelas"),
            ("bertanggung jawab", "tidak sengaja memecahkan pot tanaman di depan kelas",
             "mengaku kepada guru dan mengganti pot itu dari uang sakunya",
             "guru menghargai kejujurannya dan teman-teman meneladaninya"),
        ])
        teks = (f"{nama} dikenal sebagai siswa yang {sifat}. Suatu hari, ia {konflik}. "
                f"Peristiwa itu sempat membuatnya kecewa dan ragu pada kemampuannya sendiri. "
                f"Namun, {nama} tidak larut dalam kekecewaan. Ia {tindakan}. "
                f"{teman}, sahabatnya, ikut memberi semangat setiap kali {nama} mulai lelah. "
                f"Usaha yang tekun itu akhirnya berbuah: {akhir}.")
        return _pad_teks(teks, target, r), nama, sifat, konflik, akhir

    def gen(f, level):
        r, hard = f.rng, level == "lebih-sulit"
        k = key
        if k in ("teks_jamak", "teks_jamak_evaluasi"):
            if r.random() < 0.55:
                a, b = r.sample(["taman baca keliling", "kelas musik tradisional",
                                 "bank sampah warga", "klub robotik sekolah",
                                 "sanggar lukis anak"], 2)
                ja, jb = r.randint(20, 90), r.randint(20, 90)
                if ja == jb:
                    raise ValueError("seri")
                teks = (f"Teks 1: Program {a} diikuti {ja} peserta dan diadakan setiap Sabtu pagi "
                        f"di balai warga. Pengurusnya menekankan kedisiplinan dan kerja sama.\n"
                        f"Teks 2: Program {b} diikuti {jb} peserta dan diadakan setiap Minggu sore "
                        f"di aula sekolah. Pengurusnya menekankan kreativitas dan keberanian tampil.")
                teks = _pad_teks(teks, target, r)
                kind = r.choice(["lebih_banyak", "persamaan", "perbedaan", "simpulan"])
                if kind == "lebih_banyak":
                    lebih = a if ja > jb else b
                    return f.q("Berdasarkan kedua teks, program yang pesertanya lebih banyak adalah …",
                               lebih, [x for x in [a, b, "keduanya sama banyak",
                                                   "tidak dapat ditentukan"] if x != lebih][:3],
                               f"{a} diikuti {ja} peserta, {b} diikuti {jb} peserta.",
                               "Inferensial: membandingkan teks jamak", B, level, stimulus=teks)
                if kind == "persamaan":
                    return f.q("Persamaan kedua program dalam teks adalah …",
                               "Sama-sama kegiatan pengembangan diri yang terorganisasi",
                               ["Diadakan pada hari yang sama", "Jumlah pesertanya sama",
                                "Bertempat di lokasi yang sama"],
                               "Keduanya program terorganisasi dengan pengurus dan jadwal tetap, "
                               "meski hari, tempat, dan jumlah peserta berbeda.",
                               "Inferensial: persamaan antarteks", B, level, stimulus=teks)
                if kind == "perbedaan":
                    return f.q("Perbedaan penekanan kedua program adalah …",
                               "Program pertama menekankan kedisiplinan, program kedua kreativitas",
                               ["Program pertama gratis, program kedua berbayar",
                                "Program pertama untuk anak, program kedua untuk dewasa",
                                "Program pertama di dalam ruangan, program kedua di luar ruangan"],
                               "Teks 1 menekankan kedisiplinan dan kerja sama; teks 2 kreativitas "
                               "dan keberanian tampil.",
                               "Inferensial: perbedaan antarteks", B, level, stimulus=teks)
                return f.q("Simpulan yang tepat dari kedua teks adalah …",
                           "Warga memiliki pilihan kegiatan pengembangan diri yang beragam",
                           ["Semua warga wajib mengikuti kedua program",
                            "Program di balai warga selalu lebih baik",
                            "Kegiatan hari Minggu tidak diminati warga"],
                           "Kedua teks menunjukkan dua program berbeda yang sama-sama berjalan.",
                           "Evaluasi: simpulan antarteks", B, level, stimulus=teks)
            k = "evaluasi" if k == "teks_jamak_evaluasi" else "tekstual_info"
        if k == "tekstual_info":
            teks, tema, manfaat, hari, j1, j2 = info_text(f)
            kind = r.choice(["hari", "jumlah", "tujuan", "ide_pokok", "kenaikan"])
            if kind == "hari":
                return f.q(f"Program {tema} diadakan setiap hari …", hari,
                           [d for d in ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]
                            if d != hari][:3],
                           f"Teks menyebut program diadakan setiap {hari}.",
                           "Tekstual: informasi tersurat", B, level, stimulus=teks)
            if kind == "jumlah":
                return f.num("Jumlah peserta pada bulan kedua adalah … orang.", j2,
                             f"Teks menyebut peserta bulan kedua ada {j2} orang.",
                             "Tekstual: informasi tersurat", B, level, stimulus=teks, unit="orang")
            if kind == "kenaikan":
                return f.num("Kenaikan jumlah peserta dari bulan pertama ke bulan kedua adalah … orang.",
                             j2 - j1, f"{j2} − {j1} = {j2-j1} orang.",
                             "Inferensial: mengolah informasi teks", B, level, stimulus=teks, unit="orang")
            if kind == "tujuan":
                return f.q(f"Tujuan program {tema} menurut teks adalah …",
                           manfaat[0].upper() + manfaat[1:],
                           ["Mencari keuntungan dari iuran peserta",
                            "Mengisi waktu luang pengurus",
                            "Menggantikan kegiatan belajar di sekolah"],
                           "Tujuan itu dinyatakan langsung oleh pengurus dalam teks.",
                           "Tekstual: tujuan program", B, level, stimulus=teks)
            return f.q("Ide pokok teks tersebut adalah …",
                       f"Program {tema} yang pesertanya terus bertambah",
                       ["Cara membuat laporan kegiatan bulanan",
                        "Sejarah berdirinya balai warga",
                        "Persaingan antarpeserta program"],
                       "Seluruh teks membahas program dan pertambahan pesertanya.",
                       "Inferensial: ide pokok", B, level, stimulus=teks)
        if k == "inferensial_fiksi":
            teks, nama, sifat, konflik, akhir = fiksi_text(f)
            kind = r.choice(["sifat", "amanat", "sebab", "prediksi", "konflik"])
            sifat_lain = [s for s in ["pantang menyerah", "jujur", "peduli",
                                      "bertanggung jawab", "mudah menyerah", "sombong"]
                          if s != sifat][:3]
            if kind == "sifat":
                return f.q(f"Sifat {nama} yang paling menonjol dalam cerita adalah …",
                           sifat, sifat_lain,
                           f"Tindakan {nama} menghadapi masalah menunjukkan sifat {sifat}.",
                           "Inferensial: tokoh dan sifat", B, level, stimulus=teks)
            if kind == "amanat":
                return f.q("Amanat cerita tersebut adalah …",
                           f"Kita hendaknya bersikap {sifat} dalam menghadapi masalah",
                           ["Kita boleh menyerah saat menghadapi kesulitan",
                            "Keberhasilan datang tanpa usaha",
                            "Kita tidak memerlukan bantuan sahabat"],
                           f"Cerita meneladankan sikap {sifat} melalui tokoh {nama}.",
                           "Inferensial: amanat", B, level, stimulus=teks)
            if kind == "konflik":
                return f.q("Konflik yang dialami tokoh utama adalah …",
                           konflik[0].upper() + konflik[1:],
                           ["Bertengkar hebat dengan sahabatnya",
                            "Kehilangan seluruh uang sakunya di pasar",
                            "Dimarahi guru karena terlambat masuk kelas"],
                           "Konflik itu dinyatakan pada awal cerita.",
                           "Tekstual: konflik cerita", B, level, stimulus=teks)
            if kind == "sebab":
                return f.q(f"Keberhasilan {nama} pada akhir cerita terutama disebabkan oleh …",
                           f"Sikap {sifat} dan usaha yang tekun",
                           ["Keberuntungan semata tanpa usaha",
                            "Bantuan orang yang tidak dikenal",
                            "Keputusan guru yang berubah tiba-tiba"],
                           "Teks menunjukkan usaha tekun tokoh membuahkan hasil.",
                           "Inferensial: sebab-akibat peristiwa", B, level, stimulus=teks)
            return f.q("Peristiwa yang paling mungkin terjadi setelah cerita berakhir adalah …",
                       f"Teman-teman meneladani sikap {sifat} {nama}",
                       [f"{nama} berhenti berusaha selamanya",
                        "Sekolah melarang semua kegiatan siswa",
                        "Sahabatnya menjauhi tanpa alasan"],
                       "Keteladanan tokoh wajar diikuti teman-temannya.",
                       "Inferensial: prediksi lanjutan", B, level, stimulus=teks)
        if k == "kosakata_istilah":
            if r.random() < 0.55:
                return pick_bank(f, SMP_ISTILAH, "Tekstual: istilah berbagai bidang", B, level)
            return pick_bank(f, SMP_KIAS, "Inferensial: makna kias dan ungkapan", B, level)
        if k == "evaluasi":
            teks, tema, manfaat, hari, j1, j2 = info_text(f)
            kind = r.choice(["tidak_sesuai", "relevansi", "simpulan", "keberpihakan"])
            if kind == "tidak_sesuai":
                return f.q("Pernyataan yang TIDAK sesuai dengan teks adalah …",
                           f"Peserta program berkurang menjadi {j1 - 3} orang pada bulan kedua",
                           [f"Program diadakan setiap {hari}",
                            f"Peserta bulan pertama ada {j1} orang",
                            f"Peserta bulan kedua ada {j2} orang"],
                           f"Teks menyebut peserta justru bertambah dari {j1} menjadi {j2} orang.",
                           "Evaluasi: kesesuaian informasi", B, level, stimulus=teks)
            if kind == "relevansi":
                return f.q("Sikap yang relevan ditiru dari teks untuk kehidupan sehari-hari adalah …",
                           "Berpartisipasi aktif dan mengajak orang lain dalam kegiatan bermanfaat",
                           ["Menunggu orang lain memulai kegiatan",
                            "Menghindari kegiatan bersama warga",
                            "Hanya mengikuti kegiatan yang berbayar"],
                           "Teks menunjukkan partisipasi dan ajakan membuat program berkembang.",
                           "Evaluasi: relevansi keseharian", B, level, stimulus=teks)
            if kind == "keberpihakan":
                return f.q("Sikap penulis terhadap program dalam teks adalah …",
                           "Mendukung, ditandai penyampaian manfaat dan perkembangan program",
                           ["Menolak, ditandai kritik terhadap pengurus",
                            "Netral tanpa menyebut manfaat sama sekali",
                            "Meragukan keberadaan program tersebut"],
                           "Penulis menyampaikan tujuan, manfaat, dan pertambahan peserta secara positif.",
                           "Evaluasi: keberpihakan penulis", B, level, stimulus=teks)
            return f.q("Simpulan yang tepat dari teks adalah …",
                       f"Program {tema} diminati dan bermanfaat bagi peserta",
                       [f"Program {tema} akan segera dihentikan",
                        "Peserta program hanya berasal dari satu keluarga",
                        "Program tersebut tidak memberi manfaat apa pun"],
                       f"Peserta bertambah dari {j1} menjadi {j2} orang dan manfaatnya dinyatakan jelas.",
                       "Evaluasi: simpulan", B, level, stimulus=teks)
        # puisi_apresiasi
        if r.random() < 0.6:
            puisi, isi, d1, d2, d3 = r.choice(SMP_PUISI)
            kind = r.choice(["isi", "perasaan", "citraan"])
            if kind == "isi":
                return f.q("Isi puisi tersebut adalah …", isi, [d1, d2, d3],
                           "Baris-baris puisi menggambarkan hal tersebut.",
                           "Evaluasi-apresiasi: isi puisi", B, level, stimulus=puisi)
            if kind == "perasaan":
                return f.q("Perasaan yang dominan terasa dalam puisi tersebut adalah …",
                           "tenang dan menghargai",
                           ["marah dan memberontak", "takut dan terancam", "kecewa dan putus asa"],
                           "Pilihan kata puisi menunjukkan suasana tenang dan penghargaan.",
                           "Evaluasi-apresiasi: respons emosional", B, level, stimulus=puisi)
            return f.q("Citraan yang paling kuat dalam puisi tersebut adalah …",
                       "citraan penglihatan (visual)",
                       ["citraan penciuman", "citraan perabaan", "citraan pengecapan"],
                       "Puisi didominasi gambaran yang dapat dilihat mata.",
                       "Inferensial: citraan puisi", B, level, stimulus=puisi)
        teks, nama, sifat, konflik, akhir = fiksi_text(f)
        return f.q(f"Perasaan {nama} pada akhir cerita kemungkinan besar adalah …",
                   "lega dan bangga",
                   ["marah dan kecewa", "takut dan bingung", "sedih dan menyesal"],
                   f"Setelah {akhir}, {nama} wajar merasa lega dan bangga.",
                   "Evaluasi-apresiasi: perasaan tokoh", B, level, stimulus=teks)
    return gen


# ------------------------------------------------------------- kurikulum SMP
# (kunci generator, mapel, topik, kompetensi, target, materi, contoh, elemen)
def _smp_weeks(grade):
    fokus = {7: "Fondasi kelas 7: konsep dasar Fase D, stimulus 125-160 kata, soal satu-dua langkah.",
             8: "Penguatan kelas 8: stimulus 165-200 kata, teks jamak mulai, soal dua langkah.",
             9: "Intensif kelas 9 menuju TKA akhir Mar 2027: stimulus 200-250 kata sesuai kerangka resmi, "
                "latihan berwaktu 2,5 menit/soal, strategi lewati-tandai-kembali."}[grade]
    mat_topik = {
        7: ["Bilangan bulat, rasional, dan rasio", "Bentuk aljabar dan PLSV/PtLSV",
            "Sudut dan bangun datar", "Data sederhana: tabel dan diagram",
            "Perbandingan senilai dan berbalik nilai", "Keliling dan luas bangun datar",
            "Rasio, skala, dan laju sederhana", "Penalaran campuran fondasi kelas 7"],
        8: ["Bilangan rasional, pangkat, dan persen bertingkat", "Pola, barisan, dan relasi-fungsi",
            "Pythagoras dan sudut garis sejajar", "Statistika: mean, median, modus, jangkauan",
            "SPLDV dan fungsi linear", "Lingkaran dan bangun ruang sisi datar",
            "Peluang dasar dan frekuensi relatif", "Penalaran campuran kelas 8"],
        9: ["Bilangan real: pangkat, akar, notasi ilmiah", "PLSV/PtLSV dan barisan-deret",
            "Kesebangunan, kekongruenan, dan Pythagoras", "Statistika lanjutan dan perbandingan data",
            "SPLDV, fungsi, dan pemodelan", "Transformasi dan volume bangun gabungan",
            "Peluang, frekuensi relatif, dan rasio terpadu", "Simulasi mini TKA: integrasi lintas elemen"],
    }[grade]
    bi_topik = {
        7: ["Teks informasi: info tersurat dan ide pokok", "Teks narasi/fabel: tokoh dan amanat",
            "Kosakata konteks dan istilah sederhana", "Membandingkan dua teks pendek",
            "Evaluasi: kesesuaian pernyataan dengan teks", "Puisi dan perasaan tokoh",
            "Teks jamak dan simpulan sederhana"],
        8: ["Teks berita/eksplanasi: ide pokok dan rincian", "Teks fiksi: konflik dan sebab peristiwa",
            "Istilah bidang dan makna kias", "Teks jamak: persamaan dan perbedaan",
            "Evaluasi kredibilitas dan relevansi", "Puisi: citraan dan apresiasi",
            "Teks ulasan jamak dan keberpihakan"],
        9: ["Teks informasi 200-250 kata: tekstual tuntas", "Cerpen realisme: inferensi tokoh dan nilai",
            "Istilah teknis, konotasi, dan bahasa kias", "Teks jamak: perbandingan antarteks",
            "Evaluasi: keakuratan, relevansi, keberpihakan", "Puisi dan apresiasi respons emosional",
            "Simulasi BI: teks jamak dan manajemen waktu"],
    }[grade]
    mat_keys = ["bilangan", "aljabar1", "geometri1", "data", "aljabar2",
                "geometri2", "peluang_rasio", "campuran"]
    bi_keys = ["tekstual_info", "inferensial_fiksi", "kosakata_istilah", "teks_jamak",
               "evaluasi", "puisi_apresiasi", "teks_jamak_evaluasi"]
    mat_elemen = [["Bilangan"], ["Aljabar"], ["Geometri dan Pengukuran"], ["Data dan Peluang"],
                  ["Aljabar"], ["Geometri dan Pengukuran"], ["Data dan Peluang", "Bilangan"],
                  ["Bilangan", "Aljabar", "Geometri dan Pengukuran", "Data dan Peluang"]]
    bi_elemen = [["Tekstual", "Inferensial"], ["Inferensial"], ["Tekstual", "Inferensial"],
                 ["Inferensial"], ["Evaluasi"], ["Evaluasi", "Inferensial"],
                 ["Tekstual", "Inferensial", "Evaluasi"]]
    weeks = {}
    mi = bi = 0
    for pekan in range(1, 16):
        if pekan % 2 == 1:
            topik = mat_topik[mi]
            weeks[pekan] = (
                mat_keys[mi], "Matematika", topik,
                "Knowing-Applying-Reasoning elemen " + ", ".join(mat_elemen[mi]) +
                " (kerangka TKA SMP; sebaran per pekan inferensi persiapan)",
                f"Menguasai {topik.lower()} dalam soal kontekstual berjenjang kelas {grade}.",
                f"<strong>{topik}</strong>. Kerjakan bertahap: pahami yang diketahui dan ditanya, "
                f"modelkan ke kalimat matematika, hitung, lalu periksa kewajaran dan satuan.<br>"
                f"<em>{fokus}</em>",
                [("Contoh terbimbing pekan ini", "Tulis langkah 1 (model), langkah 2 (hitung), "
                                                 "langkah 3 (periksa) sebelum memilih jawaban.")],
                mat_elemen[mi])
            mi += 1
        else:
            topik = bi_topik[bi]
            weeks[pekan] = (
                bi_keys[bi], "Bahasa Indonesia", topik,
                "Kompetensi tekstual, inferensial, evaluasi-apresiasi (kerangka TKA SMP; "
                "sebaran per pekan inferensi persiapan)",
                f"Menjawab soal {topik.lower()} dengan bukti dari teks.",
                f"<strong>{topik}</strong>. Baca teks utuh dulu, tandai informasi penting, lalu jawab "
                f"berdasarkan bukti teks — bukan pengetahuan luar. Pernyataan 'hampir benar' adalah "
                f"jebakan khas soal kompleks.<br><em>{fokus}</em>",
                [("Contoh terbimbing pekan ini", "Temukan kalimat bukti di teks sebelum memilih jawaban.")],
                bi_elemen[bi])
            bi += 1
    return weeks


SMP_FOKUS = {
    7: "Fokus kelas 7: fondasi Fase D menuju TKA kelas 9; stimulus lebih pendek dari format resmi.",
    8: "Fokus kelas 8: penguatan dan teks jamak; stimulus mendekati format resmi kelas 9.",
    9: "Fokus kelas 9: intensif menuju TKA SMP akhir Maret 2027 (BI + Matematika 30 soal/75 menit per mata uji).",
}
CATATAN_SMP = ("Basis silabus: riset TKA SMP 19 Des 2026 (Permendikdasmen 9/2025; kerangka "
               "BSKAP 047/H/AN/2025). TKA SMP resmi kelas 9, Bahasa Indonesia + Matematika; "
               "kelas 7-8 adalah fondasi berjenjang. Urutan topik per pekan dan proporsi "
               "prediksi/lebih-sulit adalah inferensi persiapan, bukan kisi-kisi resmi; "
               "proporsi resmi per elemen tidak dipublikasikan.")


CATATAN_BASIS = ("Basis silabus: prediksi riset TKA 18 Des 2026 (kerangka BSKAP 045/047/H/AN/2025). "
                 "Urutan topik per pekan, proporsi level prediksi/lebih-sulit, dan cakupan subtopik "
                 "adalah inferensi persiapan, bukan kisi-kisi resmi; proporsi resmi per elemen "
                 "tidak dipublikasikan.")


def week_dates(pekan):
    materi = START + timedelta(days=7 * (pekan - 1))
    return materi, materi + timedelta(days=3)


def build_sessions(track_id, week_defs, gen_for_week, factory, old_pools=None, catatan=None):
    """week_defs: pekan -> (mapel, kunci, topik, kompetensi, target, materi, contoh[, elemen])"""
    sessions, prev_latihan = [], []
    stats = {"old_reused": 0, "old_adapted": 0}
    for pekan in range(1, 16):
        d = week_defs[pekan]
        mapel, kunci, topik, kompetensi, target, materi, contoh = d[:7]
        elemen = d[7] if len(d) > 7 else []
        gen = gen_for_week(pekan, mapel, kunci)
        tgl_materi, tgl_uji = week_dates(pekan)
        # Keputusan Ant 18 Des 2026: sesi jatuh libur nasional digeser ke hari
        # kerja terdekat; pekan 12 (Nyepi+Lebaran) jendela async, tanggal tetap.
        GESER = {"2026-12-25": "2026-12-28", "2027-01-01": "2027-01-04",
                 "2027-01-05": "2027-01-06", "2027-02-05": "2027-02-04",
                 "2027-03-26": "2027-03-24"}
        from datetime import date as _date
        tgl_materi = _date.fromisoformat(GESER.get(tgl_materi.isoformat(), tgl_materi.isoformat()))
        tgl_uji = _date.fromisoformat(GESER.get(tgl_uji.isoformat(), tgl_uji.isoformat()))

        def draw(n_pred, n_hard, last_week_of_mapel=False):
            """Ambil soal baru: utamakan bank lama (SD) lalu generator."""
            out = []
            if old_pools and mapel in old_pools:
                pool = old_pools[mapel]
                quota = min(len(pool), n_pred) if last_week_of_mapel else min(2, len(pool))
                taken, rest = [], []
                for item in pool:
                    if len(taken) < quota and (not elemen or item["_element"] in elemen):
                        taken.append(item)
                    else:
                        rest.append(item)
                # bila elemen tidak cocok semua, tetap pakai agar bank lama termanfaatkan
                if last_week_of_mapel and len(taken) < quota:
                    need = quota - len(taken)
                    taken += rest[:need]
                    rest = rest[need:]
                old_pools[mapel] = rest
                for item in taken[:n_pred]:
                    q = {k: v for k, v in item.items() if not k.startswith("_")}
                    q["level"] = "prediksi"
                    # acak posisi opsi bank lama agar kunci tidak berpola
                    benar = q["options"][q["answer"][0]]
                    factory.rng.shuffle(q["options"])
                    q["answer"] = [q["options"].index(benar)]
                    key = (q["stimulus"], q["stem"])
                    if key in factory.seen:
                        continue
                    factory.seen.add(key)
                    out.append(q)
                    stats["old_reused"] += 1
                    if item.get("_adapted"):
                        stats["old_adapted"] += 1
            need_pred = n_pred - len(out)
            if need_pred > 0:
                out += factory.collect(gen, need_pred, "prediksi")
            if n_hard > 0:
                out += factory.collect(gen, n_hard, "lebih-sulit")
            return out

        last_of_mapel = all(week_defs[p][0] != mapel for p in range(pekan + 1, 16))
        latihan = draw(4, 1)
        for i, q in enumerate(latihan, 1):
            q["id"] = f"{track_id}-w{pekan:02d}-latihan-{i}"
        sessions.append({
            "id": f"{track_id}-w{pekan:02d}-materi", "pekan": pekan,
            "tanggal": tgl_materi.isoformat(), "jenis": "materi", "mapel": mapel,
            "topik": topik, "kompetensi": kompetensi, "target": target,
            "materi": materi, "contoh": [{"soal": s, "langkah": l} for s, l in contoh],
            "soal": latihan, "catatan": (catatan or CATATAN_BASIS) + (" Pekan ini jendela async (Nyepi+Lebaran): kerjakan kapan saja pada 9-15 Mar 2027." if pekan == 12 else ""),
        })
        # uji: 5 prediksi baru + 3 lebih-sulit + 2 pengulangan terjadwal pekan lalu
        # (pekan 1 tanpa pengulangan: 7 prediksi + 3 lebih-sulit)
        if prev_latihan:
            uji_baru = draw(5, 3, last_week_of_mapel=last_of_mapel)
            repeats = []
            for q in [x for x in prev_latihan if x["level"] == "prediksi"][:2]:
                rep = dict(q)
                rep.pop("id", None)
                rep["topik"] = "Pengulangan terjadwal — " + q["topik"]
                rep["level"] = "prediksi"
                repeats.append(rep)
            uji = uji_baru + repeats
        else:
            uji = draw(7, 3, last_week_of_mapel=last_of_mapel)
        factory.rng.shuffle(uji)
        for i, q in enumerate(uji, 1):
            q["id"] = f"{track_id}-w{pekan:02d}-uji-{i}"
        sessions.append({
            "id": f"{track_id}-w{pekan:02d}-uji", "pekan": pekan,
            "tanggal": tgl_uji.isoformat(), "jenis": "uji", "mapel": mapel,
            "topik": "Uji materi: " + topik, "kompetensi": kompetensi, "target": target,
            "materi": (f"Uji materi pekan {pekan} ({mapel}): 10 soal — 7 level prediksi "
                       f"(termasuk 2 pengulangan terjadwal pekan sebelumnya bila ada) dan "
                       f"3 level lebih-sulit. Kerjakan mandiri berwaktu, lalu periksa pembahasan."),
            "contoh": [], "soal": uji, "catatan": (catatan or CATATAN_BASIS) + (" Pekan ini jendela async (Nyepi+Lebaran): kerjakan kapan saja pada 9-15 Mar 2027." if pekan == 12 else ""),
        })
        prev_latihan = latihan
    return sessions, stats


def build():
    tracks, report = {}, {}
    for grade in (4, 5, 6):
        tid = f"sd{grade}"
        factory = Factory(seed=1000 + grade)
        pools = {m: old_pool(grade, m) for m in ("Matematika", "Bahasa Indonesia")}
        pool_sizes = {m: len(p) for m, p in pools.items()}
        defs = {}
        for pekan, d in SD_WEEKS.items():
            kunci, mapel, topik, kompetensi, target, materi, contoh, elemen = d
            defs[pekan] = (mapel, kunci, topik, kompetensi, target,
                           materi + f"<br><em>{SD_FOKUS[grade]}</em>", contoh, elemen)
        def gen_for(pekan, mapel, kunci, grade=grade):
            return sd_mat_gen(grade, kunci) if mapel == "Matematika" else sd_bi_gen(grade, kunci)
        sessions, stats = build_sessions(tid, defs, gen_for, factory, pools)
        tracks[tid] = {"nama": f"Pelatihan TKA SD Kelas {grade}",
                       "jenjang": f"SD Kelas {grade}", "sessions": sessions}
        report[tid] = {**stats, "pool_awal": pool_sizes,
                       "pool_sisa": {m: len(p) for m, p in pools.items()}}
    for grade in (7, 8, 9):
        tid = f"smp{grade}"
        factory = Factory(seed=3000 + grade)
        defs = {}
        for pekan, d in _smp_weeks(grade).items():
            kunci, mapel, topik, kompetensi, target, materi, contoh, elemen = d
            defs[pekan] = (mapel, kunci, topik, kompetensi, target,
                           materi + f"<br><em>{SMP_FOKUS[grade]}</em>", contoh, elemen)
        def gen_for(pekan, mapel, kunci, grade=grade):
            return smp_mat_gen(grade, kunci) if mapel == "Matematika" else smp_bi_gen(grade, kunci)
        sessions, stats = build_sessions(tid, defs, gen_for, factory, catatan=CATATAN_SMP)
        tracks[tid] = {"nama": f"Pelatihan TKA SMP Kelas {grade}",
                       "jenjang": f"SMP Kelas {grade}", "sessions": sessions}
        report[tid] = stats
    for tid, nama, jenjang in [("sma-ipa", "Pelatihan TKA SMA IPA", "SMA IPA"),
                               ("sma-ips", "Pelatihan TKA SMA IPS", "SMA IPS")]:
        factory = Factory(seed=2000 + (1 if tid == "sma-ipa" else 2))
        defs = {}
        for pekan in range(1, 16):
            d = SMA_WAJIB[pekan] or SMA_PILIHAN[tid][pekan]
            defs[pekan] = d
        def gen_for(pekan, mapel, kunci):
            if mapel == "Matematika":
                return sma_mat_gen(kunci)
            if mapel == "Bahasa Indonesia":
                return sma_bi_gen(kunci)
            if mapel == "Bahasa Inggris":
                return sma_en_gen(kunci)
            if mapel in ("Fisika", "Kimia", "Biologi"):
                return sma_pilihan_gen(mapel, kunci)
            return sma_ips_gen(mapel, kunci)
        sessions, stats = build_sessions(tid, defs, gen_for, factory)
        tracks[tid] = {"nama": nama, "jenjang": jenjang, "sessions": sessions}
        report[tid] = stats
    data = {"periode": {"mulai": "2026-12-22", "selesai": "2027-04-02", "pekan": 15,
                        "hari_materi": "Selasa", "hari_uji": "Jumat"},
            "tracks": tracks}
    return data, report


def main():
    data, report = build()
    out = BASE / "data.js"
    out.write_text("window.PELATIHAN = " +
                   json.dumps(data, ensure_ascii=False, indent=1) + ";\n",
                   encoding="utf-8")
    print(f"data.js ditulis: {out.stat().st_size/1024:.0f} KiB")
    for tid, track in data["tracks"].items():
        soal = [q for s in track["sessions"] for q in s["soal"]]
        unik = {(q["stimulus"], q["stem"]) for q in soal}
        repeats = [q for q in soal if q["topik"].startswith("Pengulangan terjadwal")]
        per_mapel = {}
        for q in soal:
            per_mapel[q["mapel"]] = per_mapel.get(q["mapel"], 0) + 1
        print(f"{tid}: {len(track['sessions'])} sesi, {len(soal)} soal, "
              f"{len(unik)} unik, {len(repeats)} pengulangan terjadwal, "
              f"per mapel {per_mapel}, laporan {report[tid]}")


if __name__ == "__main__":
    main()
