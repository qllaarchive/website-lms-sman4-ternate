NAMA = "Kimia"

ELEMENTS = {
 "1": {"name": "Sifat Larutan", "id": "Daya Hantar Listrik & Sifat Koligatif", "key": "e1", "icon": "💧",
       "cp": "Murid mampu menjelaskan daya hantar listrik dan sifat koligatif larutan serta penerapannya."},
 "2": {"name": "Elektrokimia", "id": "Redoks, Sel Volta & Elektrolisis", "key": "e2", "icon": "🔋",
       "cp": "Murid mampu menjelaskan sel elektrokimia dalam kehidupan sehari-hari dengan menerapkan konsep reaksi oksidasi-reduksi."},
 "3": {"name": "Senyawa Karbon", "id": "Hidrokarbon, Gugus Fungsi & Benzena", "key": "e3", "icon": "⬡",
       "cp": "Murid mampu menjelaskan senyawa karbon serta penerapannya dalam kehidupan sehari-hari."},
 "4": {"name": "Makromolekul", "id": "Makromolekul Pangan & Polimer", "key": "e4", "icon": "🔗",
       "cp": "Murid mampu menjelaskan makromolekul serta penerapannya dalam kehidupan sehari-hari."},
}

TP = {
 "F.1.1": {"t": "Menganalisis daya hantar listrik larutan elektrolit dan nonelektrolit.",
           "ev": "Murid mampu menguji daya hantar larutan, menggolongkan elektrolit kuat, lemah, dan nonelektrolit, serta menghitung derajat ionisasi.",
           "ex": "Dari 0,2 mol asam, 0,01 mol terionisasi, jadi α = 0,05 dan asam itu elektrolit lemah.", "lang": [["Elektrolit", "zat yang terurai menjadi ion dalam air"], ["Derajat ionisasi", "bagian zat yang terionisasi"]],
           "act": ["Menguji nyala lampu", "Menggolongkan larutan", "Menghitung derajat ionisasi"]},
 "F.1.2": {"t": "Menganalisis penurunan tekanan uap dan kenaikan titik didih larutan.",
           "ev": "Murid mampu menghitung molalitas dan fraksi mol, memakai hukum Raoult, menghitung ΔTb dengan faktor van't Hoff, dan menjelaskannya dengan jumlah partikel.",
           "ex": "Larutan NaCl 1 m memiliki ΔTb = 1 × 0,52 × 2 = 1,04 °C.", "lang": [["Molalitas", "mol zat terlarut per kilogram pelarut"], ["Faktor van't Hoff", "kelipatan jumlah partikel karena ionisasi"]],
           "act": ["Mengukur titik didih larutan", "Membuat grafik terhadap molalitas", "Membandingkan elektrolit dan nonelektrolit"]},
 "F.1.3": {"t": "Menganalisis penurunan titik beku dan tekanan osmotik serta penerapannya.",
           "ev": "Murid mampu menghitung ΔTf dan tekanan osmotik, meramalkan arah osmosis, serta menjelaskan es putar, infus, dan osmosis balik.",
           "ex": "Larutan garam 1 m membeku pada −3,72 °C.", "lang": [["Osmosis", "perpindahan pelarut melalui selaput dari larutan encer ke pekat"], ["Isotonik", "memiliki tekanan osmotik yang sama"]],
           "act": ["Membuat es krim dalam kantong", "Mengamati osmosis pada kentang", "Menghitung tekanan osmotik"]},
 "F.2.1": {"t": "Menerapkan konsep bilangan oksidasi untuk menyetarakan reaksi redoks.",
           "ev": "Murid mampu menentukan bilangan oksidasi, oksidator, dan reduktor, serta menyetarakan reaksi dengan setengah reaksi.",
           "ex": "Pada MnO₄⁻ → Mn²⁺, bilangan oksidasi Mn turun dari +7 ke +2 sehingga menerima 5 elektron.", "lang": [["Oksidator", "zat yang menerima elektron"], ["Reduktor", "zat yang memberikan elektron"]],
           "act": ["Menentukan bilangan oksidasi", "Menguji reduktor alami", "Menyetarakan reaksi"]},
 "F.2.2": {"t": "Menjelaskan cara kerja sel volta dan penerapannya pada baterai.",
           "ev": "Murid mampu menggambar sel volta, menghitung potensial sel standar, menentukan spontanitas, dan membandingkan jenis baterai.",
           "ex": "Sel Zn–Cu menghasilkan 0,34 − (−0,76) = 1,10 V.", "lang": [["Anode", "tempat oksidasi"], ["Katode", "tempat reduksi"]],
           "act": ["Membuat baterai buah", "Menghitung potensial sel", "Membandingkan baterai"]},
 "F.2.3": {"t": "Menganalisis korosi dan elektrolisis serta menghitung hasil elektrolisis.",
           "ev": "Murid mampu menjelaskan penyebab dan pencegahan korosi, menulis reaksi elektrolisis, dan menghitung massa endapan dengan hukum Faraday.",
           "ex": "Arus 2 A selama 965 s mengendapkan 2,16 g perak.", "lang": [["Korosi", "perusakan logam karena oksidasi"], ["Hukum Faraday", "massa endapan sebanding dengan muatan listrik"]],
           "act": ["Menguji pelindung karat", "Meramalkan hasil elektrolisis", "Menghitung massa lapisan"]},
 "F.3.1": {"t": "Menjelaskan kekhasan atom karbon dan sifat hidrokarbon serta minyak bumi.",
           "ev": "Murid mampu menulis rumus dan nama alkana, alkena, dan alkuna, menentukan isomer rantai, serta menjelaskan penyulingan minyak bumi dan pembakarannya.",
           "ex": "Alkana dengan lima atom C memiliki rumus C₅H₁₂ dan tiga isomer.", "lang": [["Hidrokarbon", "senyawa yang hanya terdiri atas C dan H"], ["Bilangan oktan", "ukuran ketahanan bensin terhadap ketukan mesin"]],
           "act": ["Menyusun model molekul", "Menamai hidrokarbon", "Membaca fraksi minyak bumi"]},
 "F.3.2": {"t": "Mengidentifikasi gugus fungsi, tata nama, dan isomer senyawa karbon.",
           "ev": "Murid mampu mengenali enam gugus fungsi, menamai senyawanya, menentukan isomer, dan mengaitkannya dengan sifat serta kegunaan.",
           "ex": "Etanol dan dimetil eter sama-sama C₂H₆O tetapi berbeda gugus fungsi, jadi keduanya isomer fungsi.", "lang": [["Gugus fungsi", "bagian molekul yang menentukan sifat khasnya"], ["Isomer", "rumus molekul sama, struktur berbeda"]],
           "act": ["Membaca label produk", "Menggambar isomer", "Membandingkan titik didih"]},
 "F.3.3": {"t": "Menganalisis reaksi senyawa karbon dan penerapannya.",
           "ev": "Murid mampu membedakan substitusi, adisi, eliminasi, oksidasi, esterifikasi, dan saponifikasi, serta menghitung jumlah hasil reaksi.",
           "ex": "Minyak + 3NaOH → 3 sabun + gliserol.", "lang": [["Esterifikasi", "asam karboksilat + alkohol menjadi ester + air"], ["Saponifikasi", "lemak + basa kuat menjadi sabun + gliserol"]],
           "act": ["Membuat sabun", "Menentukan jenis reaksi", "Menghitung rendemen"]},
 "F.3.4": {"t": "Menjelaskan struktur benzena dan turunannya serta manfaat dan bahayanya.",
           "ev": "Murid mampu menjelaskan resonansi benzena, menamai turunannya dengan orto, meta, dan para, serta menilai manfaat dan bahayanya.",
           "ex": "Benzena dengan gugus –OH bernama fenol.", "lang": [["Resonansi", "elektron ikatan yang tersebar merata"], ["Para", "kedudukan dua gugus pada karbon 1 dan 4"]],
           "act": ["Menyusun struktur turunan benzena", "Membaca label pengawet", "Menilai keamanan bahan"]},
 "F.4.1": {"t": "Menjelaskan struktur, uji, dan fungsi karbohidrat, protein, dan lemak.",
           "ev": "Murid mampu menjelaskan monomer dan ikatannya, menguji kandungan makanan, serta menghitung energi dari karbohidrat, protein, dan lemak.",
           "ex": "10 g lemak menghasilkan 90 kkal, sedangkan 10 g karbohidrat 40 kkal.", "lang": [["Ikatan peptida", "ikatan antara dua asam amino"], ["Denaturasi", "rusaknya bentuk protein"]],
           "act": ["Menguji makanan lokal", "Menghitung energi makanan", "Menyusun menu seimbang"]},
 "F.4.2": {"t": "Menjelaskan polimer serta merancang pengelolaan sampah plastik.",
           "ev": "Murid mampu membedakan polimerisasi adisi dan kondensasi, mengenali jenis plastik dan sifatnya, serta merancang aksi pengurangan sampah plastik.",
           "ex": "Polietena dengan Mr 28.000 tersusun atas 1.000 monomer etena.", "lang": [["Monomer", "molekul kecil penyusun polimer"], ["Termoplastik", "plastik yang melunak saat dipanaskan"]],
           "act": ["Mengaudit sampah plastik", "Membuat plastik pati", "Merancang aksi pengurangan"]},
}

PANDUAN = {
 "sumber": "Panduan Mata Pelajaran Kimia (BSKAP, 2025) bagian Fase F, Alur Tujuan Pembelajaran Kimia Kelas XII",
 "lblPK": "Pemahaman Kimia",
 "cpPK": "Pada akhir Fase F, murid menjelaskan daya hantar listrik dan sifat koligatif larutan; menjelaskan sel elektrokimia dalam kehidupan sehari-hari; serta menjelaskan senyawa karbon dan makromolekul.",
 "lblKP": "Keterampilan proses", "lblKPs": "Keterampilan proses",
 "cpKP": "Keterampilan proses menyatu dalam setiap unit: mengamati; mempertanyakan dan memprediksi; merencanakan dan melakukan penyelidikan; memproses, menganalisis data dan informasi; mengevaluasi dan refleksi; serta mengomunikasikan hasil.",
 "tp": [
  {"k": "ATP 8", "t": "Menganalisis daya hantar listrik dan sifat koligatif larutan serta penerapannya.", "lms": ["F.1.1", "F.1.2", "F.1.3"], "unit": [1, 2, 3]},
  {"k": "ATP 9", "t": "Menerapkan konsep reaksi oksidasi-reduksi dalam sel elektrokimia.", "lms": ["F.2.1", "F.2.2", "F.2.3"], "unit": [4, 5, 6]},
  {"k": "ATP 10", "t": "Menjelaskan senyawa karbon dan makromolekul serta penerapannya dalam kehidupan sehari-hari.", "lms": ["F.3.1", "F.3.2", "F.3.3", "F.3.4", "F.4.1", "F.4.2"], "unit": [7, 8, 9, 10, 11, 12]},
 ],
 "kp": [["Mengamati dan mempertanyakan", "mencatat gejala dan merumuskan hipotesis"], ["Menyelidiki dan menganalisis data", "mengendalikan variabel, mengukur, dan membuat grafik"], ["Mengevaluasi dan mengomunikasikan", "menilai ketidakpastian dan menyajikan hasil"]],
 "dpl": {"1": ["Penalaran Kritis", "Kesehatan", "Kolaborasi"], "2": ["Penalaran Kritis", "Kemandirian", "Komunikasi"], "3": ["Penalaran Kritis", "Kolaborasi", "Kesehatan"],
         "4": ["Penalaran Kritis", "Kolaborasi", "Komunikasi"], "5": ["Kreativitas", "Penalaran Kritis", "Kolaborasi"], "6": ["Kreativitas", "Kolaborasi", "Penalaran Kritis"],
         "7": ["Penalaran Kritis", "Komunikasi", "Kemandirian"], "8": ["Penalaran Kritis", "Komunikasi", "Kesehatan"], "9": ["Kreativitas", "Penalaran Kritis", "Kewargaan"],
         "10": ["Penalaran Kritis", "Kesehatan", "Komunikasi"], "11": ["Penalaran Kritis", "Kesehatan", "Kolaborasi"], "12": ["Kewargaan", "Kreativitas", "Kolaborasi"]},
}

PENGAYAAN = {
 1: "Rancang sistem air minum untuk kapal nelayan yang memakai osmosis balik dan listrik dari panel surya. Hitung tekanan osmotik air laut, tekanan pompa minimum, kebutuhan listrik, dan cara melindungi bagian logamnya dari korosi. Sajikan gambar rancangan, hitungan, dan perkiraan biayanya.",
 2: "Selidiki satu bahan alam Maluku Utara, misalnya sagu, kenari, cengkih, atau pala. Kenali senyawa karbon utamanya, gambarkan gugus fungsinya, jelaskan reaksi yang dapat mengubahnya menjadi produk bernilai, lalu susun usulan usaha kecil yang aman bagi lingkungan.",
}

RUB = [["Pemahaman konsep", ["Konsep tepat dan dijelaskan sampai tingkat partikel", "Konsep tepat", "Sebagian keliru", "Belum memahami"]],
       ["Perhitungan dan satuan", ["Langkah lengkap, hasil dan satuan benar", "Langkah benar, ada sedikit salah hitung", "Langkah kurang lengkap", "Tidak sesuai"]],
       ["Penyelidikan dan keselamatan", ["Data lengkap, variabel dikendalikan, dan bekerja aman", "Data lengkap dan bekerja aman", "Data kurang lengkap", "Tidak ada data"]],
       ["Komunikasi ilmiah", ["Tabel, grafik, dan argumen jelas", "Cukup jelas", "Kurang jelas", "Sulit dipahami"]]]

BADGE = "Amati, reaksikan, jelaskan!"
RNOTE = "Kenali partikelnya, pahami sifatnya!"
FOOT = "Kimia menjelaskan perubahan zat, dari baterai sampai plastik."
PHR = [["Menjelaskan sebab", ["Pada tingkat partikel, … terjadi karena …", "Makin besar …, makin …"]], ["Membaca data", ["Grafik menunjukkan bahwa …", "Data ke-… menyimpang karena …"]],
       ["Menghitung", ["Diketahui …, ditanya …", "Dari persamaan reaksi, perbandingan molnya …"]], ["Menyimpulkan", ["Jadi, dalam kehidupan sehari-hari …", "Hasil ini masuk akal karena …"]]]

RPMCFG = {"nama": "Kimia", "fase": "Kimia Fase F", "kelas": "XII", "fh": "F",
 "kesiapan0": "Murid sudah mempelajari ikatan kimia, gaya antarmolekul, termokimia, laju reaksi, dan kesetimbangan di Kelas XI, tetapi masih perlu memperkuat hitungan konsentrasi, penulisan ion, dan penggambaran struktur molekul.",
 "gaya": "Sebagian murid lebih mudah belajar lewat percobaan, sebagian lewat model dan gambar struktur, dan sebagian lewat latihan hitungan bertahap.",
 "karakter": "Materi bersifat konseptual dan prosedural: murid mengamati gejala, menjelaskannya dengan partikel, menuliskan reaksinya, lalu menerapkannya pada pangan, energi, kesehatan, dan lingkungan pesisir Ternate.",
 "groups": [
  {"u": [1, 2, 3], "situs": "laboratorium kimia, dapur sekolah, dan UKS", "lintas": "Biologi (sel dan cairan tubuh), Fisika (listrik dan kalor), serta PJOK (kesehatan)."},
  {"u": [4, 5, 6], "situs": "laboratorium kimia, bengkel, dan pelabuhan yang aman", "lintas": "Fisika (rangkaian listrik), Prakarya (pelapisan logam), dan Geografi (lingkungan pesisir)."},
  {"u": [7, 8, 9, 10, 11, 12], "situs": "laboratorium kimia, pasar, dan pantai yang aman", "lintas": "Biologi (gizi dan enzim), Prakarya (pengolahan pangan dan limbah), serta Ekonomi (usaha kecil)."}],
 "metode": "percobaan, demonstrasi, pemodelan molekul, diskusi kelompok, pemecahan masalah, dan proyek.",
 "kemitraan": "murid bekerja berkelompok 3–4 orang; petugas puskesmas, teknisi bengkel, atau pengelola bank sampah sebagai narasumber; guru Biologi dan Fisika sebagai mitra lintas mapel; orang tua mendampingi pengamatan di rumah.",
 "budaya": "mengutamakan keselamatan kerja, jujur terhadap data, membuang limbah dengan benar, saling membantu, dan berani mengajukan pertanyaan.",
 "menanya": "Menanya: kelompok merumuskan pertanyaan tentang gejala yang diamati dan menyusun hipotesis pada tingkat partikel.",
 "selidik": "Mencoba: kelompok memakai alat pelindung, mengendalikan variabel, mencampur zat sesuai takaran, dan mencatat data dalam tabel.",
 "refl_isi": "konsep yang sudah dipahami, kesalahan percobaan yang terjadi, dan rencana perbaikan",
 "obs": ["Partisipasi", "Kolaborasi", "Ketepatan konsep", "Keselamatan kerja", "Komunikasi ilmiah"],
 "refl_murid": ["Gejala apa yang sekarang bisa saya jelaskan sampai tingkat partikel?", "Bagian hitungan atau percobaan mana yang masih sulit?", "Di mana saya melihat penerapan konsep ini di Ternate?"]}
