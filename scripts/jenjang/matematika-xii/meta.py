NAMA = "Matematika"

ELEMENTS = {
 "1": {"name": "Analisis Data", "id": "Statistika Dua Variabel", "key": "e1", "icon": "📊",
       "cp": "Murid mampu melakukan proses penyelidikan statistika untuk mengidentifikasi dan menjelaskan asosiasi antara dua variabel kategorikal dan antara dua variabel numerikal, memperkirakan model linear terbaik (best fit) pada data numerikal, serta membedakan hubungan asosiasi dan sebab-akibat."},
 "2": {"name": "Kaidah Pencacahan", "id": "Permutasi & Kombinasi", "key": "e2", "icon": "🔢",
       "cp": "Murid mampu memahami konsep aturan perkalian, permutasi, dan kombinasi, serta menggunakannya untuk menyelesaikan masalah pencacahan dalam kehidupan sehari-hari."},
 "3": {"name": "Peluang", "id": "Peluang Kejadian Majemuk", "key": "e3", "icon": "🎲",
       "cp": "Murid mampu menjelaskan peluang dan menentukan frekuensi harapan dari kejadian majemuk, menyelidiki konsep kejadian saling bebas dan saling lepas serta menentukan peluangnya, serta memahami konsep peluang bersyarat dan kejadian yang saling bebas menggunakan konsep permutasi dan kombinasi."},
}

TP = {
 "F.1.1": {"t": "Melakukan penyelidikan statistika dan mengidentifikasi asosiasi antara dua variabel kategorikal dengan tabel dua arah.",
           "ev": "Murid mampu merumuskan pertanyaan statistik, menyusun tabel dua arah, menghitung persentase baris atau kolom, dan menjelaskan ada tidaknya asosiasi antara dua variabel kategorikal.",
           "ex": "Persentase siswa yang sarapan dan nilainya tuntas dibandingkan dengan yang tidak sarapan.", "lang": [["Variabel kategorikal", "variabel yang nilainya berupa kategori, misalnya ya atau tidak"], ["Tabel dua arah", "tabel yang memuat frekuensi gabungan dua variabel kategorikal"]],
           "act": ["Merumuskan pertanyaan statistik", "Mengumpulkan data angket", "Menyusun tabel dua arah dan persentase"]},
 "F.1.2": {"t": "Menyelidiki dan menjelaskan asosiasi dua variabel numerikal dengan diagram pencar.",
           "ev": "Murid mampu menggambar diagram pencar, menjelaskan arah (positif atau negatif), bentuk (linear atau tidak), dan kekuatan asosiasi, serta mengenali pencilan.",
           "ex": "Makin lama waktu belajar, nilai cenderung makin tinggi: asosiasi positif.", "lang": [["Diagram pencar", "grafik titik-titik pasangan data dua variabel numerikal"], ["Pencilan", "titik data yang jauh berbeda dari pola umum"]],
           "act": ["Mengukur dua variabel", "Menggambar diagram pencar", "Mendeskripsikan arah dan kekuatan"]},
 "F.1.3": {"t": "Memperkirakan model linear terbaik (best fit) pada data numerikal dan memakainya untuk prediksi.",
           "ev": "Murid mampu menarik garis kecocokan terbaik, menentukan persamaannya y = mx + c, menafsirkan kemiringan dan titik potong dalam konteks, serta membedakan interpolasi dan ekstrapolasi.",
           "ex": "Garis y = 5x + 50 berarti setiap tambahan 1 jam belajar diperkirakan menaikkan nilai 5 poin.", "lang": [["Garis kecocokan terbaik", "garis lurus yang paling mewakili pola titik pada diagram pencar"], ["Ekstrapolasi", "memperkirakan nilai di luar rentang data"]],
           "act": ["Menarik garis dengan penggaris", "Menghitung persamaan garis", "Memprediksi dan menilai prediksi"]},
 "F.1.4": {"t": "Membedakan hubungan asosiasi dan hubungan sebab-akibat.",
           "ev": "Murid mampu menjelaskan bahwa asosiasi tidak selalu berarti sebab-akibat, mengenali variabel ketiga (perancu), dan menilai klaim di media yang menyimpulkan sebab-akibat dari data asosiasi.",
           "ex": "Penjualan es krim dan kasus tenggelam sama-sama naik saat musim panas; penyebabnya cuaca panas, bukan es krim.", "lang": [["Asosiasi", "kecenderungan dua variabel berubah bersama"], ["Variabel perancu", "variabel ketiga yang memengaruhi kedua variabel"]],
           "act": ["Menganalisis berita data", "Mencari variabel perancu", "Merancang uji sebab-akibat sederhana"]},
 "F.2.1": {"t": "Menggunakan aturan perkalian dan notasi faktorial untuk mencacah kemungkinan.",
           "ev": "Murid mampu memakai aturan perkalian dan penjumlahan, diagram pohon, serta notasi faktorial n! untuk menghitung banyak susunan atau pilihan.",
           "ex": "3 pilihan baju dan 2 pilihan celana menghasilkan 3 × 2 = 6 pasang pakaian.", "lang": [["Aturan perkalian", "jika tahap pertama ada m cara dan tahap kedua n cara, seluruhnya m × n cara"], ["Faktorial", "n! = n × (n − 1) × … × 1"]],
           "act": ["Membuat diagram pohon", "Menghitung dengan aturan perkalian", "Memakai faktorial"]},
 "F.2.2": {"t": "Memahami dan menggunakan permutasi untuk susunan yang memperhatikan urutan.",
           "ev": "Murid mampu menghitung permutasi P(n, r) = n!/(n − r)!, permutasi dengan unsur sama, dan permutasi siklis, serta memilih rumus yang sesuai konteks.",
           "ex": "Memilih ketua, sekretaris, dan bendahara dari 10 siswa: P(10, 3) = 720 cara.", "lang": [["Permutasi", "susunan yang memperhatikan urutan"], ["Permutasi siklis", "susunan melingkar, (n − 1)!"]],
           "act": ["Menyusun pengurus kelas", "Menghitung susunan kata", "Duduk melingkar"]},
 "F.2.3": {"t": "Memahami dan menggunakan kombinasi untuk pemilihan yang tidak memperhatikan urutan.",
           "ev": "Murid mampu menghitung kombinasi C(n, r) = n!/(r!(n − r)!), membedakan kombinasi dari permutasi, dan memakai kombinasi pada pemilihan tim atau menu.",
           "ex": "Memilih 3 anggota tim dari 10 siswa: C(10, 3) = 120 cara.", "lang": [["Kombinasi", "pemilihan yang tidak memperhatikan urutan"], ["Segitiga Pascal", "susunan bilangan yang memuat nilai kombinasi"]],
           "act": ["Memilih tim lomba", "Membandingkan dengan permutasi", "Mengamati segitiga Pascal"]},
 "F.3.1": {"t": "Menentukan peluang kejadian dan frekuensi harapan.",
           "ev": "Murid mampu menentukan ruang sampel, peluang teoretis P(A) = n(A)/n(S), peluang komplemen, peluang empiris dari percobaan, dan frekuensi harapan Fh = n × P(A).",
           "ex": "Dua dadu dilempar 180 kali, frekuensi harapan jumlah mata 7 adalah 180 × 6/36 = 30 kali.", "lang": [["Ruang sampel", "himpunan semua hasil yang mungkin"], ["Frekuensi harapan", "banyak kejadian yang diharapkan muncul dari n percobaan"]],
           "act": ["Percobaan dadu dan koin", "Membandingkan peluang empiris dan teoretis", "Menghitung frekuensi harapan"]},
 "F.3.2": {"t": "Menentukan peluang gabungan kejadian dan kejadian saling lepas.",
           "ev": "Murid mampu menghitung P(A ∪ B) = P(A) + P(B) − P(A ∩ B), mengenali kejadian saling lepas (P(A ∩ B) = 0), dan memakai diagram Venn atau tabel.",
           "ex": "Mengambil satu kartu: kartu As atau kartu hati, P = 4/52 + 13/52 − 1/52 = 16/52.", "lang": [["Saling lepas", "dua kejadian yang tidak dapat terjadi bersamaan"], ["Gabungan kejadian", "kejadian A atau B terjadi"]],
           "act": ["Membuat diagram Venn", "Menghitung peluang gabungan", "Membedakan saling lepas dan tidak"]},
 "F.3.3": {"t": "Menyelidiki kejadian saling bebas dan menentukan peluangnya.",
           "ev": "Murid mampu menjelaskan kejadian saling bebas, memakai P(A ∩ B) = P(A) × P(B), dan membedakannya dari kejadian saling lepas.",
           "ex": "Melempar koin dan dadu: P(angka dan mata 6) = ½ × ⅙ = 1/12.", "lang": [["Saling bebas", "terjadinya satu kejadian tidak memengaruhi peluang kejadian lain"], ["Irisan kejadian", "kejadian A dan B terjadi bersamaan"]],
           "act": ["Percobaan dua alat acak", "Menguji kebebasan dengan data", "Membedakan bebas dan lepas"]},
 "F.3.4": {"t": "Memahami peluang bersyarat dan menggunakannya dengan tabel dua arah.",
           "ev": "Murid mampu menghitung P(A | B) = P(A ∩ B)/P(B), memakai tabel dua arah atau diagram pohon, serta menafsirkan peluang bersyarat dalam konteks.",
           "ex": "Dari 40 siswa perempuan, 12 ikut paduan suara, sehingga P(paduan suara | perempuan) = 12/40 = 0,3.", "lang": [["Peluang bersyarat", "peluang suatu kejadian jika kejadian lain sudah diketahui terjadi"], ["Diagram pohon", "diagram cabang untuk tahapan kejadian"]],
           "act": ["Membaca tabel dua arah", "Diagram pohon pengambilan tanpa pengembalian", "Menafsirkan hasil"]},
 "F.3.5": {"t": "Menyelesaikan masalah kontekstual peluang kejadian majemuk dengan permutasi dan kombinasi.",
           "ev": "Murid mampu menghitung peluang dengan memakai kombinasi atau permutasi untuk banyak kejadian dan ruang sampel, serta menilai keputusan berdasarkan peluang.",
           "ex": "Peluang terpilih 2 laki-laki dari 5 laki-laki dan 3 perempuan saat memilih 2 orang: C(5, 2)/C(8, 2) = 10/28.", "lang": [["Kejadian majemuk", "kejadian yang tersusun dari dua kejadian atau lebih"], ["Pengambilan tanpa pengembalian", "benda yang diambil tidak dikembalikan sebelum pengambilan berikutnya"]],
           "act": ["Merancang permainan adil", "Menghitung peluang dengan kombinasi", "Menyajikan analisis keputusan"]},
}

PANDUAN = {
 "sumber": "Panduan Mata Pelajaran Matematika (BSKAP, 2025) bagian Fase F, Contoh Rumusan ATP Kelas XII",
 "lblPK": "Capaian per elemen",
 "cpPK": "Pada akhir Fase F, murid melakukan proses penyelidikan statistika untuk mengidentifikasi dan menjelaskan asosiasi antara dua variabel kategorikal dan dua variabel numerikal, memperkirakan model linear terbaik, membedakan asosiasi dan sebab-akibat, menjelaskan peluang dan frekuensi harapan kejadian majemuk, menyelidiki kejadian saling bebas dan saling lepas, serta memahami peluang bersyarat menggunakan permutasi dan kombinasi.",
 "lblKP": "Kompetensi proses", "lblKPs": "Kompetensi proses",
 "cpKP": "Pembelajaran materi pada elemen konten diarahkan untuk mencapai kompetensi proses: penalaran dan pembuktian, pemecahan masalah, komunikasi, representasi, dan koneksi matematis.",
 "tp": [
  {"k": "ATP 11", "t": "Melakukan proses penyelidikan statistika untuk hubungan asosiasi antara dua variabel.", "lms": ["F.1.1", "F.1.2"], "unit": [1, 2]},
  {"k": "ATP 12", "t": "Mengidentifikasi dan menjelaskan asosiasi antara dua variabel kategorikal (kualitatif) dan antara dua variabel numerikal (kuantitatif).", "lms": ["F.1.1", "F.1.2"], "unit": [1, 2]},
  {"k": "ATP 13", "t": "Memperkirakan model linear terbaik (best fit) pada data numerikal (kuantitatif).", "lms": ["F.1.3"], "unit": [3]},
  {"k": "ATP 14", "t": "Membedakan hubungan asosiasi dan sebab-akibat.", "lms": ["F.1.4"], "unit": [4]},
  {"k": "ATP 15", "t": "Memahami konsep permutasi dan kombinasi.", "lms": ["F.2.1", "F.2.2", "F.2.3"], "unit": [5, 6, 7]},
  {"k": "ATP 16", "t": "Menyelesaikan masalah dengan menggunakan permutasi dan kombinasi.", "lms": ["F.2.2", "F.2.3"], "unit": [6, 7]},
  {"k": "ATP 17", "t": "Menentukan peluang dan frekuensi harapan kejadian majemuk.", "lms": ["F.3.1", "F.3.2"], "unit": [8, 9]},
  {"k": "ATP 18", "t": "Memahami konsep peluang bersyarat menggunakan konsep permutasi dan kombinasi.", "lms": ["F.3.4"], "unit": [11]},
  {"k": "ATP 19", "t": "Memahami konsep kejadian yang saling bebas menggunakan konsep permutasi dan kombinasi.", "lms": ["F.3.3"], "unit": [10]},
  {"k": "ATP 20", "t": "Menyelesaikan permasalahan kontekstual dengan menggunakan peluang kejadian majemuk.", "lms": ["F.3.5"], "unit": [12]},
 ],
 "kp": [["Penalaran dan pembuktian", "menilai klaim data dan menurunkan rumus pencacahan"], ["Pemecahan masalah", "menyelesaikan masalah nyata dengan data dan peluang"], ["Komunikasi dan representasi", "menyajikan tabel dua arah, diagram pencar, diagram pohon, dan diagram Venn"]],
 "dpl": {"1": ["Penalaran Kritis", "Kolaborasi", "Komunikasi"], "2": ["Penalaran Kritis", "Komunikasi", "Kemandirian"], "3": ["Penalaran Kritis", "Kreativitas", "Komunikasi"],
         "4": ["Penalaran Kritis", "Kewargaan", "Komunikasi"], "5": ["Penalaran Kritis", "Kreativitas", "Kemandirian"], "6": ["Penalaran Kritis", "Kolaborasi", "Komunikasi"],
         "7": ["Penalaran Kritis", "Kolaborasi", "Kemandirian"], "8": ["Penalaran Kritis", "Kemandirian", "Komunikasi"], "9": ["Penalaran Kritis", "Komunikasi", "Kolaborasi"],
         "10": ["Penalaran Kritis", "Kemandirian", "Komunikasi"], "11": ["Penalaran Kritis", "Kewargaan", "Komunikasi"], "12": ["Kreativitas", "Penalaran Kritis", "Kolaborasi"]},
}

PENGAYAAN = {
 1: "Lakukan penyelidikan statistika lengkap tentang dua variabel di sekolahmu (misalnya lama tidur dan nilai ulangan, atau jarak rumah dan waktu tempuh). Kumpulkan data minimal 30 responden, buat tabel dua arah atau diagram pencar, tentukan garis kecocokan terbaik, lalu tulis laporan yang membedakan asosiasi dan sebab-akibat serta menyebut variabel perancu yang mungkin.",
 2: "Rancang sebuah permainan peluang untuk bazar sekolah yang adil dan menarik. Hitung peluang setiap hadiah dengan permutasi atau kombinasi, tentukan frekuensi harapan pemenang untuk 200 pemain, uji dengan simulasi minimal 50 kali, lalu jelaskan mengapa permainanmu adil atau tidak.",
}

RUB = [["Pemahaman konsep", ["Konsep tepat dan dijelaskan dengan alasan", "Konsep tepat", "Sebagian keliru", "Belum memahami"]],
       ["Prosedur dan perhitungan", ["Langkah lengkap dan hasil benar", "Langkah benar, ada sedikit salah hitung", "Langkah kurang lengkap", "Tidak sesuai"]],
       ["Penalaran statistik dan peluang", ["Simpulan sesuai data dan konteks", "Simpulan cukup tepat", "Simpulan kurang tepat", "Tidak ada simpulan"]],
       ["Komunikasi matematis", ["Tabel, grafik, dan diagram jelas", "Cukup jelas", "Kurang jelas", "Sulit dipahami"]]]

BADGE = "Data jujur, peluang terukur!"
RNOTE = "Teliti mencacah, bijak menyimpulkan!"
FOOT = "Data membantu kita memutuskan dengan cermat, bukan dengan tebakan."
PHR = [["Menjelaskan data", ["Data menunjukkan bahwa …", "Asosiasinya positif karena …"]], ["Memprediksi", ["Berdasarkan garis, diperkirakan …", "Prediksi ini kurang andal karena …"]],
       ["Mencacah", ["Tahap pertama ada … cara", "Karena urutan (tidak) diperhatikan, …"]], ["Menafsirkan peluang", ["Peluangnya … artinya …", "Dari n percobaan, diharapkan …"]]]

RPMCFG = {"nama": "Matematika", "fase": "Matematika Fase F", "kelas": "XII", "fh": "F",
 "kesiapan0": "Murid sudah mempelajari statistika satu variabel, diagram pencar sederhana di Kelas X, serta fungsi linear, tetapi masih perlu berlatih menyusun tabel dua arah, menafsirkan asosiasi, mencacah dengan sistematis, dan menghitung peluang kejadian majemuk.",
 "gaya": "Sebagian murid lebih mudah belajar dengan percobaan nyata seperti melempar dadu dan koin, sebagian dengan tabel dan grafik, dan sebagian dengan menurunkan rumus secara simbolik.",
 "karakter": "Materi bersifat penyelidikan dan penalaran: murid mengumpulkan data nyata di sekolah, mencari pola hubungan dua variabel, mencacah kemungkinan, lalu memakai peluang untuk mengambil keputusan.",
 "groups": [
  {"u": [1, 2, 3, 4], "situs": "kelas, laboratorium komputer, dan lingkungan sekolah untuk survei", "lintas": "Sosiologi (survei sosial), Ekonomi (data pasar), Biologi (data kesehatan), dan Informatika (lembar kerja)."},
  {"u": [5, 6, 7], "situs": "kelas dan ruang OSIS untuk simulasi pemilihan pengurus", "lintas": "PPKn (pemilihan), Informatika (kata sandi dan kode), dan Seni Budaya (susunan formasi)."},
  {"u": [8, 9, 10, 11, 12], "situs": "kelas dan bazar sekolah untuk permainan peluang", "lintas": "Biologi (pewarisan sifat), Geografi (peluang cuaca), dan Ekonomi (risiko dan keputusan)."}],
 "metode": "penyelidikan statistika, percobaan peluang, penemuan terbimbing, diskusi kelompok, dan proyek analisis data.",
 "kemitraan": "murid bekerja berpasangan dan berkelompok 3–4 orang; guru BK atau tenaga kesehatan sebagai narasumber data; pengurus OSIS untuk simulasi pemilihan; orang tua sebagai responden survei yang tidak bersifat pribadi.",
 "budaya": "jujur dalam data, teliti mencacah, kritis terhadap klaim statistik, saling membantu, dan berani menjelaskan cara berpikir.",
 "menanya": "Menanya: kelompok menyusun pertanyaan statistik atau pertanyaan pencacahan yang dapat dijawab dengan data atau perhitungan.",
 "selidik": "Mencoba: kelompok mengumpulkan data, melakukan percobaan acak, atau menyimulasikan dengan lembar kerja, lalu membandingkan hasil.",
 "refl_isi": "konsep yang sudah dipahami, kesalahan memilih rumus yang sering terjadi, dan rencana latihan",
 "obs": ["Partisipasi", "Kolaborasi", "Ketepatan konsep", "Ketelitian menghitung", "Komunikasi matematis"],
 "refl_murid": ["Apa hubungan data atau aturan pencacahan yang saya temukan?", "Kapan saya keliru memilih permutasi atau kombinasi?", "Keputusan apa dalam hidup yang bisa dibantu dengan peluang?"]}
