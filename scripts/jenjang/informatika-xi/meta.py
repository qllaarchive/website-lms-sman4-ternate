NAMA = "Informatika"

ELEMENTS = {
 "1": {"name": "Komputasi & Algoritma", "id": "Berpikir Komputasional, Algoritma & Pemrograman", "key": "e1", "icon": "🧩",
       "cp": "Murid mampu memahami alur proses pengembangan produk digital; membandingkan beberapa strategi algoritmik dengan justifikasi efisiensi, kelebihan, dan keterbatasannya; mengembangkan program terstruktur; serta mengenali model jaringan, pengiriman data, dan penelusuran gangguannya."},
 "2": {"name": "Literasi Digital", "id": "Literasi Digital & Keamanan", "key": "e2", "icon": "🔐",
       "cp": "Murid mampu memakai mesin pencari untuk riset, memverifikasi teks, gambar, dan video, membaca lateral, menerapkan manajer kata sandi dan autentikasi dua langkah, serta merancang kebutuhan sistem komputer."},
 "3": {"name": "Analisis Data", "id": "Analisis Data & Konten Digital", "key": "e3", "icon": "📊",
       "cp": "Murid mampu memanfaatkan sumber data yang terbuka, tepercaya, dan legal untuk pengambilan keputusan dan prediksi, serta mengkreasi konten digital dengan peralatan yang bervariasi."},
}

TP = {
 "F.1.1": {"t": "Memahami alur proses pengembangan program atau produk teknologi digital.",
           "ev": "Murid mampu mengurutkan tahap rekayasa, menjelaskan tujuannya, dan membuat purwarupa dari kebutuhan pengguna.",
           "ex": "Tim mewawancarai 40 murid sebelum menulis kode.", "lang": [["Purwarupa", "contoh awal produk"], ["Bug", "kesalahan program"]],
           "act": ["Mewawancarai pengguna", "Membuat purwarupa kertas", "Menguji dan menyempurnakan"]},
 "F.1.2": {"t": "Menganalisis persoalan dengan strategi brute force dan greedy.",
           "ev": "Murid mampu menerapkan dua strategi, menghitung banyak kemungkinan, dan menemukan contoh yang membuat greedy gagal.",
           "ex": "Kembalian 6 dengan koin 1, 3, 4: greedy 3 keping, terbaik 2 keping.", "lang": [["Greedy", "memilih yang terbaik saat ini"], ["Brute force", "memeriksa semua kemungkinan"]],
           "act": ["Menyelesaikan teka-teki koin", "Menghitung jumlah kemungkinan", "Membandingkan strategi rute"]},
 "F.1.3": {"t": "Menerapkan rekursi dan iterasi dalam algoritma.",
           "ev": "Murid mampu menentukan kasus dasar, menelusuri rekursi, dan mengubahnya menjadi perulangan.",
           "ex": "Menara empat cakram memerlukan 2⁴ − 1 = 15 langkah.", "lang": [["Kasus dasar", "keadaan yang menghentikan rekursi"], ["Iterasi", "perulangan"]],
           "act": ["Memainkan menara cakram", "Menelusuri faktorial", "Membuat pola bercabang"]},
 "F.1.4": {"t": "Memilih solusi terbaik dengan knapsack dan pemrograman dinamis.",
           "ev": "Murid mampu menghitung isi ransel terbaik, mengisi tabel nilai, dan menjelaskan pertukaran waktu dan memori.",
           "ex": "Beras dan air bernilai 90, lebih baik daripada tenda bernilai 60.", "lang": [["Knapsack", "masalah ransel"], ["Memoisasi", "menyimpan hasil hitungan"]],
           "act": ["Memilih isi ransel", "Mengisi tabel nilai", "Membandingkan dengan greedy"]},
 "F.1.5": {"t": "Mengenali model jaringan komputer, pengiriman data, dan penelusuran gangguannya.",
           "ev": "Murid mampu membedakan topologi, menjelaskan paket dan alamat, menghitung waktu kirim, serta menelusuri gangguan.",
           "ex": "Berkas 5 megabyte memerlukan 2 detik pada 20 megabit per detik.", "lang": [["Topologi", "susunan jaringan"], ["Protokol", "aturan pengiriman data"]],
           "act": ["Menggambar jaringan", "Menghitung waktu kirim", "Menelusuri gangguan"]},
 "F.1.6": {"t": "Mengembangkan program terstruktur yang diuji bersama pengguna.",
           "ev": "Murid mampu menulis cerita pengguna, membagi modul, menyusun kasus uji, dan menyempurnakan program.",
           "ex": "Pinjam tanggal 1 dan kembali tanggal 11 berarti terlambat 3 hari.", "lang": [["Modul", "bagian program dengan satu tugas"], ["Kasus uji", "masukan dan hasil harapan"]],
           "act": ["Menulis cerita pengguna", "Membuat dan menguji modul", "Menyempurnakan versi"]},
 "F.2.1": {"t": "Memakai mesin pencari dan KA untuk melakukan riset secara jujur.",
           "ev": "Murid mampu merancang kata kunci, menilai sumber, memeriksa keluaran KA, dan menyebutkan sumber.",
           "ex": "Dua dari lima buku yang disebut KA ternyata tidak pernah ada.", "lang": [["Halusinasi", "keluaran KA yang keliru tetapi meyakinkan"], ["Atribusi", "penyebutan sumber"]],
           "act": ["Merancang kata kunci", "Menilai sumber", "Menulis dengan atribusi"]},
 "F.2.2": {"t": "Mengevaluasi kebenaran teks, gambar, dan video dengan membaca lateral.",
           "ev": "Murid mampu menelusuri asal konten, membandingkan sumber, dan menyimpulkan dengan bukti.",
           "ex": "Foto jembatan putus ternyata berasal dari tujuh tahun lalu.", "lang": [["Membaca lateral", "memeriksa lewat sumber lain"], ["Deepfake", "tiruan buatan KA"]],
           "act": ["Mencari asal gambar", "Membuka sumber pembanding", "Menulis hasil cek fakta"]},
 "F.2.3": {"t": "Menerapkan manajer kata sandi dan autentikasi dua langkah dengan beragam moda.",
           "ev": "Murid mampu menilai kekuatan kata sandi, memakai manajer kata sandi, dan memilih moda langkah kedua.",
           "ex": "Setiap akun memiliki kata sandi berbeda dan kode dari aplikasi autentikator.", "lang": [["OTP", "kode sekali pakai"], ["Enkripsi", "pengacakan data dengan kunci"]],
           "act": ["Mengaudit akun", "Menghitung kemungkinan kata sandi", "Mendampingi orang tua"]},
 "F.2.4": {"t": "Merancang kebutuhan sistem komputer sesuai kebutuhan pengguna.",
           "ev": "Murid mampu menentukan spesifikasi, menghitung kapasitas dan biaya, serta merancang cadangan.",
           "ex": "Kasir memerlukan UPS, bukan kartu grafis mahal.", "lang": [["Spesifikasi", "daftar kemampuan sistem"], ["Cadangan 3-2-1", "tiga salinan, dua media, satu di tempat lain"]],
           "act": ["Mewawancarai pemakai", "Menghitung kapasitas", "Menyusun anggaran"]},
 "F.3.1": {"t": "Memanfaatkan data terbuka yang tepercaya dan legal untuk keputusan dan prediksi.",
           "ev": "Murid mampu memilih sumber data, membersihkan, mengolah, memprediksi, dan menilai batasnya.",
           "ex": "Rata-rata penjualan 240 porsi dipakai untuk menyarankan 245 porsi.", "lang": [["Data terbuka", "data yang boleh dipakai sesuai lisensi"], ["Korelasi", "berubah bersama, belum tentu sebab-akibat"]],
           "act": ["Mengunduh data resmi", "Mengolah dan memprediksi", "Menimbang keputusan"]},
 "F.3.2": {"t": "Mengkreasi konten digital berbasis data untuk mendorong tindakan.",
           "ev": "Murid mampu menganonimkan data, menyusun cerita data, memilih media, dan mengukur dampak.",
           "ex": "Keterlambatan turun dari 120 menjadi 48 setelah jadwal angkot diubah.", "lang": [["Anonimisasi", "penghilangan identitas"], ["Infografik", "data dalam bentuk gambar"]],
           "act": ["Mencari temuan utama", "Membuat dua media", "Mengukur dampak"]},
}

PANDUAN = {
 "sumber": "Panduan Mata Pelajaran Informatika (BSKAP, 2025), Contoh Alur Tujuan Pembelajaran Fase F",
 "lblPK": "Capaian per elemen",
 "cpPK": "Pada akhir Fase F, murid memahami proses pengembangan produk digital, menganalisis persoalan dengan beberapa strategi algoritmik beserta efisiensinya, mengenali model jaringan komputer, mengembangkan program terstruktur, memakai mesin pencari untuk riset, memverifikasi konten, menjaga keamanan akun, merancang kebutuhan sistem komputer, dan memanfaatkan data terbuka untuk keputusan serta prediksi.",
 "lblKP": "Praktik Informatika", "lblKPs": "Praktik Informatika",
 "cpKP": "Murid membangun budaya kerja kolaboratif, mengenali dan mendefinisikan persoalan, mengembangkan serta menguji artefak komputasional, mengolah data, dan mengomunikasikan hasilnya dengan memperhatikan etika serta keamanan.",
 "tp": [
  {"k": "TP 1.1", "t": "Memahami alur proses pengembangan program atau produk teknologi digital.", "lms": ["F.1.1"], "unit": [1]},
  {"k": "TP 1.2, 1.3, dan 4.1", "t": "Menuliskan algoritma yang efisien, menganalisis persoalan dengan berbagai strategi algoritmik, dan memahami konsep strategi algoritmik.", "lms": ["F.1.2", "F.1.3"], "unit": [2, 3]},
  {"k": "TP 1.4", "t": "Memilih dan menerapkan solusi terbaik, paling efisien, dan optimal.", "lms": ["F.1.4"], "unit": [4]},
  {"k": "TP 1.5", "t": "Mengenali berbagai model jaringan komputer, pengiriman data antarperangkat, dan troubleshooting.", "lms": ["F.1.5"], "unit": [5]},
  {"k": "TP 4.2", "t": "Mengembangkan program komputer terstruktur berdasarkan strategi algoritmik yang tepat.", "lms": ["F.1.6"], "unit": [6]},
  {"k": "TP 2.1", "t": "Memahami penggunaan mesin pencari untuk melakukan riset.", "lms": ["F.2.1"], "unit": [7]},
  {"k": "TP 2.2 dan 2.3", "t": "Mengevaluasi kebenaran konten dan membaca lateral informasi digital yang kompleks.", "lms": ["F.2.2"], "unit": [8]},
  {"k": "TP 2.9", "t": "Menerapkan pengelolaan kata sandi dengan manajer kata sandi dan autentikasi dua langkah dengan beragam moda.", "lms": ["F.2.3"], "unit": [9]},
  {"k": "TP 2.4", "t": "Merancang kebutuhan sistem komputer sesuai kebutuhan pengguna.", "lms": ["F.2.4"], "unit": [10]},
  {"k": "TP 3.1", "t": "Memanfaatkan sumber data yang terbuka, tepercaya, dan legal untuk pengambilan keputusan dan prediksi.", "lms": ["F.3.1"], "unit": [11]},
  {"k": "TP 2.6", "t": "Mengkreasi konten digital dengan peralatan dan metode yang bervariasi.", "lms": ["F.3.2"], "unit": [12]},
 ],
 "kp": [["Mengenali persoalan", "merumuskan masalah pengguna dan memecahnya menjadi bagian kecil"], ["Mengembangkan dan menguji", "membuat artefak komputasional, menguji, dan menyempurnakannya"], ["Mengomunikasikan", "menyajikan hasil dengan jujur, aman, dan mudah dipahami"]],
 "dpl": {"1": ["Penalaran Kritis", "Kreativitas", "Kolaborasi"], "2": ["Penalaran Kritis", "Kemandirian", "Komunikasi"], "3": ["Penalaran Kritis", "Kreativitas", "Kemandirian"],
         "4": ["Penalaran Kritis", "Kolaborasi", "Kewargaan"], "5": ["Penalaran Kritis", "Kolaborasi", "Komunikasi"], "6": ["Kolaborasi", "Kreativitas", "Komunikasi"],
         "7": ["Penalaran Kritis", "Kemandirian", "Komunikasi"], "8": ["Penalaran Kritis", "Kewargaan", "Komunikasi"], "9": ["Kemandirian", "Kewargaan", "Penalaran Kritis"],
         "10": ["Penalaran Kritis", "Kolaborasi", "Komunikasi"], "11": ["Penalaran Kritis", "Kewargaan", "Komunikasi"], "12": ["Kreativitas", "Kolaborasi", "Kewargaan"]},
}

PENGAYAAN = {
 1: "Pilih satu masalah pengoptimalan di sekolah, misalnya pembagian ruang ujian atau rute pengantaran. Selesaikan dengan dua strategi algoritmik, ukur banyak langkahnya, lalu buat program sederhana beserta kasus ujinya.",
 2: "Buat laporan keamanan dan data untuk satu unit di sekolah: audit akun tanpa mencatat kata sandi, rancangan sistem komputer dengan cadangan 3-2-1, dan satu cerita data yang sudah dianonimkan.",
}

RUB = [["Pemahaman konsep", ["Konsep tepat dan dijelaskan dengan contoh sendiri", "Konsep tepat", "Sebagian keliru", "Belum memahami"]],
       ["Algoritma dan program", ["Benar, efisien, dan lulus semua kasus uji", "Benar pada sebagian besar kasus uji", "Berjalan sebagian", "Belum berjalan"]],
       ["Data, keamanan, dan etika", ["Sumber jelas, data aman, dan atribusi lengkap", "Sumber jelas dan data aman", "Ada bagian yang belum aman", "Mengabaikan keamanan"]],
       ["Kerja sama dan komunikasi", ["Tugas terbagi adil dan hasil mudah dipahami", "Tugas terbagi dan hasil cukup jelas", "Kurang terbagi", "Belum bekerja sama"]]]

BADGE = "Berpikir runtut, berkarya jujur!"
RNOTE = "Uji selalu programmu dengan masukan yang keliru."
FOOT = "Informatika membantu kita menyelesaikan masalah dengan cara yang teratur, aman, dan jujur."
PHR = [["Menjelaskan algoritma", ["Langkah pertama adalah …", "Algoritma ini berhenti ketika …"]], ["Membandingkan strategi", ["Strategi … lebih cepat karena …", "Kelemahannya terlihat ketika …"]],
       ["Memeriksa informasi", ["Sumber aslinya adalah …", "Bukti yang bertentangan adalah …"]], ["Menyarankan", ["Berdasarkan data …, saya menyarankan …", "Saran ini tidak berlaku jika …"]]]

RPMCFG = {"nama": "Informatika", "fase": "Informatika Fase F", "kelas": "XI", "fh": "F",
 "kesiapan0": "Murid sudah mempelajari berpikir komputasional, struktur data dasar, pencarian dan pengurutan, pseudocode, jaringan dasar, serta keamanan akun di Kelas X, tetapi masih perlu memperkuat kemampuan membandingkan strategi, menguji program, dan memeriksa kebenaran informasi.",
 "gaya": "Sebagian murid lebih mudah belajar lewat permainan tanpa komputer, sebagian lewat praktik di laboratorium, dan sebagian lewat diskusi kasus.",
 "karakter": "Materi bersifat praktik: murid menyelesaikan teka-teki algoritma, merakit program kecil, menelusuri gangguan jaringan, memeriksa kabar, dan mengolah data nyata. Kegiatan tanpa komputer selalu tersedia bagi kelas dengan perangkat terbatas.",
 "groups": [
  {"u": [1, 2, 3, 4, 5, 6], "situs": "laboratorium komputer, kantin, dan perpustakaan", "lintas": "Matematika (faktorial, pangkat, dan tabel), Bahasa Indonesia (cerita pengguna), dan Prakarya (purwarupa)."},
  {"u": [7, 8, 9, 10], "situs": "laboratorium komputer, ruang operator, dan koperasi", "lintas": "Bahasa Indonesia (menilai sumber), PPKn (tanggung jawab digital), dan Ekonomi (anggaran)."},
  {"u": [11, 12], "situs": "laboratorium komputer, kantin, dan gerbang sekolah", "lintas": "Matematika (statistika), Sosiologi (dampak sosial), dan Seni Budaya (desain konten)."}],
 "metode": "permainan tanpa komputer, praktik pemrograman, simulasi, studi kasus, pemeriksaan fakta, dan proyek.",
 "kemitraan": "murid bekerja berpasangan atau berkelompok 3–5 orang; operator sekolah, pengelola kantin, dan pustakawan sebagai pengguna; guru Matematika dan Bahasa Indonesia sebagai mitra; orang tua mendampingi audit akun.",
 "budaya": "teliti, berani mencoba, jujur menyebutkan bantuan, menjaga data orang lain, dan menghargai masukan.",
 "menanya": "Menanya: kelompok merumuskan masalah, masukan, keluaran, dan syarat yang harus dipenuhi.",
 "selidik": "Mencoba: kelompok menelusuri langkah, membuat program atau tabel, lalu mengujinya dengan beberapa kasus.",
 "refl_isi": "strategi yang berhasil, kesalahan yang ditemukan, dan kebiasaan digital yang akan diperbaiki",
 "obs": ["Ketelitian", "Kolaborasi", "Ketepatan algoritma", "Etika dan keamanan", "Komunikasi"],
 "refl_murid": ["Strategi apa yang paling membantu saya hari ini?", "Kesalahan apa yang saya temukan dan bagaimana memperbaikinya?", "Kebiasaan digital apa yang akan saya ubah?"]}
