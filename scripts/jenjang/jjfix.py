"""Penyesuaian untuk LMS sumber yang belum punya mesin jenjang (mis. LMS Bahasa Inggris, berkas induk semua mapel).
jj_head/jj_engine tidak mengubah perilaku Kelas X; jj_neutral membuang tambalan khusus isi Kelas X dari berkas jenjang."""
import json, re
from jsscan import lit_end, replace_const

IIFE = ('var LMS_JENJANG=(function(){try{var j=(new URLSearchParams(location.search).get("j")||"X").toUpperCase();'
        'return /^(X|XI|XII)$/.test(j)?j:"X"}catch(e){return "X"}})();')


def jj_head(t):
    """Kepala tetap `var LMS_MAPEL="bing",LMS_JENJANG="X",LMS_KELAS=[...];` -> bentuk jenjang seperti mapel lain."""
    if "var LMS_JENJANG=(function" in t:
        return t
    m = re.search(r'var LMS_MAPEL="([\w-]+)",LMS_JENJANG="X",LMS_KELAS=\[[^\]]*\];', t)
    assert m, "kepala LMS tidak dikenali"
    k = m.group(1)
    new = (IIFE + f'var LMS_MAPEL=LMS_JENJANG==="X"?"{k}":"{k}"+"-"+LMS_JENJANG.toLowerCase(),'
           'LMS_LS_SUFFIX=LMS_JENJANG==="X"?"":"_"+LMS_JENJANG.toLowerCase(),'
           'LMS_KELAS=Array.from({length:LMS_JENJANG==="XII"?11:10},function(_,i){return LMS_JENJANG+"-"+(i+1)});'
           'if(LMS_JENJANG!=="X")window.LMS_NO_SHEET=true;')
    return t[:m.start()] + new + t[m.end():]


# (lama, baru): penanda mapel di sinkron Neon, sama seperti mesin mapel lain (Kelas X: MP="bing", tidak berubah)
ENGINE = [
    (r'(const LS_KEY = "[^"]+");', r'\1+(window.LMS_LS_SUFFIX||"");'),
    (r'\n const QK=LS_KEY\+"_sbq", SK=LS_KEY\+"_sbsent";',
     '\n const MP=window.LMS_MAPEL||"bing", MK=k=>MP==="bing"?k:String(k||"")+"|"+MP;\n const QK=LS_KEY+"_sbq", SK=LS_KEY+"_sbsent";'),
    (r'function toSheet\(p\)\{try\{const url=', 'function toSheet(p){try{if(window.LMS_NO_SHEET) return; const url='),
    (r'if\(o\.nama\) o\.nama=o\.nama\.trim\(\); return o\};', 'if(o.nama) o.nama=o.nama.trim(); if(MP!=="bing") o.mapel=MP; return o};'),
    (r'rpc\("lms_data_kelas",\{k:GURU_KEY,kelas:k\}\)', 'rpc("lms_data_kelas",{k:GURU_KEY,kelas:MK(k)})'),
    (r'rpc\("lms_rekap_akses",\{k:GURU_KEY\|\|""\}\)', 'rpc("lms_rekap_akses",{k:MK(GURU_KEY||"")})'),
    (r'rpc\("lms_pakai_rekap",\{k:params\.k\|\|GURU_KEY,kelas:params\.kelas\|\|""\}\)', 'rpc("lms_pakai_rekap",{k:params.k||GURU_KEY,kelas:MK(params.kelas||"")})'),
    (r'rpc\("lms_obs_ambil",\{k:GURU_KEY,kelas:D\.kelas,', 'rpc("lms_obs_ambil",{k:GURU_KEY,kelas:MK(D.kelas),'),
    (r'const d=JSON\.parse\(opt\.body\); try\{RAWF\(url,opt\)', 'const d=JSON.parse(opt.body); if(MP!=="bing") d.mapel=MP; try{RAWF(url,opt)'),
    (r'snap\.data\.forEach\(r=>now\[r\.kelas\]=Number\(r\.n\)\);',
     'const MP=window.LMS_MAPEL||"bing"; snap.data.forEach(r=>{let k=String(r.kelas); if(k!=="SEMUA"){const i=k.indexOf("|"); '
     'if(MP==="bing"?i>=0:k.slice(i+1)!==MP||i<0) return; if(i>=0) k=k.slice(0,i)} now[k]=Number(r.n)});'),
]


def jj_engine(t):
    if "const MP=window.LMS_MAPEL" in t:
        return t
    for a, b in ENGINE:
        t, n = re.subn(a, lambda m: m.expand(b) if "\\1" in b else b, t)
        assert n == 1, ("mesin LMS tidak dikenali", a, n)
    return t


def jj_neutral(s, units):
    """Buang tambalan yang menimpa data Kelas X per nomor unit (gim, studi kasus) agar tidak menimpa data jenjang."""
    if "var _GX={};" not in s:
        s = s.replace("var LMS_JENJANG=", "var _GX={};var LMS_JENJANG=", 1)
    s = re.sub(r"\bGAMES\[\d+\]\.(\w+)=(?!=)", r"_GX.\1=", s)     # nama/level/deskripsi gim Kelas X
    s = re.sub(r"\bMECH\.(\w+)=(?!=)", r"_GX.\1=", s)             # mekanik khusus gim Kelas X; mekanik dasar dipakai
    s = s.replace('if(n!==4||(G.n===4&&G.phase!=="menu")) return h;', "return h;")  # pemilih mosi debat unit 4
    for m in reversed(list(re.finditer(r"^tkAdd\(", s, re.M))):  # variasi stimulus soal Kelas X
        e = lit_end(s, m.end() - 1); e += s[e] == ";"
        s = s[:m.start()] + s[e:]
    for m in reversed(list(re.finditer(r"^\[\[", s, re.M))):  # [[…]].forEach(…tkToG/AWK…): tabel kasus Kelas X jadi grafik
        e = lit_end(s, m.start())
        if not s.startswith(".forEach(", e): continue
        e2 = lit_end(s, e + 8); e2 += s[e2] == ";"
        if "tkToG" in s[e:e2] or "AWK[" in s[e:e2]: s = s[:m.start()] + s[e2:]
    s = re.sub(r"^(?:AWK\[\d+\]\.c\[\d+\]|TKS\[\"[\w-]+\"\]\[\d+\])\..*\n", "", s, flags=re.M)
    # data Kelas X per unit yang di LMS mapel lain sudah kosong
    from jsscan import replace_const
    for name, empty in (("FORMX", "{" + ",".join(f"{u['n']}:[]" for u in units) + "}"), ("AWT", "{}"), ("RPM_DOCS", "{}")):
        if re.search(r"(?:const|var|let)\s+" + name + r"\s*=", s): s, _ = replace_const(s, name, empty)
    if "SUMB[u.n]=" not in s and re.search(r"const SUMB\s*=", s):
        s, _ = replace_const(s, "SUMB", "{}")
        m = re.search(r"const TKS\s*=\s*", s); e = lit_end(s, m.end()); e += s[e] == ";"  # sesudah AWK & TKS terdefinisi, seperti LMS mapel lain
        s = s[:e] + "\nUNITS.forEach(u=>{SUMB[u.n]=[...u.quiz.map(q=>pg(q.q,q.o,q.a,q.w)),...(AWK[u.n]&&AWK[u.n].q||[])].slice(0,10)});" + s[e:]
    sem = {k: [u["n"] for u in units if u["sem"] == k] for k in (1, 2)}
    s, n = re.subn(r"const SEM_UNITS = \{[^}]*\};", "const SEM_UNITS = " + json.dumps(sem, separators=(",", ":")) + ";", s)
    assert n == 1
    return s



BOT_JS = """const botChips=()=>{const g=[...new Set(GLOSSARY.map(x=>x[0]))].filter(w=>w.length<=20),k=Math.max(1,Math.floor(g.length/6));return g.filter((_,i)=>i%k===0).slice(0,6)};
const botElse=s=>{const g=GLOSSARY.filter(x=>s.includes(x[0].toLowerCase())).sort((a,b)=>b[0].length-a[0].length)[0];return g?`“${g[0]}” @MEANS ${g[1]}.`:`@ELSE ${botChips().join(", ")} — @TAIL`};
"""
# label antarmuka yang tertinggal berbahasa Inggris di mapel berbahasa Indonesia
ID_UI = [("<h3>Literacy & Numeracy</h3><p>You have finished", "<h3>Literasi & Numerasi</h3><p>Kamu sudah menamatkan"),
         ("<b>Your best score:</b>", "<b>Nilai terbaikmu:</b>"), ("↺ Read again", "↺ Baca lagi"),
         ('[["Initial Assessment",aw],["Formative",fo],', '[["Asesmen Awal",aw],["Formatif",fo],'),
         ('🔁 You have ${rem.length} unit${rem.length>1?"s":""} to complete (remedial)', "🔁 Ada ${rem.length} unit yang perlu kamu selesaikan (remedial)"),
         ("🌟 Great job! You are ready for enrichment", "🌟 Hebat! Kamu siap mengerjakan pengayaan"),
         ("Each unit needs the Initial Assessment, the Formative test, and the LKPD, all with a score of at least ${KK}.", "Setiap unit tuntas bila Asesmen Awal, Formatif, dan LKPD sudah dikerjakan dengan nilai minimal ${KK}."),
         ('<span class="pill good">Enrichment</span>', '<span class="pill good">Pengayaan</span>'),
         ("Initial Assessment: <b>", "Asesmen Awal: <b>"), ("· Formative: <b>", "· Formatif: <b>"), ('"not done"', '"belum"'),
         ('"📝 Initial Assessment"', '"📝 Asesmen Awal"'), ('"✅ Formative"', '"✅ Formatif"'), ("🌟 Enrichment task", "🌟 Tugas pengayaan"), ("🎯 Question Bank", "🎯 Bank Soal"),
         ("If a friend sent your group's LKPD, your teacher's list will count it for you.", "Kalau LKPD kelompokmu dikirim temanmu, nilaimu tetap dihitung di daftar guru."),
         ("Do the Initial Assessment first", "Kerjakan Asesmen Awal dulu"),
         ("Your worksheet level (Low, Middle, or High) is chosen from your Initial Assessment (pre-test) score, so please finish it first.", "Level LKPD-mu (Low, Middle, atau High) ditentukan dari nilai Asesmen Awal (pre-test), jadi selesaikan dulu ya."),
         ("📝 Go to the Initial Assessment", "📝 Buka Asesmen Awal"), ("Your level is set by your Initial Assessment score", "Level ditentukan dari nilai Asesmen Awal"),
         ("(Your Initial Assessment score|There is no Initial Assessment score)", "(Nilai Asesmen Awalmu|Belum ada nilai Asesmen Awal)"),
         ("🔒 Your worksheet level is <b>", "🔒 Level LKPD-mu <b>"), ("</b>, based on your Initial Assessment score${", "</b>, sesuai nilai Asesmen Awal${"), ("Do your best at this level!", "Kerjakan sebaik-baiknya!"),
         ("'>your level</span>'", "'>levelmu</span>'"), ("🔒 Your LKPD level is set by your Initial Assessment score.", "🔒 Level LKPD-mu ditentukan dari nilai Asesmen Awal."),
         ("Can't find your name? Choose <b>", "Namamu tidak ada? Pilih <b>"), ("</b> and type it yourself.", "</b> lalu ketik sendiri.")]
ID_UI += [  # sertifikat dan menu LMS Bahasa Indonesia
         ('"CERTIFICATE",64', '"SERTIFIKAT",64'), ('"OF ACHIEVEMENT",26', '"PENCAPAIAN BELAJAR",26'), ('st.nama||"Student",52', 'st.nama||"Siswa",52'), ('`Class ${st.kelas||"X"}', '`Kelas ${st.kelas||"X"}'), ('T(561,694,"Date"', 'T(561,694,"Tanggal"'),
         ("This certificate is proudly presented to", "Sertifikat ini diberikan dengan bangga kepada"), ("for successfully completing all missions of", "atas keberhasilan menyelesaikan semua misi"),
         ("`Element ${u.el}: ${E.name} · Learning objectives ${", "`Elemen ${u.el}: ${E.name} · Tujuan pembelajaran ${"), ("`Formative score: ${c.score}  ·  Missions completed: ", "`Nilai formatif: ${c.score}  ·  Misi selesai: "), ("`Certificate No. ${", "`Nomor Sertifikat ${"),
         ('["home","Home"],["courses","My Courses"],["path","Learning Path"]', '["home","Beranda"],["courses","Unit Belajar"],["path","Alur Belajar"]'), ('["game","Gim Education",1]', '["game","Gim Edukasi",1]'), ('["assign","Assignments"]', '["assign","Tugas Proyek"]'),
         ('["forum","Discussion Forum"],["grades","Grades"],["res","Resources"]', '["forum","Forum Diskusi"],["grades","Nilai Saya"],["res","Sumber Belajar"]'), ('["set","Settings"]]', '["set","Pengaturan"]]'),
         ('"🗺️","Learning Path"', '"🗺️","Alur Belajar"'), ('"🎮","Gim Education"', '"🎮","Gim Edukasi"'), ('"Engaging Activities"', '"Aktivitas Menarik"'), ('"Instant Feedback"', '"Umpan Balik Langsung"'), ('"TKA Preparation"', '"Persiapan TKA"'), ('"Your Progress Matters"', '"Kemajuanmu Berarti"'),
         ('<div class="sub">Class X', '<div class="sub">Kelas X'), ('?`Class ${st.kelas}${', '?`Kelas ${st.kelas}${'), (':"Class X', ':"Kelas X'), ("`Hello, ${", "`Halo, ${"), ('"Hello, Student!"', '"Halo, Siswa!"'), ("Let's think!", "Ayo berpikir!"),
         ("Learn<i>•</i>Explore<i>•</i>Grow", "Belajar<i>•</i>Jelajahi<i>•</i>Bertumbuh"),
         ("Welcome to LMS Bahasa Indonesia!", "Selamat Datang di LMS Bahasa Indonesia!"), ("My Learning Path – ", "Alur Belajarku – "), ("📚 Learning Resources", "📚 Sumber Belajar"), ("🧾 Assessment Types", "🧾 Jenis Asesmen"), ("My Learning Progress", "Kemajuan Belajarku"),
         ("Overall Completion", "Ketuntasan Keseluruhan"), ("Units Completed", "Unit Selesai"), ("800\">Missions<", "800\">Misi<"), ("📅 School Calendar", "📅 Kalender Sekolah"), ("🔗 Quick Links", "🔗 Tautan Cepat"), ("🧭 8 Missions", "🧭 8 Misi"),
         ("Bank Bahasa & Glossary", "Bank Bahasa & Glosarium"), ('🔤</span>Glossary<', '🔤</span>Glosarium<'), ("🔤 Glossary</h3>", "🔤 Glosarium</h3>"), ("Cari glossary", "Cari glosarium"), ("</span>Gim Education<", "</span>Gim Edukasi<"), ("E-Book Library", "Perpustakaan E-Book"),
         ("<h2>My Courses</h2>", "<h2>Unit Belajar</h2>"), ("← Kembali ke My Courses", "← Kembali ke Unit Belajar"), ("<h2>Learning Path – Alur Tujuan", "<h2>Alur Belajar – Alur Tujuan"), ("Element of evidence:", "Unsur yang dipelajari:"), (">⏹ Stop<", ">⏹ Berhenti<"), ("⏸ Stop", "⏸ Berhenti"),
         (">TKA Preparation<", ">Persiapan TKA<"), ("<h2>Assignments</h2>", "<h2>Tugas Proyek</h2>"), ("dari aktivitas Lesson Design", "dari kegiatan pembelajaran"), ("<h2>Discussion Forum</h2>", "<h2>Forum Diskusi</h2>"), ('placeholder="I think…"', 'placeholder="Menurut saya…"'),
         ("<h2>Grades & Progress</h2>", "<h2>Nilai & Kemajuan</h2>"), ("<h2>Resources</h2>", "<h2>Sumber Belajar</h2>"), ("<h2>Settings</h2>", "<h2>Pengaturan</h2>"), ("(lihat menu Grades)", "(lihat menu Nilai Saya)"), ("tercatat di Grades.", "tercatat di Nilai Saya."), ("nama & kelas di Settings", "nama & kelas di Pengaturan"),
         ('["t","Start"],...F.s,["t","End"]', '["t","Mulai"],...F.s,["t","Selesai"]'), ("</i>Start / End<", "</i>Mulai / Selesai<"), ("</i>Input / Output<", "</i>Masukan / Hasil<"), ("</i>Process<", "</i>Proses<"), ("</i>Decision<", "</i>Keputusan<"), ("</i>Fix it (if No)<", "</i>Perbaiki (jika Tidak)<"),
         ("${esc(b.type)} text</span>", "Teks ${esc(b.type)}</span>"), ('<p class="eb-by">by ${', '<p class="eb-by">oleh ${'), ("<b>Purpose:</b>", "<b>Tujuan:</b>"), ("<b>Structure:</b>", "<b>Struktur:</b>"), ("<b>Used in:</b>", "<b>Dipakai di:</b>"), ("<b>Pages:</b>", "<b>Halaman:</b>"), ("<b>Glossary:</b> ${Object.keys(b.gloss).length} words", "<b>Glosarium:</b> ${Object.keys(b.gloss).length} kata"),
         ("Start reading ▶", "Mulai membaca ▶"), ("🔊 Read aloud", "🔊 Bacakan"), ('"🔊 Read"', '"🔊 Bacakan"'), ('EBR.s===0?"Cover":EBR.s>b.pages.length?"End"', 'EBR.s===0?"Sampul":EBR.s>b.pages.length?"Selesai"'), ('">Cover</button>', '">Sampul</button>'), ("✍️ Literacy & Numeracy", "✍️ Literasi & Numerasi"),
         ("Tekan <b>Read</b>", "Tekan <b>Bacakan</b>"), ("<h3>${T.k} Text</h3>", "<h3>Teks ${T.k}</h3>"), (">📖 Read<", ">📖 Baca<"), (">🔊 Listen<", ">🔊 Dengarkan<"), ("<b>The goal:</b>", "<b>Tujuannya:</b>"),
         ("📖 4 literacy questions: explicit & implicit information, vocabulary, text structure.", "📖 4 soal literasi: informasi tersurat dan tersirat, kosakata, struktur teks."), ("🔢 2 numeracy questions using numbers from the story.", "🔢 2 soal numerasi memakai angka dari cerita."),
         ("English LMS · Class X (Phase E)", "LMS Bahasa Indonesia · Kelas X (Fase E)")]
def jj_bot(t, own=False):
    """Chatbot: contoh pertanyaan, jawaban cadangan, dan topik AI diambil dari glosarium dan unit halaman itu sendiri
    (dulu topik Matematika Kelas X tertulis di semua mapel). own=True: contoh pertanyaan mapel itu sudah tepat, hanya jawaban cadangan yang diperbarui."""
    en = "I don't understand yet" in t
    t = t.replace("SMA NEGERI 1 KOTA TERNATE", "SMA NEGERI 4 KOTA TERNATE")  # nama sekolah di sertifikat
    if "const botChips=" not in t:
        js_ = BOT_JS
        for k, v in {"@MEANS": "means:", "@ELSE": "Hmm, I don't understand yet. Try typing one of these:", "@TAIL": "or 'meaning <word>'."}.items() if en else \
                    {"@MEANS": "artinya:", "@ELSE": "Hmm, aku belum paham. Coba ketik salah satu:", "@TAIL": "atau 'arti <istilah>'."}.items(): js_ = js_.replace(k, v)
        t = t.replace("function botReply(t){", js_ + "function botReply(t){", 1)
        t, n = re.subn(r'return hit\?hit\.a:"(?:[^"\\]|\\.)*";', "return hit?hit.a:botElse(s);", t, count=1); assert n == 1
        t = t.replace("misalnya <i>percepatan</i>, <i>angka penting</i>, atau <i>efek rumah kaca</i>,", 'misalnya ${botChips().slice(0,3).map(x=>`<i>${x}</i>`).join(", ")},')
    if not en:
        for a, b in ID_UI: t = t.replace(a, b)
    if own: return t
    q = ('["Explain "+c[0]+" with examples","What is the difference between "+c[1]+" and "+c[2]+"?","Give me a practice question about "+c[3],"Help me study: "+UNITS[5].title,"Check my sentence: She go to school yesterday"]' if en else
         '["Jelaskan "+c[0]+" dengan contoh","Apa arti "+c[1]+"?","Beri contoh soal tentang "+c[2],"Mengapa "+c[3]+" penting dipelajari?","Bantu aku memahami "+UNITS[5].title]')
    if "(c=>[" not in t:  # sudah diperbarui sebelumnya
        t, n = re.subn(r'(<div class="chips">\$\{)\[[^\]]*\](\.map\(x=>`<button data-act="ask" data-q="\$\{esc\(x\)\}">)', lambda m: m.group(1) + f"(c=>{q})(botChips())" + m.group(2), t, count=1); assert n == 1, "chip AI"
        if not en:
            t, n = re.subn(r'(\nCHAT=\[\{me:0,t:"[^"]*Contoh: “)[^”"]*”"', lambda m: m.group(1) + 'Jelaskan "+botChips()[0]+" dengan contoh.”"', t, count=1); assert n == 1, "sapaan AI"
    u = t[re.search(r"(?m)^const UNITS *= *", t).end():]; u = u[:lit_end(u, 0)]
    ju = [json.loads('"' + x + '"') for x in re.findall(r'(?m)(?:^|[{,])\s*"?title"?:\s*"((?:[^"\\]|\\.)*)"', u)][:12]; assert len(ju) == 12, len(ju)
    top = "; ".join(x.replace("'", "’") for x in ju)
    t, n = re.subn(r"'(Topik|Topics): .*?\. ' \+", lambda m: f"'{m.group(1)}: {top}. ' +", t, count=1, flags=re.S); assert n == 1, "topik AI"
    return t

EB_JS = """
/* E-book jenjang ini dibuat dari teks unit; gambarnya vektor sehingga halaman tetap ringan */
const ebWrap=(t,n)=>t.split(" ").reduce((o,w)=>{const l=o[o.length-1];(l+" "+w).trim().length>n&&l?o.push(w):o[o.length-1]=(l+" "+w).trim();return o},[""]);
function ebScene(n,i,last){const u=UNITS.find(x=>x.n===n),C=["#2f6fde","#0b8f8f","#c2410c"][(u.el-1)%3],pic=y=>`<svg x="0" y="${y}" width="400" height="225" viewBox="0 0 400 225">${PEM[n].s()}</svg>`;
 if(i<=0||i===last) return IL.sky("#fff7e8","#ffe9c9")+pic(i<0?120:190)+(i<0?"":IL.txt(200,120,u.emoji,64,C));
 const f=POSTER[n].struct[(i-1)%POSTER[n].struct.length],a=ebWrap(f[0],20),b=ebWrap(f[1],34),c=ebWrap(f[2]||"",36);let y=236;
 const put=(L,s,k,w)=>L.map(x=>{y+=s*1.35;return `<text x="200" y="${y}" text-anchor="middle" font-family="Nunito,sans-serif" font-weight="${w}" font-size="${s}" fill="${k}">${esc(x)}</text>`}).join("");
 return IL.sky("#eaf3ff","#ffffff")+IL.txt(200,226,u.emoji,60,C)+put(a,28,C,800)+(y+=10,put(b,20,"#22304f",700))+(y+=14,put(c,17,"#5b6b8c",600))}
UNITS.forEach(u=>{const L=EBOOKS.find(b=>b.id==="u"+u.n).pages.length-1;SC["u"+u.n]=()=>ebScene(u.n,-1,L);for(let i=0;i<=L;i++)SC["u"+u.n+"p"+i]=()=>ebScene(u.n,i,L)});
"""
ID = {"bag": "Bagian", "by": "LMS ", "purpose": "Membaca teks unit tentang ", "struct": "Bacaan → Konsep → Contoh → Soal", "ex": "Contoh:", "tka": "Latihan TKA", "tkaN": "2 studi kasus, 10 soal ala TKA.", "pam": "Pameran proyek: "}
EN = {"bag": "Part", "by": "LMS ", "purpose": "Reading unit texts about ", "struct": "Text → Concepts → Examples → Questions", "ex": "Example:", "tka": "TKA Practice", "tkaN": "2 case studies, 10 TKA-style questions.", "pam": "Project showcase: "}
UMUM = re.compile(r"UTS|UAS|Ulangan|Remedial|Penilaian|Test|Exam|Hari |HUT|Upacara|Cerdas Cermat|Bulan |Sumpah|Pekan|Festival|Libur|Rapor|Turnamen", re.I)

def jj_side(s, M, units, projects, struct_ex, qbk, tks_case):
    """Data pendukung yang dulu masih isi Kelas X: glosarium, bank rumus, chatbot, latihan TKA, kalender, e-book. Lab Maya Kelas X dilepas."""
    js = lambda x: json.dumps(x, ensure_ascii=False); T = EN if getattr(M, "EN", False) else ID
    plain = lambda t: re.sub(r"\[\[(.+?)\]\]", r"\1", t).strip(); low = lambda t: t if re.search(r"[A-Z].*[A-Z]", t) else t[0].lower() + t[1:]
    terms, G = {}, {}
    for u in units:
        g = [[low(a), b] for a, b in u["focus"]] + [[low(a), b] for c in u["tp"] for a, b in M.TP[c].get("lang") or []]
        G[u["n"]] = g
        for a, b in g: terms.setdefault(a.lower(), [a, b])
    s, _ = replace_const(s, "GLOSSARY", js(list(terms.values())))
    s, _ = replace_const(s, "LANG_BANK", js([{"t": u["title"], "i": [x for x in struct_ex[u["n"]] if x][:5]} for u in units]))
    # chatbot: sapaan dan penutup lama dipertahankan, topik diganti 12 unit
    old = s[re.search(r"(?m)^const BOT = ", s).end():]; old = old[:lit_end(old, 0)]
    keep = [l.strip().rstrip(",") for l in old.split("\n") if re.match(r'\s*\{k:\[("halo"|"terima kasih"|"thank)', l)]
    assert keep, "sapaan BOT"
    pick = ", ".join(u["focus"][0][0].lower() for u in units[::2])
    keep[0] = re.sub(r'(a:"[^"]*?(?:seperti|like): )[^"]*"', lambda m: m.group(1) + pick + '."', keep[0]); assert pick in keep[0]
    seen, B = set(), []
    for u in units:
        k = [x for x in dict.fromkeys([u["title"].lower()] + [a.lower() for a, _ in G[u["n"]]]) if x not in seen]; seen |= set(k)
        B.append(js({"k": k, "a": f"📘 Unit {u['n']} – {u['title']}\n" + "\n".join(f"• {a}: {b}" for a, b in u["focus"][:3]) + f"\n{T['ex']} {u['fex0']}"}).replace('"k":', "k:", 1).replace('"a":', "a:", 1))
    s, _ = replace_const(s, "BOT", "[\n " + ",\n ".join(B + keep) + "\n]")
    # latihan TKA: 2 studi kasus bank soal, tampilan sama dengan asesmen lain
    s, _ = replace_const(s, "TKA", "{passages:[],quiz:[]}")
    i = s.index("const TKS = "); e = lit_end(s, i + len("const TKS = ")); s = s[:e] + ";TKS.tka=" + js([tks_case(qbk[str(n)][-5:]) for n in (6, 12)]) + s[e:]
    s = s.replace("function getAssess(id){", f'function getAssess(id){{ if(id==="tka") return {{items:[],title:"{T["tka"]}",mode:"instant",kind:"formatif"}};', 1)
    s, n = re.subn(r'<div class="grid2">\$\{TKA\.passages\.map\(.*?\)\.join\(""\)\}</div>\s*\$\{quizBlock\("tka",TKA\.quiz,"[^"]*"\)\}', '${assessBlock("tka")}', s, count=1, flags=re.S); assert n == 1, "tka()"
    s = re.sub(r'(<b>)(?:Latihan TKA|TKA Practice)[^<]*(</b><p class="small muted">)[^<]*(</p>)', lambda m: m.group(1) + T["tka"] + m.group(2) + T["tkaN"] + m.group(3), s, count=1)
    # kalender: tanggal ujian dan hari nasional tetap, acara khas Kelas X menjadi pameran proyek
    a = re.search(r"(?m)^const CALENDAR = ", s).end(); e = lit_end(s, a); sem = {1: iter([6, 4, 2, 5, 3]), 2: iter([12, 10, 8, 11, 9])}
    s = s[:a] + re.sub(r'd:"(\d+)-(\d+)-(\d+)",t:"([^"]*)"', lambda m: m.group(0) if UMUM.search(m.group(4)) else
                       m.group(0)[:15] + "t:" + js(T["pam"] + re.sub("^Pameran ", "", projects[str(next(sem[1 if int(m.group(2)) > 6 else 2]))]["title"])), s[a:e]) + s[e:]
    # e-book dari teks unit
    names = list(dict.fromkeys(M.ELEMENTS[str(u["el"])]["name"] for u in units)); ic = {v["name"]: v["icon"] for v in M.ELEMENTS.values()}
    s, _ = replace_const(s, "EB_TYPES", "[" + ",".join(f"{{k:{js(k)},icon:{js(ic[k])},c:{js(c)},purpose:{js(T['purpose'] + low(k) + '.')},struct:{js(T['struct'])}}}" for k, c in zip(names, ("#2f6fde", "#0b8f8f", "#c2410c", "#7c3aed"))) + "]")
    books = []
    for u in units:
        ps = [x for x in plain(u["model_text"]).split("\n\n") if x.strip()]; full = " ".join(ps)
        gl = {a: b for a, b in G[u["n"]] if re.fullmatch(r"[A-Za-zÀ-ÿ' -]+", a) and re.search(rf"\b{re.escape(a)}\b", full, re.I)}
        books.append({"id": f"u{u['n']}", "type": M.ELEMENTS[str(u["el"])]["name"], "title": u["modelTitle"], "author": T["by"] + M.NAMA, "cover": {"sc": f"u{u['n']}"}, "unit": f"Unit {u['n']} · {u['title']}",
                      "pages": [{"lab": f"{T['bag']} {i + 1}", "sc": f"u{u['n']}p{i}", "t": x} for i, x in enumerate(ps)], "gloss": gl, "qs": [{"t": "pg", **q} for q in u["quiz"]]})
    s, _ = replace_const(s, "EBOOKS", js(books) + ";" + EB_JS)
    s = re.sub(r"(?s)<script>(?:(?!</script>).)*?const base=AFO_IMG\.length;.*?</script>", "<script></script>", s)  # e-book tambahan Kelas X (LMS Bahasa Inggris)
    s, _ = replace_const(s, "AFO_IMG", "[]")
    s, n = re.subn(r"function ebSentences\(t\)\{.*?\n", r"""function ebSentences(t){return t.split(/(?<=[.!?…]["”’)]?)\\s+(?=\\S)/).filter(Boolean)}\n""", s, count=1); assert n == 1  # "1.280 J" tidak dipotong
    s = re.sub(r"📖 6 (soal|questions)", r"📖 ${b.qs.length} \1", s)
    s = s.replace("e-book bergambar untuk setiap jenis teks", "e-book bergambar untuk setiap unit").replace("an illustrated e-book for every text type", "an illustrated e-book for every unit")
    s = re.sub(r"<p>📖 4 literacy questions:.*?</p><p>🔢 .*?</p>", "<p>📖 ${b.qs.length} questions about the text, its key words, and its ideas.</p>", s)
    s = s.replace(".eb-run{position:absolute;", ".eb-run{max-width:62%;overflow:hidden;white-space:nowrap;text-overflow:ellipsis;position:absolute;", 1)
    s = s.replace("Phase E", "Phase F")
    s = re.sub(r"<p>📖 4 soal literasi:.*?</p><p>🔢 .*?</p>", "<p>📖 ${b.qs.length} soal pemahaman: isi bacaan, istilah, dan konsepnya.</p>", s)
    # Lab Maya Kelas X dilepas dari halaman jenjang
    s, _ = replace_const(s, "LABS", "[]")
    s, n = re.subn(r'(?m)^\s*<li><button data-act="(?:go" data-v="lab"|lab" data-l="\w+")>.*?</li>\n', "", s); assert n == 2, n
    s, n = re.subn(r'<button class="btn lab" data-act="lab" data-l="\$\{LAB_FOR\[u\.tp\[0\]\]\}">[^<]*</button>', "", s); assert n == 1
    s = re.sub(r', `[^`]*\$\{lab\.name\}`\]', "]", s)
    s = re.sub(r"(Lab Maya|Virtual Lab) & TKA", "TKA", s)
    s = re.sub(r"(Unit 1) (?:atau|or)(?: the)? (?:Lab Maya|Virtual Lab)", r"\1", s)
    s = s.replace("Gim dan Lab Maya", "Gim Edukasi").replace("membuka Lab Maya, ", "").replace(" · ${U.lab} lab maya", "").replace(" · ${U.lab} virtual labs", "").replace("lab:U.lab,", "lab:U.lab||0,").replace('includes(h)) R.v=h', 'includes(h)&&h!=="lab") R.v=h')
    s, n = re.subn(r'\["lab","🧪","[^"]*","[^"]*","#1f9d6b"\],', "", s); assert n == 1
    s, n = re.subn(re.escape("misT?Math.round((mis+Math.min(labs,4)*2)/(misT+8)*100):0"), "misT?Math.round(mis/misT*100):0", s); assert n == 1  # tanpa lab, 100% tetap bisa dicapai
    return s

if __name__ == "__main__":  # uji kecil
    h = 'x;var LMS_MAPEL="bing",LMS_JENJANG="X",LMS_KELAS=["X-1", "X-2"];try{'
    o = jj_head(h); assert o.startswith("x;var LMS_JENJANG=(function") and o.endswith("LMS_NO_SHEET=true;try{") and jj_head(o) == o
    t = jj_neutral('var LMS_JENJANG="XI";GAMES[5].lv=FORT.map(f=>f);MECH.duel={a:1};MECH.memory.init=1;\ntkAdd("fo-1",3,{d:[["a","b)"]]},\n "x");\nAWK[11].c[1].g.t="x";\nconst SEM_UNITS = {1:[1,2,5],2:[3]};',
                   [{"n": 1, "sem": 1}, {"n": 2, "sem": 2}])
    assert t == 'var _GX={};var LMS_JENJANG="XI";_GX.lv=FORT.map(f=>f);_GX.duel={a:1};MECH.memory.init=1;\n\nconst SEM_UNITS = {"1":[1],"2":[2]};', t
    print("ok")
