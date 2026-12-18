#!/usr/bin/env node
/*
 * petakan_skill.js — Pemetaan label skill LOKAL untuk 7 set simulasi TOEFL Bithink.
 *
 * Membaca index.html tiap set (ITP x4, iBT format 2026 x3), mengekstrak bank
 * soalnya, mengklasifikasi tiap soal ke tepat satu skill_cluster, lalu menulis
 * pemetaan-skill.json di folder yang sama dengan skrip ini.
 *
 * TIDAK mengubah set live, tidak push/publish, tidak menyentuh SQL/Studio.
 * Jalankan:  node petakan_skill.js
 *
 * Taksonomi cluster mengikuti blueprint
 * ~/workspace/proactivity/pemetaan-skill-longman-toefl/pemetaan-skill-longman-toefl.md
 * (label rumusan sendiri terinspirasi struktur skill Longman; bukan salinan
 * materi Longman), ditambah cluster tugas iBT format 2026:
 * R-KATA (complete the words), R-HARIAN (read in daily life),
 * L-RESPONS (choose a response), SP-ULANG, SP-WAWANCARA,
 * W-SUSUN, W-EMAIL, W-DISKUSI.
 *
 * Cara klasifikasi (aturan transparan, berurutan — aturan pertama yang cocok
 * menang; bukan acak):
 *   - Berdasarkan section/part lebih dulu (mis. Listening Part B ->
 *     L-PERCAKAPAN-PANJANG, Part C -> L-CERAMAH, complete-words -> R-KATA).
 *   - Lalu pola kata kunci pada stem soal dan pembahasan (exp/why) yang
 *     sudah ada di bank, plus transkrip untuk Listening Part A ITP.
 *   - Soal yang tidak kena aturan kata kunci jatuh ke cluster default
 *     section-nya (L-STRATEGI / S-KLAUSA-TUNGGAL / R-DETAIL); jumlah yang
 *     jatuh ke default dilaporkan di konsol sebagai ukuran keterbatasan.
 *
 * Cakupan iBT: seluruh item bank dipetakan, termasuk kedua cabang adaptif
 * stage 2, jadi total iBT lebih besar dari jumlah soal yang dihadapi satu
 * peserta dalam satu rute. Di iBT Set 3, varian sulit (qsH/textH/oH) adalah
 * versi lain dari soal yang sama sehingga hanya versi dasar yang dihitung.
 */
'use strict';
const fs = require('fs');
const path = require('path');
const vm = require('vm');

const ROOT = path.resolve(__dirname, '..'); // folder github-bithink-pages
const OUT = path.join(__dirname, 'pemetaan-skill.json');

const CLUSTER_SAH = new Set([
  // Listening ITP / generik
  'L-STRATEGI', 'L-SIAPA-APA-DIMANA', 'L-NEGATIF', 'L-FUNGSI', 'L-ANDAIAN',
  'L-IDIOM', 'L-PERCAKAPAN-PANJANG', 'L-CERAMAH', 'L-RESPONS',
  // Structure ITP
  'S-KLAUSA-TUNGGAL', 'S-KLAUSA-GANDA', 'S-BENTUK-KATA', 'S-VERBA',
  'S-STRUKTUR-KHUSUS', 'S-KATA-FUNGSI',
  // Reading ITP / generik + tugas iBT
  'R-KOSAKATA', 'R-REFERENSI', 'R-DETAIL', 'R-INFERENSI',
  'R-GAGASAN-UTAMA', 'R-ORGANISASI', 'R-KATA', 'R-HARIAN',
  // Speaking / Writing iBT format 2026
  'SP-ULANG', 'SP-WAWANCARA', 'W-SUSUN', 'W-EMAIL', 'W-DISKUSI',
]);

/* ------------------------------------------------------------------ */
/* Ekstraksi bank soal dari index.html                                 */
/* Script halaman dijalankan di sandbox vm dengan stub API browser     */
/* yang permisif, lalu variabel data diekspor lewat epilog.            */
/* ------------------------------------------------------------------ */
const NAMA_DATA = [
  'QUESTIONS', 'LISTENING_A', // ITP (semua set)
  'CW', 'DAILY', 'ACAD', 'LISTEN', 'BUILD', 'EMAIL_PROMPT', 'DISCUSSION',
  'REPEAT', 'INTERVIEW', // iBT set 1 (REPEAT/INTERVIEW juga set 3)
  'DATA', // iBT set 2
  'READING_STAGE1', 'READING_STAGE2', 'LISTENING_STAGE1', 'LISTENING_STAGE2',
  'BUILD_SENTENCE', 'EMAIL_TASK', 'DISCUSSION_TASK', // iBT set 3
];

function stubEl() {
  const f = function () { return stubEl(); };
  return new Proxy(f, {
    get: (t, p) => {
      if (p === Symbol.toPrimitive) return () => '';
      if (p === 'length') return 0;
      if (p === 'style' || p === 'dataset') return {};
      if (p === 'classList') return { add() {}, remove() {}, toggle() {}, contains: () => false };
      if (p === 'querySelectorAll') return () => [];
      if (p === 'querySelector') return () => stubEl();
      if (p === 'getBoundingClientRect') return () => ({ top: 0, left: 0, width: 0, height: 0 });
      return stubEl();
    },
    set: () => true,
    apply: () => stubEl(),
  });
}

function ekstrak(dir) {
  const html = fs.readFileSync(path.join(ROOT, dir, 'index.html'), 'utf8');
  const scripts = [...html.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)].map(m => m[1]);
  if (!scripts.length) throw new Error(dir + ': tidak ada <script>');
  const sandbox = {
    console, setTimeout: () => 0, setInterval: () => 0,
    clearTimeout() {}, clearInterval() {},
    localStorage: { getItem: () => null, setItem() {}, removeItem() {} },
    sessionStorage: { getItem: () => null, setItem() {}, removeItem() {} },
    navigator: { userAgent: 'node', mediaDevices: {} },
    location: { href: 'https://example.invalid/', search: '', hash: '' },
    document: stubEl(),
    Audio: function () { return stubEl(); },
    speechSynthesis: stubEl(),
    SpeechSynthesisUtterance: function () {},
    MediaRecorder: function () {},
    Blob: function () {},
    URL: { createObjectURL: () => '', revokeObjectURL() {} },
    fetch: () => Promise.reject(new Error('tanpa jaringan')),
    requestAnimationFrame: () => 0,
    alert() {}, confirm: () => false, prompt: () => null,
    matchMedia: () => ({ matches: false, addEventListener() {} }),
    getComputedStyle: () => ({}),
    innerWidth: 1280, innerHeight: 800, devicePixelRatio: 1,
  };
  ['addEventListener', 'removeEventListener', 'scrollTo', 'scroll',
   'resizeTo', 'open', 'close', 'print', 'focus', 'blur', 'postMessage',
  ].forEach(k => { sandbox[k] = () => {}; });
  sandbox.window = sandbox;
  sandbox.globalThis = sandbox;
  sandbox.self = sandbox;
  vm.createContext(sandbox);
  const epilog = '\n;globalThis.__X__={' + NAMA_DATA.map(
    n => `${n}:(typeof ${n}!=='undefined'?${n}:undefined)`).join(',') + '};';
  for (const s of scripts) vm.runInContext(s + epilog, sandbox, { timeout: 10000 });
  return sandbox.__X__;
}

/* ------------------------------------------------------------------ */
/* Normalisasi: tiap set -> [{id, section, part, stem, exp, teks}]     */
/* teks = transkrip (Listening Part A) untuk kata kunci tambahan.      */
/* ------------------------------------------------------------------ */
function normalisasiITP(x) {
  // QUESTIONS sudah dibangun halaman: {id, section, no, part, stem, opts, ans, exp}
  const transkrip = {};
  (x.LISTENING_A || []).forEach((it, i) => {
    transkrip['L' + (i + 1)] = (it.lines || [])
      .map(l => (Array.isArray(l) ? l[1] : String(l))).join(' ');
  });
  return x.QUESTIONS.map(q => ({
    id: q.id, section: q.section, part: q.part,
    stem: q.stem || '', exp: q.exp || '', teks: transkrip[q.id] || '',
  }));
}

const hitungBlank = t => (String(t).match(/\[\[[^\]]*\]\]|\[[^\]]+\]/g) || []).length;

function normalisasiIBT1(x) {
  const out = [];
  for (const g of x.CW) // complete the words: 1 soal per blank
    for (let i = 0; i < hitungBlank(g.text); i++)
      out.push({ id: `${g.id}-${i + 1}`, section: 'reading', part: `Complete the Words (stage ${g.stage})`, stem: '', exp: '', tugas: 'R-KATA' });
  for (const g of x.DAILY)
    g.qs.forEach((q, i) => out.push({ id: `${g.id}-${i + 1}`, section: 'reading', part: `Read in Daily Life (stage ${g.stage})`, stem: q.q, exp: q.why || '', tugas: 'R-HARIAN' }));
  for (const g of x.ACAD)
    g.qs.forEach((q, i) => out.push({ id: `${g.id}-${i + 1}`, section: 'reading', part: `Read an Academic Passage (stage ${g.stage})`, stem: q.q, exp: q.why || '' }));
  for (const g of x.LISTEN)
    g.qs.forEach((q, i) => out.push({
      id: `${g.id}-${i + 1}`, section: 'listening', part: `${g.kind} (stage ${g.stage})`,
      stem: q.q, exp: q.why || '',
      tugas: g.kind === 'Choose a Response' ? 'L-RESPONS' : undefined,
      jenisDengar: g.kind,
    }));
  x.BUILD.forEach((b, i) => out.push({ id: `build-${i + 1}`, section: 'writing', part: 'Build a Sentence', stem: b.prompt || '', exp: '', tugas: 'W-SUSUN' }));
  out.push({ id: 'email-1', section: 'writing', part: 'Write an Email', stem: '', exp: '', tugas: 'W-EMAIL' });
  out.push({ id: 'discussion-1', section: 'writing', part: 'Write for an Academic Discussion', stem: '', exp: '', tugas: 'W-DISKUSI' });
  x.REPEAT.forEach((r, i) => out.push({ id: `repeat-${i + 1}`, section: 'speaking', part: 'Listen and Repeat', stem: String(r), exp: '', tugas: 'SP-ULANG' }));
  x.INTERVIEW.forEach((r, i) => out.push({ id: `interview-${i + 1}`, section: 'speaking', part: 'Take an Interview', stem: String(r), exp: '', tugas: 'SP-WAWANCARA' }));
  return out;
}

function normalisasiIBT2(x) {
  const d = x.DATA, out = [];
  const labelR = { ctw: 'Complete the Words', daily: 'Read in Daily Life', academic: 'Read an Academic Passage' };
  const labelL = { choose: 'Choose a Response', conv: 'Conversation', ann: 'Announcement', talk: 'Academic Talk' };
  for (const stage of ['stage1', 'upper', 'lower']) {
    let n = 0;
    for (const g of d.reading[stage]) {
      if (g.type === 'ctw') {
        for (let i = 0; i < hitungBlank(g.text); i++)
          out.push({ id: `reading-${stage}-${++n}`, section: 'reading', part: `${labelR.ctw} (${stage})`, stem: '', exp: '', tugas: 'R-KATA' });
      } else {
        for (const q of g.qs)
          out.push({ id: `reading-${stage}-${++n}`, section: 'reading', part: `${labelR[g.type]} (${stage})`, stem: q.q, exp: q.why || '', tugas: g.type === 'daily' ? 'R-HARIAN' : undefined });
      }
    }
    n = 0;
    for (const g of d.listening[stage]) {
      const items = g.items || g.qs;
      for (const q of items)
        out.push({
          id: `listening-${stage}-${++n}`, section: 'listening', part: `${labelL[g.type]} (${stage})`,
          stem: q.q || '', exp: q.why || '',
          tugas: g.type === 'choose' ? 'L-RESPONS' : undefined,
          jenisDengar: labelL[g.type],
        });
    }
  }
  d.writing.build.forEach((b, i) => out.push({ id: `build-${i + 1}`, section: 'writing', part: 'Build a Sentence', stem: b.prompt || '', exp: b.why || '', tugas: 'W-SUSUN' }));
  out.push({ id: 'email-1', section: 'writing', part: 'Write an Email', stem: '', exp: '', tugas: 'W-EMAIL' });
  out.push({ id: 'discussion-1', section: 'writing', part: 'Write for an Academic Discussion', stem: '', exp: '', tugas: 'W-DISKUSI' });
  d.speaking.repeat.forEach((r, i) => out.push({ id: `repeat-${i + 1}`, section: 'speaking', part: 'Listen and Repeat', stem: r.text || '', exp: '', tugas: 'SP-ULANG' }));
  d.speaking.interview.forEach((r, i) => out.push({ id: `interview-${i + 1}`, section: 'speaking', part: 'Take an Interview', stem: r.q || '', exp: '', tugas: 'SP-WAWANCARA' }));
  return out;
}

function normalisasiIBT3(x) {
  const out = [];
  const labelR = { cw: 'Complete the Words', daily: 'Read in Daily Life', acad: 'Read an Academic Passage' };
  const labelL = { resp: 'Choose a Response', conv: 'Conversation', ann: 'Announcement', talk: 'Academic Talk' };
  [['stage1', x.READING_STAGE1], ['stage2', x.READING_STAGE2]].forEach(([stage, grup]) => {
    let n = 0;
    for (const g of grup) {
      if (g.type === 'cw') { // hanya text/textE; textH = varian sulit soal sama
        for (let i = 0; i < hitungBlank(g.text || g.textE); i++)
          out.push({ id: `reading-${stage}-${++n}`, section: 'reading', part: `${labelR.cw} (${stage})`, stem: '', exp: g.exp || '', tugas: 'R-KATA' });
      } else {
        for (const q of g.qs) // qs saja; qsH = varian sulit soal sama
          out.push({ id: `reading-${stage}-${++n}`, section: 'reading', part: `${labelR[g.type]} (${stage})`, stem: q.q, exp: q.exp || '', tugas: g.type === 'daily' ? 'R-HARIAN' : undefined });
      }
    }
  });
  [['stage1', x.LISTENING_STAGE1], ['stage2', x.LISTENING_STAGE2]].forEach(([stage, grup]) => {
    let n = 0;
    for (const g of grup) {
      if (g.type === 'resp') {
        out.push({ id: `listening-${stage}-${++n}`, section: 'listening', part: `${labelL.resp} (${stage})`, stem: '', exp: g.exp || '', tugas: 'L-RESPONS', jenisDengar: labelL.resp });
      } else {
        for (const q of g.qs)
          out.push({ id: `listening-${stage}-${++n}`, section: 'listening', part: `${labelL[g.type]} (${stage})`, stem: q.q, exp: q.exp || '', jenisDengar: labelL[g.type] });
      }
    }
  });
  x.BUILD_SENTENCE.forEach((b, i) => out.push({ id: `build-${i + 1}`, section: 'writing', part: 'Build a Sentence', stem: b.prompt || '', exp: b.exp || '', tugas: 'W-SUSUN' }));
  out.push({ id: 'email-1', section: 'writing', part: 'Write an Email', stem: '', exp: '', tugas: 'W-EMAIL' });
  out.push({ id: 'discussion-1', section: 'writing', part: 'Write for an Academic Discussion', stem: '', exp: '', tugas: 'W-DISKUSI' });
  x.REPEAT.forEach((r, i) => out.push({ id: `repeat-${i + 1}`, section: 'speaking', part: 'Listen and Repeat', stem: String(r), exp: '', tugas: 'SP-ULANG' }));
  x.INTERVIEW.forEach((r, i) => out.push({ id: `interview-${i + 1}`, section: 'speaking', part: 'Take an Interview', stem: r.q || String(r), exp: '', tugas: 'SP-WAWANCARA' }));
  return out;
}

/* ------------------------------------------------------------------ */
/* Aturan klasifikasi (berurutan; yang pertama cocok menang)           */
/* ------------------------------------------------------------------ */
const IDIOM = [
  'jump the gun', 'caught me off guard', 'caught off guard', 'tell me about it',
  'goes the extra mile', 'go the extra mile', 'might as well', 'break the ice',
  'piece of cake', 'hit the books', 'under the weather', 'once in a blue moon',
  'cost an arm and a leg', 'let the cat out of the bag', 'on the same page',
  'get the hang of', 'call it a day', 'in the same boat', 'a blessing in disguise',
  'back to square one', 'burn the midnight oil', 'cut corners', 'down to earth',
  'feel like', 'look forward to', 'put off', 'run into', 'take advantage of',
  'make up my mind', 'make up your mind', 'change my mind', 'change your mind',
  'keep an eye on', 'out of the question', 'by the way', 'as a matter of fact',
  'on purpose', 'in charge of', 'get rid of', 'take part in', 'keep in mind',
];

function klasifikasiListeningITP(q) {
  if (/Part B/.test(q.part)) return 'L-PERCAKAPAN-PANJANG';
  if (/Part C/.test(q.part)) return 'L-CERAMAH';
  const stem = q.stem.toLowerCase(), exp = q.exp.toLowerCase(), teks = (q.teks || '').toLowerCase();
  // 1. Andaian: wish / kondisi tak nyata
  if (/\bwish\b|if only|\bwould have \w+(ed|en)\b|\bshould have\b|\bif\b[^.?!]*\bwould\b/.test(teks)
      || /seandainya|andaikan|penyesalan|kondisi tak nyata/.test(exp)) return 'L-ANDAIAN';
  // 2. Idiom: pembahasan mengutip ungkapan Inggris (minimal dua kata) lalu
  //    menjelaskan artinya, atau ungkapan dari daftar idiom ada di transkrip
  if (/['‘][a-z]+ [a-z' ]+['’]\s*(berarti|adalah ungkapan|bermakna)/.test(exp)
      || /ungkapan|idiom|phrasal/.test(exp)
      || IDIOM.some(i => teks.includes(i))) return 'L-IDIOM';
  // 3a. Fungsi kuat: pembahasan menyatakan saran/usulan secara eksplisit
  //     (menang atas penanda negatif yang hanya insidental di transkrip)
  if (/menyarankan|mengusulkan|merekomendasikan/.test(exp)) return 'L-FUNGSI';
  // 3b. Negatif: penanda negatif kuat / almost negative
  if (/\b(hardly|barely|scarcely|seldom|rarely)\b|no longer|not [a-z ]+ anymore/.test(teks)
      || /\b(hardly|barely|scarcely|seldom|rarely)\b|hampir tidak|jarang sekali|negatif/.test(exp)) return 'L-NEGATIF';
  // 4. Fungsi: saran, persetujuan, ketidakpastian, penekanan, sikap
  if (/\b(suggest|recommend|advise|propose|agree|feel about|opinion)\b/.test(stem)
      || /menyarankan|mengusulkan|merekomendasikan|setuju|tidak yakin|ragu|terkejut|menekankan|nada (tidak|heran|kesal)/.test(exp)) return 'L-FUNGSI';
  // 5. Siapa/apa/di mana: pelaku, objek, tempat
  if (/^(who|where)\b/.test(stem)
      || /what does the (man|woman) (want|need)\b|what (is|was) the (man|woman)('s)? (job|major|occupation)/.test(stem)
      || /probably (take place|happen|be)|where (does|did|will|is)/.test(stem)) return 'L-SIAPA-APA-DIMANA';
  // 6. Default: strategi umum (fokus baris terakhir, sinonim jawaban)
  return 'L-STRATEGI';
}

function klasifikasiStructure(q) {
  const stem = q.stem.toLowerCase(), exp = q.exp.toLowerCase(), semua = stem + ' ' + exp;
  // 1. Struktur khusus: inversi, paralelisme, aposisi, frasa partisipel
  if (/inversi|paralel|aposisi|reduced|participle|partisipel|korelatif|cleft|dua aksi|having \w+(ed|en)\b/.test(exp)
      || /\bnot only\b|\beither\b[^.]*\bor\b|\bneither\b[^.]*\bnor\b/.test(semua)) return 'S-STRUKTUR-KHUSUS';
  // 2. Klausa ganda: konektor, klausa nomina/adjektiva/adverbia
  if (/klausa (relatif|nomina|adverbia|anak|bawahan|dependen|pengganti)|relative clause|konektor|penghubung|subordinat|konjungsi|pertanyaan tidak langsung|urutan pernyataan/.test(exp)
      || /\b(although|though|because|unless|whereas|while|since|if|when|which|who|whom|whose|that)\b/.test(stem) && /klausa|penghubung|konektor/.test(exp)) return 'S-KLAUSA-GANDA';
  // 3. Verba: tense, modal, pasif, gerund/infinitive, causative
  if (/gerund|infinitive|pasif|tense|modal|subjunctive|causative|perfect|auxiliary|verb-ing|bentuk verba|verba (utama|dasar|bantu)|pola '[^']*\bto\b/.test(exp)
      && !/butuh verba utama|membutuhkan verba utama|tanpa verba utama/.test(exp)) return 'S-VERBA';
  // 4. Bentuk kata: kelas kata, akhiran, komparatif/superlatif
  if (/comparative|superlative|adjective|adverb|kelas kata|akhiran|bentuk (kata|jamak|adjektiva|adverbia|nomina)|jamak tak beraturan|lebih .{0,20}dari|paling /.test(exp)) return 'S-BENTUK-KATA';
  // 5. Kata fungsi: preposisi, artikel, pronoun, quantifier, pola tetap
  //    (termasuk despite/because of + frasa benda bila pembahasan tidak
  //    membandingkannya dengan klausa — yang itu masuk klausa ganda di atas)
  if (/preposisi|artikel|kata ganti|pronoun|quantifier|pola tetap|pola yang benar|determiner|much|many|few|little|'despite'|'in spite of'|'because of'|diikuti frasa benda|konsesi/.test(exp)) return 'S-KATA-FUNGSI';
  // 6. Default: klausa tunggal (subjek–verba, kelengkapan klausa)
  return 'S-KLAUSA-TUNGGAL';
}

function klasifikasiReading(q) {
  const stem = q.stem.toLowerCase();
  if (/main idea|mainly about|main point|best title|primarily (about|concerned)/.test(stem)) return 'R-GAGASAN-UTAMA';
  // Rujukan kata ganti -> referensi; makna kata/frasa -> kosakata
  const ref = stem.match(/['"](it|they|them|this|that|these|those|he|she|his|her|their|which|one)['"]\s+(in|refers)/);
  if (ref || /\brefers to\b/.test(stem) && /\b(pronoun|kata ganti)\b/.test(q.exp.toLowerCase())) return 'R-REFERENSI';
  if (/closest in meaning|meaning of|the word|the phrase|refers to|defined (in|as)|definition/.test(stem)) return 'R-KOSAKATA';
  if (/purpose of (paragraph|the)|author'?s purpose|organized|organization|mentioned because|function of|why does the author mention|why (is|was|are|were) .{0,60} mentioned|illustrates|example of .* (is|was) (given|mentioned)/.test(stem)) return 'R-ORGANISASI';
  if (/infer|imply|implies|suggest|probably|concluded|conclusion|most likely|attitude/.test(stem)) return 'R-INFERENSI';
  return 'R-DETAIL'; // termasuk negatif faktual (NOT true/mentioned)
}

function klasifikasiListeningGenerik(q) {
  // Percakapan/pengumuman/ceramah iBT: fungsi & sikap -> L-FUNGSI,
  // selebihnya cluster percakapan panjang / ceramah sesuai jenisnya.
  const stem = q.stem.toLowerCase();
  if (/why does the (man|woman|speaker|professor) (mention|say)|attitude|imply|infer|suggest|purpose of saying|how does the (man|woman) feel/.test(stem)) return 'L-FUNGSI';
  return q.jenisDengar === 'Conversation' ? 'L-PERCAKAPAN-PANJANG' : 'L-CERAMAH';
}

function klasifikasi(q) {
  if (q.tugas) return q.tugas; // tugas iBT: R-KATA/R-HARIAN/L-RESPONS/SP-*/W-*
  if (q.section === 'listening' && q.jenisDengar) return klasifikasiListeningGenerik(q);
  if (q.section === 'listening') return klasifikasiListeningITP(q);
  if (q.section === 'structure') return klasifikasiStructure(q);
  if (q.section === 'reading') return klasifikasiReading(q);
  throw new Error('section tak dikenal: ' + JSON.stringify(q));
}

const DEFAULT_CLUSTER = { listening: 'L-STRATEGI', structure: 'S-KLAUSA-TUNGGAL', reading: 'R-DETAIL' };

/* ------------------------------------------------------------------ */
const SETS = [
  { set: 'ITP Set 1', program: 'TOEFL ITP', dir: 'simulasi-toefl-itp', normalisasi: normalisasiITP, target: 140 },
  { set: 'ITP Set 2', program: 'TOEFL ITP', dir: 'simulasi-toefl-itp-set-2', normalisasi: normalisasiITP, target: 140 },
  { set: 'ITP Set 3', program: 'TOEFL ITP', dir: 'simulasi-toefl-itp-set-3', normalisasi: normalisasiITP, target: 140 },
  { set: 'ITP Set 4', program: 'TOEFL ITP', dir: 'simulasi-toefl-itp-set-4', normalisasi: normalisasiITP, target: 140 },
  { set: 'iBT Set 1', program: 'TOEFL iBT (format 2026)', dir: 'simulasi-toefl-ibt-set-1', normalisasi: normalisasiIBT1 },
  { set: 'iBT Set 2', program: 'TOEFL iBT (format 2026)', dir: 'simulasi-toefl-ibt-set-2', normalisasi: normalisasiIBT2 },
  { set: 'iBT Set 3', program: 'TOEFL iBT (format 2026)', dir: 'simulasi-toefl-ibt-set-3', normalisasi: normalisasiIBT3 },
];

function main() {
  const hasil = [];
  let gagal = false;
  for (const cfg of SETS) {
    const soalMentah = cfg.normalisasi(ekstrak(cfg.dir));
    const soal = soalMentah.map(q => ({
      id: q.id, section: q.section, part: q.part, skill_cluster: klasifikasi(q),
    }));
    const distribusi = {};
    for (const s of soal) distribusi[s.skill_cluster] = (distribusi[s.skill_cluster] || 0) + 1;

    // Validasi
    const masalah = [];
    if (cfg.target && soal.length !== cfg.target)
      masalah.push(`total ${soal.length} != target ${cfg.target}`);
    const ids = new Set(soal.map(s => s.id));
    if (ids.size !== soal.length) masalah.push('id tidak unik');
    for (const s of soal)
      if (!CLUSTER_SAH.has(s.skill_cluster)) masalah.push(`cluster tidak sah: ${s.id} ${s.skill_cluster}`);
    const jumlahDistribusi = Object.values(distribusi).reduce((a, b) => a + b, 0);
    if (jumlahDistribusi !== soal.length) masalah.push('distribusi tidak sama dengan total');
    if (masalah.length) { gagal = true; console.error(cfg.set, 'GAGAL:', masalah.join('; ')); }

    const jatuhDefault = soalMentah.filter(
      (q, i) => !q.tugas && !q.jenisDengar && soal[i].skill_cluster === DEFAULT_CLUSTER[q.section]
        && !(q.section === 'listening' && /Part [BC]/.test(q.part))).length;

    hasil.push({ set: cfg.set, program: cfg.program, total: soal.length, distribusi, soal });
    console.log(`\n${cfg.set} (${cfg.dir}): total ${soal.length} soal`
      + (cfg.target ? ` (target ${cfg.target})` : '')
      + `, jatuh ke cluster default: ${jatuhDefault}`);
    for (const [c, n] of Object.entries(distribusi).sort((a, b) => b[1] - a[1]))
      console.log(`  ${c.padEnd(22)} ${n}`);
  }
  if (gagal) { console.error('\nValidasi gagal; file tidak ditulis.'); process.exit(1); }

  const dokumen = {
    meta: {
      dibuat: new Date().toISOString(),
      skrip: 'toefl-pelatihan/petakan_skill.js',
      catatan: 'Pemetaan lokal; set live tidak diubah. Total iBT mencakup kedua cabang adaptif stage 2 (seluruh bank), bukan satu rute peserta. Klasifikasi aturan kata kunci berurutan atas section/part + stem + pembahasan (+ transkrip Listening Part A ITP); soal tanpa penanda jatuh ke cluster default section-nya.',
      cluster_sah: [...CLUSTER_SAH],
    },
    sets: hasil,
  };
  fs.writeFileSync(OUT, JSON.stringify(dokumen, null, 2) + '\n');
  console.log(`\nDitulis: ${OUT} (${hasil.reduce((a, s) => a + s.total, 0)} soal dari ${hasil.length} set)`);
}

main();
