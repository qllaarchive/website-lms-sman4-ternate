NAMA = "Informatika"

ELEMENTS = {
 "1": {"name": "Algoritma & Program", "id": "Struktur Data, Algoritma & Pemrograman", "key": "e1", "icon": "🧱",
       "cp": "Murid mampu merancang struktur data yang lebih kompleks dan abstrak, mengembangkan serta memelihara program dengan memperhatikan kualitasnya, menggunakan pustaka atau perangkat yang tersedia, dan menelusuri permasalahan jaringan komputer."},
 "2": {"name": "Literasi Digital", "id": "Keamanan, Hukum & Partisipasi Digital", "key": "e2", "icon": "🛡️",
       "cp": "Murid mampu memahami dan menerapkan keamanan lanjut jaringan kabel dan nirkabel, memahami hukum digital Indonesia, memanfaatkan lokapasar, perbankan digital, dan dompet digital secara aman, serta memahami teknologi digital dalam demokrasi."},
 "3": {"name": "Analisis Data & Karya", "id": "Mahadata, Prediksi & Konten Digital", "key": "e3", "icon": "📈",
       "cp": "Murid mampu mengolah data terbuka bervolume besar untuk keputusan dan prediksi, serta mengkreasi konten digital dengan peralatan dan metode yang bervariasi."},
}

TP = {
 "F.1.1": {"t": "Merancang solusi dengan struktur data tumpukan dan antrean.",
           "ev": "Murid mampu menelusuri operasi tumpukan dan antrean serta memilih struktur yang sesuai dengan masalah.",
           "ex": "Tombol urungkan memakai tumpukan, pencetak memakai antrean.", "lang": [["Push dan pop", "menaruh dan mengambil data teratas"], ["Antrean prioritas", "yang terpenting didahulukan"]],
           "act": ["Menelusuri operasi dengan kartu", "Memeriksa pasangan kurung", "Menyimulasikan antrean kantin"]},
 "F.1.2": {"t": "Memodelkan hubungan dengan graf dan pohon serta mencari rute terpendek.",
           "ev": "Murid mampu menggambar graf berbobot, menerapkan Dijkstra, dan membedakan pohon dari graf.",
           "ex": "Rute Tanjung–Bakau–Anggrek–Cempaka 8 jam, lebih cepat daripada 9 jam.", "lang": [["Simpul dan sisi", "titik dan garis pada graf"], ["Bobot", "nilai pada sisi"]],
           "act": ["Menggambar graf jalur kapal", "Mengisi tabel Dijkstra", "Merancang rute layanan"]},
 "F.1.3": {"t": "Mengembangkan program modular dengan fungsi dan pustaka yang tersedia.",
           "ev": "Murid mampu memecah program menjadi fungsi, memilih pustaka, serta memeriksa lisensi dan sumbernya.",
           "ex": "Program 300 baris menjadi 12 baris dengan pustaka.", "lang": [["Parameter", "masukan fungsi"], ["API", "antarmuka antarprogram"]],
           "act": ["Memecah program", "Membaca dokumentasi", "Membuat pustaka mini"]},
 "F.1.4": {"t": "Memelihara dan menyempurnakan program dengan memperhatikan kualitasnya.",
           "ev": "Murid mampu merapikan kode, menjalankan uji regresi, mencatat versi, dan meninjau kode teman.",
           "ex": "Kode 240 baris menjadi 90 baris dengan hasil yang sama.", "lang": [["Refaktorisasi", "merapikan tanpa mengubah hasil"], ["Kendali versi", "riwayat perubahan"]],
           "act": ["Menulis kasus uji", "Merapikan bertahap", "Meninjau kode sejawat"]},
 "F.1.5": {"t": "Mengonfigurasi TCP/IP, menelusuri gangguan jaringan, dan memilih layanan awan.",
           "ev": "Murid mampu membaca alamat IP, subnet mask, gateway, dan DNS serta menghitung ketersediaan layanan.",
           "ex": "Ketersediaan 99,9% berarti sekitar 8,8 jam mati setahun.", "lang": [["Gateway", "pintu keluar jaringan"], ["SaaS", "aplikasi awan siap pakai"]],
           "act": ["Memeriksa pengaturan jaringan", "Membetulkan konflik alamat", "Membandingkan layanan awan"]},
 "F.1.6": {"t": "Merancang program yang berinteraksi dengan perangkat atau simulasinya.",
           "ev": "Murid mampu menentukan sensor, aturan dua batas, aktuator, dan keadaan gagal yang aman.",
           "ex": "Pompa menyala di bawah 40% dan mati di atas 90%.", "lang": [["Sensor", "pembaca keadaan"], ["Aktuator", "pelaksana tindakan"]],
           "act": ["Mengukur masalah", "Menulis aturan", "Menguji keadaan gagal"]},
 "F.2.1": {"t": "Memahami dan menerapkan keamanan lanjut jaringan kabel dan nirkabel.",
           "ev": "Murid mampu menjelaskan enkripsi, tembok api, segmentasi, dan VPN serta merancang perlindungan berlapis.",
           "ex": "Jaringan tamu dipisahkan dari peladen nilai.", "lang": [["Enkripsi", "pengacakan data dengan kunci"], ["Segmentasi", "pemisahan jaringan"]],
           "act": ["Mengenali Wi-Fi tiruan", "Menyusun aturan akses", "Mengaudit dengan izin"]},
 "F.2.2": {"t": "Memahami hukum dan perundang-undangan terkait isu digital di Indonesia.",
           "ev": "Murid mampu membedakan jenis data pribadi, menjelaskan hak dan kewajiban, serta membedakan kritik dan pelanggaran.",
           "ex": "Data kesehatan termasuk data pribadi spesifik.", "lang": [["UU PDP", "UU Nomor 27 Tahun 2022"], ["UU ITE", "diubah terakhir dengan UU Nomor 1 Tahun 2024"]],
           "act": ["Menyidangkan kasus digital", "Membaca kebijakan privasi", "Menyusun piagam digital"]},
 "F.2.3": {"t": "Memahami pemanfaatan lokapasar, perbankan digital, dan dompet digital beserta keamanannya.",
           "ev": "Murid mampu menghitung harga akhir dan bunga, memeriksa izin layanan, serta mengenali penipuan.",
           "ex": "Pembayaran di luar aplikasi menghilangkan perlindungan pembeli.", "lang": [["Rekening bersama", "penahanan uang sampai barang diterima"], ["QRIS", "kode pembayaran bersama"]],
           "act": ["Menghitung harga akhir", "Memeriksa toko dan ulasan", "Menyimulasikan toko daring"]},
 "F.2.4": {"t": "Memahami pemanfaatan teknologi digital dalam demokrasi.",
           "ev": "Murid mampu menilai syarat pemilihan digital, mengenali ruang gema dan akun palsu, serta memakai kanal partisipasi.",
           "ex": "Suara 812 dari 740 murid menunjukkan sistem yang tidak dapat dipercaya.", "lang": [["Audit", "pemeriksaan ulang"], ["Ruang gema", "hanya mendengar pendapat serupa"]],
           "act": ["Merancang pemilihan OSIS", "Membandingkan sumber berita", "Membuat kanal suara murid"]},
 "F.3.1": {"t": "Mengolah data bervolume besar untuk keputusan dan prediksi.",
           "ev": "Murid mampu membagi data latih dan uji, memakai model sederhana, serta menilai kesalahan dan keadilannya.",
           "ex": "Penumpang = 200 + 60 × jumlah hari libur.", "lang": [["Mahadata", "data besar, cepat, dan beragam"], ["Overfitting", "terlalu menghafal data latih"]],
           "act": ["Membersihkan data", "Membangun model", "Menguji dengan data baru"]},
 "F.3.2": {"t": "Mengkreasi karya digital bagi masyarakat dengan peralatan dan metode yang bervariasi.",
           "ev": "Murid mampu merancang bersama pemakai, memeriksa bantuan KA, memenuhi aksesibilitas, dan mengukur dampak.",
           "ex": "Kosakata daerah yang dikenal anak naik dari 4 menjadi 11 kata.", "lang": [["Aksesibilitas", "mudah dipakai semua orang"], ["Lisensi terbuka", "izin mengembangkan karya"]],
           "act": ["Menemui pemakai dan narasumber", "Membuat dan menguji karya", "Mengukur dan membagikan"]},
}

PANDUAN = {
 "sumber": "Panduan Mata Pelajaran Informatika (BSKAP, 2025), Contoh Alur Tujuan Pembelajaran Fase F",
 "lblPK": "Capaian per elemen",
 "cpPK": "Pada akhir Fase F, murid merancang struktur data yang lebih kompleks, memelihara dan menyempurnakan program, menggunakan pustaka serta perangkat yang tersedia, menerapkan keamanan jaringan lanjut, memahami hukum digital, memakai layanan keuangan digital dengan aman, memahami teknologi dalam demokrasi, mengolah data untuk prediksi, dan mengkreasi konten digital.",
 "lblKP": "Praktik Informatika", "lblKPs": "Praktik Informatika",
 "cpKP": "Murid membangun budaya kerja kolaboratif, mengenali dan mendefinisikan persoalan, mengembangkan serta menguji artefak komputasional, mengolah data, dan mengomunikasikan hasilnya dengan memperhatikan etika serta keamanan.",
 "tp": [
  {"k": "TP 1.4", "t": "Menerapkan solusi optimal dengan merancang struktur data yang lebih kompleks dan abstrak.", "lms": ["F.1.1", "F.1.2"], "unit": [1, 2]},
  {"k": "TP 4.5", "t": "Menggunakan library atau perangkat yang tersedia.", "lms": ["F.1.3", "F.1.6"], "unit": [3, 6]},
  {"k": "TP 4.3", "t": "Mengembangkan, melakukan pemeliharaan, dan penyempurnaan algoritma standar ke dalam kode sumber program dengan memperhatikan kualitasnya.", "lms": ["F.1.4"], "unit": [4]},
  {"k": "TP 1.5", "t": "Melakukan pengiriman data antarperangkat dalam jaringan komputer dan troubleshooting permasalahannya.", "lms": ["F.1.5"], "unit": [5]},
  {"k": "TP 4.4", "t": "Merancang dan mengimplementasikan sebuah program yang menggunakan struktur data kompleks.", "lms": ["F.1.6"], "unit": [6]},
  {"k": "TP 2.5", "t": "Memahami konsep dan penerapan serta konfigurasi keamanan lanjut untuk konektivitas jaringan kabel maupun nirkabel.", "lms": ["F.2.1"], "unit": [7]},
  {"k": "TP 2.7", "t": "Memahami hukum dan perundang-undangan terkait isu digital di Indonesia.", "lms": ["F.2.2"], "unit": [8]},
  {"k": "TP 2.10", "t": "Memahami pemanfaatan platform lokapasar, perbankan digital, dan dompet digital beserta aspek keamanannya.", "lms": ["F.2.3"], "unit": [9]},
  {"k": "TP 2.8", "t": "Memahami pemanfaatan teknologi digital dalam demokrasi.", "lms": ["F.2.4"], "unit": [10]},
  {"k": "TP 3.1", "t": "Memanfaatkan sumber data terbuka untuk mengolah data bagi pengambilan keputusan dan prediksi.", "lms": ["F.3.1"], "unit": [11]},
  {"k": "TP 2.6", "t": "Mengkreasi konten digital dengan peralatan dan metode yang bervariasi.", "lms": ["F.3.2"], "unit": [12]},
 ],
 "kp": [["Mengenali persoalan", "merumuskan masalah dan memilih struktur data atau layanan yang sesuai"], ["Mengembangkan dan menguji", "membuat program, model, atau perangkat lalu menguji batas dan kegagalannya"], ["Mengomunikasikan", "menyajikan hasil dengan jujur, aman, dan dapat diperiksa"]],
 "dpl": {"1": ["Penalaran Kritis", "Kemandirian", "Komunikasi"], "2": ["Penalaran Kritis", "Kolaborasi", "Kewargaan"], "3": ["Penalaran Kritis", "Kreativitas", "Kemandirian"],
         "4": ["Penalaran Kritis", "Kolaborasi", "Komunikasi"], "5": ["Penalaran Kritis", "Kolaborasi", "Kemandirian"], "6": ["Kolaborasi", "Kreativitas", "Penalaran Kritis"],
         "7": ["Penalaran Kritis", "Kewargaan", "Kemandirian"], "8": ["Kewargaan", "Penalaran Kritis", "Komunikasi"], "9": ["Penalaran Kritis", "Kemandirian", "Kewargaan"],
         "10": ["Kewargaan", "Penalaran Kritis", "Kolaborasi"], "11": ["Penalaran Kritis", "Komunikasi", "Kewargaan"], "12": ["Kreativitas", "Kolaborasi", "Kewargaan"]},
}

PENGAYAAN = {
 1: "Buat program yang memakai graf untuk mencari rute layanan antarpulau. Pecah menjadi fungsi, tulis kasus uji, simpan riwayat versinya, dan bandingkan hasilnya dengan rute yang dipakai sekarang.",
 2: "Pilih satu kumpulan data terbuka tentang Maluku Utara. Bangun model prediksi sederhana, uji dengan data baru, periksa siapa yang dapat dirugikan oleh kesalahannya, lalu sajikan dalam karya digital yang mudah dipakai semua orang.",
}

RUB = [["Pemahaman konsep", ["Konsep tepat dan dijelaskan dengan contoh sendiri", "Konsep tepat", "Sebagian keliru", "Belum memahami"]],
       ["Program dan perangkat", ["Benar, rapi, aman ketika gagal, dan lulus semua uji", "Benar pada sebagian besar uji", "Berjalan sebagian", "Belum berjalan"]],
       ["Data, hukum, dan etika", ["Data aman, izin lengkap, dan sumber disebutkan", "Data aman dan sumber disebutkan", "Ada bagian yang belum aman", "Mengabaikan hak orang lain"]],
       ["Kerja sama dan komunikasi", ["Tugas terbagi adil dan hasil mudah dipahami", "Tugas terbagi dan hasil cukup jelas", "Kurang terbagi", "Belum bekerja sama"]]]

BADGE = "Rancang, amankan, bagikan!"
RNOTE = "Tanyakan selalu: apa yang terjadi jika ini gagal?"
FOOT = "Informatika memberi kita alat. Tanggung jawab memberi alat itu arah."
PHR = [["Memilih struktur data", ["Data ini keluar dengan urutan …, jadi …", "Hubungannya berbentuk …"]], ["Menjelaskan perbaikan", ["Hasilnya tetap sama, tetapi …", "Uji yang gagal menunjukkan …"]],
       ["Menimbang hak dan risiko", ["Data ini termasuk …, sehingga …", "Pihak yang dapat dirugikan adalah …"]], ["Membaca prediksi", ["Model memperkirakan … dengan selisih …", "Model ini tidak berlaku ketika …"]]]

RPMCFG = {"nama": "Informatika", "fase": "Informatika Fase F", "kelas": "XII", "fh": "F",
 "kesiapan0": "Murid sudah mempelajari proses rekayasa, strategi algoritmik, jaringan dasar, verifikasi informasi, dan data terbuka di Kelas XI, tetapi masih perlu memperkuat kemampuan memilih struktur data, memelihara program, membaca aturan hukum, dan menguji model prediksi.",
 "gaya": "Sebagian murid lebih mudah belajar lewat simulasi dengan kartu, sebagian lewat praktik program dan perangkat, dan sebagian lewat pembahasan kasus.",
 "karakter": "Materi menghubungkan program dengan kehidupan: rute kapal, pompa air, transaksi, pemilihan OSIS, dan bahasa daerah. Setiap praktik menyediakan pilihan simulasi bagi kelas tanpa perangkat, dan isu demokrasi dibahas tanpa memihak calon atau partai.",
 "groups": [
  {"u": [1, 2, 3, 4, 5, 6], "situs": "laboratorium komputer, ruang operator, dan halaman sekolah", "lintas": "Matematika (graf dan persentase), Fisika (sensor dan listrik), dan Geografi (rute antarpulau)."},
  {"u": [7, 8, 9, 10], "situs": "laboratorium komputer, ruang OSIS, dan koperasi", "lintas": "PPKn (hukum dan demokrasi), Ekonomi (bunga dan perdagangan), dan Sosiologi (ruang gema)."},
  {"u": [11, 12], "situs": "laboratorium komputer, pelabuhan, dan kampung sekitar sekolah", "lintas": "Matematika (statistika), Bahasa Indonesia dan bahasa daerah (isi karya), serta Seni Budaya (tampilan)."}],
 "metode": "simulasi kartu, praktik pemrograman, studi kasus hukum, permainan peran, pengujian model, dan proyek bersama masyarakat.",
 "kemitraan": "murid bekerja berpasangan atau berkelompok 3–5 orang; operator sekolah, OSIS, koperasi, dan penutur bahasa daerah sebagai mitra; guru PPKn, Matematika, dan Ekonomi sebagai rekan; orang tua mendampingi kegiatan di luar sekolah.",
 "budaya": "menguji sebelum percaya, meminta izin, menghargai pendapat berbeda, dan merawat karya bersama.",
 "menanya": "Menanya: kelompok merumuskan masalah, pihak yang terlibat, risiko, dan ukuran keberhasilannya.",
 "selidik": "Mencoba: kelompok menelusuri data, membuat program atau rancangan, lalu menguji keadaan biasa, batas, dan gagal.",
 "refl_isi": "keputusan rancangan yang tepat, risiko yang luput, dan pihak yang perlu didengar",
 "obs": ["Ketelitian", "Kolaborasi", "Mutu rancangan", "Etika dan keamanan", "Komunikasi"],
 "refl_murid": ["Rancangan mana yang paling saya banggakan dan mengapa?", "Kegagalan apa yang mengajari saya hari ini?", "Siapa yang terkena akibat dari karya saya?"]}
