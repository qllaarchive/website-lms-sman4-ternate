"""Acak urutan tampilan opsi (jawaban benar tidak selalu di A) pada asesmen, kuis unit, dan studi kasus materi.
Urutan tetap per soal (hash teks soal) agar tidak melompat saat render ulang; data-o tetap indeks asli sehingga penilaian tidak berubah.
pakai: python3 optfix.py file.html ...   (aman dijalankan berulang)"""
import sys

HELPER = ('function optOrd(n,key){let h=2166136261;for(const c of String(key))h=Math.imul(h^c.charCodeAt(0),16777619)>>>0;'
          'const o=[...Array(n).keys()];for(let i=n-1;i>0;i--){h=(Math.imul(h,1103515245)+12345)>>>0;const r=(h>>>16)%(i+1);[o[i],o[r]]=[o[r],o[i]]}return o}\n')
# versi lama memakai bit rendah LCG (h%(i+1)) sehingga jawaban benar terlalu sering di A
OLD_R = 'const r=h%(i+1);'
NEW_R = 'const r=(h>>>16)%(i+1);'
EDITS = [  # (awal segmen lama, awal segmen baru, huruf lama, huruf baru)
    ('${it.o.map((o,j)=>{const ok=multi', '${optOrd(it.o.length,it.q).map((j,k,_,o=it.o[j])=>{const ok=multi', '"ABCDE"[j]', '"ABCDE"[k]'),
    ('${q.o.map((o,j)=>`<button type="button" class="opt ${got&&j===q.a', '${optOrd(q.o.length,q.q).map((j,k,_,o=q.o[j])=>`<button type="button" class="opt ${got&&j===q.a', '"ABCD"[j]', '"ABCD"[k]'),
    ('${q[1].map((o,j)=>`<button type="button" class="opt ${got&&j===q[2]', '${optOrd(q[1].length,q[0]).map((j,k,_,o=q[1][j])=>`<button type="button" class="opt ${got&&j===q[2]', '"ABCD"[j]', '"ABCD"[k]'),
]

def fix(s):
    if "function optOrd(" in s:
        i = s.index("function optOrd(")
        j = s.index("\n", i)
        if OLD_R in s[i:j]:
            return s[:i] + s[i:j].replace(OLD_R, NEW_R) + s[j:], 1
        return s, 0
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
    t2, m = fix(t.replace(NEW_R, OLD_R)); assert m == 1 and NEW_R in t2 and fix(t2)[1] == 0
    # sebaran posisi jawaban benar (indeks 0) harus hampir rata untuk 4 opsi
    def ord_(n, key):
        h = 2166136261
        for ch in key: h = ((h ^ ord(ch)) * 16777619) & 0xFFFFFFFF
        o = list(range(n))
        for i in range(n - 1, 0, -1):
            h = (h * 1103515245 + 12345) & 0xFFFFFFFF; r = (h >> 16) % (i + 1); o[i], o[r] = o[r], o[i]
        return o
    cnt = [0] * 4
    for k in range(4000): cnt[ord_(4, "soal nomor %d tentang Pancasila" % k).index(0)] += 1
    assert all(800 < c < 1200 for c in cnt), cnt
    for f in sys.argv[1:]:
        s = open(f, encoding="utf-8").read(); s2, n = fix(s)
        if n: open(f, "w", encoding="utf-8").write(s2)
        print(f, n)
