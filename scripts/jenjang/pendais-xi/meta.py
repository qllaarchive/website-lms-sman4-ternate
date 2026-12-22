NAMA = "PAI"
# Berkas PAI Kelas X dipertahankan apa adanya; rangka jenjang diambil dari PJOK yang sudah memakai fitur terbaru (sama-sama 3 JP).
BASE = "pjok"
BASE_SUB = [
 ("Selamat datang di kelas PJOK. Dari lapangan futsal sampai pantai Ternate: pelajari teknik, coba Lab Maya, dan jadilah remaja yang bugar dan sportif!",
  "Selamat datang di kelas Pendidikan Agama Islam dan Budi Pekerti. Pahami, amalkan, dan renungkan: jelajahi materi dan raih tujuan belajarmu!"),
 ('role:"Guru PJOK"', 'role:"Guru Pendidikan Agama Islam"'),
 ('font-family:"Nunito",system-ui', 'font-family:"Nunito","Scheherazade New",system-ui'),
 ("Kelompok memahami teknik, aturan, dan prinsip kebugaran yang terkait dengan kasus", "Kelompok memahami ajaran Islam yang terkait dengan kasus"),
 ("Panduan Mata Pelajaran Pendidikan Jasmani, Olahraga, dan Kesehatan (BSKAP, 2025)", "Capaian Pembelajaran PAI dan Budi Pekerti (BSKAP 046/2025)"),
 ("glosariumku-pjok", "glosariumku-pai"), ('"pjok"', '"pai"'), ('"pjk"', '"pai"'), ("_pjk_v1", "_pai_v1"), ("PJOK", "PAI"), ("pjok", "PAI"),
]
BASE_KEEP = ["CALENDAR", "DIAG", "FLOWC", "WHACK_STRONG", "WHACK_WEAK", "CAMP", "CHART_CATS"]

ELEMENTS = {
 "1": {"name": "Al-Qur’an Hadis & Akidah", "id": "Ayat, Hadis, dan Cabang Iman", "key": "e1", "icon": "📖",
       "cp": "Murid memahami ayat Al-Qur’an dan hadis tentang pentingnya berpikir kritis, ilmu pengetahuan dan teknologi, memelihara kehidupan manusia, dan moderasi beragama; serta memahami beberapa cabang iman."},
 "2": {"name": "Akhlak & Fikih", "id": "Adab, Khotbah, Dakwah, dan Muamalah", "key": "e2", "icon": "⚖️",
       "cp": "Murid memahami manfaat menghindari penyakit sosial, adab bermasyarakat, dan etika digital dalam Islam; serta memahami ketentuan khotbah, tablig, dakwah, dan muamalah."},
 "3": {"name": "Sejarah Peradaban Islam", "id": "Tokoh Ulama dan Pusat Ilmu", "key": "e3", "icon": "🕌",
       "cp": "Murid memahami peran tokoh ulama dalam perkembangan peradaban Islam di dunia."},
}

TP = {
 "F.1.1": {"t": "Menganalisis QS Ali ‘Imran/3: 190–191 dan hadis tentang berpikir kritis serta menerapkannya.",
           "ev": "Murid mampu menjelaskan kandungan ayat, menghubungkan zikir dengan pikir, dan memeriksa kebenaran sebuah kabar.",
           "ex": "Gerhana dijelaskan sebagai tanda kebesaran Allah dan peristiwa alam, bukan karena kematian seseorang.", "lang": [["Ulul albab", "orang yang berakal sehat"], ["Tafakur", "merenungkan ciptaan Allah"]],
           "act": ["Membaca ayat dengan tartil", "Mengamati alam", "Memeriksa kabar"]},
 "F.1.2": {"t": "Menganalisis QS ar-Rahman/55: 33, QS al-‘Alaq/96: 1–5, dan hadis tentang ilmu pengetahuan dan teknologi.",
           "ev": "Murid mampu menjelaskan kandungan ayat dan menilai manfaat serta bahaya sebuah teknologi.",
           "ex": "Dua ratus orang memakai 5 liter air wudu, jadi 1.000 liter dapat disaring untuk taman.", "lang": [["Sulthan", "kekuatan atau kemampuan"], ["Maslahat", "kebaikan yang nyata"]],
           "act": ["Mengukur pemakaian air", "Merancang alat", "Menilai maslahat"]},
 "F.1.3": {"t": "Menganalisis cabang iman: menepati janji, mensyukuri nikmat, memelihara lisan, dan menutup aib.",
           "ev": "Murid mampu menjelaskan empat cabang iman, menentukan sikap pada kasus sehari-hari, dan mengetahui batas menutup aib.",
           "ex": "Kesulitan Yusuf disampaikan kepada wali kelas dengan izinnya, bukan diceritakan di kelas.", "lang": [["Syukur", "mengakui dan memakai nikmat dengan benar"], ["Aib", "kekurangan yang memalukan"]],
           "act": ["Menganalisis kasus", "Membuat pohon iman", "Menjaga kebiasaan 21 hari"]},
 "F.1.4": {"t": "Menganalisis QS al-Ma’idah/5: 32 dan hadis tentang memelihara kehidupan manusia.",
           "ev": "Murid mampu menjelaskan kandungan ayat, memetakan bahaya, dan memilih pertolongan yang benar.",
           "ex": "Dua puluh pendonor menyumbang 7.000 ml darah tanpa membedakan suku dan agama penerimanya.", "lang": [["Hifz an-nafs", "menjaga jiwa"], ["Ukhuwah insaniyah", "persaudaraan sesama manusia"]],
           "act": ["Memetakan bahaya di sekolah", "Membuat kartu darurat", "Berlatih menolong"]},
 "F.1.5": {"t": "Menganalisis QS Yunus/10: 40–41 dan ayat lain tentang toleransi serta mempraktikkannya.",
           "ev": "Murid mampu membedakan urusan akidah dan urusan sosial serta bekerja sama secara adil.",
           "ex": "Pekerjaan jembatan berhenti ketika azan dan ketika lonceng gereja berbunyi.", "lang": [["Tasamuh", "toleransi"], ["Akidah", "keyakinan pokok"]],
           "act": ["Menimbang kejadian", "Mewawancarai teman", "Merancang kegiatan bersama"]},
 "F.2.1": {"t": "Menganalisis bahaya perkelahian antarpelajar, minuman keras, narkoba, dan judi serta cara menghindarinya.",
           "ev": "Murid mampu menjelaskan larangan dan akibat penyakit sosial serta berlatih menolak ajakan buruk.",
           "ex": "Kemenangan Rp50.000 berubah menjadi kehilangan Rp3.400.000 dalam dua bulan.", "lang": [["Khamar", "setiap yang memabukkan"], ["Maisir", "judi"]],
           "act": ["Memetakan rantai masalah", "Berlatih menolak", "Membuat kampanye"]},
 "F.2.2": {"t": "Menganalisis ketentuan khotbah, tablig, dan dakwah serta mempraktikkannya.",
           "ev": "Murid mampu menjelaskan rukun khotbah, menyusun naskah, dan menyampaikan pesan dengan santun.",
           "ex": "Khotbah tujuh menit tentang sampah diikuti gerakan yang tumbuh dari 6 menjadi 40 orang.", "lang": [["Khatib", "orang yang berkhotbah"], ["Tablig", "menyampaikan ajaran Islam"]],
           "act": ["Menulis naskah", "Berlatih di mimbar", "Memimpin gerakan kebaikan"]},
 "F.2.3": {"t": "Menganalisis adab bermasyarakat: bertetangga, bertamu, bermusyawarah, dan memakai ruang umum.",
           "ev": "Murid mampu menyelesaikan gangguan bertetangga dengan salam, izin, dan musyawarah.",
           "ex": "Suara pesta dibatasi sampai pukul 22.00 setelah warga bermusyawarah.", "lang": [["Musyawarah", "bertukar pendapat untuk memutuskan bersama"], ["Adab", "tata krama yang baik"]],
           "act": ["Bermain peran musyawarah", "Mengamati lingkungan", "Menyusun piagam adab"]},
 "F.2.4": {"t": "Menganalisis QS al-Hujurat/49: 6, 11, dan 12 sebagai pedoman etika digital.",
           "ev": "Murid mampu menerapkan tabayyun, menjaga privasi, dan memperbaiki kesalahan di media sosial.",
           "ex": "Satu tuduhan yang belum diperiksa masuk ke 11 grup dalam tujuh menit.", "lang": [["Tabayyun", "memeriksa kebenaran berita"], ["Tajassus", "mencari-cari kesalahan"]],
           "act": ["Membedah unggahan", "Menyaring pesan", "Menyusun kode etik grup"]},
 "F.2.5": {"t": "Menganalisis ketentuan muamalah pada bank, asuransi, dan koperasi syariah.",
           "ev": "Murid mampu membedakan akad, menghitung angsuran dan bagi hasil, serta mengenali riba, gharar, dan maisir.",
           "ex": "Mesin Rp12.000.000 dijual Rp13.800.000 dan diangsur Rp1.150.000 selama 12 bulan.", "lang": [["Murabahah", "jual beli dengan keuntungan yang disebutkan"], ["Tabarru‘", "dana kebajikan"]],
           "act": ["Membandingkan tawaran", "Menghitung angsuran", "Menyusun akad"]},
 "F.3.1": {"t": "Menganalisis peran tokoh ulama dalam perkembangan peradaban Islam di dunia.",
           "ev": "Murid mampu membandingkan sumber, menjelaskan karya tokoh, dan memilih kebiasaan yang akan ditiru.",
           "ex": "Imam al-Bukhari menempuh perjalanan dari Bukhara sampai Mesir untuk memeriksa hadis.", "lang": [["Ulama", "orang berilmu yang mengamalkan"], ["Rihlah ilmiah", "perjalanan mencari ilmu"]],
           "act": ["Membandingkan sumber", "Membuat garis waktu", "Memandu pameran"]},
 "F.3.2": {"t": "Menganalisis pusat ilmu dalam peradaban Islam, sebab kemajuan dan kemundurannya, serta pelajarannya.",
           "ev": "Murid mampu membandingkan Baghdad, Cordoba, dan Kairo serta merancang budaya ilmu di sekolah.",
           "ex": "Baitul Hikmah menerjemahkan buku Yunani, Persia, dan India, lalu ilmuwannya mengembangkannya.", "lang": [["Baitul Hikmah", "pusat ilmu di Baghdad"], ["Ijtihad", "usaha sungguh-sungguh mencari jawaban"]],
           "act": ["Membandingkan pusat ilmu", "Menghidupkan pojok hikmah", "Mengukur budaya baca"]},
}

PANDUAN = {
 "sumber": "Capaian Pembelajaran Pendidikan Agama Islam dan Budi Pekerti Fase F (Keputusan Kepala BSKAP Nomor 046/H/KR/2025); pembagian materi disusun untuk Kelas XI SMA Negeri 4 Kota Ternate",
 "lblPK": "Al-Qur’an Hadis, Akidah, Akhlak, Fikih & Sejarah Peradaban Islam",
 "cpPK": "Pada akhir Fase F, murid memahami ayat Al-Qur’an dan hadis tentang berpikir kritis, ilmu pengetahuan dan teknologi, memelihara kehidupan manusia, dan moderasi beragama; memahami beberapa cabang iman; memahami manfaat menghindari penyakit sosial, adab bermasyarakat, dan etika digital; memahami ketentuan khotbah, tablig, dakwah, dan muamalah; serta memahami peran tokoh ulama dalam perkembangan peradaban Islam di dunia.",
 "lblKP": "Pengamalan nilai", "lblKPs": "Pengamalan",
 "cpKP": "Pengamalan nilai menyatu dalam setiap unit: membaca ayat dengan tartil, memahami maknanya, menghubungkannya dengan peristiwa nyata, lalu membiasakannya di rumah, sekolah, dan masyarakat.",
 "tp": [
  {"k": "ATP 1", "t": "Memahami ayat Al-Qur’an dan hadis tentang berpikir kritis serta ilmu pengetahuan dan teknologi.", "lms": ["F.1.1", "F.1.2"], "unit": [1, 2]},
  {"k": "ATP 2", "t": "Memahami beberapa cabang iman.", "lms": ["F.1.3"], "unit": [3]},
  {"k": "ATP 3", "t": "Memahami manfaat menghindari penyakit sosial.", "lms": ["F.2.1"], "unit": [4]},
  {"k": "ATP 4", "t": "Memahami ketentuan khotbah, tablig, dan dakwah.", "lms": ["F.2.2"], "unit": [5]},
  {"k": "ATP 5", "t": "Memahami peran tokoh ulama dalam perkembangan peradaban Islam di dunia.", "lms": ["F.3.1", "F.3.2"], "unit": [6, 12]},
  {"k": "ATP 6", "t": "Memahami ayat Al-Qur’an dan hadis tentang memelihara kehidupan manusia dan toleransi sebagai dasar moderasi beragama.", "lms": ["F.1.4", "F.1.5"], "unit": [7, 8]},
  {"k": "ATP 7", "t": "Memahami adab bermasyarakat dan etika digital dalam Islam.", "lms": ["F.2.3", "F.2.4"], "unit": [9, 10]},
  {"k": "ATP 8", "t": "Memahami ketentuan muamalah.", "lms": ["F.2.5"], "unit": [11]},
 ],
 "kp": [["Membaca dan memahami", "membaca ayat, mencari makna, dan memeriksa sumber"], ["Menghubungkan dan menilai", "memakai dalil untuk menilai peristiwa nyata"], ["Mengamalkan", "membiasakan nilai dan menilai diri dengan jujur"]],
 "dpl": {"1": ["Keimanan dan Ketakwaan terhadap Tuhan YME", "Penalaran Kritis", "Kemandirian"], "2": ["Keimanan dan Ketakwaan terhadap Tuhan YME", "Penalaran Kritis", "Kreativitas"], "3": ["Keimanan dan Ketakwaan terhadap Tuhan YME", "Kemandirian", "Komunikasi"],
         "4": ["Keimanan dan Ketakwaan terhadap Tuhan YME", "Kesehatan", "Kemandirian"], "5": ["Keimanan dan Ketakwaan terhadap Tuhan YME", "Komunikasi", "Kreativitas"], "6": ["Penalaran Kritis", "Kolaborasi", "Komunikasi"],
         "7": ["Keimanan dan Ketakwaan terhadap Tuhan YME", "Kesehatan", "Kewargaan"], "8": ["Keimanan dan Ketakwaan terhadap Tuhan YME", "Kewargaan", "Kolaborasi"], "9": ["Keimanan dan Ketakwaan terhadap Tuhan YME", "Kewargaan", "Komunikasi"],
         "10": ["Keimanan dan Ketakwaan terhadap Tuhan YME", "Penalaran Kritis", "Komunikasi"], "11": ["Keimanan dan Ketakwaan terhadap Tuhan YME", "Penalaran Kritis", "Kolaborasi"], "12": ["Penalaran Kritis", "Kreativitas", "Kolaborasi"]},
}

PENGAYAAN = {
 1: "Pilih satu ulama atau tokoh agama di Ternate. Wawancarai beliau atau keluarganya tentang cara menuntut ilmu dan berdakwah. Tulis kisahnya dalam dua halaman, bandingkan dengan satu ulama dunia yang kamu pelajari, lalu simpulkan dua kebiasaan yang ingin kamu tiru.",
 2: "Bandingkan dua produk pembiayaan yang diiklankan di media sosial. Periksa akad, seluruh biaya, izin lembaga, dan bahasa iklannya. Tulis penilaianmu berdasarkan ketentuan muamalah serta etika digital, lengkap dengan satu saran bagi calon pembeli.",
}

RUB = [["Kebenaran dalil dan sumber", ["Ayat, hadis, dan data benar serta sumbernya lengkap", "Dalil dan data benar", "Ada bagian yang keliru atau tanpa sumber", "Tidak memakai dalil atau sumber"]],
       ["Hubungan dengan kehidupan", ["Kasus nyata dianalisis mendalam dan solusinya dapat dilakukan", "Kasus nyata dianalisis dengan jelas", "Hubungan masih umum", "Tidak dihubungkan"]],
       ["Kreativitas dan penyajian", ["Menarik, jelas, dan bahasanya santun", "Jelas dan santun", "Kurang rapi", "Sulit dipahami"]],
       ["Kerja sama dan kejujuran", ["Tugas terbagi adil, saling menghargai, dan catatan jujur", "Tugas terbagi dan catatan jujur", "Sebagian anggota kurang terlibat", "Tidak bekerja sama"]]]

BADGE = "Baca, pahami, amalkan!"
RNOTE = "Ilmu diamalkan, bukan disimpan!"
FOOT = "Iman tumbuh bersama ilmu dan amal."
PHR = [["Menyebut dalil", ["Dalam QS … ayat … Allah mengajarkan …", "Rasulullah saw. menjelaskan bahwa … (HR …)"]], ["Menilai peristiwa", ["Peristiwa ini sesuai dengan … karena …", "Sikap yang lebih tepat adalah …"]],
       ["Berbeda pendapat dengan santun", ["Saya menghargai pendapat itu, tetapi …", "Bolehkah saya menambahkan …?"]], ["Mengamalkan", ["Mulai pekan ini saya akan …", "Kebiasaan yang ingin saya perbaiki adalah …"]]]

RPMCFG = {"nama": "Pendidikan Agama Islam dan Budi Pekerti", "fase": "Pendidikan Agama Islam dan Budi Pekerti Fase F", "kelas": "XI", "fh": "F",
 "kesiapan0": "Murid sudah mempelajari ayat dan hadis pilihan, akhlak, dasar ekonomi syariah, dan sejarah Islam Nusantara di Kelas X, tetapi kemampuan membaca Al-Qur’an dan menghubungkan dalil dengan kasus nyata masih beragam.",
 "gaya": "Sebagian murid lebih mudah belajar dengan menyimak bacaan dan kisah, sebagian dengan berdiskusi, dan sebagian dengan praktik seperti khotbah, musyawarah, dan kegiatan sosial.",
 "karakter": "Materi memadukan pengetahuan, sikap, dan praktik: murid membaca ayat, memahami maknanya, menilai peristiwa di Ternate, lalu membiasakan nilainya. Perbedaan pendapat ulama disampaikan secara adil.",
 "groups": [
  {"u": [1, 2, 3], "situs": "musala, laboratorium, dan halaman sekolah", "lintas": "Fisika (gejala alam), Informatika (teknologi), serta Bahasa Indonesia (memeriksa informasi)."},
  {"u": [4, 5, 6, 12], "situs": "musala, perpustakaan, dan ruang pameran", "lintas": "Sejarah (peradaban), Bahasa Indonesia (pidato), serta PJOK (kesehatan remaja)."},
  {"u": [7, 8, 9, 10, 11], "situs": "lingkungan sekolah, rumah, dan koperasi", "lintas": "PKn (hidup rukun), Informatika (media sosial), serta Ekonomi (lembaga keuangan)."}],
 "metode": "tadarus singkat, diskusi, studi kasus, bermain peran, praktik khotbah, dan proyek.",
 "kemitraan": "murid bekerja berkelompok 4–5 orang; imam masjid, penyuluh agama, petugas kesehatan, atau pengurus koperasi syariah sebagai narasumber; guru BK mendampingi materi yang peka; orang tua menguatkan pembiasaan di rumah.",
 "budaya": "membuka pelajaran dengan doa dan tadarus, menghargai perbedaan pendapat, menjaga rahasia teman, dan berbicara santun.",
 "menanya": "Menanya: kelompok merumuskan pertanyaan tentang makna ayat, sebab peristiwa, dan sikap yang tepat, lalu menentukan sumber yang akan dibaca.",
 "selidik": "Mencari dan mencoba: kelompok membaca ayat dan penjelasannya, membandingkan sumber, menganalisis kasus, atau mempraktikkan ketentuan yang dipelajari.",
 "refl_isi": "makna ayat yang paling berkesan, sikap yang perlu diperbaiki, dan amal yang akan dibiasakan",
 "obs": ["Partisipasi", "Kolaborasi", "Kesantunan", "Kejujuran", "Komunikasi"],
 "refl_murid": ["Ayat atau hadis mana yang paling menyentuh saya?", "Sikap apa yang ingin saya perbaiki?", "Kebaikan kecil apa yang akan saya lakukan pekan ini?"]}
