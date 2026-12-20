/* API serverless untuk Vercel (satu fungsi, semua /api/* diarahkan ke sini
   lewat vercel.json). Untuk Docker/VPS/Render dipakai api/src/index.js.

   Aturan akses:
   - Publik  : GET /api/lms, GET /api/sliders, POST /api/auth/login, GET /api/auth/me
   - Admin   : semua perubahan data (LMS & slider) + daftar lengkap (/all).
               Wajib cookie sesi lms_session + header X-CSRF-Token. */
import crypto from "node:crypto";
import { PrismaClient } from "@prisma/client";
import { z } from "zod";
import busboy from "busboy";
import { csrfFor, csrfValid } from "./_src/csrf.js";
import { COOKIE, signSession, verifySession, sessionCookieHeader, clearSessionCookieHeader } from "./_src/session.js";
import { EntrySchema, parseKlassQuery } from "./_src/validation.js";
import { optimizeImage } from "./_src/image.js";
import { PIN_RE, MAPEL_RE, MAX_STATE, normKelas, normNama, hashPin, cekPin, tokenSiswa, bacaToken, kodeGuruOk, rosterKelas } from "./_src/siswa.js";

const prisma = globalThis.__lmsPrisma || new PrismaClient({
  datasourceUrl: (process.env.DATABASE_URL || "") + (process.env.DATABASE_URL?.includes("?") ? "&" : "?") + "connect_timeout=10&pool_timeout=10",
});
globalThis.__lmsPrisma = prisma;

/* argon2 dimuat hanya saat login/seed supaya cold start baca halaman ringan. */
let argon2Promise = null;
function loadArgon2() {
  if (!argon2Promise) argon2Promise = import("argon2").then((m) => m.default || m);
  return argon2Promise;
}

const MAX_IMAGE = 3 * 1024 * 1024; /* batas Vercel 4,5 MB per permintaan */
const IMG_TYPES = new Set(["image/jpeg", "image/png", "image/webp"]);

/* ---------------- utilitas ---------------- */
function send(res, status, body) { return res.status(status).json(body); }

function fail(res, e) {
  if (e instanceof URIError) return send(res, 400, { error: "bad_path" });
  console.error("[api]", e);
  return send(res, 500, { error: "server_error" }); /* detail error hanya di log */
}

function getCookie(req, name) {
  const cookie = req.headers?.cookie || "";
  const match = cookie.match(new RegExp("(^|;\\s*)" + name + "=([^;]*)"));
  if (!match) return null;
  try { return decodeURIComponent(match[2]); } catch { return null; }
}

function pathOf(req) { return (req.url || "").split("?")[0].replace(/\/+$/, ""); }

function jsonBody(req) {
  const b = req.body;
  if (b && typeof b === "object" && !Buffer.isBuffer(b)) return b;
  if (typeof b === "string") { try { return JSON.parse(b); } catch { return {}; } }
  return {};
}

async function sessionUser(req) {
  const token = getCookie(req, COOKIE);
  if (!token || !process.env.JWT_SECRET) return null;
  let payload;
  try { payload = verifySession(token); } catch { return null; }
  /* galat database dibiarkan naik → 500, bukan dianggap "belum login" */
  const user = await prisma.user.findUnique({ where: { id: payload.sub } });
  return user ? { user, token } : null;
}

/* Cek login admin; untuk metode yang mengubah data juga cek CSRF. */
async function requireAdmin(req, res) {
  const s = await sessionUser(req);
  if (!s) { send(res, 401, { error: "unauthorized" }); return null; }
  if ((s.user.role || "ADMIN") !== "ADMIN") { send(res, 403, { error: "admin_required" }); return null; }
  if (req.method !== "GET" && !csrfValid("user:" + s.user.id, req.headers["x-csrf-token"])) {
    send(res, 403, { error: "csrf_required" }); return null;
  }
  return s.user;
}

function parseMultipart(req) {
  return new Promise((resolve, reject) => {
    let bb;
    try { bb = busboy({ headers: req.headers, limits: { files: 1, fileSize: MAX_IMAGE, fields: 10 } }); }
    catch (e) { return reject(e); }
    const fields = {};
    let file = null;
    bb.on("field", (name, val) => { fields[name] = val; });
    bb.on("file", (_name, stream, info) => {
      const chunks = [];
      let tooBig = false;
      stream.on("limit", () => { tooBig = true; });
      stream.on("data", (d) => chunks.push(d));
      stream.on("end", () => { file = { buffer: Buffer.concat(chunks), mime: info.mimeType, tooBig }; });
    });
    bb.on("finish", () => resolve({ fields, file }));
    bb.on("error", reject);
    req.pipe(bb);
  });
}

/* ---------------- LMS ---------------- */
async function lmsRoutes(req, res, p) {
  const parsedKlass = parseKlassQuery(req.query);
  if (!parsedKlass.ok) return send(res, 400, { error: "invalid_input" });
  const klass = parsedKlass.value;

  if (p === "/api/lms" && req.method === "GET") {
    const where = klass ? { klass, pub: true } : { pub: true };
    return send(res, 200, { entries: await prisma.lmsEntry.findMany({ where, orderBy: { createdAt: "asc" } }) });
  }
  if (p === "/api/lms/all" && req.method === "GET") {
    if (!(await requireAdmin(req, res))) return;
    const where = klass ? { klass } : {};
    return send(res, 200, { entries: await prisma.lmsEntry.findMany({ where, orderBy: { createdAt: "asc" } }) });
  }
  if (p === "/api/lms" && req.method === "POST") {
    if (!(await requireAdmin(req, res))) return;
    const parsed = EntrySchema.safeParse(jsonBody(req));
    if (!parsed.success) return send(res, 400, { error: "invalid_input" });
    const data = { ...parsed.data, id: parsed.data.id || crypto.randomUUID(), short: parsed.data.short || parsed.data.name.slice(0, 40) };
    try { return send(res, 201, { entry: await prisma.lmsEntry.create({ data }) }); }
    catch (e) { if (e?.code === "P2002") return send(res, 409, { error: "duplicate_id" }); throw e; }
  }
  const m = p.match(/^\/api\/lms\/([^/]+)$/);
  if (m && m[1] !== "all") {
    const id = decodeURIComponent(m[1]);
    if (req.method === "PUT") {
      if (!(await requireAdmin(req, res))) return;
      const parsed = EntrySchema.partial().omit({ id: true }).safeParse(jsonBody(req));
      if (!parsed.success) return send(res, 400, { error: "invalid_input" });
      try { return send(res, 200, { entry: await prisma.lmsEntry.update({ where: { id }, data: parsed.data }) }); }
      catch (e) { if (e?.code === "P2025") return send(res, 404, { error: "not_found" }); throw e; }
    }
    if (req.method === "DELETE") {
      if (!(await requireAdmin(req, res))) return;
      try { await prisma.lmsEntry.delete({ where: { id } }); return send(res, 200, { ok: true }); }
      catch (e) { if (e?.code === "P2025") return send(res, 404, { error: "not_found" }); throw e; }
    }
  }
  return false;
}

/* ---------------- Slider foto ----------------
   Foto unggahan disimpan sebagai data base64 di database. Supaya respons
   daftar slider tetap kecil (batas Vercel 4,5 MB) dan lolos CSP img-src
   'self', daftar hanya memuat alamat /api/sliders/:id/image. */
function publicSlider(s) {
  if (s && typeof s.imageUrl === "string" && s.imageUrl.startsWith("data:")) {
    const v = new Date(s.updatedAt || 0).getTime() || 0;
    return { ...s, imageUrl: `/api/sliders/${encodeURIComponent(s.id)}/image?v=${v}` };
  }
  return s;
}

async function sliderImage(req, res, id) {
  const s = await prisma.slider.findUnique({ where: { id } });
  if (!s || (!s.pub && !(await sessionUser(req)))) return send(res, 404, { error: "not_found" });
  const m = /^data:([^;,]+);base64,(.*)$/s.exec(s.imageUrl || "");
  if (!m) {
    if (/^(https:\/\/|\/(?!\/))/.test(s.imageUrl || "")) { res.statusCode = 302; res.setHeader("Location", s.imageUrl); return res.end(); }
    return send(res, 404, { error: "not_found" });
  }
  const buf = Buffer.from(m[2], "base64");
  res.statusCode = 200;
  res.setHeader("Content-Type", IMG_TYPES.has(m[1]) ? m[1] : "application/octet-stream");
  res.setHeader("Content-Length", String(buf.length));
  res.setHeader("X-Content-Type-Options", "nosniff");
  res.setHeader("Cache-Control", s.pub ? "public, max-age=604800, s-maxage=300, stale-while-revalidate=86400" : "private, no-store");
  return res.end(buf);
}

async function sliderWrite(req, res, id) {
  if (!(await requireAdmin(req, res))) return;
  const ct = req.headers["content-type"] || "";
  let fields = {}, file = null;
  if (ct.includes("multipart/form-data")) ({ fields, file } = await parseMultipart(req));
  else fields = jsonBody(req);

  let imageUrl = null;
  if (file && file.buffer.length) {
    if (file.tooBig) return send(res, 413, { error: "file_too_large", maxBytes: MAX_IMAGE });
    if (!IMG_TYPES.has(file.mime)) return send(res, 415, { error: "unsupported_image_type" });
    /* JPG/PNG/GIF diubah ke WebP lebih dulu agar data di database ringan. */
    const img = await optimizeImage(file.buffer, file.mime);
    imageUrl = `data:${img.mime};base64,${img.buffer.toString("base64")}`;
  } else if (typeof fields.imageUrl === "string" && /^(https:\/\/|\/(?!\/))/.test(fields.imageUrl)) {
    imageUrl = fields.imageUrl.slice(0, 1000);
  }

  const data = {};
  if (typeof fields.title === "string") data.title = fields.title.slice(0, 120);
  if (fields.pub !== undefined) data.pub = fields.pub === true || fields.pub === "true";
  const order = Number(fields.sortOrder);
  if (fields.sortOrder !== undefined && Number.isFinite(order)) data.sortOrder = Math.trunc(order);
  if (imageUrl) data.imageUrl = imageUrl;

  if (id) {
    try { return send(res, 200, { slider: publicSlider(await prisma.slider.update({ where: { id }, data })) }); }
    catch (e) { if (e?.code === "P2025") return send(res, 404, { error: "not_found" }); throw e; }
  }
  if (!imageUrl) return send(res, 400, { error: "image_required" });
  const created = await prisma.slider.create({
    data: { title: data.title ?? null, pub: data.pub ?? true, imageUrl, sortOrder: data.sortOrder ?? ((await prisma.slider.aggregate({ _max: { sortOrder: true } }))._max.sortOrder ?? -1) + 1 },
  });
  return send(res, 201, { slider: publicSlider(created) });
}

async function sliderRoutes(req, res, p) {
  const order = [{ sortOrder: "asc" }, { createdAt: "asc" }];
  if (p === "/api/sliders") {
    if (req.method === "GET") return send(res, 200, { sliders: (await prisma.slider.findMany({ where: { pub: true }, orderBy: order })).map(publicSlider) });
    if (req.method === "POST") return sliderWrite(req, res, null);
  }
  if (p === "/api/sliders/all" && req.method === "GET") {
    if (!(await requireAdmin(req, res))) return;
    return send(res, 200, { sliders: (await prisma.slider.findMany({ orderBy: order })).map(publicSlider) });
  }
  const img = p.match(/^\/api\/sliders\/([^/]+)\/image$/);
  if (img && req.method === "GET") return sliderImage(req, res, decodeURIComponent(img[1]));
  const m = p.match(/^\/api\/sliders\/([^/]+)$/);
  if (m && m[1] !== "all") {
    const id = decodeURIComponent(m[1]);
    if (req.method === "PUT") return sliderWrite(req, res, id);
    if (req.method === "DELETE") {
      if (!(await requireAdmin(req, res))) return;
      try { await prisma.slider.delete({ where: { id } }); return send(res, 200, { ok: true }); }
      catch (e) { if (e?.code === "P2025") return send(res, 404, { error: "not_found" }); throw e; }
    }
  }
  return false;
}

/* ---------------- Boot ----------------
   Satu permintaan untuk sesi + daftar LMS + slider; mengurangi jumlah
   cold start serverless saat beranda di-refresh. */
async function bootRoute(req, res) {
  if (req.method !== "GET") return send(res, 405, { error: "method_not_allowed" });
  let user = null;
  let csrf = null;
  let isAdmin = false;
  const s = await sessionUser(req);
  if (s) {
    user = { id: s.user.id, username: s.user.username };
    isAdmin = (s.user.role || "ADMIN") === "ADMIN";
    const fresh = signSession(s.user.id);
    res.setHeader("Set-Cookie", sessionCookieHeader(req, fresh));
    csrf = csrfFor("user:" + s.user.id);
  }
  const where = isAdmin ? {} : { pub: true };
  const [entries, sliders] = await Promise.all([
    prisma.lmsEntry.findMany({ where, orderBy: { createdAt: "asc" } }),
    prisma.slider.findMany({ where, orderBy: [{ sortOrder: "asc" }, { createdAt: "asc" }] }),
  ]);
  res.setHeader("Cache-Control", "no-store");
  return send(res, 200, {
    user,
    csrf,
    entries,
    sliders: sliders.map(publicSlider),
  });
}

/* ---------------- Auth ---------------- */
const LoginSchema = z.object({ username: z.string().min(1).max(64), password: z.string().min(1).max(128) });
/* Verifikasi tetap dijalankan untuk username yang tidak ada agar waktu respons
   tidak membocorkan akun mana yang terdaftar. */
const DUMMY_HASH = "$argon2id$v=19$m=65536,t=3,p=4$torDi32IkVn29EA/mlUxTA$595oL4GQbwVyHaRmGbVBZYecIN1ZkQKKKu8MCPywPuQ";

/* shortcut: penghitung di memori per instance serverless, bukan global; pindah ke Redis/tabel bila diserang serius */
const LOGIN_FAILS = new Map();
function loginBlocked(ip, map = LOGIN_FAILS, max = 10) {
  const e = map.get(ip);
  if (!e || Date.now() - e.t > 15 * 60 * 1000) { map.delete(ip); return false; }
  return e.n >= max;
}
function loginFailed(ip, map = LOGIN_FAILS) {
  const e = map.get(ip);
  if (!e || Date.now() - e.t > 15 * 60 * 1000) map.set(ip, { n: 1, t: Date.now() });
  else e.n++;
}

async function authRoutes(req, res, p) {
  if (p === "/api/auth/login") {
    if (req.method !== "POST") return send(res, 405, { error: "method_not_allowed" });
    if (!process.env.JWT_SECRET) return send(res, 500, { error: "server_not_configured" });
    const ip = String(req.headers["x-forwarded-for"] || "").split(",")[0].trim() || "?";
    if (loginBlocked(ip)) return send(res, 429, { error: "too_many_attempts" });
    const parsed = LoginSchema.safeParse(jsonBody(req));
    if (!parsed.success) return send(res, 400, { error: "invalid_input" });
    /* cocokkan persis dulu, lalu tanpa peduli huruf besar/kecil */
    const name = parsed.data.username.trim();
    const user = (await prisma.user.findUnique({ where: { username: name } })) ||
      (await prisma.user.findFirst({ where: { username: { equals: name, mode: "insensitive" } } }));
    const argon2 = await loadArgon2();
    const ok = await argon2.verify(user ? user.passwordHash : DUMMY_HASH, parsed.data.password).catch(() => false);
    if (!ok) { loginFailed(ip); return send(res, 401, { error: "invalid_credentials" }); }
    LOGIN_FAILS.delete(ip);
    const token = signSession(user.id);
    res.setHeader("Set-Cookie", sessionCookieHeader(req, token));
    return send(res, 200, { user: { id: user.id, username: user.username }, csrf: csrfFor("user:" + user.id) });
  }
  if (p === "/api/auth/logout") {
    if (req.method !== "POST") return send(res, 405, { error: "method_not_allowed" });
    res.setHeader("Set-Cookie", clearSessionCookieHeader(req));
    return send(res, 200, { ok: true });
  }
  if (p === "/api/auth/me") {
    if (req.method !== "GET") return send(res, 405, { error: "method_not_allowed" });
    const s = await sessionUser(req);
    if (!s) return send(res, 200, { user: null });
    /* Rotasi token + perpanjang cookie: sesi aktif tidak habis saat admin
       membuka portal lagi, tetapi sesi yang ditinggalkan tetap kedaluwarsa. */
    const fresh = signSession(s.user.id);
    res.setHeader("Set-Cookie", sessionCookieHeader(req, fresh));
    return send(res, 200, { user: { id: s.user.id, username: s.user.username }, csrf: csrfFor("user:" + s.user.id) });
  }
  return false;
}

/* ---------------- Siswa: PIN & progres belajar ----------------
   POST /api/siswa/cek   {kelas,nama}       -> {ada}  (sudah punya PIN?)
   POST /api/siswa/masuk {kelas,nama,pin}   -> {token, baru}  (PIN dibuat saat pertama masuk)
   POST /api/siswa/reset {kelas,nama,kode}  -> {ok}   (kode guru menghapus PIN)
   GET  /api/progres?mapel=..   Authorization: Bearer <token>  -> {state, updatedAt}
   PUT  /api/progres {mapel,state}          Authorization: Bearer <token>  -> {updatedAt} */
const PIN_GAGAL_MAKS = 5, PIN_KUNCI_MS = 15 * 60 * 1000;
/* shortcut: penghitung per IP di memori per instance, sama seperti LOGIN_FAILS */
const PIN_FAILS = new Map();

function siswaInput(req) {
  const b = jsonBody(req);
  return { kelas: normKelas(b.kelas), nama: normNama(b.nama), b };
}

async function siswaRoutes(req, res, p) {
  res.setHeader("Cache-Control", "no-store");
  const secret = process.env.JWT_SECRET;
  if (!secret) return send(res, 500, { error: "server_not_configured" });
  const ip = String(req.headers["x-forwarded-for"] || "").split(",")[0].trim() || "?";

  if (p === "/api/siswa/cek" || p === "/api/siswa/masuk") {
    if (req.method !== "POST") return send(res, 405, { error: "method_not_allowed" });
    const { kelas, nama, b } = siswaInput(req);
    if (!kelas || !nama) return send(res, 400, { error: "invalid_input" });
    const row = await prisma.siswaPin.findUnique({ where: { kelas_nama: { kelas, nama } } });
    if (p === "/api/siswa/cek") return send(res, 200, { ada: !!row });

    const pin = String(b.pin ?? "");
    if (!PIN_RE.test(pin)) return send(res, 400, { error: "pin_format" });
    if (loginBlocked(ip, PIN_FAILS, 30)) return send(res, 429, { error: "too_many_attempts" });

    if (!row) {
      const roster = await rosterKelas(kelas);
      if (roster && !roster.has(nama)) return send(res, 403, { error: "nama_tidak_ada" });
      try {
        const baru = await prisma.siswaPin.create({ data: { kelas, nama, pinHash: hashPin(pin) } });
        return send(res, 200, { token: tokenSiswa(baru, secret), baru: true });
      } catch (e) {
        if (e && e.code !== "P2002") throw e;
        return send(res, 409, { error: "pin_sudah_ada" }); /* dibuat bersamaan di perangkat lain */
      }
    }
    if (row.kunciSampai && row.kunciSampai.getTime() > Date.now()) {
      return send(res, 423, { error: "terkunci", tunggu: Math.ceil((row.kunciSampai.getTime() - Date.now()) / 60000) });
    }
    if (!cekPin(pin, row.pinHash)) {
      loginFailed(ip, PIN_FAILS);
      const gagal = row.gagal + 1;
      const kunci = gagal >= PIN_GAGAL_MAKS;
      await prisma.siswaPin.update({ where: { id: row.id }, data: { gagal: kunci ? 0 : gagal, kunciSampai: kunci ? new Date(Date.now() + PIN_KUNCI_MS) : null } });
      return send(res, kunci ? 423 : 401, kunci ? { error: "terkunci", tunggu: 15 } : { error: "pin_salah", sisa: PIN_GAGAL_MAKS - gagal });
    }
    if (row.gagal || row.kunciSampai) await prisma.siswaPin.update({ where: { id: row.id }, data: { gagal: 0, kunciSampai: null } });
    return send(res, 200, { token: tokenSiswa(row, secret), baru: false });
  }

  if (p === "/api/siswa/reset") {
    if (req.method !== "POST") return send(res, 405, { error: "method_not_allowed" });
    if (loginBlocked(ip, PIN_FAILS, 30)) return send(res, 429, { error: "too_many_attempts" });
    const { kelas, nama, b } = siswaInput(req);
    if (!kelas || !nama) return send(res, 400, { error: "invalid_input" });
    if (!kodeGuruOk(b.kode)) { loginFailed(ip, PIN_FAILS); return send(res, 403, { error: "kode_guru" }); }
    const del = await prisma.siswaPin.deleteMany({ where: { kelas, nama } });
    return send(res, 200, { ok: true, dihapus: del.count });
  }

  if (p === "/api/progres") {
    const auth = String(req.headers.authorization || "");
    const t = bacaToken(auth.startsWith("Bearer ") ? auth.slice(7) : "", secret);
    if (!t) return send(res, 401, { error: "token" });
    const row = await prisma.siswaPin.findUnique({ where: { kelas_nama: { kelas: t.kelas, nama: t.nama } } });
    if (!row || row.id !== t.pid) return send(res, 401, { error: "token" }); /* PIN sudah direset */
    if (req.method === "GET") {
      const mapel = String((req.query && req.query.mapel) || "");
      if (!MAPEL_RE.test(mapel)) return send(res, 400, { error: "invalid_input" });
      const pr = await prisma.progres.findUnique({ where: { kelas_nama_mapel: { kelas: t.kelas, nama: t.nama, mapel } } });
      return send(res, 200, pr ? { state: pr.state, updatedAt: pr.updatedAt.getTime() } : { state: null, updatedAt: 0 });
    }
    if (req.method === "PUT" || req.method === "POST") {
      const b = jsonBody(req);
      const mapel = String(b.mapel || "");
      if (!MAPEL_RE.test(mapel) || !b.state || typeof b.state !== "object" || Array.isArray(b.state)) return send(res, 400, { error: "invalid_input" });
      if (JSON.stringify(b.state).length > MAX_STATE) return send(res, 413, { error: "too_large" });
      const key = { kelas: t.kelas, nama: t.nama, mapel };
      const pr = await prisma.progres.upsert({ where: { kelas_nama_mapel: key }, update: { state: b.state }, create: { ...key, state: b.state } });
      return send(res, 200, { updatedAt: pr.updatedAt.getTime() });
    }
    return send(res, 405, { error: "method_not_allowed" });
  }
  return false;
}

/* /api/seed — membuat akun admin dari ADMIN_USER/ADMIN_PASS.
   Hanya boleh tanpa token saat BELUM ada akun sama sekali (pemasangan awal).
   Reset kata sandi setelahnya wajib header X-Seed-Token = env SEED_TOKEN. */
async function seedRoute(req, res) {
  if (req.method !== "POST") return send(res, 405, { error: "method_not_allowed" });
  const username = process.env.ADMIN_USER, password = process.env.ADMIN_PASS;
  if (!username || !password) return send(res, 400, { error: "admin_env_not_set" });
  const count = await prisma.user.count();
  const token = process.env.SEED_TOKEN;
  const given = req.headers["x-seed-token"];
  const authorized = count === 0 || (token && typeof given === "string" && given.length === token.length &&
    crypto.timingSafeEqual(Buffer.from(given), Buffer.from(token)));
  if (!authorized) return send(res, 403, { error: "forbidden" });
  const argon2 = await loadArgon2();
  const passwordHash = await argon2.hash(password, { type: argon2.argon2id });
  await prisma.user.upsert({ where: { username }, update: { passwordHash }, create: { username, passwordHash, role: "ADMIN" } });
  return send(res, 200, { ok: true });
}

export default async function handler(req, res) {
  res.setHeader("X-Content-Type-Options", "nosniff");
  res.setHeader("Referrer-Policy", "no-referrer");
  res.setHeader("X-Frame-Options", "DENY");
  /* CORS untuk klien lintas-origin (web dev localhost & whitelist env). */
  const ORIGIN = req.headers.origin;
  if (ORIGIN) {
    const allowed = (process.env.ALLOWED_ORIGINS || "").split(",").map(s => s.trim()).filter(Boolean);
    const isLocal = /^https?:\/\/(localhost|127\.0\.0\.1)(:\d+)?$/.test(ORIGIN);
    if (allowed.includes(ORIGIN) || isLocal) {
      res.setHeader("Access-Control-Allow-Origin", ORIGIN);
      res.setHeader("Access-Control-Allow-Credentials", "true");
      res.setHeader("Vary", "Origin");
    }
  }
  if (req.method === "OPTIONS") {
    res.setHeader("Access-Control-Allow-Methods", "GET,POST,PUT,DELETE,OPTIONS");
    res.setHeader("Access-Control-Allow-Headers", "Content-Type,X-CSRF-Token,Authorization");
    res.setHeader("Access-Control-Max-Age", "600");
    return send(res, 204, {});
  }
  try {
    const p = pathOf(req);
    if (p === "/api/health") return send(res, 200, { ok: true });
    if (p === "/api/boot") return await bootRoute(req, res);
    if (p === "/api/seed") return await seedRoute(req, res);
    if (p.startsWith("/api/auth/")) res.setHeader("Cache-Control", "no-store");
    if (p.startsWith("/api/auth/")) { if ((await authRoutes(req, res, p)) !== false) return; }
    else if (p === "/api/lms" || p.startsWith("/api/lms/")) { if ((await lmsRoutes(req, res, p)) !== false) return; }
    else if (p === "/api/sliders" || p.startsWith("/api/sliders/")) { if ((await sliderRoutes(req, res, p)) !== false) return; }
    else if (p.startsWith("/api/siswa/") || p === "/api/progres") { if ((await siswaRoutes(req, res, p)) !== false) return; }
    return send(res, 404, { error: "not_found" });
  } catch (e) {
    return fail(res, e);
  }
}
