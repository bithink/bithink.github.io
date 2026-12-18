#!/usr/bin/env python3
"""Validasi data.js pelatihan TKA terhadap kontrak platform.

Memeriksa: 8 track x 30 sesi; tanggal Selasa (materi) / Jumat (uji) berurutan
22 Des 2026-2 Apr 2027; jenis bergantian materi/uji; sesi materi 5 soal +
materi + contoh; sesi uji 10 soal dengan 7 prediksi + 3 lebih-sulit;
4 opsi unik, tepat 1 kunci dalam rentang, pembahasan ada; id sesi dan soal unik.
Mencetak cakupan soal per track (total, unik, pengulangan terjadwal, per mapel).
Keluar dengan kode 1 bila ada pelanggaran.
"""
import json
import sys
from collections import Counter
from datetime import date, timedelta
from pathlib import Path

BASE = Path(__file__).resolve().parent
START = date(2026, 12, 22)
EXPECTED_TRACKS = {"sd4", "sd5", "sd6", "smp7", "smp8", "smp9", "sma-ipa", "sma-ips"}


def load():
    text = (BASE / "data.js").read_text(encoding="utf-8")
    assert text.startswith("window.PELATIHAN = "), "data.js harus diawali window.PELATIHAN ="
    return json.loads(text[len("window.PELATIHAN = "):].rstrip().rstrip(";"))


def main():
    errors = []
    data = load()
    periode = data.get("periode", {})
    if periode != {"mulai": "2026-12-22", "selesai": "2027-04-02", "pekan": 15,
                   "hari_materi": "Selasa", "hari_uji": "Jumat"}:
        errors.append(f"periode tidak sesuai kontrak: {periode}")
    tracks = data.get("tracks", {})
    if set(tracks) != EXPECTED_TRACKS:
        errors.append(f"track harus {sorted(EXPECTED_TRACKS)}, ditemukan {sorted(tracks)}")

    session_ids, question_ids = set(), set()
    for tid in sorted(tracks):
        track = tracks[tid]
        sessions = track.get("sessions", [])
        if len(sessions) != 30:
            errors.append(f"{tid}: {len(sessions)} sesi, harus 30")
        soal_semua = []
        for idx, s in enumerate(sessions):
            pekan = idx // 2 + 1
            jenis = "materi" if idx % 2 == 0 else "uji"
            tgl = START + timedelta(days=7 * (pekan - 1) + (0 if jenis == "materi" else 3))
            GESER = {"2026-12-25": "2026-12-28", "2027-01-01": "2027-01-04",
                     "2027-01-05": "2027-01-06", "2027-02-05": "2027-02-04",
                     "2027-03-26": "2027-03-24"}
            tgl = date.fromisoformat(GESER.get(tgl.isoformat(), tgl.isoformat()))
            label = f"{tid} sesi#{idx + 1} ({s.get('id')})"
            if s.get("id") in session_ids:
                errors.append(f"{label}: id sesi duplikat")
            session_ids.add(s.get("id"))
            if s.get("pekan") != pekan or s.get("jenis") != jenis:
                errors.append(f"{label}: pekan/jenis harus {pekan}/{jenis}, "
                              f"ditemukan {s.get('pekan')}/{s.get('jenis')}")
            if s.get("tanggal") != tgl.isoformat():
                errors.append(f"{label}: tanggal harus {tgl.isoformat()}, "
                              f"ditemukan {s.get('tanggal')}")
            weekday = date.fromisoformat(s["tanggal"]).weekday()  # Senin=0
            if weekday >= 5:
                errors.append(f"{label}: {s['tanggal']} jatuh akhir pekan")
            for field in ("mapel", "topik", "kompetensi", "target", "materi"):
                if not str(s.get(field, "")).strip():
                    errors.append(f"{label}: field {field} kosong")
            soal = s.get("soal", [])
            if jenis == "materi":
                if len(soal) != 5:
                    errors.append(f"{label}: sesi materi harus 5 soal, ditemukan {len(soal)}")
                if not (1 <= len(s.get("contoh", [])) <= 2):
                    errors.append(f"{label}: sesi materi harus 1-2 contoh")
                for c in s.get("contoh", []):
                    if not c.get("soal") or not c.get("langkah"):
                        errors.append(f"{label}: contoh tidak lengkap {c}")
            else:
                if len(soal) != 10:
                    errors.append(f"{label}: sesi uji harus 10 soal, ditemukan {len(soal)}")
                levels = Counter(q.get("level") for q in soal)
                if levels != Counter({"prediksi": 7, "lebih-sulit": 3}):
                    errors.append(f"{label}: komposisi level harus 7 prediksi + 3 lebih-sulit, "
                                  f"ditemukan {dict(levels)}")
            for q in soal:
                soal_semua.append(q)
                qlabel = f"{label} soal {q.get('id')}"
                if q.get("id") in question_ids:
                    errors.append(f"{qlabel}: id soal duplikat")
                question_ids.add(q.get("id"))
                if not str(q.get("stem", "")).strip():
                    errors.append(f"{qlabel}: stem kosong")
                if "stimulus" not in q:
                    errors.append(f"{qlabel}: field stimulus tidak ada")
                opts = q.get("options", [])
                if len(opts) != 4 or len(set(opts)) != 4 or not all(str(o).strip() for o in opts):
                    errors.append(f"{qlabel}: harus 4 opsi unik tak kosong, ditemukan {opts}")
                ans = q.get("answer", [])
                if len(ans) != 1 or not isinstance(ans[0], int) or not (0 <= ans[0] < 4):
                    errors.append(f"{qlabel}: kunci harus tepat 1 dalam rentang 0-3, ditemukan {ans}")
                if not str(q.get("explanation", "")).strip():
                    errors.append(f"{qlabel}: pembahasan kosong")
                if q.get("level") not in ("prediksi", "lebih-sulit"):
                    errors.append(f"{qlabel}: level tidak valid {q.get('level')}")
                for field in ("topik", "mapel"):
                    if not str(q.get(field, "")).strip():
                        errors.append(f"{qlabel}: field {field} kosong")
        unik = {(q["stimulus"], q["stem"]) for q in soal_semua}
        repeats = [q for q in soal_semua if q["topik"].startswith("Pengulangan terjadwal")]
        # pengulangan tak bertanda: stem sama muncul >1 kali tanpa tanda
        counts = Counter((q["stimulus"], q["stem"]) for q in soal_semua)
        tak_bertanda = sum(1 for q in soal_semua
                           if counts[(q["stimulus"], q["stem"])] > 1
                           and not q["topik"].startswith("Pengulangan terjadwal"))
        # setiap kemunculan kedua harus bertanda; kemunculan pertama (latihan) tidak
        if tak_bertanda > len(soal_semua) - len(unik):
            errors.append(f"{tid}: ada pengulangan soal tanpa tanda pengulangan terjadwal")
        per_mapel = Counter(q["mapel"] for q in soal_semua)
        per_level = Counter(q["level"] for q in soal_semua)
        print(f"{tid}: {len(sessions)} sesi, {len(soal_semua)} soal, {len(unik)} unik, "
              f"{len(repeats)} pengulangan terjadwal, level {dict(per_level)}, "
              f"per mapel {dict(per_mapel)}")

    if errors:
        print(f"\nGAGAL: {len(errors)} pelanggaran")
        for e in errors[:50]:
            print(" -", e)
        return 1
    print("\nLULUS: semua pemeriksaan kontrak terpenuhi "
          f"({len(session_ids)} sesi, {len(question_ids)} id soal unik).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
