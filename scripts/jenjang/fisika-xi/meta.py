NAMA = "Fisika"

ELEMENTS = {
 "1": {"name": "Gerak & Gaya", "id": "Mekanika & Rekayasa Struktur", "key": "e1", "icon": "🏗️",
       "cp": "Murid mampu menganalisis hubungan gerak dan gaya serta pemanfaatannya untuk menjelaskan fenomena alam, desain, atau rekayasa struktur."},
 "2": {"name": "Fluida", "id": "Fluida Statis & Dinamis", "key": "e2", "icon": "💧",
       "cp": "Murid mampu membuat karya yang menunjukkan penerapan hukum fluida dalam kehidupan sehari-hari."},
 "3": {"name": "Gelombang & Kalor", "id": "Gelombang, Kalor & Termodinamika", "key": "e3", "icon": "🌊",
       "cp": "Murid mampu menganalisis gejala gelombang dan penerapannya dalam kehidupan sehari-hari, serta menganalisis konsep kalor dan termodinamika serta penerapannya untuk mengidentifikasi fenomena perubahan iklim."},
}

TP = {
 "F.1.1": {"t": "Menganalisis hubungan gaya, massa, dan percepatan dengan hukum Newton tentang gerak.",
           "ev": "Murid mampu menggambar diagram gaya, menentukan resultan gaya, memakai ΣF = m × a, dan menjelaskan pasangan aksi-reaksi pada benda sehari-hari.",
           "ex": "Gerobak 60 kg didorong 150 N dengan gaya gesek 30 N, maka percepatannya (150 − 30)/60 = 2 m/s².", "lang": [["Resultan gaya", "jumlah vektor semua gaya yang bekerja pada benda"], ["Kelembaman", "sifat benda yang mempertahankan keadaan geraknya"]],
           "act": ["Menggambar diagram gaya", "Mengukur percepatan kereta dinamika", "Menganalisis gaya gesek"]},
 "F.1.2": {"t": "Menganalisis gaya gravitasi dan gerak benda langit atau satelit.",
           "ev": "Murid mampu memakai F = G × m1 × m2/r² secara perbandingan, menentukan percepatan gravitasi pada ketinggian tertentu, dan memakai hukum III Kepler.",
           "ex": "Pada jarak dua kali jari-jari Bumi dari pusat Bumi, percepatan gravitasi menjadi seperempatnya.", "lang": [["Medan gravitasi", "daerah di sekitar benda bermassa yang masih memengaruhi benda lain"], ["Periode orbit", "waktu satu kali mengelilingi pusat orbit"]],
           "act": ["Membandingkan gravitasi planet", "Membaca data orbit satelit", "Menghitung periode dengan hukum Kepler"]},
 "F.1.3": {"t": "Menerapkan konsep usaha dan hukum kekekalan energi mekanik pada gerak benda.",
           "ev": "Murid mampu menghitung usaha oleh gaya bersudut, memakai teorema usaha-energi, dan menghitung energi yang berubah menjadi panas akibat gesekan.",
           "ex": "Anak 40 kg meluncur dari ketinggian 3,2 m tanpa gesekan mencapai kelajuan √(2 × 10 × 3,2) = 8 m/s.", "lang": [["Energi mekanik", "jumlah energi kinetik dan energi potensial"], ["Teorema usaha-energi", "usaha total sama dengan perubahan energi kinetik"]],
           "act": ["Melacak perubahan energi pada lintasan", "Menghitung usaha gaya bersudut", "Menaksir energi yang hilang"]},
 "F.1.4": {"t": "Menganalisis momentum, impuls, dan tumbukan untuk merancang keselamatan.",
           "ev": "Murid mampu menghitung momentum dan impuls, menerapkan hukum kekekalan momentum pada tumbukan, serta menjelaskan cara memperkecil gaya benturan.",
           "ex": "Momentum 1.500 kg m/s yang dihentikan dalam 0,5 s membutuhkan gaya rata-rata 3.000 N.", "lang": [["Impuls", "hasil kali gaya dan selang waktu gaya bekerja"], ["Koefisien restitusi", "perbandingan kecepatan relatif sesudah dan sebelum tumbukan"]],
           "act": ["Mengamati tumbukan dua kereta", "Menghitung gaya benturan", "Menguji bahan peredam"]},
 "F.1.5": {"t": "Menganalisis dinamika rotasi dan kesetimbangan benda tegar.",
           "ev": "Murid mampu menghitung momen gaya, momen inersia, dan percepatan sudut, serta menerapkan syarat ΣF = 0 dan Στ = 0 pada struktur.",
           "ex": "Anak 30 kg yang duduk 2 m dari poros seimbang dengan orang dewasa 60 kg yang duduk 1 m dari poros.", "lang": [["Momen gaya", "ukuran kemampuan gaya memutar benda terhadap poros"], ["Momen inersia", "ukuran kelembaman benda terhadap gerak rotasi"]],
           "act": ["Menyeimbangkan jungkat-jungkit", "Menghitung momen gaya", "Mencari titik berat bidang"]},
 "F.1.6": {"t": "Menerapkan sifat elastisitas bahan dan hukum Hooke pada desain struktur.",
           "ev": "Murid mampu menentukan tetapan pegas dari grafik, menghitung tegangan, regangan, dan modulus Young, serta menganalisis susunan pegas seri dan paralel.",
           "ex": "Pegas yang memendek 2,5 cm karena beban 500 N memiliki tetapan 20.000 N/m.", "lang": [["Tegangan", "gaya per satuan luas penampang bahan"], ["Regangan", "perbandingan pertambahan panjang dan panjang awal"]],
           "act": ["Mengukur pertambahan panjang pegas", "Membuat grafik gaya terhadap pertambahan panjang", "Merancang struktur yang lentur dan kuat"]},
 "F.2.1": {"t": "Menerapkan konsep tekanan hidrostatis, hukum Pascal, dan hukum Archimedes.",
           "ev": "Murid mampu menghitung tekanan pada kedalaman tertentu, gaya pada dongkrak hidrolik, dan gaya apung, serta menjelaskan syarat mengapung, melayang, dan tenggelam.",
           "ex": "Pada kedalaman 10 m di air, tekanan total sekitar dua kali tekanan udara di permukaan.", "lang": [["Tekanan hidrostatis", "tekanan zat cair diam yang bertambah dengan kedalaman"], ["Gaya apung", "gaya ke atas oleh fluida sebesar berat fluida yang dipindahkan"]],
           "act": ["Mengukur tekanan dengan pipa U", "Membuat dongkrak hidrolik sederhana", "Menguji benda terapung dan tenggelam"]},
 "F.2.2": {"t": "Membuat karya yang menunjukkan penerapan asas kontinuitas dan hukum Bernoulli.",
           "ev": "Murid mampu menghitung debit dan kelajuan aliran, menjelaskan hubungan kelajuan dan tekanan, menghitung semburan dengan teorema Torricelli, dan membuat karya fluida.",
           "ex": "Jika luas penampang selang mengecil menjadi seperlima, kelajuan air menjadi lima kali.", "lang": [["Debit", "volume fluida yang mengalir setiap satuan waktu"], ["Venturimeter", "alat ukur kelajuan aliran dengan perbedaan tekanan"]],
           "act": ["Mengukur debit keran", "Mengamati semburan botol berlubang", "Merancang karya berbasis fluida"]},
 "F.3.1": {"t": "Menganalisis getaran harmonik dan besaran-besaran gelombang.",
           "ev": "Murid mampu menentukan periode, frekuensi, dan amplitudo getaran, menghitung cepat rambat v = λ × f, serta menjelaskan pemantulan, pembiasan, difraksi, dan interferensi.",
           "ex": "Ombak dengan panjang gelombang 12 m dan frekuensi 0,25 Hz merambat 3 m/s.", "lang": [["Panjang gelombang", "jarak dua titik sefase yang berdekatan"], ["Interferensi", "perpaduan dua gelombang yang bertemu"]],
           "act": ["Mengukur periode bandul", "Mengamati tangki riak", "Membaca grafik simpangan"]},
 "F.3.2": {"t": "Menerapkan konsep gelombang bunyi dalam teknologi dan kesehatan.",
           "ev": "Murid mampu menghitung kedalaman dengan sonar, frekuensi dawai dan pipa organa, taraf intensitas bunyi, serta menjelaskan efek Doppler.",
           "ex": "Pantulan sonar yang kembali setelah 0,2 s pada cepat rambat 1.500 m/s menunjukkan kedalaman 150 m.", "lang": [["Taraf intensitas", "ukuran kerasnya bunyi dalam desibel"], ["Efek Doppler", "perubahan frekuensi yang terdengar karena gerak sumber atau pendengar"]],
           "act": ["Mengukur kebisingan dengan ponsel", "Menghitung kedalaman laut", "Menyelidiki resonansi tabung"]},
 "F.3.3": {"t": "Menganalisis pengaruh kalor pada suhu dan wujud zat serta perpindahan kalor.",
           "ev": "Murid mampu menghitung kalor untuk menaikkan suhu dan mengubah wujud, menerapkan asas Black, dan menjelaskan konduksi, konveksi, serta radiasi.",
           "ex": "Campuran 200 g air 80 °C dan 100 g air 20 °C mencapai suhu akhir 60 °C.", "lang": [["Kalor jenis", "kalor untuk menaikkan suhu 1 kg zat sebesar 1 °C"], ["Kalor laten", "kalor untuk mengubah wujud zat tanpa mengubah suhu"]],
           "act": ["Mencampur air panas dan air dingin", "Membaca grafik pemanasan es", "Menguji bahan isolator"]},
 "F.3.4": {"t": "Menganalisis hukum termodinamika dan kaitannya dengan fenomena perubahan iklim.",
           "ev": "Murid mampu memakai persamaan gas ideal, menerapkan ΔU = Q − W, menghitung efisiensi mesin kalor, dan mengaitkan panas buangan serta emisi dengan pemanasan global.",
           "ex": "Mesin yang menyerap 1.000 J dan menghasilkan usaha 250 J memiliki efisiensi 25%.", "lang": [["Energi dalam", "jumlah energi gerak dan energi interaksi partikel penyusun zat"], ["Efisiensi mesin", "perbandingan usaha yang dihasilkan dan kalor yang diserap"]],
           "act": ["Membaca diagram tekanan-volume", "Membandingkan efisiensi pembangkit", "Menganalisis data suhu bumi"]},
}

PANDUAN = {
 "sumber": "Panduan Mata Pelajaran Fisika (BSKAP, 2025) bagian Fase F, Contoh Penyusunan ATP Kelas XI",
 "lblPK": "Pemahaman Fisika",
 "cpPK": "Pada akhir Fase F, murid menganalisis hubungan gerak dan gaya serta pemanfaatannya untuk menjelaskan fenomena alam, desain, atau rekayasa struktur; membuat karya yang menunjukkan penerapan hukum fluida; menganalisis gejala gelombang dan penerapannya; serta menganalisis konsep kalor dan termodinamika untuk mengidentifikasi fenomena perubahan iklim.",
 "lblKP": "Keterampilan proses", "lblKPs": "Keterampilan proses",
 "cpKP": "Keterampilan proses menyatu dalam setiap unit: mengamati; mempertanyakan dan memprediksi; merencanakan dan melakukan penyelidikan; memproses, menganalisis data dan informasi; mengevaluasi dan refleksi; serta mengomunikasikan hasil.",
 "tp": [
  {"k": "ATP 1", "t": "Menganalisis hubungan gerak dan gaya serta pemanfaatannya untuk menjelaskan fenomena alam, desain, atau rekayasa struktur.", "lms": ["F.1.1", "F.1.2", "F.1.3", "F.1.4", "F.1.5", "F.1.6"], "unit": [1, 2, 3, 4, 5, 6]},
  {"k": "ATP 2", "t": "Membuat karya yang menunjukkan penerapan hukum fluida dalam kehidupan sehari-hari.", "lms": ["F.2.1", "F.2.2"], "unit": [7, 8]},
  {"k": "ATP 3", "t": "Menerapkan gejala gelombang dalam kehidupan sehari-hari.", "lms": ["F.3.1", "F.3.2"], "unit": [9, 10]},
  {"k": "ATP 4", "t": "Menganalisis konsep kalor dan termodinamika serta penerapannya untuk mengidentifikasi fenomena perubahan iklim.", "lms": ["F.3.3", "F.3.4"], "unit": [11, 12]},
 ],
 "kp": [["Mengamati dan mempertanyakan", "mencatat gejala dan merumuskan hipotesis"], ["Menyelidiki dan menganalisis data", "mengukur, membuat grafik, dan menarik kesimpulan"], ["Mengevaluasi dan mengomunikasikan", "menilai ketidakpastian dan menyajikan hasil"]],
 "dpl": {"1": ["Penalaran Kritis", "Kolaborasi", "Komunikasi"], "2": ["Penalaran Kritis", "Kemandirian", "Komunikasi"], "3": ["Penalaran Kritis", "Kolaborasi", "Kemandirian"],
         "4": ["Penalaran Kritis", "Kreativitas", "Kesehatan"], "5": ["Penalaran Kritis", "Kolaborasi", "Kreativitas"], "6": ["Kreativitas", "Kolaborasi", "Penalaran Kritis"],
         "7": ["Penalaran Kritis", "Kolaborasi", "Komunikasi"], "8": ["Kreativitas", "Kolaborasi", "Penalaran Kritis"], "9": ["Penalaran Kritis", "Komunikasi", "Kolaborasi"],
         "10": ["Penalaran Kritis", "Kesehatan", "Komunikasi"], "11": ["Penalaran Kritis", "Kolaborasi", "Kemandirian"], "12": ["Penalaran Kritis", "Kewargaan", "Kreativitas"]},
}

PENGAYAAN = {
 1: "Rancang model jembatan gantung untuk kampung di lereng Gamalama. Tentukan letak beban, hitung momen gaya pada kedua tumpuan, pilih bahan tali berdasarkan modulus Young, lalu uji model dengan beban bertahap. Sajikan data uji, grafik lenturan, dan saran perbaikan.",
 2: "Selidiki potensi pembangkit listrik tenaga panas bumi di Maluku Utara. Hitung efisiensi maksimum mesin Carnot dari suhu uap dan suhu lingkungan yang kamu temukan di sumber tepercaya, bandingkan dengan pembangkit diesel, lalu tulis rekomendasi yang mempertimbangkan emisi dan masyarakat sekitar.",
}

RUB = [["Pemahaman konsep", ["Konsep tepat dan dijelaskan dengan hubungan sebab-akibat", "Konsep tepat", "Sebagian keliru", "Belum memahami"]],
       ["Perhitungan dan satuan", ["Langkah lengkap, hasil dan satuan benar", "Langkah benar, ada sedikit salah hitung", "Langkah kurang lengkap", "Tidak sesuai"]],
       ["Penyelidikan dan data", ["Data lengkap, variabel dikendalikan, dan pola dianalisis", "Data lengkap", "Data kurang lengkap", "Tidak ada data"]],
       ["Komunikasi ilmiah", ["Tabel, grafik, dan argumen jelas", "Cukup jelas", "Kurang jelas", "Sulit dipahami"]]]

BADGE = "Amati, ukur, buktikan!"
RNOTE = "Periksa satuannya, pahami maknanya!"
FOOT = "Fisika menjelaskan cara alam bekerja, dari ombak sampai mesin."
PHR = [["Menjelaskan sebab", ["Karena resultan gayanya …, benda akan …", "Makin besar …, makin …"]], ["Membaca data", ["Grafik menunjukkan bahwa …", "Data ke-… menyimpang karena …"]],
       ["Menghitung", ["Diketahui …, ditanya …", "Dengan rumus …, diperoleh …"]], ["Menyimpulkan", ["Jadi, dalam kehidupan sehari-hari …", "Hasil ini masuk akal karena …"]]]

RPMCFG = {"nama": "Fisika", "fase": "Fisika Fase F", "kelas": "XI", "fh": "F",
 "kesiapan0": "Murid sudah mempelajari pengukuran, vektor, gerak lurus, gerak parabola, serta usaha dan energi dasar di Kelas X, tetapi masih perlu memperkuat kemampuan menggambar diagram gaya, membaca grafik, dan memakai satuan secara konsisten.",
 "gaya": "Sebagian murid lebih mudah belajar lewat percobaan, sebagian lewat gambar dan grafik, dan sebagian lewat penalaran rumus.",
 "karakter": "Materi bersifat konseptual dan prosedural: murid mengamati gejala, mengukur, menemukan hubungan antarbesaran, lalu menerapkannya pada desain, laut, cuaca, dan mesin di sekitar Ternate.",
 "groups": [
  {"u": [1, 2, 3, 4, 5, 6], "situs": "laboratorium fisika, lapangan sekolah, dan bengkel terdekat", "lintas": "Matematika (vektor dan grafik), PJOK (gerak dan keselamatan), dan Prakarya (rekayasa struktur)."},
  {"u": [7, 8], "situs": "laboratorium fisika, pelabuhan, dan pantai yang aman", "lintas": "Biologi (peredaran darah dan tekanan darah), Prakarya (karya fluida), dan Geografi (laut dan sungai)."},
  {"u": [9, 10, 11, 12], "situs": "laboratorium fisika, ruang musik, dan lingkungan sekolah", "lintas": "Geografi (cuaca dan iklim), Kimia (gas dan reaksi pembakaran), serta Seni Budaya (alat musik)."}],
 "metode": "percobaan, demonstrasi, simulasi, diskusi kelompok, pemecahan masalah, dan proyek karya.",
 "kemitraan": "murid bekerja berkelompok 3–4 orang; nelayan, teknisi bengkel, atau petugas pelabuhan sebagai narasumber; guru Biologi dan Geografi sebagai mitra lintas mapel; orang tua mendukung pengamatan di rumah.",
 "budaya": "jujur terhadap data, teliti mengukur, mengutamakan keselamatan kerja, saling membantu, dan berani mengajukan pertanyaan.",
 "menanya": "Menanya: kelompok merumuskan pertanyaan tentang hubungan antarbesaran dan menyusun hipotesis.",
 "selidik": "Mencoba: kelompok merangkai alat, mengendalikan variabel, mengukur berulang, dan mencatat data dalam tabel.",
 "refl_isi": "konsep yang sudah dipahami, kesalahan pengukuran yang terjadi, dan rencana perbaikan",
 "obs": ["Partisipasi", "Kolaborasi", "Ketepatan konsep", "Ketelitian mengukur", "Komunikasi ilmiah"],
 "refl_murid": ["Gejala apa yang sekarang bisa saya jelaskan?", "Bagian hitungan atau percobaan mana yang masih sulit?", "Di mana saya melihat penerapan konsep ini di Ternate?"]}
