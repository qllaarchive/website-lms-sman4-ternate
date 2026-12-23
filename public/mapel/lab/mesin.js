/* Dibuat oleh Ibu Dewi Sartika H. Bau · Lab Maya Fase F · SMA Negeri 4 Kota Ternate
   Satu mesin untuk semua mapel XI/XII. Isi tiap halaman ada di lab/<slug>.js (window.LAB_F).
   Jenis simulasi (k): model = penggeser + grafik + misi, urut = susun langkah, pilah = kelompokkan, putus = keputusan bertahap */
(function(){
"use strict";
if(typeof LABS==="undefined"||!LABS.length) return;
const EN=!!window.LAB_EN, T=(a,b)=>EN?b:a, X={}, W=["var(--blue)","var(--bad)","var(--e3)","var(--lab)"];
const num=(x,d=1)=>Number.isFinite(x)?x.toLocaleString(EN?"en-US":"id-ID",{maximumFractionDigits:d}):"–";
const acak=n=>{const a=[...Array(n).keys()];do{for(let i=n-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}}while(n>1&&a.every((v,i)=>v===i));return a};
const cari=id=>LABS.find(l=>l.id===id);
const baru=l=>({model:()=>({v:Object.fromEntries(l.v.map(a=>[a[0],a[6]])),ok:{},cek:{},cat:[]}),urut:()=>({s:0,o:l.s.map(x=>acak(x[1].length)),n:{},cek:{},ok:{}}),pilah:()=>({o:acak(l.it.length),a:{},cek:false}),putus:()=>({r:0,p:[],o:l.r.map(x=>acak(x.o.length)),lihat:false})})[l.k]();
const st=l=>X[l.id]||(X[l.id]=baru(l));
function skor(l,n,ket){S.lab[l.id]=Math.max(n,S.lab[l.id]||0);logScore("Lab Maya – "+l.name,T("Lab Maya","Virtual Lab"),n,ket);toast(T("Skor simulasi: ","Simulation score: ")+n)}

/* ---- grafik ---- */
function sumbu(a,b){const s=(b-a)/4;return [0,1,2,3,4].map(i=>a+s*i)}
function grafik(l,v){
 const g=l.g,H=300,w=560,L=58,B=46,R0=14,A=16,pw=w-L-R0,ph=H-A-B;let isi="",ket="";
 if(g.b){const D=g.b(v),mx=g.max||Math.max(1e-9,...D.map(d=>d[1]))*1.15,mn=Math.min(0,...D.map(d=>d[1]))*1.15,Y=y=>A+ph*(1-(Math.max(mn,Math.min(mx,y))-mn)/(mx-mn)),bw=pw/D.length;
  isi=sumbu(mn,mx).map(t=>`<line x1="${L}" x2="${w-R0}" y1="${Y(t)}" y2="${Y(t)}" stroke="var(--line)"/><text x="${L-6}" y="${Y(t)+4}" text-anchor="end">${num(t,mx<5?2:0)}</text>`).join("")
   +D.map(([n,y],i)=>`<rect x="${L+bw*i+bw*.18}" width="${bw*.64}" y="${Math.min(Y(0),Y(y))}" height="${Math.max(1,Math.abs(Y(0)-Y(y)))}" rx="5" fill="${W[i%4]}"/><text x="${L+bw*(i+.5)}" y="${Math.min(Y(0),Y(y))-5}" text-anchor="middle" style="font-weight:800;fill:var(--ink)">${num(y,g.d??1)}</text><text x="${L+bw*(i+.5)}" y="${H-B+16}" text-anchor="middle">${esc(n)}</text>`).join("");
  ket=D.map(d=>d[0]+" "+num(d[1])).join(", ")}
 else{const [xl,x0,x1]=g.x,P=(g.p?g.p(v):[]).filter(p=>Number.isFinite(p[0])&&Number.isFinite(p[1])),N=80,K=g.f.map(([n,f])=>[n,Array.from({length:N+1},(_,i)=>{const x=x0+(x1-x0)*i/N;return [x,f(x,v)]})]);
  let [yl,y0,y1]=g.y;if(y1===undefined){const a=K.flatMap(k=>k[1].map(p=>p[1])).filter(Number.isFinite);y0=Math.min(0,...a);y1=Math.max(1e-9,...a)*1.1}
  const PX=x=>L+pw*(x-x0)/(x1-x0),PY=y=>A+ph*(1-(y-y0)/(y1-y0));
  isi=sumbu(y0,y1).map(t=>`<line x1="${L}" x2="${w-R0}" y1="${PY(t)}" y2="${PY(t)}" stroke="var(--line)"/><text x="${L-6}" y="${PY(t)+4}" text-anchor="end">${num(t,y1-y0<8?2:0)}</text>`).join("")+sumbu(x0,x1).map(t=>`<text x="${PX(t)}" y="${H-B+16}" text-anchor="middle">${num(t,x1-x0<8?2:0)}</text>`).join("")
   +`<clipPath id="lxc"><rect x="${L}" y="${A-4}" width="${pw}" height="${ph+8}"/></clipPath><g clip-path="url(#lxc)">`+K.map(([,a],i)=>{let d="",m=true;for(const [x,y] of a){if(!Number.isFinite(y)){m=true;continue}d+=(m?"M":"L")+PX(x).toFixed(1)+" "+Math.max(-999,Math.min(1999,PY(y))).toFixed(1);m=false}return `<path d="${d}" fill="none" stroke="${W[i%4]}" stroke-width="3" stroke-linejoin="round"/>`}).join("")
   +P.map(([x,y,n])=>`<circle cx="${PX(x)}" cy="${PY(y)}" r="6" fill="var(--sun)" stroke="var(--ink)" stroke-width="2"/>${n?`<text x="${PX(x)+(PX(x)>w*.7?-10:10)}" y="${Math.max(A+12,PY(y)-10)}" text-anchor="${PX(x)>w*.7?"end":"start"}" style="font-weight:800;fill:var(--ink)">${esc(n)}</text>`:""}`).join("")+`</g><text x="${L+pw/2}" y="${H-8}" text-anchor="middle" style="font-weight:800">${esc(xl)}</text><text x="14" y="${A+ph/2}" text-anchor="middle" transform="rotate(-90 14 ${A+ph/2})" style="font-weight:800">${esc(yl)}</text>`;
  ket=yl+" / "+xl+(P.length?": "+P.map(p=>(p[2]||"")+" ("+num(p[0])+", "+num(p[1],2)+")").join("; "):"")}
 const lg=g.f&&g.f.length>1?`<div class="row" style="gap:14px">${g.f.map(([n],i)=>`<span class="small" style="font-weight:800"><span style="display:inline-block;width:14px;height:4px;border-radius:2px;background:${W[i%4]};vertical-align:middle;margin-right:6px"></span>${esc(n)}</span>`).join("")}</div>`:g.y&&g.b?`<b class="small">${esc(g.y[0])}</b>`:"";
 return `${lg}<svg class="lx-svg" viewBox="0 0 ${w} ${H}" role="img" aria-label="${esc(ket)}">${isi}</svg>`}
const hasil=(l,v)=>`<div class="lx-o">${l.o.map(([n,s,f,d])=>`<div><span class="small muted">${esc(n)}</span><b>${typeof f(v)==="string"?esc(f(v)):num(f(v),d??1)}</b> <span class="small">${esc(s)}</span></div>`).join("")}</div>${grafik(l,v)}`;

/* ---- 1. model ---- */
function model(l){const s=st(l),n=l.m.filter((_,i)=>s.ok[i]).length;
 return `<div class="card pad stack"><h3 style="font-size:19px">🎛️ ${T("Ubah variabel, amati hasilnya","Change the variables, watch the result")}</h3>
  <div class="lx-v">${l.v.map(([k,n,u,a,b,c])=>`<label for="lx-${k}"><span>${esc(n)}: <b id="lxn-${k}">${num(s.v[k],3)}</b> ${esc(u)}</span><input type="range" id="lx-${k}" data-lxv="${k}" min="${a}" max="${b}" step="${c}" value="${s.v[k]}"></label>`).join("")}</div>
  <div id="lxhasil" aria-live="polite">${hasil(l,s.v)}</div>
  <div><button type="button" class="btn ghost sm" data-lx="cat">📋 ${T("Catat data ini","Record this data")}</button></div>
  ${s.cat.length?`<div class="tablewrap" style="overflow-x:auto"><table class="lx-t"><thead><tr><th>#</th>${l.v.map(a=>`<th>${esc(a[1])}</th>`).join("")}${l.o.map(a=>`<th>${esc(a[0])}</th>`).join("")}</tr></thead><tbody>${s.cat.map((r,i)=>`<tr><td>${i+1}</td>${l.v.map(a=>`<td>${num(r[a[0]],3)}</td>`).join("")}${l.o.map(a=>{const x=a[2](r);return `<td>${typeof x==="string"?esc(x):num(x,a[3]??1)}</td>`}).join("")}</tr>`).join("")}</tbody></table></div>`:""}</div>
 <div class="card pad stack"><div class="row" style="justify-content:space-between"><h3 style="font-size:19px">🎯 ${T("Misi","Missions")}</h3><span class="pill ${n===l.m.length?"good":""}">${n}/${l.m.length}</span></div>
  ${l.m.map(([t],i)=>`<div class="sort-row ${s.ok[i]?"ok":s.cek[i]?"no":""}"><div><b>${i+1}. ${esc(t)}</b>${s.ok[i]?`<div class="small" style="color:var(--good)">✓ ${T("Tercapai","Done")}</div>`:s.cek[i]?`<div class="small" style="color:var(--bad)">${T("Belum tercapai. Atur lagi penggesernya, lalu cek ulang.","Not yet. Adjust the sliders, then check again.")}</div>`:""}</div><button type="button" class="btn lab sm" data-lx="misi" data-i="${i}" ${s.ok[i]?"disabled":""}>${T("Cek misi","Check")}</button></div>`).join("")}</div>`}

/* ---- 2. urut ---- */
function urut(l){const s=st(l),[judul,L]=l.s[s.s],o=s.o[s.s],c=s.cek[s.s],ok=s.ok[s.s];
 return `<div class="card pad stack">${l.s.length>1?`<div class="seg">${l.s.map((x,i)=>`<button type="button" class="${s.s===i?"on":""}" data-lx="set" data-i="${i}">${s.ok[i]!==undefined?"✓ ":""}${esc(x[0])}</button>`).join("")}</div>`:`<h3 style="font-size:19px">${esc(judul)}</h3>`}
  <p class="small muted">${T("Susun dari yang pertama sampai yang terakhir dengan tombol panah.","Use the arrows to put the steps in order, first to last.")}</p>
  <ol class="seq">${o.map((k,i)=>`<li class="${c?(k===i?"ok":"no"):""}"><span class="n">${i+1}</span><span class="tx">${esc(L[k])}</span><span class="mv lx-mv"><button type="button" data-lx="naik" data-i="${i}" aria-label="${T("Naikkan","Move up")}: ${esc(L[k])}" ${i&&ok===undefined?"":"disabled"}>▲</button><button type="button" data-lx="turun" data-i="${i}" aria-label="${T("Turunkan","Move down")}: ${esc(L[k])}" ${i<o.length-1&&ok===undefined?"":"disabled"}>▼</button></span></li>`).join("")}</ol>
  <div class="row"><button type="button" class="btn lab" data-lx="cekurut" ${ok!==undefined?"disabled":""}>${T("Cek urutan","Check the order")}</button><button type="button" class="btn ghost" data-lx="ulang">↺ ${T("Ulangi","Restart")}</button></div>
  ${ok!==undefined?`<div class="fb good"><b>${T("Urutan tepat!","Correct order!")}</b> <span>${esc(l.s[s.s][2]||"")}</span></div>`:c?`<div class="fb bad"><b>${T("Belum tepat.","Not yet.")}</b> <span>${T("Yang hijau sudah di tempatnya. Pindahkan yang merah.","Green steps are in place. Move the red ones.")}</span></div>`:""}</div>`}

/* ---- 3. pilah ---- */
function pilah(l){const s=st(l),n=Object.keys(s.a).length,b=l.it.filter((x,i)=>s.a[i]===x[1]).length;
 return `<div class="card pad stack"><h3 style="font-size:19px">🗂️ ${esc(l.p||T("Kelompokkan setiap contoh","Sort every example"))}</h3>
  ${s.o.map(i=>{const [t,k,w]=l.it[i],a=s.a[i];return `<div class="sort-row ${s.cek?(a===k?"ok":"no"):""}"><div><b>${esc(t)}</b>${s.cek?`<div class="small" style="margin-top:4px">${a===k?"✓":"✗ "+T("Jawaban: ","Answer: ")+esc(l.kat[k])+"."} ${esc(w)}</div>`:""}</div><div class="seg">${l.kat.map((c,j)=>`<button type="button" class="${a===j?"on":""}" aria-pressed="${a===j}" data-lx="pilih" data-i="${i}" data-j="${j}" ${s.cek?"disabled":""}>${esc(c)}</button>`).join("")}</div></div>`}).join("")}
  <div class="row"><button type="button" class="btn lab" data-lx="cekpilah" ${n<l.it.length||s.cek?"disabled":""}>${T("Cek jawaban","Check answers")}</button><button type="button" class="btn ghost" data-lx="ulang">↺ ${T("Ulangi","Restart")}</button><span class="small muted">${s.cek?`${b}/${l.it.length} ${T("tepat","correct")}`:`${n}/${l.it.length} ${T("terisi","answered")}`}</span></div></div>`}

/* ---- 4. putus ---- */
const nilai=(l,p)=>{const j=(r,k)=>r.o[k][1].reduce((a,b)=>a+b,0);let a=0,mn=0,mx=0;l.r.forEach((r,i)=>{const z=r.o.map((_,k)=>j(r,k));a+=z[p[i]];mn+=Math.min(...z);mx+=Math.max(...z)});return Math.round((a-mn)/(mx-mn)*100)};
function putus(l){const s=st(l),r=l.r[s.r],I=l.ind.map(([n,a,i],k)=>[n,Math.max(0,Math.min(100,s.p.reduce((t,p,q)=>t+l.r[q].o[p][1][k],a))),i]);
 const meter=`<div class="lx-m">${I.map(([n,x,i],k)=>{const d=s.lihat?l.r[s.r].o[s.p[s.r]][1][k]:0;return `<div><span class="small"><b>${i} ${esc(n)}</b> ${x}${d?` <b style="color:var(--${d>0?"good":"bad"})">${d>0?"+":"−"}${Math.abs(d)}</b>`:""}</span><div class="lx-b" role="meter" aria-label="${esc(n)}" aria-valuemin="0" aria-valuemax="100" aria-valuenow="${x}"><i style="width:${x}%;background:var(--${x>=60?"e3":x>=35?"e1":"bad"})"></i></div></div>`}).join("")}</div>`;
 if(s.r>=l.r.length){const n=nilai(l,s.p);
  return `<div class="card pad stack"><h3 style="font-size:19px">🏁 ${T("Hasil keputusanmu","Your results")}</h3>${meter}<div class="result"><span class="sc">${n}</span><div style="flex:1;min-width:200px"><b>${n>=85?T("Keputusanmu sangat matang.","Excellent decisions."):n>=60?T("Sudah baik, masih ada pilihan yang bisa diperbaiki.","Good. Some choices could still be better."):T("Coba lagi dan pertimbangkan akibat setiap pilihan.","Try again and weigh each consequence.")}</b></div><button type="button" class="btn ghost sm" data-lx="ulang">↺ ${T("Ulangi","Restart")}</button></div>
   ${l.teks?`<div class="tpcard" style="border-color:var(--lab)"><div class="code" style="color:var(--lab)">${T("Teks yang kamu susun","The text you built")}</div>${l.r.map((r,i)=>esc(r.o[s.p[i]][0])).join(" ")}</div>`:""}
   <ol class="lx-r">${l.r.map((r,i)=>{const z=r.o.map(o=>o[1].reduce((a,b)=>a+b,0)),b=z.indexOf(Math.max(...z)),p=s.p[i];return `<li><b>${esc(r.t)}</b><div class="small">${z[p]===z[b]?"✓":"↻"} ${esc(r.o[p][0])}</div>${z[p]===z[b]?"":`<div class="small" style="color:var(--good)">${T("Lebih kuat: ","Stronger: ")}${esc(r.o[b][0])}</div>`}</li>`}).join("")}</ol></div>`}
 return `<div class="card pad stack">${meter}<div class="row" style="justify-content:space-between"><span class="pill lab">${T("Langkah","Step")} ${s.r+1}/${l.r.length}</span></div><h3 style="font-size:18px;line-height:1.45">${esc(r.t)}</h3>
  <div class="opts">${s.o[s.r].map((k,i)=>`<button type="button" class="opt ${s.lihat&&s.p[s.r]===k?"on":""}" data-lx="ambil" data-j="${k}" ${s.lihat?"disabled":""}><span class="k">${"ABCD"[i]}</span>${esc(r.o[k][0])}</button>`).join("")}</div>
  ${s.lihat?`<div class="fb ${r.o[s.p[s.r]][1].reduce((a,b)=>a+b,0)>0?"good":"bad"}" role="status"><b>${T("Akibatnya:","Result:")}</b> <span>${esc(r.o[s.p[s.r]][2])}</span></div><div><button type="button" class="btn lab" data-lx="maju">${s.r<l.r.length-1?T("Lanjut","Next"):T("Lihat hasil","See results")} →</button></div>`:""}</div>`}

/* ---- tampilan ---- */
const TAB=[["tujuan","🎯 "+T("Tujuan","Goals")],["teori","📘 "+T("Teori","Theory")],["sim","🧪 "+T("Simulasi","Simulation")],["lkpd","📝 "+T("LKPD","Worksheet")],["latihan","✅ "+T("Latihan","Practice")]];
labView=function(){
 const l=cari(R.lab), nama=T("Lab Maya","Virtual Lab");
 if(!l) return `<div class="labhero"><div style="font-size:64px;line-height:1">🧪</div><div style="flex:1;min-width:240px"><span class="pill lab">${T("BARU","NEW")}</span><h2>${nama}</h2><p style="font-weight:600;margin-top:4px">${T("Laboratorium virtual untuk mencoba langsung konsep dari unit belajarmu. Setiap lab berisi","A virtual laboratory to try out the ideas in your units. Every lab has")} <b>${TAB.map(t=>t[1].replace(/^\S+ /,"")).join(", ")}</b>.</p></div></div>
  <div class="labgrid">${LABS.map(l=>`<button type="button" class="labcard" data-act="lab" data-l="${l.id}" data-lt="tujuan"><span class="li">${l.icon}</span><span style="min-width:0"><h3>${esc(l.name)}</h3><p class="small muted" style="margin:4px 0 8px">${esc(l.desc)}</p><span class="row" style="gap:6px">${l.u.map(n=>`<span class="pill lab">Unit ${n}</span>`).join("")}${S.lab[l.id]!=null?`<span class="pill good">${T("Skor","Score")} ${S.lab[l.id]}</span>`:""}</span></span></button>`).join("")}</div>`;
 const t=TAB.some(x=>x[0]===R.ltab)?R.ltab:"tujuan";let isi="";
 const U=UNITS.filter(u=>l.u.includes(u.n));
 if(t==="tujuan") isi=`<div class="card pad stack"><p style="font-size:16px"><b>${esc(l.aim)}</b></p>${[...new Set(U.map(u=>u.tp[0]))].filter(c=>TP[c]).map(c=>`<div class="tpcard" style="border-color:var(--lab)"><div class="code" style="color:var(--lab)">${c}</div>${esc(TP[c].t)}</div>`).join("")}<div class="row"><span class="small muted">${T("Unit terkait:","Related units:")}</span>${U.map(u=>`<button type="button" class="pill" style="cursor:pointer" data-act="unit" data-n="${u.n}">U${u.n} ${esc(u.title)}</button>`).join("")}</div><div><button type="button" class="btn lab" data-act="ltab" data-t="teori">${T("Lanjut ke Teori","Go to Theory")} →</button></div></div>`;
 else if(t==="teori") isi=`<div class="card pad stack" style="font-size:15.5px"><ul class="lx-u">${l.t.map(x=>`<li>${esc(x).replace(/\*(.+?)\*/g,"<b>$1</b>")}</li>`).join("")}</ul>${l.ex?`<div class="ex">${esc(l.ex)}</div>`:""}<div><button type="button" class="btn lab" data-act="ltab" data-t="sim">${T("Mulai Simulasi","Start the Simulation")} →</button></div></div>`;
 else if(t==="sim") isi=({model,urut,pilah,putus})[l.k](l);
 else if(t==="lkpd"){const sv=(S.lk||{})[l.id];isi=`<div class="card pad stack"><h3 style="font-size:19px">📝 ${T("LKPD","Worksheet")}: ${esc(l.name)}</h3>${l.lkpd.map((p,i)=>`<label class="f" for="lk-${l.id}-${i}"><span style="color:var(--ink);font-size:14.5px">${i+1}. ${esc(p)}</span><textarea id="lk-${l.id}-${i}" data-in="draft" data-k="lk_${l.id}_${i}" style="min-height:90px">${esc(S.drafts["lk_"+l.id+"_"+i]||"")}</textarea></label>`).join("")}<div class="row"><button type="button" class="btn lab" data-act="lkSave" data-l="${l.id}">${T("Simpan LKPD","Save worksheet")}</button>${sv?`<span class="pill good">${T("Tersimpan","Saved")} ${esc(sv)}</span>`:""}</div>${sv?sendBox({type:"tugas",aktivitas:"LKPD Lab Maya – "+l.name,unit:"Lab Maya",skor:"-",ket:l.lkpd.map((p,i)=>`${i+1}) ${S.drafts["lk_"+l.id+"_"+i]||"-"}`).join(" | ")}):""}</div>`}
 else isi=quizBlock("lab-"+l.id,l.latihan,T("Latihan Lab Maya – ","Virtual Lab Practice – ")+l.name);
 return `<button type="button" class="back" data-act="go" data-v="lab">← ${T("Semua Lab Maya","All labs")}</button><div class="uhead lab"><span class="big">${l.icon}</span><div style="flex:1;min-width:0"><span class="pill lab">${nama}</span> ${l.u.map(n=>`<span class="pill">Unit ${n}</span>`).join(" ")}<h2 style="color:var(--lab)">${esc(l.name)}</h2><p class="muted" style="font-weight:700">${esc(l.desc)}</p></div>${S.lab[l.id]!=null?`<span class="pill good">${T("Skor terbaik","Best score")}: ${S.lab[l.id]}</span>`:""}</div><div class="tabs">${TAB.map(([k,n])=>`<button type="button" class="${t===k?"on":""}" data-act="ltab" data-t="${k}">${n}</button>`).join("")}</div>${isi}`};

/* ---- kejadian ---- */
const segar=q=>{render();const e=q&&document.querySelector(q);if(e)e.focus({preventScroll:true})};
document.addEventListener("input",e=>{const k=e.target.dataset&&e.target.dataset.lxv,l=cari(R.lab);if(!k||!l) return;const s=st(l);s.v[k]=+e.target.value;$("#lxn-"+k).textContent=num(s.v[k],3);$("#lxhasil").innerHTML=hasil(l,s.v)});
document.addEventListener("click",e=>{const b=e.target.closest&&e.target.closest("[data-lx]"),l=cari(R.lab);if(!b||!l||b.disabled) return;const s=st(l),i=+b.dataset.i,j=+b.dataset.j,a=b.dataset.lx;
 if(a==="cat"){s.cat.push({...s.v});if(s.cat.length>8)s.cat.shift();segar('[data-lx="cat"]')}
 else if(a==="misi"){s.cek[i]=1;if(l.m[i][1](s.v)){s.ok[i]=1;const n=l.m.filter((_,k)=>s.ok[k]).length;skor(l,Math.round(n/l.m.length*100),n+"/"+l.m.length+T(" misi"," missions"))}segar()}
 else if(a==="set"){s.s=i;segar(`[data-lx="set"][data-i="${i}"]`)}
 else if(a==="naik"||a==="turun"){const o=s.o[s.s],k=i+(a==="naik"?-1:1);[o[i],o[k]]=[o[k],o[i]];s.cek[s.s]=0;segar(`[data-lx="${a}"][data-i="${k}"]`)}
 else if(a==="cekurut"){const n=s.s;s.n[n]=(s.n[n]||0)+1;s.cek[n]=1;if(s.o[n].every((v,k)=>v===k)){s.ok[n]=Math.max(40,115-15*s.n[n]);const z=Object.values(s.ok);skor(l,Math.round(z.reduce((a,b)=>a+b,0)/l.s.length),z.length+"/"+l.s.length+T(" urutan"," sequences"))}segar()}
 else if(a==="pilih"){s.a[i]=j;segar(`[data-lx="pilih"][data-i="${i}"][data-j="${j}"]`)}
 else if(a==="cekpilah"){s.cek=true;const n=l.it.filter((x,k)=>s.a[k]===x[1]).length;skor(l,Math.round(n/l.it.length*100),n+"/"+l.it.length);segar()}
 else if(a==="ambil"){s.p[s.r]=j;s.lihat=true;segar('[data-lx="maju"]')}
 else if(a==="maju"){s.r++;s.lihat=false;if(s.r>=l.r.length) skor(l,nilai(l,s.p),T("keputusan selesai","decisions done"));segar()}
 else if(a==="ulang"){delete X[l.id];segar()}});
const c=document.createElement("style");c.textContent=`.lx-v{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px}.lx-v label{display:grid;gap:4px;font-weight:700;font-size:14.5px}.lx-v input{width:100%;min-height:32px;accent-color:var(--lab)}
#lxhasil{display:grid;gap:10px}.lx-o{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:8px}.lx-o>div{background:var(--soft);border-radius:12px;padding:8px 12px;overflow-wrap:anywhere}.lx-o>div>span:first-child{display:block}.lx-o b{font:800 20px var(--display)}
.lx-svg{width:100%;height:auto;max-height:380px;background:var(--card);border:1px solid var(--line);border-radius:12px}.lx-svg text{font:600 12px var(--body);fill:var(--muted)}
.lx-t{border-collapse:collapse;font-size:13.5px;width:100%}.lx-t th,.lx-t td{border:1px solid var(--line);padding:6px 8px;text-align:left}.lx-t th{background:var(--soft)}
.lx-mv button{width:40px;height:32px}.lx-mv button:disabled{opacity:.35}.lx-m{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px}.lx-b{height:10px;border-radius:99px;background:var(--line);overflow:hidden;margin-top:4px}.lx-b i{display:block;height:100%;transition:width .4s}
.lx-r{padding-left:20px;display:grid;gap:10px}.lx-u{padding-left:20px;display:grid;gap:8px;line-height:1.6}`;document.head.appendChild(c);
if(R.v==="lab") render();
})();
