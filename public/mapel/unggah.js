/* Unggah file proyek (video, dokumen, foto) langsung dari halaman LMS ke Google Drive guru.
   Penerimanya scripts/unggah/Code.gs. Selama UP_URL kosong, halaman memakai kotak unggah lama. Dibuat oleh Ibu Dewi Sartika H. Bau */
window.UP_URL=window.UP_URL||"https://script.google.com/macros/s/AKfycbwKsqJuvNnDU-BycwFpvLiBzS9utPNhDKnlp9DhWIRPr87g_KVq9OPbCS5KbQqbPzQGeg/exec";
(function(){
 const EN=/^bing/.test(window.LMS_MAPEL||""), t=(id,en)=>EN?en:id, MB=1048576, MAKS=5;
 const EXT={video:["mp4","m4v","mov","webm","3gp","mkv"],lain:["pdf","doc","docx","ppt","pptx","xls","xlsx","jpg","jpeg","png","webp","heic"]};
 const U={n:null,nama:"",pct:0,err:{}};
 const PESAN={profil:t("Nama, kelas, atau nomor absen belum benar. Periksa di Pengaturan.","Your name, class, or number is not right. Check it in Settings."),
  jenis:t("Jenis file ini tidak bisa dikirim. Pakai video, PDF, Word, PowerPoint, Excel, atau foto.","This file type is not accepted. Use a video, PDF, Word, PowerPoint, Excel, or photo."),
  kosong:t("File ini kosong. Pilih file lain.","This file is empty. Choose another file."),
  besar:t("File terlalu besar. Video paling besar 50 MB, dokumen dan foto 20 MB. Rekam ulang dengan kualitas 480p, atau kirim lewat link.","The file is too large. Videos can be up to 50 MB, documents and photos up to 20 MB. Record again at 480p, or send a link."),
  kuota:t("Kamu sudah terlalu banyak mengirim file. Coba lagi beberapa jam lagi, atau kirim lewat link.","You have sent too many files. Try again in a few hours, or send a link."),
  penuh:t("Kuota unggah sekolah hari ini sudah penuh. Kirim lewat link, atau coba lagi besok.","The school's upload quota for today is full. Send a link, or try again tomorrow."),
  putus:t("Pengiriman terputus. Periksa internet, lalu pilih file itu lagi.","The upload stopped. Check your internet, then choose the file again.")};
 const tidur=ms=>new Promise(r=>setTimeout(r,ms));
 const files=n=>((S.proj||{})[n]||{}).files||[];

 async function post(p){const c=new AbortController(), to=setTimeout(()=>c.abort(),180000);
  try{const r=await fetch(UP_URL,{method:"POST",body:JSON.stringify(p),signal:c.signal}); return JSON.parse(await r.text())}finally{clearTimeout(to)}}
 /* ulangi bila sinyal putus atau Google sedang sibuk; berhenti bila memang ditolak */
 async function minta(p){for(let i=0;;i++){let j=null; try{j=await post(p)}catch(e){}
   if(j&&j.ok) return j; if(j&&j.error!=="server") throw new Error(j.error); if(i>=5) throw new Error("putus"); await tidur(1500*2**i*(0.7+Math.random()*0.6))}}
 const b64=blob=>new Promise((ok,no)=>{const r=new FileReader(); r.onload=()=>ok(String(r.result).split(",")[1]||""); r.onerror=()=>no(new Error("putus")); r.readAsDataURL(blob)});

 function maju(){const b=document.getElementById("upBar"), s=document.getElementById("upPct"); if(b) b.value=U.pct; if(s) s.textContent=U.pct+"%"}
 async function unggah(n,f){
  const u=UNITS.find(x=>x.n===n), P=PROJECTS[n], st=S.student, ext=(f.name.match(/\.([a-z0-9]{2,5})$/i)||["",""])[1].toLowerCase(), vid=EXT.video.includes(ext);
  U.err={};
  try{
   if(!vid&&!EXT.lain.includes(ext)) throw new Error("jenis"); if(!f.size) throw new Error("kosong"); if(f.size>(vid?50:20)*MB) throw new Error("besar");
   Object.assign(U,{n,nama:f.name,pct:0}); render();
   const ag=S.drafts["pa"+n]||"", ct=S.drafts["pc"+n]||"";
   const a=await minta({aksi:"mulai",nama:st.nama,kelas:st.kelas,absen:st.absen,mapel:window.LMS_MAPEL,unit:n,aktivitas:P.title,anggota:ag,catatan:ct,file:f.name,ukuran:f.size});
   let awal=0, macet=0, r;
   for(;;){r=await minta({aksi:"potong",id:a.id,awal,data:await b64(f.slice(awal,awal+a.potong))});
    if(r.selesai) break; if(!(r.lanjut>awal)&&++macet>3) throw new Error("putus"); awal=r.lanjut; U.pct=Math.min(99,Math.round(awal/f.size*100)); maju()}
   S.proj=S.proj||{}; const p=S.proj[n]=S.proj[n]||{}; p.upAt=nowStr(); (p.files=p.files||[]).push({nm:f.name,u:r.link,at:p.upAt,ag,ct});
   logScore(t(`Proyek Unit ${n} (file)`,`Unit ${n} Project (file)`),"Unit "+n,"-"); save(); toast(t("✅ File proyek terkirim ke guru.","✅ Your project file was sent to the teacher."));
  }catch(e){U.err={n,m:PESAN[e.message]||PESAN.putus}}
  U.n=null; render()}

 /* kotak "A · Unggah file" pada halaman Tugas Proyek */
 window.upKotak=function(n){if(!UP_URL) return sheetURL()?"":`<span class="small muted">${t("Unggah file belum diaktifkan guru. Untuk sementara, kirim karyamu lewat link di kotak B.","File upload is not active yet. For now, send your work as a link in box B.")}</span>`;
  const u=UNITS.find(x=>x.n===n), P=PROJECTS[n], L=files(n), sibuk=U.n!=null;
  return `<p class="small muted">${t("Video paling besar 50 MB. Dokumen (PDF, Word, PowerPoint, Excel) dan foto paling besar 20 MB. File masuk ke Google Drive guru.","Videos up to 50 MB. Documents (PDF, Word, PowerPoint, Excel) and photos up to 20 MB. The file goes to your teacher's Google Drive.")}</p>
   ${isTeacher()?`<span class="small muted">${t("Mode guru: tombol unggah hanya untuk siswa.","Teacher mode: only students can upload.")}</span>`:!S.student.nama?`<span class="small muted">${t("Isi profil dulu.","Fill in your profile first.")}</span>`
   :U.n===n?`<div role="status"><b style="overflow-wrap:anywhere">${esc(U.nama)}</b><div class="row" style="flex-wrap:nowrap"><progress id="upBar" max="100" value="${U.pct}" style="flex:1;width:100%;height:14px" aria-label="${t("Kemajuan unggah","Upload progress")}"></progress><b id="upPct">${U.pct}%</b></div><span class="small muted">${t("Jangan tutup halaman ini sampai selesai.","Do not close this page until it is finished.")}</span></div>`
   :L.length>=MAKS?`<span class="small muted">${t(`Sudah ${MAKS} file. Batasnya ${MAKS} file per proyek.`,`You have sent ${MAKS} files, which is the limit for one project.`)}</span>`
   :`<div><button class="btn green" data-act="upPilih" data-n="${n}" ${sibuk?"disabled":""}>📤 ${L.length?t("Tambah file","Add a file"):t("Pilih file","Choose a file")}</button><input type="file" id="upFile-${n}" data-up="${n}" hidden accept="video/*,image/*,${EXT.video.concat(EXT.lain).map(x=>"."+x).join(",")}"></div>${sibuk?`<span class="small muted">${t("Tunggu unggahan yang sedang berjalan.","Wait for the current upload.")}</span>`:""}`}
   ${U.err.n===n?`<div class="sendbox off" role="alert">⚠️ ${esc(U.err.m)}</div>`:""}
   ${L.map(f=>`<div class="stack" style="gap:4px"><span class="small" style="overflow-wrap:anywhere">📎 <b>${esc(f.nm)}</b> · ${esc(f.at)}</span>${isTeacher()?"":sendBox({type:"proyek",aktivitas:`Proyek: ${P.title}`,unit:`Unit ${n} – ${u.title}`,skor:"-",ket:f.u,anggota:f.ag,catatan:f.ct,link_jenis:"File"})}</div>`).join("")}`};

 /* link karya siswa pada tabel Hasil Kerja Siswa (guru) */
 window.upTaut=a=>(a||[]).map((l,i)=>` <a href="${esc(l)}" target="_blank" rel="noopener noreferrer" class="small">${t("Buka","Open")}${a.length>1?" "+(i+1):""}</a>`).join("");

 document.addEventListener("click",e=>{const b=e.target.closest&&e.target.closest("[data-act=upPilih]"); if(b) document.getElementById("upFile-"+b.dataset.n).click()});
 document.addEventListener("change",e=>{const i=e.target; if(i.dataset&&i.dataset.up&&i.files[0]&&U.n==null) unggah(+i.dataset.up,i.files[0])});
 addEventListener("beforeunload",e=>{if(U.n!=null) e.preventDefault()});
})();
