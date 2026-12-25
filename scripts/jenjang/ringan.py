# Meringankan halaman LMS: RPM guru dimuat saat dibuka, gambar & pustaka dipisah, bank soal lama dilepas, huruf dari situs sendiri.
# Langkah TERAKHIR sesudah regen.sh (jj_gen.py butuh halaman Kelas X versi sebelum langkah ini, commit 5e34645). Aman dijalankan ulang.
import re,glob,os,io,base64,hashlib,shutil,json
from PIL import Image
D='/home/claude/website-lms-sman4-ternate/public/mapel/'
for d in ('rpm','pustaka','font'): os.makedirs(D+d,exist_ok=True)
def tulis(p,s): open(D+p,'w',encoding='utf8').write(s)
def webp(b,nama,q=78):
    p=D+'img/'+nama
    if not os.path.exists(p): Image.open(io.BytesIO(b)).convert('RGB').save(p,'WEBP',quality=q,method=6)
    return 'img/'+nama
sidik=lambda b:hashlib.md5(b).hexdigest()[:6]

# 1. foto e-book: JPG → WebP
for p in sorted(glob.glob(D+'img/*.jpg')):
    webp(open(p,'rb').read(),os.path.basename(p)[:-4]+'.webp',76); os.remove(p)

# 2. huruf dari situs sendiri (sebelumnya Google Fonts)
F='/tmp/font/'
if not os.path.exists(D+'font/huruf.css') and os.path.isdir(F):
    css='/* Baloo 2, Nunito, Kalam, EB Garamond, Amiri Quran, Scheherazade New — SIL Open Font License 1.1, lihat LISENSI.txt */\n'; lis=''
    for paket,fam,berkas in [('variable-nunito','Nunito',['index.css']),('variable-baloo-2','Baloo 2',['index.css']),('variable-eb-garamond','EB Garamond',['index.css']),('kalam','Kalam',['400.css','700.css']),('amiri-quran','Amiri Quran',['400.css']),('scheherazade-new','Scheherazade New',['400.css','700.css'])]:
        P=glob.glob(F+'fontsource-'+paket+'-*/package/')[0]; lis+='=== '+fam+' ===\n'+open(P+'LICENSE',encoding='utf8').read()+'\n\n'
        for b in berkas:
            for blok in re.findall(r'/\* (\S+) \*/\s*(@font-face \{.*?\n\})',open(P+b,encoding='utf8').read(),re.S):
                m=re.search(r'files/([\w\-]+-(?:latin|latin-ext|arabic)-(?:wght|\d+)-normal\.woff2)',blok[1])
                if not m: continue
                shutil.copy(P+'files/'+m.group(1),D+'font/'+m.group(1)); ur=re.search(r'unicode-range: ([^;]+);',blok[1]); w=re.search(r'font-weight: ([^;]+);',blok[1]).group(1)
                css+=f"@font-face{{font-family:'{fam}';font-style:normal;font-display:swap;font-weight:{w};src:url({m.group(1)}) format('woff2');"+(f"unicode-range:{ur.group(1)}" if ur else '')+'}\n'
    tulis('font/huruf.css',css); tulis('font/LISENSI.txt',lis)

for p in sorted(glob.glob(D+'*.html')):
    f=os.path.basename(p); slug=f[:-5]
    if slug=='tik': continue
    h=o=open(p,encoding='utf8').read()
    h=re.sub(r'(img/[a-z\-]+-\d+)\.jpg',r'\1.webp',h)
    h=re.sub(r'<link rel="preconnect" href="https://fonts\.g[^>]+>\s*','',h)
    h=re.sub(r'<link rel="stylesheet" href="https://fonts\.googleapis\.com/[^>]+>','<link rel="stylesheet" href="font/huruf.css">',h)
    # gambar pembuka
    m=re.search(r'(<div class="scene"><img )src="data:image/\w+;base64,([^"]+)"',h)
    if m:
        b=base64.b64decode(m.group(2)); w,t=Image.open(io.BytesIO(b)).size
        h=h[:m.start()]+f'{m.group(1)}src="{webp(b,"pembuka-"+sidik(b)+".webp",74)}" width="{w}" height="{t}" loading="lazy" decoding="async"'+h[m.end():]
    # tokoh pada infografis
    def tokoh(m): b=base64.b64decode(m.group(2)); return m.group(1)+':"'+webp(b,'tokoh-'+m.group(1)+'-'+sidik(b)+'.webp')+'"'
    h=re.sub(r'(?<=const CHAR_IMG=\{)[^}]+(?=\})',lambda x:re.sub(r'(boy|girl):"data:image/\w+;base64,([^"]+)"',tokoh,x.group(0)),h,count=1)
    # pustaka Neon Realtime: sama di semua mapel, cukup sekali unduh
    m=re.search(r'<script>\s*(/\* Neon Realtime client.*?)</script>',h,re.S)
    if m:
        s=m.group(1).strip()+'\n'; n='pustaka/neon-realtime-'+sidik(s.encode())+'.js'; tulis(n,s); h=h[:m.start()]+f'<script src="{n}"></script>'+h[m.end():]
    # RPM guru
    m=re.search(r'\nconst RPM=(\{".*\});[ \t]*\n',h)   # hanya bila isinya masih ada di halaman
    if m:
        json.loads(m.group(1)); tulis('rpm/'+slug+'.js','window.RPM_DATA='+m.group(1)+';\n')
        h=h[:m.start()]+f'''
const RPM={{}};
/* isi RPM baru diunduh saat guru membuka menu ini, supaya halaman siswa ringan */
function rpmMuat(){{if(!rpmMuat.jalan){{const s=document.createElement("script"); rpmMuat.jalan=true; s.src="rpm/{slug}.js";
  s.onload=()=>{{Object.assign(RPM,window.RPM_DATA); if(R.v==="rpm") render()}};
  s.onerror=()=>{{rpmMuat.jalan=false; s.remove(); const b=document.getElementById("rpmTunggu"); if(b) b.textContent="RPM gagal dimuat. Periksa internet, lalu buka lagi menu RPM Guru."}};
  document.head.append(s)}} return `<div class="card pad" id="rpmTunggu" role="status">Memuat RPM…</div>`}}
'''+h[m.end():]
        a='function rpmView(){'; assert h.count(a)==1,f; h=h.replace(a,a+'\n  if(!Object.keys(RPM).length) return rpmMuat();')
    m=re.search(r'const RPM_LOGO="data:image/(\w+);base64,([^"]+)"',h)
    if m:
        b=base64.b64decode(m.group(2)); n='img/logo-rpm-'+sidik(b)+'.png'
        if m.group(1)=='png': open(D+n,'wb').write(b)
        else: n=webp(b,'logo-rpm-'+sidik(b)+'.webp')
        h=h[:m.start()]+f'const RPM_LOGO="{n}"'+h[m.end():]
    # bank soal lama: sudah digantikan QBK (studi kasus) di semua unit
    if 'var QBK=' in h:
        h=re.sub(r'QBANK\[\d+\]=`[^`]*`;?\s*','',h)
        h=re.sub(r'const QB_ADD=\{[^{}]*?\};\s*for\(const k in QB_ADD\)[^\n]*?QB_ADD\[k\];','',h,flags=re.S)
    h=h.replace(' fetchpriority="high" decoding="async"',' loading="lazy" decoding="async"')   # di HP foto ini disembunyikan, jadi tidak ikut diunduh
    # rapikan: menu HP menempel ke bilah atas, tombol Aa di samping profil, notifikasi lebih lebar, isi tanpa bingkai fokus
    if 'id="rapi"' not in h:
        h=h.replace('</head>','''<style id="rapi">
#main:focus-visible{outline:none}
.toast{width:max-content;max-width:min(calc(100vw - 32px),440px)}
.mu-aa~.user{margin-left:0}
@media (max-width:900px){.app{padding-top:0}.side{margin-inline:calc(-1*max(16px,env(safe-area-inset-left,0px)))!important}}
@media (max-width:600px){.scene{display:none}}
</style>
</head>''',1)
    if h!=o: open(p,'w',encoding='utf8').write(h); print(f'{slug} {len(o)//1024}→{len(h)//1024}',end=' · ')
