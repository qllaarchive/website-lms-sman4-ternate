NAMA = "Matematika"

ELEMENTS = {
 "1": {"name": "Bilangan", "id": "Barisan, Deret & Keuangan", "key": "e1", "icon": "🔢",
       "cp": "Murid mampu menjelaskan barisan dan deret (aritmetika dan geometri), menerapkannya pada beragam masalah terutama masalah bunga tunggal dan majemuk, memodelkan pinjaman dan investasi dengan bunga majemuk dan anuitas, serta menyelidiki secara numerik atau grafis pengaruh setiap parameter (suku bunga, periode pembayaran) dalam model tersebut."},
 "2": {"name": "Aljabar dan Fungsi", "id": "Komposisi, Invers & Transformasi", "key": "e2", "icon": "🧮",
       "cp": "Murid mampu menentukan fungsi invers, komposisi fungsi, dan transformasi fungsi untuk memodelkan situasi dunia nyata menggunakan fungsi yang sesuai (linear, kuadrat, eksponensial)."},
 "3": {"name": "Geometri", "id": "Lingkaran", "key": "e3", "icon": "⭕",
       "cp": "Murid mampu menerapkan, mengidentifikasi, dan menjelaskan hubungan antara unsur-unsur lingkaran untuk menyelesaikan masalah."},
}

TP = {
 "F.1.1": {"t": "Menjelaskan barisan dan deret aritmetika serta menerapkannya pada masalah kontekstual.",
           "ev": "Murid mampu menentukan beda, suku ke-n (Un = a + (n − 1)b), dan jumlah n suku pertama (Sn = n/2 × (2a + (n − 1)b)), lalu memakainya untuk masalah tabungan, susunan kursi, atau produksi.",
           "ex": "Kursi di aula: baris pertama 20 kursi, setiap baris bertambah 2, maka baris ke-10 berisi 20 + 9 × 2 = 38 kursi.", "lang": [["Beda", "selisih tetap dua suku berurutan pada barisan aritmetika"], ["Deret", "jumlah suku-suku suatu barisan"]],
           "act": ["Menemukan pola bilangan", "Menurunkan rumus Un dan Sn", "Menyelesaikan masalah kontekstual"]},
 "F.1.2": {"t": "Menjelaskan barisan dan deret geometri serta menerapkannya pada masalah pertumbuhan dan peluruhan.",
           "ev": "Murid mampu menentukan rasio, suku ke-n (Un = a × rⁿ⁻¹), dan jumlah n suku pertama (Sn = a(rⁿ − 1)/(r − 1)), serta membedakan pertumbuhan aritmetika dan geometri.",
           "ex": "Bakteri membelah dua setiap jam: 1, 2, 4, 8, … sehingga pada jam ke-6 ada 2⁵ = 32 sel.", "lang": [["Rasio", "hasil bagi tetap dua suku berurutan pada barisan geometri"], ["Peluruhan", "penurunan dengan rasio antara 0 dan 1"]],
           "act": ["Mengamati pertumbuhan berlipat", "Menurunkan rumus Un dan Sn", "Membandingkan pola aritmetika dan geometri"]},
 "F.1.3": {"t": "Menerapkan konsep barisan pada bunga tunggal dan bunga majemuk.",
           "ev": "Murid mampu menghitung bunga tunggal (B = M × i × n) dan nilai akhir bunga majemuk (Mn = M(1 + i)ⁿ), serta menjelaskan mengapa bunga majemuk tumbuh lebih cepat.",
           "ex": "Tabungan Rp1.000.000 dengan bunga majemuk 10% per tahun menjadi Rp1.210.000 setelah 2 tahun.", "lang": [["Bunga tunggal", "bunga yang dihitung dari modal awal saja"], ["Bunga majemuk", "bunga yang dihitung dari modal ditambah bunga sebelumnya"]],
           "act": ["Membandingkan dua jenis tabungan", "Menyusun tabel pertumbuhan modal", "Membuat grafik bunga"]},
 "F.1.4": {"t": "Memodelkan pinjaman dan investasi dengan anuitas serta menyelidiki pengaruh suku bunga dan periode.",
           "ev": "Murid mampu menghitung anuitas (A = M × i / (1 − (1 + i)⁻ⁿ)), menyusun tabel angsuran (bunga dan pokok), serta menjelaskan pengaruh perubahan suku bunga dan lama pinjaman terhadap angsuran dan total bunga.",
           "ex": "Angsuran tetap terdiri atas bunga yang makin kecil dan pelunasan pokok yang makin besar.", "lang": [["Anuitas", "pembayaran tetap per periode yang mencakup bunga dan angsuran pokok"], ["Angsuran pokok", "bagian anuitas yang mengurangi utang"]],
           "act": ["Membaca tabel angsuran", "Simulasi dengan lembar kerja", "Membandingkan pilihan pinjaman"]},
 "F.2.1": {"t": "Menentukan fungsi komposisi untuk memodelkan proses bertahap.",
           "ev": "Murid mampu menentukan (f ∘ g)(x) = f(g(x)) dan (g ∘ f)(x), menunjukkan bahwa komposisi umumnya tidak komutatif, serta memakainya untuk proses dua tahap seperti diskon lalu pajak.",
           "ex": "Diskon Rp10.000 lalu potongan 10% tidak sama hasilnya dengan potongan 10% lalu diskon Rp10.000.", "lang": [["Fungsi komposisi", "penggabungan dua fungsi secara berurutan"], ["Domain", "himpunan nilai masukan fungsi"]],
           "act": ["Mesin fungsi dua tahap", "Menghitung (f ∘ g)(x)", "Membandingkan urutan proses"]},
 "F.2.2": {"t": "Menentukan fungsi invers untuk membalik proses.",
           "ev": "Murid mampu menentukan invers fungsi linear dan fungsi sederhana lain, memeriksa bahwa f(f⁻¹(x)) = x, serta menafsirkan invers dalam konteks seperti konversi suhu dan tarif.",
           "ex": "Jika f(x) = 2x + 3, maka f⁻¹(x) = (x − 3)/2.", "lang": [["Fungsi invers", "fungsi yang membalik kerja fungsi asal"], ["Fungsi bijektif", "fungsi satu-satu dan pada yang memiliki invers"]],
           "act": ["Membalik mesin fungsi", "Menentukan f⁻¹(x)", "Memeriksa dengan komposisi"]},
 "F.2.3": {"t": "Menentukan transformasi fungsi (translasi dan refleksi) pada fungsi linear, kuadrat, dan eksponensial.",
           "ev": "Murid mampu menjelaskan pengaruh f(x) + k, f(x − h), −f(x), dan f(−x) terhadap grafik, serta menentukan persamaan fungsi hasil transformasi.",
           "ex": "Grafik y = x² digeser 3 satuan ke kanan menjadi y = (x − 3)².", "lang": [["Translasi", "pergeseran grafik tanpa mengubah bentuk"], ["Refleksi", "pencerminan grafik terhadap sumbu"]],
           "act": ["Menggeser grafik", "Mencerminkan grafik", "Menebak persamaan dari grafik"]},
 "F.2.4": {"t": "Menentukan dilatasi fungsi dan memodelkan situasi nyata dengan fungsi linear, kuadrat, atau eksponensial yang ditransformasi.",
           "ev": "Murid mampu menjelaskan pengaruh a·f(x) dan f(bx), memilih jenis fungsi yang sesuai data, dan menyusun model hasil transformasi untuk masalah nyata.",
           "ex": "Jika semua harga naik dua kali lipat, grafik biaya y = f(x) menjadi y = 2f(x).", "lang": [["Dilatasi", "peregangan atau penyusutan grafik"], ["Model matematika", "fungsi yang mewakili situasi nyata"]],
           "act": ["Meregangkan grafik", "Memilih model dari data", "Menguji model"]},
 "F.3.1": {"t": "Mengidentifikasi unsur-unsur lingkaran dan hubungannya.",
           "ev": "Murid mampu menunjukkan titik pusat, jari-jari, diameter, tali busur, busur, apotema, juring, dan tembereng, serta menggunakan hubungan d = 2r dan sifat apotema tegak lurus tali busur.",
           "ex": "Apotema tegak lurus tali busur dan membagi tali busur menjadi dua bagian sama panjang.", "lang": [["Tali busur", "ruas garis yang menghubungkan dua titik pada lingkaran"], ["Apotema", "jarak terpendek dari pusat ke tali busur"]],
           "act": ["Mengamati benda berbentuk lingkaran", "Melukis unsur lingkaran", "Menghitung dengan teorema Pythagoras"]},
 "F.3.2": {"t": "Menentukan besar sudut pusat dan sudut keliling.",
           "ev": "Murid mampu membuktikan dan memakai hubungan sudut keliling = ½ sudut pusat yang menghadap busur sama, sudut keliling yang menghadap diameter = 90°, dan sifat segi empat tali busur.",
           "ex": "Jika sudut pusat 100°, sudut keliling yang menghadap busur yang sama besarnya 50°.", "lang": [["Sudut pusat", "sudut yang titik sudutnya di pusat lingkaran"], ["Sudut keliling", "sudut yang titik sudutnya pada lingkaran"]],
           "act": ["Mengukur sudut dengan busur derajat", "Menemukan pola", "Membuktikan hubungan sudut"]},
 "F.3.3": {"t": "Menentukan sudut dalam, sudut luar, panjang busur, dan luas juring.",
           "ev": "Murid mampu menghitung sudut antara dua tali busur yang berpotongan di dalam atau di luar lingkaran, panjang busur (α/360° × 2πr), dan luas juring (α/360° × πr²).",
           "ex": "Juring 90° pada lingkaran berjari-jari 14 cm memiliki luas ¼ × 22/7 × 14² = 154 cm².", "lang": [["Busur", "bagian keliling lingkaran"], ["Juring", "daerah yang dibatasi dua jari-jari dan busur"]],
           "act": ["Menghitung busur roda", "Menghitung luas juring kue", "Menyelesaikan soal sudut"]},
 "F.3.4": {"t": "Menerapkan sifat garis singgung dan hubungan unsur lingkaran untuk menyelesaikan masalah nyata.",
           "ev": "Murid mampu memakai sifat garis singgung tegak lurus jari-jari, menghitung panjang garis singgung dari titik di luar lingkaran, dan menghitung panjang garis singgung persekutuan dua lingkaran.",
           "ex": "Jarak titik ke pusat 13 cm dan jari-jari 5 cm, maka panjang garis singgung √(13² − 5²) = 12 cm.", "lang": [["Garis singgung", "garis yang menyentuh lingkaran tepat di satu titik"], ["Garis singgung persekutuan", "garis yang menyinggung dua lingkaran"]],
           "act": ["Mengukur sabuk pada dua katrol", "Menghitung garis singgung", "Proyek desain berbasis lingkaran"]},
}

PANDUAN = {
 "sumber": "Panduan Mata Pelajaran Matematika (BSKAP, 2025) bagian Fase F, Contoh Rumusan ATP Kelas XI",
 "lblPK": "Capaian per elemen",
 "cpPK": "Pada akhir Fase F, murid menjelaskan barisan dan deret serta menerapkannya pada bunga tunggal, bunga majemuk, dan anuitas; menentukan fungsi invers, komposisi fungsi, dan transformasi fungsi untuk memodelkan situasi nyata; serta menerapkan hubungan unsur-unsur lingkaran untuk menyelesaikan masalah.",
 "lblKP": "Kompetensi proses", "lblKPs": "Kompetensi proses",
 "cpKP": "Pembelajaran materi pada elemen konten diarahkan untuk mencapai kompetensi proses: penalaran dan pembuktian, pemecahan masalah, komunikasi, representasi, dan koneksi matematis.",
 "tp": [
  {"k": "ATP 1", "t": "Memahami konsep barisan dan deret (aritmetika dan geometri).", "lms": ["F.1.1", "F.1.2"], "unit": [1, 2]},
  {"k": "ATP 2", "t": "Menyelesaikan masalah kontekstual dengan menggunakan konsep barisan dan deret (aritmetika dan geometri).", "lms": ["F.1.1", "F.1.2"], "unit": [1, 2]},
  {"k": "ATP 3", "t": "Memodelkan pinjaman dan investasi dengan bunga majemuk dan anuitas.", "lms": ["F.1.3", "F.1.4"], "unit": [3, 4]},
  {"k": "ATP 4", "t": "Menyelidiki (secara numerik atau grafis) pengaruh masing-masing parameter (suku bunga, periode pembayaran) dalam model pinjaman dan investasi.", "lms": ["F.1.4"], "unit": [4]},
  {"k": "ATP 5", "t": "Menentukan fungsi komposisi untuk memodelkan situasi dunia nyata menggunakan fungsi yang sesuai (linear, kuadrat, dan eksponensial).", "lms": ["F.2.1"], "unit": [5]},
  {"k": "ATP 6", "t": "Menentukan fungsi invers untuk memodelkan situasi dunia nyata menggunakan fungsi yang sesuai (linear, kuadrat, dan eksponensial).", "lms": ["F.2.2"], "unit": [6]},
  {"k": "ATP 7", "t": "Menentukan transformasi fungsi untuk memodelkan situasi dunia nyata menggunakan fungsi yang sesuai (linear, kuadrat, dan eksponensial).", "lms": ["F.2.3", "F.2.4"], "unit": [7, 8]},
  {"k": "ATP 8", "t": "Mengidentifikasi hubungan antara unsur-unsur lingkaran (sudut pusat, sudut keliling, sudut luar, sudut dalam, jari-jari, tali busur, panjang busur, dan garis singgung).", "lms": ["F.3.1"], "unit": [9]},
  {"k": "ATP 9", "t": "Menentukan besar sudut pusat, sudut keliling, sudut luar, dan sudut dalam.", "lms": ["F.3.2", "F.3.3"], "unit": [10, 11]},
  {"k": "ATP 10", "t": "Menerapkan hubungan antara unsur-unsur lingkaran untuk menyelesaikan masalah.", "lms": ["F.3.4"], "unit": [12]},
 ],
 "kp": [["Penalaran dan pembuktian", "menemukan pola dan membuktikan hubungan"], ["Pemecahan masalah", "memodelkan dan menyelesaikan masalah nyata"], ["Komunikasi dan representasi", "menyajikan solusi dengan tabel, grafik, dan simbol"]],
 "dpl": {"1": ["Penalaran Kritis", "Kemandirian", "Komunikasi"], "2": ["Penalaran Kritis", "Kreativitas", "Komunikasi"], "3": ["Penalaran Kritis", "Kemandirian", "Kewargaan"],
         "4": ["Penalaran Kritis", "Kemandirian", "Kewargaan"], "5": ["Penalaran Kritis", "Komunikasi", "Kolaborasi"], "6": ["Penalaran Kritis", "Komunikasi", "Kemandirian"],
         "7": ["Kreativitas", "Penalaran Kritis", "Komunikasi"], "8": ["Penalaran Kritis", "Kreativitas", "Kolaborasi"], "9": ["Penalaran Kritis", "Komunikasi", "Kolaborasi"],
         "10": ["Penalaran Kritis", "Kemandirian", "Komunikasi"], "11": ["Penalaran Kritis", "Kreativitas", "Kemandirian"], "12": ["Kreativitas", "Kolaborasi", "Penalaran Kritis"]},
}

PENGAYAAN = {
 1: "Rancang rencana tabungan pendidikan selama 5 tahun untuk kuliah setelah lulus. Bandingkan tiga pilihan: tabungan bertambah tetap setiap bulan (deret aritmetika), tabungan berbunga majemuk, dan deposito. Sajikan perhitungan dalam lembar kerja, grafik pertumbuhan, dan rekomendasi yang beralasan.",
 2: "Rancang logo atau motif kain tenun daerah yang tersusun dari lingkaran, busur, dan garis singgung. Hitung panjang busur, luas juring, dan panjang garis singgung yang dipakai, lalu jelaskan proses transformasi fungsi atau geometri yang membentuk motifmu.",
}

RUB = [["Pemahaman konsep", ["Konsep tepat dan dijelaskan dengan alasan", "Konsep tepat", "Sebagian keliru", "Belum memahami"]],
       ["Prosedur dan perhitungan", ["Langkah lengkap dan hasil benar", "Langkah benar, ada sedikit salah hitung", "Langkah kurang lengkap", "Tidak sesuai"]],
       ["Pemodelan dan penalaran", ["Model tepat dan ditafsirkan dalam konteks", "Model tepat", "Model kurang tepat", "Tidak ada model"]],
       ["Komunikasi matematis", ["Tabel, grafik, dan simbol jelas", "Cukup jelas", "Kurang jelas", "Sulit dipahami"]]]

BADGE = "Berpikir runtut, menghitung tepat!"
RNOTE = "Teliti hitungannya, pahami maknanya!"
FOOT = "Matematika adalah bahasa pola dan keputusan yang cermat."
PHR = [["Menjelaskan pola", ["Selisih tiap suku adalah …", "Rasio tiap suku adalah …"]], ["Menyusun model", ["Misalkan x adalah …", "Maka fungsi yang sesuai adalah …"]],
       ["Membuktikan", ["Karena …, maka …", "Terbukti bahwa …"]], ["Menafsirkan", ["Artinya, dalam konteks ini …", "Hasil ini masuk akal karena …"]]]

RPMCFG = {"nama": "Matematika", "fase": "Matematika Fase F", "kelas": "XI", "fh": "F",
 "kesiapan0": "Murid sudah mempelajari bilangan berpangkat, fungsi kuadrat dan eksponensial, trigonometri, serta statistika di Kelas X, tetapi masih perlu memperkuat kemampuan mengenali pola, menyusun model fungsi dari situasi nyata, dan menghitung dengan rumus bertingkat.",
 "gaya": "Sebagian murid lebih mudah belajar dengan benda konkret dan gambar, sebagian dengan tabel dan lembar kerja, dan sebagian dengan menalar rumus secara simbolik.",
 "karakter": "Materi bersifat konseptual dan prosedural: murid menemukan pola, menurunkan rumus, lalu menerapkannya pada masalah keuangan, perubahan grafik, dan bentuk lingkaran di sekitar Ternate.",
 "groups": [
  {"u": [1, 2, 3, 4], "situs": "kelas, laboratorium komputer, dan koperasi atau bank terdekat", "lintas": "Ekonomi (tabungan, pinjaman, dan investasi), Informatika (lembar kerja), dan Biologi (pertumbuhan bakteri)."},
  {"u": [5, 6, 7, 8], "situs": "kelas dan laboratorium komputer dengan aplikasi grafik", "lintas": "Fisika (konversi satuan dan gerak), Ekonomi (diskon dan pajak), dan Informatika (aplikasi grafik)."},
  {"u": [9, 10, 11, 12], "situs": "kelas, lapangan sekolah, dan bengkel atau pasar untuk mengamati benda melingkar", "lintas": "Seni Budaya (motif dan desain), Fisika (roda dan katrol), dan Prakarya (rancang bangun)."}],
 "metode": "eksplorasi pola, penemuan terbimbing, pemecahan masalah, diskusi kelompok, dan proyek pemodelan.",
 "kemitraan": "murid bekerja berpasangan dan berkelompok 3–4 orang; pegawai bank atau koperasi sebagai narasumber keuangan; perajin atau tukang sebagai narasumber benda melingkar; orang tua untuk data keuangan rumah tangga yang tidak bersifat pribadi.",
 "budaya": "teliti, jujur dalam data, gigih memecahkan masalah, saling membantu, dan berani menjelaskan cara berpikir.",
 "menanya": "Menanya: kelompok menyusun pertanyaan tentang pola, hubungan, dan alasan di balik rumus.",
 "selidik": "Mencoba: kelompok mengukur, menghitung, atau menyimulasikan dengan lembar kerja, lalu membandingkan hasil.",
 "refl_isi": "konsep yang sudah dipahami, langkah yang sering keliru, dan rencana latihan",
 "obs": ["Partisipasi", "Kolaborasi", "Ketepatan konsep", "Ketelitian menghitung", "Komunikasi matematis"],
 "refl_murid": ["Pola atau rumus apa yang saya temukan hari ini?", "Langkah mana yang masih membuat saya keliru?", "Di mana saya bisa memakai konsep ini dalam kehidupan sehari-hari?"]}
