// Konfigurasi Firebase proyek "Pohon Keluarga".
window.FIREBASE_CONFIG = {
  apiKey: "AIzaSyC6KHhCZOmVDZ_L0Wydoyt3SEpgEHtxl54",
  authDomain: "pohon-keluarga-d504a.firebaseapp.com",
  projectId: "pohon-keluarga-d504a",
  storageBucket: "pohon-keluarga-d504a.firebasestorage.app",
  messagingSenderId: "501768248215",
  appId: "1:501768248215:web:46a6b82b8c3c12060b02d2"
};

// Pengurus: langsung jadi anggota tanpa verifikasi (huruf kecil). Harus sama dengan daftar di firestore.rules.
// Orang lain boleh masuk dan mengajukan diri; baru jadi anggota setelah 2 saksi menyetujui.
window.ADMIN_EMAILS = [
  "rindangp@gmail.com",
  "almunakusuma.astuti@gmail.com"
];

// Web client ID untuk tombol "Sign in with Google" resmi (kosongkan kalau belum ada).
window.GOOGLE_CLIENT_ID = "501768248215-jqmbfn8rphtemh52mt8djg39ratspr05.apps.googleusercontent.com";
