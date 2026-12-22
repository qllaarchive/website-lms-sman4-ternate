NAMA = "KKA"

ELEMENTS = {
 "1": {"name": "Berpikir Komputasional, Algoritma, dan Data", "id": "Berpikir Komputasional, Algoritma Pemrograman & Analisis Data", "key": "e1", "icon": "🧩",
       "cp": "Murid mampu menerapkan berpikir komputasional untuk memecahkan permasalahan kompleks di masyarakat; memahami algoritma dan menerapkan pemrograman berorientasi objek serta proses rekayasa; memahami penyandian data dan menerapkan basis data dalam pengembangan aplikasi."},
 "2": {"name": "Literasi Digital", "id": "Produksi & Penyuntingan Konten Digital", "key": "e2", "icon": "🎬",
       "cp": "Murid mampu menerapkan produksi konten digital tingkat lanjut secara kolaboratif dan menyunting konten agar jelas, mudah diakses, dan jujur untuk mendukung pengembangan aplikasi dan KA."},
 "3": {"name": "Kecerdasan Artifisial", "id": "Literasi, Etika, Pemanfaatan & Pengembangan KA", "key": "e3", "icon": "🤖",
       "cp": "Murid mampu memahami dampak KA terhadap ketenagakerjaan, mematuhi prinsip KA berpusat pada manusia dan etika, memahami dasar pembelajaran mesin serta pemrosesan bahasa alami, dan mengembangkan model KA sederhana."},
}

TP = {
 "F.1.1": {"t": "Menerapkan pemecahan masalah kompleks di masyarakat dengan berpikir komputasional.",
           "ev": "Murid mampu memecah masalah, memetakan penyebab dan pihak yang terlibat, serta memilih titik ungkit dengan data.",
           "ex": "Jaring di muara menahan 70% sampah sungai, yaitu 126 kg.", "lang": [["Titik ungkit", "tindakan kecil berdampak besar"], ["Dekomposisi", "pemecahan masalah menjadi bagian kecil"]],
           "act": ["Menimbang bagian masalah", "Memetakan penyebab dan pihak", "Memilih titik ungkit"]},
 "F.1.2": {"t": "Menerapkan pemrograman berorientasi objek.",
           "ev": "Murid mampu merancang kelas, membuat objek, menelusuri metode, serta menjelaskan enkapsulasi, pewarisan, dan polimorfisme.",
           "ex": "Buku(“Laut”, 5) setelah pinjam() memiliki stok 4.", "lang": [["Kelas", "rancangan objek"], ["Metode", "perilaku objek"]],
           "act": ["Merancang kelas", "Menelusuri metode", "Membuat pewarisan"]},
 "F.1.3": {"t": "Memahami penyandian data (data encoding).",
           "ev": "Murid mampu mengubah huruf, gambar, dan kategori menjadi angka, menghitung ukurannya, dan menjelaskan penyebab salah baca.",
           "ex": "Kuning disandikan [0,1,0] agar mesin tidak mengira ada urutan.", "lang": [["Biner", "bilangan 0 dan 1"], ["Unicode", "daftar nomor aksara dunia"]],
           "act": ["Menyandikan huruf", "Menghitung ukuran gambar", "Menyandikan kategori"]},
 "F.1.4": {"t": "Memahami dan menerapkan proses rekayasa (engineering process).",
           "ev": "Murid mampu menentukan kriteria dan kendala, membuat purwarupa, menguji, serta memperbaikinya berulang kali.",
           "ex": "Waktu menutup atap turun dari 45 menjadi 25, lalu 14 detik.", "lang": [["Kriteria", "ukuran keberhasilan"], ["Iterasi", "pengulangan perbaikan"]],
           "act": ["Mewawancarai pengguna", "Membuat dan menguji purwarupa", "Menyerahkan hasil"]},
 "F.1.5": {"t": "Menerapkan integrasi basis data dengan aplikasi.",
           "ev": "Murid mampu memecah tabel, menentukan kunci, menulis perintah SQL dasar, dan menjaga keamanan data dalam aplikasi.",
           "ex": "Nomor N07 menghubungkan tabel setoran dengan nasabah.", "lang": [["Kunci utama", "pembeda setiap baris"], ["SQL", "bahasa untuk basis data"]],
           "act": ["Memecah tabel berulang", "Menulis pertanyaan SQL", "Merancang aplikasi"]},
 "F.2.1": {"t": "Menerapkan kolaborasi dalam produksi konten digital.",
           "ev": "Murid mampu membagi peran, menyusun jadwal tiga babak, serta mengatur versi dan hak akses berkas.",
           "ex": "Praproduksi 3 hari, produksi 2 hari, pascaproduksi 4 hari.", "lang": [["Alur kerja", "urutan kegiatan produksi"], ["Hak akses", "izin atas berkas"]],
           "act": ["Membagi peran", "Mengisi papan tugas", "Mengatur versi berkas"]},
 "F.2.2": {"t": "Menerapkan teknik penyuntingan konten digital.",
           "ev": "Murid mampu menyusun potongan, memperbaiki suara, menambah takarir, menghitung ukuran berkas, dan menjaga makna.",
           "ex": "Video 90 detik rata-rata ditonton 63 detik, yaitu 70%.", "lang": [["Takarir", "tulisan ucapan pada layar"], ["Resolusi", "banyak titik gambar"]],
           "act": ["Menyusun ulang cerita", "Memperbaiki suara", "Menguji kepada penonton"]},
 "F.3.1": {"t": "Memahami dampak KA terhadap ketenagakerjaan.",
           "ev": "Murid mampu menguraikan pekerjaan menjadi tugas, membedakan otomatisasi dan augmentasi, serta menyarankan keterampilan baru.",
           "ex": "KA membaca 400 formulir, manusia memeriksa 20 yang keliru.", "lang": [["Otomatisasi", "tugas dikerjakan mesin"], ["Augmentasi", "manusia dibantu mesin"]],
           "act": ["Membedah satu pekerjaan", "Membaca perkiraan", "Menyusun saran pelatihan"]},
 "F.3.2": {"t": "Memahami prinsip pemanfaatan dan pengembangan KA berbasis human-centered.",
           "ev": "Murid mampu menilai pemakaian KA dari kesejahteraan, pengawasan manusia, keadilan, keterbukaan, dan akuntabilitas.",
           "ex": "KA memberi saran nilai, guru membaca dan memutuskan.", "lang": [["Akuntabilitas", "kewajiban menjelaskan dan memperbaiki"], ["Pengawasan manusia", "orang dapat mengubah keputusan KA"]],
           "act": ["Menguji kelayakan KA", "Mendengar pihak terdampak", "Menyusun piagam KA"]},
 "F.3.3": {"t": "Memahami konsep dasar Machine Learning.",
           "ev": "Murid mampu membedakan tiga cara belajar, menelusuri tetangga terdekat, dan menghitung akurasi.",
           "ex": "Tiga tetangga: segar, segar, tidak. Tebakannya segar.", "lang": [["Fitur", "ciri yang diukur"], ["Label", "jawaban pada data latih"]],
           "act": ["Menentukan fitur dan label", "Menebak dengan tetangga terdekat", "Menghitung akurasi"]},
 "F.3.4": {"t": "Memahami konsep dasar Natural Language Processing.",
           "ev": "Murid mampu memecah teks menjadi token, mencari kata dasar, menghitung nada, dan menjelaskan jebakan makna.",
           "ex": "“Bagus sekali, baru sehari sudah rusak” adalah sindiran.", "lang": [["Token", "potongan teks"], ["Sentimen", "nada teks"]],
           "act": ["Memecah teks", "Memberi nilai kata", "Mencari jebakan bahasa"]},
 "F.3.5": {"t": "Menerapkan pengembangan model Kecerdasan Artifisial.",
           "ev": "Murid mampu menyiapkan data beragam, melatih, membaca matriks kebingungan, memperbaiki, dan menulis kartu model.",
           "ex": "Akurasi naik dari 70% menjadi 90% setelah latar foto diragamkan.", "lang": [["Matriks kebingungan", "tabel jawaban dan tebakan"], ["Kartu model", "keterangan batas model"]],
           "act": ["Mengumpulkan data", "Melatih dan menguji", "Menulis kartu model"]},
}

PANDUAN = {
 "sumber": "Panduan Mata Pelajaran Koding dan Kecerdasan Artifisial (Pusat Kurikulum dan Pembelajaran, 2025), Contoh Alur Tujuan Pembelajaran Fase F SMA/MA",
 "lblPK": "Capaian per elemen",
 "cpPK": "Pada akhir Fase F, murid menerapkan berpikir komputasional untuk memecahkan permasalahan kompleks, menerapkan produksi konten digital tingkat lanjut, menerapkan pemrograman berorientasi objek dan proses rekayasa, memahami penyandian data dan menerapkan basis data dalam aplikasi, memahami dampak dan etika KA, serta memahami dasar Machine Learning dan Natural Language Processing untuk mengembangkan model KA sederhana.",
 "lblKP": "Praktik Koding dan KA", "lblKPs": "Praktik Koding dan KA",
 "cpKP": "Murid berkolaborasi mengenali persoalan, merancang dan menguji artefak komputasional, mengolah data, memakai KA secara etis, dan mengomunikasikan hasilnya.",
 "tp": [
  {"k": "ATP 1", "t": "Menerapkan pemecahan masalah kompleks masyarakat.", "lms": ["F.1.1"], "unit": [1]},
  {"k": "ATP 2", "t": "Menerapkan kolaborasi dalam produksi konten digital.", "lms": ["F.2.1"], "unit": [2]},
  {"k": "ATP 3", "t": "Menerapkan teknik editing konten digital.", "lms": ["F.2.2"], "unit": [3]},
  {"k": "ATP 4", "t": "Menerapkan pemrograman berorientasi objek.", "lms": ["F.1.2"], "unit": [4]},
  {"k": "ATP 6", "t": "Memahami data encoding.", "lms": ["F.1.3"], "unit": [5]},
  {"k": "ATP 5", "t": "Memahami engineering process.", "lms": ["F.1.4"], "unit": [6]},
  {"k": "ATP 7", "t": "Menerapkan integrasi basis data dengan aplikasi.", "lms": ["F.1.5"], "unit": [7]},
  {"k": "ATP 8", "t": "Memahami dampak Kecerdasan Artifisial terhadap ketenagakerjaan.", "lms": ["F.3.1"], "unit": [8]},
  {"k": "ATP 9", "t": "Memahami prinsip pemanfaatan dan pengembangan Kecerdasan Artifisial berbasis human-centered.", "lms": ["F.3.2"], "unit": [9]},
  {"k": "ATP 10", "t": "Memahami konsep dasar Machine Learning.", "lms": ["F.3.3"], "unit": [10]},
  {"k": "ATP 11", "t": "Memahami konsep dasar dalam Natural Language Processing.", "lms": ["F.3.4"], "unit": [11]},
  {"k": "ATP 12", "t": "Menerapkan pengembangan model Kecerdasan Artifisial.", "lms": ["F.3.5"], "unit": [12]},
 ],
 "kp": [["Mengenali persoalan", "merumuskan masalah pengguna, memecahnya, dan mencari datanya"], ["Merancang dan menguji", "membuat artefak atau model, menguji, dan memperbaikinya"], ["Mengomunikasikan", "menyajikan hasil, sumber, dan batasnya dengan jujur"]],
 "dpl": {"1": ["Penalaran Kritis", "Kewargaan", "Kolaborasi"], "2": ["Kolaborasi", "Komunikasi", "Kreativitas"], "3": ["Kreativitas", "Komunikasi", "Penalaran Kritis"],
         "4": ["Penalaran Kritis", "Kreativitas", "Kemandirian"], "5": ["Penalaran Kritis", "Kemandirian", "Komunikasi"], "6": ["Kreativitas", "Kolaborasi", "Penalaran Kritis"],
         "7": ["Penalaran Kritis", "Kolaborasi", "Kewargaan"], "8": ["Penalaran Kritis", "Kewargaan", "Komunikasi"], "9": ["Kewargaan", "Penalaran Kritis", "Komunikasi"],
         "10": ["Penalaran Kritis", "Kemandirian", "Kolaborasi"], "11": ["Penalaran Kritis", "Komunikasi", "Kreativitas"], "12": ["Kreativitas", "Kolaborasi", "Kewargaan"]},
}

PENGAYAAN = {
 1: "Pilih satu layanan sekolah yang rumit. Petakan masalahnya, rancang kelas dan objeknya, lalu buat purwarupa yang diuji sedikitnya tiga kali bersama pengguna. Sertakan video penjelasan 90 detik dengan takarir.",
 2: "Kembangkan satu model atau simulasi KA untuk bahasa atau lingkungan daerahmu. Simpan datanya dalam dua tabel yang berhubungan, laporkan kesalahan setiap kelompok data, dan tulis kartu model.",
}

RUB = [["Pemahaman konsep", ["Konsep tepat dan dijelaskan dengan contoh sendiri", "Konsep tepat", "Sebagian keliru", "Belum memahami"]],
       ["Rancangan dan pengujian", ["Kriteria jelas, diuji berulang, dan diperbaiki dengan data", "Diuji dan diperbaiki sekali", "Diuji sebagian", "Belum diuji"]],
       ["Data dan etika KA", ["Data berizin, beragam, dan batasnya dijelaskan", "Data berizin dan cukup beragam", "Ada bagian yang belum berizin atau timpang", "Mengabaikan izin dan etika"]],
       ["Kerja sama dan komunikasi", ["Peran adil dan hasil mudah dipahami", "Peran terbagi dan hasil cukup jelas", "Kurang terbagi", "Belum bekerja sama"]]]

BADGE = "Rancang untuk manusia!"
RNOTE = "Jelaskan juga apa yang belum dapat dilakukan karyamu."
FOOT = "Koding dan KA berguna ketika membantu manusia, memakai data yang baik, dan jujur tentang batasnya."
PHR = [["Menjelaskan rancangan", ["Pengguna memerlukan … karena …", "Kriteria yang belum terpenuhi adalah …"]], ["Menilai model KA", ["Model benar pada …, tetapi keliru pada …", "Penyebabnya mungkin data …"]],
       ["Memberi masukan", ["Pada detik …, bagian … perlu …", "Saya menyarankan … agar …"]], ["Menimbang dampak", ["Pihak yang terbantu adalah …, sedangkan …", "Keputusan akhir harus dibuat oleh …"]]]

RPMCFG = {"nama": "Koding dan Kecerdasan Artifisial", "fase": "KKA Fase F", "kelas": "XI", "fh": "F",
 "kesiapan0": "Murid sudah mempelajari berpikir komputasional, struktur data, pseudocode, KA generatif, dan melatih model sederhana di Kelas X, tetapi masih perlu memperkuat kemampuan merancang objek, menghubungkan data, membaca kesalahan model, dan menimbang dampaknya bagi manusia.",
 "gaya": "Sebagian murid lebih mudah belajar lewat kartu dan simulasi tanpa komputer, sebagian lewat praktik di laboratorium, dan sebagian lewat diskusi kasus nyata.",
 "karakter": "Materi bersifat merancang dan menguji: murid memetakan masalah, membuat konten, merancang objek dan tabel, membuat purwarupa, serta melatih model KA. Setiap kegiatan memiliki pilihan tanpa komputer bagi kelas dengan perangkat terbatas.",
 "groups": [
  {"u": [1, 4, 5, 6], "situs": "laboratorium komputer, perpustakaan, dan lingkungan sekitar sekolah", "lintas": "Matematika (persentase dan bilangan), Prakarya (purwarupa), dan Geografi (masalah lingkungan)."},
  {"u": [2, 3], "situs": "laboratorium komputer dan ruang ekstrakurikuler", "lintas": "Bahasa Indonesia (naskah), Seni Budaya (gambar dan suara), dan PPKn (hak atas gambar)."},
  {"u": [7, 8, 9, 10, 11, 12], "situs": "laboratorium komputer, bank sampah, dan kantin", "lintas": "Matematika (statistika), Sosiologi (dampak kerja), dan Bahasa Indonesia (makna teks)."}],
 "metode": "permainan kartu tanpa komputer, praktik pemrograman, simulasi, studi kasus, diskusi etika, dan proyek.",
 "kemitraan": "murid bekerja berpasangan atau berkelompok 3–5 orang; petugas perpustakaan, kebersihan, dan kantin sebagai pengguna; guru Matematika dan Bahasa Indonesia sebagai mitra; orang tua berbagi cerita tentang perubahan pekerjaan.",
 "budaya": "berani gagal kecil, jujur menyebutkan bantuan KA, meminta izin atas data, dan mendengarkan pengguna.",
 "menanya": "Menanya: kelompok merumuskan masalah, pengguna, data yang tersedia, dan syarat keberhasilan.",
 "selidik": "Mencoba: kelompok merancang, membuat, atau menelusuri langkah, lalu mengujinya dan mencatat kesalahan.",
 "refl_isi": "kegagalan yang paling mengajarkan, dampak karya bagi orang lain, dan kebiasaan memakai KA yang akan diperbaiki",
 "obs": ["Ketelitian", "Kolaborasi", "Ketepatan rancangan", "Etika data dan KA", "Komunikasi"],
 "refl_murid": ["Kegagalan mana yang paling banyak mengajari saya?", "Siapa yang terbantu dan siapa yang mungkin dirugikan oleh karya saya?", "Kebiasaan memakai KA apa yang akan saya ubah?"]}
