# Pohon Trah — panduan untuk Claude

Pemilik proyek: **Rindang** (bukan programmer). Selalu jawab dalam **Bahasa Indonesia**, singkat dan langkah demi langkah. Hindari istilah teknis; kalau perlu, jelaskan dengan bahasa awam. Dia sering menguji di HP Android (Chrome/Brave) dan mengirim tangkapan layar.

## Apa ini

Aplikasi web (PWA) obrolan berbasis **silsilah keluarga (trah)** dan **struktur organisasi**. Tujuan akhir: dijual di Play Store/App Store. Saat ini tahap uji coba dengan keluarga Rindang.

- Situs langsung: https://rindangpersada.github.io/pohon-trah/ (GitHub Pages dari cabang `main`, folder akar).
- Data: Firebase project **Pohon Keluarga** (Firestore + Authentication). Konfigurasi di `config.js`.
- Pengurus (admin): `rindangp@gmail.com`, `almunakusuma.astuti@gmail.com` (lihat `config.js` dan `firestore.rules`).

Ide inti produk:
- Sebutan kekerabatan **Jawa** dihitung relatif terhadap siapa yang melihat (Pakdhe/Budhe/Paklik/Bulik ikut aturan **awu**, Mas/Mbak/Dhik, misan, ipar, besan, Ibu sambung, saudara seayah/tiri, Anak sambung).
- Grup terbentuk otomatis dari struktur (keluarga inti, trah/bani, unit kerja).
- Ruang lintas grup tanpa membuka grup internal; izin sebelum dihubungi; komunitas tertutup: orang baru divalidasi minimal 2 saksi.
- Beranda gelembung (semantic zoom): ketuk orang = chat pribadi. Ada juga tampilan Pohon.
- Login tanpa nomor HP (Google / tautan email).

## Struktur file

Hasil jadi (yang dilayani GitHub Pages) ada di akar repo:
- `index.html` — **dihasilkan** oleh `src/build.py`. Jangan edit langsung; edit lewat build.
- `kin.js` — mesin sebutan kekerabatan. **Sumber asli**, edit langsung di sini.
- `store-firebase.js` — bundel Firebase, **dihasilkan** dari `src/store-firebase.src.js`.
- `store-mock.js` — penyimpanan tiruan (localStorage) untuk uji: buka `index.html?mock=1&user=email@contoh`.
- `config.js`, `firestore.rules`, `sw.js`, `manifest.webmanifest`, ikon, `d3-hierarchy.min.js`.

Sumber di `src/`:
- `prototype.html` — prototipe awal (dulu artifact Claude) yang menjadi bahan dasar.
- `build.py` — membaca `prototype.html`, lalu menerapkan rangkaian `rep(lama, baru)` (penggantian teks persis; gagal kalau jumlah kemunculan tidak sesuai), lalu menulis `index.html` dengan versi `?v=<waktu>` untuk memecah cache. **Blok perubahan baru ditambahkan tepat sebelum baris `import time as _t`.** Karena berurutan, string `lama` harus cocok dengan hasil setelah semua blok sebelumnya.
- `org_mod.js` — modul organisasi (data, bagan, form unit/orang); disisipkan oleh build sebelum `function orgRel(`.
- `usul_mod.js` — saran edit (usulan) + riwayat & urungkan; disisipkan sebelum `render(false);setTimeout(connect,0);`.
- `edit_mod.js` — mode edit (tombol Edit, tahan lama, goyang, lembar aksi); disisipkan sebelum `render(false);setTimeout(connect,0);`.
- `store-firebase.src.js` + `package.json` — bundel ulang: `cd src && npm install && npm run bundle`.

Cara membangun: `python3 src/build.py` (dari akar repo).

## Uji

`sh tests/run_all.sh` — menjalankan `tests/test_kin.js` (node) lalu semua uji browser Playwright di `tests/test_*.py` terhadap `http://localhost:8765` dengan mode tiruan (tidak menyentuh Firebase asli). Butuh `pip install playwright && playwright install chromium`.
- Uji pendaftaran dulu sering gagal karena tombol saksi diklik saat daftar sedang digambar ulang; sekarang uji menunggu & mengulang klik. Kalau masih gagal sekali, ulangi sebelum menyimpulkan ada kerusakan.
- Uji mematikan tombol Google resmi lewat `GOOGLE_CLIENT_ID` kosong supaya tombol `#gLogin` muncul.

## Model data (Firestore)

- `people/{id}`: `n` nama lengkap, `p` panggilan, `g` L/P, `b` tahun lahir, `o` anak ke-, `d` tahun wafat, `f` bapak, `m` ibu, `s` pasangan sekarang (simetris), `ex` [pasangan terdahulu] (simetris, dinormalkan di `kin.js load()`).
- `accounts/{uid}` {email,pid,read}; `members/{email}`; `requests/{uid}` (pendaftaran + saksi); `msgs` {room,from,text,t,ct}; `groups`; `directory/names`.
- `proposals/{id}` {t,by,changes:{pid:doc|null},prev:{pid:doc|null},st:'wait'|'ok'|'no',ok:[pid],no:[pid]} — usulan perubahan dari anggota biasa.
- `history/{id}` {t,by,prev,changes,via:'langsung'|'usulan'|'urungkan'|'pendaftaran'|'perbaikan otomatis',proposer?,undone?} — riwayat semua perubahan `people` yang berlaku.
- `org/{id}`: unit `{k:'unit',name,role,parent}` (unit puncak ber-id `root`) atau orang `{k:'person',n,p,g,u,lead}`; orang yang juga anggota keluarga: id `L_<pid>` dengan `link:<pid>`. Saat ini hanya pengurus yang berlangganan koleksi ini (bagian organisasi khusus pengurus selama uji).

Perlindungan data yang sudah ada di aplikasi:
- `fixCycles()` di `render()`: meluruskan data melingkar (orang jadi leluhurnya sendiri, atau pasangan tercatat sebagai orang tua) dengan menghapus tautan dari orang yang paling akhir dibuat, lalu menyimpan.
- `restTree()`: siapa pun yang tak terjangkau dari puncak tetap digambar.
- Validasi form mencegah "Anak dari" = "Orang tua dari", dan pasangan sekaligus anak.

## Keputusan desain yang sudah disepakati Rindang

- Nama di pohon = nama panggilan; nama lengkap di detail. Tahun lahir opsional (boleh "Anak ke-").
- Ibu kandung almarhumah tetap tampil sebagai **pasangan terdahulu** ayah; istri sekarang = **Ibu sambung**. Anak bawaan = **saudara tiri**.
- Di pohon **tidak ada label "tiri"**; anak hanya dikelompokkan per ibu (urutan sama dengan urutan pasangan di atasnya). Keterangan lengkap ada di kartu.
- Pasangan yang punya orang tua di pohon lain tampil sebagai **kartu penghubung bergaris putus-putus**; keluarga sendiri digambar paling kiri; antar-keluarga (besan) tidak diberi garis.
- Organisasi: kepala unit di atas, staf di bawahnya; satu label jabatan; label hubungan (Atasan langsung, Rekan satu tim, dst.) relatif ke penonton. Tombol **+ Anggota** mengikuti konteks (keluarga vs organisasi).
- **Mode edit** (`src/edit_mod.js`): demi keamanan (mis. HP dimainkan anak) **hanya bisa dimasuki lewat Pengaturan** → "✎ Ubah struktur" (satu nama untuk keluarga dan organisasi). Tidak ada tombol pensil di bagan dan **tahan lama dimatikan** (`LONGPRESS=false`). Saat aktif: pita petunjuk + tombol **Selesai** di atas bagan, kartu & gelembung **bergoyang**; ketuk orang → lembar aksi (Ubah data, + Tambah anak/pasangan/orang tua, Hapus; untuk orang kantor: Ubah/pindah unit, Keluarkan); ketuk nama unit (Pohon) atau tombol di atas gelembung → + Orang, + Sub-unit, Ubah unit. Hak edit: keluarga = semua anggota boleh masuk mode edit, tetapi **anggota biasa hanya mengirim usulan**; organisasi = pengurus. Tombol **+ Buat organisasi** hanya muncul selama belum ada organisasi. `orgMgr()` (daftar struktur) masih ada tetapi hanya dipanggil untuk membuat organisasi dan oleh uji.
- Tuas Gelembung/Pohon berupa **ikon** (bukan teks). Tuas **Keluarga | Organisasi** tampil di kedua tampilan: di Gelembung ia melompat ke gelembung keluarga/tim saya; di Pohon ia mengganti bagan.
- Pohon keluarga **selalu Terdekat** (layar HP terbatas); tidak ada pilihan Terdekat/Semua di beranda maupun Pengaturan. Keluarga jauh tetap bisa dibuka lewat kotak bergaris di pohon.
- Ketuk kartu orang di **Pohon** sama seperti di Gelembung: langsung chat pribadi kalau orangnya sudah bergabung; kartu sendiri atau orang yang belum bergabung membuka detail. Detail tetap bisa dibuka dari tombol profil di dalam chat dan dari tab Daftar.
- Di **organisasi** (Pohon maupun Gelembung kantor), ketuk orang mana pun (selain diri sendiri) **langsung membuka chat pribadi**, walau orangnya belum punya akun; chat menampilkan catatan "belum punya akun… pesan tersimpan dan bisa dibaca setelah ia bergabung".
- **Privasi saya** hanya di dalam Pengaturan (tidak ada tombol di beranda).
- Navigasi gelembung: judul tingkat saat ini + "di <induk>", tombol bulat **kembali**, ketuk **area kosong** untuk keluar satu tingkat, dan tombol kembali HP ikut bekerja (history). Tidak ada lagi deretan tautan "Semua › Trah …".
- **Saran edit**: `commit()` untuk anggota biasa (bukan pengurus) tidak menulis ke `people`, melainkan membuat `proposals` dan mengembalikan tampilan lokal. Usulan berlaku setelah **1 pengurus** atau **2 anggota lain** setuju (yang menyetujui terakhir yang menerapkan); ditolak oleh 1 pengurus atau 2 anggota. Pengecualian langsung: pendaftaran anggota (`finalize`), tambah diri sendiri saat klaim, urungkan. Perbaikan otomatis data melingkar hanya disimpan oleh pengurus. Tanda **Usulan** muncul di baris atas (strip) bila ada usulan yang perlu ditanggapi; daftar juga di Pengaturan → Usulan perubahan.
- **Riwayat & urungkan**: Pengaturan → Riwayat perubahan (40 terakhir). Hanya pengurus yang bisa **Urungkan** (mengembalikan data sebelum perubahan itu). Catatan: perlindungan ini di sisi aplikasi; aturan Firestore masih membolehkan anggota menulis `people` langsung (perlu diperketat nanti kalau dipakai luas).
- **Tidak ada fitur "Lihat sebagai"** di keluarga: sudut pandang selalu pemilik akun (`egoFix`/`setEgo` memaksa `ego=me`; elemen `#ego` disembunyikan tapi tetap ada untuk uji). Di organisasi juga tidak ada pemeriksa sudut pandang (dihapus atas permintaan Rindang).

## Pekerjaan berikutnya (belum dikerjakan)

1. **Ruang data terpisah per komunitas** (keluarga vs kantor) supaya rekan kantor tidak bisa melihat data keluarga: koleksi per komunitas (mis. `spaces/{sid}/...`), aturan Firestore per komunitas, satu akun bisa ikut beberapa komunitas.
2. **Undangan orang kantor lewat email** + tersambung otomatis ke kartunya + validasi atasan langsung & admin; lalu chat pribadi di organisasi.
3. Perketat `firestore.rules` agar `people` hanya bisa ditulis pengurus atau lewat usulan yang sah (saat ini hanya dicegah oleh aplikasi).
4. Opsional, kalau keluarga meminta: pengaturan visibilitas per orang (mis. pasangan terdahulu hanya terlihat oleh keturunannya).
5. Belum dikonfirmasi Rindang: aturan `firestore.rules` terbaru sudah di-*Publish*, dan origin `https://rindangpersada.github.io` sudah ditambahkan ke OAuth Web client (untuk tombol Google resmi).

## Cara kerja yang disukai

- Kerjakan, uji dengan mode tiruan, lalu `git push` ke `main` (situs langsung terbarui dalam ~1 menit). Beri tahu Rindang alamat dengan `?v=<angka baru>` agar HP-nya tidak memakai versi lama.
- Pesan commit dalam Bahasa Indonesia.
- Jangan ubah data asli di Firebase tanpa izin Rindang.
