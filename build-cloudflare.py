#!/usr/bin/env python3
"""Build allowlist untuk Cloudflare Pages.

Menyalin HANYA folder rute publik dan berkas yang dipakai browser ke dist/.
Tidak ikut terbit: keamanan/, generator (*.py, petakan_skill.js), skema
(*.sql, *.txt), JSON bank internal, README/*.md, __pycache__.

Pengaturan Cloudflare Pages:
  Build command:        python3 build-cloudflare.py
  Build output folder:  dist
  Root directory:       (kosong / akar repo)
  Branch produksi:      master

Catatan: root dist/index.html diambil dari draf landing empat kartu di
landing/index.html bila ada di repo; bila tidak ada, root dibiarkan kosong
dan skrip memberi peringatan. Simulasi UTBK-SNBT kini satu repo di
simulasi-utbk-snbt/ termasuk docs riset/blueprint + peta silabus (.md
tertentu diizinkan eksplisit di ALLOW_FILES).
"""
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DIST = ROOT / "dist"

# 29 folder rute publik (termasuk simulasi-utbk-snbt) (daftar izin eksplisit; folder baru harus
# ditambahkan di sini dengan sadar agar ikut terbit).
ROUTES = [
    "toefl", "tka", "studio-terpadu", "pelatihan-tka", "toefl-pelatihan",
    "persetujuan", "riset-tka", "penalaran-matematika-sd",
    "simulasi-tka-sd", "simulasi-tka-sd-bahasa-indonesia", "simulasi-tka-smp",
    "simulasi-tka-ipa-set-1", "simulasi-tka-ipa-set-2", "simulasi-tka-ipa-set-3",
    "simulasi-tka-ipa-set-4", "simulasi-tka-ipa-set-5",
    "simulasi-tka-ips-set-1", "simulasi-tka-ips-set-2", "simulasi-tka-ips-set-3",
    "simulasi-tka-ips-set-4", "simulasi-tka-ips-set-5",
    "simulasi-toefl-itp", "simulasi-toefl-itp-set-2",
    "simulasi-toefl-itp-set-3", "simulasi-toefl-itp-set-4",
    "simulasi-toefl-ibt-set-1", "simulasi-toefl-ibt-set-2",
    "simulasi-toefl-ibt-set-3",
    "simulasi-utbk-snbt",
]

# Hanya ekstensi yang benar-benar dimuat browser.
BROWSER_EXT = {
    ".html", ".js", ".css", ".mp3", ".pdf", ".svg",
    ".png", ".jpg", ".jpeg", ".webp", ".gif", ".ico",
    ".woff", ".woff2",
}

# Berkas berekstensi browser tetapi BUKAN untuk browser (generator lokal).
EXCLUDE_FILES = {
    "toefl-pelatihan/petakan_skill.js",
}

# Berkas .md yang memang diterbitkan sebagai bacaan publik (riset UTBK).
ALLOW_FILES = {
    "simulasi-utbk-snbt/docs/RISET-DAN-BLUEPRINT.md",
    "simulasi-utbk-snbt/docs/PETA-SILABUS.md",
}

HEADERS = """/*
  X-Content-Type-Options: nosniff
  X-Frame-Options: SAMEORIGIN
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), microphone=(), geolocation=()
"""


def main() -> int:
    if DIST.exists():
        shutil.rmtree(DIST)
    DIST.mkdir(parents=True)

    copied = 0
    total_bytes = 0
    missing = []
    for route in ROUTES:
        src_dir = ROOT / route
        if not src_dir.is_dir():
            missing.append(route)
            continue
        for src in sorted(src_dir.rglob("*")):
            if not src.is_file():
                continue
            rel = src.relative_to(ROOT).as_posix()
            if src.suffix.lower() not in BROWSER_EXT and rel not in ALLOW_FILES:
                continue
            if rel in EXCLUDE_FILES:
                continue
            dst = DIST / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
            copied += 1
            total_bytes += src.stat().st_size

    # Landing root dari draf empat kartu bila tersedia di repo.
    landing = ROOT / "landing" / "index.html"
    if landing.is_file():
        shutil.copy2(landing, DIST / "index.html")
        copied += 1
        total_bytes += landing.stat().st_size
        print("landing: landing/index.html -> dist/index.html")
    else:
        print("PERINGATAN: landing/index.html tidak ada di repo; "
              "dist/ tanpa index.html root.")

    (DIST / "_headers").write_text(HEADERS, encoding="utf-8")
    copied += 1

    # Pemeriksaan akhir: berkas terlarang tidak boleh ada di dist/.
    forbidden = [
        p.relative_to(DIST).as_posix()
        for p in DIST.rglob("*")
        if p.is_file() and (
            (p.suffix.lower() in {".py", ".sql", ".txt", ".md", ".json", ".ts", ".pyc"}
             and p.relative_to(DIST).as_posix() not in ALLOW_FILES)
            or p.relative_to(DIST).parts[0] == "keamanan"
        )
    ]
    if forbidden:
        print("GAGAL: berkas terlarang ikut terbit:", forbidden, file=sys.stderr)
        return 1
    if missing:
        print("GAGAL: folder rute tidak ditemukan:", missing, file=sys.stderr)
        return 1

    print(f"OK: {copied} berkas, {total_bytes / 1e6:.1f} MB -> dist/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
