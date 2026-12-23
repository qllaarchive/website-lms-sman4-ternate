#!/usr/bin/env python3
"""Buat LMS Kelas XI/XII dari LMS Kelas X: salin berkas mapel, ganti seluruh data konten dengan paket jenjang.
pakai: python3 jj_gen.py <slug> <XI|XII>      paket: /home/claude/jj/<slug>-<j>/ (meta.py, units.txt, awk.txt, tks.txt, qb*.txt)
Hasil: public/mapel/<slug>-<j>.html; berkas Kelas X dialihkan ke sana bila dibuka dengan ?j=<J>.
E-book, glosarium, bank rumus, chatbot, latihan TKA, dan kalender dibuat dari paket; Lab Maya Kelas X dilepas."""
import base64, io, importlib.util, json, re, subprocess, sys
import guru
import openpyxl
sys.path.insert(0, "/home/claude/jj")
from jsscan import replace_const, drop_stmts, lit_end
from jjfix import jj_head, jj_engine, jj_neutral, jj_bot, jj_side
from pack import units as read_units, cases as read_cases, qbk as read_qbk, P, L, tbl

PUB = "/home/claude/website-lms-sman4-ternate/public/mapel/"
slug, J = sys.argv[1], sys.argv[2].upper(); j = J.lower()
PK = sys.argv[3] if len(sys.argv) > 3 else f"/home/claude/jj/{slug}-{j}/"
sp = importlib.util.spec_from_file_location("meta", PK + "meta.py"); M = importlib.util.module_from_spec(sp); sp.loader.exec_module(M)
# teks untuk murid; mapel berbahasa lain menimpanya lewat STR di meta.py
S = {"hi": "Halo! Di unit ini kita mempelajari {t}. {d}", "key": "Konsep kunci", "keyIntro": "Perhatikan konsep kunci berikut. ", "means": "{a} berarti {b}.",
     "steps": "Ikuti langkah berpikir ini setiap kali menganalisis peristiwa.", "rem": "Ingat!", "remNote": "Hebat! Ulangi poin penting ini sebelum mengerjakan LKPD dan asesmen.",
     "caseEssay": "Tuliskan pendapatmu tentang kasus ini dengan memakai minimal satu bukti dari data.", "what": "Apa itu {a}?", "sTitle": "Konsep Kunci", "kasus": "Kasus",
     "Lq": "Apa yang dimaksud dengan {a}?", "Lst": "{a} adalah …", "Mq": "Gunakan data LKPD “{t}”. Jelaskan temuan kelompokmu tentang {c}.",
     "Mst": "Berdasarkan data, kelompok kami menemukan bahwa … karena …", "Mst2": "Menurut kelompok kami, … karena …",
     "Mcmp": "Bandingkan {a} dan {b}. Beri satu contoh untuk masing-masing.", "Mcst": "{a} berarti …, sedangkan {b} berarti …",
     "Heval": "Evaluasi: {d} Kaitkan jawabanmu dengan Ternate atau Maluku Utara.", "Hshow": "Tunjukkan dengan contoh bahwa kamu mampu: {e}",
     "because": ["karena", "sebab", "sehingga"], "local": ["ternate", "maluku", "tidore", "halmahera"], "tf": ["Benar", "Salah"],
     "lkF": "Pernyataan yang benar tentang konsep kunci unit ini adalah …", "lkFw": "Setiap konsep harus dipasangkan dengan artinya sendiri.",
     "lkS": "Pernyataan yang sesuai dengan materi unit ini adalah …", "lkSw": "Bandingkan setiap pernyataan dengan Materi Inti.",
     "lkA": "Kegiatan yang sesuai dengan tujuan pembelajaran unit ini adalah …", "lkAw": "Lihat tujuan pembelajaran dan kegiatan unit ini.",
     "lkJ": "Jodohkan setiap istilah dengan artinya.", "lkJw": "Lihat glosarium dan Materi Inti."}
S.update(getattr(M, "STR", {}))
NAMA = M.NAMA
js = lambda o: json.dumps(o, ensure_ascii=False)
plain = lambda s: re.sub(r"\[\[(.+?)\]\]", r"\1", re.sub(r"\*(.+?)\*", r"\1", str(s or "")))
first = lambda s: re.split(r"(?<=[.!?])\s", plain(s).strip())[0]

# BASE di meta.py: rangka diambil dari mapel lain bila berkas Kelas X mapel ini masih memakai rangka lama (PAI)
BASE = getattr(M, "BASE", slug)
X = open(PUB + BASE + ".html", encoding="utf-8").read()
def base_sub(t):  # ganti identitas mapel rangka, gambar base64 tidak disentuh
    ps = re.split(r"(data:[a-z/+0-9.-]+;base64,[A-Za-z0-9+/=]+)", t)
    for i in range(0, len(ps), 2):
        for a, b in M.BASE_SUB: ps[i] = ps[i].replace(a, b)
    return "".join(ps)
X = re.sub(r"/\*JJ\*/[^\n]*?/\*JJ\*/", "", X)  # buang pengalih lama bila ada
if BASE != slug:
    own = open(PUB + slug + ".html", encoding="utf-8").read()
    for pat in (r'<div class="scene"><img [^>]*></div>', r'<link rel="stylesheet" href="https://fonts\.googleapis[^>]*>'):  # gambar sampul dan huruf milik mapel ini
        X, n = re.subn(pat, lambda _: re.search(pat, own).group(0), X, count=1); assert n == 1, pat
    X = base_sub(X)
    for name in M.BASE_KEEP:  # data pendukung milik mapel ini (kalender, soal awal, bahan gim)
        m = re.search(r"const " + name + r"\s*=\s*", own); X, _ = replace_const(X, name, own[m.end():lit_end(own, m.end())])
X = jj_engine(jj_head(X))  # LMS induk (B. Inggris) belum punya kepala/penanda jenjang
dump = f"/tmp/jj_{slug}_x.json"
subprocess.run(["node", "/home/claude/sync/dump2.cjs", PUB + BASE + ".html", dump, "UNITS,PROJECTS,PT,GAMES"], check=True, capture_output=True)
DX = json.load(open(dump))
if BASE != slug: DX["PT"] = json.loads(base_sub(js(DX["PT"])))

# ---------- baca paket ----------
import glob
U = [u for f in sorted(glob.glob(PK + "units*.txt")) for u in read_units(f)]
AWC = {k: v for f in sorted(glob.glob(PK + "awk*.txt")) for k, v in read_cases(f).items()}
TKC = {k: v for f in sorted(glob.glob(PK + "tks*.txt")) for k, v in read_cases(f).items()}
QBK = read_qbk(PK)
for q in (q for cs in list(AWC.values()) + list(TKC.values()) for c in cs for q in c["q"] if q["t"] == "kat"): q["c"] = S["tf"]
NU = [u["n"] for u in U]
assert NU == list(range(1, 13)), NU
assert all(len(AWC[str(n)]) == 2 for n in NU), "AWK: 2 kasus per unit"
NEED = {**{f"fo-{n}": 4 for n in NU}, **{f"{k}-{s}": c for s in (1, 2) for k, c in (("uts", 8), ("uas", 8), ("rem-uts", 4), ("rem-uas", 4), ("enr", 2))}}
assert {k: len(TKC.get(k, [])) for k in NEED} == NEED, {k: len(TKC.get(k, [])) for k in NEED}
assert all(len(QBK.get(str(n), [])) == 25 for n in NU), {n: len(QBK.get(str(n), [])) for n in NU}
for u in U:
    assert len(u["quiz"]) == 5 and 3 <= len(u["sec"]) <= 8 and all(len(u["g"][k]) >= 5 for k in (1, 2, 3)), f"unit {u['n']} belum lengkap"
    for tp in u["tp"].split(","): assert tp in M.TP, "TP tak dikenal: " + tp

# ---------- data utama ----------
UNITS = []
for u in U:
    foc = [[a.strip(), b.strip()] for a, b in (x.split(" = ", 1) for x in L(u["focus"]))]
    UNITS.append({"n": u["n"], "el": int(u["el"]), "sem": int(u["sem"]), "title": u["title"], "emoji": u["emoji"], "model": u["model"],
                  "mode": u.get("mode", "read"), "desc": u["desc"], "tp": u["tp"].split(","), "textType": u["tt"], "modelTitle": u["mt"],
                  "model_text": P(u["text"]), "focus": foc, "quiz": u["quiz"], "task": u["task"], "disc": u["disc"]})
UB = {x["n"]: x for x in UNITS}

def flow(u):
    t, steps = u["flow"].split(" || ")
    s = []
    for st in L(steps):
        k, v = st.split(":", 1)
        s.append([k.strip()] + [x.strip() for x in v.split("|")])
    return {"t": t.strip(), "s": s}
FLOWX = {str(u["n"]): flow(u) for u in U}
def info(u):
    t, chips, k = [x.strip() for x in u["info"].split(" || ")]
    return {"t": t, "c": [[y.strip() for y in c.split(":", 2)] for c in L(chips)], "k": k}
INFO = {str(u["n"]): info(u) for u in U}

MATERI = {}
for u in U:
    x = UB[u["n"]]; qz = x["quiz"]; fl = FLOWX[str(u["n"])]
    sc = [["title", x["emoji"], x["title"], [], S["hi"].format(t=x['title'][0].lower() + x['title'][1:], d=x['desc'])],
          ["bul", "🧭", S["key"], [f"{a}: {b}" for a, b in x["focus"][:3]], S["keyIntro"] + " ".join(S["means"].format(a=a, b=b) for a, b in x["focus"][:2])],
          ["steps", "🧱", fl["t"], [s[1].replace("Input: ", "").replace("Output: ", "") for s in fl["s"] if s[0] in ("p", "io")][:5], S["steps"]],
          ["quote", x["emoji"], x["modelTitle"], [first(s[1]) for s in u["sec"][:2]], first(u["sec"][0][1])],
          ["sum", "⭐", S["rem"], [s[0] for s in u["sec"][:4]], S["remNote"]]]
    cp = {"1": [qz[0]["q"], qz[0]["o"], 0, qz[0]["w"]], "3": [qz[1]["q"], qz[1]["o"], 0, qz[1]["w"]]}
    cs = []
    qb = QBK[str(u["n"])]
    for k, essay in ((0, x["disc"]), (2, S["caseEssay"])):
        st = qb[k * 5]["s"]; items = qb[k * 5:k * 5 + 3]
        c = {"t": st["t"], "sit": st["x"][0], "qs": [[it["q"], it["o"], 0, it["e"]] for it in items], "essay": essay}
        c.update({kk: st[kk] for kk in ("d", "g") if kk in st}); cs.append(c)
    MATERI[str(u["n"])] = {"lead": u["lead"], "sec": u["sec"], "vid": {"title": x["modelTitle"], "sc": sc, "cp": cp}, "cases": cs}

assert list(M.ELEMENTS) == ["1", "2", "3"], "tampilan LMS hanya memuat 3 elemen"
IL_OK = {"sky", "sun", "moon", "stars", "cloud", "mount", "smoke", "sea", "hill", "ground", "palm", "tree", "figtree", "deadtree", "rock", "kuskus", "hornbill",
         "person", "house", "palace", "fort", "stall", "boat", "flags", "lantern", "bowl", "pot", "fish", "coral", "bag", "book", "starrow", "cup", "heart", "txt"}
def ill(recipe, u):
    """'sky(#a,#b) + fort(200,160,.55) + txt(200,40,"1512",20,#e0425a)' → kode JS fungsi gambar vektor."""
    if not recipe:
        recipe = f'sky(#d9f1ff,#f7fcff) + sea(170) + txt(200,115,"{u["emoji"]}",64) + txt(200,205,"{u["title"][:34]}",14,#14306e)'
    parts = []
    for name, args in re.findall(r"(\w+)\(((?:[^()\"]|\"[^\"]*\")*)\)", recipe):
        assert name in IL_OK, "gambar tak dikenal: " + name
        out = []
        for a in re.findall(r'"[^"]*"|[^,]+', args):
            a = a.strip()
            out.append(a if re.fullmatch(r'-?\d*\.?\d+|true|false|"[^"]*"', a) else js(a))
        parts.append(f"IL.{name}({','.join(out)})")
    return "()=>" + "+".join(parts)
PEM_JS = "{" + ",".join(
    (lambda f: f'{u["n"]}:{{q:{js(f[0])},alt:{js(f[1])},s:{ill(f[2] if len(f) > 2 else "", u)}}}')([y.strip() for y in u["pem"].split(" || ")])
    for u in U) + "}"
PEM = {str(u["n"]): dict(zip(("q", "alt"), [y.strip() for y in u["pem"].split(" || ")][:2])) for u in U}
PROJECTS = {}
for u in U:
    t, mode, q, prod, steps, ex = [y.strip() for y in u["proj"].split(" || ")]
    due = (DX["PROJECTS"].get(str(u["n"])) or {}).get("due", "")
    PROJECTS[str(u["n"])] = {"title": t, "mode": mode, "due": due, "q": q, "product": prod, "steps": L(steps), "example": ex, "rub": M.RUB}
GAMES = {}
for u in U:
    name, icon, mech, desc, lv = [y.strip() for y in u["game"].split(" || ")]
    assert mech in ("rocket", "duel", "escape"), mech
    lev = [u["g"][k] for k in (1, 2, 3)]
    if mech == "escape": lev = [[[a, b, [c, d]] for a, b, c, d in l] for l in lev]
    GAMES[str(u["n"])] = {"name": name, "icon": icon, "mech": mech, "time": [60, 70, 80], "desc": desc, "lv": L(lv), "levels": lev}
LKPD = {}
for u in U:
    t, tm, sit, crit, tb = [y.strip() for y in u["lkpd"].split(" || ")]
    LKPD[str(u["n"])] = {"t": t, "time": tm, "sit": L(sit), "data": tbl(tb)["d"], "crit": crit}
# Soal LKPD (3 PG kompleks + 1 menjodohkan) dari konsep kunci, materi, dan TP unit; soal Kelas X tidak terbawa
def lk_q(x, u):
    foc = x["focus"][:3]; secs = u["sec"][:4]; fs = [first(t[1]) for t in secs]
    q1 = {"t": "pgk", "q": S["lkF"], "o": [f"{a}: {b}" for a, b in foc] + [f"{foc[0][0]}: {foc[1][1]}", f"{foc[1][0]}: {foc[2][1]}"], "a": [0, 1, 2], "w": S["lkFw"]}
    q2 = {"t": "pgk", "q": S["lkS"], "o": [f"{t[0]}: {f}" for t, f in zip(secs[:3], fs)] + [f"{secs[-1][0]}: {fs[0]}", f"{secs[0][0]}: {fs[-1]}"], "a": [0, 1, 2], "w": S["lkSw"]}
    acts = list(dict.fromkeys(M.TP[x["tp"][0]]["act"]))[:3]
    other = [a for c in M.TP if c not in x["tp"] and c[:3] != x["tp"][0][:3] for a in M.TP[c]["act"][:1] if a not in acts][:2]
    q3 = {"t": "pgk", "q": S["lkA"], "o": acts + other, "a": list(range(len(acts))), "w": S["lkAw"]}
    pairs = [list(f) for f in foc]
    extra = [l for c in x["tp"] for l in M.TP[c].get("lang") or [] if l[0].lower() not in {f[0].lower() for f in foc}]
    pairs.append(list(extra[0]) if extra else [secs[-1][0], fs[-1]])
    for q in (q1, q2, q3): assert len(set(q["o"])) == len(q["o"]) >= 4 and len(q["a"]) >= 2, (x["n"], q["o"])
    return [q1, q2, q3, {"t": "jodoh", "q": S["lkJ"], "p": pairs, "w": S["lkJw"]}]
LKQ = {str(u["n"]): lk_q(UB[u["n"]], u) for u in U}
def short(t, n=18):
    # label langkah: kata utuh sampai n huruf
    out = ""
    for w in t.split():
        if out and len(out) + 1 + len(w) > n: break
        out = (out + " " + w).strip()
    ws = out.split()
    while len(ws) > 1 and ws[-1].lower() in ("dengan", "dan", "bagi", "untuk", "yang", "di", "ke", "dari", "pada", "atau", "and", "with", "for", "the", "of", "to", "in", "a", "an", "or", "on", "at"): ws.pop()
    return " ".join(ws)
assert short("Hitung untung-rugi bagi petani dan VOC") == "Hitung untung-rugi"
def poster(u):
    x = UB[u["n"]]; inf = INFO[str(u["n"])]; ws = x["title"].split()
    h = max(1, len(ws) // 2)
    return {"title": [" ".join(ws[:h]), " ".join(ws[h:]) or x["textType"]], "sub": " · ".join(c[1] for c in inf["c"][:3]), "badge": M.BADGE,
            "bubble": x["focus"][0][0], "what": S["what"].format(a=x['focus'][0][0]), "def": u["lead"], "goal": x["desc"], "note": first(u["sec"][-1][1]),
            "feat": [c[1] + ": " + c[2] for c in inf["c"]][:5], "fnote": inf["k"].split(" · ")[0], "sTitle": S["sTitle"],
            "struct": [[a, b[0].upper() + b[1:] + ".", e] for (a, b), e in zip(x["focus"][:3], (L(u["fex"]) if u.get("fex") else []) + ["", "", ""])],
            "steps": [[short(s[1]), s[1]] for s in FLOWX[str(u["n"])]["s"] if s[0] == "p"][:4],
            "rem": [q["w"] for q in x["quiz"][:4]], "rnote": M.RNOTE, "exT": x["modelTitle"], "ex": "\n".join(s[2] for s in u["sec"][:4]),
            "exPic": x["emoji"], "exCap": x["textType"], "phr": M.PHR, "foot": M.FOOT}
POSTER = {str(u["n"]): poster(u) for u in U}

def awk(n):
    cs = AWC[str(n)]; qs = []
    for k, c in enumerate(cs, 1):
        for i, q in enumerate(c["q"]):
            q = dict(q); q["q"] = f"({S['kasus']} {k}) " + q["q"]
            if i == 0: q["num"] = True
            qs.append(q)
    return {"c": [{kk: v for kk, v in c.items() if kk != "q"} for c in cs], "q": qs}
AWK = {str(n): awk(n) for n in NU}
TKS = {k: TKC[k] for k in NEED}

# ---------- turunan: glosarium, LKPD 3 level, PROTA/PROMES ----------
gl, seen = [], set()
def add_term(t, n, d):
    t = plain(t).strip(" .:"); d = plain(d).strip()
    if not t or not d or t.lower() in seen or len(t) > 40: return
    seen.add(t.lower()); gl.append(f"{t}|Unit {n}|{d.rstrip('.')}.".replace("\n", " "))
for x in UNITS:
    for a, b in x["focus"]: add_term(a, x["n"], b)
    for c in x["tp"]:
        for a, b in M.TP[c].get("lang") or []: add_term(a, x["n"], b)
    for s in MATERI[str(x["n"])]["sec"]: add_term(s[0], x["n"], first(s[1]))
DICT_RAW = "\n".join(gl)

STOP = {"dengan", "adalah", "dalam", "untuk", "secara", "sebuah", "bahwa", "yaitu", "tentang", "karena", "menjadi", "masih", "setiap", "seperti", "antara", "sudah", "dapat", "bagaimana", "mereka", "kelompok", "jelaskan", "which", "their", "about", "there", "these", "those", "would", "could", "should", "because", "between", "where"}
def kwords(s, k=2):
    w = sorted({x for x in re.findall(r"[A-Za-zÀ-ÿ\-]{5,}", plain(s).lower()) if x not in STOP}, key=lambda x: -len(x))[:k]
    return [[x] for x in w]
all_terms = [t for x in UNITS for t in re.findall(r"\[\[(.+?)\]\]", x["model_text"])]
def lk_unit(x):
    n = x["n"]; mt = x["model_text"]
    terms = list(dict.fromkeys(re.findall(r"\[\[(.+?)\]\]", mt)))
    sents = [s for s in re.split(r"(?<=[.!?])\s+", mt.replace("\n", " ")) if "[[" in s][:4]
    f = " ".join(sents); ans = [[m] for m in re.findall(r"\[\[(.+?)\]\]", f)]
    others = [t for t in all_terms if t not in terms][n % 7: n % 7 + 2]
    isi = {"f": plain(re.sub(r"\[\[(.+?)\]\]", "___", f)), "a": ans, "b": list(dict.fromkeys([a[0] for a in ans] + others))}
    foc = x["focus"]; lk = LKPD[str(n)]
    Lq = [{"q": S["Lq"].format(a=a), "st": S["Lst"].format(a=a), "kw": kwords(b, 2)} for a, b in foc[:2]]
    rows = [r for r in lk["data"][1:] if r]
    Mq = [{"q": S["Mq"].format(t=lk['t'], c=lk['crit'][0].lower() + lk['crit'][1:]),
           "st": S["Mst"], "kw": [[str(r[0]).split()[0].lower()] for r in rows[:2]] or kwords(lk["crit"], 2), "ev": 1},
          {"q": x["disc"], "st": S["Mst2"], "kw": [[foc[0][0].split(",")[0].lower()], S["because"]], "ev": 1}]
    if len(foc) > 2:
        Mq.append({"q": S["Mcmp"].format(a=foc[1][0], b=foc[2][0]),
                   "st": S["Mcst"].format(a=foc[1][0], b=foc[2][0]), "kw": kwords(foc[1][1], 1) + kwords(foc[2][1], 1)})
    ev = " ".join(M.TP[c].get("ev", "") for c in x["tp"])
    H = [{"q": x["task"], "kw": kwords(x["task"], 3), "min": 40},
         {"q": S["Heval"].format(d=x['disc']), "kw": [S["local"], S["because"]], "min": 35},
         {"q": S["Hshow"].format(e=ev), "kw": kwords(ev, 3), "min": 30}]
    return {"lw": [plain(t) for t in (terms + [a for a, _ in foc])][:8], "isi": isi, "L": Lq, "M": Mq, "H": H}
LK3 = {str(x["n"]): lk_unit(x) for x in UNITS}

PT = json.loads(json.dumps(DX["PT"]))
by_n = {}
for r in PT["prota"]:
    m = re.search(r"Unit (\d+)", str(r[2])); by_n[int(m.group(1))] = r
for i, x in enumerate(UNITS, 1):
    r = by_n[x["n"]]; r[0] = i
    r[1] = f"TP {i}: " + "; ".join(f"{c} {M.TP[c]['t']}" for c in x["tp"])
    r[2] = f"Unit {x['n']}: {x['title']}"
    r[3] = "\n".join([f"• {s[0]}: {first(s[1])}" for s in MATERI[str(x["n"])]["sec"][:3]] + ["• Asesmen awal, LKPD 3 level, gim, Bank Soal, proyek"])
for key in ("s1", "s2"):
    for r in PT[key]["rows"]:
        m = re.match(r"Unit (\d+) — ", str(r[0]))
        if m:
            x = UB[int(m.group(1))]; r[0] = f"Unit {x['n']} — {x['title']} (TP {x['n']}: {', '.join(x['tp'])})"
PT["pg"] = {k: (v.replace("Kelas X", "Kelas " + J).replace("KELAS X", "KELAS " + J).replace("Fase E", "Fase F") if isinstance(v, str) else v) for k, v in PT["pg"].items()}
def pt_xlsx():
    wb = openpyxl.Workbook(); ws = wb.active; ws.title = "PROTA"
    ws.append([f"PROGRAM TAHUNAN (PROTA) — {NAMA.upper()} KELAS {J} / FASE F — SMA NEGERI 4 KOTA TERNATE — TP 2026/2027"])
    ws.append(["No", "Tujuan Pembelajaran", "Unit", "Materi Pokok", "JP", "Bulan", "Semester"])
    for r in PT["prota"]: ws.append(r)
    ws.append([]); [ws.append([a, b]) for a, b in PT["tot"]]
    for key, title in (("s1", "PROMES Smt 1"), ("s2", "PROMES Smt 2")):
        w = wb.create_sheet(title)
        w.append([f"PROGRAM SEMESTER — {NAMA.upper()} KELAS {J} — {title.replace('PROMES ', 'SEMESTER ').upper()}"])
        w.append(["Unit / Kegiatan"] + [m for m, _ in PT[key]["hdr"]]); w.append([""] + [k for _, k in PT[key]["hdr"]])
        for r in PT[key]["rows"]: w.append(r)
    w = wb.create_sheet("Pengesahan")
    for cell, v in PT["pg"].items(): w[cell] = v
    b = io.BytesIO(); wb.save(b); return base64.b64encode(b.getvalue()).decode()

# ---------- rakit berkas jenjang ----------
s = X
s = re.sub(r'var LMS_JENJANG=\(function\(\)\{.*?\}\)\(\);', f'var LMS_JENJANG="{J}";', s, count=1, flags=re.S)
assert f'var LMS_JENJANG="{J}";' in s
for name, val in (("ELEMENTS", M.ELEMENTS), ("TP", M.TP), ("UNITS", UNITS), ("PROJECTS", PROJECTS), ("GAMES", GAMES),
                  ("LKPD", LKPD), ("LK_Q", LKQ), ("AWK", AWK), ("INFO", INFO), ("FLOWX", FLOWX), ("POSTER", POSTER), ("LK3", LK3), ("PT", PT), ("PANDUAN", M.PANDUAN)):
    s, _ = replace_const(s, name, js(val))
s, _ = replace_const(s, "PEM", PEM_JS)
s, _ = replace_const(s, "PT_XLSX", '"' + pt_xlsx() + '"')
if getattr(M, "DICT_ADD", None) is not None:  # kamus kata Inggris–Indonesia LMS Kelas X dipertahankan, istilah jenjang ditambahkan
    old = re.search(r"const DICT_RAW=`(.*?)`;", s, re.S).group(1)
    have = {l.split("|")[0].lower() for l in old.split("\n")}
    DICT_RAW = old.rstrip("\n") + "".join("\n" + l for l in M.DICT_ADD if l.split("|")[0].lower() not in have)
    gl = DICT_RAW.split("\n")
s = re.sub(r"const DICT_RAW=`.*?`;", lambda m: "const DICT_RAW=`" + DICT_RAW.replace("`", "'").replace("${", "$ {") + "`;", s, count=1, flags=re.S)
# MATERI: buang MATERI[n]=… lalu isi sekaligus
a = s.index("const MATERI = {};"); b = s.index("/* ================= INFOGRAFIS")
s, b = drop_stmts(s, "MATERI[", a, b)
s = s.replace("const MATERI = {};", "const MATERI = " + js(MATERI) + ";", 1)
# TKS: buang TKS[...]=… dan perpanjangan teks
a = s.index("const TKS = {};"); b = s.index("/* ================= VARIASI STIMULUS")
s, b = drop_stmts(s, 'TKS["', a, b)
s = s.replace("const TKS = {};", "const TKS = " + js(TKS) + ";", 1)
s, _ = replace_const(s, "TKX", "[]")
# pengayaan per semester
pg_ = {str(k): {"items": [], "task": v} for k, v in M.PENGAYAAN.items()}
s, _ = replace_const(s, "PENGAYAAN", js(pg_))
# bank soal lama (QBANK) dikosongkan: Bank Soal memakai QBK
for m in reversed(list(re.finditer(r"QBANK\[\d+\]=`", s))):
    e = lit_end(s, m.end() - 1); s = s[:m.end()] + "`" + s[e:]
if re.search(r"const QB_ADD\s*=", s): s, _ = replace_const(s, "QB_ADD", "{}")  # bank soal tambahan Kelas X (LMS Bahasa Inggris)
s = jj_neutral(s, UNITS)
for a, b in getattr(M, "REPL", []): s = s.replace(a, b)  # teks khusus mapel (mis. menu Virtual Lab)
def tks_case(items):  # 5 soal bank satu stimulus -> satu teks format TKA
    st = items[0]["s"]; assert all(i["s"]["t"] == st["t"] for i in items)
    return {**st, "q": [{"t": "pg", "q": i["q"], "o": i["o"], "a": 0, "w": i["e"]} for i in items]}
s = jj_side(s, M, [{**x, "fex0": (L(u["fex"]) if u.get("fex") else [""])[0]} for x, u in zip(UNITS, U)], PROJECTS, {u["n"]: [t[2] for t in u["sec"]] for u in U}, QBK, tks_case)
s = jj_bot(s)
# studi kasus di Materi memakai tabel/grafik
old = '<div class="stim"><span class="eyebrow">📍 Situation</span><div>${esc(c.sit)}</div></div>'
if old in s:
    s = s.replace(old, '${c.d||c.g?skStim({x:[c.sit],d:c.d,g:c.g}):`<div class="stim"><span class="eyebrow">📍 Situation</span><div>${esc(c.sit)}</div></div>`}', 1)
# PANDUAN: blok berlaku untuk jenjang ini, label Fase F
s = s.replace('if(typeof LMS_JENJANG==="string"&&LMS_JENJANG!=="X") return; /* blok ini khusus Kelas X (Fase E) */',
              f'if(typeof LMS_JENJANG==="string"&&LMS_JENJANG!=="{J}") return; /* blok ini khusus Kelas {J} (Fase F) */')
s = s.replace("Capaian Pembelajaran Fase E", "Capaian Pembelajaran Fase F")
# menu: Lab Maya Kelas X disembunyikan (E-Book kini dibuat dari teks unit)
s = re.sub(r'\["lab","[^"]*",1\],', "", s)
s = s.replace('<p class="pst-exm"><b>Contoh:</b> ${e(s[2])}</p>', '${s[2]?`<p class="pst-exm"><b>Contoh:</b> ${e(s[2])}</p>`:""}')
# sisa ajakan Lab Maya di beranda, progres siswa, dan opsi refleksi
s = re.sub(r'\["lab","[^"]{1,4}","[^"]*",1\],', "", s)
s = s.replace("coba Lab Maya, ", "").replace("Lab Maya: ${p.labs}/4 · ", "").replace('"Simulasi Lab Maya"', '"Studi kasus dan sumber"')
# catatan rangka dihapus
s = re.sub(r'const app=document\.querySelector\("\.app"\); if\(app&&!document\.querySelector\("\.rangka-note"\)\)\{.*?app\.parentNode\.insertBefore\(d,app\)\}\n', "", s, count=1, flags=re.S)
# label jenjang
s = re.sub(r"Kelas X(?![I\w-])", "Kelas " + J, s); s = re.sub(r"Class X(?![I\w-])", "Class " + J, s); s = re.sub(r"KELAS X(?![I\w-])", "KELAS " + J, s)
s = s.replace("Fase E", "Fase F").replace("(usia 15-16)", "(usia 16-17)" if J == "XI" else "(usia 17-18)").replace("(age 15-16)", "(age 16-17)" if J == "XI" else "(age 17-18)")
s = re.sub(r"(PROTA_PROMES_[A-Za-z_]+)_X\b", r"\1_" + J, s)
# Bank Soal: QBK
open(PK + "qbk.json", "w").write(js(QBK))
open(PK + "sk_none.py", "w").write("SK = {}\n")
out = PUB + f"{slug}-{j}.html"
open(out, "w", encoding="utf-8").write(s)
subprocess.run(["python3", "/home/claude/skgen/inject.py", out, "sk_none", "--qbk", PK + "qbk.json"] + (["--en"] if getattr(M, "EN", False) else []), check=True, env={"PYTHONPATH": PK, "PATH": "/usr/bin:/bin"})
# RPM format Panduan 2025
D = {"UNITS": UNITS, "TP": M.TP, "LKPD": LKPD, "MATERI": MATERI, "GAMES": GAMES, "PROJECTS": PROJECTS, "PEM": PEM, "PANDUAN": M.PANDUAN}
json.dump(D, open(PK + "rpm_d.json", "w"), ensure_ascii=False); json.dump(M.RPMCFG, open(PK + "rpm_cfg.json", "w"), ensure_ascii=False)
subprocess.run(["python3", "/home/claude/sync/rpm_pm.py", PK + "rpm_d.json", out, PK + "rpm_cfg.json"], check=True)
t = open(out, encoding="utf-8").read().replace("Glosarium, Lab Maya)", "Glosarium, E-Book)"); t = guru.pasang(t, slug, J); open(out, "w", encoding="utf-8").write(t)
# pengalih di berkas Kelas X
xs = open(PUB + slug + ".html", encoding="utf-8").read()
if BASE == slug: xs = jj_bot(jj_engine(jj_head(xs)), own=slug in ("matematika", "bahasa-inggris", "bahasa-indonesia"))
mm = re.search(r"/\*JJ\*/var LMS_JJ=(\[.*?\]);", xs)
have = set(json.loads(mm.group(1))) if mm else set(); have.add(J)
red = (f'/*JJ*/var LMS_JJ={js(sorted(have))};if(LMS_JJ.indexOf(LMS_JENJANG)>=0)'
       f'location.replace("{slug}-"+LMS_JENJANG.toLowerCase()+".html"+location.search+location.hash);/*JJ*/')
xs = re.sub(r"/\*JJ\*/[^\n]*?/\*JJ\*/", "", xs)
anchor = re.search(r'var LMS_JENJANG=\(function\(\)\{.*?\}\)\(\);', xs, re.S)
xs = xs[:anchor.end()] + red + xs[anchor.end():]
open(PUB + slug + ".html", "w", encoding="utf-8").write(xs)
print(f"{slug}-{j}: {len(open(out).read())} B | unit {len(UNITS)} | AWK {sum(len(v['c']) for v in AWK.values())} kasus | TKS {sum(len(v) for v in TKS.values())} kasus | QBK {sum(len(v) for v in QBK.values())} | glosarium {len(gl)}")
