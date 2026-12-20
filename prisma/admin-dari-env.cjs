/* Akun admin dari Environment Variables Vercel: ADMIN_USER dan ADMIN_PASS.
   Dijalankan setiap build: akun dibuat bila belum ada, kata sandinya diperbarui bila sudah ada.
   Untuk mengganti nama pengguna/kata sandi admin: ubah kedua variabel itu di Vercel lalu Redeploy.
   Kata sandi tidak pernah ditulis di repo; database hanya menyimpan hash argon2id.
   Galat tidak menggagalkan build. */
const { PrismaClient } = require("@prisma/client");

(async () => {
  const user = String(process.env.ADMIN_USER || "").trim();
  const pass = String(process.env.ADMIN_PASS || "");
  if (!user || !pass) return console.log("admin-dari-env: ADMIN_USER/ADMIN_PASS belum diisi, dilewati");
  if (user.length > 64 || pass.length < 8 || pass.length > 128) return console.log("admin-dari-env: ADMIN_USER maks 64 huruf, ADMIN_PASS 8-128 huruf; dilewati");
  const argon2 = require("argon2");
  const prisma = new PrismaClient();
  try {
    const passwordHash = await argon2.hash(pass, { type: argon2.argon2id });
    await prisma.user.upsert({ where: { username: user }, update: { passwordHash, role: "ADMIN" }, create: { username: user, passwordHash, role: "ADMIN" } });
    console.log("admin-dari-env: akun admin \"" + user + "\" siap");
  } finally {
    await prisma.$disconnect();
  }
})().catch((e) => console.error("admin-dari-env gagal (build tetap jalan):", e.message));
