# LKPD: siswa memilih satu level sendiri; proyek: kotak unggah file baru + link karya di tabel guru. Aman dijalankan ulang.
import re,glob,os
D='/home/claude/website-lms-sman4-ternate/public/mapel/'
def sekali(h,a,b,f):
    assert h.count(a)==1,(f,h.count(a),a[:80]); return h.replace(a,b)
for p in sorted(glob.glob(D+'*.html')):
    f=os.path.basename(p)
    if f=='tik.html': continue
    h=o=open(p,encoding='utf8').read(); en=f.startswith('bahasa-inggris')
    if 'src="unggah.js"' in h: continue
    h=h.replace('</head>','<script src="unggah.js"></script>\n</head>',1)
    # kotak A · unggah
    m=list(re.finditer(r'(<h4 style="color:var\(--e3\)">A · Up\w+[^<]*</h4>|<h4 style="color:var\(--e3\)">A · Unggah file</h4>)(<p class="small muted">.*?\$\{s\.upAt\?`<span class="pill good">[^`]*`:""\})(</div>)',h,re.S)); assert len(m)==1,(f,len(m))
    m=m[0]; h=h[:m.start(2)]+'${typeof upKotak==="function"&&upKotak(n)||`'+m.group(2)+'`}'+h[m.end(2):]
    if not en: h=sekali(h,'berupa <b>file</b> (PDF, DOCX, PPTX, gambar)','berupa <b>file</b> (${window.UP_URL?"video, dokumen, atau foto":"PDF, DOCX, PPTX, gambar"})',f) if 'berupa <b>file</b> (PDF, DOCX, PPTX, gambar)' in h else h
    if f!='pendais.html':
        h=sekali(h,'<td>${ok(s.proyek)}</td>','<td>${ok(s.proyek)}${typeof upTaut==="function"?upTaut(s.pj):""}</td>',f)
    n=h.count('else if(jenis==="Proyek"&&uRe.test(un)) s.proyek="✓";'); assert n==(1 if f!='pendais.html' else n),(f,n)
    h=h.replace('else if(jenis==="Proyek"&&uRe.test(un)) s.proyek="✓";','else if(jenis==="Proyek"&&uRe.test(un)){s.proyek="✓"; if(/^https:\\/\\/\\S+$/.test(ket||"")&&!(s.pj=s.pj||[]).includes(ket)) s.pj.push(ket)}')
    # LKPD: lepas kunci level
    if f!='pendais.html':
        a=h.index('/* ================= LKPD: level dikunci'); b=h.index('})();',a)
        T=(('Do the Initial Assessment first','Your Initial Assessment (pre-test) score is used to suggest a worksheet level (Low, Middle, or High). Finish it first, then choose the level you want.','Go to the Initial Assessment',
            'Choose <b>one level only</b>. You work on the level you choose, and the last level you save is the one that counts.','your suggestion') if en else
           ('Kerjakan Asesmen Awal dulu','Nilai Asesmen Awal (pre-test) dipakai untuk menyarankan level LKPD (Low, Middle, atau High). Selesaikan dulu, lalu pilih level yang kamu mau.','Buka Asesmen Awal',
            'Pilih <b>satu level saja</b>. Kamu cukup mengerjakan level itu, dan yang dinilai adalah level yang terakhir kamu simpan.','saran untukmu'))
        h=h[:a]+f'''/* ================= LKPD: siswa memilih satu level =================
   Asesmen Awal wajib dikerjakan dulu; nilainya hanya menyarankan level (< 60 Low · 60–79 Middle · ≥ 80 High).
   Dibuat oleh Ibu Dewi Sartika H. Bau */
(function(){{
 const _view=lkpdView;
 lkpdView=function(u){{const n=u.n;
  if(!isTeacher()&&!((S.lkpd||{{}})[n]||{{}}).lv&&!lkAutoLv(n))
   return `<div class="card pad stack" style="text-align:center;max-width:560px;margin:0 auto"><div style="font-size:46px">📝</div>
    <h3 style="margin:0">{T[0]}</h3>
    <p class="muted" style="margin:0">{T[1]}</p>
    <div><button class="btn" data-act="lkGoAw" data-n="${{n}}">📝 {T[2]}</button></div></div>`;
  let h=_view.apply(this,arguments);
  if(!isTeacher()) h=h.replace('<div class="lk3-lv">','<p style="margin:0">{T[3]}</p><div class="lk3-lv">').replace(/>rekomendasi<\\/span>/g,">{T[4]}</span>");
  return h}};
 document.addEventListener("click",e=>{{const g=e.target.closest("[data-act=lkGoAw]"); if(g){{e.preventDefault(); go("unit",{{u:+g.dataset.n,tab:"awal"}})}}}},true);
'''+h[b:]
    open(p,'w',encoding='utf8').write(h); print(f,end=' ')
