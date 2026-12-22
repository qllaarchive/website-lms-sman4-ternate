"""Rangka LMS PAI Kelas XI/XII; dipakai pendais-xi/meta.py dan pendais-xii/meta.py."""
# Berkas PAI Kelas X dipertahankan apa adanya; rangka jenjang diambil dari PJOK yang sudah memakai fitur terbaru (sama-sama 3 JP).
BASE = "pjok"
BASE_SUB = [
 # ayat berhuruf Arab memakai gaya .ar yang sama dengan PAI Kelas X
 ('const mdl = t=>esc(t).replace(/⟦([^⟧]+)⟧/g,\'<span class="ar" lang="ar" dir="rtl">$1</span>\').replace(/\\*(.+?)\\*/g,"<b>$1</b>");', 'const mdl = t=>esc(t).replace(/[\\u0600-\\u06FF][\\u0600-\\u06FF\\s…]*[\\u0600-\\u06FF]/g,\'<span class="ar" lang="ar" dir="rtl">$&</span>\').replace(/⟦([^⟧]+)⟧/g,\'<span class="ar" lang="ar" dir="rtl">$1</span>\').replace(/\\*(.+?)\\*/g,"<b>$1</b>");'),
 ("<title>LMS PJOK", '<style>\n.ar{display:block;direction:rtl;text-align:right;font-family:"Amiri Quran","Scheherazade New","Traditional Arabic",serif;font-size:1.65em;line-height:2.3;margin:.35em 0;color:var(--ink);font-style:normal;font-weight:400}\n.ex .ar{font-size:1.45em}\n</style>\n<title>LMS PAI'),
 ('“Bergerak Aktif, Hidup Sehat” 💪', '“Berilmu, Beramal, Berakhlak” 🌙'),
 ('Sama-sama! Ayo bergerak minimal 60 menit hari ini. 💪', 'Sama-sama! Semoga ilmunya berkah dan mudah diamalkan. Barakallahu fiik. 🌙'),
 ('Mengaitkan kasus dengan teknik gerak, prinsip latihan, dan data', 'Mengaitkan kasus dengan dalil dan nilai Islam'),
 ('<a class="card pad" href="https://www.who.int/news-room/fact-sheets/detail/physical-activity" target="_blank" rel="noopener" style="text-decoration:none;color:var(--ink)"><b>WHO – Aktivitas Fisik</b><p class="small muted">Anjuran aktivitas fisik untuk anak dan remaja dari Organisasi Kesehatan Dunia.</p></a>', '<a class="card pad" href="https://quran.kemenag.go.id" target="_blank" rel="noopener" style="text-decoration:none;color:var(--ink)"><b>Qur’an Kemenag</b><p class="small muted">Mushaf, terjemahan, dan tafsir resmi Kementerian Agama RI.</p></a>'),
 ('<a class="card pad" href="https://ayosehat.kemkes.go.id" target="_blank" rel="noopener" style="text-decoration:none;color:var(--ink)"><b>Ayo Sehat Kemenkes</b><p class="small muted">Informasi kesehatan remaja, gizi, dan bahaya rokok dari Kementerian Kesehatan.</p></a>', '<a class="card pad" href="https://www.bwi.go.id" target="_blank" rel="noopener" style="text-decoration:none;color:var(--ink)"><b>Badan Wakaf Indonesia</b><p class="small muted">Informasi wakaf, wakaf uang, dan contoh wakaf produktif.</p></a>'),
 ('<a class="card pad" href="https://bnn.go.id" target="_blank" rel="noopener" style="text-decoration:none;color:var(--ink)"><b>BNN</b><p class="small muted">Informasi pencegahan dan layanan rehabilitasi narkoba dari Badan Narkotika Nasional.</p></a>', '<a class="card pad" href="https://www.ojk.go.id/id/kanal/syariah" target="_blank" rel="noopener" style="text-decoration:none;color:var(--ink)"><b>OJK Syariah</b><p class="small muted">Informasi resmi tentang perbankan dan keuangan syariah di Indonesia.</p></a>'),
 ("Selamat datang di kelas PJOK. Dari lapangan futsal sampai pantai Ternate: pelajari teknik, coba Lab Maya, dan jadilah remaja yang bugar dan sportif!",
  "Selamat datang di kelas Pendidikan Agama Islam dan Budi Pekerti. Pahami, amalkan, dan renungkan: jelajahi materi dan raih tujuan belajarmu!"),
 ('role:"Guru PJOK"', 'role:"Guru Pendidikan Agama Islam"'),
 ('font-family:"Nunito",system-ui', 'font-family:"Nunito","Scheherazade New",system-ui'),
 ("Kelompok memahami teknik, aturan, dan prinsip kebugaran yang terkait dengan kasus", "Kelompok memahami ajaran Islam yang terkait dengan kasus"),
 ("Panduan Mata Pelajaran Pendidikan Jasmani, Olahraga, dan Kesehatan (BSKAP, 2025)", "Capaian Pembelajaran PAI dan Budi Pekerti (BSKAP 046/2025)"),
 ("glosariumku-pjok", "glosariumku-pai"), ('"pjok"', '"pai"'), ('"pjk"', '"pai"'), ("_pjk_v1", "_pai_v1"), ("PJOK", "PAI"), ("pjok", "PAI"),
]
BASE_KEEP = ["CALENDAR", "DIAG", "FLOWC", "WHACK_STRONG", "WHACK_WEAK", "CAMP", "CHART_CATS"]
