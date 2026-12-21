"""Acak urutan tampilan opsi (jawaban benar tidak selalu di A) pada asesmen, kuis unit, dan studi kasus materi.
Urutan tetap per soal (hash teks soal) agar tidak melompat saat render ulang; data-o tetap indeks asli sehingga penilaian tidak berubah.
pakai: python3 optfix.py file.html ...   (aman dijalankan berulang)"""
import sys

HELPER = ('function optOrd(n,key){let h=2166136261;for(const c of String(key))h=Math.imul(h^c.charCodeAt(0),16777619)>>>0;'
          'const o=[...Array(n).keys()];for(let i=n-1;i>0;i--){h=(Math.imul(h,1103515245)+12345)>>>0;const r=h%(i+1);[o[i],o[r]]=[o[r],o[i]]}return o}\n')
EDITS = [  # (awal segmen lama, awal segmen baru, huruf lama, huruf baru)
    ('${it.o.map((o,j)=>{const ok=multi', '${optOrd(it.o.length,it.q).map((j,k,_,o=it.o[j])=>{const ok=multi', '"ABCDE"[j]', '"ABCDE"[k]'),
    ('${q.o.map((o,j)=>`<button type="button" class="opt ${got&&j===q.a', '${optOrd(q.o.length,q.q).map((j,k,_,o=q.o[j])=>`<button type="button" class="opt ${got&&j===q.a', '"ABCD"[j]', '"ABCD"[k]'),
    ('${q[1].map((o,j)=>`<button type="button" class="opt ${got&&j===q[2]', '${optOrd(q[1].length,q[0]).map((j,k,_,o=q[1][j])=>`<button type="button" class="opt ${got&&j===q[2]', '"ABCD"[j]', '"ABCD"[k]'),
]

def fix(s):
    if "function optOrd(" in s: return s, 0
    n = 0
    for old, new, la, lb in EDITS:
        i = s.find(old)
        if i < 0: continue
        e = s.index('.join("")', i)
        seg = s[i:e]
        assert seg.count(la) == 1, (old[:30], seg.count(la))
        s = s[:i] + seg.replace(old, new, 1).replace(la, lb) + s[e:]; n += 1
    if n:
        i = s.index("function renderItem(")
        s = s[:i] + HELPER + s[i:]
    return s, n

if __name__ == "__main__":
    t, _ = fix('x\nfunction renderItem(id,it){${it.o.map((o,j)=>{const ok=multi;"ABCDE"[j]}).join("")}')
    assert "optOrd(it.o.length" in t and '"ABCDE"[k]' in t and t.count("function optOrd(") == 1
    for f in sys.argv[1:]:
        s = open(f, encoding="utf-8").read(); s2, n = fix(s)
        if n: open(f, "w", encoding="utf-8").write(s2)
        print(f, n)
