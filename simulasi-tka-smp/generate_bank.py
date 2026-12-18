#!/usr/bin/env python3
"""Bank soal orisinal Simulasi TKA SMP kelas 7, 8, 9 (Bahasa Indonesia +
Matematika). 180 soal: per kelas per mata uji 30 soal, PG 20, MCMA 5,
Benar/Salah kompleks 5. Kerangka Perka BSKAP 047/H/AN/2025, sebaran elemen
prediksi riset SMP. Jalankan: python3 generate_bank.py -> bank.js + validasi."""
import json
from collections import Counter

from bank_bahasa import ITEMS as BI
from bank_matematika import ITEMS as MAT

items = MAT + BI
for i, it in enumerate(items, 1):
    it["id"] = f"smp-{i:03d}"

KUOTA = {
    "Matematika": {"Bilangan": 8, "Aljabar": 8,
                   "Geometri dan Pengukuran": 8, "Data dan Peluang": 6},
    "Bahasa Indonesia": {"Tekstual": 10, "Inferensial": 12,
                         "Evaluasi-Apresiasi": 8},
}
for grade in (7, 8, 9):
    for subject, kuota in KUOTA.items():
        sub = [i for i in items if i["grade"] == grade and i["subject"] == subject]
        assert len(sub) == 30, (grade, subject, len(sub))
        assert Counter(i["element"] for i in sub) == Counter(kuota), \
            (grade, subject, Counter(i["element"] for i in sub))
        assert Counter(i["type"] for i in sub) == Counter(
            {"pg": 20, "multi": 5, "bs": 5}), (grade, subject, Counter(i["type"] for i in sub))
for it in items:
    assert len(it["options"]) == 4 and len(set(it["options"])) == 4, it["id"]
    assert it["answer"] and all(0 <= a < 4 for a in it["answer"]), it["id"]
    assert it["answer"] == sorted(set(it["answer"])), it["id"]
    if it["type"] == "pg":
        assert len(it["answer"]) == 1, it["id"]
    else:
        assert 2 <= len(it["answer"]) <= 3, it["id"]
    assert it["stem"].strip() and it["explanation"].strip(), it["id"]
assert len(items) == 180

# Panjang stimulus prosa BI per kelas (puisi/bagan dikecualikan)
for grade, (lo, hi) in {7: (130, 160), 8: (165, 195), 9: (200, 250)}.items():
    stims = {}
    for it in BI:
        jt = it.get("jenis_teks", "").lower()
        if it["grade"] == grade and "puisi" not in jt and "bagan" not in jt and "jamak" not in jt:
            stims[it["stimulus"]] = len(it["stimulus"].split())
    for s, n in stims.items():
        assert lo - 15 <= n <= hi + 15, (grade, n, s[:60])
    print(f"BI kelas {grade}: {len(stims)} stimulus prosa, "
          f"{min(stims.values())}-{max(stims.values())} kata")

jamak = {it["stimulus"] for it in BI if "jamak" in it.get("jenis_teks", "").lower()}
for s in jamak:
    n = len(s.split())
    assert 400 <= n <= 520, n
    print(f"BI teks jamak kelas 9: {n} kata gabungan dua teks")

with open("bank.js", "w", encoding="utf-8") as f:
    f.write("window.BANK=" + json.dumps({"items": items}, ensure_ascii=False) + ";\n")
print("LULUS: 180 soal (3 kelas x 2 mata uji x 30), kuota elemen dan bentuk terpenuhi.")
