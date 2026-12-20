/* Portal LMS — kartu mapel, kelas X/XI/XII, tema terang/gelap/sistem,
   login admin (API + cookie JWT), CRUD tautan, pantau progres.
   Semua data (tautan LMS, akun admin) tersimpan di database melalui API. */
(function(){
  "use strict";
  var I = window.LMS_I || function(){ return ""; };
  var $ = function(id){ return document.getElementById(id); };
  var grid = $("grid"), empty = $("empty"), emptyText = $("empty-text"), q = $("q");
  var seg = $("seg"), segThumb = $("seg-thumb");
  var metaTheme = $("meta-theme");
  var THEME_KEY = "lms_theme";
  var ADMIN_HINT = "lms_admin_logged_in";
  var CACHE_ENTRIES = "lms_cache_entries_v1";
  var CACHE_SLIDERS = "lms_cache_sliders_v1";
  function readCache(key){
    try{ return JSON.parse(localStorage.getItem(key) || "null"); }catch(e){ return null; }
  }
  function writeCache(key, val){
    try{ localStorage.setItem(key, JSON.stringify(val)); }catch(e){}
  }
  /* Sekolah memilih animasi lembut tetap berjalan walau perangkat memakai mode
     "kurangi animasi" (umum aktif di mode hemat baterai Android / Windows). */
  var reduce = false;
  var mqDark = window.matchMedia ? window.matchMedia("(prefers-color-scheme: dark)") : null;
  var DRIVE = "";
  var CLASSES = ["X", "XI", "XII"];

  if($("s-ic")) $("s-ic").innerHTML = I("search");
  if($("e-ic")) $("e-ic").innerHTML = I("search");
  if($("btn-login-ic")) $("btn-login-ic").innerHTML = I("log-in");
  if($("k-add-ic")) $("k-add-ic").innerHTML = I("plus");
  if($("k-back-ic")) $("k-back-ic").innerHTML = I("chevron-left");
  if($("brand-home-ic")) $("brand-home-ic").innerHTML = I("home");
  if($("drive-ic")) $("drive-ic").innerHTML = I("external-link");
  if($("ab-kelola-ic")) $("ab-kelola-ic").innerHTML = I("settings");
  if($("ab-sheet-ic")) $("ab-sheet-ic").innerHTML = I("table");
  if($("ab-logout-ic")) $("ab-logout-ic").innerHTML = I("log-out");
  if($("pantau-csv-ic")) $("pantau-csv-ic").innerHTML = I("save");
  if($("pantau-drive-ic")) $("pantau-drive-ic").innerHTML = I("external-link");
  if($("q-clear-ic")) $("q-clear-ic").innerHTML = I("x");
  if($("to-top-ic")) $("to-top-ic").innerHTML = I("chevron-up");
  if($("sk-add-ic")) $("sk-add-ic").innerHTML = I("plus");
  if($("sk-add-head-ic")) $("sk-add-head-ic").innerHTML = I("plus");
  if($("slider-prev-ic")) $("slider-prev-ic").innerHTML = I("chevron-left");
  if($("slider-next-ic")) $("slider-next-ic").innerHTML = I("chevron-right");
  if($("login-mail-ic")) $("login-mail-ic").innerHTML = I("mail");
  if($("nb-ic")) $("nb-ic").innerHTML = I("alert-triangle");
  document.querySelectorAll(".sheet-wrap .x").forEach(function(b){
    if(!b.innerHTML) b.innerHTML = I("x");
  });
  var abSheet = $("ab-sheet");
  if(abSheet && !abSheet.getAttribute("href")) abSheet.href = DRIVE;

  /* ---------- sumber data LMS (database via API; tanpa API: bawaan registry, baca-saja) ---------- */
  var state = {
    entries: { X: [], XI: [], XII: [] }
  };
  var reg = window.LMS_REGISTRY || [];
  function registryEntries(){
    return reg.map(function(e){
      return {
        id: e.id, name: e.name, short: e.short, teacher: e.teacher || "", icon: e.icon,
        color: e.color, lsKey: e.lsKey, file: e.file, pub: true, seed: true,
        scriptId: e.scriptId || ""
      };
    });
  }
  state.entries.X = registryEntries();
  function fromServer(e){
    if(!e || CLASSES.indexOf(e.klass) < 0) return null;
    var r = null;
    for(var i = 0; i < reg.length; i++){ if(reg[i].id === e.id){ r = reg[i]; break; } }
    var slug = String(e.id).toLowerCase().replace(/[^a-z0-9_-]+/g, "-").replace(/^-|-$/g, "") || "mapel";
    return {
      id: e.id,
      name: e.name || "Tanpa nama",
      short: e.short || e.name || "",
      teacher: e.teacher || "",
      icon: e.icon || "book",
      color: e.color || "#0d9488",
      lsKey: (r && r.lsKey) || ("lms_" + slug + "_" + String(e.klass).toLowerCase() + "_v1"),
      file: e.file || "#",
      pub: e.pub !== false,
      seed: !!r,
      scriptId: e.scriptId || (r && r.scriptId) || "",
      server: true
    };
  }
  function applyServerEntries(list, fromCache){
    if(!Array.isArray(list)) return false;
    var grouped = { X: [], XI: [], XII: [] };
    list.forEach(function(e){
      var rec = fromServer(e);
      if(rec) grouped[e.klass].push(rec);
    });
    state.entries = grouped;
    if(!fromCache){
      var nb = $("noback");
      if(nb) nb.hidden = true;
      apiAvailable = true;
    }
    render(true);
    syncKelolaUI();
    return true;
  }
  function loadServerEntries(){
    if(!apiAvailable || !window.LMS_API) return Promise.resolve(false);
    var req = (window._apiUser && LMS_API.getAllEntries) ? LMS_API.getAllEntries() : LMS_API.getEntries();
    return req.then(function(r){
      if(!r || !r.ok || !r.data || !Array.isArray(r.data.entries)) return false;
      writeCache(CACHE_ENTRIES, r.data.entries);
      return applyServerEntries(r.data.entries);
    });
  }

  /* ---------- pesan error API yang mudah dipahami ---------- */
  var API_ERR = {
    unauthorized: "Sesi berakhir. Masuk lagi.",
    csrf_required: "Sesi keamanan kedaluwarsa. Muat ulang halaman, lalu coba lagi.",
    admin_required: "Akun ini tidak punya hak admin.",
    invalid_input: "Isian belum valid. Periksa kembali nama dan tautan.",
    duplicate_id: "Entri dengan ID yang sama sudah ada.",
    not_found: "Data tidak ditemukan (mungkin sudah dihapus). Muat ulang halaman.",
    file_too_large: "Ukuran foto masih terlalu besar. Coba foto lain atau perkecil dulu.",
    unsupported_image_type: "Jenis berkas harus JPG, PNG, atau WebP.",
    image_required: "Pilih berkas foto terlebih dahulu.",
    server_error: "Terjadi kesalahan di server. Coba lagi sebentar lagi."
  };
  function apiErrMsg(r, fallback){
    if(!r || r.status === 0) return "Tidak bisa terhubung ke server. Periksa internet, lalu coba lagi.";
    if(r.status === 401) return API_ERR.unauthorized;
    if(r.status === 413) return API_ERR.file_too_large;
    var code = r.data && r.data.error;
    return (code && API_ERR[code]) || fallback;
  }

  /* ---------- umpan balik sementara ---------- */
  function toast(msg, kind){
    var wrap = $("toasts");
    if(!wrap) return;
    if(wrap.children.length >= 3) wrap.removeChild(wrap.firstChild);
    var t = document.createElement("div");
    t.className = "toast" + (kind === "err" ? " is-err" : "");
    var dot = document.createElement("span");
    dot.className = "t-dot";
    dot.setAttribute("aria-hidden", "true");
    var txt = document.createElement("span");
    txt.textContent = msg;
    t.appendChild(dot);
    t.appendChild(txt);
    wrap.appendChild(t);
    requestAnimationFrame(function(){ t.classList.add("is-in"); });
    setTimeout(function(){
      t.classList.remove("is-in");
      setTimeout(function(){ if(t.parentNode) t.parentNode.removeChild(t); }, 220);
    }, 3200);
  }

  /* ---------- kelas aktif ----------
     Selalu mulai dari Kelas X setiap halaman dimuat/di-refresh. Pilihan
     kelas tetap bisa diganti manual, tetapi tidak disimpan lintas refresh. */
  var klass = "X";

  function phaseOf(k){ return k === "X" ? "Fase E" : "Fase F"; }
  function syncPhaseUI(){
    var el = $("hero-eyebrow");
    if(el) el.textContent = phaseOf(klass);
  }

  function setClass(k){
    if(CLASSES.indexOf(k) < 0) return;
    klass = k;
    syncClassUI();
    syncPhaseUI();
    render(true);
  }

  /* ---------- auth (API + cookie JWT; tanpa akun tersimpan di perangkat) ---------- */
  var apiAvailable = false;
  function markApiOk(){
    apiAvailable = true;
    var nb = $("noback");
    if(nb) nb.hidden = true;
  }
  function markApiDown(){
    if(apiAvailable) return;
    var nb = $("noback");
    if(nb) nb.hidden = false;
  }
  function handleBootMe(r){
    if(r && r.ok){
      markApiOk();
      if(r.data && r.data.user){
        window._apiUser = r.data.user;
        try{ localStorage.setItem(ADMIN_HINT, "1"); }catch(e){}
      }else{
        window._apiUser = null;
        try{ localStorage.removeItem(ADMIN_HINT); }catch(e){}
      }
    }
    syncAuthUI();
  }
  /* Data publik/admin diambil paralel dan ditampilkan begitu tiap respons
     tiba — tidak menunggu /auth/me atau respons lain yang lebih lambat. */
  function handleBootEntries(r, triedAdmin){
    if(r && r.ok && r.data && Array.isArray(r.data.entries)){
      markApiOk();
      applyServerEntries(r.data.entries);
      writeCache(CACHE_ENTRIES, r.data.entries);
      return;
    }
    if(!triedAdmin && r && (r.status === 401 || r.status === 403) && LMS_API.getEntries){
      return LMS_API.getEntries().then(function(r2){ handleBootEntries(r2, true); });
    }
    markApiDown();
  }
  function handleBootSliders(r, triedAdmin){
    if(r && r.ok && r.data && Array.isArray(r.data.sliders)){
      markApiOk();
      state2.sliders = r.data.sliders;
      syncSliderUI();
      syncSkUI();
      writeCache(CACHE_SLIDERS, r.data.sliders);
      return;
    }
    if(!triedAdmin && r && (r.status === 401 || r.status === 403) && LMS_API.getSliders){
      return LMS_API.getSliders().then(function(r2){ handleBootSliders(r2, true); });
    }
    markApiDown();
  }
  function handleBootAll(r){
    if(!(r && r.ok && r.data && (Array.isArray(r.data.entries) || Array.isArray(r.data.sliders)))) return false;
    markApiOk();
    if(r.data.user){
      window._apiUser = r.data.user;
      try{ localStorage.setItem(ADMIN_HINT, "1"); }catch(e){}
    }else{
      window._apiUser = null;
      try{ localStorage.removeItem(ADMIN_HINT); }catch(e){}
    }
    if(Array.isArray(r.data.entries)){
      applyServerEntries(r.data.entries);
      writeCache(CACHE_ENTRIES, r.data.entries);
    }
    if(Array.isArray(r.data.sliders)){
      state2.sliders = r.data.sliders;
      syncSliderUI();
      syncSkUI();
      writeCache(CACHE_SLIDERS, r.data.sliders);
    }
    syncAuthUI();
    return true;
  }
  /* Cadangan untuk API lama yang belum punya /api/boot. */
  function legacyBoot(){
    var adminHint = localStorage.getItem(ADMIN_HINT) === "1";
    LMS_API.me().then(handleBootMe, function(){ syncAuthUI(); });
    (adminHint ? LMS_API.getAllEntries() : LMS_API.getEntries())
      .then(function(r){ handleBootEntries(r, !adminHint); }, function(){ markApiDown(); });
    (adminHint ? LMS_API.getAllSliders() : LMS_API.getSliders())
      .then(function(r){ handleBootSliders(r, !adminHint); }, function(){ markApiDown(); });
  }
  if(window.LMS_API){
    if(LMS_API.boot){
      LMS_API.boot().then(function(r){
        if(handleBootAll(r)) return;
        if(r && r.status === 0){ markApiDown(); syncAuthUI(); return; }
        legacyBoot();
      }, function(){ markApiDown(); syncAuthUI(); });
    }else{
      legacyBoot();
    }
  }

  function isAdmin(){ return apiAvailable && !!window._apiUser; }
  function endSession(){
    window._apiUser = null;
    localStorage.removeItem(ADMIN_HINT);
    if(apiAvailable && window.LMS_API){
      LMS_API.logout().then(function(){ return loadServerEntries(); })
        .then(function(){ return loadSliders(); })
        .then(function(){ syncAuthUI(); });
    }
  }

  /* ---------- identitas admin (nav + bar) ---------- */
  var btnLogin = $("btn-login"), who = $("who"), avatar = $("avatar"), whoName = $("who-name");
  var adminBar = $("admin-bar");
  function syncAuthUI(){
    var on = isAdmin();
    var user = window._apiUser || null;
    if(btnLogin) btnLogin.hidden = on;
    if(who) who.hidden = !on;
    if(whoName) whoName.textContent = user ? user.username || user.user || "" : "";
    if(avatar) avatar.textContent = (user ? (user.username || user.user || "A")[0] : "A").toUpperCase();
    if(adminBar) adminBar.hidden = !on;
    var logoutBtn = $("ab-logout");
    if(logoutBtn) logoutBtn.hidden = !on;
    syncMe();
  }
  if(btnLogin) btnLogin.addEventListener("click", function(){ setRole("siswa"); openModal("modal-login"); });
  /* Tombol rumah di header: balik ke halaman pembuka */
  var brandHome = $("brand-home");
  if(brandHome) brandHome.addEventListener("click", function(){
    try { sessionStorage.removeItem("lms_intro_seen"); } catch(e){}
    try {
      var u = new URL(location.href);
      u.searchParams.set("pembuka", "1");
      u.hash = "";
      location.href = u.toString();
    } catch(e){
      location.href = "index.html?pembuka=1";
    }
  });
  var abLogout = $("ab-logout");
  if(abLogout) abLogout.addEventListener("click", function(){
    endSession();
    syncAuthUI();
    toast("Anda telah keluar dari mode admin.");
  });
  var abKelola = $("ab-kelola");
  if(abKelola) abKelola.addEventListener("click", function(){
    kelolaClass = klass;
    resetKForm();
    resetSkForm();
    syncKelolaUI();
    syncSkUI();
    setKelolaView("lms");
    openModal("modal-kelola");
  });

  /* ---------- tab tengah di header kelola: teks "Kelola LMS" / "Kelola Foto" ----------
     Dua tampilan di satu halaman (panel bergantian), judul aktif warna tinta + garis kecil. */
  var kelolaView = "lms";
  function setKelolaView(v){
    if(v !== "lms" && v !== "foto" && v !== "spreadsheet") v = "lms";
    kelolaView = v;
    var lmsV = $("k-view-lms"), fotoV = $("k-view-foto"), ssV = $("k-view-spreadsheet");
    if(lmsV) lmsV.hidden = v !== "lms";
    if(fotoV) fotoV.hidden = v !== "foto";
    if(ssV) ssV.hidden = v !== "spreadsheet";
    var tabs = document.querySelectorAll("#modal-kelola .page-switch-item");
    Array.prototype.forEach.call(tabs, function(t){
      var on = t.dataset && t.dataset.view === v;
      if(t.classList && t.classList.toggle) t.classList.toggle("is-on", on);
      if(t.setAttribute) t.setAttribute("aria-selected", on ? "true" : "false");
    });
    var sc = document.querySelector("#modal-kelola .page-scroll");
    if(sc) sc.scrollTop = 0;
  }
  var pageSwitch = document.querySelector("#modal-kelola .page-switch");
  if(pageSwitch){
    pageSwitch.addEventListener("click", function(ev){
      var b = ev.target.closest && ev.target.closest(".page-switch-item");
      if(b) setKelolaView(b.dataset.view);
    });
    pageSwitch.addEventListener("keydown", function(ev){
      if(ev.key !== "ArrowLeft" && ev.key !== "ArrowRight") return;
      var views = ["lms","foto","spreadsheet"];
      var i = views.indexOf(kelolaView);
      i = ev.key === "ArrowRight" ? (i+1)%views.length : (i-1+views.length)%views.length;
      setKelolaView(views[i]);
      var t = $("tab-kelola-"+views[i]);
      if(t) try{ t.focus(); }catch(e){}
      ev.preventDefault();
    });
  }
  var fYear = $("f-year");
  if(fYear) fYear.textContent = new Date().getFullYear();
  if(abSheet) abSheet.href = DRIVE;

  /* ---------- header mobile: menu hamburger admin + tema pindah ke footer ---------- */
  var adminCluster = $("admin-cluster"), btnMenu = $("btn-menu"), menuPop = $("menu-pop");
  var segEl = $("seg"), fThemeCol = $("f-theme-col"), segSlot = $("seg-footer-slot");
  var abGroup = document.querySelector(".admin-bar .ab-group");
  var navRight = document.querySelector(".nav-right");
  var mqNarrow = window.matchMedia ? window.matchMedia("(max-width: 700px)") : null;
  var mqReduce = window.matchMedia ? window.matchMedia("(prefers-reduced-motion: reduce)") : null;
  function menuCloseAdmin(instant){
    if(!menuPop || menuPop.hidden) return;
    function fin(){
      menuPop.hidden = true;
      if(adminCluster) adminCluster.classList.remove("is-open", "is-closing");
      if(btnMenu) btnMenu.setAttribute("aria-expanded", "false");
    }
    if(instant || (mqReduce && mqReduce.matches)){ fin(); return; }
    if(adminCluster) adminCluster.classList.add("is-closing");
    setTimeout(fin, 160);
  }
  function menuOpenAdmin(){
    if(!menuPop || !adminCluster || adminCluster.hidden || !menuPop.hidden) return;
    menuPop.hidden = false;
    adminCluster.classList.add("is-open");
    if(btnMenu) btnMenu.setAttribute("aria-expanded", "true");
  }
  function placeAdminUI(){
    var m = mqNarrow ? mqNarrow.matches : false;
    var kelola = $("ab-kelola"), sheet = $("ab-sheet"), out = $("ab-logout");
    if(m){
      if(menuPop && kelola) menuPop.appendChild(kelola);
      if(menuPop && sheet) menuPop.appendChild(sheet);
      if(menuPop && out) menuPop.appendChild(out);
      if(segEl && segSlot){ segSlot.appendChild(segEl); segEl.classList.add("seg--footer"); }
    } else {
      menuCloseAdmin(true);
      if(abGroup && kelola) abGroup.appendChild(kelola);
      if(abGroup && sheet) abGroup.appendChild(sheet);
      if(out && navRight) navRight.appendChild(out);
      if(segEl){
        segEl.classList.remove("seg--footer");
        if(navRight && btnLogin) navRight.insertBefore(segEl, btnLogin);
      }
    }
    if(fThemeCol) fThemeCol.hidden = !(m && segEl);
  }
  if(btnMenu && menuPop){
    btnMenu.addEventListener("click", function(e){
      e.stopPropagation();
      if(menuPop.hidden) menuOpenAdmin(); else menuCloseAdmin();
    });
    document.addEventListener("click", function(e){
      if(menuPop.hidden) return;
      if(e.target.closest && e.target.closest("#admin-cluster")) return;
      menuCloseAdmin();
    });
    document.addEventListener("keydown", function(e){
      if(e.key === "Escape" && menuPop && !menuPop.hidden){
        menuCloseAdmin();
        if(btnMenu) btnMenu.focus();
      }
    });
    menuPop.addEventListener("click", function(e){
      if(e.target.closest && e.target.closest("button, a")) menuCloseAdmin();
    });
  }
  if(mqNarrow){
    if(mqNarrow.addEventListener) mqNarrow.addEventListener("change", placeAdminUI);
    else if(mqNarrow.addListener) mqNarrow.addListener(placeAdminUI);
  }
  placeAdminUI();

  /* ---------- modals ---------- */
  var finePointer = window.matchMedia ? window.matchMedia("(hover: hover) and (pointer: fine)").matches : true;
  var lastFocus = null;
  var closeTimers = new WeakMap();
  function openModal(id){
    var m = $(id);
    if(!m) return;
    lastFocus = document.activeElement;
    var pend = closeTimers.get(m);
    if(pend){ clearTimeout(pend); closeTimers.delete(m); }
    delete m.dataset.closing;
    m.classList.remove("is-closing");
    var wasVisible = !m.hidden;
    m.hidden = false;
    document.body.classList.add("modal-open");
    var sheetEl = m.querySelector(":scope > .sheet");
    if(sheetEl && sheetEl.classList.contains("login-sheet") && wasVisible){
      /* masih terbuka/animasi keluar — paksa ulang animasi masuk */
      sheetEl.classList.remove("is-out");
      void sheetEl.offsetWidth;
    }
    var sheet = m.querySelector(".sheet");
    if(sheet) sheet.setAttribute("tabindex", "-1");
    if(m.classList.contains("page-wrap")){
      var sc = m.querySelector(".page-scroll");
      if(sc) sc.scrollTop = 0;
      var pageTitle = m.querySelector(".page-heading h2");
      if(pageTitle){
        try{ pageTitle.focus({ preventScroll: true }); }catch(e){ try{ pageTitle.focus(); }catch(e2){} }
        return;
      }
      /* header tanpa judul (pakai tab tengah): fokus ke tombol kembali */
      var af = m.querySelector("[data-autofocus]");
      if(af){
        try{ af.focus({ preventScroll: true }); }catch(e){ try{ af.focus(); }catch(e2){} }
        return;
      }
    }
    var f = finePointer ? m.querySelector("input:not([type=hidden]), button.btn.primary") : null;
    if(f) try{ f.focus(); }catch(e){}
    else if(sheet) try{ sheet.focus(); }catch(e){}
  }
  window.lmsOpenModal = openModal;
  function closeModal(m){
    if(!m || m.hidden) return;
    var sheetEl = m.querySelector(":scope > .sheet");
    var animated = !!(sheetEl && sheetEl.classList.contains("login-sheet")) && !reduce;
    if(animated){
      if(m.dataset.closing) return;
      m.dataset.closing = "1";
      m.classList.add("is-closing");
      sheetEl.classList.add("is-out");
      var t = setTimeout(function(){
        closeTimers.delete(m);
        finishClose(m);
      }, 300);
      closeTimers.set(m, t);
      return;
    }
    finishClose(m);
  }
  function finishClose(m){
    m.hidden = true;
    delete m.dataset.closing;
    m.classList.remove("is-closing");
    /* jangan lepas kunci scroll bila masih ada modal lain terbuka (tingkat×tingkat) */
    var anyOpen = null;
    document.querySelectorAll(".sheet-wrap").forEach(function(x){
      if(!x.hidden) anyOpen = x;
    });
    if(!anyOpen) document.body.classList.remove("modal-open");
    var sheetEl = m.querySelector(":scope > .sheet");
    if(sheetEl && sheetEl.classList.contains("login-sheet")) sheetEl.classList.remove("is-out");
    var back = lastFocus;
    lastFocus = null;
    if(back && document.contains(back) && back.offsetParent !== null){
      try{ back.focus(); return; }catch(e){}
    }
    var brand = document.querySelector(".brand");
    if(brand) try{ brand.focus(); }catch(e){}
  }
  document.addEventListener("keydown", function(ev){
    var open = null;
    /* pilih modal paling atas (terakhir terbukti dalam urutan DOM) — penting
       saat modal bertingkat, mis. halaman kelola foto di atas halaman kelola */
    document.querySelectorAll(".sheet-wrap").forEach(function(m){
      if(!m.hidden) open = m;
    });
    if(!open) return;
    if(ev.key === "Escape"){ closeModal(open); return; }
    if(ev.key !== "Tab") return;
    var nodes = open.querySelectorAll('a[href], button:not([disabled]), input:not([disabled]):not([type="hidden"]), select:not([disabled]), textarea:not([disabled]), [tabindex]:not([tabindex="-1"])');
    var list = [];
    nodes.forEach(function(el){ if(el.getClientRects().length) list.push(el); });
    if(!list.length){ ev.preventDefault(); return; }
    var firstEl = list[0], lastEl = list[list.length - 1];
    var active = document.activeElement;
    if(list.indexOf(active) < 0){
      ev.preventDefault();
      (ev.shiftKey ? lastEl : firstEl).focus();
      return;
    }
    if(ev.shiftKey && active === firstEl){ ev.preventDefault(); lastEl.focus(); }
    else if(!ev.shiftKey && active === lastEl){ ev.preventDefault(); firstEl.focus(); }
  });
  document.querySelectorAll(".sheet-wrap").forEach(function(m){
    m.addEventListener("click", function(ev){
      if(ev.target.closest("[data-close]")) closeModal(m);
    });
  });

  /* ---------- form masuk admin ---------- */
  function backendErr(){
    if(location.protocol === "file:")
      return "Portal dibuka lewat file://. Buka lewat http:// (localhost) dan nyalakan server portal dulu.";
    return "Backend tidak tersedia. Hubungi admin sekolah.";
  }
  var loginForm = $("login-form"), loginErr = $("login-err");
  var passIn = $("login-pass"), eyeBtn = $("login-eye");
  if(eyeBtn && passIn){
    eyeBtn.innerHTML = I("eye");
    eyeBtn.addEventListener("click", function(){
      var show = passIn.type === "password";
      passIn.type = show ? "text" : "password";
      eyeBtn.innerHTML = I(show ? "eye-off" : "eye");
    });
  }
  function syncLoginUI(){
    if(loginErr) loginErr.hidden = true;
  }
  if(loginForm) loginForm.addEventListener("submit", function(ev){
    ev.preventDefault();
    var u = ($("login-user") && $("login-user").value || "").trim();
    /* Sandi diberes: baris baru tertempel saat tempel hasil tempelan sering membuat
       "salah" palsu — buang spasi/baris kosong di tepi. */
    var p = ($("login-pass") && $("login-pass").value || "").trim();
    function fail(msg){
      if(!loginErr) return;
      loginErr.textContent = msg;
      loginErr.hidden = false;
    }
    if(!u || !p) return fail("Isi email/nama pengguna dan kata sandi.");

    if(!apiAvailable || !window.LMS_API){
      return fail(backendErr());
    }
    LMS_API.login(u, p).then(function(r){
      if(r.ok){
        window._apiUser = r.data.user;
        localStorage.setItem(ADMIN_HINT, "1");
        syncAuthUI();
        closeModal($("modal-login"));
        toast("Berhasil masuk. Selamat bekerja.");
        loadServerEntries();
        loadSliders();
      }else if(r.status === 0){
        fail(backendErr());
      }else if(r.status === 429){
        fail("Terlalu banyak percobaan. Tunggu beberapa menit lalu coba lagi.");
      }else{
        fail("Email atau kata sandi salah.");
      }
    });
  });

  /* ---------- masuk Siswa / Guru / Admin dalam satu jendela ----------
     Siswa: localStorage "sman4_siswa" {nama, kelas, absen} — dibaca semua LMS mapel
     (blok "MASUK OTOMATIS DARI PORTAL"). Nama dipilih dari daftar kelas di database LMS.
     Guru : localStorage "sman4_guru" {kode, hari} — berlaku sampai hari berganti (WIT);
     LMS memeriksa kodenya sendiri lewat formulir masuk guru. */
  var ROSTER_API = "https://br-spring-darkness-b3i5y0qv-englishlms.compute.c-4.ap-southeast-1.aws.neon.tech/rpc/lms_roster";
  function hariIni(){
    try{ return new Intl.DateTimeFormat("en-CA", { timeZone:"Asia/Jayapura" }).format(new Date()); }
    catch(e){ return new Date().toISOString().slice(0, 10); }
  }
  function lsGet(k){ try{ return JSON.parse(localStorage.getItem(k) || "null"); }catch(e){ return null; } }
  /* sesi siswa sah hanya bila ada token PIN (t); sesi lama tanpa PIN diminta masuk ulang */
  function siswaGet(){ var v = lsGet("sman4_siswa"); return v && v.nama && v.kelas && v.t ? v : null; }
  function guruGet(){ var g = lsGet("sman4_guru"); return g && g.kode && g.hari === hariIni() ? g : null; }
  function sesiGet(){
    var s = siswaGet();
    if(s) return { role:"siswa", nama:s.nama, kelas:s.kelas, absen:s.absen };
    return guruGet() ? { role:"guru" } : null;
  }
  function sesiSet(role, data){
    try{
      localStorage.removeItem("sman4_siswa");
      localStorage.removeItem("sman4_guru");
      if(role === "siswa") localStorage.setItem("sman4_siswa", JSON.stringify(data));
      if(role === "guru") localStorage.setItem("sman4_guru", JSON.stringify({ kode:data.kode, hari:hariIni() }));
    }catch(e){ return false; }
    syncMe();
    return true;
  }
  /* hash kode guru — sama dengan h32() di LMS mapel */
  function h32(t){
    var x = 2166136261 >>> 0, b = new TextEncoder().encode(t);
    for(var i = 0; i < b.length; i++){ x ^= b[i]; x = Math.imul(x, 16777619) >>> 0; }
    for(var j = 0; j < 5000; j++){ x ^= x >>> 13; x = (Math.imul(x, 2654435761) + 97) >>> 0; }
    return x >>> 0;
  }
  function firstName(n){ return String(n || "").trim().split(/\s+/)[0] || ""; }
  function syncMe(){
    var s = sesiGet(), chip = $("me-chip"), bl = $("btn-login");
    if(bl) bl.hidden = isAdmin() || !!s;
    if(chip) chip.hidden = !s;
    if(s){
      var nm = s.role === "guru" ? "Guru" : firstName(s.nama);
      if($("me-name")) $("me-name").textContent = nm;
      if($("me-av")) $("me-av").textContent = (nm.charAt(0) || "S").toUpperCase();
      if(chip) chip.setAttribute("aria-label", s.role === "guru" ? "Akun guru" : "Akun " + s.nama + ", kelas " + s.kelas);
    }
    var gn = $("greet-name");
    if(gn) gn.textContent = s && s.role === "siswa" ? ", " + firstName(s.nama) : "";
  }
  var ROLE_SUB = {
    siswa: "Pilih kelas dan namamu, lalu masukkan PIN. Semua LMS mapel langsung mengenalimu, dan progres belajarmu bisa dilanjutkan di HP atau laptop lain.",
    guru: "Kode guru membuka semua unit, tab, dan Dashboard Guru di setiap LMS mapel.",
    admin: "Khusus admin sekolah untuk mengelola daftar LMS dan foto beranda."
  };
  var ROLE_NOTE = {
    siswa: "Namamu tidak ada atau lupa PIN? Beri tahu wali kelas atau guru mapel.",
    guru: "Kodenya sama dengan kode guru di tiap LMS.",
    admin: "Belum punya akun? Hubungi operator sekolah."
  };
  var ROLE_PANEL = { siswa: "siswa-form", guru: "guru-form", admin: "login-form" };
  function setRole(r, focus){
    var tabs = $("role-tabs");
    if(tabs){
      tabs.hidden = false;
      tabs.querySelectorAll("[data-role]").forEach(function(b){
        var on = b.dataset.role === r;
        b.setAttribute("aria-selected", on ? "true" : "false");
        b.tabIndex = on ? 0 : -1;
      });
    }
    Object.keys(ROLE_PANEL).forEach(function(k){ var el = $(ROLE_PANEL[k]); if(el) el.hidden = k !== r; });
    if($("me-panel")) $("me-panel").hidden = true;
    if($("login-title")) $("login-title").textContent = "Masuk";
    if($("role-sub")) $("role-sub").textContent = ROLE_SUB[r];
    if($("login-note")){ $("login-note").hidden = false; $("login-note").textContent = ROLE_NOTE[r]; }
    ["sw-err", "gr-err", "login-err"].forEach(function(id){ if($(id)) $(id).hidden = true; });
    if(focus){ var f = $(ROLE_PANEL[r]); var inp = f && f.querySelector("input, select"); if(inp) try{ inp.focus(); }catch(e){} }
  }
  function showMe(){
    var s = sesiGet();
    if(!s){ setRole("siswa"); return; }
    if($("role-tabs")) $("role-tabs").hidden = true;
    Object.keys(ROLE_PANEL).forEach(function(k){ var el = $(ROLE_PANEL[k]); if(el) el.hidden = true; });
    if($("login-note")) $("login-note").hidden = true;
    if($("me-panel")) $("me-panel").hidden = false;
    if($("login-title")) $("login-title").textContent = s.role === "guru" ? "Mode guru" : "Halo, " + firstName(s.nama) + "!";
    if($("role-sub")) $("role-sub").textContent = s.role === "guru"
      ? "Semua unit di setiap LMS mapel terbuka untuk guru sampai hari ini berakhir."
      : "Pilih LMS mapel di beranda, kamu langsung masuk tanpa mengisi lagi. Tekan Keluar jika memakai perangkat bersama.";
    if($("me-big")) $("me-big").textContent = s.role === "guru" ? "Masuk sebagai guru" : s.nama + ", Kelas " + s.kelas + (s.absen ? ", absen " + s.absen : "");
    if($("rp-form")){ $("rp-form").hidden = s.role !== "guru"; roleErr("rp-msg", ""); }
  }
  function roleErr(id, msg){ var e = $(id); if(e){ e.textContent = msg; e.hidden = !msg; } }
  if($("role-tabs")){
    $("role-tabs").addEventListener("click", function(ev){
      var b = ev.target.closest("[data-role]");
      if(b) setRole(b.dataset.role, true);
    });
    $("role-tabs").addEventListener("keydown", function(ev){
      if(ev.key !== "ArrowLeft" && ev.key !== "ArrowRight") return;
      var order = ["siswa", "guru", "admin"];
      var cur = order.indexOf((document.activeElement && document.activeElement.dataset.role) || "siswa");
      var nx = order[(cur + (ev.key === "ArrowRight" ? 1 : 2)) % 3];
      setRole(nx);
      var t = $("tab-" + nx); if(t) try{ t.focus(); }catch(e){}
      ev.preventDefault();
    });
  }
  function levelOf(kelas){ var m = /^(XII|XI|X)-/.exec(kelas || ""); return m ? m[1] : "X"; }
  /* daftar kelas X-1..X-10, XI-1..XI-10, XII-1..XII-11; nama dari database LMS */
  var API_SISWA = String(window.LMS_API_BASE || "/api").replace(/\/+$/, "");
  function postJSON(path, body){
    return fetch(API_SISWA + path, { method:"POST", headers:{ "Content-Type":"application/json" }, body: JSON.stringify(body), cache:"no-store" })
      .then(function(r){ return r.json().catch(function(){ return {}; }).then(function(j){ return { status:r.status, j:j || {} }; }); });
  }
  var swKelas = $("sw-kelas"), swNama = $("sw-nama"), rpKelas = $("rp-kelas"), rpNama = $("rp-nama");
  function opt(v, t){ var o = document.createElement("option"); o.value = v; o.textContent = t; return o; }
  function isiKelas(sel){
    if(!sel) return;
    [["X", 10], ["XI", 10], ["XII", 11]].forEach(function(j){
      var g = document.createElement("optgroup"); g.label = "Kelas " + j[0];
      for(var i = 1; i <= j[1]; i++) g.appendChild(opt(j[0] + "-" + i, j[0] + "-" + i));
      sel.appendChild(g);
    });
  }
  /* pilih kelas -> ambil daftar nama kelas itu ke select nama */
  function rosterUntuk(selK, selN, errId, after){
    var req = 0;
    selK.addEventListener("change", function(){
      var k = selK.value, my = ++req;
      roleErr(errId, "");
      selN.innerHTML = ""; selN.disabled = true;
      selN.appendChild(opt("", k ? "Memuat daftar nama…" : "Pilih kelas dulu"));
      if(after) after();
      if(!k) return;
      fetch(ROSTER_API, { method:"POST", headers:{ "Content-Type":"text/plain;charset=UTF-8" }, body: JSON.stringify({ kelas:k, s:"911" }), cache:"no-store" })
        .then(function(r){ return r.json(); })
        .then(function(d){
          if(my !== req) return;
          var list = d && d.ok && Array.isArray(d.siswa) ? d.siswa : [];
          selN.innerHTML = "";
          if(!list.length){ selN.appendChild(opt("", "Daftar nama belum ada")); roleErr(errId, "Daftar nama kelas " + k + " belum tersedia. Hubungi wali kelas."); return; }
          selN.appendChild(opt("", "Pilih nama"));
          list.forEach(function(x){ var o = opt(x.nama, (x.absen ? x.absen + ". " : "") + x.nama); o.dataset.absen = x.absen || ""; selN.appendChild(o); });
          selN.disabled = false;
          try{ selN.focus(); }catch(e){}
        })
        .catch(function(){
          if(my !== req) return;
          selN.innerHTML = ""; selN.appendChild(opt("", "Gagal memuat"));
          roleErr(errId, "Daftar nama gagal dimuat. Periksa internet lalu pilih kelas lagi.");
        });
    });
  }
  /* langkah PIN: siswa baru membuat PIN (dua kali), siswa lama memasukkan PIN */
  var pinMode = "", pinReq = 0;
  function pinReset(){
    pinMode = ""; pinReq++;
    if($("sw-pin-wrap")) $("sw-pin-wrap").hidden = true;
    if($("sw-pin")) $("sw-pin").value = "";
    if($("sw-pin2")) $("sw-pin2").value = "";
  }
  function pinTampil(mode){
    pinMode = mode;
    $("sw-pin-wrap").hidden = false;
    $("sw-pin2-wrap").hidden = mode !== "baru";
    $("sw-pin-lbl").textContent = mode === "baru" ? "Buat PIN 4 angka" : "PIN";
    $("sw-pin-help").textContent = mode === "baru"
      ? "Ini pertama kali kamu masuk. Buat PIN 4 angka yang mudah kamu ingat dan jangan beri tahu teman. PIN ini dipakai setiap kali kamu masuk."
      : "Masukkan PIN 4 angka yang kamu buat saat pertama masuk.";
    try{ $("sw-pin").focus(); }catch(e){}
  }
  isiKelas(swKelas);
  isiKelas(rpKelas);
  if(swKelas && swNama){
    rosterUntuk(swKelas, swNama, "sw-err", pinReset);
    swNama.addEventListener("change", function(){
      pinReset();
      roleErr("sw-err", "");
      if(!swNama.value) return;
      var my = pinReq;
      postJSON("/siswa/cek", { kelas:swKelas.value, nama:swNama.value })
        .then(function(r){
          if(my !== pinReq) return;
          if(r.status !== 200) throw new Error("cek");
          pinTampil(r.j.ada ? "lama" : "baru");
        })
        .catch(function(){ if(my === pinReq) roleErr("sw-err", "Server portal tidak bisa dihubungi. Periksa internet lalu pilih namamu lagi."); });
    });
  }
  if(rpKelas && rpNama) rosterUntuk(rpKelas, rpNama, "rp-msg");
  ["sw-pin", "sw-pin2"].forEach(function(id){
    var el = $(id);
    if(el) el.addEventListener("input", function(){ var v = el.value.replace(/\D/g, "").slice(0, 4); if(v !== el.value) el.value = v; });
  });
  var swBusy = false;
  if($("siswa-form")) $("siswa-form").addEventListener("submit", function(ev){
    ev.preventDefault();
    if(swBusy) return;
    var o = swNama && swNama.options[swNama.selectedIndex];
    if(!swKelas.value || !o || !o.value) return roleErr("sw-err", "Pilih kelas dan namamu dulu.");
    if(!pinMode) return roleErr("sw-err", "Tunggu sebentar, portal sedang memeriksa namamu.");
    var pin = $("sw-pin").value;
    if(!/^\d{4}$/.test(pin)) return roleErr("sw-err", "PIN harus 4 angka.");
    if(pinMode === "baru" && $("sw-pin2").value !== pin) return roleErr("sw-err", "Kedua PIN belum sama. Ketik ulang PIN yang sama.");
    var data = { nama:o.value, kelas:swKelas.value, absen:o.dataset.absen || "" };
    swBusy = true; roleErr("sw-err", "");
    var btn = $("sw-submit"); if(btn) btn.disabled = true;
    postJSON("/siswa/masuk", { kelas:data.kelas, nama:data.nama, pin:pin })
      .then(function(r){
        var e = r.j.error;
        if(r.status === 200 && r.j.token){
          data.t = r.j.token;
          if(!sesiSet("siswa", data)) return roleErr("sw-err", "Browser menolak menyimpan data. Matikan mode penyamaran lalu coba lagi.");
          pinReset();
          closeModal($("modal-login"));
          if(levelOf(data.kelas) !== klass) setClass(levelOf(data.kelas));
          toast(r.j.baru ? "PIN tersimpan. Selamat datang, " + firstName(data.nama) + "." : "Selamat datang, " + firstName(data.nama) + ". Semua LMS mapel sudah mengenalimu.");
          return;
        }
        $("sw-pin").value = ""; if($("sw-pin2")) $("sw-pin2").value = "";
        if(e === "pin_salah") roleErr("sw-err", "PIN salah. " + (r.j.sisa > 0 ? "Sisa " + r.j.sisa + " kali lagi sebelum dikunci 15 menit." : ""));
        else if(e === "terkunci") roleErr("sw-err", "PIN salah terlalu sering. Coba lagi dalam " + (r.j.tunggu || 15) + " menit, atau minta guru mereset PIN-mu.");
        else if(e === "pin_sudah_ada"){ pinTampil("lama"); roleErr("sw-err", "PIN untuk nama ini baru saja dibuat. Masukkan PIN tersebut."); }
        else if(e === "nama_tidak_ada") roleErr("sw-err", "Nama ini tidak ada di daftar kelas " + data.kelas + ". Pilih kelas dan nama lagi.");
        else if(r.status === 429) roleErr("sw-err", "Terlalu banyak percobaan dari perangkat ini. Tunggu 15 menit lalu coba lagi.");
        else roleErr("sw-err", "Masuk gagal. Coba lagi sebentar lagi.");
        try{ $("sw-pin").focus(); }catch(err){}
      })
      .catch(function(){ roleErr("sw-err", "Server portal tidak bisa dihubungi. Periksa internet lalu coba lagi."); })
      .then(function(){ swBusy = false; if(btn) btn.disabled = false; });
  });
  /* guru: reset PIN siswa. Tekan sekali untuk konfirmasi, sekali lagi untuk mereset. */
  var rpYakin = "";
  if(rpNama) rpNama.addEventListener("change", function(){ rpYakin = ""; $("rp-submit").textContent = "Reset PIN"; roleErr("rp-msg", ""); });
  if($("rp-form")) $("rp-form").addEventListener("submit", function(ev){
    ev.preventDefault();
    var g = guruGet(), k = rpKelas.value, n = rpNama.value, btn = $("rp-submit");
    if(!g) return roleErr("rp-msg", "Sesi guru sudah berakhir. Masuk lagi sebagai guru.");
    if(!k || !n) return roleErr("rp-msg", "Pilih kelas dan nama siswa dulu.");
    if(rpYakin !== k + "|" + n){
      rpYakin = k + "|" + n;
      btn.textContent = "Ya, reset PIN " + firstName(n);
      return roleErr("rp-msg", "Tekan sekali lagi untuk mereset PIN " + n + ".");
    }
    btn.disabled = true;
    postJSON("/siswa/reset", { kelas:k, nama:n, kode:g.kode })
      .then(function(r){
        if(r.status === 200) roleErr("rp-msg", r.j.dihapus ? "PIN " + n + " sudah direset. Minta siswa masuk lagi dan membuat PIN baru." : n + " belum pernah membuat PIN, jadi tidak ada yang perlu direset.");
        else if(r.j.error === "kode_guru") roleErr("rp-msg", "Kode guru ditolak server. Keluar lalu masuk lagi sebagai guru.");
        else roleErr("rp-msg", "Reset gagal. Coba lagi sebentar lagi.");
      })
      .catch(function(){ roleErr("rp-msg", "Server portal tidak bisa dihubungi. Periksa internet lalu coba lagi."); })
      .then(function(){ btn.disabled = false; rpYakin = ""; btn.textContent = "Reset PIN"; });
  });
  if($("guru-form")) $("guru-form").addEventListener("submit", function(ev){
    ev.preventDefault();
    var kode = ($("gr-kode").value || "").trim();
    if(h32(kode) !== 509802561) return roleErr("gr-err", "Kode guru salah.");
    if(!sesiSet("guru", { kode:kode })) return roleErr("gr-err", "Browser menolak menyimpan data. Matikan mode penyamaran lalu coba lagi.");
    $("gr-kode").value = "";
    closeModal($("modal-login"));
    toast("Mode guru aktif. Semua unit di setiap LMS mapel terbuka.");
  });
  if($("me-logout")) $("me-logout").addEventListener("click", function(){
    sesiSet(null);
    closeModal($("modal-login"));
    toast("Kamu sudah keluar. LMS mapel akan meminta masuk lagi.");
  });
  if($("me-chip")) $("me-chip").addEventListener("click", function(){
    showMe();
    openModal("modal-login");
    var b = $("me-logout"); if(b) try{ b.focus(); }catch(e){}
  });
  window.addEventListener("storage", function(ev){ if(ev.key === "sman4_siswa" || ev.key === "sman4_guru") syncMe(); });
  (function(){
    var s0 = siswaGet();
    /* tunggu beranda selesai disiapkan, baru pindah ke tingkat kelas siswa */
    if(s0 && levelOf(s0.kelas) !== "X") setTimeout(function(){ setClass(levelOf(s0.kelas)); }, 0);
    syncMe();
  })();

  /* ---------- tema ---------- */
  function theme(){ return document.documentElement.getAttribute("data-theme") || "auto"; }
  function effective(){
    var t = theme();
    return t === "dark" ? "dark" : t === "light" ? "light"
      : (mqDark && mqDark.matches ? "dark" : "light");
  }
  function syncThemeUI(){
    var t = theme();
    var idx = t === "light" ? 0 : t === "dark" ? 2 : 1;
    if(segThumb) segThumb.style.setProperty("--seg-i", idx);
    if(seg) seg.querySelectorAll("button").forEach(function(b){
      var on = b.dataset.t === t;
      b.setAttribute("aria-checked", on ? "true" : "false");
      b.tabIndex = on ? 0 : -1;
    });
    if(metaTheme) metaTheme.content = effective() === "dark" ? "#0f1613" : "#f4f7f5";
    var tt = $("theme-toggle");
    if(tt){
      var dk = effective() === "dark", lbl = dk ? "Ganti ke mode terang" : "Ganti ke mode gelap";
      tt.innerHTML = I(dk ? "sun" : "moon");
      tt.setAttribute("aria-label", lbl);
      tt.title = lbl;
    }
  }
  function setTheme(t){
    document.documentElement.setAttribute("data-theme", t);
    try{ localStorage.setItem(THEME_KEY, t); }catch(e){}
    syncThemeUI();
  }
  var segIcons = { light: "sun", auto: "monitor", dark: "moon" };
  if(seg){
    seg.querySelectorAll("button").forEach(function(b){
      b.innerHTML = I(segIcons[b.dataset.t] || "circle");
    });
    seg.addEventListener("click", function(ev){
      var b = ev.target.closest("button[data-t]");
      if(b) setTheme(b.dataset.t);
    });
    seg.addEventListener("keydown", function(ev){
      if(ev.key !== "ArrowLeft" && ev.key !== "ArrowRight") return;
      var order = ["light", "auto", "dark"];
      var i = order.indexOf(theme());
      i = ev.key === "ArrowLeft" ? (i + 2) % 3 : (i + 1) % 3;
      setTheme(order[i]);
      ev.preventDefault();
    });
  }
  if($("theme-toggle")) $("theme-toggle").addEventListener("click", function(){
    setTheme(effective() === "dark" ? "light" : "dark");
  });
  if(mqDark && mqDark.addEventListener) mqDark.addEventListener("change", syncThemeUI);
  try{
    var t0 = localStorage.getItem(THEME_KEY);
    document.documentElement.setAttribute("data-theme", (t0 === "dark" || t0 === "auto") ? t0 : "light");
  }catch(e){}
  syncThemeUI();

  /* ---------- seg kelas ---------- */
  var classSeg = $("class-seg"), classThumb = $("class-thumb");
  function syncClassUI(){
    var idx = CLASSES.indexOf(klass);
    if(classThumb) classThumb.style.setProperty("--seg-i", Math.max(0, idx));
    if(classSeg) classSeg.querySelectorAll("button").forEach(function(b){
      var on = b.dataset.k === klass;
      b.setAttribute("aria-checked", on ? "true" : "false");
      b.tabIndex = on ? 0 : -1;
    });
  }
  if(classSeg){
    classSeg.addEventListener("click", function(ev){
      var b = ev.target.closest("button[data-k]");
      if(b) setClass(b.dataset.k);
    });
    classSeg.addEventListener("keydown", function(ev){
      if(ev.key !== "ArrowLeft" && ev.key !== "ArrowRight") return;
      var i = CLASSES.indexOf(klass);
      i = ev.key === "ArrowLeft" ? (i + 2) % 3 : (i + 1) % 3;
      setClass(CLASSES[i]);
      ev.preventDefault();
    });
  }

  /* ---------- micro-motion ala anime.js.com ----------
     Dua tanda tangan gerak dramatis dipindah ke sini: kaskade kata pada judul
     beranda (delay stagger per kata, berakhir overshoot pegun) dan riak
     dot-grid murni CSS di belakang hero. Semua transform/opacity saja. */
  var portalTitle = $("portal-title");
  if(portalTitle && !reduce){
    var words = (portalTitle.textContent || "").trim().split(/\s+/).filter(Boolean);
    if(words.length > 1){
      portalTitle.setAttribute("aria-label", words.join(" "));
      var frag = document.createDocumentFragment();
      words.forEach(function(w, i){
        var s = document.createElement("span");
        s.className = "w";
        s.setAttribute("aria-hidden", "true");
        s.textContent = w;
        s.style.setProperty("--w", i);
        frag.appendChild(s);
        frag.appendChild(document.createTextNode(" "));
      });
      portalTitle.textContent = "";
      portalTitle.appendChild(frag);
    }
  }
  (function heroDotWave(){
    var heroEl = document.querySelector(".hero");
    if(!heroEl || reduce) return;
    var dots = document.createElement("div");
    dots.className = "hero-dots";
    dots.setAttribute("aria-hidden", "true");
    var count = 150, frag = document.createDocumentFragment();
    /* delay negatif & tumpang tindih agar gelombang berjalan diagonal lalu
       ketemu smooth saat loop; ala stagger anime.js tapi tanpa JS per-frame. */
    for(var i = 0; i < count; i++){
      var d = document.createElement("span");
      d.style.setProperty("--d", Math.round((i * 97) % 2400) + "ms");
      frag.appendChild(d);
    }
    dots.appendChild(frag);
    document.querySelector("main.gut").appendChild(dots);
  })();

  /* ---------- progres ---------- */
  function progInfo(e){
    try{
      var raw = localStorage.getItem(e.lsKey);
      if(!raw) return null;
      var d = JSON.parse(raw), s = d && d.sum;
      if(!s || typeof s.pct !== "number" || isNaN(s.pct)) return null;
      return {
        pct: Math.max(0, Math.min(100, Math.round(s.pct))),
        d: typeof s.d === "number" ? s.d : null,
        t: typeof s.t === "number" ? s.t : null
      };
    }catch(_){ return null; }
  }
  function entries(){ return state.entries[klass] || []; }

  function entryHref(e){
    var href = e.file || "#";
    if(e.scriptId){
      var hi = href.indexOf("#");
      var hash = hi >= 0 ? href.slice(hi) : "";
      if(hi >= 0) href = href.slice(0, hi);
      href += (href.indexOf("?") >= 0 ? "&" : "?") + "gs=" + encodeURIComponent(e.scriptId);
      href += hash;
    }
    return href;
  }
  function card(e, i){
    var ext = /^https?:\/\//i.test(e.file || "");
    var href = esc(entryHref(e));
    var name = String(e.name || "Tanpa nama");
    var note = e.teacher ? esc(e.teacher) : (ext ? "Dibuka di tab baru" : "");
    return '<a class="subj" href="' + href + '" data-id="' + esc(e.id) + '" style="--c:' + esc(e.color || "#0d9488") + ';--i:' + i + '"' +
      (ext ? ' target="_blank" rel="noopener noreferrer"' : "") + '>' +
      '<span class="subj-ic" aria-hidden="true">' + I(e.icon || "book") + '</span>' +
      '<span class="subj-txt"><h3 class="subj-name">' + esc(name) + '</h3>' + (note ? '<span class="subj-note">' + note + '</span>' : "") + '</span>' +
      '<span class="subj-go" aria-hidden="true">' + I(ext ? "external-link" : "chevron-right") + '</span>' +
    '</a>';
  }
  /* Rumpun mapel untuk beranda bento SMAN 4. Urutan uji penting:
     "bahasa-indonesia-labmaya" harus jatuh ke Bahasa, "matematika-labmaya" ke MIPA. */
  var RUMPUN = [
    { k:"mipa",     n:"Matematika & Sains",          c:"#3aa0d8", re:/matemat|fisika|kimia|biolog|\bipa\b/ },
    { k:"ips",      n:"Ilmu Sosial",                 c:"#e8b84a", re:/sejarah|geograf|ekonomi|sosiolog|\bips\b/ },
    { k:"bahasa",   n:"Bahasa",                      c:"#62b74a", re:/bahasa|inggris|english|arab|jepang|jerman|mandarin|sastra/ },
    { k:"karakter", n:"Agama, Pancasila & Jasmani",  c:"#e59a8c", re:/agama|pendais|\bpai\b|pkn|ppkn|pancasila|pjok|jasmani|olahraga|budi pekerti/ },
    { k:"tekno",    n:"Teknologi, Seni & Prakarya",  c:"#9aa6ff", re:/informatika|\btik\b|\bkka\b|koding|kecerdasan|prakarya|kewirausahaan|seni/ },
    { k:"lain",     n:"Lainnya",                     c:"#a9bab6", re:null }
  ];
  function rumpunOf(e){
    var s = (String(e.id || "") + " " + String(e.name || "") + " " + String(e.short || "")).toLowerCase().replace(/[-_]/g, " ");
    for(var i = 0; i < RUMPUN.length - 1; i++) if(RUMPUN[i].re.test(s)) return RUMPUN[i].k;
    return "lain";
  }
  /* LMS buatan sekolah (berkas lokal) memuat lab maya; tautan luar tidak */
  function isLab(e){ return !!e.file && e.file !== "#" && !/^https?:\/\//i.test(e.file); }
  function rumpunHTML(list){
    var b = {}, idx = 0;
    RUMPUN.forEach(function(g){ b[g.k] = []; });
    list.forEach(function(e){ b[rumpunOf(e)].push(e); });
    return RUMPUN.map(function(g){
      var items = b[g.k];
      if(!items.length) return "";
      return '<section class="subj-group" data-r="' + g.k + '" style="--g:' + g.c + '" aria-labelledby="grp-' + g.k + '">' +
        '<h2 class="subj-head" id="grp-' + g.k + '">' + esc(g.n) + ' <span class="subj-count">' + items.length + ' mapel</span></h2>' +
        '<div class="subj-list">' + items.map(function(e){ return card(e, idx++); }).join("") + '</div>' +
      '</section>';
    }).join("");
  }
  function syncStats(){
    var all = entries().filter(function(e){ return e.pub !== false; });
    var labs = all.filter(isLab).length;
    var groups = {};
    all.forEach(function(e){ groups[rumpunOf(e)] = 1; });
    var set = function(id, v){ var el = $(id); if(el) el.textContent = v; };
    set("st-mapel", all.length);
    set("st-lab", labs);
    set("st-rumpun", Object.keys(groups).length);
    set("st-kelas", klass);
  }
  function esc(s){
    return String(s == null ? "" : s).replace(/[&<>"']/g, function(c){
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }

  var first = true;
  var qClear = $("q-clear"), searchMeta = $("search-meta"), emptyReset = $("empty-reset");
  var metaTimer = null;
  function syncSearchUI(count, term){
    if(qClear) qClear.hidden = !term;
    if(emptyReset) emptyReset.hidden = !term;
    if(!searchMeta) return;
    clearTimeout(metaTimer);
    if(!term){
      searchMeta.hidden = true;
      searchMeta.textContent = "";
      return;
    }
    metaTimer = setTimeout(function(){
      if(!q) return;
      var live = q.value.trim();
      if(!live) return;
      searchMeta.hidden = count === 0;
      if(count) searchMeta.textContent = count + " hasil untuk “" + live + "”";
    }, 220);
  }
  function render(animate){
    var term = (q && q.value || "").trim().toLowerCase();
    var list = entries().filter(function(e){
      if(e.pub === false) return false;
      return !term || (String(e.name || "") + " " + String(e.short || "") + " " + String(e.id || "")).toLowerCase().indexOf(term) >= 0;
    });
    syncStats();
    if(grid){
      grid.classList.remove("is-swap");
      grid.innerHTML = rumpunHTML(list);
      if(!first) grid.classList.remove("is-first");
      first = false;
      if(animate && !reduce){
        void grid.offsetWidth;
        grid.classList.add("is-swap");
      }
    }
    if(empty) empty.hidden = list.length > 0;
    if(emptyText){
      if(term) emptyText.innerHTML = 'Tidak ada mapel cocok dengan “' + esc(q.value) + '”.';
      else if(klass === "X") emptyText.textContent = "Belum ada mapel terbit untuk kelas ini.";
      else emptyText.textContent = "Belum ada mapel terbit untuk Kelas " + klass + ".";
    }
    syncSearchUI(list.length, term);
  }
  function clearSearch(focus){
    if(!q) return;
    q.value = "";
    render();
    if(focus) try{ q.focus(); }catch(e){}
  }
  if(q) q.addEventListener("input", render);
  if(qClear) qClear.addEventListener("click", function(){ clearSearch(true); });
  if(emptyReset) emptyReset.addEventListener("click", function(){ clearSearch(true); });
  if(q) q.addEventListener("keydown", function(ev){
    if(ev.key !== "Escape") return;
    if(q.value){
      clearSearch(true);
      ev.preventDefault();
    }else{
      q.blur();
    }
  });
  document.addEventListener("keydown", function(ev){
    if(ev.key !== "/" || ev.metaKey || ev.ctrlKey || ev.altKey) return;
    var t = ev.target;
    if(t && (t.tagName === "INPUT" || t.tagName === "TEXTAREA" || t.tagName === "SELECT" || t.isContentEditable)) return;
    if(document.querySelector(".sheet-wrap:not([hidden])")) return;
    if(!q) return;
    ev.preventDefault();
    q.focus();
  });

  /* ---------- statistik ringan (count-up; dipakai ring pantau) ---------- */
  function countUp(el, target, suffix){
    if(!el) return;
    suffix = suffix || "";
    if(reduce || !target || typeof requestAnimationFrame !== "function"){
      el.textContent = target + suffix; return;
    }
    var t0 = null;
    function step(ts){
      if(t0 === null) t0 = ts;
      var k = Math.min(1, (ts - t0) / 500);
      var e = 1 - Math.pow(1 - k, 3);
      el.textContent = Math.round(target * e) + suffix;
      if(k < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }

  /* ---------- kelola (CRUD) ---------- */
  var kelolaClass = "X";
  var kelolaSeg = $("kelola-seg"), kelolaThumb = $("kelola-thumb");
  var kList = $("k-list"), kForm = $("kelola-form"), kErr = $("k-err");
  var ICON_CHOICES = [
    "book", "book-open", "calculator", "globe", "dna", "coins", "atom",
    "flask", "laptop", "activity", "landmark", "wrench", "scroll",
    "users", "monitor", "pencil"
  ];
  var COLOR_CHOICES = [
    "#0d9488", "#e8590c", "#7048e8", "#2b8a3e", "#0c8599", "#5f3dc4",
    "#c2255c", "#d6336c", "#1098ad", "#862e9c", "#f76707", "#495057",
    "#9c6644", "#c92a2a", "#364fc7", "#66a80f"
  ];
  var editingId = null, kSaving = false, kDraftId = null;
  var kSave = $("k-save");
  var kIconSel = $("k-icon");
  if(kIconSel){
    kIconSel.innerHTML = ICON_CHOICES.map(function(n){
      return '<option value="' + n + '">' + n + "</option>";
    }).join("");
  }

  function kelolaEntries(){
    return state.entries[kelolaClass] || [];
  }
  function setKFormMode(mode){
    var editing = mode === "edit";
    var title = $("k-form-title"), sub = $("k-form-sub");
    if(title) title.textContent = (editing ? "Ubah LMS" : "Tambah LMS") + " · Kelas " + kelolaClass;
    if(sub) sub.textContent = editing
      ? "Perbarui data LMS untuk kelas " + kelolaClass + "."
      : "Lengkapi data LMS untuk kelas " + kelolaClass + ".";
    if(kSave && !kSaving) kSave.textContent = editing ? "Simpan perubahan" : "Simpan LMS";
  }
  function setKSaving(on){
    kSaving = !!on;
    if(kSave){
      kSave.disabled = kSaving;
      kSave.setAttribute("aria-busy", kSaving ? "true" : "false");
      if(kSaving) kSave.textContent = "Menyimpan…";
    }
    var cancel = $("k-cancel");
    if(cancel) cancel.disabled = kSaving;
    if(!kSaving) setKFormMode(editingId ? "edit" : "add");
  }
  function syncKelolaUI(){
    var idx = CLASSES.indexOf(kelolaClass);
    if(kelolaThumb) kelolaThumb.style.setProperty("--seg-i", Math.max(0, idx));
    if(kelolaSeg) kelolaSeg.querySelectorAll("button").forEach(function(b){
      var on = b.dataset.k === kelolaClass;
      b.setAttribute("aria-checked", on ? "true" : "false");
      b.tabIndex = on ? 0 : -1;
    });
    var entries = kelolaEntries();
    var shown = entries.filter(function(e){ return e.pub !== false; }).length;
    var off = entries.length - shown;
    var pageSub = document.querySelector("#modal-kelola .page-sub");
    if(pageSub) pageSub.textContent = "Atur tautan LMS untuk kelas " + kelolaClass + ".";
    if($("k-count")) $("k-count").textContent = entries.length + " LMS · " + shown + " tampil" + (off ? " · " + off + " arsip" : "");
    if(kList) kList.innerHTML = entries.map(function(e, i){
      return '<div class="k-row" data-id="' + esc(e.id) + '" data-i="' + i + '" style="--i:' + i + '">' +
        '<span class="k-mark" style="--c:' + esc(e.color || "#0d9488") + '">' + I(e.icon || "book") + "</span>" +
        '<span class="k-info"><b>' + esc(e.name || "Tanpa nama") + "</b>" +
        "<small>" + esc(e.file || "—") + (e.teacher ? " · " + esc(e.teacher) : "") + "</small></span>" +
        (e.pub === false ? '<span class="k-off" title="Tidak tampil di daftar siswa">arsip, tidak tampil</span>' : "") +
        '<span class="k-actions">' +
        '<button type="button" class="btn ghost" data-act="edit">Ubah</button>' +
        '<button type="button" class="btn danger" data-act="del">Hapus</button>' +
        "</span></div>";
    }).join("") || '<p class="p-empty">Belum ada LMS di kelas ini.</p>';
  }
  function resetKForm(){
    editingId = null;
    kDraftId = null;
    if(kForm){
      kForm.reset();
      var c = $("k-color");
      if(c) c.value = COLOR_CHOICES[0];
      var p = $("k-pub");
      if(p) p.checked = true;
      kForm.hidden = true;
    }
    if(kErr) kErr.hidden = true;
    setKFormMode("add");
  }
  var kAdd = $("k-add");
  if(kAdd) kAdd.addEventListener("click", function(){
    resetKForm();
    setKFormMode("add");
    if(kForm) kForm.hidden = false;
    var n = $("k-name");
    if(n) try{ n.focus(); }catch(e){}
  });
  var kCancel = $("k-cancel");
  if(kCancel) kCancel.addEventListener("click", resetKForm);
  if(kelolaSeg){
    kelolaSeg.addEventListener("click", function(ev){
      var b = ev.target.closest("button[data-k]");
      if(!b) return;
      kelolaClass = b.dataset.k;
      resetKForm();
      syncKelolaUI();
    });
    kelolaSeg.addEventListener("keydown", function(ev){
      if(ev.key !== "ArrowLeft" && ev.key !== "ArrowRight") return;
      var i = CLASSES.indexOf(kelolaClass);
      i = ev.key === "ArrowLeft" ? (i + 2) % 3 : (i + 1) % 3;
      kelolaClass = CLASSES[i];
      resetKForm();
      syncKelolaUI();
      ev.preventDefault();
    });
  }
  if(kList) kList.addEventListener("click", function(ev){
    var b = ev.target.closest("button[data-act]");
    if(!b) return;
    var row = b.closest(".k-row");
    var i = row && parseInt(row.dataset.i, 10);
    var arr = kelolaEntries();
    if(isNaN(i) || !arr[i]) return;
    if(b.dataset.act === "del"){
      if(!confirm("Hapus " + (arr[i].name || "entri ini") + " dari daftar kelas " + kelolaClass + "?")) return;
      if(!apiAvailable || !window.LMS_API){ toast(backendErr(), "err"); return; }
      var removed = arr[i];
      var rowEl = kList.querySelector('.k-row[data-id="' + removed.id + '"]');
      var finishDel = function(){
        var ref = kelolaEntries();
        var idx = ref.indexOf(removed);
        if(idx >= 0){ ref.splice(idx, 1); }
        syncKelolaUI();
        render();
        toast("LMS dihapus dari daftar.");
      };
      if(!reduce && rowEl){
        /* keluar animasi dulu (180ms), baru dihapus dari state & render */
        rowEl.classList.add("is-out");
        setTimeout(finishDel, 180);
      }else{
        finishDel();
      }
      LMS_API.deleteEntry(removed.id).then(function(r){
        if(!(r && r.ok)){
          if(rowEl) rowEl.classList.remove("is-out");
          loadServerEntries(); /* kembalikan entri yang gagal dihapus ke layar */
          toast(apiErrMsg(r, "Gagal menghapus di server."), "err");
        }
      });
      return;
    }
    if(b.dataset.act === "edit"){
      resetKForm();
      editingId = arr[i].id;
      setKFormMode("edit");
      if($("k-name")) $("k-name").value = arr[i].name || "";
      if($("k-short")) $("k-short").value = arr[i].short || "";
      if($("k-url")) $("k-url").value = arr[i].file || "";
      if($("k-teacher")) $("k-teacher").value = arr[i].teacher || "";
      if($("k-script")) $("k-script").value = arr[i].scriptId || "";
      if(kIconSel){
        var v = arr[i].icon || "book";
        var has = Array.prototype.some.call(kIconSel.options, function(o){ return o.value === v; });
        if(!has){
          var opt = document.createElement("option");
          opt.value = v; opt.textContent = v;
          kIconSel.appendChild(opt);
        }
        kIconSel.value = v;
      }
      if($("k-color")) $("k-color").value = arr[i].color || COLOR_CHOICES[0];
      if($("k-pub")) $("k-pub").checked = arr[i].pub !== false;
      if(kForm) kForm.hidden = false;
      var n = $("k-name");
      if(n) try{ n.focus(); }catch(e){}
    }
  });
  if(kForm) kForm.addEventListener("submit", function(ev){
    ev.preventDefault();
    if(kSaving) return;
    setKSaving(true);
    var name = ($("k-name") && $("k-name").value || "").trim();
    var short = ($("k-short") && $("k-short").value || "").trim();
    var url = ($("k-url") && $("k-url").value || "").trim();
    var teacher = ($("k-teacher") && $("k-teacher").value || "").trim();
    var scriptId = ($("k-script") && $("k-script").value || "").trim();
    var icon = kIconSel ? kIconSel.value : "book";
    var color = $("k-color") ? $("k-color").value : COLOR_CHOICES[0];
    var pub = $("k-pub") ? $("k-pub").checked : true;
    function fail(msg){
      setKSaving(false);
      if(!kErr) return;
      kErr.textContent = msg;
      kErr.hidden = false;
    }
    if(!name) return fail("Nama mata pelajaran wajib diisi.");
    var isWeb = /^https?:\/\/\S+$/i.test(url);
    var isLocal = /^[\w./-]+\.html?(#\S*)?$/i.test(url) && url.indexOf("..") < 0;
    if(!isWeb && !isLocal) return fail("Tautan harus diawali http:// atau https:// (atau halaman situs ini, mis. mapel/matematika.html).");
    if(!apiAvailable || !window.LMS_API){ return fail("Backend tidak tersedia. Hubungi admin sekolah."); }
    var arr = kelolaEntries();
    var slug = name.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/^-|-$/g, "") || "mapel";
    if(!kDraftId) kDraftId = slug.slice(0, 60) + "-" + Date.now().toString(36) + "-" + Math.random().toString(36).slice(2, 6);
    var id = editingId || kDraftId;
    var same = arr.filter(function(e){ return e.id === id; })[0];
    var rec = {
      id: id,
      name: name,
      short: short || name,
      teacher: teacher,
      icon: icon,
      color: color,
      lsKey: (same && same.lsKey) || ("lms_" + slug + "_" + kelolaClass.toLowerCase() + "_v" + Date.now().toString(36)),
      file: url,
      pub: pub,
      seed: !!(same && same.seed),
      scriptId: scriptId
    };

    var msg = same ? "Perubahan LMS disimpan." : "LMS baru ditambahkan.";
    /* Pengaman: kotak centang bisa tak sengaja terklik (label ikut toggle).
       Konfirmasi dulu bila entri akan disimpan tidak tampil di daftar siswa. */
    if(!pub && !confirm(
      (name || "LMS") + " akan disimpan sebagai arsip dan tidak tampil di daftar siswa.\n" +
      "Lanjutkan (OK) untuk arsip, atau Batal (Cancel) lalu centang \"Tampilkan di daftar siswa\".")){
      return fail("Belum disimpan. Centang \"Tampilkan di daftar siswa\" agar muncul di portal.");
    }
    var apiPayload = { klass: kelolaClass, name: name, short: short || name, teacher: teacher, icon: icon, color: color, file: url, pub: pub, scriptId: scriptId };
    var apiReq;
    if(same){
      apiReq = LMS_API.updateEntry(same.id, apiPayload);
    }else{
      apiPayload.id = rec.id;
      apiReq = LMS_API.createEntry(apiPayload);
    }
    apiReq.then(function(r){
      setKSaving(false);
      if(r && r.ok && r.data && r.data.entry){
        rec.id = r.data.entry.id || rec.id;
        rec.server = true;
        var ref = kelolaEntries();
        if(same && ref.indexOf(same) >= 0){ ref[ref.indexOf(same)] = rec; }
        else{ ref.push(rec); }
        syncKelolaUI();
        render();
        toast(pub === false ? "LMS tersimpan sebagai arsip (tak tampil di daftar siswa)." : msg);
        resetKForm();
      }else if(!same && r && r.status === 409){
        loadServerEntries();
        toast("LMS ini sudah tersimpan.");
        resetKForm();
      }else{
        fail(apiErrMsg(r, "Gagal menyimpan ke server."));
      }
    }, function(){
      setKSaving(false);
      fail("Gagal menyimpan ke server.");
    });
  });

  /* ---------- slider foto beranda + kelola foto slider ---------- */
  var state2 = {
    sliders: []            /* daftar mentah dari API (urutan server) */
  };
  var sliderEl = $("slider"), sliderStage = $("slider-stage"),
      sliderDots = $("slider-dots"), sliderPrev = $("slider-prev"),
      sliderNext = $("slider-next"), sliderLive = $("slider-live");
  var skList = $("sk-list"), skForm = $("sk-form"), skErr = $("sk-err");
  var skInput = $("sk-input"), skTitle = $("sk-title"),
      skPub = $("sk-pub"), skPreview = $("sk-preview"),
      skPreviewImg = $("sk-preview-img"), skSave = $("sk-save");
  var skIdx = 0, slTimer = null, skFileURL = null, skEditingId = null, skHover = false, skSaving = false, slPaused = false;
  var SLIDE_MS = 7000;
  var skFileOK = /^image\/(jpe?g|png|webp)$/i;
  var SK_SHRINK_OVER = 512 * 1024;             // WebP di atas 0.5 MB ikut dikecilkan
  var skFileMax = 8 * 1024 * 1024;             // batas kirim ke server: 8 MB
  var SK_WEBP_Q = 0.80;                        // mutu WebP: 0.80 (ringan, tetap tajam)

  /* Semua unggahan JPG/JPEG/PNG otomatis diubah ke WebP lewat browser:
     sisi terpanjang dipotong maks 1600 px, mutu 0,80. Foto WebP yang besar
     juga dikecilkan. Hasilnya slider jauh lebih ringan saat dimuat. */
  function shrinkImage(file){
    return new Promise(function(resolve){
      if(!file || !window.URL || !document.createElement("canvas").toBlob) return resolve(file);
      var isWebp = file.type === "image/webp";
      if(isWebp && file.size <= SK_SHRINK_OVER) return resolve(file);
      var url = URL.createObjectURL(file);
      var img = new Image();
      img.onload = function(){
        try{
          var max = 1600, w = img.naturalWidth, h = img.naturalHeight;
          var k = Math.min(1, max / Math.max(w, h));
          var c = document.createElement("canvas");
          c.width = Math.round(w * k); c.height = Math.round(h * k);
          var g = c.getContext("2d");
          g.fillStyle = "#fff"; g.fillRect(0, 0, c.width, c.height);
          g.drawImage(img, 0, 0, c.width, c.height);
          c.toBlob(function(b){
            URL.revokeObjectURL(url);
            if(!b || b.type !== "image/webp") return resolve(file);
            if(isWebp && b.size >= file.size) return resolve(file);
            var name = String(file.name || "foto").replace(/\.[^.]+$/, "") + ".webp";
            try{ resolve(new File([b], name, { type: "image/webp" })); }
            catch(e){ b.name = name; resolve(b); }
          }, "image/webp", SK_WEBP_Q);
        }catch(e){ URL.revokeObjectURL(url); resolve(file); }
      };
      img.onerror = function(){ URL.revokeObjectURL(url); resolve(file); };
      img.src = url;
    });
  }

  function slVisible(){
    return state2.sliders.filter(function(s){ return s.pub !== false; });
  }
  function loadSliders(){
    if(!apiAvailable || !window.LMS_API) return Promise.resolve(false);
    var req = window._apiUser && LMS_API.getAllSliders ? LMS_API.getAllSliders() : LMS_API.getSliders();
    return req.then(function(r){
      if(!r || !r.ok || !r.data || !Array.isArray(r.data.sliders)) return false;
      state2.sliders = r.data.sliders;
      writeCache(CACHE_SLIDERS, r.data.sliders);
      syncSliderUI();
      syncSkUI();
      return true;
    });
  }

  /* — pemutar di beranda — */
  /* tombol jeda: geser otomatis harus bisa dihentikan (WCAG 2.2.2) */
  function pauseBtnHTML(){
    return '<button type="button" id="slider-pause" class="slider-pause" aria-pressed="' + (slPaused ? "true" : "false") + '"' +
      ' aria-label="' + (slPaused ? "Putar slider" : "Jeda slider") + '">' + I(slPaused ? "play" : "pause") + '</button>';
  }
  function setSlide(i){
    var items = slVisible();
    if(!sliderStage || !items.length) return;
    skIdx = (i + items.length) % items.length;
    Array.prototype.forEach.call(sliderStage.children, function(fig, k){
      var on = k === skIdx;
      fig.classList.toggle("is-on", on);
      fig.setAttribute("aria-hidden", on ? "false" : "true");
    });
    if(sliderDots) Array.prototype.forEach.call(sliderDots.querySelectorAll("[data-sl]"), function(d, k){
      d.classList.toggle("is-on", k === skIdx);
      d.setAttribute("aria-pressed", k === skIdx ? "true" : "false");
    });
    if(sliderLive && items[skIdx]) sliderLive.textContent =
      "Foto " + (skIdx + 1) + " dari " + items.length + (items[skIdx].title ? " — " + items[skIdx].title : "");
  }
  function slTick(){
    slTimer = null;
    if(document.hidden || skHover || document.body.classList.contains("modal-open")) { armSlider(); return; }
    setSlide(skIdx + 1);
    armSlider();
  }
  function armSlider(){
    if(slTimer || reduce || slPaused || slVisible().length < 2) return;
    slTimer = setTimeout(slTick, SLIDE_MS);
  }
  function syncSliderUI(){
    if(!sliderStage) return;
    var items = slVisible();
    /* slider beranda selalu terlihat (menampung teks sambutan); tanpa foto
       ia berjaga dengan latar gradien dan menyembunyikan kontrol navigasi */
    if(sliderEl) sliderEl.classList.toggle("no-slides", !items.length);
    if(!items.length){ if(slTimer){ clearTimeout(slTimer); slTimer = null; } return; }
    sliderStage.innerHTML = items.map(function(s, i){
      return '<figure class="slider-slide' + (i === skIdx ? " is-on" : "") + '"' +
        (i === skIdx ? ' aria-hidden="false"' : ' aria-hidden="true"') + '>' +
        '<img src="' + esc(s.imageUrl) + '" alt="' + esc(s.title || "Foto kegiatan sekolah") + '"' +
        (i === 0 ? ' fetchpriority="high"' : ' loading="lazy"') +         ' decoding="async">' +
        "</figure>";
    }).join("");
    if(sliderDots) sliderDots.innerHTML = items.map(function(s, i){
      return '<button type="button" data-sl="' + i + '" class="' + (i === skIdx ? "is-on" : "") + '"' +
        ' aria-pressed="' + (i === skIdx ? "true" : "false") + '"' +
        ' aria-label="Foto ' + (i + 1) + (s.title ? ": " + esc(s.title) : "") + '"></button>';
    }).join("") + (items.length > 1 && !reduce ? pauseBtnHTML() : "");
    if(sliderDots) Array.prototype.forEach.call(sliderDots.querySelectorAll("[data-sl]"), function(d, k){
      d.tabIndex = k === skIdx ? 0 : -1;
    });
    setSlide(Math.min(skIdx, items.length - 1));
    armSlider();
  }
  if(sliderStage){
    sliderPrev && sliderPrev.addEventListener("click", function(){ setSlide(skIdx - 1); armSlider(); });
    sliderNext && sliderNext.addEventListener("click", function(){ setSlide(skIdx + 1); armSlider(); });
    if(sliderDots) sliderDots.addEventListener("click", function(ev){
      if(ev.target.closest("#slider-pause")){
        slPaused = !slPaused;
        if(slPaused && slTimer){ clearTimeout(slTimer); slTimer = null; }
        ev.target.closest("#slider-pause").outerHTML = pauseBtnHTML();
        var pb = $("slider-pause"); if(pb) try{ pb.focus(); }catch(e){}
        armSlider();
        return;
      }
      var b = ev.target.closest("button[data-sl]");
      if(!b) return;
      setSlide(parseInt(b.dataset.sl, 10));
      armSlider();
    });
    if(finePointer && sliderEl){
      sliderEl.addEventListener("pointerenter", function(){ skHover = true; });
      sliderEl.addEventListener("pointerleave", function(){ skHover = false; });
    }
    /* geser sentuh/pointer: kiri-kanan ganti foto, atas-bawah biarkan scroll */
    var swX = null, swY = null;
    sliderStage.addEventListener("pointerdown", function(ev){
      if(ev.pointerType === "mouse" && ev.button !== 0) return;
      swX = ev.clientX; swY = ev.clientY;
    });
    sliderStage.addEventListener("pointerup", function(ev){
      if(swX === null) return;
      var dx = ev.clientX - swX, dy = ev.clientY - swY;
      swX = swY = null;
      if(Math.abs(dx) < 40 || Math.abs(dx) <= Math.abs(dy)) return;
      setSlide(skIdx + (dx < 0 ? 1 : -1));
      armSlider();
    });
    document.addEventListener("keydown", function(ev){
      var open = document.querySelector(".sheet-wrap:not([hidden])");
      if(open || ev.metaKey || ev.ctrlKey || ev.altKey) return;
      if(!sliderEl || sliderEl.hidden) return;
      if(ev.target && (ev.target.tagName === "INPUT" || ev.target.tagName === "TEXTAREA" || ev.target.tagName === "SELECT")) return;
      var r = sliderEl && sliderEl.getBoundingClientRect();
      if(!r || r.bottom < 0 || r.top > (window.innerHeight || 0)) return;
      if(ev.key === "ArrowLeft"){ setSlide(skIdx - 1); armSlider(); ev.preventDefault(); }
      else if(ev.key === "ArrowRight"){ setSlide(skIdx + 1); armSlider(); ev.preventDefault(); }
    });
    document.addEventListener("visibilitychange", function(){ if(!document.hidden) armSlider(); });
    armSlider();
  }

  /* — kelola: daftar & formulir foto — */
  function resetSkForm(){
    skEditingId = null;
    if(skInput) skInput.value = "";
    if(skTitle) skTitle.value = "";
    if(skPub) skPub.checked = true;
    if(skPreview){ skPreview.hidden = true; skPreviewImg.removeAttribute("src"); }
    if(skErr) skErr.hidden = true;
    if(skFileURL){ URL.revokeObjectURL(skFileURL); skFileURL = null; }
    var t = $("sk-form-title"), sub = $("sk-form-sub");
    if(t) t.textContent = "Tambah Foto";
    if(sub) sub.textContent = "Unggah foto kegiatan yang akan berputar di beranda (JPG/PNG/WebP, maks 8\u00A0MB). Foto JPG/PNG otomatis diubah ke WebP agar ringan.";
    if(skForm) skForm.hidden = true;
  }
  function setSkSaving(on, editing){
    skSaving = !!on;
    if(skSave){
      skSave.disabled = skSaving;
      skSave.setAttribute("aria-busy", skSaving ? "true" : "false");
      skSave.textContent = skSaving ? "Menyimpan…" : (editing ? "Simpan perubahan" : "Simpan Foto");
    }
    var cancel = $("sk-cancel");
    if(cancel) cancel.disabled = skSaving;
  }
  function syncSkUI(){
    var items = state2.sliders;
    if($("sk-count")) $("sk-count").textContent =
      items.length + " foto · " + slVisible().length + " tampil di beranda";
    if(!skList) return;
    skList.innerHTML = items.map(function(s, i){
      var off = s.pub === false;
      return '<div class="k-row sk-row" data-id="' + esc(s.id) + '" data-i="' + i + '" style="--i:' + i + '">' +
        '<span class="sk-thumb"><img src="' + esc(s.imageUrl) + '" alt="" loading="lazy" decoding="async">' +
        (off ? '<i class="sk-off-ic" title="Tidak tampil di beranda" aria-hidden="true">' + I("eye-off") + "</i>" : "") + "</span>" +
        '<span class="k-info"><b>' + esc(s.title || "Tanpa judul") + "</b>" +
        "<small>" + (off ? "arsip, tidak tampil" : "tampil di beranda") + " · urutan " + (i + 1) + "</small></span>" +
        '<span class="k-actions">' +
        '<button type="button" class="btn ghost k-updown" data-act="up" title="Naikkan urutan" aria-label="Naikkan urutan foto" ' + (i === 0 ? "disabled" : "") + '><span aria-hidden="true">' + I("chevron-up") + "</span></button>" +
        '<button type="button" class="btn ghost k-updown" data-act="down" title="Turunkan urutan" aria-label="Turunkan urutan foto" ' + (i === items.length - 1 ? "disabled" : "") + '><span aria-hidden="true">' + I("chevron-down") + "</span></button>" +
        '<button type="button" class="btn ghost" data-act="edit">Ubah</button>' +
        '<button type="button" class="btn danger" data-act="del">Hapus</button>' +
        "</span></div>";
    }).join("") || '<p class="p-empty">Belum ada foto slider. Tambahkan foto pertama untuk memunculkan slider di beranda.</p>';
  }
  function reorderSliders(){
    var arr = state2.sliders;
    arr.forEach(function(s, k){ s.sortOrder = k; });
    syncSliderUI();
    syncSkUI();
    Promise.all(arr.map(function(s, k){
      return LMS_API.updateSlider(s.id, { sortOrder: String(k) });
    })).then(function(rs){
      var bad = rs && rs.some(function(r){ return !(r && r.ok); });
      if(bad){ toast(apiErrMsg(rs.filter(function(r){ return !(r && r.ok); })[0], "Gagal menyimpan urutan di server."), "err"); loadSliders(); }
    });
  }
  var skAdd = $("sk-add");
  var skAddHead = $("sk-add-head");
  var openSkForm = function(){
    resetSkForm();
    if(skForm) skForm.hidden = false;
    var n = $("sk-input");
    if(n) try{ n.focus(); }catch(e){}
  };
  if(skAdd) skAdd.addEventListener("click", openSkForm);
  if(skAddHead) skAddHead.addEventListener("click", openSkForm);
  var skCancel = $("sk-cancel");
  if(skCancel) skCancel.addEventListener("click", resetSkForm);
  if(skInput) skInput.addEventListener("change", function(){
    var f = this.files && this.files[0];
    var nameEl = $("sk-file-name");
    if(nameEl) nameEl.textContent = f ? f.name : "Belum ada berkas dipilih";
    if(skPreview) skPreview.hidden = !f;
    if(!f) return;
    if(skFileURL){ URL.revokeObjectURL(skFileURL); skFileURL = null; }
    try{ skFileURL = URL.createObjectURL(f); }catch(e){}
    if(skPreviewImg && skFileURL) skPreviewImg.src = skFileURL;
  });
  if(skList) skList.addEventListener("click", function(ev){
    var b = ev.target.closest("button[data-act]");
    if(!b) return;
    var row = b.closest(".sk-row");
    var i = row && parseInt(row.dataset.i, 10);
    var arr = state2.sliders;
    if(isNaN(i) || !arr[i]) return;
    var item = arr[i];
    if(b.dataset.act === "up" || b.dataset.act === "down"){
      var j = b.dataset.act === "up" ? i - 1 : i + 1;
      if(j < 0 || j >= arr.length) return;
      var tmp = arr[i]; arr[i] = arr[j]; arr[j] = tmp;
      reorderSliders();
      return;
    }
    if(b.dataset.act === "del"){
      if(!confirm("Hapus foto " + (item.title ? "\u201C" + item.title + "\u201D" : "ini") + " dari slider beranda?")) return;
      var finishDel = function(){
        var idx = state2.sliders.indexOf(item);
        if(idx >= 0){ state2.sliders.splice(idx, 1); }
        syncSliderUI();
        syncSkUI();
        toast("Foto dihapus dari slider.");
      };
      if(!reduce && row){
        row.classList.add("is-out");
        setTimeout(finishDel, 180);
      }else{
        finishDel();
      }
      LMS_API.deleteSlider(item.id).then(function(r){
        if(!(r && r.ok)){
          loadSliders();
          toast(apiErrMsg(r, "Gagal menghapus di server."), "err");
        }
      });
      return;
    }
    if(b.dataset.act === "edit"){
      resetSkForm();
      skEditingId = item.id;
      var t = $("sk-form-title"), sub = $("sk-form-sub");
      if(t) t.textContent = "Ubah Foto";
      if(sub) sub.textContent = "Biarkan berkas kosong bila ingin mempertahankan foto lama.";
      if(skTitle) skTitle.value = item.title || "";
      if(skPub) skPub.checked = item.pub !== false;
      if(/^(\/api\/|https:\/\/)/.test(item.imageUrl || "")){
        if(skPreviewImg) skPreviewImg.src = item.imageUrl;
        if(skPreview) skPreview.hidden = false;
      }
      if(skForm) skForm.hidden = false;
      var n = $("sk-title");
      if(n) try{ n.focus(); }catch(e){}
    }
  });
  if(skForm) skForm.addEventListener("submit", function(ev){
    ev.preventDefault();
    if(skSaving) return;
    setSkSaving(true, !!skEditingId);
    var wasEditing = !!skEditingId;
    function fail(msg){
      setSkSaving(false, wasEditing);
      if(!skErr) return;
      skErr.textContent = msg;
      skErr.hidden = false;
    }
    var f = skInput && skInput.files && skInput.files[0] || null;
    var title = ((skTitle && skTitle.value) || "").trim();
    var pub = skPub ? skPub.checked : true;
    if(!apiAvailable || !window.LMS_API) return fail(backendErr());
    if(f && !skFileOK.test(f.type)) return fail("Jenis berkas harus JPG, PNG, atau WebP.");
    if(f && f.size > skFileMax) return fail("Foto terlalu besar. Ukuran paling besar 8 MB.");
    if(!f){
      if(!wasEditing) return fail("Pilih berkas foto dari perangkat terlebih dahulu.");
    }
    var fields = { title: title, pub: String(pub) };
    var editId = skEditingId;
    var apiReq = shrinkImage(f).then(function(img){
      return wasEditing ? LMS_API.updateSlider(editId, fields, img) : LMS_API.createSlider(fields, img);
    });
    apiReq.then(function(r){
      setSkSaving(false, wasEditing);
      if(r && r.ok){
        resetSkForm();
        syncSkUI();
        toast(wasEditing ? "Perubahan foto disimpan." : "Foto ditambahkan ke slider.");
        loadSliders();
      }else{
        fail(apiErrMsg(r, "Gagal menyimpan foto ke server."));
      }
    });
  });

  /* ---------- pantau ---------- */
  var pantauFilter = "all";
  var pantauSeg = $("pantau-seg"), pantauThumb = $("pantau-thumb");
  var PANTAU_ORDER = ["all", "X", "XI", "XII"];
  function syncPantauUI(){
    var idx = Math.max(0, PANTAU_ORDER.indexOf(pantauFilter));
    if(pantauThumb) pantauThumb.style.setProperty("--seg-i", idx);
    if(pantauSeg) pantauSeg.querySelectorAll("button").forEach(function(b){
      var on = b.dataset.k === pantauFilter;
      b.setAttribute("aria-checked", on ? "true" : "false");
      b.tabIndex = on ? 0 : -1;
    });
  }
  if(pantauSeg){
    pantauSeg.addEventListener("click", function(ev){
      var b = ev.target.closest("button[data-k]");
      if(!b) return;
      pantauFilter = b.dataset.k;
      syncPantauUI();
      renderPantau();
    });
    pantauSeg.addEventListener("keydown", function(ev){
      if(ev.key !== "ArrowLeft" && ev.key !== "ArrowRight") return;
      var i = PANTAU_ORDER.indexOf(pantauFilter);
      i = ev.key === "ArrowLeft" ? (i + PANTAU_ORDER.length - 1) % PANTAU_ORDER.length
        : (i + 1) % PANTAU_ORDER.length;
      pantauFilter = PANTAU_ORDER[i];
      syncPantauUI();
      renderPantau();
      ev.preventDefault();
    });
  }
  var pantauDrive = $("pantau-drive");
  if(pantauDrive) pantauDrive.href = DRIVE;

  function pantauClasses(){
    return pantauFilter === "all" ? CLASSES : [pantauFilter];
  }
  function pantauRows(keys){
    var rows = [];
    keys.forEach(function(k){
      (state.entries[k] || []).forEach(function(e){
        rows.push({ klass: k, entry: e, info: progInfo(e) });
      });
    });
    return rows;
  }
  function pantauStats(rows){
    var open = 0, sum = 0, done = 0, modules = 0;
    rows.forEach(function(r){
      if(!r.info) return;
      open++;
      sum += r.info.pct;
      if(r.info.pct >= 100) done++;
      if(r.info.d) modules += r.info.d;
    });
    return {
      total: rows.length, open: open, done: done, modules: modules,
      avg: open ? Math.round(sum / open) : null
    };
  }
  function pantauFocus(rows){
    var active = [], fresh = [];
    rows.forEach(function(r){
      if(!r.info) fresh.push(r);
      else if(r.info.pct < 100) active.push(r);
    });
    if(active.length){
      active.sort(function(a, b){
        return b.info.pct - a.info.pct || (b.info.d || 0) - (a.info.d || 0);
      });
      return { row: active[0], label: active[0].info.pct > 0 ? "Lanjutkan" : "Mulai" };
    }
    if(fresh.length) return { row: fresh[0], label: "Mulai" };
    return null;
  }
  function moduleLabel(info){
    if(!info) return "0 modul";
    var d = info.d == null ? 0 : info.d;
    if(info.t) return d + " dari " + info.t + " modul";
    return "progres " + info.pct + "%";
  }

  function renderPantau(){
    var sumEl = $("pantau-summary");
    var body = $("pantau-body");
    var keys = pantauClasses();
    var rows = pantauRows(keys);
    var s = pantauStats(rows);
    var scope = pantauFilter === "all" ? "Semua kelas" : "Kelas " + pantauFilter;
    if(sumEl){
      var avg = s.avg === null ? 0 : s.avg;
      var focus = pantauFocus(rows);
      var focusHTML = "";
      if(focus){
        var fe = focus.row.entry;
        var ext = /^https?:\/\//i.test(fe.file || "");
        focusHTML = '<a class="p-next" href="' + esc(entryHref(fe)) + '" style="--c:' + esc(fe.color || "#0d9488") + '"' +
          (ext ? ' target="_blank" rel="noopener noreferrer"' : "") + '>' +
          '<span class="p-next-tile" aria-hidden="true">' + I(fe.icon || "book") + "</span>" +
          '<span class="p-next-txt"><span class="p-kicker">Fokus belajar</span>' +
          "<b>" + esc(fe.name || "Tanpa nama") + "</b><small>" + moduleLabel(focus.row.info) + "</small></span>" +
          '<span class="p-next-go">' + focus.label + I(ext ? "external-link" : "chevron-right") + "</span></a>";
      }else if(!s.total){
        focusHTML = '<div class="p-next is-done"><span class="p-next-tile" aria-hidden="true">' + I("flag") + "</span>" +
          '<span class="p-next-txt"><span class="p-kicker">Fokus belajar</span>' +
          "<b>Belum ada LMS</b><small>Tambahkan LMS untuk mulai memantau.</small></span></div>";
      }else{
        focusHTML = '<div class="p-next is-done"><span class="p-next-tile" aria-hidden="true">' + I("check-circle") + "</span>" +
          '<span class="p-next-txt"><span class="p-kicker">Fokus belajar</span>' +
          "<b>Semua sudah tuntas</b><small>Tidak ada yang tertinggal. Kerja bagus.</small></span></div>";
      }
      sumEl.innerHTML =
        '<div class="p-ring" style="--p:' + (avg / 100) + '" role="img" aria-label="Rata-rata progres ' +
          (s.avg === null ? "belum ada" : s.avg + " persen") + '">' +
          '<svg viewBox="0 0 100 100" aria-hidden="true">' +
            '<circle class="pr-track" cx="50" cy="50" r="42"></circle>' +
            '<circle class="pr-val" cx="50" cy="50" r="42"></circle>' +
          "</svg>" +
          '<span class="p-ring-mid"><b>' + (s.avg === null ? "—" : s.avg + "%") + "</b><small>rerata</small></span>" +
        "</div>" +
        '<div class="p-hero-side">' +
          '<p class="p-kicker">' + scope + " · " + s.total + " LMS</p>" +
          '<div class="p-metrics">' +
            '<div class="p-metric"><b>' + s.modules + '</b><span>modul tuntas</span></div>' +
            '<div class="p-metric"><b>' + s.open + '<i>/' + s.total + '</i></b><span>LMS dibuka</span></div>' +
          "</div>" +
        "</div>" +
        focusHTML;
      var ringVal = sumEl.querySelector(".p-ring-mid b");
      if(ringVal){
        if(s.avg === null) ringVal.textContent = "—";
        else countUp(ringVal, s.avg, "%");
      }
    }
    if(!body) return;
    if(!rows.length){
      body.innerHTML = '<p class="p-empty">Belum ada LMS terbit untuk filter ini.</p>';
      return;
    }
    var html = "";
    keys.forEach(function(k){
      var list = (state.entries[k] || []);
      if(!list.length){
        html += '<div class="p-section"><h3>Kelas ' + k + ' <span class="cnt">0</span></h3>' +
          '<p class="p-empty">Belum ada LMS terbit.</p></div>';
        return;
      }
      html += '<div class="p-section"><h3>Kelas ' + k + ' <span class="cnt">' + list.length + '</span></h3><div class="p-list">';
      list.forEach(function(e, i){
        var info = progInfo(e);
        var ext = /^https?:\/\//i.test(e.file || "");
        var d = info && info.d != null ? info.d : 0;
        var t = info && info.t != null ? info.t : 0;
        html += '<a class="p-item" href="' + esc(entryHref(e)) + '" style="--c:' + esc(e.color || "#0d9488") +
          ";--p:" + (info ? info.pct / 100 : 0) + ";--i:" + i + '"' +
          (ext ? ' target="_blank" rel="noopener noreferrer"' : "") + '>' +
          '<span class="p-item-tile" aria-hidden="true">' + I(e.icon || "book") + "</span>" +
          '<span class="p-item-main">' +
            '<span class="p-item-name">' + esc(e.name || "—") + "</span>" +
            (e.teacher ? '<span class="p-item-sub">' + esc(e.teacher) + "</span>" : "") +
            '<span class="p-item-bar" aria-hidden="true"><i></i></span>' +
          "</span>" +
          '<span class="p-item-score"><b>' + (info ? info.pct + "%" : "—") + "</b><small>" +
            (info ? (t ? d + "/" + t : "—") : "0 modul") + "</small></span>" +
          '<span class="p-item-go" aria-hidden="true">' + I(ext ? "external-link" : "chevron-right") + "</span>" +
        "</a>";
      });
      html += "</div></div>";
    });
    body.innerHTML = html;
  }
  var pantauCsv = $("pantau-csv");
  if(pantauCsv) pantauCsv.addEventListener("click", function(){
    var keys = pantauClasses();
    var rows = [["Kelas","Mapel","Guru","Tautan","Modul selesai","Total modul","Progres (%)"]];
    keys.forEach(function(k){
      (state.entries[k] || []).forEach(function(e){
        var info = progInfo(e);
        rows.push([
          k, e.name || "", e.teacher || "", e.file || "",
          info && info.d != null ? info.d : 0,
          info && info.t != null ? info.t : 0,
          info ? info.pct : 0
        ]);
      });
    });
    var csv = rows.map(function(r){
      return r.map(function(c){ return '"' + String(c).replace(/"/g, '""') + '"'; }).join(",");
    }).join("\n");
    var suffix = pantauFilter === "all" ? "semua-kelas" : "kelas-" + pantauFilter.toLowerCase();
    downloadBlob("pantau-progres-" + suffix + ".csv", csv, "text/csv;charset=utf-8");
    toast("CSV progres diunduh.");
  });

  function downloadBlob(filename, text, mime){
    var blob = new Blob(["﻿" + text], { type: mime || "application/octet-stream" });
    var a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = filename;
    document.body.appendChild(a);
    a.click();
    setTimeout(function(){ URL.revokeObjectURL(a.href); a.remove(); }, 0);
  }

  /* ---------- gulir: bayangan header + kembali ke atas ---------- */
  var navEl = document.querySelector(".nav");
  var toTop = $("to-top");
  var toTopOn = false;
  function syncScrollUI(){
    var y = window.pageYOffset || document.documentElement.scrollTop || 0;
    if(navEl) navEl.classList.toggle("is-scrolled", y > 6);
    if(!toTop) return;
    var on = y > 520;
    if(on === toTopOn) return;
    toTopOn = on;
    toTop.classList.toggle("is-on", on);
    toTop.setAttribute("aria-hidden", on ? "false" : "true");
    toTop.tabIndex = on ? 0 : -1;
  }
  var scrollTick = false;
  window.addEventListener("scroll", function(){
    if(scrollTick) return;
    scrollTick = true;
    requestAnimationFrame(function(){ scrollTick = false; syncScrollUI(); });
  }, { passive: true });
  if(toTop) toTop.addEventListener("click", function(){
    window.scrollTo({ top: 0, behavior: reduce ? "auto" : "smooth" });
  });

  /* ---------- init ---------- */
  /* Tampilkan salinan terakhir dari perangkat lebih dulu supaya kartu LMS dan
     slider langsung terlihat saat refresh; data server memperbarui setelahnya. */
  if(window.LMS_API){
    var cachedEntries = readCache(CACHE_ENTRIES);
    if(Array.isArray(cachedEntries) && cachedEntries.length) applyServerEntries(cachedEntries, true);
    var cachedSliders = readCache(CACHE_SLIDERS);
    if(Array.isArray(cachedSliders)){
      state2.sliders = cachedSliders;
      syncSliderUI();
      syncSkUI();
    }
  }
  syncClassUI();
  syncPhaseUI();
  syncPantauUI();
  renderPantau();
  syncAuthUI();
  syncLoginUI();
  syncKelolaUI();
  render();
  syncScrollUI();
})();
