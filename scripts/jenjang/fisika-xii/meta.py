NAMA = "Fisika"

ELEMENTS = {
 "1": {"name": "Rangkaian Listrik", "id": "Arus, Tegangan & Energi Listrik", "key": "e1", "icon": "💡",
       "cp": "Murid mampu mengevaluasi rangkaian listrik dalam pemanfaatannya dalam kehidupan sehari-hari."},
 "2": {"name": "Listrik & Magnet", "id": "Medan, Induksi & Gelombang EM", "key": "e2", "icon": "🧲",
       "cp": "Murid mampu menganalisis fenomena elektromagnetik dan pemanfaatannya dalam teknologi sehari-hari."},
 "3": {"name": "Fisika Modern & Digital", "id": "Relativitas, Kuantum, Inti & Digital", "key": "e3", "icon": "⚛️",
       "cp": "Murid mampu menganalisis teori dasar fisika modern dan pengaruhnya terhadap perkembangan teknologi, serta menerapkan teori dasar digital dalam kehidupan sehari-hari."},
}

TP = {
 "F.1.1": {"t": "Menganalisis hubungan kuat arus, tegangan, dan hambatan dengan hukum Ohm.",
           "ev": "Murid mampu menghitung kuat arus dan muatan, memakai V = I × R, membaca grafik tegangan-arus, dan menjelaskan pengaruh panjang, luas penampang, bahan, serta suhu pada hambatan.",
           "ex": "Dua baterai 1,5 V yang diseri pada lampu 6 Ω menghasilkan arus 3/6 = 0,5 A.", "lang": [["Hambatan jenis", "sifat bahan yang menunjukkan besarnya hambatan listrik bahan itu"], ["Beda potensial", "selisih energi listrik per satuan muatan antara dua titik"]],
           "act": ["Mengukur arus dan tegangan pada resistor", "Membuat grafik tegangan terhadap arus", "Membandingkan hambatan kabel"]},
 "F.1.2": {"t": "Mengevaluasi rangkaian seri, paralel, dan campuran pada alat sehari-hari.",
           "ev": "Murid mampu menghitung hambatan pengganti, arus, dan tegangan tiap komponen, memasang alat ukur dengan benar, serta memilih susunan yang sesuai kebutuhan.",
           "ex": "Dua lampu 6 Ω yang diparalel pada 12 V menarik arus total 4 A.", "lang": [["Amperemeter", "alat ukur kuat arus yang dipasang seri"], ["Voltmeter", "alat ukur tegangan yang dipasang paralel"]],
           "act": ["Merangkai lampu seri dan paralel", "Mengukur arus dan tegangan tiap komponen", "Menyederhanakan rangkaian campuran"]},
 "F.1.3": {"t": "Menerapkan hukum I dan hukum II Kirchhoff pada rangkaian listrik.",
           "ev": "Murid mampu menentukan arus di titik cabang, menulis persamaan satu loop, dan menghitung tegangan jepit sumber yang memiliki hambatan dalam.",
           "ex": "Aki 12 V berhambatan dalam 0,2 Ω memiliki tegangan jepit 11 V saat mengalirkan 5 A.", "lang": [["Hambatan dalam", "hambatan di dalam baterai atau aki"], ["Gaya gerak listrik", "tegangan sumber saat tidak mengalirkan arus"]],
           "act": ["Mengukur arus di titik cabang", "Menulis persamaan loop", "Membandingkan baterai baru dan lama"]},
 "F.1.4": {"t": "Mengevaluasi pemakaian energi listrik serta menerapkan keselamatan listrik.",
           "ev": "Murid mampu menghitung daya, energi, dan biaya listrik, menilai beban terhadap batas MCB, serta menyusun rencana hemat dan aman.",
           "ex": "Alat 400 W yang dipakai 2 jam sehari memakai 24 kWh dalam 30 hari.", "lang": [["Kilowatt-jam", "satuan energi listrik yang sama dengan 3,6 juta joule"], ["Hubung singkat", "arus sangat besar karena jalur berhambatan sangat kecil"]],
           "act": ["Membaca label daya alat", "Menghitung energi dan biaya", "Menemukan risiko listrik di sekolah"]},
 "F.2.1": {"t": "Menganalisis gaya Coulomb, medan listrik, dan kapasitor pada fenomena listrik statis.",
           "ev": "Murid mampu memakai hukum Coulomb secara perbandingan, menghitung medan listrik dan muatan kapasitor, serta menjelaskan petir dan cara melindungi diri.",
           "ex": "Jika jarak dua muatan menjadi dua kali, gaya Coulomb menjadi seperempat.", "lang": [["Penangkal petir", "batang logam yang mengalirkan muatan petir ke tanah"], ["Kapasitas kapasitor", "kemampuan kapasitor menyimpan muatan setiap volt"]],
           "act": ["Menggosok benda dan mengamati interaksinya", "Menghitung gaya antarmuatan", "Menyusun panduan keselamatan petir"]},
 "F.2.2": {"t": "Menganalisis medan magnet di sekitar arus listrik dan gaya Lorentz.",
           "ev": "Murid mampu menentukan arah medan dengan kaidah tangan kanan, menghitung F = B × I × L × sin θ, dan menjelaskan kerja elektromagnet, motor, serta pengeras suara.",
           "ex": "Kawat 0,5 m berarus 4 A di medan 0,2 T mendapat gaya 0,4 N.", "lang": [["Kaidah tangan kanan", "cara menentukan arah medan magnet dari arah arus"], ["Motor listrik", "alat yang mengubah energi listrik menjadi energi gerak"]],
           "act": ["Mengamati kompas di dekat kabel", "Menguji kekuatan elektromagnet", "Membuat motor listrik sederhana"]},
 "F.2.3": {"t": "Menganalisis induksi elektromagnetik serta pemanfaatannya pada generator dan transformator.",
           "ev": "Murid mampu menghitung fluks dan gaya gerak listrik induksi, menjelaskan hukum Lenz, memakai perbandingan lilitan, serta menghitung efisiensi transformator.",
           "ex": "Trafo dengan 1.000 dan 50 lilitan mengubah 220 V menjadi 11 V.", "lang": [["Hukum Lenz", "arus induksi selalu melawan perubahan fluks penyebabnya"], ["Generator", "alat yang mengubah energi gerak menjadi energi listrik"]],
           "act": ["Menggerakkan magnet dalam kumparan", "Menghitung tegangan induksi", "Membandingkan tegangan kirim listrik"]},
 "F.2.4": {"t": "Menganalisis arus bolak-balik dan spektrum gelombang elektromagnetik.",
           "ev": "Murid mampu menghitung nilai efektif, impedansi, dan panjang gelombang, serta menilai manfaat dan risiko setiap gelombang elektromagnetik.",
           "ex": "Gelombang radio 100 MHz memiliki panjang gelombang 3 m.", "lang": [["Resonansi listrik", "keadaan saat reaktansi kumparan sama dengan reaktansi kapasitor"], ["Reaktansi", "hambatan kumparan atau kapasitor terhadap arus bolak-balik"]],
           "act": ["Membaca grafik tegangan bolak-balik", "Menghitung impedansi rangkaian", "Menempatkan alat pada spektrum"]},
 "F.3.1": {"t": "Menganalisis postulat dan akibat teori relativitas khusus.",
           "ev": "Murid mampu menjelaskan dua postulat, menghitung faktor γ, pemuaian waktu, dan kontraksi panjang, serta mengaitkannya dengan GPS dan E = m × c².",
           "ex": "Pada kelajuan 0,6c, 4 tahun di pesawat sama dengan 5 tahun di Bumi.", "lang": [["Kontraksi panjang", "memendeknya panjang benda yang bergerak searah geraknya"], ["Kerangka inersia", "kerangka acuan yang diam atau bergerak lurus beraturan"]],
           "act": ["Menghitung faktor relativitas", "Membaca data jam satelit", "Menulis cerita tentang pemuaian waktu"]},
 "F.3.2": {"t": "Menganalisis energi foton, efek fotolistrik, dan dualisme gelombang-partikel.",
           "ev": "Murid mampu menghitung energi foton, menentukan energi kinetik elektron, membedakan pengaruh warna dan terang cahaya, serta menjelaskan kerja panel surya.",
           "ex": "Cahaya 400 nm pada natrium menghasilkan elektron berenergi 3,1 − 2,3 = 0,8 eV.", "lang": [["Fungsi kerja", "energi minimum untuk melepaskan elektron dari permukaan logam"], ["Panel surya", "alat yang mengubah energi cahaya menjadi energi listrik"]],
           "act": ["Menghitung energi foton", "Mengolah data efek fotolistrik", "Menghitung kebutuhan panel surya"]},
 "F.3.3": {"t": "Menganalisis inti atom, peluruhan radioaktif, dan reaksi inti serta pemanfaatannya.",
           "ev": "Murid mampu melengkapi persamaan peluruhan, menghitung sisa zat dengan waktu paruh, menghitung energi dari defek massa, dan menerapkan perlindungan radiasi.",
           "ex": "Aktivitas teknesium-99m 800 MBq menjadi 100 MBq setelah 18 jam.", "lang": [["Radioisotop", "isotop yang intinya tidak stabil dan memancarkan radiasi"], ["Reaksi fisi", "pembelahan inti berat menjadi inti yang lebih ringan"]],
           "act": ["Meluruhkan koin sebagai model", "Menghitung sisa zat radioaktif", "Menilai manfaat dan risiko nuklir"]},
 "F.3.4": {"t": "Menerapkan teori dasar digital dalam merancang alat otomatis sederhana.",
           "ev": "Murid mampu mengubah biner ke desimal, melengkapi tabel kebenaran, memilih gerbang logika, dan merancang alat dengan sensor.",
           "ex": "Alarm dengan gerbang AND berbunyi hanya jika hujan deras dan air tinggi terjadi bersama.", "lang": [["Transistor", "komponen semikonduktor yang bekerja sebagai sakelar atau penguat"], ["Tabel kebenaran", "tabel keluaran gerbang logika untuk semua keadaan masukan"]],
           "act": ["Mengubah biner ke desimal", "Meniru gerbang logika dengan sakelar", "Merancang alat otomatis"]},
}

PANDUAN = {
 "sumber": "Panduan Mata Pelajaran Fisika (BSKAP, 2025) bagian Fase F, Contoh Penyusunan ATP Kelas XII",
 "lblPK": "Pemahaman Fisika",
 "cpPK": "Pada akhir Fase F, murid mengevaluasi rangkaian listrik; menganalisis fenomena elektromagnetik; menganalisis teori dasar fisika modern dan pengaruhnya terhadap perkembangan teknologi; serta menerapkan teori dasar digital dalam kehidupan sehari-hari.",
 "lblKP": "Keterampilan proses", "lblKPs": "Keterampilan proses",
 "cpKP": "Keterampilan proses menyatu dalam setiap unit: mengamati; mempertanyakan dan memprediksi; merencanakan dan melakukan penyelidikan; memproses, menganalisis data dan informasi; mengevaluasi dan refleksi; serta mengomunikasikan hasil.",
 "tp": [
  {"k": "ATP 5", "t": "Mengevaluasi rangkaian listrik dalam pemanfaatannya dalam kehidupan sehari-hari.", "lms": ["F.1.1", "F.1.2", "F.1.3", "F.1.4"], "unit": [1, 2, 3, 4]},
  {"k": "ATP 6", "t": "Menganalisis fenomena elektromagnetik dan pemanfaatannya dalam teknologi sehari-hari.", "lms": ["F.2.1", "F.2.2", "F.2.3", "F.2.4"], "unit": [5, 6, 7, 8]},
  {"k": "ATP 7", "t": "Menganalisis teori dasar Fisika modern dan pengaruhnya terhadap perkembangan teknologi.", "lms": ["F.3.1", "F.3.2", "F.3.3"], "unit": [9, 10, 11]},
  {"k": "ATP 8", "t": "Menerapkan teori dasar digital dalam kehidupan sehari-hari.", "lms": ["F.3.4"], "unit": [12]},
 ],
 "kp": [["Mengamati dan mempertanyakan", "mencatat gejala dan merumuskan hipotesis"], ["Menyelidiki dan menganalisis data", "mengukur, membuat grafik, dan menarik kesimpulan"], ["Mengevaluasi dan mengomunikasikan", "menilai ketidakpastian dan menyajikan hasil"]],
 "dpl": {"1": ["Penalaran Kritis", "Kolaborasi", "Komunikasi"], "2": ["Penalaran Kritis", "Kolaborasi", "Kreativitas"], "3": ["Penalaran Kritis", "Kemandirian", "Kolaborasi"],
         "4": ["Penalaran Kritis", "Kewargaan", "Kolaborasi"], "5": ["Penalaran Kritis", "Kesehatan", "Komunikasi"], "6": ["Penalaran Kritis", "Kreativitas", "Kolaborasi"],
         "7": ["Penalaran Kritis", "Kolaborasi", "Kemandirian"], "8": ["Penalaran Kritis", "Kesehatan", "Komunikasi"], "9": ["Penalaran Kritis", "Kemandirian", "Komunikasi"],
         "10": ["Penalaran Kritis", "Kewargaan", "Kreativitas"], "11": ["Penalaran Kritis", "Kesehatan", "Kewargaan"], "12": ["Kreativitas", "Kolaborasi", "Penalaran Kritis"]},
}

PENGAYAAN = {
 1: "Rancang sistem listrik aki 12 V untuk rumah kebun atau perahu. Daftar alat dan arusnya, gambar rangkaiannya, hitung tegangan jepit dan lama pemakaian, pilih kabel serta pengaman yang sesuai, lalu sajikan rancangan beserta perkiraan biayanya.",
 2: "Bandingkan dua pilihan pembangkit listrik untuk sebuah pulau kecil di Maluku Utara, misalnya panel surya dan diesel. Kumpulkan data biaya, emisi, dan keandalan dari sumber tepercaya, hitung kebutuhan energinya, lalu tulis rekomendasi yang mempertimbangkan warga dan lingkungan.",
}

RUB = [["Pemahaman konsep", ["Konsep tepat dan dijelaskan dengan hubungan sebab-akibat", "Konsep tepat", "Sebagian keliru", "Belum memahami"]],
       ["Perhitungan dan satuan", ["Langkah lengkap, hasil dan satuan benar", "Langkah benar, ada sedikit salah hitung", "Langkah kurang lengkap", "Tidak sesuai"]],
       ["Penyelidikan dan data", ["Data lengkap, variabel dikendalikan, dan pola dianalisis", "Data lengkap", "Data kurang lengkap", "Tidak ada data"]],
       ["Komunikasi ilmiah", ["Tabel, grafik, dan argumen jelas", "Cukup jelas", "Kurang jelas", "Sulit dipahami"]]]

BADGE = "Amati, ukur, buktikan!"
RNOTE = "Periksa satuannya, utamakan keselamatannya!"
FOOT = "Dari baterai sampai bit, fisika bekerja di sekitar kita."
PHR = [["Menjelaskan sebab", ["Karena hambatannya …, arusnya …", "Makin besar …, makin …"]], ["Membaca data", ["Grafik menunjukkan bahwa …", "Data ke-… menyimpang karena …"]],
       ["Menghitung", ["Diketahui …, ditanya …", "Dengan rumus …, diperoleh …"]], ["Menyimpulkan", ["Jadi, dalam kehidupan sehari-hari …", "Hasil ini masuk akal karena …"]]]

RPMCFG = {"nama": "Fisika", "fase": "Fisika Fase F", "kelas": "XII", "fh": "F",
 "kesiapan0": "Murid sudah mempelajari gerak dan gaya, fluida, gelombang, serta kalor di Kelas XI, tetapi masih perlu memperkuat kemampuan membaca gambar rangkaian, memakai alat ukur listrik, dan bekerja dengan bilangan berpangkat.",
 "gaya": "Sebagian murid lebih mudah belajar lewat merangkai dan mengukur, sebagian lewat gambar dan simulasi, dan sebagian lewat penalaran rumus.",
 "karakter": "Materi bersifat konseptual dan prosedural: murid merangkai, mengukur, menemukan hubungan antarbesaran, lalu menerapkannya pada listrik rumah, perahu, komunikasi, kesehatan, dan alat digital di sekitar Ternate.",
 "groups": [
  {"u": [1, 2, 3, 4], "situs": "laboratorium fisika, rumah, dan bengkel listrik terdekat", "lintas": "Matematika (persamaan linear), Ekonomi (biaya dan penghematan), dan Prakarya (rekayasa)."},
  {"u": [5, 6, 7, 8], "situs": "laboratorium fisika, pangkalan perahu, dan lingkungan sekolah", "lintas": "Geografi (cuaca dan petir), Biologi (pengaruh radiasi pada sel), dan Informatika (jaringan nirkabel)."},
  {"u": [9, 10, 11, 12], "situs": "laboratorium fisika, laboratorium komputer, dan puskesmas atau rumah sakit bila memungkinkan", "lintas": "Kimia (struktur atom), Biologi (kesehatan), Informatika (biner dan logika), dan Sejarah (perkembangan ilmu)."}],
 "metode": "percobaan, demonstrasi, simulasi, diskusi kelompok, pemecahan masalah, dan proyek karya.",
 "kemitraan": "murid bekerja berkelompok 3–4 orang; teknisi listrik, petugas radiologi, atau nelayan sebagai narasumber; guru Kimia dan Informatika sebagai mitra lintas mapel; orang tua mendampingi audit listrik di rumah.",
 "budaya": "jujur terhadap data, teliti mengukur, mengutamakan keselamatan listrik, saling membantu, dan berani mengajukan pertanyaan.",
 "menanya": "Menanya: kelompok merumuskan pertanyaan tentang hubungan antarbesaran dan menyusun hipotesis.",
 "selidik": "Mencoba: kelompok merangkai alat dengan sumber tegangan rendah, mengendalikan variabel, mengukur berulang, dan mencatat data dalam tabel.",
 "refl_isi": "konsep yang sudah dipahami, kesalahan pengukuran yang terjadi, dan rencana perbaikan",
 "obs": ["Partisipasi", "Kolaborasi", "Ketepatan konsep", "Ketelitian mengukur", "Komunikasi ilmiah"],
 "refl_murid": ["Gejala apa yang sekarang bisa saya jelaskan?", "Bagian hitungan atau percobaan mana yang masih sulit?", "Di mana saya melihat penerapan konsep ini di Ternate?"]}
