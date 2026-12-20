-- PIN siswa & progres belajar per mapel
CREATE TABLE "SiswaPin" (
    "id" TEXT NOT NULL,
    "kelas" TEXT NOT NULL,
    "nama" TEXT NOT NULL,
    "pinHash" TEXT NOT NULL,
    "gagal" INTEGER NOT NULL DEFAULT 0,
    "kunciSampai" TIMESTAMP(3),
    "createdAt" TIMESTAMP(3) NOT NULL DEFAULT CURRENT_TIMESTAMP,
    "updatedAt" TIMESTAMP(3) NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT "SiswaPin_pkey" PRIMARY KEY ("id")
);
CREATE UNIQUE INDEX "SiswaPin_kelas_nama_key" ON "SiswaPin"("kelas", "nama");

CREATE TABLE "Progres" (
    "id" TEXT NOT NULL,
    "kelas" TEXT NOT NULL,
    "nama" TEXT NOT NULL,
    "mapel" TEXT NOT NULL,
    "state" JSONB NOT NULL,
    "updatedAt" TIMESTAMP(3) NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT "Progres_pkey" PRIMARY KEY ("id")
);
CREATE UNIQUE INDEX "Progres_kelas_nama_mapel_key" ON "Progres"("kelas", "nama", "mapel");
