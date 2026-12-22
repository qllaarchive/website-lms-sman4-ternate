NAMA = "Kimia"

ELEMENTS = {
 "1": {"name": "Struktur & Ikatan", "id": "Struktur Atom, Ikatan & Bentuk Molekul", "key": "e1", "icon": "⚛️",
       "cp": "Murid mampu menganalisis hubungan struktur atom dengan sistem periodik unsur serta membandingkan jenis ikatan kimia, kaitannya dengan bentuk molekul dan gaya intermolekuler dalam memprediksi sifat fisik materi."},
 "2": {"name": "Energi Reaksi", "id": "Energi dan Perubahan Entalpi", "key": "e2", "icon": "🔥",
       "cp": "Murid mampu mengaitkan perubahan entalpi standar dari suatu reaksi kimia dengan sumber energi yang ada di lingkungan sekitar."},
 "3": {"name": "Laju Reaksi", "id": "Laju dan Orde Reaksi", "key": "e3", "icon": "⏱️",
       "cp": "Murid mampu menganalisis faktor-faktor yang memengaruhi laju reaksi berdasarkan teori tumbukan."},
 "4": {"name": "Kesetimbangan", "id": "Kesetimbangan Gas, Asam Basa & Kelarutan", "key": "e4", "icon": "⚖️",
       "cp": "Murid mampu menganalisis kesetimbangan kimia dan penerapannya dalam kesetimbangan gas, asam basa, dan kelarutan."},
}

TP = {
 "F.1.1": {"t": "Menerapkan konsep struktur atom dan konfigurasi elektron untuk menentukan letak unsur.",
           "ev": "Murid mampu menulis konfigurasi elektron, menentukan elektron valensi, golongan, dan periode, serta menjelaskan warna nyala dengan perpindahan elektron.",
           "ex": "Natrium (nomor atom 11) memiliki konfigurasi 1s² 2s² 2p⁶ 3s¹, jadi terletak pada golongan IA periode 3.", "lang": [["Orbital", "daerah dengan kemungkinan terbesar menemukan elektron"], ["Elektron valensi", "elektron pada kulit terluar yang menentukan sifat kimia"]],
           "act": ["Mengamati uji nyala", "Menulis konfigurasi elektron", "Menentukan letak unsur"]},
 "F.1.2": {"t": "Menganalisis sifat keperiodikan unsur dari struktur atomnya.",
           "ev": "Murid mampu membaca grafik jari-jari atom, energi ionisasi, dan keelektronegatifan, menjelaskan polanya, serta meramalkan kereaktifan unsur.",
           "ex": "Kalium lebih reaktif daripada natrium karena energi ionisasinya lebih kecil, 419 kJ/mol dibanding 496 kJ/mol.", "lang": [["Energi ionisasi", "energi untuk melepaskan satu elektron dari atom gas"], ["Keelektronegatifan", "kemampuan atom menarik elektron ikatan"]],
           "act": ["Membuat grafik sifat unsur", "Membandingkan unsur segolongan", "Menjelaskan data yang menyimpang"]},
 "F.1.3": {"t": "Membandingkan ikatan ion, kovalen, dan logam serta sifat zat yang dihasilkannya.",
           "ev": "Murid mampu menggambarkan pembentukan ikatan dengan struktur Lewis, menentukan rumus senyawa ion, dan menjelaskan daya hantar serta titik leleh zat.",
           "ex": "Larutan garam menghantarkan listrik karena mengandung ion Na⁺ dan Cl⁻ yang bergerak bebas.", "lang": [["Ikatan ion", "gaya tarik ion positif dan ion negatif"], ["Ikatan kovalen", "pemakaian bersama pasangan elektron"]],
           "act": ["Menguji daya hantar zat", "Menggambar struktur Lewis", "Mengelompokkan bahan menurut ikatannya"]},
 "F.1.4": {"t": "Meramalkan bentuk dan kepolaran molekul dengan teori VSEPR.",
           "ev": "Murid mampu menghitung pasangan elektron ikatan dan bebas, menentukan bentuk dan sudut molekul, serta menjelaskan kelarutan dari kepolarannya.",
           "ex": "Air memiliki dua pasangan ikatan dan dua pasangan bebas sehingga berbentuk bengkok dengan sudut 104,5° dan bersifat polar.", "lang": [["VSEPR", "teori tolakan pasangan elektron kulit valensi"], ["Molekul polar", "molekul dengan sebaran elektron tidak merata"]],
           "act": ["Membuat model molekul", "Menentukan sudut ikatan", "Menguji kelarutan zat"]},
 "F.1.5": {"t": "Membandingkan interaksi antarpartikel untuk memprediksi sifat fisik zat.",
           "ev": "Murid mampu membedakan gaya London, dipol-dipol, dan ikatan hidrogen, mengurutkan titik didih, serta menjelaskan sifat khas air.",
           "ex": "Air mendidih pada 100 °C, sedangkan H₂S pada −60 °C, karena antarmolekul air terdapat ikatan hidrogen.", "lang": [["Ikatan hidrogen", "gaya tarik antara H yang terikat pada N, O, atau F dan pasangan bebas molekul lain"], ["Gaya London", "gaya tarik antarmolekul akibat dipol sesaat"]],
           "act": ["Membandingkan laju penguapan", "Membaca grafik titik didih", "Menjelaskan es yang mengapung"]},
 "F.2.1": {"t": "Menentukan perubahan entalpi standar reaksi dan penerapannya dalam kehidupan sehari-hari.",
           "ev": "Murid mampu membedakan reaksi eksoterm dan endoterm, menghitung ΔH dari kalorimeter, hukum Hess, entalpi pembentukan, dan energi ikatan, serta menilai bahan bakar.",
           "ex": "Pembakaran 16 g metana melepaskan 890 kJ, jadi setiap gram menghasilkan 55,6 kJ.", "lang": [["Eksoterm", "reaksi yang melepaskan panas ke lingkungan"], ["Hukum Hess", "ΔH hanya bergantung pada keadaan awal dan akhir"]],
           "act": ["Mengukur panas pembakaran", "Menghitung ΔH reaksi", "Membandingkan bahan bakar"]},
 "F.3.1": {"t": "Menganalisis faktor-faktor yang memengaruhi laju reaksi berdasarkan teori tumbukan.",
           "ev": "Murid mampu menjelaskan pengaruh konsentrasi, luas permukaan, suhu, dan katalis dengan teori tumbukan, serta menghitung laju rata-rata dari data.",
           "ex": "Jika laju menjadi dua kali setiap naik 10 °C, reaksi 40 menit pada 30 °C selesai dalam 10 menit pada 50 °C.", "lang": [["Energi aktivasi", "energi minimum agar tumbukan menghasilkan reaksi"], ["Katalis", "zat yang mempercepat reaksi dan terbentuk kembali di akhir"]],
           "act": ["Merancang percobaan dengan satu variabel", "Mengukur waktu reaksi", "Menjelaskan dengan teori tumbukan"]},
 "F.3.2": {"t": "Menentukan orde reaksi dan persamaan laju dari data percobaan.",
           "ev": "Murid mampu membandingkan dua percobaan untuk menentukan orde, menghitung tetapan laju, dan meramalkan laju pada konsentrasi lain.",
           "ex": "Konsentrasi A 2 kali membuat laju 4 kali, jadi reaksi berorde 2 terhadap A.", "lang": [["Orde reaksi", "pangkat konsentrasi dalam persamaan laju"], ["Tetapan laju", "bilangan pembanding yang bergantung pada suhu"]],
           "act": ["Membaca tabel laju awal", "Menghitung orde dan tetapan laju", "Membuat grafik laju"]},
 "F.4.1": {"t": "Menerapkan konsep kesetimbangan kimia dalam kesetimbangan gas.",
           "ev": "Murid mampu menjelaskan kesetimbangan dinamis, menghitung Kc, dan meramalkan arah pergeseran dengan asas Le Chatelier serta penerapannya di industri.",
           "ex": "Tekanan tinggi menggeser N₂ + 3H₂ ⇌ 2NH₃ ke kanan karena jumlah mol gasnya berkurang dari 4 menjadi 2.", "lang": [["Kesetimbangan dinamis", "laju maju sama dengan laju balik"], ["Asas Le Chatelier", "sistem setimbang bergeser melawan gangguan"]],
           "act": ["Mengamati simulasi kesetimbangan", "Menghitung Kc", "Meramalkan arah pergeseran"]},
 "F.4.2": {"t": "Menerapkan konsep kesetimbangan kimia dalam kesetimbangan asam basa.",
           "ev": "Murid mampu menentukan pasangan asam basa konjugasi, menghitung pH larutan kuat dan lemah, serta memakai indikator alami.",
           "ex": "HCl 0,01 M memiliki [H⁺] = 10⁻² M sehingga pH-nya 2.", "lang": [["pH", "ukuran keasaman, −log [H⁺]"], ["Basa konjugasi", "zat sisa setelah asam memberikan proton"]],
           "act": ["Membuat indikator alami", "Menghitung pH", "Mengurutkan keasaman bahan"]},
 "F.4.3": {"t": "Menganalisis titrasi, hidrolisis garam, dan larutan penyangga serta penerapannya.",
           "ev": "Murid mampu menghitung kadar asam dari titrasi, menentukan sifat larutan garam, menghitung pH penyangga, dan menjelaskan perannya dalam darah.",
           "ex": "20 mL NaOH 0,1 M menetralkan 10 mL cuka encer, jadi konsentrasi cuka itu 0,2 M.", "lang": [["Titrasi", "cara menentukan konsentrasi dengan larutan yang sudah diketahui"], ["Larutan penyangga", "larutan yang mempertahankan pH"]],
           "act": ["Menitrasi cuka", "Menguji pH larutan garam", "Menguji ketahanan pH penyangga"]},
 "F.4.4": {"t": "Menerapkan konsep kesetimbangan kimia dalam kesetimbangan kelarutan.",
           "ev": "Murid mampu menghitung kelarutan dan Ksp, membandingkan Q dan Ksp untuk meramalkan endapan, serta menjelaskan pengaruh ion senama dan penerapannya.",
           "ex": "Garam AB dengan Ksp 1 × 10⁻¹⁰ memiliki kelarutan 1 × 10⁻⁵ M.", "lang": [["Ksp", "hasil kali konsentrasi ion dalam larutan jenuh"], ["Ion senama", "ion yang sama dengan ion garam yang dilarutkan"]],
           "act": ["Menguji air sadah", "Menghitung kelarutan", "Meramalkan endapan"]},
}

PANDUAN = {
 "sumber": "Panduan Mata Pelajaran Kimia (BSKAP, 2025) bagian Fase F, Alur Tujuan Pembelajaran Kimia Kelas XI",
 "lblPK": "Pemahaman Kimia",
 "cpPK": "Pada akhir Fase F, murid menganalisis hubungan struktur atom dengan sistem periodik unsur; membandingkan jenis ikatan kimia serta kaitannya dengan bentuk molekul dan gaya intermolekuler; mengaitkan perubahan entalpi standar dengan sumber energi; menganalisis faktor-faktor yang memengaruhi laju reaksi; serta menganalisis kesetimbangan kimia dan penerapannya.",
 "lblKP": "Keterampilan proses", "lblKPs": "Keterampilan proses",
 "cpKP": "Keterampilan proses menyatu dalam setiap unit: mengamati; mempertanyakan dan memprediksi; merencanakan dan melakukan penyelidikan; memproses, menganalisis data dan informasi; mengevaluasi dan refleksi; serta mengomunikasikan hasil.",
 "tp": [
  {"k": "ATP 1", "t": "Menerapkan konsep struktur atom dan hubungannya dengan sistem periodik unsur.", "lms": ["F.1.1", "F.1.2"], "unit": [1, 2]},
  {"k": "ATP 2", "t": "Membandingkan jenis ikatan kimia serta kaitannya dengan bentuk molekul dan interaksi antar partikel dalam memprediksi sifat fisik materi.", "lms": ["F.1.3", "F.1.4", "F.1.5"], "unit": [3, 4, 5]},
  {"k": "ATP 3", "t": "Menentukan perubahan entalpi standar dari suatu reaksi kimia serta penerapannya dalam kehidupan sehari-hari.", "lms": ["F.2.1"], "unit": [6]},
  {"k": "ATP 4", "t": "Menganalisis faktor-faktor yang memengaruhi laju reaksi berdasarkan teori tumbukan.", "lms": ["F.3.1", "F.3.2"], "unit": [7, 8]},
  {"k": "ATP 5", "t": "Menerapkan konsep kesetimbangan kimia dalam kesetimbangan gas.", "lms": ["F.4.1"], "unit": [9]},
  {"k": "ATP 6", "t": "Menerapkan konsep kesetimbangan kimia dalam kesetimbangan asam basa.", "lms": ["F.4.2", "F.4.3"], "unit": [10, 11]},
  {"k": "ATP 7", "t": "Menerapkan konsep kesetimbangan kimia dalam kesetimbangan kelarutan.", "lms": ["F.4.4"], "unit": [12]},
 ],
 "kp": [["Mengamati dan mempertanyakan", "mencatat gejala dan merumuskan hipotesis"], ["Menyelidiki dan menganalisis data", "mengendalikan variabel, mengukur, dan membuat grafik"], ["Mengevaluasi dan mengomunikasikan", "menilai ketidakpastian dan menyajikan hasil"]],
 "dpl": {"1": ["Penalaran Kritis", "Kolaborasi", "Komunikasi"], "2": ["Penalaran Kritis", "Kemandirian", "Komunikasi"], "3": ["Penalaran Kritis", "Kolaborasi", "Komunikasi"],
         "4": ["Penalaran Kritis", "Kreativitas", "Kolaborasi"], "5": ["Penalaran Kritis", "Kolaborasi", "Kemandirian"], "6": ["Kreativitas", "Kolaborasi", "Penalaran Kritis"],
         "7": ["Penalaran Kritis", "Kolaborasi", "Kesehatan"], "8": ["Penalaran Kritis", "Kemandirian", "Komunikasi"], "9": ["Penalaran Kritis", "Komunikasi", "Kolaborasi"],
         "10": ["Penalaran Kritis", "Kreativitas", "Komunikasi"], "11": ["Penalaran Kritis", "Kesehatan", "Kolaborasi"], "12": ["Kreativitas", "Kewargaan", "Kolaborasi"]},
}

PENGAYAAN = {
 1: "Selidiki minyak atsiri cengkih atau pala dari Maluku Utara. Cari rumus senyawa utamanya, tentukan bentuk dan kepolaran molekulnya, jelaskan gaya antarmolekul dan titik didihnya, lalu hubungkan dengan cara penyulingan uap. Sajikan hasilnya dalam laporan dua halaman yang disertai gambar molekul.",
 2: "Selidiki pengasaman laut di perairan Maluku Utara. Hubungkan kenaikan karbon dioksida, kesetimbangan asam karbonat, penurunan pH, dan kelarutan CaCO₃ dengan keadaan terumbu karang. Pakai data dari sumber tepercaya, buat grafik, lalu tulis usulan tindakan untuk warga pesisir.",
}

RUB = [["Pemahaman konsep", ["Konsep tepat dan dijelaskan sampai tingkat partikel", "Konsep tepat", "Sebagian keliru", "Belum memahami"]],
       ["Perhitungan dan satuan", ["Langkah lengkap, hasil dan satuan benar", "Langkah benar, ada sedikit salah hitung", "Langkah kurang lengkap", "Tidak sesuai"]],
       ["Penyelidikan dan keselamatan", ["Data lengkap, variabel dikendalikan, dan bekerja aman", "Data lengkap dan bekerja aman", "Data kurang lengkap", "Tidak ada data"]],
       ["Komunikasi ilmiah", ["Tabel, grafik, dan argumen jelas", "Cukup jelas", "Kurang jelas", "Sulit dipahami"]]]

BADGE = "Amati, reaksikan, jelaskan!"
RNOTE = "Setarakan dulu, baru hitung!"
FOOT = "Kimia menjelaskan perubahan zat, dari dapur sampai laut."
PHR = [["Menjelaskan sebab", ["Pada tingkat partikel, … terjadi karena …", "Makin besar …, makin …"]], ["Membaca data", ["Grafik menunjukkan bahwa …", "Data ke-… menyimpang karena …"]],
       ["Menghitung", ["Diketahui …, ditanya …", "Dari persamaan reaksi, perbandingan molnya …"]], ["Menyimpulkan", ["Jadi, dalam kehidupan sehari-hari …", "Hasil ini masuk akal karena …"]]]

RPMCFG = {"nama": "Kimia", "fase": "Kimia Fase F", "kelas": "XI", "fh": "F",
 "kesiapan0": "Murid sudah mempelajari struktur atom dasar, tata nama senyawa, persamaan reaksi, konsep mol, dan stoikiometri di Kelas X, tetapi masih perlu memperkuat perhitungan mol, penulisan ion, dan kemampuan menjelaskan gejala sampai tingkat partikel.",
 "gaya": "Sebagian murid lebih mudah belajar lewat percobaan, sebagian lewat model dan gambar partikel, dan sebagian lewat latihan hitungan bertahap.",
 "karakter": "Materi bersifat konseptual dan prosedural: murid mengamati gejala, menjelaskannya dengan partikel, menuliskannya dengan lambang dan persamaan, lalu menerapkannya pada pangan, laut, kesehatan, dan energi di sekitar Ternate.",
 "groups": [
  {"u": [1, 2, 3, 4, 5], "situs": "laboratorium kimia dan ruang kelas dengan model molekul", "lintas": "Fisika (cahaya dan listrik), Biologi (molekul air dan membran), serta Prakarya (minyak atsiri)."},
  {"u": [6, 7, 8], "situs": "laboratorium kimia, pasar ikan, dan dapur sekolah", "lintas": "Fisika (kalor), Matematika (grafik dan perbandingan), serta Biologi (enzim)."},
  {"u": [9, 10, 11, 12], "situs": "laboratorium kimia, kebun sekolah, dan pesisir yang aman", "lintas": "Biologi (darah dan terumbu karang), Geografi (laut dan tanah), serta Matematika (logaritma)."}],
 "metode": "percobaan, demonstrasi, pemodelan partikel, diskusi kelompok, pemecahan masalah, dan proyek.",
 "kemitraan": "murid bekerja berkelompok 3–4 orang; pedagang ikan, petugas laboratorium, atau tenaga kesehatan sebagai narasumber; guru Biologi dan Fisika sebagai mitra lintas mapel; orang tua mendampingi pengamatan di rumah.",
 "budaya": "mengutamakan keselamatan kerja, jujur terhadap data, membuang limbah dengan benar, saling membantu, dan berani mengajukan pertanyaan.",
 "menanya": "Menanya: kelompok merumuskan pertanyaan tentang gejala yang diamati dan menyusun hipotesis pada tingkat partikel.",
 "selidik": "Mencoba: kelompok memakai alat pelindung, mengendalikan variabel, mencampur zat sesuai takaran, dan mencatat data dalam tabel.",
 "refl_isi": "konsep yang sudah dipahami, kesalahan percobaan yang terjadi, dan rencana perbaikan",
 "obs": ["Partisipasi", "Kolaborasi", "Ketepatan konsep", "Keselamatan kerja", "Komunikasi ilmiah"],
 "refl_murid": ["Gejala apa yang sekarang bisa saya jelaskan sampai tingkat partikel?", "Bagian hitungan atau percobaan mana yang masih sulit?", "Di mana saya melihat penerapan konsep ini di Ternate?"]}
