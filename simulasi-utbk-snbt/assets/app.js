"use strict";
/* Simulasi UTBK-SNBT 2027 Set 1 — Bithink.
   Struktur: 160 soal, 195 menit, 9 blok berwaktu, 7 subtes.
   Skor adalah estimasi latihan (model logistik 1 parameter), bukan skor resmi. */

const BLOCKS = [
  { id: "PU-I", subtest: "PU", group: "Tes Potensi Skolastik", name: "Penalaran Umum — Induktif", minutes: 10 },
  { id: "PU-D", subtest: "PU", group: "Tes Potensi Skolastik", name: "Penalaran Umum — Deduktif", minutes: 10 },
  { id: "PU-K", subtest: "PU", group: "Tes Potensi Skolastik", name: "Penalaran Umum — Kuantitatif", minutes: 10 },
  { id: "PPU", subtest: "PPU", group: "Tes Potensi Skolastik", name: "Pengetahuan dan Pemahaman Umum", minutes: 15 },
  { id: "PBM", subtest: "PBM", group: "Tes Potensi Skolastik", name: "Pemahaman Bacaan dan Menulis", minutes: 25 },
  { id: "PK", subtest: "PK", group: "Tes Potensi Skolastik", name: "Pengetahuan Kuantitatif", minutes: 20 },
  { id: "LIP", subtest: "LIP", group: "Tes Literasi", name: "Literasi Ilmu Pengetahuan", minutes: 42.5 },
  { id: "LBE", subtest: "LBE", group: "Tes Literasi", name: "Literasi Bahasa Inggris", minutes: 20 },
  { id: "PM", subtest: "PM", group: "Tes Literasi", name: "Penalaran Matematika", minutes: 42.5 },
];
const SUBTESTS = [
  { id: "PU", name: "Penalaran Umum", blocks: ["PU-I", "PU-D", "PU-K"] },
  { id: "PPU", name: "Pengetahuan dan Pemahaman Umum", blocks: ["PPU"] },
  { id: "PBM", name: "Pemahaman Bacaan dan Menulis", blocks: ["PBM"] },
  { id: "PK", name: "Pengetahuan Kuantitatif", blocks: ["PK"] },
  { id: "LIP", name: "Literasi Ilmu Pengetahuan", blocks: ["LIP"] },
  { id: "LBE", name: "Literasi Bahasa Inggris", blocks: ["LBE"] },
  { id: "PM", name: "Penalaran Matematika", blocks: ["PM"] },
];
const TYPE_LABEL = { mc: "Pilihan ganda", bs: "Benar/Salah kompleks", isian: "Isian singkat" };
const LETTERS = ["A", "B", "C", "D", "E"];
const STORE_KEY = "utbk-snbt-2027-set1-v1";
const QUESTIONS = window.QUESTIONS || [];
const byBlock = {};
for (const b of BLOCKS) byBlock[b.id] = QUESTIONS.filter((q) => q.block === b.id);

const $ = (id) => document.getElementById(id);
const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) =>
  ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

/* ---------- state ---------- */
let state = null; // {mode, name, blockIds, blockPos, qPos, answers, flags, remaining, startedAt, finishedAt}
let timerId = null;
let reviewFilter = "all";
let lastResult = null;

function saveState() {
  if (state) localStorage.setItem(STORE_KEY, JSON.stringify(state));
}
function loadState() {
  try { return JSON.parse(localStorage.getItem(STORE_KEY)); } catch { return null; }
}
function clearState() { localStorage.removeItem(STORE_KEY); state = null; }

function currentBlock() { return BLOCKS.find((b) => b.id === state.blockIds[state.blockPos]); }
function currentQuestions() { return byBlock[currentBlock().id]; }
function currentQuestion() { return currentQuestions()[state.qPos]; }

function isAnswered(q) {
  const a = state.answers[q.id];
  if (a === undefined || a === null || a === "") return false;
  if (q.type === "bs") return Array.isArray(a) && a.every((v) => v === true || v === false);
  return true;
}

/* ---------- beranda ---------- */
function renderHome() {
  show("view-home");
  const tbody = document.querySelector("#structure-table tbody");
  let html = "", lastGroup = "";
  for (const b of BLOCKS) {
    if (b.group !== lastGroup) {
      html += `<tr class="group-row"><td colspan="5">${esc(b.group)}</td></tr>`;
      lastGroup = b.group;
    }
    html += `<tr><td>${esc(b.id)}</td><td>${esc(b.name)}</td><td>${byBlock[b.id].length} soal</td>` +
      `<td>${String(b.minutes).replace(".", ",")} menit</td>` +
      `<td><button class="btn small ghost" data-practice="${esc(b.subtest)}">Latihan</button></td></tr>`;
  }
  html += `<tr><td colspan="2"><strong>Total</strong></td><td><strong>${QUESTIONS.length} soal</strong></td>` +
    `<td><strong>195 menit</strong></td><td></td></tr>`;
  tbody.innerHTML = html;

  $("practice-buttons").innerHTML = SUBTESTS.map((s) => {
    const n = s.blocks.reduce((t, id) => t + byBlock[id].length, 0);
    return `<button class="btn small ghost" data-practice="${s.id}">${esc(s.name)} (${n})</button>`;
  }).join("");
  document.querySelectorAll("[data-practice]").forEach((btn) =>
    btn.addEventListener("click", () => startExam("latihan", btn.dataset.practice)));

  const saved = loadState();
  const box = $("resume-box");
  if (saved && !saved.finishedAt) {
    const label = saved.mode === "penuh" ? "Simulasi Penuh" :
      "Latihan " + (SUBTESTS.find((s) => s.id === saved.subtestId)?.name || "");
    box.innerHTML = `<span>Ada progres tersimpan: <strong>${esc(label)}</strong> atas nama
      <strong>${esc(saved.name || "—")}</strong>, blok ${saved.blockPos + 1} dari ${saved.blockIds.length}.</span>
      <span><button id="btn-resume" class="btn">Lanjutkan</button>
      <button id="btn-discard" class="btn ghost">Buang progres</button></span>`;
    box.classList.remove("hidden");
    $("btn-resume").addEventListener("click", () => { state = saved; enterExam(); });
    $("btn-discard").addEventListener("click", () => { clearState(); renderHome(); });
  } else {
    box.classList.add("hidden");
  }
}

function show(id) {
  for (const v of ["view-home", "view-exam", "view-result"])
    $(v).classList.toggle("hidden", v !== id);
  window.scrollTo({ top: 0 });
}

/* ---------- ujian ---------- */
function startExam(mode, subtestId) {
  const name = $("participant-name").value.trim();
  if (!name) { alert("Tulis nama peserta dulu, ya."); $("participant-name").focus(); return; }
  const blockIds = mode === "penuh" ? BLOCKS.map((b) => b.id)
    : SUBTESTS.find((s) => s.id === subtestId).blocks.slice();
  state = {
    mode, subtestId: subtestId || null, name, blockIds,
    blockPos: 0, qPos: 0, answers: {}, flags: {},
    remaining: Math.round(BLOCKS.find((b) => b.id === blockIds[0]).minutes * 60),
    attemptId: (crypto.randomUUID ? crypto.randomUUID() :
      "xxxxxxxx-xxxx-4xxx-yxxx-xxxxxxxxxxxx".replace(/[xy]/g, (c) => {
        const r = Math.random() * 16 | 0;
        return (c === "x" ? r : (r & 0x3 | 0x8)).toString(16);
      })),
    studioSent: false,
    startedAt: new Date().toISOString(), finishedAt: null,
  };
  saveState();
  enterExam();
}

function enterExam() {
  show("view-exam");
  renderQuestion();
  startTimer();
}

function startTimer() {
  stopTimer();
  tick();
  timerId = setInterval(() => {
    state.remaining -= 1;
    if (state.remaining % 5 === 0) saveState();
    tick();
    if (state.remaining <= 0) {
      stopTimer();
      alert("Waktu blok " + currentBlock().name + " habis. Lanjut ke blok berikutnya.");
      advanceBlock(true);
    }
  }, 1000);
}
function stopTimer() { if (timerId) { clearInterval(timerId); timerId = null; } }
function tick() {
  const s = Math.max(0, state.remaining);
  const el = $("timer");
  el.textContent = String(Math.floor(s / 60)).padStart(2, "0") + ":" + String(s % 60).padStart(2, "0");
  el.classList.toggle("low", s <= 60);
}

function renderQuestion() {
  const block = currentBlock();
  const qs = currentQuestions();
  const q = currentQuestion();
  $("exam-mode-label").textContent = state.mode === "penuh"
    ? `Simulasi Penuh · ${state.name}` : `Latihan · ${state.name}`;
  $("exam-block-title").textContent = block.name;
  const answered = qs.filter(isAnswered).length;
  $("exam-progress-label").textContent =
    `Blok ${state.blockPos + 1} dari ${state.blockIds.length} · ${answered} dari ${qs.length} soal terjawab`;
  $("progress-fill").style.width = (qs.length ? (answered / qs.length) * 100 : 0) + "%";

  $("q-number").textContent = `Soal ${state.qPos + 1} dari ${qs.length}`;
  $("q-topic").textContent = q.topic || "";
  $("q-type").textContent = TYPE_LABEL[q.type] || q.type;
  const passage = $("q-passage");
  if (q.passage) { passage.textContent = q.passage; passage.classList.remove("hidden"); }
  else passage.classList.add("hidden");
  $("q-stem").textContent = q.stem;

  const area = $("q-answer-area");
  const ans = state.answers[q.id];
  if (q.type === "mc") {
    area.innerHTML = `<div class="options">` + q.options.map((opt, i) =>
      `<button class="option ${ans === i ? "selected" : ""}" data-opt="${i}">
         <span class="letter">${LETTERS[i]}</span><span>${esc(opt)}</span></button>`).join("") + `</div>`;
    area.querySelectorAll("[data-opt]").forEach((btn) => btn.addEventListener("click", () => {
      state.answers[q.id] = Number(btn.dataset.opt);
      saveState(); renderQuestion();
    }));
  } else if (q.type === "bs") {
    const cur = Array.isArray(ans) ? ans : q.statements.map(() => null);
    area.innerHTML = `<table class="bs-table"><thead><tr><th>Pernyataan</th><th style="width:190px">Penilaian</th></tr></thead><tbody>` +
      q.statements.map((st, i) => `<tr><td>${esc(st)}</td><td><div class="bs-choice">
        <button data-bs="${i}" data-val="true" class="${cur[i] === true ? "selected-true" : ""}">Benar</button>
        <button data-bs="${i}" data-val="false" class="${cur[i] === false ? "selected-false" : ""}">Salah</button>
        </div></td></tr>`).join("") + `</tbody></table>`;
    area.querySelectorAll("[data-bs]").forEach((btn) => btn.addEventListener("click", () => {
      const next = Array.isArray(state.answers[q.id]) ? state.answers[q.id].slice()
        : q.statements.map(() => null);
      next[Number(btn.dataset.bs)] = btn.dataset.val === "true";
      state.answers[q.id] = next;
      saveState(); renderQuestion();
    }));
  } else {
    area.innerHTML = `<input id="isian-input" class="isian-input" type="text" inputmode="decimal"
      placeholder="Tulis jawaban singkat" value="${esc(ans ?? "")}">
      <p class="note">Isi angka/kata saja tanpa satuan, sesuai perintah soal.</p>`;
    const input = $("isian-input");
    input.addEventListener("input", () => {
      state.answers[q.id] = input.value;
      saveState(); renderNav(); renderProgressOnly();
    });
  }

  $("btn-prev").disabled = state.qPos === 0;
  $("btn-next").disabled = state.qPos === qs.length - 1;
  $("btn-flag").classList.toggle("flagged", !!state.flags[q.id]);
  $("btn-flag").textContent = state.flags[q.id] ? "⚑ Ditandai ragu-ragu" : "⚑ Ragu-ragu";
  $("btn-finish-block").textContent = state.blockPos === state.blockIds.length - 1
    ? "Selesai dan lihat hasil" : "Selesai blok ini, lanjut blok berikutnya";
  renderNav();
}

function renderProgressOnly() {
  const qs = currentQuestions();
  const answered = qs.filter(isAnswered).length;
  $("exam-progress-label").textContent =
    `Blok ${state.blockPos + 1} dari ${state.blockIds.length} · ${answered} dari ${qs.length} soal terjawab`;
  $("progress-fill").style.width = (qs.length ? (answered / qs.length) * 100 : 0) + "%";
}

function renderNav() {
  const qs = currentQuestions();
  $("q-nav").innerHTML = qs.map((q, i) => {
    const cls = [isAnswered(q) ? "answered" : "", state.flags[q.id] ? "flagged" : "",
      i === state.qPos ? "current" : ""].join(" ");
    return `<button class="${cls}" data-nav="${i}">${i + 1}</button>`;
  }).join("");
  document.querySelectorAll("[data-nav]").forEach((btn) => btn.addEventListener("click", () => {
    state.qPos = Number(btn.dataset.nav); saveState(); renderQuestion();
  }));
}

function advanceBlock(fromTimer) {
  if (state.blockPos >= state.blockIds.length - 1) { finishExam(); return; }
  state.blockPos += 1;
  state.qPos = 0;
  state.remaining = Math.round(currentBlock().minutes * 60);
  saveState();
  renderQuestion();
  startTimer();
}

/* ---------- penilaian ---------- */
function normalizeIsian(v) {
  return String(v ?? "").trim().toLowerCase().replace(/\s+/g, "").replace(",", ".");
}
function scoreQuestion(q, ans) {
  // mengembalikan 0..1
  if (ans === undefined || ans === null || ans === "") return 0;
  if (q.type === "mc") return ans === q.answer ? 1 : 0;
  if (q.type === "bs") {
    if (!Array.isArray(ans)) return 0;
    let right = 0;
    q.answer.forEach((key, i) => { if (ans[i] === key) right += 1; });
    return right / q.answer.length;
  }
  const a = normalizeIsian(ans), key = normalizeIsian(q.answer);
  const na = Number(a), nk = Number(key);
  if (a !== "" && Number.isFinite(na) && Number.isFinite(nk))
    return Math.abs(na - nk) < 1e-9 ? 1 : 0;
  return a === key ? 1 : 0;
}

function estimateScore(items) {
  // items: [{u: 0..1, b: kesulitan}] -> skor estimasi 200..800
  if (!items.length) return null;
  let theta = 0;
  for (let iter = 0; iter < 60; iter++) {
    let g = -theta / (1.5 * 1.5), h = -1 / (1.5 * 1.5);
    for (const it of items) {
      const p = 1 / (1 + Math.exp(-(theta - it.b)));
      g += it.u - p;
      h -= p * (1 - p);
    }
    const step = g / h;
    theta -= step;
    theta = Math.max(-3, Math.min(3, theta));
    if (Math.abs(step) < 1e-6) break;
  }
  return Math.round(Math.max(200, Math.min(800, 500 + 100 * theta)));
}

function finishExam() {
  stopTimer();
  state.finishedAt = new Date().toISOString();
  saveState();
  const scopeBlocks = new Set(state.blockIds);
  const scope = QUESTIONS.filter((q) => scopeBlocks.has(q.block));
  const perQuestion = scope.map((q) => ({
    q, ans: state.answers[q.id], u: scoreQuestion(q, state.answers[q.id]),
    flagged: !!state.flags[q.id],
  }));

  const subtestResults = [];
  for (const s of SUBTESTS) {
    const items = perQuestion.filter((r) => r.q.subtest === s.id);
    if (!items.length) continue;
    subtestResults.push({
      id: s.id, name: s.name, total: items.length,
      correct: items.filter((r) => r.u === 1).length,
      points: items.reduce((t, r) => t + r.u, 0),
      score: estimateScore(items.map((r) => ({ u: r.u, b: r.q.difficulty ?? 0 }))),
    });
    if (s.id === "LIP") {
      for (const [label, prefix] of [["Saintek", "Saintek"], ["Soshum", "Soshum"]]) {
        const part = items.filter((r) => (r.q.topic || "").startsWith(prefix));
        if (part.length) subtestResults.push({
          id: "LIP-" + label, name: "Literasi Ilmu Pengetahuan — " + label,
          total: part.length, correct: part.filter((r) => r.u === 1).length,
          points: part.reduce((t, r) => t + r.u, 0),
          score: estimateScore(part.map((r) => ({ u: r.u, b: r.q.difficulty ?? 0 }))),
          sub: true,
        });
      }
    }
  }
  const mainScores = subtestResults.filter((r) => !r.sub).map((r) => r.score);
  const totalScore = Math.round(mainScores.reduce((a, b) => a + b, 0) / mainScores.length);

  // capaian per topik untuk saran
  const topicMap = {};
  for (const r of perQuestion) {
    const key = r.q.subtest + " · " + (r.q.topic || "Umum");
    topicMap[key] = topicMap[key] || { key, points: 0, total: 0 };
    topicMap[key].points += r.u; topicMap[key].total += 1;
  }
  const topics = Object.values(topicMap)
    .map((t) => ({ ...t, ratio: t.points / t.total }))
    .sort((a, b) => a.ratio - b.ratio);

  lastResult = {
    attemptId: state.attemptId,
    name: state.name, mode: state.mode, subtestId: state.subtestId,
    startedAt: state.startedAt, finishedAt: state.finishedAt,
    totalScore, subtestResults, topics,
    correctCount: perQuestion.filter((r) => r.u === 1).length,
    points: perQuestion.reduce((t, r) => t + r.u, 0),
    blankCount: perQuestion.filter((r) => r.ans === undefined || r.ans === null || r.ans === "").length,
    durationSeconds: Math.max(0, Math.round(
      (new Date(state.finishedAt) - new Date(state.startedAt)) / 1000)),
    answers: state.answers, flags: state.flags,
    perQuestion: perQuestion.map((r) => ({
      id: r.q.id, subtest: r.q.subtest, block: r.q.block, topic: r.q.topic,
      type: r.q.type, answer: r.ans ?? null, key: r.q.answer, score: r.u, flagged: r.flagged,
    })),
  };
  renderResult(perQuestion);
  sendToStudio();
}

/* ---------- pengiriman hasil ke Studio UTBK (Supabase) ---------- */
function setStudioStatus(kind) {
  const el = $("studio-status");
  const retry = $("btn-studio-retry");
  if (!el) return;
  if (kind === "sent") {
    el.textContent = "Hasil terkirim ke Studio UTBK dan dapat dilihat guru/admin.";
    retry.classList.add("hidden");
  } else if (kind === "sending") {
    el.textContent = "Mengirim hasil ke Studio UTBK…";
    retry.classList.add("hidden");
  } else {
    el.textContent = "Hasil belum terkirim ke Studio (koneksi/tabel). Hasil tetap tersimpan " +
      "di peramban ini dan dapat diunduh sebagai JSON.";
    retry.classList.remove("hidden");
  }
}

async function sendToStudio() {
  if (!lastResult || !state) return;
  if (state.studioSent) { setStudioStatus("sent"); return; }
  const cfg = window.UTBK_STUDIO_CONFIG || {};
  const url = String(cfg.supabaseUrl || "").replace(/\/+$/, "");
  const key = String(cfg.supabaseAnonKey || "");
  if (!url || !key) { setStudioStatus("failed"); return; }
  setStudioStatus("sending");
  const r = lastResult;
  const payload = {
    attempt_id: r.attemptId,
    finished_at: r.finishedAt,
    participant_name: r.name,
    set_name: "UTBK-SNBT 2027 Set 1",
    mode: r.mode === "penuh" ? "full" : "practice",
    subtest_id: r.subtestId,
    total_score: r.totalScore,
    subtest_scores: r.subtestResults,
    correct_count: r.points,
    wrong_count: r.perQuestion.length - r.correctCount - r.blankCount,
    blank_count: r.blankCount,
    duration_seconds: r.durationSeconds,
    topic_stats: r.topics,
    answers: r.perQuestion,
    review: { flags: r.flags },
    suggestions: r.topics.filter((t) => t.ratio < 0.6).slice(0, 5)
      .map((t) => "Perkuat " + t.key + " (capaian " + Math.round(t.ratio * 100) + "%)"),
    user_agent: navigator.userAgent.slice(0, 300),
  };
  try {
    const res = await fetch(url + "/rest/v1/utbk_results", {
      method: "POST",
      headers: {
        "apikey": key,
        "Authorization": "Bearer " + key,
        "Content-Type": "application/json",
        "Prefer": "return=minimal",
      },
      body: JSON.stringify(payload),
    });
    if (res.status === 201 || res.status === 409) {
      state.studioSent = true;
      saveState();
      setStudioStatus("sent");
    } else {
      setStudioStatus("failed");
    }
  } catch {
    setStudioStatus("failed");
  }
}

function renderResult(perQuestion) {
  show("view-result");
  const r = lastResult;
  $("result-title").textContent = (r.mode === "penuh" ? "Simulasi Penuh" :
    "Latihan " + (SUBTESTS.find((s) => s.id === r.subtestId)?.name || "")) + " — " + r.name;
  const mins = Math.max(1, Math.round((new Date(r.finishedAt) - new Date(r.startedAt)) / 60000));
  $("result-meta").textContent = `Selesai ${new Date(r.finishedAt).toLocaleString("id-ID")} · ` +
    `durasi tercatat ±${mins} menit · ${perQuestion.length} soal`;
  $("score-total").textContent = r.totalScore;

  $("subtest-scores").innerHTML = r.subtestResults.map((s) => `
    <div class="score-card">
      <h3>${esc(s.name)}</h3>
      <div class="score">${s.score}</div>
      <div class="bar"><div style="width:${((s.score - 200) / 600) * 100}%"></div></div>
      <span class="muted">Benar penuh ${s.correct} dari ${s.total} soal
      (poin ${s.points.toFixed(2).replace(".", ",")})</span>
    </div>`).join("");

  const weak = r.topics.filter((t) => t.ratio < 0.6).slice(0, 5);
  const strong = r.topics.filter((t) => t.ratio >= 0.85).slice(-3).reverse();
  let advice = "";
  if (weak.length) advice += weak.map((t) =>
    `<li>Perkuat <strong>${esc(t.key)}</strong> — capaian ${Math.round(t.ratio * 100)}% ` +
    `(${t.points.toFixed(1).replace(".", ",")}/${t.total}). Baca pembahasan soal topik ini, ` +
    `lalu kerjakan latihan per subtes dengan timer.</li>`).join("");
  else advice += `<li>Semua topik berada di atas 60%. Naikkan target: kerjakan Simulasi Penuh ` +
    `berikutnya dengan batas waktu yang sama dan incar akurasi di soal berkesulitan tinggi.</li>`;
  if (strong.length) advice += `<li>Kekuatan saat ini: ${strong.map((t) => esc(t.key)).join("; ")}. ` +
    `Pertahankan dengan latihan berkala agar kecepatan tidak turun.</li>`;
  const flaggedCount = perQuestion.filter((x) => x.flagged).length;
  if (flaggedCount) advice += `<li>Ada ${flaggedCount} soal ditandai ragu-ragu. Tinjau pada filter ` +
    `<em>Ragu-ragu</em> di bawah — pola keraguan menunjukkan materi yang perlu dipastikan.</li>`;
  $("advice-list").innerHTML = advice;

  renderReview(perQuestion);
  document.querySelectorAll(".review-filters [data-filter]").forEach((btn) => {
    btn.onclick = () => {
      reviewFilter = btn.dataset.filter;
      document.querySelectorAll(".review-filters [data-filter]").forEach((b) => {
        b.classList.toggle("active", b === btn);
        b.classList.toggle("ghost", b !== btn);
      });
      renderReview(perQuestion);
    };
  });
}

function answerText(q, ans) {
  if (ans === undefined || ans === null || ans === "") return "(kosong)";
  if (q.type === "mc") return LETTERS[ans] + ". " + q.options[ans];
  if (q.type === "bs") return q.statements.map((_, i) =>
    ans[i] === true ? "Benar" : ans[i] === false ? "Salah" : "—").join(" / ");
  return String(ans);
}
function keyText(q) {
  if (q.type === "mc") return LETTERS[q.answer] + ". " + q.options[q.answer];
  if (q.type === "bs") return q.answer.map((v) => v ? "Benar" : "Salah").join(" / ");
  return String(q.answer);
}

function renderReview(perQuestion) {
  const list = perQuestion.filter((r) => {
    if (reviewFilter === "correct") return r.u === 1;
    if (reviewFilter === "wrong") return r.u < 1;
    if (reviewFilter === "flagged") return r.flagged;
    return true;
  });
  $("review-list").innerHTML = list.length ? list.map((r) => {
    const q = r.q;
    const verdict = r.u === 1 ? "Benar" : r.u > 0 ? `Sebagian benar (${Math.round(r.u * 100)}%)` : "Salah / kosong";
    const optionsHtml = q.type === "mc" ? `<ul>` + q.options.map((opt, i) =>
      `<li class="${i === q.answer ? "key" : i === r.ans ? "picked" : ""}">${LETTERS[i]}. ${esc(opt)}` +
      `${i === q.answer ? " ✓ kunci" : i === r.ans ? " ← jawabanmu" : ""}</li>`).join("") + `</ul>`
      : q.type === "bs" ? `<ul>` + q.statements.map((st, i) =>
        `<li>${esc(st)} — kunci: <strong>${q.answer[i] ? "Benar" : "Salah"}</strong>, jawabanmu: ` +
        `${Array.isArray(r.ans) && r.ans[i] !== null && r.ans[i] !== undefined ? (r.ans[i] ? "Benar" : "Salah") : "—"}</li>`).join("") + `</ul>`
      : "";
    return `<article class="review-item ${r.u === 1 ? "correct" : "wrong"}">
      <p class="q-meta">${esc(q.id)} · ${esc(q.topic || "")} · ${esc(TYPE_LABEL[q.type])}
        ${r.flagged ? " · ⚑ ragu-ragu" : ""}</p>
      ${q.passage ? `<div class="passage">${esc(q.passage)}</div>` : ""}
      <p class="stem">${esc(q.stem)}</p>
      ${optionsHtml}
      <p><span class="verdict">${verdict}</span> · Jawabanmu: ${esc(answerText(q, r.ans))}
        · Kunci: ${esc(keyText(q))}</p>
      <div class="explanation"><strong>Pembahasan.</strong> ${esc(q.explanation)}</div>
    </article>`;
  }).join("") : `<p class="muted">Tidak ada soal pada filter ini.</p>`;
}

/* ---------- peristiwa ---------- */
$("start-full").addEventListener("click", () => startExam("penuh", null));
$("btn-prev").addEventListener("click", () => { if (state.qPos > 0) { state.qPos -= 1; saveState(); renderQuestion(); } });
$("btn-next").addEventListener("click", () => {
  if (state.qPos < currentQuestions().length - 1) { state.qPos += 1; saveState(); renderQuestion(); }
});
$("btn-flag").addEventListener("click", () => {
  const q = currentQuestion();
  state.flags[q.id] = !state.flags[q.id];
  saveState(); renderQuestion();
});
$("btn-finish-block").addEventListener("click", () => {
  const qs = currentQuestions();
  const empty = qs.filter((q) => !isAnswered(q)).length;
  const last = state.blockPos === state.blockIds.length - 1;
  const msg = (empty ? `Masih ada ${empty} soal belum terjawab di blok ini. ` : "") +
    (last ? "Selesaikan simulasi dan lihat hasil?" :
      "Setelah lanjut, kamu tidak dapat kembali ke blok ini. Lanjutkan?");
  if (confirm(msg)) advanceBlock(false);
});
$("btn-quit").addEventListener("click", () => {
  stopTimer(); saveState(); renderHome();
});
$("btn-home").addEventListener("click", () => { clearState(); renderHome(); });
$("btn-print").addEventListener("click", () => window.print());
$("btn-studio-retry").addEventListener("click", () => sendToStudio());
$("btn-download").addEventListener("click", () => {
  const blob = new Blob([JSON.stringify(lastResult, null, 2)], { type: "application/json" });
  const a = document.createElement("a");
  a.href = URL.createObjectURL(blob);
  a.download = "hasil-utbk-snbt-2027-set1-" +
    (lastResult.name || "peserta").replace(/[^\w-]+/g, "-").toLowerCase() + ".json";
  a.click();
  URL.revokeObjectURL(a.href);
});
document.addEventListener("keydown", (e) => {
  if ($("view-exam").classList.contains("hidden") || !state) return;
  if (e.target.tagName === "INPUT" || e.target.tagName === "TEXTAREA") return;
  const q = currentQuestion();
  if (q.type === "mc" && /^[a-eA-E]$/.test(e.key)) {
    state.answers[q.id] = LETTERS.indexOf(e.key.toUpperCase());
    saveState(); renderQuestion();
  } else if (e.key === "ArrowRight") $("btn-next").click();
  else if (e.key === "ArrowLeft") $("btn-prev").click();
});

renderHome();
