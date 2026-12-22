NAMA = "PAI"
from pai_base import BASE, BASE_SUB, BASE_KEEP  # noqa: F401

ELEMENTS = {
 "1": {"name": "Al-Qur’an Hadis & Akidah", "id": "Moderasi, Iman–Islam–Ihsan, dan Cabang Iman", "key": "e1", "icon": "📖",
       "cp": "Murid memahami ayat Al-Qur’an dan hadis tentang moderasi beragama; memahami keterkaitan antara iman, Islam, dan ihsan; serta memahami beberapa cabang iman."},
 "2": {"name": "Akhlak & Fikih", "id": "Munakahat, Mawaris, Muamalah, dan Penyakit Sosial", "key": "e2", "icon": "⚖️",
       "cp": "Murid memahami ketentuan munakahat, mawaris, dan muamalah; serta memahami manfaat menghindari penyakit sosial."},
 "3": {"name": "Sejarah Peradaban Islam", "id": "Tokoh Pembaru dan Organisasi Islam", "key": "e3", "icon": "🕌",
       "cp": "Murid memahami peran tokoh ulama dalam perkembangan peradaban Islam di dunia dan peran organisasi-organisasi Islam di Indonesia."},
}

TP = {
 "F.1.1": {"t": "Menganalisis QS al-Baqarah/2: 143 dan hadis tentang moderasi beragama serta menerapkannya.",
           "ev": "Murid mampu menjelaskan kandungan ayat, membedakan sikap adil dengan guluw dan tafrit, serta memberi contoh moderasi.",
           "ex": "Musik malam budaya berhenti ketika azan Isya, lalu acara dilanjutkan dengan sopan.", "lang": [["Ummatan wasathan", "umat yang adil dan di tengah"], ["Guluw", "berlebih-lebihan dalam beragama"]],
           "act": ["Membaca ayat dengan tartil", "Menyusun garis sikap", "Berdialog antarkelompok"]},
 "F.1.2": {"t": "Menganalisis hadis Jibril tentang keterkaitan iman, Islam, dan ihsan.",
           "ev": "Murid mampu menjelaskan rukun iman, rukun Islam, dan ihsan serta mewujudkannya dalam ibadah dan pekerjaan.",
           "ex": "Fondasi musala dirapikan walaupun akan tertimbun tanah karena Allah melihat.", "lang": [["Ihsan", "berbuat baik seakan-akan melihat Allah"], ["Muraqabah", "merasa selalu diawasi Allah"]],
           "act": ["Membaca hadis Jibril", "Membuat rumah iman", "Bekerja dengan ihsan sepekan"]},
 "F.1.3": {"t": "Menganalisis cabang iman: jujur, amanah, malu, dan sabar serta membiasakannya.",
           "ev": "Murid mampu menentukan cabang iman yang diuji dan mengambil keputusan yang jujur pada keadaan sulit.",
           "ex": "Dompet berisi Rp2.300.000 dikembalikan walaupun tidak ada kamera di dek kapal.", "lang": [["Amanah", "kepercayaan yang ditunaikan"], ["Malu", "rasa yang menahan perbuatan buruk"]],
           "act": ["Membahas persimpangan", "Menjalankan kantin kejujuran", "Menulis jurnal keputusan"]},
 "F.2.1": {"t": "Menganalisis ketentuan pernikahan dalam Islam: hukum, rukun, syarat, mahar, mahram, dan pencatatan.",
           "ev": "Murid mampu memeriksa kelayakan rencana pernikahan menurut fikih dan aturan negara serta menjelaskan kesiapan yang diperlukan.",
           "ex": "Rencana pernikahan anak berusia 17 tahun ditunda karena batas usianya 19 tahun.", "lang": [["Mahar", "pemberian wajib kepada calon istri"], ["Mahram", "orang yang haram dinikahi"]],
           "act": ["Memeriksa rencana akad", "Mewawancarai penghulu", "Menyusun buku saku"]},
 "F.2.2": {"t": "Menganalisis hak dan kewajiban dalam keluarga serta cara menyelesaikan masalahnya.",
           "ev": "Murid mampu menjelaskan makna sakinah, mawaddah, dan rahmah, hak dan kewajiban, serta ketentuan talak, idah, dan rujuk.",
           "ex": "Papan tulis di dapur membantu keluarga membagi tugas dan bermusyawarah setiap Ahad malam.", "lang": [["Sakinah", "ketenangan dalam keluarga"], ["Idah", "masa menunggu setelah berpisah"]],
           "act": ["Bermain peran musyawarah", "Membagi tugas rumah", "Menjalankan program 14 hari"]},
 "F.2.3": {"t": "Menganalisis ketentuan mawaris: kewajiban sebelum pembagian, ahli waris, penghalang, dan bagiannya.",
           "ev": "Murid mampu mengurutkan kewajiban sebelum pembagian dan menentukan bagian ahli waris.",
           "ex": "Harta Rp90 juta dikurangi utang Rp15 juta menjadi Rp75 juta sebelum wasiat dan pembagian.", "lang": [["Ashabul furudh", "ahli waris dengan bagian tertentu"], ["Asabah", "ahli waris penerima sisa"]],
           "act": ["Membuat pohon ahli waris", "Menyusun bagan alur", "Menjelaskan kepada keluarga"]},
 "F.2.4": {"t": "Menghitung pembagian warisan dan menyelesaikan perbedaan dengan musyawarah.",
           "ev": "Murid mampu menghitung bagian setiap ahli waris, memeriksa jumlahnya, dan menulis kesepakatan yang rela.",
           "ex": "Dari Rp96 juta, istri menerima 12 juta, anak laki-laki 42 juta, dan dua anak perempuan masing-masing 21 juta.", "lang": [["Asal masalah", "penyebut untuk menghitung bagian"], ["Perdamaian", "kesepakatan setelah hak diketahui"]],
           "act": ["Menghitung bertahap", "Memeriksa jumlah", "Menulis kesepakatan"]},
 "F.2.5": {"t": "Menganalisis transaksi digital menurut ketentuan muamalah.",
           "ev": "Murid mampu menilai akad, biaya, izin, dan risiko belanja daring, bayar nanti, pinjaman daring, serta dompet digital.",
           "ex": "Sepatu Rp400.000 akhirnya dibayar Rp1.180.000 karena denda dan pinjaman bertumpuk.", "lang": [["Khiyar", "hak memilih dalam jual beli"], ["Gharar", "ketidakjelasan yang merugikan"]],
           "act": ["Membedah transaksi", "Menghitung biaya", "Membuka klinik belanja"]},
 "F.2.6": {"t": "Menganalisis bahaya korupsi, suap, perundungan, dan kekerasan serta cara mencegahnya.",
           "ev": "Murid mampu menemukan selisih laporan, menjelaskan dalil larangannya, dan memilih cara melapor yang benar.",
           "ex": "Laporan menyebut 400 sak semen, tetapi yang datang hanya 260 sak.", "lang": [["Gulul", "mengambil harta bersama secara khianat"], ["Risywah", "suap"]],
           "act": ["Mengaudit laporan", "Membuat papan terbuka", "Berlatih menengahi masalah"]},
 "F.3.1": {"t": "Menganalisis peran tokoh ulama pembaru dalam perkembangan peradaban Islam di dunia.",
           "ev": "Murid mampu membandingkan gagasan tokoh, kritik terhadapnya, dan pengaruhnya bagi Indonesia.",
           "ex": "Majalah al-Manar dari Kairo dibaca para pelajar dan ulama di Nusantara pada awal abad ke-20.", "lang": [["Tajdid", "pembaruan pemahaman dan pengamalan"], ["Khurafat", "kepercayaan tanpa dasar"]],
           "act": ["Memetakan gagasan", "Memerankan forum tokoh", "Menyusun usul nyata"]},
 "F.3.2": {"t": "Menganalisis sejarah dan peran organisasi-organisasi Islam di Indonesia.",
           "ev": "Murid mampu mengurutkan berdirinya organisasi, menjelaskan tokoh dan pengabdiannya, serta menilai secara adil.",
           "ex": "Muhammadiyah berdiri pada 1912, Persis 1923, NU 1926, dan Alkhairaat 1930.", "lang": [["Amal usaha", "lembaga pelayanan milik organisasi"], ["Ukhuwah islamiyah", "persaudaraan sesama muslim"]],
           "act": ["Membuat peta pengabdian", "Mewawancarai pengurus", "Menyusun garis waktu"]},
 "F.3.3": {"t": "Merancang dan melaksanakan aksi pengabdian yang meneladani organisasi Islam.",
           "ev": "Murid mampu menyusun rencana dari data, mencatat dengan amanah, mengevaluasi, dan menyiapkan penerus.",
           "ex": "Setelah 30 hari, 31 dari 45 anak naik tingkat bacaannya dan adik kelas meneruskan program.", "lang": [["Istikamah", "teguh dan terus-menerus"], ["Kaderisasi", "menyiapkan penerus"]],
           "act": ["Menyurvei kebutuhan", "Menjalankan aksi 30 hari", "Menulis panduan penerus"]},
}

PANDUAN = {
 "sumber": "Capaian Pembelajaran Pendidikan Agama Islam dan Budi Pekerti Fase F (Keputusan Kepala BSKAP Nomor 046/H/KR/2025); pembagian materi disusun untuk Kelas XII SMA Negeri 4 Kota Ternate",
 "lblPK": "Al-Qur’an Hadis, Akidah, Akhlak, Fikih & Sejarah Peradaban Islam",
 "cpPK": "Pada akhir Fase F, murid memahami ayat Al-Qur’an dan hadis tentang moderasi beragama; memahami beberapa cabang iman serta keterkaitan iman, Islam, dan ihsan; memahami manfaat menghindari penyakit sosial; memahami ketentuan munakahat, mawaris, dan muamalah; serta memahami peran tokoh ulama di dunia dan peran organisasi-organisasi Islam di Indonesia.",
 "lblKP": "Pengamalan nilai", "lblKPs": "Pengamalan",
 "cpKP": "Pengamalan nilai menyatu dalam setiap unit: membaca ayat dengan tartil, memahami maknanya, menghubungkannya dengan peristiwa nyata, lalu membiasakannya di rumah, sekolah, dan masyarakat.",
 "tp": [
  {"k": "ATP 1", "t": "Memahami ayat Al-Qur’an dan hadis tentang moderasi beragama.", "lms": ["F.1.1"], "unit": [1]},
  {"k": "ATP 2", "t": "Memahami keterkaitan antara iman, Islam, dan ihsan serta beberapa cabang iman.", "lms": ["F.1.2", "F.1.3"], "unit": [2, 3]},
  {"k": "ATP 3", "t": "Memahami ketentuan munakahat.", "lms": ["F.2.1", "F.2.2"], "unit": [4, 5]},
  {"k": "ATP 4", "t": "Memahami peran tokoh ulama dalam perkembangan peradaban Islam di dunia.", "lms": ["F.3.1"], "unit": [6]},
  {"k": "ATP 5", "t": "Memahami ketentuan mawaris.", "lms": ["F.2.3", "F.2.4"], "unit": [7, 8]},
  {"k": "ATP 6", "t": "Memahami ketentuan muamalah pada transaksi masa kini.", "lms": ["F.2.5"], "unit": [9]},
  {"k": "ATP 7", "t": "Memahami manfaat menghindari penyakit sosial.", "lms": ["F.2.6"], "unit": [10]},
  {"k": "ATP 8", "t": "Memahami peran organisasi-organisasi Islam di Indonesia.", "lms": ["F.3.2", "F.3.3"], "unit": [11, 12]},
 ],
 "kp": [["Membaca dan memahami", "membaca ayat, mencari makna, dan memeriksa sumber"], ["Menghubungkan dan menghitung", "memakai dalil dan data untuk memutuskan perkara nyata"], ["Mengamalkan", "membiasakan nilai, melayani, dan menilai diri dengan jujur"]],
 "dpl": {},
}
_K = "Keimanan dan Ketakwaan terhadap Tuhan YME"
PANDUAN["dpl"] = {"1": [_K, "Kewargaan", "Penalaran Kritis"], "2": [_K, "Kemandirian", "Penalaran Kritis"], "3": [_K, "Kemandirian", "Komunikasi"],
 "4": [_K, "Penalaran Kritis", "Kesehatan"], "5": [_K, "Komunikasi", "Kolaborasi"], "6": ["Penalaran Kritis", "Kreativitas", "Komunikasi"],
 "7": [_K, "Penalaran Kritis", "Komunikasi"], "8": [_K, "Penalaran Kritis", "Kolaborasi"], "9": [_K, "Penalaran Kritis", "Kemandirian"],
 "10": [_K, "Kewargaan", "Penalaran Kritis"], "11": ["Penalaran Kritis", "Kewargaan", "Komunikasi"], "12": [_K, "Kolaborasi", "Kreativitas"]}

PENGAYAAN = {
 1: "Bacalah dua pendapat ulama tentang satu persoalan keluarga yang sering dibicarakan di masyarakat, misalnya istri yang bekerja di luar rumah. Tulis perbandingan dalil dan alasannya dalam dua halaman, lalu sampaikan sikapmu dengan bahasa yang santun.",
 2: "Susun tiga kasus waris atau transaksi digital dari peristiwa nyata yang disamarkan. Selesaikan dengan langkah yang rapi, periksa hitungannya, dan tuliskan nasihat singkat yang dapat dibaca keluarga. Mintalah guru PAI atau penyuluh agama memeriksanya.",
}

RUB = [["Kebenaran dalil dan sumber", ["Ayat, hadis, dan data benar serta sumbernya lengkap", "Dalil dan data benar", "Ada bagian yang keliru atau tanpa sumber", "Tidak memakai dalil atau sumber"]],
       ["Ketepatan analisis atau hitungan", ["Tepat, runtut, diperiksa, dan dijelaskan", "Tepat dan runtut", "Ada kesalahan kecil", "Tidak tepat"]],
       ["Kebermanfaatan dan penyajian", ["Menjawab kebutuhan nyata, jelas, dan santun", "Jelas dan bermanfaat", "Kurang jelas", "Tidak menjawab kebutuhan"]],
       ["Kerja sama dan kejujuran", ["Tugas terbagi adil, saling menghargai, dan catatan jujur", "Tugas terbagi dan catatan jujur", "Sebagian anggota kurang terlibat", "Tidak bekerja sama"]]]

BADGE = "Teguh, adil, bermanfaat!"
RNOTE = "Berilmu dulu, baru memutuskan!"
FOOT = "Manusia terbaik adalah yang paling bermanfaat."
PHR = [["Menyebut dalil", ["Dalam QS … ayat … Allah mengajarkan …", "Rasulullah saw. menjelaskan bahwa … (HR …)"]], ["Menghitung dan menjelaskan", ["Harta bersihnya … karena dikurangi …", "Bagian … adalah … sehingga menerima …"]],
       ["Berbeda pendapat dengan santun", ["Saya menghargai pendapat itu, tetapi …", "Kedua pendapat memiliki alasan, yaitu …"]], ["Mengamalkan", ["Mulai pekan ini saya akan …", "Usul nyata kami untuk sekolah adalah …"]]]

RPMCFG = {"nama": "Pendidikan Agama Islam dan Budi Pekerti", "fase": "Pendidikan Agama Islam dan Budi Pekerti Fase F", "kelas": "XII", "fh": "F",
 "kesiapan0": "Murid sudah mempelajari berpikir kritis, cabang iman, dakwah, etika digital, dan dasar muamalah di Kelas XI, tetapi masih perlu latihan menghitung waris, menilai transaksi, dan mengambil keputusan dengan dalil.",
 "gaya": "Sebagian murid lebih mudah belajar dengan kisah dan diskusi, sebagian dengan hitungan bertahap dan tabel, dan sebagian dengan bermain peran serta kegiatan sosial.",
 "karakter": "Materi menyiapkan murid memasuki masa dewasa: beragama secara adil, memahami keluarga dan waris, bertransaksi dengan aman, menolak kecurangan, dan mengabdi. Materi keluarga disampaikan secara santun dan menjaga perasaan murid.",
 "groups": [
  {"u": [1, 2, 3], "situs": "musala, lingkungan sekolah, dan rumah", "lintas": "PKn (kebangsaan), Sosiologi (perbedaan), serta Bahasa Indonesia (dialog santun)."},
  {"u": [4, 5, 7, 8, 9], "situs": "ruang kelas, KUA, dan rumah", "lintas": "Matematika (pecahan dan perbandingan), Ekonomi (transaksi), serta Biologi (kesehatan)."},
  {"u": [6, 10, 11, 12], "situs": "perpustakaan, masjid, dan lembaga sosial", "lintas": "Sejarah (organisasi dan pembaruan), PKn (antikorupsi), serta Prakarya (pengelolaan kegiatan)."}],
 "metode": "tadarus singkat, diskusi, studi kasus, latihan hitung, bermain peran, wawancara, dan proyek.",
 "kemitraan": "murid bekerja berkelompok 4–5 orang; penghulu atau penyuluh agama, pengurus organisasi Islam, dan petugas lembaga keuangan sebagai narasumber; guru BK mendampingi materi keluarga dan kekerasan; orang tua menguatkan pembiasaan di rumah.",
 "budaya": "membuka pelajaran dengan doa dan tadarus, menghargai perbedaan pendapat, menjaga rahasia keluarga teman, dan mencatat dengan jujur.",
 "menanya": "Menanya: kelompok merumuskan pertanyaan tentang makna ayat, ketentuan hukum, sebab masalah, dan sikap yang tepat, lalu menentukan sumbernya.",
 "selidik": "Mencari dan mencoba: kelompok membaca dalil dan penjelasannya, membandingkan sumber, menghitung, bermain peran, atau mengumpulkan data di masyarakat.",
 "refl_isi": "makna ayat yang paling berkesan, keputusan yang diambil, dan amal yang akan dibiasakan",
 "obs": ["Partisipasi", "Kolaborasi", "Kesantunan", "Ketelitian dan kejujuran", "Komunikasi"],
 "refl_murid": ["Ketentuan apa yang baru saya pahami?", "Keputusan apa yang akan saya ubah?", "Kebaikan apa yang akan saya teruskan setelah lulus?"]}
