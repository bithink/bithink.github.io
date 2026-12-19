// Edge Function "student-login" — verifikasi PIN siswa server-side (K3).
//
// Tujuan: browser TIDAK lagi membaca pin_hash / daftar siswa / kehadiran /
// progres semua siswa lewat anon key. Semua jalur siswa Pelatihan TKA dan
// Pelatihan TOEFL lewat function ini; admin (Supabase Auth) tidak berubah.
//
// Deploy (detail + urutan transisi lengkap ada di README.md folder ini):
//   supabase secrets set STUDENT_TOKEN_SECRET="<acak >=32 karakter>"
//   supabase functions deploy student-login --no-verify-jwt
// --no-verify-jwt wajib: siswa bukan pengguna Supabase Auth, token siswa
// diterbitkan dan diverifikasi function ini sendiri (HMAC-SHA256).
// Klien tetap mengirim header apikey (anon key) seperti kontrak API.
//
// Env yang dipakai:
//   SUPABASE_URL               (otomatis di Edge Functions ter-hosting)
//   SUPABASE_SERVICE_ROLE_KEY  (otomatis; JANGAN pernah ke browser/repo)
//   STUDENT_TOKEN_SECRET       (wajib diset manual; kosong/pendek = gagal
//                               tertutup, semua permintaan ditolak 503)
//
// Urutan transisi: (1) set secret, (2) deploy function, (3) uji manual,
// (4) terbitkan klien baru, (5) BARU cabut grant/policy anon tabel siswa
// (SQL terpisah). Mencabut grant sebelum function+klien live akan mematikan
// login siswa lama; menerbitkan klien sebelum function live membuat login
// menampilkan pesan "layanan login siswa belum aktif".
//
// Keterbatasan yang disadari:
// - Rate limit in-memory per instance (lihat catatan di bawah): reset saat
//   cold start dan tidak dibagi antar-instance. Ganti dengan tabel
//   login_attempts / RPC atomik bila skala naik.
// - pin_hash lama masih SHA-256 tanpa salt: function ini menutup jalur
//   unduh hash oleh anon, tetapi bila basis data bocor PIN 6 digit tetap
//   mudah ditebak offline. Migrasi Argon2id + pepper = tahap berikut,
//   bersamaan reset PIN.
// - Token berlaku 120 menit. Token membawa klaim ver = token_version
//   siswa saat login; reset PIN menaikkan token_version lewat trigger
//   basis data (keamanan/batas-kiriman.sql) sehingga token lama langsung
//   ditolak pada aksi berikutnya. Menonaktifkan siswa (aktif=false) juga
//   langsung menolak aksi berikutnya, dan mengganti
//   STUDENT_TOKEN_SECRET membatalkan semua token yang beredar.
// - Aksi consent-info/consent-submit melayani laman persetujuan orang
//   tua (/persetujuan/?t=<token>): token acak 32+ byte hanya disimpan
//   sebagai SHA-256 di tabel consent_links (keamanan/
//   persetujuan-link.sql), sekali pakai — baris link dihapus atomik
//   saat keputusan setuju/tidak terkirim, jadi link yang sama tidak
//   bisa dipakai lagi. Token salah/kedaluwarsa/sudah dipakai dijawab
//   pesan generik yang sama.
// - session_id divalidasi ketat per platform/track/program (daftar sesi
//   sah ditanam di bawah, diturunkan dari data.js kedua platform);
//   session_id karangan ditolak dan baris lama yang tidak sah tidak
//   dihitung di mine/board, jadi progres tidak bisa digelembungkan
//   melewati 100% atau meraih badge tanpa belajar.

type Platform = "tka" | "toefl";

interface PlatformConfig {
  studentsTable: string;
  attendanceTable: string;
  progressTable: string;
  feedbackTable: string;
  groupColumn: "track" | "program";
  jenisProgress: ReadonlySet<string>;
  // Kolom persis seperti query klien sebelum migrasi ini.
  mineAttendanceSelect: string;
  mineProgressSelect: string;
}

const PLATFORMS: Record<Platform, PlatformConfig> = {
  tka: {
    studentsTable: "training_students",
    attendanceTable: "training_attendance",
    progressTable: "training_progress",
    feedbackTable: "training_feedback",
    groupColumn: "track",
    jenisProgress: new Set(["materi", "uji"]),
    mineAttendanceSelect: "session_id,tanggal,hadir,checked_at",
    mineProgressSelect: "session_id,jenis,skor,benar,total,detail,selesai_at",
  },
  toefl: {
    studentsTable: "toefl_training_students",
    attendanceTable: "toefl_training_attendance",
    progressTable: "toefl_training_progress",
    feedbackTable: "toefl_training_feedback",
    groupColumn: "program",
    jenisProgress: new Set(["diagnostic", "latihan", "mini-test"]),
    mineAttendanceSelect: "session_id,tanggal,checked_at",
    mineProgressSelect: "session_id,jenis,skor,benar,total,detail,selesai_at",
  },
};

const KATEGORI_FEEDBACK = new Set([
  "soal-tidak-ada-jawaban",
  "soal-salah",
  "suara-tidak-jelas",
  "paragraf-tidak-ada",
  "request-soal",
  "request-tingkat-kesulitan",
  "request-materi",
  "request-jadwal",
  "tanya-perkembangan",
  "lainnya",
]);
const PENGIRIM_FEEDBACK = new Set(["siswa", "orang-tua"]);

// ---------------------------------------------------------------------------
// Daftar sesi/aktivitas sah, diturunkan dari data lokal 19 Des 2026:
// - TKA (pelatihan-tka/data.js): 8 track x 15 pekan x (materi+uji) = 240
//   sesi, id "<track>-w<01..15>-<materi|uji>", 30 sesi per track.
// - TOEFL (toefl-pelatihan/data.js): 28 cluster; program itp dan ibt
//   masing-masing 20 cluster, aktivitas = diagnostic-<program>,
//   latihan-<cluster milik program>, mini-test-<program> = 22 aktivitas.
// Bila data.js menambah track/pekan/cluster, daftar ini WAJIB diperbarui
// dan function di-deploy ulang, kalau tidak sesi baru ditolak server.
// ---------------------------------------------------------------------------
const TRACK_TKA = new Set([
  "sd4", "sd5", "sd6", "smp7", "smp8", "smp9", "sma-ipa", "sma-ips",
]);
const PEKAN_TKA_MAKS = 15;
const SESI_PER_TRACK_TKA = PEKAN_TKA_MAKS * 2; // 30

const CLUSTER_TOEFL: Record<string, ReadonlySet<string>> = {
  itp: new Set([
    "L-STRATEGI", "L-SIAPA-APA-DIMANA", "L-NEGATIF", "L-FUNGSI",
    "L-ANDAIAN", "L-IDIOM", "L-PERCAKAPAN-PANJANG", "L-CERAMAH",
    "S-KLAUSA-TUNGGAL", "S-KLAUSA-GANDA", "S-BENTUK-KATA", "S-VERBA",
    "S-STRUKTUR-KHUSUS", "S-KATA-FUNGSI",
    "R-KOSAKATA", "R-REFERENSI", "R-DETAIL", "R-INFERENSI",
    "R-GAGASAN-UTAMA", "R-ORGANISASI",
  ]),
  ibt: new Set([
    "L-STRATEGI", "L-SIAPA-APA-DIMANA", "L-NEGATIF", "L-FUNGSI",
    "L-ANDAIAN", "L-IDIOM", "L-PERCAKAPAN-PANJANG", "L-CERAMAH",
    "L-RESPONS",
    "R-KOSAKATA", "R-REFERENSI", "R-DETAIL", "R-INFERENSI",
    "R-GAGASAN-UTAMA", "R-ORGANISASI", "R-KATA", "R-HARIAN",
    "W-SUSUN", "W-EMAIL", "W-DISKUSI",
  ]),
};
const AKTIVITAS_PER_PROGRAM_TOEFL = 22; // diagnostic + 20 latihan + mini-test

/** Jenis yang sah untuk session_id siswa ini, atau null bila karangan. */
function jenisSesiSah(
  platform: Platform,
  grup: string,
  sessionId: string,
): string | null {
  if (platform === "tka") {
    if (!TRACK_TKA.has(grup)) return null;
    const m = sessionId.match(
      /^([a-z0-9-]+)-w(\d{2})-(materi|uji)$/,
    );
    if (!m || m[1] !== grup) return null;
    const pekan = Number(m[2]);
    if (pekan < 1 || pekan > PEKAN_TKA_MAKS) return null;
    return m[3];
  }
  const cluster = CLUSTER_TOEFL[grup];
  if (!cluster) return null;
  if (sessionId === `diagnostic-${grup}`) return "diagnostic";
  if (sessionId === `mini-test-${grup}`) return "mini-test";
  if (sessionId.startsWith("latihan-")) {
    const id = sessionId.slice("latihan-".length);
    if (cluster.has(id)) return "latihan";
  }
  return null;
}

function sesiSah(
  platform: Platform,
  grup: string,
  sessionId: unknown,
): sessionId is string {
  return typeof sessionId === "string" &&
    jenisSesiSah(platform, grup, sessionId) !== null;
}

/** session_id feedback: TKA = id sesi track sendiri; TOEFL = id cluster
 *  program sendiri (persis opsi <select> kedua klien). */
function sesiFeedbackSah(
  platform: Platform,
  grup: string,
  sessionId: string,
): boolean {
  if (platform === "tka") return sesiSah(platform, grup, sessionId);
  return CLUSTER_TOEFL[grup]?.has(sessionId) ?? false;
}

function totalSesiGrup(platform: Platform, grup: string): number {
  if (platform === "tka") return TRACK_TKA.has(grup) ? SESI_PER_TRACK_TKA : 0;
  return CLUSTER_TOEFL[grup] ? AKTIVITAS_PER_PROGRAM_TOEFL : 0;
}

const TOKEN_TTL_DETIK = 120 * 60; // 120 menit (dulu 12 jam)
const MAX_BODY_BYTES = 32_768;
const MAX_DETAIL_BYTES = 8_192;
const RATE_MAX_GAGAL = 5;
const RATE_JENDELA_MS = 15 * 60 * 1000;
const RATE_KUNCI_MS = 15 * 60 * 1000;
// Batas per IP (in-memory, keterbatasan sama seperti per ID): gagal login
// dari satu IP dan total percobaan login dari satu IP. Angka longgar
// karena satu sekolah/kelas bisa berbagi satu IP publik (NAT): 40 siswa
// login bersamaan tetap lolos, penebak PIN dari satu IP yang menyebar
// ke banyak ID tetap kena rem.
const RATE_IP_MAX_GAGAL = 20;
const RATE_IP_MAX_PERCOBAAN = 120;

const PESAN_BELUM_AKTIF = "Layanan login siswa belum aktif, hubungi admin.";
const PESAN_LOGIN_GAGAL = "ID atau PIN tidak cocok.";
const PESAN_RATE_LIMIT =
  "Terlalu banyak percobaan masuk. Tunggu beberapa menit lalu coba lagi.";
const PESAN_SESI_TIDAK_BERLAKU = "Sesi siswa tidak berlaku. Masuk lagi ya.";
const PESAN_INPUT_TIDAK_VALID = "Permintaan tidak valid.";
const PESAN_SERVER = "Layanan sedang bermasalah. Coba lagi nanti.";
const PESAN_LINK_TIDAK_BERLAKU =
  "Link persetujuan ini tidak berlaku lagi. Minta link baru ke admin/guru ya.";
// Rem percobaan link persetujuan per IP (in-memory, keterbatasan sama
// seperti rate limit login): token 32 byte tidak bisa ditebak, rem ini
// hanya menahan banjir permintaan.
const RATE_CONSENT_MAX_PERCOBAAN = 30;

// Hash dummy untuk menyamakan waktu verifikasi saat ID tidak ditemukan
// (SHA-256 dari string kosong; bukan PIN siswa mana pun yang diharapkan).
const DUMMY_PIN_HASH =
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855";

class HttpError extends Error {
  status: number;
  constructor(status: number, message: string) {
    super(message);
    this.status = status;
  }
}

// ---------------------------------------------------------------------------
// CORS: hanya origin platform + localhost untuk uji lokal. Origin lain tidak
// mendapat header Access-Control-Allow-Origin sehingga browser memblokirnya.
// Alamat baru Cloudflare Pages + alamat lama GitHub Pages selama transisi.
// ---------------------------------------------------------------------------
function originDiizinkan(origin: string | null): string | null {
  if (!origin) return null;
  if (origin === "https://pintaralakita.pages.dev") return origin;
  if (origin === "https://bithink.github.io") return origin;
  if (/^http:\/\/(localhost|127\.0\.0\.1)(:\d+)?$/.test(origin)) return origin;
  return null;
}

function corsHeaders(req: Request): Record<string, string> {
  const origin = originDiizinkan(req.headers.get("origin"));
  const headers: Record<string, string> = {
    "Access-Control-Allow-Methods": "POST, OPTIONS",
    "Access-Control-Allow-Headers":
      "apikey, authorization, content-type, x-client-info",
    "Access-Control-Max-Age": "86400",
    Vary: "Origin",
  };
  if (origin) headers["Access-Control-Allow-Origin"] = origin;
  return headers;
}

function jsonResponse(
  req: Request,
  status: number,
  body: unknown,
  extraHeaders: Record<string, string> = {},
): Response {
  return new Response(JSON.stringify(body), {
    status,
    headers: {
      ...corsHeaders(req),
      "Content-Type": "application/json; charset=utf-8",
      "Cache-Control": "no-store",
      ...extraHeaders,
    },
  });
}

// ---------------------------------------------------------------------------
// Env: gagal tertutup bila secret belum diset / terlalu pendek.
// ---------------------------------------------------------------------------
interface Env {
  supabaseUrl: string;
  serviceRoleKey: string;
  tokenSecret: string;
  // Masa transisi token lama (tanpa klaim ver, TTL 12 jam): epoch detik.
  // Token tanpa ver HANYA diterima sebelum waktu ini dan hanya bila
  // token_version siswa masih 0. Kosong/tidak diset = token tanpa ver
  // selalu ditolak (semua siswa login ulang sekali sesudah deploy).
  legacyTokenSampai: number;
}

function bacaEnv(): Env {
  const supabaseUrl = (Deno.env.get("SUPABASE_URL") ?? "").replace(/\/+$/, "");
  const serviceRoleKey = Deno.env.get("SUPABASE_SERVICE_ROLE_KEY") ?? "";
  const tokenSecret = Deno.env.get("STUDENT_TOKEN_SECRET") ?? "";
  if (!supabaseUrl || !serviceRoleKey || tokenSecret.length < 32) {
    throw new HttpError(503, PESAN_BELUM_AKTIF);
  }
  const legacy = Number(Deno.env.get("STUDENT_TOKEN_LEGACY_UNTIL") ?? "0");
  return {
    supabaseUrl,
    serviceRoleKey,
    tokenSecret,
    legacyTokenSampai: Number.isFinite(legacy) && legacy > 0 ? legacy : 0,
  };
}

// ---------------------------------------------------------------------------
// PostgREST dengan service role (melewati RLS; hanya di dalam function ini).
// Tanpa dependensi eksternal agar deploy mudah.
// ---------------------------------------------------------------------------
async function rest(
  env: Env,
  path: string,
  init: { method?: string; body?: unknown; prefer?: string } = {},
): Promise<unknown> {
  let res: Response;
  try {
    res = await fetch(`${env.supabaseUrl}/rest/v1/${path}`, {
      method: init.method ?? "GET",
      headers: {
        apikey: env.serviceRoleKey,
        Authorization: `Bearer ${env.serviceRoleKey}`,
        "Content-Type": "application/json",
        ...(init.prefer ? { Prefer: init.prefer } : {}),
      },
      body: init.body === undefined ? undefined : JSON.stringify(init.body),
    });
  } catch {
    // Jangan bocorkan detail jaringan/internal ke klien.
    console.error("student-login: gagal menghubungi PostgREST");
    throw new HttpError(500, PESAN_SERVER);
  }
  const teks = await res.text();
  if (!res.ok) {
    // Status saja yang dicatat; body PostgREST bisa memuat detail skema.
    console.error(`student-login: PostgREST menolak (status ${res.status})`);
    throw new HttpError(500, PESAN_SERVER);
  }
  if (!teks) return null;
  try {
    return JSON.parse(teks);
  } catch {
    console.error("student-login: respons PostgREST bukan JSON");
    throw new HttpError(500, PESAN_SERVER);
  }
}

/** Seperti rest(), tetapi kegagalan mengembalikan null (bukan melempar).
 *  Dipakai membaca token_version yang kolomnya mungkin belum dibuat
 *  (batas-kiriman.sql belum dijalankan): login tidak boleh mati karenanya. */
async function restOpsional(
  env: Env,
  path: string,
  init: { method?: string; body?: unknown; prefer?: string } = {},
): Promise<unknown> {
  try {
    return await rest(env, path, init);
  } catch {
    return null;
  }
}

function rowsArray(value: unknown): Record<string, unknown>[] {
  return Array.isArray(value)
    ? value.filter(
      (r): r is Record<string, unknown> =>
        typeof r === "object" && r !== null && !Array.isArray(r),
    )
    : [];
}

// ---------------------------------------------------------------------------
// Kripto: SHA-256 PIN (format hash lama), HMAC token, banding constant-time.
// ---------------------------------------------------------------------------
const encoder = new TextEncoder();

function hexDariBuffer(buf: ArrayBuffer): string {
  return [...new Uint8Array(buf)]
    .map((b) => b.toString(16).padStart(2, "0"))
    .join("");
}

async function sha256Hex(teks: string): Promise<string> {
  return hexDariBuffer(
    await crypto.subtle.digest("SHA-256", encoder.encode(teks)),
  );
}

function samaConstantTime(a: string, b: string): boolean {
  const panjang = Math.max(a.length, b.length);
  let beda = a.length ^ b.length;
  for (let i = 0; i < panjang; i++) {
    beda |= (a.charCodeAt(i) || 0) ^ (b.charCodeAt(i) || 0);
  }
  return beda === 0;
}

function base64UrlEncode(bytes: Uint8Array): string {
  let bin = "";
  for (const b of bytes) bin += String.fromCharCode(b);
  return btoa(bin).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
}

function base64UrlDecode(teks: string): Uint8Array | null {
  if (!/^[A-Za-z0-9_-]+$/.test(teks)) return null;
  const b64 = teks.replace(/-/g, "+").replace(/_/g, "/") +
    "=".repeat((4 - (teks.length % 4)) % 4);
  try {
    const bin = atob(b64);
    return Uint8Array.from(bin, (c) => c.charCodeAt(0));
  } catch {
    return null;
  }
}

async function kunciHmac(secret: string): Promise<CryptoKey> {
  return await crypto.subtle.importKey(
    "raw",
    encoder.encode(secret),
    { name: "HMAC", hash: "SHA-256" },
    false,
    ["sign", "verify"],
  );
}

interface TokenPayload {
  sub: string;
  platform: Platform;
  iat: number;
  exp: number;
  // token_version siswa saat login; null = token lama pra-ver (transisi).
  ver: number | null;
}

async function buatToken(
  secret: string,
  studentId: string,
  platform: Platform,
  ver: number,
): Promise<{ token: string; expiresAt: string }> {
  const iat = Math.floor(Date.now() / 1000);
  const exp = iat + TOKEN_TTL_DETIK;
  const header = base64UrlEncode(
    encoder.encode(JSON.stringify({ alg: "HS256", typ: "STU" })),
  );
  const payload = base64UrlEncode(
    encoder.encode(
      JSON.stringify(
        { sub: studentId, platform, iat, exp, ver } satisfies TokenPayload,
      ),
    ),
  );
  const data = `${header}.${payload}`;
  const sig = await crypto.subtle.sign(
    "HMAC",
    await kunciHmac(secret),
    encoder.encode(data),
  );
  return {
    token: `${data}.${base64UrlEncode(new Uint8Array(sig))}`,
    expiresAt: new Date(exp * 1000).toISOString(),
  };
}

async function verifikasiToken(
  env: Env,
  token: unknown,
): Promise<TokenPayload> {
  const secret = env.tokenSecret;
  const gagal = () => new HttpError(401, PESAN_SESI_TIDAK_BERLAKU);
  if (typeof token !== "string" || token.length === 0 || token.length > 2048) {
    throw gagal();
  }
  const bagian = token.split(".");
  if (bagian.length !== 3) throw gagal();
  const [headerB64, payloadB64, sigB64] = bagian;
  const headerBytes = base64UrlDecode(headerB64);
  const payloadBytes = base64UrlDecode(payloadB64);
  const sigBytes = base64UrlDecode(sigB64);
  if (!headerBytes || !payloadBytes || !sigBytes) throw gagal();

  const valid = await crypto.subtle.verify(
    "HMAC",
    await kunciHmac(secret),
    new Uint8Array(sigBytes),
    encoder.encode(`${headerB64}.${payloadB64}`),
  );
  if (!valid) throw gagal();

  let header: unknown;
  let payload: unknown;
  try {
    header = JSON.parse(new TextDecoder().decode(headerBytes));
    payload = JSON.parse(new TextDecoder().decode(payloadBytes));
  } catch {
    throw gagal();
  }
  if (
    !isRecord(header) || header.alg !== "HS256" || header.typ !== "STU" ||
    !isRecord(payload)
  ) {
    throw gagal();
  }
  const { sub, platform, iat, exp, ver } = payload as Record<string, unknown>;
  const sekarang = Math.floor(Date.now() / 1000);
  const verSah = ver === undefined
    ? null // token lama pra-ver; diterima/tidaknya diputuskan wajibSesi
    : (typeof ver === "number" && Number.isInteger(ver) && ver >= 0
      ? ver
      : undefined);
  // Token lama ber-TTL 12 jam; rentang itu hanya ditoleransi selama masa
  // transisi yang diset eksplisit lewat STUDENT_TOKEN_LEGACY_UNTIL.
  const rentangMaks = verSah === null && sekarang < env.legacyTokenSampai
    ? 12 * 60 * 60 + 300
    : TOKEN_TTL_DETIK + 300;
  if (
    typeof sub !== "string" || !polaStudentId(sub) ||
    (platform !== "tka" && platform !== "toefl") ||
    typeof iat !== "number" || typeof exp !== "number" ||
    !Number.isFinite(iat) || !Number.isFinite(exp) ||
    exp <= sekarang || iat > sekarang + 300 ||
    exp - iat > rentangMaks || verSah === undefined
  ) {
    throw gagal();
  }
  return { sub, platform, iat, exp, ver: verSah };
}

// ---------------------------------------------------------------------------
// Rate limit login in-memory per platform+student_id.
// KETERBATASAN: state per instance Edge Function — hilang saat cold start,
// tidak dibagi antar-instance paralel, jadi penyerang yang menyebar request
// bisa mendapat jatah lebih dari 5/15 menit. Ini rem, bukan dinding.
// Pengganti yang dirancang: tabel public.login_attempts (platform,
// student_id, gagal_pada / terkunci_sampai) + fungsi SQL atomik; cukup
// ganti tiga fungsi di bawah (cekKunci/catatGagal/resetGagal) menjadi
// panggilan PostgREST/RPC, kontrak API dan klien tidak berubah.
// ---------------------------------------------------------------------------
interface CatatanGagal {
  gagalPada: number[];
  terkunciSampai: number;
}
const catatanLogin = new Map<string, CatatanGagal>();

function kunciRate(platform: Platform, studentId: string): string {
  return `${platform}:${studentId}`;
}

function bersihkanCatatanLogin(sekarang: number): void {
  if (catatanLogin.size <= 10_000) return;
  for (const [k, v] of catatanLogin) {
    const masihRelevan = v.terkunciSampai > sekarang ||
      v.gagalPada.some((t) => sekarang - t < RATE_JENDELA_MS);
    if (!masihRelevan) catatanLogin.delete(k);
  }
}

/** Mengembalikan sisa kunci dalam detik, atau 0 bila boleh mencoba. */
function cekKunciLogin(platform: Platform, studentId: string): number {
  const catatan = catatanLogin.get(kunciRate(platform, studentId));
  if (!catatan) return 0;
  const sisa = catatan.terkunciSampai - Date.now();
  return sisa > 0 ? Math.ceil(sisa / 1000) : 0;
}

function catatGagalLogin(platform: Platform, studentId: string): void {
  const sekarang = Date.now();
  bersihkanCatatanLogin(sekarang);
  const k = kunciRate(platform, studentId);
  const catatan = catatanLogin.get(k) ?? { gagalPada: [], terkunciSampai: 0 };
  catatan.gagalPada = catatan.gagalPada.filter(
    (t) => sekarang - t < RATE_JENDELA_MS,
  );
  catatan.gagalPada.push(sekarang);
  if (catatan.gagalPada.length >= RATE_MAX_GAGAL) {
    catatan.terkunciSampai = sekarang + RATE_KUNCI_MS;
    catatan.gagalPada = [];
  }
  catatanLogin.set(k, catatan);
}

function resetGagalLogin(platform: Platform, studentId: string): void {
  catatanLogin.delete(kunciRate(platform, studentId));
}

// ---------------------------------------------------------------------------
// Rate limit per IP (in-memory, keterbatasan sama: per instance, hilang
// saat cold start). IP diambil dari x-forwarded-for (diisi platform
// Edge) entri pertama; tanpa header itu batas IP dilewati dan batas
// per ID tetap berlaku. Login berhasil TIDAK mereset catatan IP, agar
// penebak yang sesekali berhasil tidak mendapat jatah baru.
// ---------------------------------------------------------------------------
interface CatatanIp {
  gagalPada: number[];
  percobaanPada: number[];
  terkunciSampai: number;
}
const catatanIp = new Map<string, CatatanIp>();

function ipKlien(req: Request): string | null {
  const mentah = req.headers.get("x-forwarded-for") ??
    req.headers.get("x-real-ip") ?? "";
  const ip = mentah.split(",")[0].trim();
  // IPv4 atau IPv6 sederhana; selain itu anggap tidak diketahui.
  return /^[0-9a-fA-F:.]{3,45}$/.test(ip) ? ip : null;
}

function bersihkanCatatanIp(sekarang: number): void {
  if (catatanIp.size <= 10_000) return;
  for (const [k, v] of catatanIp) {
    const masihRelevan = v.terkunciSampai > sekarang ||
      v.percobaanPada.some((t) => sekarang - t < RATE_JENDELA_MS);
    if (!masihRelevan) catatanIp.delete(k);
  }
}

/** Catat satu percobaan login dari IP ini; kembalikan sisa kunci detik. */
function catatPercobaanIp(ip: string | null): number {
  if (!ip) return 0;
  const sekarang = Date.now();
  bersihkanCatatanIp(sekarang);
  const catatan = catatanIp.get(ip) ??
    { gagalPada: [], percobaanPada: [], terkunciSampai: 0 };
  catatan.percobaanPada = catatan.percobaanPada.filter(
    (t) => sekarang - t < RATE_JENDELA_MS,
  );
  catatan.percobaanPada.push(sekarang);
  if (catatan.percobaanPada.length > RATE_IP_MAX_PERCOBAAN) {
    catatan.terkunciSampai = Math.max(
      catatan.terkunciSampai,
      sekarang + RATE_KUNCI_MS,
    );
  }
  catatanIp.set(ip, catatan);
  const sisa = catatan.terkunciSampai - sekarang;
  return sisa > 0 ? Math.ceil(sisa / 1000) : 0;
}

function catatGagalIp(ip: string | null): void {
  if (!ip) return;
  const sekarang = Date.now();
  const catatan = catatanIp.get(ip) ??
    { gagalPada: [], percobaanPada: [], terkunciSampai: 0 };
  catatan.gagalPada = catatan.gagalPada.filter(
    (t) => sekarang - t < RATE_JENDELA_MS,
  );
  catatan.gagalPada.push(sekarang);
  if (catatan.gagalPada.length >= RATE_IP_MAX_GAGAL) {
    catatan.terkunciSampai = Math.max(
      catatan.terkunciSampai,
      sekarang + RATE_KUNCI_MS,
    );
    catatan.gagalPada = [];
  }
  catatanIp.set(ip, catatan);
}

// ---------------------------------------------------------------------------
// Validasi input ketat. Semua penolakan memakai pesan generik yang sama.
// ---------------------------------------------------------------------------
function isRecord(v: unknown): v is Record<string, unknown> {
  return typeof v === "object" && v !== null && !Array.isArray(v);
}

function polaStudentId(v: string): boolean {
  return /^[A-Z0-9][A-Z0-9-]{2,31}$/.test(v);
}

function polaSessionId(v: string): boolean {
  // Mencakup id sesi TKA (sd4-w01-materi), aktivitas TOEFL
  // (diagnostic-itp, latihan-L-STRATEGI, mini-test-ibt), dan id cluster
  // feedback TOEFL (L-STRATEGI).
  return /^[A-Za-z0-9][A-Za-z0-9._-]{0,119}$/.test(v);
}

function inputTidakValid(): HttpError {
  return new HttpError(400, PESAN_INPUT_TIDAK_VALID);
}

function ambilPlatform(body: Record<string, unknown>): Platform {
  if (body.platform === "tka" || body.platform === "toefl") {
    return body.platform;
  }
  throw inputTidakValid();
}

function ambilString(
  body: Record<string, unknown>,
  field: string,
  maks: number,
): string {
  const v = body[field];
  if (typeof v !== "string" || v.length === 0 || v.length > maks) {
    throw inputTidakValid();
  }
  return v;
}

function ambilStringOpsional(
  body: Record<string, unknown>,
  field: string,
  maks: number,
): string | null {
  const v = body[field];
  if (v === undefined || v === null || v === "") return null;
  if (typeof v !== "string" || v.length > maks) throw inputTidakValid();
  const trim = v.trim();
  return trim === "" ? null : trim;
}

function ambilSessionId(body: Record<string, unknown>): string {
  const v = ambilString(body, "session_id", 120);
  if (!polaSessionId(v)) throw inputTidakValid();
  return v;
}

function ambilInt(
  body: Record<string, unknown>,
  field: string,
  min: number,
  maks: number,
): number {
  const v = body[field];
  if (
    typeof v !== "number" || !Number.isInteger(v) || v < min || v > maks
  ) {
    throw inputTidakValid();
  }
  return v;
}

/**
 * detail progres dari kedua klien selalu berbentuk
 * { "<topik/cluster>": [benar, total], ... } — validasi persis bentuk itu
 * agar jsonb tidak bisa diisi sampah besar.
 */
function ambilDetail(body: Record<string, unknown>): Record<string, [number, number]> {
  const v = body.detail;
  if (v === undefined || v === null) return {};
  if (!isRecord(v)) throw inputTidakValid();
  if (JSON.stringify(v).length > MAX_DETAIL_BYTES) throw inputTidakValid();
  const hasil: Record<string, [number, number]> = {};
  const entri = Object.entries(v);
  if (entri.length > 100) throw inputTidakValid();
  for (const [kunci, nilai] of entri) {
    if (kunci.length === 0 || kunci.length > 120) throw inputTidakValid();
    if (
      !Array.isArray(nilai) || nilai.length !== 2 ||
      !Number.isInteger(nilai[0]) || !Number.isInteger(nilai[1]) ||
      nilai[0] < 0 || nilai[1] < 0 || nilai[0] > 1000 || nilai[1] > 1000 ||
      nilai[0] > nilai[1]
    ) {
      throw inputTidakValid();
    }
    hasil[kunci] = [nilai[0], nilai[1]];
  }
  return hasil;
}

function tanggalValid(v: string): boolean {
  if (!/^\d{4}-\d{2}-\d{2}$/.test(v)) return false;
  const d = new Date(`${v}T00:00:00Z`);
  if (isNaN(d.getTime()) || d.toISOString().slice(0, 10) !== v) return false;
  // Kehadiran hanya untuk hari berjalan (klien mengirim tanggal UTC hari
  // ini); beri kelonggaran zona waktu ±2 hari, tolak backdating jauh.
  const selisihHari = Math.abs(Date.now() - d.getTime()) / 86_400_000;
  return selisihHari <= 2;
}

// ---------------------------------------------------------------------------
// Aksi-aksi API.
// ---------------------------------------------------------------------------
async function aksiLogin(
  req: Request,
  env: Env,
  body: Record<string, unknown>,
): Promise<Response> {
  const platform = ambilPlatform(body);
  const cfg = PLATFORMS[platform];
  const studentIdMentah = ambilString(body, "student_id", 64);
  const studentId = studentIdMentah.trim().toUpperCase();
  const pin = ambilString(body, "pin", 64);
  if (!polaStudentId(studentId) || !/^\d{4,12}$/.test(pin)) {
    // Format salah diperlakukan sama seperti PIN salah (generik, dan tetap
    // dihitung rate limit bila ID-nya berbentuk wajar).
    if (polaStudentId(studentId)) catatGagalLogin(platform, studentId);
    catatGagalIp(ipKlien(req));
    throw new HttpError(401, PESAN_LOGIN_GAGAL);
  }

  const ip = ipKlien(req);
  const sisaKunci = Math.max(
    cekKunciLogin(platform, studentId),
    catatPercobaanIp(ip),
  );
  if (sisaKunci > 0) {
    return jsonResponse(req, 429, { error: PESAN_RATE_LIMIT }, {
      "Retry-After": String(sisaKunci),
    });
  }

  const select = `student_id,nama,${cfg.groupColumn},pin_hash,aktif,kelas,asal_sekolah`;
  const rows = rowsArray(
    await rest(
      env,
      `${cfg.studentsTable}?student_id=eq.${encodeURIComponent(studentId)}` +
        `&select=${select}&limit=1`,
    ),
  );
  const row = rows[0];
  const hashTersimpan = row && typeof row.pin_hash === "string"
    ? row.pin_hash.toLowerCase()
    : DUMMY_PIN_HASH;
  const cocok = samaConstantTime(await sha256Hex(pin), hashTersimpan);

  if (!row || row.aktif !== true || !cocok) {
    catatGagalLogin(platform, studentId);
    catatGagalIp(ip);
    throw new HttpError(401, PESAN_LOGIN_GAGAL);
  }

  resetGagalLogin(platform, studentId);
  const ver = await ambilTokenVersion(env, cfg, studentId) ?? 0;
  const { token, expiresAt } = await buatToken(
    env.tokenSecret,
    studentId,
    platform,
    ver,
  );
  const student: Record<string, unknown> = {
    student_id: row.student_id,
    nama: row.nama,
    [cfg.groupColumn]: row[cfg.groupColumn],
    kelas: row.kelas ?? null,
    asal_sekolah: row.asal_sekolah ?? null,
    aktif: true,
  };
  return jsonResponse(req, 200, { token, expires_at: expiresAt, student });
}

interface SesiSiswa {
  payload: TokenPayload;
  cfg: PlatformConfig;
  // track (TKA) / program (TOEFL) siswa menurut basis data saat ini.
  grup: string;
}

/** token_version siswa, atau null bila kolomnya belum ada / tak terbaca
 *  (batas-kiriman.sql belum dijalankan). Null = pemeriksaan ver dilewati,
 *  perilaku lama; begitu kolom ada, pemeriksaan langsung berlaku. */
async function ambilTokenVersion(
  env: Env,
  cfg: PlatformConfig,
  studentId: string,
): Promise<number | null> {
  const rows = rowsArray(
    await restOpsional(
      env,
      `${cfg.studentsTable}?student_id=eq.${encodeURIComponent(studentId)}` +
        `&select=token_version&limit=1`,
    ),
  );
  const v = rows[0]?.token_version;
  return typeof v === "number" && Number.isInteger(v) && v >= 0 ? v : null;
}

/**
 * Verifikasi token + pastikan siswa masih ada dan aktif (menonaktifkan
 * siswa langsung memutus sesi). platform di body, bila dikirim klien,
 * wajib cocok dengan platform token.
 */
async function wajibSesi(
  env: Env,
  body: Record<string, unknown>,
): Promise<SesiSiswa> {
  const payload = await verifikasiToken(env, body.token);
  if (body.platform !== undefined && body.platform !== payload.platform) {
    throw new HttpError(401, PESAN_SESI_TIDAK_BERLAKU);
  }
  const cfg = PLATFORMS[payload.platform];
  const rows = rowsArray(
    await rest(
      env,
      `${cfg.studentsTable}?student_id=eq.${encodeURIComponent(payload.sub)}` +
        `&select=student_id,aktif,${cfg.groupColumn}&limit=1`,
    ),
  );
  if (!rows[0] || rows[0].aktif !== true) {
    throw new HttpError(401, PESAN_SESI_TIDAK_BERLAKU);
  }
  // Reset PIN menaikkan token_version (trigger di batas-kiriman.sql):
  // token yang ver-nya tidak sama lagi langsung batal di sini.
  const versiKini = await ambilTokenVersion(env, cfg, payload.sub);
  if (versiKini !== null) {
    const sekarang = Math.floor(Date.now() / 1000);
    const tokenLamaDitoleransi = payload.ver === null && versiKini === 0 &&
      sekarang < env.legacyTokenSampai;
    if (payload.ver !== versiKini && !tokenLamaDitoleransi) {
      throw new HttpError(401, PESAN_SESI_TIDAK_BERLAKU);
    }
  } else if (
    payload.ver === null &&
    Math.floor(Date.now() / 1000) >= env.legacyTokenSampai
  ) {
    // Kolom belum ada tetapi masa transisi tidak diset/sudah lewat:
    // token pra-ver tetap ditolak agar TTL 120 menit berlaku penuh.
    throw new HttpError(401, PESAN_SESI_TIDAK_BERLAKU);
  }
  const grup = rows[0][cfg.groupColumn];
  return {
    payload,
    cfg,
    grup: typeof grup === "string" ? grup : "",
  };
}

async function aksiMine(
  req: Request,
  env: Env,
  body: Record<string, unknown>,
): Promise<Response> {
  const { payload, cfg, grup } = await wajibSesi(env, body);
  const q = `student_id=eq.${encodeURIComponent(payload.sub)}`;
  const [attendance, progress] = await Promise.all([
    rest(
      env,
      `${cfg.attendanceTable}?${q}&select=${cfg.mineAttendanceSelect}` +
        `&order=checked_at.asc&limit=5000`,
    ),
    rest(
      env,
      `${cfg.progressTable}?${q}&select=${cfg.mineProgressSelect}` +
        `&order=selesai_at.asc&limit=5000`,
    ),
  ]);
  // Baris lama ber-session_id karangan (atau track/program sebelum siswa
  // dipindah admin) tidak dikembalikan: progres tampilan tidak pernah
  // melewati total sesi sah. Admin tetap melihat semua baris di studio.
  return jsonResponse(req, 200, {
    attendance: rowsArray(attendance).filter((r) =>
      sesiSah(payload.platform, grup, r.session_id)
    ),
    progress: rowsArray(progress).filter((r) =>
      sesiSah(payload.platform, grup, r.session_id)
    ),
  });
}

async function aksiBoard(
  req: Request,
  env: Env,
  body: Record<string, unknown>,
): Promise<Response> {
  const { payload, cfg } = await wajibSesi(env, body);
  // Hanya agregat yang dibutuhkan papan/badge/peringkat klien sekarang:
  // tanpa pin_hash, tanpa wa_number, tanpa detail per topik.
  const [studentsMentah, progressMentah] = await Promise.all([
    rest(
      env,
      `${cfg.studentsTable}?aktif=eq.true` +
        `&select=student_id,nama,${cfg.groupColumn},kelas,asal_sekolah,aktif` +
        `&order=nama.asc&limit=5000`,
    ),
    rest(
      env,
      `${cfg.progressTable}?select=student_id,session_id,skor,selesai_at&limit=5000`,
    ),
  ]);
  // Pangkas di server (temuan DB-09): klien papan hanya menampilkan
  // peraih badge (selesai >50% DAN mendahului jadwal) plus kartu badge/
  // peringatan milik pemanggil sendiri. Syarat perlu peraih adalah
  // selesai >50% sesi SAH track/programnya, jadi yang dikembalikan
  // hanya pemanggil sendiri + calon peraih itu, beserta progres sesi
  // sah mereka (skor calon memang perlu untuk rerata penentu seri
  // peringkat). Nama/asal sekolah/kelas/skor siswa lain tidak lagi
  // terkirim ke setiap siswa yang login. Bentuk respons tidak berubah,
  // klien lama tetap bekerja; peringkat yang dihitung klien sama
  // karena peraih selalu subset calon.
  const studentsAktif = rowsArray(studentsMentah);
  const grupById = new Map<string, string>();
  for (const st of studentsAktif) {
    const g = st[cfg.groupColumn];
    if (typeof st.student_id === "string" && typeof g === "string") {
      grupById.set(st.student_id, g);
    }
  }
  const progressSah = rowsArray(progressMentah).filter((r) => {
    const g = typeof r.student_id === "string"
      ? grupById.get(r.student_id)
      : undefined;
    return g !== undefined && sesiSah(payload.platform, g, r.session_id);
  });
  const selesaiById = new Map<string, Set<string>>();
  for (const r of progressSah) {
    const id = r.student_id as string;
    if (!selesaiById.has(id)) selesaiById.set(id, new Set());
    selesaiById.get(id)!.add(r.session_id as string);
  }
  const idDikembalikan = new Set<string>([payload.sub]);
  for (const st of studentsAktif) {
    const id = st.student_id;
    const g = grupById.get(id as string);
    if (typeof id !== "string" || !g) continue;
    const total = totalSesiGrup(payload.platform, g);
    const selesai = selesaiById.get(id)?.size ?? 0;
    if (total > 0 && selesai / total > 0.5) idDikembalikan.add(id);
  }
  const students = studentsAktif.filter((st) =>
    idDikembalikan.has(st.student_id as string)
  );
  const progress = progressSah.filter((r) =>
    idDikembalikan.has(r.student_id as string)
  );
  return jsonResponse(req, 200, { students, progress });
}

async function aksiAttendance(
  req: Request,
  env: Env,
  body: Record<string, unknown>,
): Promise<Response> {
  const { payload, cfg, grup } = await wajibSesi(env, body);
  const sessionId = ambilSessionId(body);
  if (!sesiSah(payload.platform, grup, sessionId)) throw inputTidakValid();
  if (body.hadir !== undefined && typeof body.hadir !== "boolean") {
    throw inputTidakValid();
  }
  const baris: Record<string, unknown> = {
    // student_id WAJIB dari token; nilai di body diabaikan sepenuhnya.
    // hadir selalu true: membuka sesi = hadir; kiriman hadir=false tidak
    // boleh mengunci baris kehadiran (temuan DB-03).
    student_id: payload.sub,
    session_id: sessionId,
    hadir: true,
  };
  if (body.tanggal !== undefined && body.tanggal !== null) {
    if (typeof body.tanggal !== "string" || !tanggalValid(body.tanggal)) {
      throw inputTidakValid();
    }
    baris.tanggal = body.tanggal;
  }
  await rest(env, `${cfg.attendanceTable}?on_conflict=student_id,session_id`, {
    method: "POST",
    prefer: "resolution=ignore-duplicates,return=minimal",
    body: baris,
  });
  return jsonResponse(req, 200, { ok: true });
}

async function aksiProgress(
  req: Request,
  env: Env,
  body: Record<string, unknown>,
): Promise<Response> {
  const { payload, cfg, grup } = await wajibSesi(env, body);
  const sessionId = ambilSessionId(body);
  const jenis = ambilString(body, "jenis", 32);
  if (!cfg.jenisProgress.has(jenis)) throw inputTidakValid();
  // session_id harus sesi sah track/program siswa ini dan jenisnya harus
  // cocok dengan sesi itu (materi/uji, diagnostic/latihan/mini-test).
  if (jenisSesiSah(payload.platform, grup, sessionId) !== jenis) {
    throw inputTidakValid();
  }
  const skor = body.skor;
  if (
    typeof skor !== "number" || !Number.isFinite(skor) || skor < 0 || skor > 100
  ) {
    throw inputTidakValid();
  }
  const benar = ambilInt(body, "benar", 0, 1000);
  const total = ambilInt(body, "total", 1, 1000);
  if (benar > total) throw inputTidakValid();
  const detail = ambilDetail(body);

  const hasil = await rest(
    env,
    `${cfg.progressTable}?on_conflict=student_id,session_id`,
    {
      method: "POST",
      // return=representation + ignore-duplicates: array kosong berarti
      // skor pertama sudah tercatat sebelumnya (semantik klien lama).
      prefer: "resolution=ignore-duplicates,return=representation",
      body: {
        student_id: payload.sub,
        session_id: sessionId,
        jenis,
        skor,
        benar,
        total,
        detail,
      },
    },
  );
  return jsonResponse(req, 200, {
    ok: true,
    tersimpan: rowsArray(hasil).length > 0,
  });
}

async function aksiFeedback(
  req: Request,
  env: Env,
  body: Record<string, unknown>,
): Promise<Response> {
  const { payload, cfg, grup } = await wajibSesi(env, body);
  const pengirim = body.pengirim === undefined ? "siswa" : body.pengirim;
  if (typeof pengirim !== "string" || !PENGIRIM_FEEDBACK.has(pengirim)) {
    throw inputTidakValid();
  }
  const kategori = ambilString(body, "kategori", 64);
  if (!KATEGORI_FEEDBACK.has(kategori)) throw inputTidakValid();
  const pesanMentah = ambilString(body, "pesan", 2000);
  const pesan = pesanMentah.trim();
  if (pesan.length === 0) throw inputTidakValid();
  const sessionId = ambilStringOpsional(body, "session_id", 120);
  if (
    sessionId !== null &&
    !sesiFeedbackSah(payload.platform, grup, sessionId)
  ) {
    throw inputTidakValid();
  }
  await rest(env, cfg.feedbackTable, {
    method: "POST",
    prefer: "return=minimal",
    body: {
      student_id: payload.sub,
      pengirim,
      nama_pengirim: ambilStringOpsional(body, "nama_pengirim", 120),
      kategori,
      session_id: sessionId,
      soal_ref: ambilStringOpsional(body, "soal_ref", 120),
      pesan,
    },
  });
  return jsonResponse(req, 200, { ok: true });
}

// ---------------------------------------------------------------------------
// Persetujuan lewat link sekali pakai (laman /persetujuan/): diisi
// orang tua/wali, atau siswa sendiri bila SMA/TOEFL dan sudah berusia
// 18 tahun atau lebih (pernyataan cukup umur + tanggal lahir >= 18
// divalidasi server; penanda consent_self). Token dibuat admin (acak
// 32 byte); server hanya menyimpan SHA-256-nya di consent_links.
// consent-info menampilkan nama siswa + ringkasan + boleh_sendiri;
// consent-submit mengklaim link dengan DELETE ... RETURNING (atomik:
// dua kiriman bersamaan hanya satu yang menang), menyimpan keputusan
// ke consent_* tabel siswa, dan link tidak bisa dipakai lagi.
// ---------------------------------------------------------------------------
const catatanConsentIp = new Map<string, CatatanIp>();

/** Catat percobaan akses link dari IP ini; true bila harus ditolak 429. */
function consentKenaRateLimit(ip: string | null): boolean {
  if (!ip) return false;
  const sekarang = Date.now();
  if (catatanConsentIp.size > 10_000) {
    for (const [k, v] of catatanConsentIp) {
      if (!v.percobaanPada.some((t) => sekarang - t < RATE_JENDELA_MS)) {
        catatanConsentIp.delete(k);
      }
    }
  }
  const catatan = catatanConsentIp.get(ip) ??
    { gagalPada: [], percobaanPada: [], terkunciSampai: 0 };
  catatan.percobaanPada = catatan.percobaanPada.filter(
    (t) => sekarang - t < RATE_JENDELA_MS,
  );
  catatan.percobaanPada.push(sekarang);
  catatanConsentIp.set(ip, catatan);
  return catatan.percobaanPada.length > RATE_CONSENT_MAX_PERCOBAAN;
}

interface LinkConsent {
  platform: Platform;
  studentId: string;
  expiresAt: string;
}

/** Token dari body -> hash; format salah = link tidak berlaku (generik). */
async function hashTokenConsent(body: Record<string, unknown>): Promise<string> {
  const token = body.token;
  if (
    typeof token !== "string" || token.length < 32 || token.length > 128 ||
    !/^[A-Za-z0-9_-]+$/.test(token)
  ) {
    throw new HttpError(404, PESAN_LINK_TIDAK_BERLAKU);
  }
  return await sha256Hex(token);
}

function linkDariBaris(row: Record<string, unknown> | undefined): LinkConsent {
  const platform = row?.platform;
  const studentId = row?.student_id;
  const expiresAt = row?.expires_at;
  if (
    (platform !== "tka" && platform !== "toefl") ||
    typeof studentId !== "string" || !polaStudentId(studentId) ||
    typeof expiresAt !== "string" ||
    !(Date.parse(expiresAt) > Date.now())
  ) {
    throw new HttpError(404, PESAN_LINK_TIDAK_BERLAKU);
  }
  return { platform, studentId, expiresAt };
}

async function siswaDariLink(
  env: Env,
  link: LinkConsent,
): Promise<Record<string, unknown>> {
  const cfg = PLATFORMS[link.platform];
  const rows = rowsArray(
    await rest(
      env,
      `${cfg.studentsTable}?student_id=eq.${encodeURIComponent(link.studentId)}` +
        `&select=student_id,nama,${cfg.groupColumn},kelas,asal_sekolah&limit=1`,
    ),
  );
  if (!rows[0]) throw new HttpError(404, PESAN_LINK_TIDAK_BERLAKU);
  return rows[0];
}

const LABEL_PROGRAM_CONSENT: Record<Platform, string> = {
  tka: "Pelatihan TKA",
  toefl: "Studio Pelatihan TOEFL",
};

/** Jalur persetujuan sendiri hanya untuk siswa SMA dan TOEFL
 *  (dan tetap wajib berusia 18+; dicek dari tanggal lahir). */
function bolehPersetujuanSendiri(
  platform: Platform,
  siswa: Record<string, unknown>,
): boolean {
  if (platform === "toefl") return true;
  const track = siswa[PLATFORMS[platform].groupColumn];
  return track === "sma-ipa" || track === "sma-ips";
}

async function aksiConsentInfo(
  req: Request,
  env: Env,
  body: Record<string, unknown>,
): Promise<Response> {
  if (consentKenaRateLimit(ipKlien(req))) {
    return jsonResponse(req, 429, { error: PESAN_RATE_LIMIT });
  }
  const hash = await hashTokenConsent(body);
  const rows = rowsArray(
    await rest(
      env,
      `consent_links?token_hash=eq.${hash}` +
        `&select=platform,student_id,expires_at&limit=1`,
    ),
  );
  let link: LinkConsent;
  try {
    link = linkDariBaris(rows[0]);
  } catch (e) {
    // Link kedaluwarsa sekalian dibersihkan; jawaban tetap generik.
    if (rows[0]) {
      await restOpsional(env, `consent_links?token_hash=eq.${hash}`, {
        method: "DELETE",
        prefer: "return=minimal",
      });
    }
    throw e;
  }
  const siswa = await siswaDariLink(env, link);
  return jsonResponse(req, 200, {
    nama_anak: siswa.nama,
    boleh_sendiri: bolehPersetujuanSendiri(link.platform, siswa),
    platform: link.platform,
    program: LABEL_PROGRAM_CONSENT[link.platform],
    lembaga: "admin/guru program pelatihan",
    expires_at: link.expiresAt,
    teks_ringkas:
      "Data Ananda (nama, asal sekolah, kelas/program, nomor WhatsApp " +
      "orang tua, kehadiran, hasil latihan/simulasi, dan masukan) dipakai " +
      "hanya untuk menjalankan pembelajaran dan melaporkan perkembangan " +
      "kepada Bapak/Ibu. Nama, asal sekolah, kelas, dan progres dapat " +
      "tampil di Papan Prestasi yang hanya dilihat peserta yang sudah " +
      "login bila Ananda meraih badge. Data disimpan di server Supabase " +
      "region Singapore, tidak dijual dan tidak dibagikan untuk iklan. " +
      "Bapak/Ibu berhak meminta salinan, perbaikan, atau penghapusan data " +
      "Ananda kapan saja lewat admin/guru.",
  });
}

/** Nomor HP Indonesia -> 628... (7-12 digit sesudah 628), else null. */
function normalisasiHpConsent(v: string): string | null {
  let d = v.replace(/[^0-9+]/g, "");
  if (d.startsWith("+62")) d = "62" + d.slice(3);
  else if (d.startsWith("0")) d = "62" + d.slice(1);
  return /^628\d{7,12}$/.test(d) ? d : null;
}

/** Tanggal lahir YYYY-MM-DD nyata, umur 15-110 tahun. */
function tanggalLahirWajarConsent(v: string): boolean {
  if (!/^\d{4}-\d{2}-\d{2}$/.test(v)) return false;
  const t = new Date(v + "T00:00:00Z");
  if (isNaN(t.getTime()) || t.toISOString().slice(0, 10) !== v) return false;
  const umur = (Date.now() - t.getTime()) / (365.25 * 24 * 60 * 60 * 1000);
  return umur >= 15 && umur <= 110;
}

/** Sudah berusia 18 tahun atau lebih pada hari ini (UTC)? */
function sudahCukupUmurConsent(v: string): boolean {
  if (!/^\d{4}-\d{2}-\d{2}$/.test(v)) return false;
  const lahir = new Date(v + "T00:00:00Z");
  if (isNaN(lahir.getTime()) || lahir.toISOString().slice(0, 10) !== v) {
    return false;
  }
  const batas = new Date();
  batas.setUTCFullYear(batas.getUTCFullYear() - 18);
  return lahir.getTime() <= batas.getTime();
}

async function aksiConsentSubmit(
  req: Request,
  env: Env,
  body: Record<string, unknown>,
): Promise<Response> {
  if (consentKenaRateLimit(ipKlien(req))) {
    return jsonResponse(req, 429, { error: PESAN_RATE_LIMIT });
  }
  const keputusan = body.keputusan;
  if (keputusan !== "setuju" && keputusan !== "tidak") {
    throw inputTidakValid();
  }
  // Pengisi: "orang_tua" (bawaan, termasuk laman lama) atau "sendiri"
  // untuk siswa SMA/TOEFL yang sudah cukup umur 18+.
  const pengisi = body.pengisi === undefined ? "orang_tua" : body.pengisi;
  if (pengisi !== "orang_tua" && pengisi !== "sendiri") {
    throw inputTidakValid();
  }
  const sendiri = pengisi === "sendiri";
  const namaMentah = ambilString(
    body,
    typeof body.nama_pengisi === "string" ? "nama_pengisi" : "nama_orang_tua",
    120,
  );
  const namaPengisi = namaMentah.trim();
  if (namaPengisi.length === 0) throw inputTidakValid();
  // Tanda tangan digital pengganti tanda tangan basah: nama + nomor HP
  // + tanggal lahir, WAJIB untuk keputusan setuju maupun tidak, dan
  // untuk kedua pengisi. Divalidasi SEBELUM link diklaim agar isian
  // salah (termasuk belum cukup umur) tidak membakar link sekali pakai.
  const nomorHp = normalisasiHpConsent(ambilString(body, "nomor_hp", 32));
  if (!nomorHp) throw inputTidakValid();
  const tanggalLahir = ambilString(body, "tanggal_lahir", 10);
  if (!tanggalLahirWajarConsent(tanggalLahir)) throw inputTidakValid();
  if (sendiri) {
    if (body.pernyataan_cukup_umur !== true) {
      throw new HttpError(
        400,
        "Centang pernyataan sudah berusia 18 tahun atau lebih dulu ya.",
      );
    }
    if (!sudahCukupUmurConsent(tanggalLahir)) {
      throw new HttpError(
        400,
        "Jalur persetujuan sendiri hanya untuk yang sudah berusia " +
          "18 tahun atau lebih. Bila belum, mohon orang tua/wali " +
          "yang mengisi persetujuan ini.",
      );
    }
  }
  const hash = await hashTokenConsent(body);
  if (sendiri) {
    // Pastikan siswa memang SMA/TOEFL sebelum link diklaim, agar
    // penolakan jalur sendiri tidak membakar link sekali pakai.
    const rows = rowsArray(
      await rest(
        env,
        `consent_links?token_hash=eq.${hash}` +
          `&select=platform,student_id,expires_at&limit=1`,
      ),
    );
    const linkAwal = linkDariBaris(rows[0]);
    const siswa = await siswaDariLink(env, linkAwal);
    if (!bolehPersetujuanSendiri(linkAwal.platform, siswa)) {
      throw new HttpError(
        400,
        "Persetujuan untuk siswa ini harus diisi orang tua/wali. " +
          "Pilih pengisi Orang tua/wali ya.",
      );
    }
  }

  // Klaim sekali pakai secara atomik: DELETE baris link yang belum
  // kedaluwarsa. Array kosong = token salah/kedaluwarsa/sudah dipakai
  // (termasuk kalah balapan dari kiriman bersamaan) -> generik.
  const sekarangIso = new Date().toISOString();
  const terhapus = rowsArray(
    await rest(
      env,
      `consent_links?token_hash=eq.${hash}` +
        `&expires_at=gt.${encodeURIComponent(sekarangIso)}`,
      { method: "DELETE", prefer: "return=representation" },
    ),
  );
  const link = linkDariBaris(terhapus[0]);
  const cfg = PLATFORMS[link.platform];
  try {
    const hasil = await rest(
      env,
      `${cfg.studentsTable}?student_id=eq.${encodeURIComponent(link.studentId)}`,
      {
        method: "PATCH",
        prefer: "return=representation",
        body: {
          consent_status: keputusan === "setuju" ? "sudah" : "tidak",
          consent_at: sekarangIso,
          consent_by: namaPengisi,
          consent_self: sendiri,
          consent_phone: nomorHp,
          consent_dob: tanggalLahir,
        },
      },
    );
    if (rowsArray(hasil).length === 0) {
      throw new HttpError(404, PESAN_LINK_TIDAK_BERLAKU);
    }
  } catch (e) {
    // Keputusan gagal tersimpan: kembalikan baris link agar pengisi
    // bisa mencoba lagi, kecuali siswanya memang sudah tidak ada.
    if (!(e instanceof HttpError && e.status === 404)) {
      await restOpsional(env, "consent_links", {
        method: "POST",
        prefer: "return=minimal",
        body: {
          platform: link.platform,
          student_id: link.studentId,
          token_hash: hash,
          expires_at: link.expiresAt,
        },
      });
    }
    throw e;
  }
  return jsonResponse(req, 200, {
    ok: true,
    keputusan,
    pengisi,
    program: LABEL_PROGRAM_CONSENT[link.platform],
  });
}

// ---------------------------------------------------------------------------
Deno.serve(async (req: Request): Promise<Response> => {
  if (req.method === "OPTIONS") {
    if (req.headers.get("origin") && !originDiizinkan(req.headers.get("origin"))) {
      return jsonResponse(req, 403, { error: PESAN_INPUT_TIDAK_VALID });
    }
    return new Response(null, { status: 204, headers: corsHeaders(req) });
  }
  if (req.method !== "POST") {
    return jsonResponse(req, 405, { error: PESAN_INPUT_TIDAK_VALID });
  }

  try {
    const env = bacaEnv();

    const panjang = Number(req.headers.get("content-length") ?? "0");
    if (Number.isFinite(panjang) && panjang > MAX_BODY_BYTES) {
      throw new HttpError(413, PESAN_INPUT_TIDAK_VALID);
    }
    const teks = await req.text();
    if (teks.length > MAX_BODY_BYTES) {
      throw new HttpError(413, PESAN_INPUT_TIDAK_VALID);
    }
    let body: unknown;
    try {
      body = JSON.parse(teks);
    } catch {
      throw inputTidakValid();
    }
    if (!isRecord(body)) throw inputTidakValid();

    switch (body.action) {
      case "login":
        return await aksiLogin(req, env, body);
      case "mine":
        return await aksiMine(req, env, body);
      case "board":
        return await aksiBoard(req, env, body);
      case "attendance":
        return await aksiAttendance(req, env, body);
      case "progress":
        return await aksiProgress(req, env, body);
      case "feedback":
        return await aksiFeedback(req, env, body);
      case "consent-info":
        return await aksiConsentInfo(req, env, body);
      case "consent-submit":
        return await aksiConsentSubmit(req, env, body);
      default:
        throw inputTidakValid();
    }
  } catch (e) {
    if (e instanceof HttpError) {
      return jsonResponse(req, e.status, { error: e.message });
    }
    console.error("student-login: galat tak terduga");
    return jsonResponse(req, 500, { error: PESAN_SERVER });
  }
});
