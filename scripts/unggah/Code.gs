/* UNGGAH PROYEK LMS · SMA Negeri 4 Kota Ternate · Dibuat oleh Ibu Dewi Sartika H. Bau
   Menerima video, dokumen, dan foto proyek siswa dari halaman LMS, lalu menyimpannya di Google Drive Ibu:
   Proyek Siswa LMS SMAN 4 / Mata pelajaran / Kelas / Unit.

   Izinnya hanya untuk file yang dibuat skrip ini (drive.file); isi Drive yang lain tidak bisa dibaca.

   Cara pasang:
   1. Setelan project → centang tampilkan "appsscript.json" → isi dengan scripts/unggah/appsscript.json.
   2. Pilih fungsi cekPemasangan di bagian atas → Jalankan → setujui izin. Tunggu tulisan "SIAP".
   3. Terapkan → Deployment baru → Aplikasi web. Jalankan sebagai: Saya. Yang memiliki akses: Siapa saja. → Terapkan.
   4. Salin URL Aplikasi web (berakhiran /exec). */

const FOLDER_UTAMA = 'Proyek Siswa LMS SMAN 4';
const MB = 1024 * 1024;
const POTONG = 2 * MB;                 // ukuran satu kiriman; harus kelipatan 256 KB
const BATAS_HARIAN = 5 * 1024 * MB;    // jumlah semua unggahan per hari
const BATAS_SISWA = 15;                // file per siswa per 6 jam
const JENIS = [
  {maks: 50 * MB, ext: {mp4: 'video/mp4', m4v: 'video/mp4', mov: 'video/quicktime', webm: 'video/webm', '3gp': 'video/3gpp', mkv: 'video/x-matroska'}},
  {maks: 20 * MB, ext: {pdf: 'application/pdf', doc: 'application/msword', docx: 'application/vnd.openxmlformats-officedocument.wordprocessingml.document',
    ppt: 'application/vnd.ms-powerpoint', pptx: 'application/vnd.openxmlformats-officedocument.presentationml.presentation',
    xls: 'application/vnd.ms-excel', xlsx: 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'}},
  {maks: 20 * MB, ext: {jpg: 'image/jpeg', jpeg: 'image/jpeg', png: 'image/png', webp: 'image/webp', heic: 'image/heic'}}
];
const MAPEL = {bindo: 'Bahasa Indonesia', bing: 'Bahasa Inggris', bio: 'Biologi', eko: 'Ekonomi', fis: 'Fisika', geo: 'Geografi', inf: 'Informatika', kim: 'Kimia',
  kka: 'Koding dan KA', mtk: 'Matematika', pai: 'Pendidikan Agama Islam', pjok: 'PJOK', pkn: 'Pendidikan Pancasila', prk: 'Prakarya', sej: 'Sejarah', sos: 'Sosiologi', uji: 'Uji pemasangan'};
const API = 'https://www.googleapis.com/upload/drive/v3/files?uploadType=resumable&supportsAllDrives=true&fields=id';

function doGet() { return json_({ok: true, layanan: 'Unggah Proyek LMS'}); }

function doPost(e) {
  try {
    const p = JSON.parse(e.postData.contents);
    return json_(p.aksi === 'mulai' ? mulai_(p) : p.aksi === 'potong' ? potong_(p) : tolak_('aksi'));
  } catch (x) { console.error(x && x.stack || x); return json_(tolak_('server')); }
}

function json_(o) { return ContentService.createTextOutput(JSON.stringify(o)).setMimeType(ContentService.MimeType.JSON); }
function tolak_(kode) { return {ok: false, error: kode}; }
function bersih_(v, n) { return String(v == null ? '' : v).replace(/[\\\/:*?"<>|\u0000-\u001f]+/g, ' ').replace(/\s+/g, ' ').trim().slice(0, n); }

/* Memeriksa data siswa dan file, menyiapkan folder, lalu membuka sesi unggah di Google Drive.
   shortcut: nama siswa tidak dicocokkan ke daftar kelas; penyalahgunaan dibatasi jenis file, ukuran, dan kuota. Cocokkan ke daftar bila ada kiriman iseng. */
function mulai_(p) {
  const nama = bersih_(p.nama, 80), kelas = String(p.kelas || '').toUpperCase(), absen = String(p.absen || '').replace(/\D/g, '').slice(0, 2);
  const km = String(p.mapel || '').split('-')[0], mapel = Object.keys(MAPEL).includes(km) && MAPEL[km], unit = parseInt(p.unit, 10);
  if (nama.length < 3 || !/^(X|XI|XII)-\d{1,2}$/.test(kelas) || !mapel || !(unit > 0 && unit < 30)) return tolak_('profil');
  const ext = (String(p.file || '').match(/\.([a-z0-9]{2,5})$/i) || [])[1], jenis = JENIS.find(j => j.ext[String(ext).toLowerCase()]);
  if (!jenis) return tolak_('jenis');
  const ukuran = Number(p.ukuran);
  if (!(Number.isInteger(ukuran) && ukuran > 0)) return tolak_('kosong');
  if (ukuran > jenis.maks) return tolak_('besar');

  const lock = LockService.getScriptLock(); lock.waitLock(25000);
  let folder;
  try {
    const cache = CacheService.getScriptCache(), prop = PropertiesService.getScriptProperties();
    const ks = 's' + Utilities.base64EncodeWebSafe(kelas + '|' + absen + '|' + nama.toLowerCase()).slice(0, 200), pakai = Number(cache.get(ks)) || 0;
    if (pakai >= BATAS_SISWA) return tolak_('kuota');
    const hari = Utilities.formatDate(new Date(), 'Asia/Jayapura', 'yyyy-MM-dd'), h = JSON.parse(prop.getProperty('harian') || '{}');
    const total = (h.hari === hari ? h.total : 0) + ukuran;
    if (total > BATAS_HARIAN) return tolak_('penuh');
    folder = folder_([FOLDER_UTAMA, mapel, 'Kelas ' + kelas, 'Unit ' + unit]);
    cache.put(ks, String(pakai + 1), 21600); prop.setProperty('harian', JSON.stringify({hari: hari, total: total}));
  } finally { lock.releaseLock(); }

  const e = ext.toLowerCase(), mime = jenis.ext[e], waktu = Utilities.formatDate(new Date(), 'Asia/Jayapura', 'yyyy-MM-dd HH.mm.ss');
  const r = UrlFetchApp.fetch(API, {method: 'post', contentType: 'application/json; charset=UTF-8', muteHttpExceptions: true,
    headers: {Authorization: 'Bearer ' + ScriptApp.getOAuthToken(), 'X-Upload-Content-Type': mime, 'X-Upload-Content-Length': String(ukuran)},
    payload: JSON.stringify({name: [absen && ('0' + absen).slice(-2), nama, waktu].filter(Boolean).join(' _ ') + '.' + e, parents: [folder], mimeType: mime,
      description: [bersih_(p.aktivitas, 200), p.anggota && 'Anggota: ' + bersih_(p.anggota, 400), p.catatan && 'Catatan: ' + bersih_(p.catatan, 400), 'File asli: ' + bersih_(p.file, 150)].filter(Boolean).join('\n')})});
  if (r.getResponseCode() !== 200) throw new Error('Drive ' + r.getResponseCode() + ' ' + r.getContentText().slice(0, 300));
  const id = Utilities.getUuid();
  CacheService.getScriptCache().put('u' + id, JSON.stringify({url: header_(r, 'location'), ukuran: ukuran}), 21600);
  return {ok: true, id: id, potong: POTONG};
}

/* Meneruskan satu potongan. Jawaban: {lanjut: posisi berikutnya} atau {selesai, link}. Aman diulang bila sinyal putus. */
function potong_(p) {
  const cache = CacheService.getScriptCache(), kunci = 'u' + String(p.id || ''), s = JSON.parse(cache.get(kunci) || 'null');
  if (!s) return tolak_('sesi');
  if (s.link) return {ok: true, selesai: true, link: s.link};
  const data = Utilities.base64Decode(String(p.data || '')), awal = Number(p.awal), akhir = awal + data.length;
  if (!(Number.isInteger(awal) && awal >= 0 && data.length > 0 && akhir <= s.ukuran && (akhir === s.ukuran || data.length % 262144 === 0))) return tolak_('potongan');
  let r = kirim_(s.url, 'bytes ' + awal + '-' + (akhir - 1) + '/' + s.ukuran, data), k = r.getResponseCode();
  if (k !== 200 && k !== 201 && k !== 308) { r = kirim_(s.url, 'bytes */' + s.ukuran, ''); k = r.getResponseCode(); }   // tanya Drive: sudah sampai mana?
  if (k === 308) { const m = String(header_(r, 'range') || '').match(/-(\d+)$/); return {ok: true, lanjut: m ? Number(m[1]) + 1 : 0}; }
  if (k !== 200 && k !== 201) throw new Error('Drive ' + k + ' ' + r.getContentText().slice(0, 300));
  s.link = 'https://drive.google.com/file/d/' + JSON.parse(r.getContentText()).id + '/view';
  cache.put(kunci, JSON.stringify(s), 21600);
  return {ok: true, selesai: true, link: s.link};
}

function kirim_(url, rentang, isi) {
  return UrlFetchApp.fetch(url, {method: 'put', contentType: 'application/octet-stream', headers: {'Content-Range': rentang}, payload: isi, muteHttpExceptions: true, followRedirects: false});
}
function header_(r, nama) { const h = r.getAllHeaders(), k = Object.keys(h).find(x => x.toLowerCase() === nama); return k && h[k]; }

function folder_(jalur) {
  const cache = CacheService.getScriptCache(), kunci = 'f' + jalur.join('/'), ada = cache.get(kunci);
  if (ada) return ada;
  let induk = null;
  jalur.forEach(function (nama) {
    const q = "name='" + nama.replace(/'/g, "\\'") + "' and mimeType='application/vnd.google-apps.folder' and trashed=false" + (induk ? " and '" + induk + "' in parents" : '');
    const ada = drive_('get', '?fields=files(id)&q=' + encodeURIComponent(q)).files[0];
    induk = (ada || drive_('post', '?fields=id', Object.assign({name: nama, mimeType: 'application/vnd.google-apps.folder'}, induk && {parents: [induk]}))).id;
  });
  cache.put(kunci, induk, 21600);
  return induk;
}

function drive_(metode, alamat, isi) {
  const r = UrlFetchApp.fetch('https://www.googleapis.com/drive/v3/files' + alamat, Object.assign({method: metode, muteHttpExceptions: true,
    headers: {Authorization: 'Bearer ' + ScriptApp.getOAuthToken()}}, isi && {contentType: 'application/json', payload: JSON.stringify(isi)}));
  if (r.getResponseCode() !== 200) throw new Error('Drive ' + r.getResponseCode() + ' ' + r.getContentText().slice(0, 300));
  return JSON.parse(r.getContentText());
}

/* Jalankan sekali dari editor untuk menyetujui izin dan memastikan unggahan berjalan. File percobaan langsung dibuang. */
function cekPemasangan() {
  const isi = Utilities.newBlob('Percobaan unggah LMS').getBytes();
  const a = mulai_({nama: 'Uji Pemasangan', kelas: 'X-1', absen: '1', mapel: 'uji', unit: 1, file: 'uji.pdf', ukuran: isi.length});
  if (!a.ok) throw new Error('Belum berhasil: ' + a.error);
  const b = potong_({id: a.id, awal: 0, data: Utilities.base64Encode(isi)});
  if (!b.selesai) throw new Error('Belum berhasil: ' + JSON.stringify(b));
  drive_('patch', '/' + b.link.split('/d/')[1].split('/')[0], {trashed: true});
  console.log('SIAP. Lanjutkan ke Terapkan → Deployment baru → Aplikasi web.');
}
