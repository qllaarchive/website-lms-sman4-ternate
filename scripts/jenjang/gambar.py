"""Pindahkan gambar e-book Kelas X dari base64 ke berkas public/mapel/img/ agar halaman ringan. Aman dijalankan berulang."""
import base64, glob, os, re
D = "/home/claude/website-lms-sman4-ternate/public/mapel"; os.makedirs(D + "/img", exist_ok=True)
for f in sorted(glob.glob(D + "/*.html")):
    slug = os.path.basename(f)[:-5]; s = open(f, encoding="utf8", newline="").read(); n = 0
    def simpan(m):
        global n
        n += 1; nama = f"img/{slug}-{n:02d}.{'jpg' if m[1] == 'jpeg' else m[1]}"
        open(f"{D}/{nama}", "wb").write(base64.b64decode(m[2])); return f'"{nama}"'
    pola = r'"data:image/(\w+);base64,([A-Za-z0-9+/=]{2000,})"'
    def larik(m): return re.sub(pola, simpan, m[0])
    t = re.sub(r"const AFO_IMG=\[[^\]]*\]", larik, s)
    t = re.sub(r"AFO_IMG\.push\([^)]*\)", larik, t)
    if t != s:
        open(f, "w", encoding="utf8", newline="").write(t); print(slug, n, "gambar,", len(s) // 1024, "→", len(t) // 1024, "KB")
