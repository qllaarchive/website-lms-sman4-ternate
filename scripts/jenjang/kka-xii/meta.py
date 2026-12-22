NAMA = "KKA"

ELEMENTS = {
 "1": {"name": "Berpikir Komputasional, Algoritma, dan Data", "id": "Prediksi, Internet untuk Segala & Mahadata", "key": "e1", "icon": "🔮",
       "cp": "Murid mampu menerapkan berpikir komputasional untuk melakukan prediksi berdasarkan data, memahami dan mengembangkan aplikasi untuk perangkat Internet untuk Segala (IoT), serta memahami dan memanfaatkan mahadata."},
 "2": {"name": "Literasi Digital", "id": "Evaluasi, Diseminasi & Integrasi Konten Digital", "key": "e2", "icon": "📣",
       "cp": "Murid mampu mengevaluasi dampak dan efektivitas konten digital, menyebarluaskannya kepada audiens profesional, serta memadukannya dalam pengembangan aplikasi."},
 "3": {"name": "Kecerdasan Artifisial", "id": "Literasi, Etika, Pemanfaatan & Pengembangan KA", "key": "e3", "icon": "🤖",
       "cp": "Murid mampu memahami dampak KA terhadap ekonomi dan bidang lain, memahami persoalan transparansi, keterjelasan, dan keberlanjutan, memanfaatkan KA untuk memecahkan masalah kompleks, serta melakukan penskalaan dan integrasi model KA."},
}

TP = {
 "F.1.1": {"t": "Menerapkan prediksi berdasarkan data.",
           "ev": "Murid mampu membaca tren dan pola, menghitung rata-rata bergerak, menyatakan rentang, dan memeriksa kesalahan prediksi.",
           "ex": "Rata-rata 46, 50, dan 48 kantong adalah 48, dengan rentang 44–52.", "lang": [["Tren", "arah perubahan jangka panjang"], ["Rentang prediksi", "batas bawah dan atas"]],
           "act": ["Membaca pola data", "Menghitung prediksi", "Memeriksa dengan kenyataan"]},
 "F.1.2": {"t": "Memahami Internet-of-Things.",
           "ev": "Murid mampu menjelaskan empat lapisan sistem, menghitung banyak data, dan menentukan pengamanan perangkat.",
           "ex": "Pengiriman setiap 5 menit menghasilkan 288 data sehari.", "lang": [["Gerbang data", "penghubung sensor dan internet"], ["Latensi", "jeda pengiriman"]],
           "act": ["Menggambar empat lapisan", "Menghitung data", "Merancang keamanan"]},
 "F.1.3": {"t": "Menerapkan pengembangan aplikasi Internet-of-Things.",
           "ev": "Murid mampu menentukan ambang, mengurangi peringatan palsu, menulis pesan tindakan, dan menguji dengan simulasi.",
           "ex": "Peringatan dikirim setelah tiga pembacaan berturut-turut di atas 120 cm.", "lang": [["Ambang", "nilai pemicu tindakan"], ["Peringatan palsu", "peringatan tanpa bahaya"]],
           "act": ["Menentukan ambang bersama warga", "Membuat aplikasi atau simulasi", "Menguji dan melatih tindakan"]},
 "F.1.4": {"t": "Memahami konsep teknologi mahadata (big data).",
           "ev": "Murid mampu menjelaskan ciri mahadata, pemrosesan terdistribusi, dan kelompok yang tidak tercatat.",
           "ex": "Tugas 10 jam dibagi kepada 20 komputer menjadi sekitar 30 menit.", "lang": [["Volume", "besarnya data"], ["Keragaman", "perbedaan bentuk data"]],
           "act": ["Menggolongkan ciri data", "Mencoba bagi dan gabung", "Mencari yang tidak tercatat"]},
 "F.1.5": {"t": "Menerapkan mahadata.",
           "ev": "Murid mampu membersihkan, menggabungkan, memeriksa pencilan, memvisualkan, dan memutuskan dengan aman.",
           "ex": "Kasus demam berdarah naik sekitar empat minggu setelah hujan lebat.", "lang": [["Pencilan", "nilai yang jauh berbeda"], ["Visualisasi", "data dalam bentuk gambar"]],
           "act": ["Menggabungkan data", "Memeriksa pencilan", "Menyusun tindakan"]},
 "F.2.1": {"t": "Mengevaluasi dampak dan efektivitas konten digital.",
           "ev": "Murid mampu menghitung jangkauan, keterlibatan, dan konversi, menjalankan uji A/B, serta mengukur dampak.",
           "ex": "Konversi 84 dari 12.000 orang hanya 0,7%.", "lang": [["Konversi", "tindakan yang diharapkan"], ["Uji A/B", "perbandingan dua versi"]],
           "act": ["Menentukan ukuran", "Menjalankan uji A/B", "Mengukur dampak"]},
 "F.2.2": {"t": "Menerapkan diseminasi konten digital pada audiens profesional.",
           "ev": "Murid mampu mengenali audiens, menulis ringkasan eksekutif, menyebut batas data, dan mengajukan ajakan bertindak.",
           "ex": "Empat puluh salindia diringkas menjadi lima dengan satu permintaan.", "lang": [["Ringkasan eksekutif", "inti satu halaman"], ["Ajakan bertindak", "permintaan yang jelas"]],
           "act": ["Memetakan audiens", "Menulis ringkasan", "Menyajikan dan menjawab"]},
 "F.2.3": {"t": "Menerapkan integrasi konten digital dalam pengembangan aplikasi.",
           "ev": "Murid mampu memampatkan konten, memuat bertahap, menulis teks alternatif, dan memisahkan isi dari kode.",
           "ex": "Sepuluh foto 60 MB dimampatkan menjadi 3 MB.", "lang": [["Pemampatan", "pengurangan ukuran berkas"], ["Teks alternatif", "keterangan gambar"]],
           "act": ["Memeriksa ukuran konten", "Menulis teks alternatif", "Menguji pada ponsel lama"]},
 "F.3.1": {"t": "Memahami dampak Kecerdasan Artifisial terhadap ekonomi dan bidang lainnya.",
           "ev": "Murid mampu menimbang manfaat dan kerugian KA bagi beberapa pihak serta mengusulkan perlindungan hak.",
           "ex": "Pesanan tenun naik dari 8 menjadi 20, tetapi motifnya ditiru.", "lang": [["Produktivitas", "hasil per tenaga atau waktu"], ["Kesenjangan digital", "perbedaan kesempatan"]],
           "act": ["Mewawancarai pelaku usaha", "Menimbang dampak", "Mengusulkan perlindungan"]},
 "F.3.2": {"t": "Memahami persoalan KA: transparansi, explainability, dan sustainability.",
           "ev": "Murid mampu memeriksa keterbukaan sistem, mencari alasan hasil, dan membandingkan pemakaian energi.",
           "ex": "Model benar 94% karena membaca huruf penanda, bukan paru-paru.", "lang": [["Keterjelasan", "alasan dapat diterangkan"], ["Keberlanjutan", "hemat bagi masa depan"]],
           "act": ["Menilai keterbukaan", "Mencari alasan hasil", "Menghitung energi"]},
 "F.3.3": {"t": "Memanfaatkan Kecerdasan Artifisial untuk melakukan pemecahan masalah kompleks.",
           "ev": "Murid mampu memecah masalah, merangkai beberapa kemampuan KA, dan memeriksa keluarannya.",
           "ex": "Sisa makanan asrama turun dari 45 menjadi 18 kg.", "lang": [["Rantai alat", "hasil menjadi masukan berikutnya"], ["Verifikasi", "pemeriksaan dengan sumber asli"]],
           "act": ["Memecah masalah", "Merangkai alat", "Memeriksa hasil"]},
 "F.3.4": {"t": "Melakukan upscaling dan integrasi model Kecerdasan Artifisial.",
           "ev": "Murid mampu menghitung beban, merancang API, menguji di tempat baru, dan menyusun pemantauan.",
           "ex": "Permintaan naik dari 200 menjadi 8.000 sehari, yaitu 40 kali.", "lang": [["Penskalaan", "perluasan pelayanan"], ["API", "jalan antaraplikasi"]],
           "act": ["Menghitung beban", "Merancang API", "Menyusun pemantauan"]},
}

PANDUAN = {
 "sumber": "Panduan Mata Pelajaran Koding dan Kecerdasan Artifisial (Pusat Kurikulum dan Pembelajaran, 2025), Contoh Alur Tujuan Pembelajaran Fase F SMA/MA",
 "lblPK": "Capaian per elemen",
 "cpPK": "Pada akhir Fase F, murid menerapkan prediksi berdasarkan data, mengevaluasi dan menyebarluaskan konten digital serta memadukannya dalam aplikasi, memahami dan mengembangkan aplikasi IoT, memahami dan menerapkan mahadata, memahami dampak KA terhadap ekonomi dan bidang lain beserta persoalan transparansi, keterjelasan, dan keberlanjutan, memanfaatkan KA untuk masalah kompleks, serta melakukan penskalaan dan integrasi model KA.",
 "lblKP": "Praktik Koding dan KA", "lblKPs": "Praktik Koding dan KA",
 "cpKP": "Murid berkolaborasi mengenali persoalan, merancang dan menguji artefak komputasional, mengolah data, memakai KA secara etis, dan mengomunikasikan hasilnya.",
 "tp": [
  {"k": "ATP 13", "t": "Menerapkan prediksi berdasarkan data.", "lms": ["F.1.1"], "unit": [1]},
  {"k": "ATP 14", "t": "Mengevaluasi dampak dan efektivitas konten digital.", "lms": ["F.2.1"], "unit": [2]},
  {"k": "ATP 15", "t": "Menerapkan diseminasi konten digital pada audiens profesional.", "lms": ["F.2.2"], "unit": [3]},
  {"k": "ATP 16", "t": "Menerapkan integrasi konten digital dalam pengembangan aplikasi.", "lms": ["F.2.3"], "unit": [4]},
  {"k": "ATP 17", "t": "Memahami Internet-of-Things.", "lms": ["F.1.2"], "unit": [5]},
  {"k": "ATP 18", "t": "Menerapkan pengembangan aplikasi Internet-of-Things.", "lms": ["F.1.3"], "unit": [6]},
  {"k": "ATP 19", "t": "Memahami konsep teknologi mahadata (big data).", "lms": ["F.1.4"], "unit": [7]},
  {"k": "ATP 20", "t": "Menerapkan mahadata.", "lms": ["F.1.5"], "unit": [8]},
  {"k": "ATP 21", "t": "Memahami dampak Kecerdasan Artifisial terhadap ekonomi dan bidang lainnya.", "lms": ["F.3.1"], "unit": [9]},
  {"k": "ATP 22", "t": "Memahami persoalan dalam Kecerdasan Artifisial mencakup transparansi, explainability, dan sustainability.", "lms": ["F.3.2"], "unit": [10]},
  {"k": "ATP 23", "t": "Memanfaatkan Kecerdasan Artifisial untuk melakukan pemecahan masalah kompleks.", "lms": ["F.3.3"], "unit": [11]},
  {"k": "ATP 24", "t": "Melakukan upscaling dan integrasi model Kecerdasan Artifisial.", "lms": ["F.3.4"], "unit": [12]},
 ],
 "kp": [["Mengenali persoalan", "merumuskan pertanyaan, pengguna, dan data yang diperlukan"], ["Merancang dan menguji", "membuat prediksi, aplikasi, atau rantai alat, lalu mengujinya"], ["Mengomunikasikan", "menyajikan hasil, sumber, dan batasnya kepada pihak yang dapat bertindak"]],
 "dpl": {"1": ["Penalaran Kritis", "Kemandirian", "Kewargaan"], "2": ["Penalaran Kritis", "Komunikasi", "Kreativitas"], "3": ["Komunikasi", "Kolaborasi", "Kewargaan"],
         "4": ["Kreativitas", "Kewargaan", "Penalaran Kritis"], "5": ["Penalaran Kritis", "Kolaborasi", "Kewargaan"], "6": ["Kolaborasi", "Kreativitas", "Kewargaan"],
         "7": ["Penalaran Kritis", "Kolaborasi", "Komunikasi"], "8": ["Penalaran Kritis", "Kewargaan", "Komunikasi"], "9": ["Kewargaan", "Penalaran Kritis", "Komunikasi"],
         "10": ["Penalaran Kritis", "Kewargaan", "Kemandirian"], "11": ["Penalaran Kritis", "Kolaborasi", "Kreativitas"], "12": ["Kolaborasi", "Kreativitas", "Komunikasi"]},
}

PENGAYAAN = {
 1: "Gabungkan prediksi dan IoT: rancang sistem peringatan untuk satu kerugian di sekitar sekolah, uji dengan data buatan, hitung peringatan palsunya, lalu sampaikan kepada pihak yang berwenang dalam ringkasan satu halaman.",
 2: "Pilih satu masalah daerah yang memerlukan beberapa sumber data dan kemampuan KA. Rancang rantai solusinya, tulis label keterbukaan untuk setiap alat, dan hitung beban jika dipakai di seluruh kecamatan.",
}

RUB = [["Pemahaman konsep", ["Konsep tepat dan dijelaskan dengan contoh sendiri", "Konsep tepat", "Sebagian keliru", "Belum memahami"]],
       ["Rancangan dan pengujian", ["Diuji pada beberapa keadaan dan diperbaiki dengan data", "Diuji dan diperbaiki sekali", "Diuji sebagian", "Belum diuji"]],
       ["Data dan etika KA", ["Data berizin, orang terlindungi, dan batasnya dijelaskan", "Data berizin dan orang terlindungi", "Ada bagian yang belum aman", "Mengabaikan izin dan etika"]],
       ["Kerja sama dan komunikasi", ["Peran adil dan pesan mendorong tindakan", "Peran terbagi dan pesan jelas", "Kurang terbagi", "Belum bekerja sama"]]]

BADGE = "Dari data menjadi tindakan!"
RNOTE = "Sebutkan selalu rentang, sumber, dan batas hasilmu."
FOOT = "Teknologi yang baik memberi tahu lebih awal, menjelaskan alasannya, dan menyerahkan keputusan kepada manusia."
PHR = [["Menyatakan prediksi", ["Saya memperkirakan … dengan rentang …", "Prediksi ini dapat meleset jika …"]], ["Meyakinkan pengambil keputusan", ["Masalah utamanya adalah …", "Kami meminta … sebelum …"]],
       ["Memeriksa KA", ["Alasan model memberi hasil ini adalah …", "Sumber aslinya menunjukkan …"]], ["Menimbang dampak", ["Pihak yang diuntungkan adalah …, yang dirugikan …", "Haknya dapat dilindungi dengan …"]]]

RPMCFG = {"nama": "Koding dan Kecerdasan Artifisial", "fase": "KKA Fase F", "kelas": "XII", "fh": "F",
 "kesiapan0": "Murid sudah mempelajari pemecahan masalah kompleks, pemrograman berorientasi objek, basis data, dasar pembelajaran mesin, dan pengembangan model di Kelas XI, tetapi masih perlu memperkuat kemampuan memprediksi dengan jujur, menggabungkan data, menguji di keadaan nyata, dan meyakinkan pengambil keputusan.",
 "gaya": "Sebagian murid lebih mudah belajar lewat simulasi data dan kartu, sebagian lewat praktik di laboratorium, dan sebagian lewat pemaparan serta diskusi kasus.",
 "karakter": "Materi mengarah pada penerapan nyata: murid memprediksi kebutuhan, mengukur dampak konten, merancang peringatan, menggabungkan data, dan memperluas model. Setiap kegiatan memiliki pilihan simulasi bagi kelas dengan perangkat terbatas.",
 "groups": [
  {"u": [1, 5, 6, 7, 8], "situs": "laboratorium komputer, puskesmas, dan lingkungan sekitar sekolah", "lintas": "Matematika (statistika), Geografi (kebencanaan), dan Biologi (kesehatan)."},
  {"u": [2, 3, 4], "situs": "laboratorium komputer, ruang rapat, dan tempat bersejarah", "lintas": "Bahasa Indonesia (pemaparan), Sejarah (cerita tempat), dan Seni Budaya (gambar dan suara)."},
  {"u": [9, 10, 11, 12], "situs": "laboratorium komputer, kantin, dan usaha kecil di sekitar sekolah", "lintas": "Ekonomi (usaha dan biaya), PPKn (hak dan keadilan), dan Matematika (persentase)."}],
 "metode": "simulasi data, praktik pengembangan aplikasi, uji A/B, studi kasus, diskusi etika, pemaparan, dan proyek.",
 "kemitraan": "murid bekerja berpasangan atau berkelompok 3–5 orang; petugas puskesmas, pelaku usaha, dan pengelola kantin sebagai mitra; guru Matematika dan Bahasa Indonesia sebagai pendamping; warga membantu menentukan ambang dan kebutuhan.",
 "budaya": "jujur tentang ketidakpastian, melindungi data orang, berani diuji, dan menyelesaikan sampai berdampak.",
 "menanya": "Menanya: kelompok merumuskan pertanyaan, data, penerima manfaat, dan akibat jika hasilnya keliru.",
 "selidik": "Mencoba: kelompok menghitung, merangkai, atau mensimulasikan, lalu membandingkan hasilnya dengan kenyataan.",
 "refl_isi": "prediksi yang meleset, orang yang belum terlayani, dan perbaikan yang akan dilakukan",
 "obs": ["Ketelitian", "Kolaborasi", "Ketepatan rancangan", "Etika data dan KA", "Komunikasi"],
 "refl_murid": ["Bagian mana dari prediksi atau rancangan saya yang meleset?", "Siapa yang belum terlayani oleh karya saya?", "Apa yang akan saya jelaskan lebih jujur lain kali?"]}
