NAMA = "Ekonomi"

ELEMENTS = {
 "1": {"name": "Pendapatan Nasional", "id": "Pendapatan, Pertumbuhan & Kesejahteraan", "key": "e1", "icon": "📈",
       "cp": "Murid mampu menjelaskan konsep dasar ekonomi makro serta memahami pendapatan nasional dan pertumbuhan ekonomi serta kaitannya dengan kemiskinan, kesenjangan ekonomi, dan solusi untuk mengatasinya."},
 "2": {"name": "Digital & Kerja", "id": "Keuangan Digital & Ketenagakerjaan", "key": "e2", "icon": "📱",
       "cp": "Murid mampu mengidentifikasi permasalahan ekonomi dan keuangan yang terkait dengan literasi keuangan digital serta memahami ketenagakerjaan, masalahnya, dan solusi untuk mengatasinya."},
 "3": {"name": "Uang & Kebijakan", "id": "Uang, Inflasi, Moneter & Fiskal", "key": "e3", "icon": "🏦",
       "cp": "Murid mampu memahami uang dan peredarannya serta kaitannya dengan inflasi dan kebijakan moneter, juga kebijakan fiskal, fungsi anggaran negara dan daerah, dan perpajakan."},
}

TP = {
 "F.1.1": {"t": "Menjelaskan konsep dasar ekonomi makro terkait siklus aliran pendapatan serta interaksi antarpasar.",
           "ev": "Murid mampu menggambar aliran pendapatan dua sampai empat sektor, membedakan kebocoran dan suntikan, serta menjelaskan dampak gangguan di satu pasar pada pasar lain.",
           "ex": "Ekspor ikan memasukkan uang ke Ternate, jadi termasuk suntikan.", "lang": [["Kebocoran", "bagian pendapatan yang keluar dari putaran"], ["Suntikan", "pengeluaran yang masuk ke putaran"]],
           "act": ["Bermain putaran uang", "Menggambar bagan aliran", "Melacak dampak gangguan pasar"]},
 "F.1.2": {"t": "Memahami pendapatan nasional dengan tiga pendekatan perhitungan.",
           "ev": "Murid mampu menghitung nilai tambah, PDB pendekatan pengeluaran, PNB, dan pendapatan per kapita, serta menjelaskan keterbatasannya.",
           "ex": "C 600, I 200, G 150, X 100, M 80 menghasilkan PDB 970.", "lang": [["Nilai tambah", "nilai hasil dikurangi nilai bahan yang dibeli"], ["Per kapita", "rata-rata setiap penduduk"]],
           "act": ["Menghitung PDB pulau mini", "Membandingkan daerah", "Membaca data BPS"]},
 "F.1.3": {"t": "Memahami data pertumbuhan ekonomi Indonesia dan dampaknya terhadap kesejahteraan masyarakat.",
           "ev": "Murid mampu menghitung laju pertumbuhan, menjelaskan faktor dan teorinya, serta membedakan pertumbuhan dan pembangunan dengan data IPM.",
           "ex": "PDB riil dari 500 menjadi 550 berarti tumbuh 10%.", "lang": [["PDB riil", "PDB yang dihitung dengan harga tahun dasar"], ["IPM", "indeks umur panjang, pendidikan, dan hidup layak"]],
           "act": ["Membuat grafik pertumbuhan", "Mewawancarai warga", "Menilai pembangunan daerah"]},
 "F.1.4": {"t": "Menganalisis kemiskinan dan kesenjangan ekonomi serta solusi untuk mengatasinya.",
           "ev": "Murid mampu memakai garis kemiskinan, kurva Lorenz, dan indeks Gini, menjelaskan lingkaran kemiskinan, serta mengusulkan solusi jangka pendek dan panjang.",
           "ex": "Indeks Gini 0,25 lebih merata daripada 0,45.", "lang": [["Garis kemiskinan", "nilai kebutuhan minimum per orang per bulan"], ["Indeks Gini", "ukuran kesenjangan dari 0 sampai 1"]],
           "act": ["Menggambar kurva Lorenz", "Membaca data kemiskinan", "Merancang pemberdayaan"]},
 "F.2.1": {"t": "Mengidentifikasi permasalahan literasi keuangan digital.",
           "ev": "Murid mampu menjelaskan layanan keuangan digital, menghitung biaya pinjaman, mengenali penipuan, dan menyusun strategi mengelola keuangan digital.",
           "ex": "Diterima Rp800.000 dan dibayar Rp1,2 juta berarti biayanya Rp400.000.", "lang": [["OJK", "lembaga pengawas jasa keuangan"], ["OTP", "kode rahasia sekali pakai"]],
           "act": ["Memeriksa izin aplikasi", "Menghitung biaya pinjaman", "Membuka klinik keuangan"]},
 "F.2.2": {"t": "Memahami ketenagakerjaan, pengangguran, dan produktivitas berdasarkan sumber yang valid.",
           "ev": "Murid mampu mengelompokkan status kerja, menghitung TPAK dan TPT, menjelaskan jenis pengangguran, serta mengaitkannya dengan produktivitas.",
           "ex": "40 penganggur dari 800 angkatan kerja berarti TPT 5%.", "lang": [["Angkatan kerja", "penduduk usia kerja yang bekerja atau mencari kerja"], ["Produktivitas", "hasil kerja setiap pekerja"]],
           "act": ["Melakukan survei kerja", "Menghitung pengangguran", "Menyusun bursa kerja"]},
 "F.3.1": {"t": "Menjelaskan pengertian inflasi dan penyebabnya berdasarkan fenomena yang terjadi.",
           "ev": "Murid mampu menghitung laju inflasi dari IHK, membedakan penyebabnya, dan menilai dampaknya bagi berbagai kelompok.",
           "ex": "IHK dari 105 menjadi 108,15 berarti inflasi 3%.", "lang": [["IHK", "indeks harga konsumen"], ["Daya beli", "kemampuan uang membeli barang"]],
           "act": ["Memantau harga pasar", "Menghitung indeks harga", "Menganalisis penyebab"]},
 "F.3.2": {"t": "Menjelaskan konsep uang dan kaitannya terhadap inflasi.",
           "ev": "Murid mampu membedakan M1 dan M2, menjelaskan motif memegang uang, dan memakai rumus Fisher.",
           "ex": "M = 200, V = 5, T = 100, maka P = 10.", "lang": [["Uang kartal", "uang kertas dan logam"], ["Kecepatan uang", "berapa kali uang berpindah tangan"]],
           "act": ["Bermain lelang uang", "Menghitung dengan rumus Fisher", "Membuat komik hiperinflasi"]},
 "F.3.3": {"t": "Mengaitkan inflasi dengan kebijakan moneter yang diterapkan.",
           "ev": "Murid mampu memilih kebijakan kontraktif atau ekspansif, menjelaskan alatnya, dan meramalkan akibatnya.",
           "ex": "Saat inflasi tinggi, Bank Indonesia menaikkan BI-Rate.", "lang": [["Kontraktif", "mengurangi uang beredar"], ["Operasi pasar terbuka", "jual beli surat berharga oleh bank sentral"]],
           "act": ["Bermain peran dewan gubernur", "Membaca siaran pers BI", "Membuat siaran rupiah"]},
 "F.3.4": {"t": "Menjelaskan struktur APBN dan APBD beserta fungsi alokasi, distribusi, dan stabilisasi.",
           "ev": "Murid mampu membaca ringkasan anggaran, menghitung defisit atau surplus, dan menentukan fungsi setiap belanja.",
           "ex": "Pendapatan 900 dan belanja 1.000 berarti defisit 100.", "lang": [["Defisit", "belanja lebih besar daripada pendapatan"], ["PAD", "pendapatan asli daerah"]],
           "act": ["Menyusun APBD mini", "Membaca dokumen anggaran", "Membuat poster anggaran"]},
 "F.3.5": {"t": "Menjelaskan fungsi dan jenis pajak sebagai sumber penerimaan negara.",
           "ev": "Murid mampu membedakan jenis pajak, menjelaskan fungsinya, serta menghitung PPh, PPN, dan PBB sederhana.",
           "ex": "PKP Rp26 juta dengan tarif 5% menghasilkan pajak Rp1,3 juta.", "lang": [["PTKP", "penghasilan yang tidak dikenai pajak"], ["PKP", "penghasilan kena pajak"]],
           "act": ["Menghitung pajak", "Membaca slip gaji", "Menyuluh pedagang"]},
 "F.3.6": {"t": "Mengevaluasi efektivitas kebijakan fiskal dalam mengatasi permasalahan ekonomi nasional.",
           "ev": "Murid mampu membedakan kebijakan ekspansif dan kontraktif, menghitung efek pengganda, dan menilai kebijakan dari sasaran, waktu, biaya, dan dampaknya.",
           "ex": "MPC 0,8 menghasilkan pengganda 5.", "lang": [["Efek pengganda", "dampak yang lebih besar daripada belanja awal"], ["Salah sasaran", "bantuan diterima yang tidak berhak"]],
           "act": ["Menilai tiga kebijakan", "Menghitung pengganda", "Menulis naskah kebijakan"]},
}

PANDUAN = {
 "sumber": "Panduan Mata Pelajaran Ekonomi Fase F (BSKAP, 2025), Alur Tujuan Pembelajaran Kelas XI",
 "lblPK": "Pemahaman Konsep",
 "cpPK": "Pada akhir Fase F, murid menjelaskan konsep dasar ekonomi; mengidentifikasi permasalahan ekonomi dan keuangan termasuk literasi keuangan digital; memahami pendapatan nasional dan pertumbuhan ekonomi serta kaitannya dengan kemiskinan dan kesenjangan; ketenagakerjaan; uang, inflasi, dan kebijakan moneter; serta kebijakan fiskal, anggaran negara dan daerah, dan perpajakan.",
 "lblKP": "Keterampilan Proses", "lblKPs": "Keterampilan proses",
 "cpKP": "Keterampilan proses menyatu dalam setiap unit: mengamati masalah ekonomi di sekitar; mempertanyakan dan memprediksi; mengumpulkan, memvalidasi, dan menganalisis informasi; menarik kesimpulan dan memberikan solusi; mengomunikasikan; merefleksikan; dan merencanakan projek lanjutan.",
 "tp": [
  {"k": "ATP 1", "t": "Menjelaskan konsep dasar ekonomi makro terkait siklus aliran pendapatan serta interaksi antarpasar.", "lms": ["F.1.1"], "unit": [1]},
  {"k": "ATP 2–3", "t": "Memahami pendapatan nasional, pertumbuhan, dan pembangunan ekonomi beserta datanya serta kaitannya dengan kemiskinan dan kesenjangan ekonomi.", "lms": ["F.1.2", "F.1.3", "F.1.4"], "unit": [2, 3, 4]},
  {"k": "ATP 4", "t": "Mengidentifikasi permasalahan literasi keuangan digital.", "lms": ["F.2.1"], "unit": [5]},
  {"k": "ATP 5–7", "t": "Memahami ketenagakerjaan, mengumpulkan informasinya dari sumber valid, serta memahami penyebab pengangguran dan kaitannya dengan produktivitas.", "lms": ["F.2.2"], "unit": [6]},
  {"k": "ATP 8–10", "t": "Menjelaskan inflasi dan penyebabnya, konsep uang dan kaitannya terhadap inflasi, serta kebijakan moneter.", "lms": ["F.3.1", "F.3.2", "F.3.3"], "unit": [7, 8, 9]},
  {"k": "ATP 11–13", "t": "Menjelaskan struktur APBN dan APBD, fungsi dan jenis pajak, serta mengevaluasi efektivitas kebijakan fiskal.", "lms": ["F.3.4", "F.3.5", "F.3.6"], "unit": [10, 11, 12]},
 ],
 "kp": [["Mengamati dan mempertanyakan", "mencatat masalah ekonomi di sekitar dan menduga penyebabnya"], ["Mengumpulkan dan menganalisis data", "memakai sumber resmi, menghitung, dan membuat grafik"], ["Menyimpulkan dan mengomunikasikan", "memberi solusi berdasarkan data dan menyajikannya"]],
 "dpl": {"1": ["Penalaran Kritis", "Kolaborasi", "Komunikasi"], "2": ["Penalaran Kritis", "Kemandirian", "Komunikasi"], "3": ["Penalaran Kritis", "Kewargaan", "Komunikasi"],
         "4": ["Kewargaan", "Penalaran Kritis", "Kolaborasi"], "5": ["Penalaran Kritis", "Kemandirian", "Kolaborasi"], "6": ["Kolaborasi", "Kewargaan", "Penalaran Kritis"],
         "7": ["Penalaran Kritis", "Kolaborasi", "Komunikasi"], "8": ["Penalaran Kritis", "Kreativitas", "Kemandirian"], "9": ["Penalaran Kritis", "Komunikasi", "Kolaborasi"],
         "10": ["Kewargaan", "Penalaran Kritis", "Kolaborasi"], "11": ["Kewargaan", "Penalaran Kritis", "Kemandirian"], "12": ["Kewargaan", "Kreativitas", "Kolaborasi"]},
}

PENGAYAAN = {
 1: "Susun potret ekonomi satu kecamatan di Maluku Utara: sumber pendapatan utama, jumlah angkatan kerja, tingkat pengangguran, dan persentase penduduk miskin dari data BPS. Tulis dua masalah terbesar, jelaskan hubungan sebab-akibatnya, lalu usulkan satu program yang terukur.",
 2: "Bandingkan kebijakan moneter dan fiskal Indonesia pada dua masa yang berbeda, misalnya saat pandemi dan saat harga melonjak. Gambarkan data inflasi, suku bunga, dan defisit, jelaskan pilihan pemerintah dan Bank Indonesia, lalu nilai hasilnya dengan ukuran yang jelas.",
}

RUB = [["Pemahaman konsep", ["Konsep tepat dan dihubungkan dengan kejadian nyata", "Konsep tepat", "Sebagian keliru", "Belum memahami"]],
       ["Pengolahan data", ["Hitungan benar, sumber resmi, dan pola dijelaskan", "Hitungan benar dan sumbernya jelas", "Ada kesalahan hitung", "Tidak memakai data"]],
       ["Solusi dan alasan", ["Solusi realistis, terukur, dan didukung data", "Solusi realistis dengan alasan", "Solusi masih umum", "Tidak ada solusi"]],
       ["Komunikasi", ["Tabel, grafik, dan argumen jelas", "Cukup jelas", "Kurang jelas", "Sulit dipahami"]]]

BADGE = "Baca datanya, pahami ekonominya!"
RNOTE = "Cek sumbernya, hitung lagi!"
FOOT = "Ekonomi menjelaskan pilihan, dari dompet sampai negara."
PHR = [["Menjelaskan sebab", ["Harga naik karena …", "Jika … bertambah, maka …"]], ["Membaca data", ["Data BPS menunjukkan bahwa …", "Dibandingkan tahun lalu, …"]],
       ["Menghitung", ["Diketahui …, ditanya …", "Persentasenya adalah …"]], ["Mengusulkan solusi", ["Kebijakan yang tepat adalah … karena …", "Keberhasilannya diukur dengan …"]]]

RPMCFG = {"nama": "Ekonomi", "fase": "Ekonomi Fase F", "kelas": "XI", "fh": "F",
 "kesiapan0": "Murid sudah mempelajari kebutuhan, kelangkaan, sistem ekonomi, lembaga keuangan, dan pengelolaan keuangan pribadi di Kelas X, tetapi masih perlu memperkuat kemampuan membaca data, menghitung persentase, dan menjelaskan hubungan sebab-akibat ekonomi makro.",
 "gaya": "Sebagian murid lebih mudah belajar lewat permainan peran, sebagian lewat data dan grafik, dan sebagian lewat diskusi kasus.",
 "karakter": "Materi bersifat konseptual dan kontekstual: murid mengamati masalah ekonomi di sekitarnya, mengolah data resmi, menjelaskan sebab-akibatnya, lalu merancang solusi untuk Ternate dan Indonesia.",
 "groups": [
  {"u": [1, 2, 3, 4], "situs": "ruang kelas, pasar, dan lingkungan tempat tinggal", "lintas": "Geografi (sumber daya dan wilayah), Sosiologi (kesenjangan), serta Matematika (persentase dan grafik)."},
  {"u": [5, 6], "situs": "ruang kelas, laboratorium komputer, dan tempat kerja terdekat", "lintas": "Informatika (keamanan data), Sosiologi (dunia kerja), dan Bahasa Indonesia (wawancara)."},
  {"u": [7, 8, 9, 10, 11, 12], "situs": "ruang kelas, pasar, dan kantor pelayanan publik", "lintas": "PPKn (peran warga dan lembaga negara), Matematika (indeks dan persentase), serta Sejarah (hiperinflasi)."}],
 "metode": "studi kasus, permainan peran, diskusi kelompok, analisis data, pemecahan masalah, dan proyek.",
 "kemitraan": "murid bekerja berkelompok 3–5 orang; pedagang, pegawai bank, petugas pajak, atau petugas BPS sebagai narasumber; guru Matematika dan PPKn sebagai mitra lintas mapel; orang tua membagikan pengalaman mengatur keuangan.",
 "budaya": "jujur terhadap data, menyebutkan sumber, menghargai pendapat, peduli pada warga yang tertinggal, dan berani memberi usul.",
 "menanya": "Menanya: kelompok merumuskan pertanyaan tentang masalah ekonomi yang diamati dan menduga penyebabnya.",
 "selidik": "Mengumpulkan data: kelompok mencari data resmi, mewawancarai pelaku ekonomi, menghitung, dan membuat grafik.",
 "refl_isi": "konsep yang sudah dipahami, kesalahan membaca data, dan rencana perbaikan",
 "obs": ["Partisipasi", "Kolaborasi", "Ketepatan konsep", "Pengolahan data", "Komunikasi"],
 "refl_murid": ["Masalah ekonomi apa yang sekarang bisa saya jelaskan?", "Bagian hitungan atau data mana yang masih sulit?", "Apa yang akan saya ubah dalam keputusan ekonomi saya?"]}
