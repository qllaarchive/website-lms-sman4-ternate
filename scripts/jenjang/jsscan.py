"""Pemindai literal JavaScript sederhana: cari akhir objek/larik/string dengan memperhatikan string, template, dan komentar."""

def lit_end(s, i):
    """s[i] adalah '{', '[', '(' atau tanda kutip; kembalikan indeks sesudah penutupnya."""
    if s[i] in "\"'`":
        return _str_end(s, i)
    pairs = {"{": "}", "[": "]", "(": ")"}
    stack = [pairs[s[i]]]
    j = i + 1
    while stack:
        c = s[j]
        if c in "\"'`":
            j = _str_end(s, j); continue
        if c == "/" and s[j + 1] == "/":
            j = s.index("\n", j); continue
        if c == "/" and s[j + 1] == "*":
            j = s.index("*/", j) + 2; continue
        if c in pairs:
            stack.append(pairs[c])
        elif c in ")]}":
            assert c == stack[-1], f"kurung tidak cocok di {j}: {s[j-40:j+40]!r}"
            stack.pop()
        j += 1
    return j

def _str_end(s, i):
    q = s[i]; j = i + 1
    while True:
        c = s[j]
        if c == "\\":
            j += 2; continue
        if c == q:
            return j + 1
        if q == "`" and c == "$" and s[j + 1] == "{":
            j = lit_end(s, j + 1); continue
        j += 1

def replace_const(s, name, new_js, start=0):
    """Ganti nilai `const NAME = <literal>` (pertama sesudah start) dengan new_js. Kembalikan (teks, indeks akhir)."""
    import re
    m = re.compile(r"(?:const|var|let)\s+" + re.escape(name) + r"\s*=\s*").search(s, start)
    assert m, "tidak ditemukan: " + name
    a = m.end(); b = lit_end(s, a)
    s = s[:a] + new_js + s[b:]
    return s, a + len(new_js)

def drop_stmts(s, prefix, a, b):
    """Buang semua pernyataan `prefix...= <literal>;` di antara indeks a dan b. Kembalikan (teks, b baru)."""
    seg = s[a:b]; res = ""; j = 0
    while True:
        k = seg.find(prefix, j)
        if k < 0:
            res += seg[j:]; break
        res += seg[j:k]
        e = lit_end(seg, k + prefix.index("["))  # akhir kunci [..]
        while True:                              # rantai .a [b] (args)
            while seg[e] in " \t": e += 1
            if seg[e] in "[(": e = lit_end(seg, e)
            elif seg[e] == "." :
                e += 1
                while seg[e].isalnum() or seg[e] in "_$": e += 1
            else: break
        if seg[e] == "=":                        # penugasan: lewati nilainya
            e += 1
            while seg[e] in " \n\t": e += 1
            e = lit_end(seg, e)
        while e < len(seg) and seg[e] in " ;": e += 1
        if e < len(seg) and seg[e] == "\n": e += 1
        j = e
    s2 = s[:a] + res + s[b:]
    return s2, a + len(res)

if __name__ == "__main__":
    t = 'x; const A = {a:"}",b:[1,2,`${"]"}`],c:/*}*/1}; const B=[1];\nM[1] = {q:"a"};\nM[2]={q:"b"}; rest'
    t2, _ = replace_const(t, "A", "{z:1}")
    assert t2.startswith('x; const A = {z:1}; const B=[1];'), t2
    t2 += '\nM[3][0].q.splice(1,0,f("=",[1]));'
    t3, _ = drop_stmts(t2, "M[", 0, len(t2))
    assert t3.rstrip().endswith("rest") and "M[" not in t3, t3
    print("jsscan ok")
