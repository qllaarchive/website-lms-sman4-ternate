/* Sekali jalan: kartu LMS Kelas XI dan XII untuk semua mapel (rangka, isi masih contoh Kelas X).
   File LMS sama dengan Kelas X; jenjang dibaca dari ?j=XI / ?j=XII sehingga nilai tersimpan terpisah.
   Ditandai SchoolProfile "lms-xi-xii-2026-12" agar kartu yang nanti dihapus admin tidak muncul lagi.
   Galat tidak menggagalkan build. */
const { PrismaClient } = require("@prisma/client");
const MARK = "lms-xi-xii-2026-12";
const MAPEL = [
  ["matematika",       "Matematika",             "Matematika",  "calculator", "#1f6fe5"],
  ["bahasa-indonesia", "Bahasa Indonesia",       "B. Indonesia","book-open",  "#c2410c"],
  ["fisika",           "Fisika",                 "Fisika",      "atom",       "#5f3dc4"],
  ["kimia",            "Kimia",                  "Kimia",       "flask",      "#e8590c"],
  ["biologi",          "Biologi",                "Biologi",     "dna",        "#2f9e44"],
  ["sejarah",          "Sejarah",                "Sejarah",     "scroll",     "#c92a2a"],
  ["geografi",         "Geografi",               "Geografi",    "map",        "#1971c2"],
  ["ekonomi",          "Ekonomi",                "Ekonomi",     "coins",      "#ca8a04"],
  ["sosiologi",        "Sosiologi",              "Sosiologi",   "users",      "#c2255c"],
  ["pkn",              "Pendidikan Pancasila",   "Pancasila",   "landmark",   "#9c36b5"],
  ["pendais",          "Pendidikan Agama Islam", "PAI",         "moon",       "#0f766e"],
  ["pjok",             "PJOK",                   "PJOK",        "activity",   "#0c8599"],
  ["informatika",      "Informatika",            "Informatika", "laptop",     "#364fc7"],
  ["prakarya",         "Prakarya (Pengolahan)",  "Prakarya",    "wrench",     "#9c6644"],
];
(async () => {
  if (!process.env.DATABASE_URL) { console.log("lms-xi-xii: DATABASE_URL kosong, dilewati."); return; }
  const prisma = new PrismaClient();
  try {
    if (await prisma.schoolProfile.findUnique({ where: { id: MARK } })) { console.log("lms-xi-xii: sudah pernah dijalankan."); return; }
    const semua = await prisma.lmsEntry.findMany({ select: { id: true, file: true } });
    const ada = new Set(semua.map((e) => e.file)), adaId = new Set(semua.map((e) => e.id));
    let n = 0;
    for (const klass of ["XI", "XII"]) {
      for (const [f, name, short, icon, color] of MAPEL) {
        const file = `mapel/${f}.html?j=${klass}`;
        const id = `${f}-${klass.toLowerCase()}`;
        if (ada.has(file) || adaId.has(id)) continue;
        await prisma.lmsEntry.create({ data: { id, klass, name, short, icon, color, file, pub: true } });
        n++;
      }
    }
    await prisma.schoolProfile.create({ data: { id: MARK, name: "Penanda: kartu LMS Kelas XI dan XII sudah ditambahkan" } });
    console.log("lms-xi-xii: ditambahkan " + n + " kartu.");
  } catch (err) {
    console.log("lms-xi-xii: dilewati karena galat:", err.message);
  } finally { await prisma.$disconnect(); }
})();
