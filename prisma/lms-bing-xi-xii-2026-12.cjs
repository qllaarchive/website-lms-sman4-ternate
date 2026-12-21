/* Sekali jalan per jenjang: kartu LMS Bahasa Inggris Kelas XI dan XII.
   Kartu hanya ditambahkan bila berkas LMS jenjangnya sudah ada (public/mapel/bahasa-inggris-xi.html / -xii.html).
   Tiap jenjang ditandai SchoolProfile sendiri agar kartu yang nanti dihapus admin tidak muncul lagi.
   Hanya menambah, tidak mengubah atau menghapus data. Galat tidak menggagalkan build. */
const fs = require("fs");
const path = require("path");
const { PrismaClient } = require("@prisma/client");

(async () => {
  if (!process.env.DATABASE_URL) { console.log("lms-bing-xi-xii: DATABASE_URL kosong, dilewati."); return; }
  const prisma = new PrismaClient();
  try {
    for (const klass of ["XI", "XII"]) {
      const j = klass.toLowerCase(), mark = `lms-bing-${j}-2026-12`;
      if (!fs.existsSync(path.join(__dirname, "..", "public", "mapel", `bahasa-inggris-${j}.html`))) continue;
      if (await prisma.schoolProfile.findUnique({ where: { id: mark } })) continue;
      const id = `bahasa-inggris-${j}`, file = `mapel/bahasa-inggris.html?j=${klass}`;
      const ada = await prisma.lmsEntry.findFirst({ where: { OR: [{ id }, { file }] }, select: { id: true } });
      if (!ada) await prisma.lmsEntry.create({ data: { id, klass, name: "Bahasa Inggris", short: "B. Inggris", icon: "globe", color: "#0b7285", file, pub: true } });
      await prisma.schoolProfile.create({ data: { id: mark, name: `Penanda: kartu LMS Bahasa Inggris Kelas ${klass} sudah ditambahkan` } });
      console.log(`lms-bing-xi-xii: kartu Kelas ${klass} ${ada ? "sudah ada" : "ditambahkan"}.`);
    }
  } catch (err) {
    console.log("lms-bing-xi-xii: dilewati karena galat:", err.message);
  } finally { await prisma.$disconnect(); }
})();
