#!/usr/bin/env python3
"""Validasi paket Studio Pelatihan TOEFL: data.js, pemetaan-skill.json,
dan sintaks JS index.html. Jalankan: python3 validate.py"""
import json
import os
import subprocess
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
errors = []

# --- data.js lewat node ---
node_code = r"""
global.window = {};
require(process.argv[1]);
const D = window.TOEFL_PELATIHAN;
const out = {clusters: [], diagnostic: {}, miniTest: {}, simulasi: (D.simulasi||[]).length, kartu: {}};
for (const k of D.kartuStrategi || []) { out.kartu[k.section] = (out.kartu[k.section]||0)+1; if(!(k.judul||"").trim()||!(k.isi||"").trim()||!(k.program||[]).length) (out.bad=out.bad||[]).push("kartu:"+(k.judul||"?")); }
for (const c of D.clusters || []) {
  out.clusters.push({id: c.id, program: c.program, latihan: (c.latihan||[]).length,
    strategi: !!(c.strategi||"").trim(), contoh: !!c.contoh});
  for (const q of c.latihan || []) check(q, c.id);
}
function check(q, ctx) {
  if (!q.stem || !Array.isArray(q.opts) || q.opts.length !== 4 ||
      !(q.ans >= 0 && q.ans < 4) || !(q.exp||"").trim())
    out.bad = (out.bad||[]).concat([ctx + ":" + (q.id||q.stem||"?")]);
}
for (const k of ["diagnostic", "miniTest"])
  for (const p of ["itp", "ibt"]) {
    const soal = (D[k]||{})[p] || [];
    out[k][p] = soal.length;
    soal.forEach(q => { check(q, k+"-"+p); if (!q.cluster) (out.bad=out.bad||[]).push(k+"-"+p+" tanpa cluster"); });
  }
console.log(JSON.stringify(out));
"""
r = subprocess.run(["node", "-e", node_code, os.path.join(BASE, "data.js")],
                   capture_output=True, text=True)
if r.returncode != 0:
    errors.append("data.js gagal dimuat node: " + r.stderr.strip()[:300])
    data = {"clusters": [], "diagnostic": {}, "miniTest": {}, "simulasi": 0, "kartu": {}}
else:
    data = json.loads(r.stdout)
for c in data["clusters"]:
    if c["latihan"] < 3:
        errors.append(f"cluster {c['id']}: latihan {c['latihan']} < 3")
    if not c["strategi"] or not c["contoh"]:
        errors.append(f"cluster {c['id']}: strategi/contoh kosong")
for p in ("itp", "ibt"):
    if data["diagnostic"].get(p, 0) < 10:
        errors.append(f"diagnostic {p}: {data['diagnostic'].get(p)} soal < 10")
    if data["miniTest"].get(p, 0) < 15:
        errors.append(f"miniTest {p}: {data['miniTest'].get(p)} soal < 15")
if data["simulasi"] != 7:
    errors.append(f"tautan simulasi {data['simulasi']} != 7")
for sec in ("Reading","Listening","Structure & Written Expression","Speaking","Writing"):
    if data.get("kartu",{}).get(sec,0) < 10:
        errors.append(f"kartu strategi {sec}: {data.get('kartu',{}).get(sec,0)} < 10")
if data.get("bad"):
    errors.append("soal tidak valid: " + ", ".join(data["bad"][:10]))

# --- pemetaan-skill.json ---
try:
    pemetaan = json.load(open(os.path.join(BASE, "pemetaan-skill.json")))
    sets = pemetaan.get("sets", pemetaan)
    if isinstance(sets, dict):
        sets = list(sets.values())
    total_soal = 0
    for s in sets:
        soal = s.get("soal", [])
        total_soal += len(soal)
        if s.get("total") != len(soal):
            errors.append(f"pemetaan {s.get('set')}: total {s.get('total')} != {len(soal)} soal")
        if sum(s.get("distribusi", {}).values()) != len(soal):
            errors.append(f"pemetaan {s.get('set')}: distribusi tidak menjumlah ke total")
        for q in soal:
            if not q.get("skill_cluster"):
                errors.append(f"pemetaan {s.get('set')}: soal {q.get('id')} tanpa cluster")
                break
    print(f"pemetaan: {len(sets)} set, {total_soal} soal terpetakan")
except FileNotFoundError:
    errors.append("pemetaan-skill.json belum ada")
except Exception as e:  # noqa: BLE001
    errors.append(f"pemetaan-skill.json gagal dibaca: {e}")

# --- sintaks JS index.html ---
r = subprocess.run(["node", "-e",
                    "const s=require('fs').readFileSync(process.argv[1],'utf8');"
                    "[...s.matchAll(/<script>([\\s\\S]*?)<\\/script>/g)]"
                    ".forEach(x=>new Function(x[1]));console.log('js ok')",
                    os.path.join(BASE, "index.html")],
                   capture_output=True, text=True)
if r.returncode != 0:
    errors.append("JS index.html tidak valid: " + r.stderr.strip()[:300])

total_latihan = sum(c["latihan"] for c in data["clusters"])
print(f"kartu strategi: {data.get('kartu')}")
print(f"cluster: {len(data['clusters'])}, latihan cluster: {total_latihan}, "
      f"diagnostic: {data['diagnostic']}, miniTest: {data['miniTest']}")
if errors:
    print("GAGAL:")
    for e in errors:
        print(" -", e)
    sys.exit(1)
print("LULUS: semua pemeriksaan paket terpenuhi.")
