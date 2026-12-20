/* Masuk Siswa — satu kali di portal, berlaku di semua LMS mapel (localStorage "sman4_siswa").
   Daftar nama diambil dari database LMS (fungsi lms_roster). Dibuat oleh Ibu Dewi Sartika H. Bau. */
(function(){
  "use strict";
  var API = "https://br-spring-darkness-b3i5y0qv-englishlms.compute.c-4.ap-southeast-1.aws.neon.tech/rpc/";
  var KEY = "sman4_siswa";
  var $ = function(id){ return document.getElementById(id); };
  var btn = $("btn-siswa"), lbl = $("btn-siswa-label"), modal = $("modal-siswa");
  if(!btn || !modal) return;
  var selK = $("siswa-kelas"), selN = $("siswa-nama"), err = $("siswa-err"), form = $("siswa-form");
  var KELAS = [];
  [["X",10],["XI",10],["XII",11]].forEach(function(j){ for(var i=1;i<=j[1];i++) KELAS.push(j[0]+"-"+i); });

  function baca(){ try{ var v = JSON.parse(localStorage.getItem(KEY) || "null"); return v && v.nama && v.kelas ? v : null; }catch(e){ return null; } }
  function opt(v, t){ var o = document.createElement("option"); o.value = v; o.textContent = t; return o; }
  function salah(m){ err.textContent = m; err.hidden = !m; }

  selK.appendChild(opt("", "Pilih kelas"));
  KELAS.forEach(function(k){ selK.appendChild(opt(k, "Kelas " + k)); });

  function segarkan(){
    var s = baca();
    btn.classList.toggle("is-in", !!s);
    lbl.textContent = s ? s.nama.split(" ")[0] + " · " + s.kelas : "Masuk Siswa";
    form.hidden = !!s;
    $("siswa-done").hidden = !s;
    $("siswa-sub").hidden = !!s;
    $("siswa-title").textContent = s ? "Halo, " + s.nama.split(" ")[0] + "!" : "Masuk Siswa";
    if(s) $("siswa-who").textContent = "Kamu masuk sebagai " + s.nama + " (Kelas " + s.kelas + (s.absen ? ", absen " + s.absen : "") + "). Pilih LMS mapel di halaman utama, kamu langsung masuk tanpa mengisi lagi.";
    /* tampilkan kartu LMS jenjang siswa */
    if(s){ var j = s.kelas.split("-")[0], b = document.querySelector('#class-seg button[data-k="' + j + '"]'); if(b && b.getAttribute("aria-checked") !== "true") b.click(); }
  }

  var muat = 0;
  selK.addEventListener("change", function(){
    var k = selK.value, my = ++muat;
    salah("");
    selN.innerHTML = ""; selN.disabled = true;
    selN.appendChild(opt("", k ? "Memuat daftar nama…" : "Pilih kelas dulu"));
    if(!k) return;
    fetch(API + "lms_roster", { method:"POST", headers:{ "Content-Type":"text/plain;charset=UTF-8" }, body: JSON.stringify({ kelas:k, s:"911" }), cache:"no-store" })
      .then(function(r){ return r.json(); })
      .then(function(d){
        if(my !== muat) return;
        var list = d && d.ok && Array.isArray(d.siswa) ? d.siswa : [];
        selN.innerHTML = "";
        if(!list.length){ selN.appendChild(opt("", "Daftar nama belum ada")); salah("Daftar nama kelas " + k + " belum tersedia. Hubungi wali kelas."); return; }
        selN.appendChild(opt("", "Pilih namamu"));
        list.forEach(function(x){ var o = opt(x.nama, (x.absen ? x.absen + ". " : "") + x.nama); o.dataset.absen = x.absen || ""; selN.appendChild(o); });
        selN.disabled = false;
      })
      .catch(function(){ if(my === muat){ selN.innerHTML = ""; selN.appendChild(opt("", "Gagal memuat")); salah("Daftar nama gagal dimuat. Periksa internet lalu pilih kelas lagi."); } });
  });

  form.addEventListener("submit", function(ev){
    ev.preventDefault();
    var o = selN.options[selN.selectedIndex];
    if(!selK.value || !o || !o.value){ salah("Pilih kelas dan namamu dulu."); return; }
    try{ localStorage.setItem(KEY, JSON.stringify({ nama:o.value, kelas:selK.value, absen:o.dataset.absen || "" })); }
    catch(e){ salah("Browser menolak menyimpan data. Matikan mode penyamaran lalu coba lagi."); return; }
    salah(""); segarkan();
  });

  $("siswa-keluar").addEventListener("click", function(){
    try{ localStorage.removeItem(KEY); }catch(e){}
    selK.value = ""; selN.innerHTML = ""; selN.appendChild(opt("", "Pilih kelas dulu")); selN.disabled = true;
    segarkan();
  });

  btn.addEventListener("click", function(){
    if(window.lmsOpenModal) window.lmsOpenModal("modal-siswa"); else modal.hidden = false;
  });
  window.addEventListener("storage", function(e){ if(e.key === KEY) segarkan(); });
  segarkan();
})();
