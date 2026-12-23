"""Pasang Lab Maya Fase F di 32 halaman XI/XII. Isi: public/mapel/lab/<slug>.js, mesin: lab/mesin.js.
jj_gen.py melepas Lab Maya Kelas X; langkah ini mengembalikan menunya. Aman dijalankan berulang."""
import glob, os, re, sys
D = "/home/claude/website-lms-sman4-ternate/public/mapel"

def pasang(s, slug):
    if "lab/mesin.js" in s: return s
    en = slug.startswith("bahasa-inggris"); N = "Virtual Lab" if en else "Lab Maya"
    def ganti(a, b, c=1):
        nonlocal s; assert s.count(a) == c, (slug, a[:60], s.count(a)); s = s.replace(a, b)
    i = s.index("const LABS = [];"); j = s.rindex("<script>", 0, i)
    s = s[:j] + f'<script src="lab/{slug}.js"></script>\n' + s[j:]
    ganti("const LABS = [];", "const LABS = (window.LAB_F||[]).map(l=>({...l,name:l.n,icon:l.i,desc:l.d,lkpd:l.lk,latihan:l.q.map(([q,o,w])=>({q,o,a:0,w}))}));")
    s, n = re.subn(r'(const NAV = \[.*?\["path","[^"]*"\],)', lambda m: m.group(1) + f'["lab","{N}",1],', s, count=1); assert n == 1, slug
    s, n = re.subn(r'(const tiles=\[.*?\["game","🎮","[^"]*"\],)', lambda m: m.group(1) + f'["lab","🧪","{N}",1],', s, count=1); assert n == 1, slug
    ganti('includes(h)&&h!=="lab") R.v=h', "includes(h)) R.v=h")
    ganti("lab=LABS.find(l=>l.id===LAB_FOR[u.tp[0]])", "lab=LABS.find(l=>l.u.includes(u.n))")
    # tombol lab terkait pada tab Tujuan unit
    s, n = re.subn(r'(<button class="btn" data-act="tab" data-t="materi">[^<]*</button>)(</div></div>`;)',
                   lambda m: m.group(1) + "${(l=>l?`<button class=\"btn lab\" data-act=\"lab\" data-l=\"${l.id}\" data-lt=\"tujuan\">🧪 " + N + ": ${esc(l.name)}</button>`:\"\")(LABS.find(l=>l.u.includes(u.n)))}" + m.group(2), s, count=1); assert n == 1, slug
    s, n = re.subn(r'(const US_CAT=\[.*?"#f08a24"\],)', lambda m: m.group(1) + f'["lab","🧪","{N}","{N}","#1f9d6b"],', s, count=1); assert n == 1, slug
    muat = "Loading the lab…" if en else "Memuat Lab Maya…"
    ganti("function labView(){", 'function labView(){ if(window.LAB_F) return `<p class="card pad">' + muat + "</p>`;")  # layar awal, diganti mesin.js
    k = s.index("</script>", s.index("function labView(){")) + 9  # sebelum skrip yang memulihkan layar terakhir
    return s[:k] + '\n<script src="lab/mesin.js"></script>' + s[k:]

if __name__ == "__main__":
    n = 0
    for f in sorted(glob.glob(D + "/*-xi.html") + glob.glob(D + "/*-xii.html")):
        slug = os.path.basename(f)[:-5]; assert os.path.exists(f"{D}/lab/{slug}.js"), slug
        s = open(f, encoding="utf8", newline="").read(); t = pasang(s, slug)
        if t != s: open(f, "w", encoding="utf8", newline="").write(t); n += 1
    print("Lab Maya terpasang:", n)
