# Pohon Trah Keluarga (uji coba)

Aplikasi web yang bisa dipasang di layar utama HP. Data tersimpan di Firebase milik Anda sendiri.

## Isi folder

- `index.html`: aplikasinya
- `kin.js`: perhitungan sebutan Jawa (Pakdhe, Bulik, misan, awu, dan seterusnya)
- `config.js`: **diisi** dengan firebaseConfig dan dua email yang boleh masuk
- `firestore.rules`: aturan keamanan, **ditempel** ke Firebase
- `store-firebase.js`: penghubung ke Firebase (jangan diubah)
- `store-mock.js`: penyimpanan tiruan untuk uji lokal (`index.html?mock=1&user=email`)
- `manifest.webmanifest`, `sw.js`, `icon-*.png`: supaya bisa dipasang seperti aplikasi

## Langkah memasang

1. Buat proyek di console.firebase.google.com.
2. Authentication → aktifkan penyedia **Google**.
3. Firestore Database → buat database (lokasi Jakarta, mode produksi).
4. Firestore Database → tab **Rules** → hapus isinya, tempel isi `firestore.rules`, ganti kedua email, lalu **Publish**.
5. Setelan proyek → Aplikasi Anda → Web → salin `firebaseConfig` ke `config.js`, isi juga `ALLOWED_EMAILS`.
6. Unggah semua berkas ke repositori GitHub publik, lalu aktifkan GitHub Pages (Settings → Pages → Deploy from branch → main → / root).
7. Authentication → Settings → **Authorized domains** → tambahkan `namapengguna.github.io`.
8. Buka `https://namapengguna.github.io/nama-repo/` di Chrome HP → masuk dengan Google → pilih kartu Anda.
9. Chrome menu ⋮ → **Instal aplikasi** / **Tambahkan ke layar utama**.

## Yang sudah tersimpan bersama (Firebase)

Pohon keluarga, akun dan kartu masing-masing, pesan chat, grup pilih sendiri, dan status pesan sudah dibaca.

## Yang masih per HP

Pengaturan privasi, blokir, permintaan chat, dan mode "hanya pengumuman". Verifikasi 2 saksi belum diaktifkan selama uji coba berdua.

## Untuk pengembangan (Claude Code)

Lihat `CLAUDE.md`. Singkatnya: `index.html` dan `store-firebase.js` **dihasilkan** dari folder `src/` (`python3 src/build.py`), `kin.js` diedit langsung, dan semua uji ada di `tests/` (`sh tests/run_all.sh`).
