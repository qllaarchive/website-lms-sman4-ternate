/* Masuk siswa dengan PIN 4 angka + token progres belajar.
   Token ikut menyimpan id baris PIN, jadi PIN yang direset guru langsung
   membatalkan token lama di semua perangkat. */
import crypto from "node:crypto";
import jwt from "jsonwebtoken";

export const PIN_RE = /^\d{4}$/;
export const MAPEL_RE = /^[A-Za-z0-9_-]{3,100}$/;
export const GURU_H = 509802561;
export const MAX_STATE = 400 * 1024;

export function normKelas(k) {
  const m = /^(XII|XI|X)[-.\s]?(\d{1,2})$/.exec(String(k || "").trim().toUpperCase());
  if (!m) return null;
  const n = Number(m[2]);
  return n >= 1 && n <= 12 ? m[1] + "-" + n : null;
}

export function normNama(n) {
  const s = String(n || "").trim().replace(/\s+/g, " ").toLowerCase();
  return s.length >= 2 && s.length <= 80 ? s : null;
}

const SCRYPT = { N: 16384, r: 8, p: 1 };
export function hashPin(pin) {
  const salt = crypto.randomBytes(16);
  const h = crypto.scryptSync(pin, salt, 32, SCRYPT);
  return "s1$" + salt.toString("base64") + "$" + h.toString("base64");
}
export function cekPin(pin, stored) {
  const [v, s, h] = String(stored || "").split("$");
  if (v !== "s1" || !s || !h) return false;
  const a = crypto.scryptSync(pin, Buffer.from(s, "base64"), 32, SCRYPT);
  const b = Buffer.from(h, "base64");
  return a.length === b.length && crypto.timingSafeEqual(a, b);
}

export function tokenSiswa(row, secret) {
  return jwt.sign({ typ: "siswa", k: row.kelas, n: row.nama, pid: row.id }, secret, { algorithm: "HS256", expiresIn: "180d" });
}
export function bacaToken(tok, secret) {
  try {
    const p = jwt.verify(String(tok || ""), secret, { algorithms: ["HS256"] });
    return p && p.typ === "siswa" && p.k && p.n && p.pid ? { kelas: p.k, nama: p.n, pid: p.pid } : null;
  } catch {
    return null;
  }
}

/* sama dengan h32() di portal.js dan LMS mapel (kode guru) */
export function h32(t) {
  let x = 2166136261 >>> 0;
  for (const b of new TextEncoder().encode(String(t))) { x ^= b; x = Math.imul(x, 16777619) >>> 0; }
  for (let j = 0; j < 5000; j++) { x ^= x >>> 13; x = (Math.imul(x, 2654435761) + 97) >>> 0; }
  return x >>> 0;
}
export const kodeGuruOk = (k) => typeof k === "string" && k.length <= 64 && h32(k.trim()) === GURU_H;

/* Daftar nama kelas dari database LMS (fungsi Neon englishlms), disimpan 10 menit.
   null = daftar tidak bisa diambil; pemeriksaan nama dilewati agar siswa tetap bisa masuk. */
const ROSTER_URL = "https://br-spring-darkness-b3i5y0qv-englishlms.compute.c-4.ap-southeast-1.aws.neon.tech/rpc/lms_roster";
const ROSTER = new Map();
export async function rosterKelas(kelas, fetchImpl = fetch) {
  const c = ROSTER.get(kelas);
  if (c && Date.now() - c.t < 10 * 60 * 1000) return c.names;
  try {
    const r = await fetchImpl(ROSTER_URL, {
      method: "POST", headers: { "Content-Type": "text/plain;charset=UTF-8" },
      body: JSON.stringify({ kelas, s: "911" }), signal: AbortSignal.timeout(4000),
    });
    const d = await r.json();
    if (!d || !d.ok || !Array.isArray(d.siswa) || !d.siswa.length) return null;
    const names = new Set(d.siswa.map((x) => normNama(x && x.nama)).filter(Boolean));
    ROSTER.set(kelas, { t: Date.now(), names });
    return names;
  } catch {
    return null;
  }
}
