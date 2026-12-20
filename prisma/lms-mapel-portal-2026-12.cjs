/* Sekali jalan: kartu B. Indonesia, KKA, dan Sejarah Kelas X tidak lagi membuka situs Netlify terpisah,
   tetapi LMS di dalam portal (mapel/*.html). Kartu Matematika Kelas X ditampilkan lagi.
   Kartu KKA Kelas XI dan XII ditambahkan. Ditandai SchoolProfile "lms-mapel-portal-2026-12". */
const { PrismaClient } = require("@prisma/client");
const MARK = "lms-mapel-portal-2026-12";
const PINDAH = [
  [/lms-bahasa-indonesia-x\.netlify\.app/i, "mapel/bahasa-indonesia.html"],
  [/lms-koding-ka-x\.netlify\.app/i, "mapel/kka.html"],
  [/lms-sejarah-x-2026\.netlify\.app/i, "mapel/sejarah.html"],
];
(async () => {
  if (!process.env.DATABASE_URL) { console.log("lms-mapel-portal: DATABASE_URL kosong, dilewati."); return; }
  const prisma = new PrismaClient();
  try {
    if (await prisma.schoolProfile.findUnique({ where: { id: MARK } })) { console.log("lms-mapel-portal: sudah pernah dijalankan."); return; }
    const semua = await prisma.lmsEntry.findMany({ select: { id: true, file: true, klass: true } });
    let n = 0;
    for (const e of semua) {
      const p = PINDAH.find(([re]) => re.test(e.file || ""));
      if (!p) continue;
      await prisma.lmsEntry.update({ where: { id: e.id }, data: { file: p[1] } });
      n++;
    }
    const files = new Set((await prisma.lmsEntry.findMany({ select: { file: true } })).map((e) => e.file));
    const ids = new Set(semua.map((e) => e.id));
    if (!files.has("mapel/kka.html") && !ids.has("kka"))
      await prisma.lmsEntry.create({ data: { id: "kka", klass: "X", name: "KKA", short: "KKA", icon: "laptop", color: "#012f7b", file: "mapel/kka.html", pub: true } });
    for (const klass of ["XI", "XII"]) {
      const id = "kka-" + klass.toLowerCase(), file = "mapel/kka.html?j=" + klass;
      if (!files.has(file) && !ids.has(id))
        await prisma.lmsEntry.create({ data: { id, klass, name: "KKA", short: "KKA", icon: "laptop", color: "#012f7b", file, pub: true } });
    }
    await prisma.lmsEntry.upsert({
      where: { id: "matematika-labmaya" },
      update: { pub: true, klass: "X", file: "mapel/matematika.html" },
      create: { id: "matematika-labmaya", klass: "X", name: "Matematika", short: "Matematika", icon: "calculator", color: "#1f6fe5", file: "mapel/matematika.html", pub: true },
    });
    await prisma.schoolProfile.create({ data: { id: MARK, name: "Penanda: kartu LMS dipindah ke portal (Des 2026)" } });
    console.log("lms-mapel-portal: " + n + " kartu dipindah ke portal, KKA XI/XII dan Matematika X siap.");
  } catch (err) {
    console.log("lms-mapel-portal: dilewati karena galat:", err.message);
  } finally { await prisma.$disconnect(); }
})();
