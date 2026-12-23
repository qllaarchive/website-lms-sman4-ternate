"""Nama guru per kelas untuk sertifikat. Sumber: SK pembagian tugas (17 Juli 2026), dibetulkan dengan jadwal KBM 29 Juli,
jadwal supervisi Oktober, dan pemilik file nilai rapor Desember 2026. Sejarah XII-1 kosong: guru belum pasti (Nashartaty/Arwin).
Gelar hanya ditulis bila ada di dokumen sekolah. Jalankan `python3 guru.py` setelah mengubah daftar ini."""
import glob, json, os, re

N = dict(aisya="Aisya M. Rasid, S.Pd.", reni="Reny Mochtar, S.Sos.", suryani="Suryani Hi. Umar, S.Pd.", mutmaina="Mutmaina Ahmad, S.S.",
         astuti="Astuti Do. Ibrahim, S.Pd.", hartini="Hartini Siradjuddin, S.Pd., M.Pd.", muspiati="Muspiati Salampe, S.Pd.",
         rita="Ritawati A. Yusuf, S.Pd.I., M.Pd.", santi="Santi Evaria, S.Pd., M.Pd.", arwin="Arwin Lapane, S.Pd.", samsul="Samsul Bahri Adam, S.Pd.",
         nini="Nini Soleman, S.Pd.", sarita="Sarita Amir, S.Pd.", ramla="Ramla Saibi, S.Pd., M.M.", hijriah="Hijriah Yunus, S.Pd.",
         dewis="Dewi Sartika H. Bau, S.Pd., M.Pd.", faoji="Faoji Udin, S.Pd.", lia="Lia Nurmala, S.Pd., M.Pd.",
         taslim="Taslim Siolimbona, S.Pd.", salma="Wa Salma, S.Pd.", dewim="Dewi Mandansari, S.Pd., M.Pd.",
         fatma="Fatmawati T. Wahid, S.Pd.", asrini="Asrini Kasman, S.Pd.", susila="Susilawati Firman, S.Pd.", junia="Juniawanti Mahmud, S.Pd.",
         hamdan="Hamdan Kabau, S.Pd.", wan="Wan Sabtu, S.Pd.", indri="Indriyani A. Djabir, S.Pd.", nuridaw="Nurida Wahab, S.Pd., M.Pd.",
         ros="Rosnaeni, S.Pd., M.Si.", firdj="Firdaus Dj. Ibrahim, S.Pd.", yusna="Yusna Yusni Abdurrahman, S.Pd.",
         kaya="Hj. Kaya La Ege, S.Pd.", rohana="Rohana Sangaji, S.Pd.", firi="Firdaus Ibrahim, S.Pd.", hariman="Hariman Hi. Djumat, S.Pd., M.Sc.",
         alfian="Alfian Abas Gani, S.Pd.", marsan="Marsan T. Muhamad, S.Pd.", johan="Johan Umamit",
         nurham="Nurhamsa Musa, S.Pd.", nuridak="Nurida Kimilaha, S.Pd.", yusup="Muhammad Yusuf, S.Pd., M.M.", rugaya="Rugaya Abdul Hadi, S.E., M.M.",
         nursila="Nursila, S.E.", rusmina="Rusmina Umar, S.Pd.", faujia="Faujia Rajim, S.Pd.", anisa="Anisa Ahmad, S.Pd.", sarif="Sarif Sohy, S.Pd.",
         susi="Susiyani A. Akil, S.T.", nurlila="Nurlila, S.Kom.", noh="Muhammad Noh", yamir="Yamir Ahmad, S.Pd.", meli="Meily Sohy, S.Pd.",
         harti="Harty Radjak, S.Pd.")
# "kunci dari-sampai": kelas yang tidak disebut = mapel tidak diajarkan di kelas itu, nama dikosongkan
D = {
 "pkn": {"X": "reni 1-2,samsul 3-3,reni 4-4,samsul 5-5,reni 6-6,samsul 7-9,reni 10-10", "XI": "reni 1-1,samsul 2-3,reni 4-4,samsul 5-5,aisya 6-6,samsul 7-7,aisya 8-8,samsul 9-10", "XII": "aisya 1-11"},
 "bahasa-indonesia": {"X": "astuti 1-6,hartini 7-10", "XI": "mutmaina 1-3,hartini 4-6,astuti 7-7,suryani 8-9,astuti 10-10", "XII": "suryani 1-6,mutmaina 7-11"},
 "pendais": {"X": "santi 1-9,rita 10-10", "XI": "rita 1-10", "XII": "muspiati 1-11"},
 "sejarah": {"X": "sarita 1-10", "XI": "nini 1-5,arwin 6-10", "XII": "nini 2-11"},
 "bahasa-inggris": {"X": "dewis 1-6,lia 7-10", "XI": "dewis 1-1,faoji 2-3,dewis 4-4,faoji 5-10", "XII": "ramla 1-2,hijriah 3-10,taslim 11-11"},
 "matematika": {"X": "junia 1-6,susila 7-10", "XI": "fatma 1-7,susila 8-10", "XII": "salma 1-5,dewim 6-9,asrini 10-11"},
 "pjok": {"X": "indri 1-10", "XI": "wan 1-10", "XII": "hamdan 1-11"},
 "biologi": {"X": "yusna 1-4,ros 5-8,harti 9-10", "XI": "kaya 3-5,rohana 6-8", "XII": "nuridaw 3-5,firdj 6-7,ros 8-9,firdj 11-11"},
 "kimia": {"X": "alfian 1-6,marsan 7-10", "XI": "firi 1-4,marsan 5-6", "XII": "hariman 3-5"},
 "fisika": {"X": "meli 1-4,nuridak 5-10", "XI": "johan 1-5", "XII": "nurham 1-5,nuridak 9-10"},
 "ekonomi": {"X": "nursila 1-7,rugaya 8-10", "XI": "rugaya 7-10", "XII": "nursila 6-6,yusup 7-11"},
 "geografi": {"X": "faujia 1-5,anisa 6-10", "XI": "anisa 1-2,faujia 6-7", "XII": "rusmina 1-2,rusmina 8-8"},
 "sosiologi": {"X": "yamir 1-10", "XI": "noh 9-10", "XII": "noh 6-7"},
 "informatika": {"X": "susi 1-7,nurlila 8-10", "XI": "nurlila 8-10", "XII": "sarif 1-2,sarif 9-11"},
 "kka": {"X": "nurlila 1-1", "XI": "", "XII": ""},
 "prakarya": {"X": "harti 1-4,meli 5-10", "XI": "yusna 1-5,kaya 6-9,firi 10-10", "XII": "rohana 1-4,alfian 5-6,harti 7-11"},
}

def daftar(slug, j):
    out = [""] * (11 if j == "XII" else 10)
    for b in filter(None, D[slug][j].split(",")):
        k, r = b.split(); a, z = map(int, r.split("-"))
        for i in range(a, z + 1):
            assert not out[i - 1], (slug, j, i); out[i - 1] = N[k]
    return out

def pasang(s, slug, j):
    role = re.search(r'const CERT_TEACHER=\{.*?role:("[^"]*")\};[^\n]*', s)
    baru = (f'const CERT_GURU={json.dumps(daftar(slug, j), ensure_ascii=False)}; /* nama guru, urut kelas {j}-1, {j}-2, … */\n'
            f'const CERT_TEACHER={{get name(){{const k=/^{j}-(\\d+)$/.exec(normKelasJS((S.student||{{}}).kelas));return k&&CERT_GURU[k[1]-1]||""}},role:{role[1]}}};')
    s = re.sub(r'const CERT_GURU=[^\n]*\n', '', s)
    s = re.sub(r'const CERT_TEACHER=[^\n]*', lambda m: baru, s, count=1)
    # nomor sertifikat memuat kode mapel dan jenjang, dulu semua mapel "ENG-X"
    s = re.sub(r'\n *<path d="M800 650 C820 618[^\n]*', '', s)  # coretan hiasan: jangan tampak seperti tanda tangan guru
    return s.replace('`SMAN4TTE/ENG-X/U', '`SMAN4TTE/${(LMS_MAPEL.split("-")[0]+"-"+LMS_JENJANG).toUpperCase()}/U')

if __name__ == "__main__":
    P = "/home/claude/website-lms-sman4-ternate/public/mapel/"
    for slug in D:
        for j in ("X", "XI", "XII"):
            f = P + slug + ("" if j == "X" else "-" + j.lower()) + ".html"
            s = open(f, encoding="utf-8", newline="").read(); t = pasang(s, slug, j)
            assert t.count("const CERT_GURU=") == 1 and "ENG-X/U" not in t, f
            open(f, "w", encoding="utf-8", newline="").write(t)
    print("nama guru terpasang:", len(D) * 3, "halaman")
