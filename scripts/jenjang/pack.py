"""Baca paket konten jenjang (units.txt, awk.txt, tks.txt, qb*.txt) menjadi struktur data LMS."""
import glob, os, re

def tbl(t):
    t = (t or "").strip()
    if not t or t == "-": return None
    if t.startswith("G:"):
        k, ti, l, v, u = (t[2:].split("|") + [""])[:5]
        return {"g": {"k": k, "t": ti, "l": l.split(","), "v": [float(x) if "." in x else int(x) for x in v.split(",")], "u": u}}
    rows = [[c.strip() for c in r.split(";")] for r in t.split(" / ")]
    assert all(len(r) == len(rows[0]) for r in rows), "kolom tabel tidak sama: " + t[:80]
    return {"d": rows}

P = lambda s: s.replace("¶", "\n\n").strip()
L = lambda s: [x.strip() for x in s.split(";;") if x.strip()]

def units(path):
    out = []
    for blk in re.split(r"(?m)^## ", open(path, encoding="utf-8").read())[1:]:
        lines = blk.strip("\n").split("\n")
        n = int(lines[0].strip()); u = {"n": n, "quiz": [], "sec": [], "g": {1: [], 2: [], 3: []}}
        for ln in lines[1:]:
            if not ln.strip() or ln.startswith("#"): continue
            k, v = ln.split(":", 1); k = k.strip(); v = v.strip()
            if k == "meta":
                for kv in v.split(" | "):
                    a, b = kv.split("=", 1); u[a.strip()] = b.strip()
            elif k == "quiz":
                p = [x.strip() for x in v.split(" || ")]; assert len(p) == 6, ln[:80]
                assert len(set(p[1:5])) == 4, p
                u["quiz"].append({"q": p[0], "o": p[1:5], "a": 0, "w": p[5]})
            elif k == "sec":
                p = [x.strip() for x in v.split(" || ")]; assert len(p) == 3, ln[:80]
                u["sec"].append([p[0], P(p[1]), p[2]])
            elif k in ("g1", "g2", "g3"):
                p = [x.strip() for x in v.split(" || ")]; assert len(p) == 4 and len(set(p[1:])) == 3, ln[:80]
                u["g"][int(k[1])].append(p)
            else:
                assert k not in u or k in ("title",), "kunci ganda: " + k
                u[k] = v
        out.append(u)
    return out

def _q(ln):
    kind, body = ln[0], ln[2:]
    p = [x.strip() for x in body.split(" || ")]
    if kind == "P":
        assert len(p) == 6 and len(set(p[1:5])) == 4, ln[:90]
        return {"t": "pg", "q": p[0], "o": p[1:5], "a": 0, "w": p[5]}
    if kind == "K":
        opts = p[1:-1]; a = [i for i, o in enumerate(opts) if o.startswith("*")]
        opts = [o.lstrip("*").strip() for o in opts]
        assert len(opts) >= 4 and 2 <= len(a) < len(opts) and len(set(opts)) == len(opts), ln[:90]
        return {"t": "pgk", "q": p[0], "o": opts, "a": a, "w": p[-1]}
    if kind == "G":
        assert len(p) == 3, ln[:90]
        s = []
        for st in L(p[1]):
            m = re.match(r"(.*?)\s*=([BS])$", st); assert m, st
            s.append([m.group(1).strip(), 0 if m.group(2) == "B" else 1])
        assert len(s) >= 1, ln[:90]
        return {"t": "kat", "q": p[0], "c": ["Benar", "Salah"], "s": s, "w": p[2]}
    raise ValueError(ln[:60])

def cases(path):
    """'## kunci' lalu 'C judul | paragraf | TBL' diikuti baris soal P/K/G."""
    out, key, cur = {}, None, None
    for ln in open(path, encoding="utf-8"):
        ln = ln.rstrip("\n")
        if not ln.strip() or ln.startswith("#!"): continue
        if ln.startswith("## "): key = ln[3:].strip(); out[key] = []; continue
        if ln.startswith("C "):
            p = ln[2:].split(" | ")
            cur = {"t": p[0].strip(), "x": [p[1].strip()]}
            t = tbl(p[2] if len(p) > 2 else "")
            assert t and len(cur["x"][0]) > 150, "kasus pendek/tanpa tabel: " + cur["t"]
            cur.update(t); cur["q"] = []; out[key].append(cur); continue
        cur["q"].append(_q(ln))
    return out

def qbk(folder):
    Q, n, S = {}, None, None
    for p in sorted(glob.glob(os.path.join(folder, "qb*.txt"))):
        for ln in open(p, encoding="utf-8"):
            ln = ln.rstrip("\n")
            if not ln.strip(): continue
            if ln.startswith("## "): n = ln[3:].strip(); Q.setdefault(n, []); continue
            if ln.startswith("S "):
                parts = ln[2:].split(" | ")
                S = {"t": parts[0].strip(), "x": [parts[1].strip()]}
                t = tbl(parts[2] if len(parts) > 2 else "")
                assert t and len(S["x"][0]) > 150, "stimulus pendek: " + S["t"]
                S.update(t); continue
            if ln.startswith("Q "):
                p6 = ln[2:].split(" || "); assert len(p6) == 6, ln[:90]
                W = []
                for w in p6[2:5]:
                    assert " ~ " in w, w
                    a, b = w.split(" ~ ", 1); W.append((a.strip(), b.strip()))
                o = [p6[1].strip()] + [w[0] for w in W]
                assert len(set(o)) == 4, o
                Q[n].append({"s": S, "q": p6[0].strip(), "o": o, "w": [""] + [w[1] for w in W], "e": p6[5].strip()})
    return Q
