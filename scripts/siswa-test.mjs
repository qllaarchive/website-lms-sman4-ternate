/* Uji rute PIN siswa & progres (api/index.js) tanpa database:
   @prisma/client diganti tiruan di memori lewat hook modul Node. */
import { register } from "node:module";
import assert from "node:assert/strict";

const FAKE = `
const pins = new Map(), prog = new Map(); let seq = 0;
const k2 = (k) => k.kelas + "|" + k.nama, k3 = (k) => k.kelas + "|" + k.nama + "|" + k.mapel;
export class PrismaClient {
  siswaPin = {
    findUnique: async ({ where }) => pins.get(k2(where.kelas_nama)) || null,
    create: async ({ data }) => { const key = k2(data); if (pins.has(key)) throw Object.assign(new Error("dup"), { code: "P2002" });
      const row = { id: "p" + (++seq), gagal: 0, kunciSampai: null, ...data }; pins.set(key, row); return row; },
    update: async ({ where, data }) => { for (const r of pins.values()) if (r.id === where.id) return Object.assign(r, data); throw new Error("nf"); },
    deleteMany: async ({ where }) => ({ count: pins.delete(k2(where)) ? 1 : 0 }),
  };
  progres = {
    findUnique: async ({ where }) => prog.get(k3(where.kelas_nama_mapel)) || null,
    upsert: async ({ where, update, create }) => { const key = k3(where.kelas_nama_mapel), old = prog.get(key);
      const row = old ? Object.assign(old, update, { updatedAt: new Date() }) : { ...create, updatedAt: new Date() }; prog.set(key, row); return row; },
  };
}`;
register("data:text/javascript," + encodeURIComponent(`
export async function resolve(s, c, next) { return s === "@prisma/client" ? { url: "data:text/javascript," + ${JSON.stringify(encodeURIComponent(FAKE))}, shortCircuit: true } : next(s, c); }`));

process.env.JWT_SECRET = "uji-rahasia";
globalThis.fetch = async () => { throw new Error("offline"); }; /* daftar kelas tidak bisa diambil: nama tidak diperiksa */
const { default: handler } = await import("../api/index.js");
const { h32, GURU_H, normKelas, normNama, rosterKelas } = await import("../api/_src/siswa.js");

async function call(method, url, body, headers = {}) {
  const [path, qs] = url.split("?");
  const req = { method, url, headers, body, query: Object.fromEntries(new URLSearchParams(qs || "")) };
  let status = 0, json = null;
  const res = { setHeader() {}, status(s) { status = s; return this; }, json(j) { json = j; return this; } };
  await handler(req, res);
  return { status, json, path };
}

assert.equal(h32("lmsd01"), GURU_H);
assert.equal(normKelas(" x 1 "), "X-1"); assert.equal(normKelas("XII-11"), "XII-11"); assert.equal(normKelas("XIII-1"), null);
assert.equal(normNama("  Budi   Santoso "), "budi santoso");
const fakeRoster = async () => ({ json: async () => ({ ok: true, siswa: [{ nama: "Budi Santoso", absen: 3 }] }) });
assert.ok((await rosterKelas("X-9", fakeRoster)).has("budi santoso"));

const S = { kelas: "X-1", nama: "Budi Santoso" };
let r = await call("POST", "/api/siswa/cek", S);
assert.deepEqual([r.status, r.json.ada], [200, false]);
r = await call("POST", "/api/siswa/masuk", { ...S, pin: "12a4" });
assert.equal(r.json.error, "pin_format");
r = await call("POST", "/api/siswa/masuk", { ...S, pin: "4821" });
assert.equal(r.status, 200); assert.equal(r.json.baru, true);
const tok1 = r.json.token;
r = await call("POST", "/api/siswa/cek", { kelas: "x-1", nama: "budi  santoso" });
assert.equal(r.json.ada, true);

/* PIN salah berkali-kali -> dikunci */
for (let i = 1; i <= 4; i++) { r = await call("POST", "/api/siswa/masuk", { ...S, pin: "0000" }); assert.deepEqual([r.status, r.json.sisa], [401, 5 - i]); }
r = await call("POST", "/api/siswa/masuk", { ...S, pin: "0000" }); assert.equal(r.status, 423);
r = await call("POST", "/api/siswa/masuk", { ...S, pin: "4821" }); assert.equal(r.json.error, "terkunci");

/* progres: tanpa token ditolak, dengan token tersimpan */
const auth = { authorization: "Bearer " + tok1 };
r = await call("GET", "/api/progres?mapel=englishlms_x_sman4ternate_sej_v1"); assert.equal(r.status, 401);
r = await call("GET", "/api/progres?mapel=englishlms_x_sman4ternate_sej_v1", null, auth); assert.deepEqual(r.json, { state: null, updatedAt: 0 });
r = await call("PUT", "/api/progres", { mapel: "englishlms_x_sman4ternate_sej_v1", state: { quiz: { "fo-1": 80 } } }, auth);
assert.equal(r.status, 200); assert.ok(r.json.updatedAt > 0);
r = await call("GET", "/api/progres?mapel=englishlms_x_sman4ternate_sej_v1", null, auth); assert.equal(r.json.state.quiz["fo-1"], 80);
r = await call("PUT", "/api/progres", { mapel: "../etc", state: {} }, auth); assert.equal(r.status, 400);
r = await call("PUT", "/api/progres", { mapel: "abc_def", state: { big: "x".repeat(410 * 1024) } }, auth); assert.equal(r.status, 413);

/* reset oleh guru: kode salah ditolak, kode benar menghapus PIN dan membatalkan token lama */
r = await call("POST", "/api/siswa/reset", { ...S, kode: "salah" }); assert.equal(r.status, 403);
r = await call("POST", "/api/siswa/reset", { ...S, kode: "lmsd01" }); assert.deepEqual(r.json, { ok: true, dihapus: 1 });
r = await call("GET", "/api/progres?mapel=englishlms_x_sman4ternate_sej_v1", null, auth); assert.equal(r.status, 401);
r = await call("POST", "/api/siswa/masuk", { ...S, pin: "9999" }); assert.equal(r.json.baru, true);
r = await call("GET", "/api/progres?mapel=englishlms_x_sman4ternate_sej_v1", null, { authorization: "Bearer " + r.json.token });
assert.equal(r.json.state.quiz["fo-1"], 80); /* progres tetap ada setelah PIN direset */

console.log("SISWA OK — PIN, kunci, reset guru, dan progres berjalan benar");
