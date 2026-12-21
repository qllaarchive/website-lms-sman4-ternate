"""Penyesuaian untuk LMS sumber yang belum punya mesin jenjang (mis. LMS Bahasa Inggris, berkas induk semua mapel).
jj_head/jj_engine tidak mengubah perilaku Kelas X; jj_neutral membuang tambalan khusus isi Kelas X dari berkas jenjang."""
import json, re
from jsscan import lit_end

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


if __name__ == "__main__":  # uji kecil
    h = 'x;var LMS_MAPEL="bing",LMS_JENJANG="X",LMS_KELAS=["X-1", "X-2"];try{'
    o = jj_head(h); assert o.startswith("x;var LMS_JENJANG=(function") and o.endswith("LMS_NO_SHEET=true;try{") and jj_head(o) == o
    t = jj_neutral('var LMS_JENJANG="XI";GAMES[5].lv=FORT.map(f=>f);MECH.duel={a:1};MECH.memory.init=1;\ntkAdd("fo-1",3,{d:[["a","b)"]]},\n "x");\nAWK[11].c[1].g.t="x";\nconst SEM_UNITS = {1:[1,2,5],2:[3]};',
                   [{"n": 1, "sem": 1}, {"n": 2, "sem": 2}])
    assert t == 'var _GX={};var LMS_JENJANG="XI";_GX.lv=FORT.map(f=>f);_GX.duel={a:1};MECH.memory.init=1;\n\nconst SEM_UNITS = {"1":[1],"2":[2]};', t
    print("ok")
