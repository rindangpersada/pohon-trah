// Lapisan data Firebase untuk Pohon Trah. Dibundel jadi store-firebase.js (IIFE) dan dipakai lewat window.makeFirebaseStore(config).
import { initializeApp } from 'firebase/app';
import {
  getAuth, GoogleAuthProvider, signInWithPopup, signInWithRedirect, getRedirectResult,
  onAuthStateChanged, signOut, setPersistence, browserLocalPersistence,
  sendSignInLinkToEmail, isSignInWithEmailLink, signInWithEmailLink, signInWithCredential
} from 'firebase/auth';
import {
  initializeFirestore, persistentLocalCache, persistentMultipleTabManager,
  collection, doc, onSnapshot, setDoc, deleteDoc, addDoc, serverTimestamp, query, orderBy, limit
} from 'firebase/firestore';

window.makeFirebaseStore = function (cfg) {
  const app = initializeApp(cfg);
  const auth = getAuth(app);
  setPersistence(auth, browserLocalPersistence).catch(() => {});
  let redirectErr = null, redirectTried = false;
  try { redirectTried = sessionStorage.getItem('pt-redirect') === '1'; sessionStorage.removeItem('pt-redirect'); } catch (e) {}
  const redirectDone = getRedirectResult(auth).catch(e => { redirectErr = e; });
  let db;
  try {
    db = initializeFirestore(app, { localCache: persistentLocalCache({ tabManager: persistentMultipleTabManager() }) });
  } catch (e) {
    db = initializeFirestore(app, {});
  }
  const toMs = v => (v && typeof v.toMillis === 'function') ? v.toMillis() : (typeof v === 'number' ? v : 0);
  return {
    kind: 'firebase',
    onUser(cb) {
      return onAuthStateChanged(auth, u => cb(u ? { uid: u.uid, email: (u.email || '').toLowerCase(), name: u.displayName || '' } : null));
    },
    async signIn() {
      const p = new GoogleAuthProvider();
      p.setCustomParameters({ prompt: 'select_account' });
      try { await signInWithPopup(auth, p); }
      catch (e) {
        if (e && e.code === 'auth/operation-not-supported-in-this-environment') { try { sessionStorage.setItem('pt-redirect', '1'); } catch (x) {} await signInWithRedirect(auth, p); }
        else throw e;
      }
    },
    signOut() { return signOut(auth); },
    async sendLink(email) {
      const url = location.origin + location.pathname;
      await sendSignInLinkToEmail(auth, email, { url, handleCodeInApp: true });
      try { localStorage.setItem('pt-email', email); } catch (e) {}
    },
    isLink() { return isSignInWithEmailLink(auth, location.href); },
    savedEmail() { try { return localStorage.getItem('pt-email') || ''; } catch (e) { return ''; } },
    async finishLink(email) {
      await signInWithEmailLink(auth, email, location.href);
      try { localStorage.setItem('pt-email', email); } catch (e) {}
      history.replaceState(null, '', location.origin + location.pathname);
    },
    async redirectInfo() { await redirectDone; return { tried: redirectTried, error: redirectErr && (redirectErr.code || redirectErr.message) }; },
    sub(col, cb, err) {
      const q = col === 'msgs' ? query(collection(db, 'msgs'), orderBy('t', 'asc'), limit(2000)) : collection(db, col);
      return onSnapshot(q, s => cb(s.docs.map(d => {
        const v = d.data({ serverTimestamps: 'estimate' });
        if (col === 'msgs') v.t = toMs(v.t) || v.ct || Date.now();
        return { ...v, id: d.id };
      })), e => err && err(e));
    },
    subDoc(col, id, cb, err) {
      return onSnapshot(doc(db, col, id), s => cb(s.exists() ? { ...s.data(), id: s.id } : null), e => err && err(e));
    },
    async signInIdToken(t) { await signInWithCredential(auth, GoogleAuthProvider.credential(t)); },
    set(col, id, data) { return setDoc(doc(db, col, id), data); },
    merge(col, id, data) { return setDoc(doc(db, col, id), data, { merge: true }); },
    del(col, id) { return deleteDoc(doc(db, col, id)); },
    send(room, from, text) { return addDoc(collection(db, 'msgs'), { room, from, text, t: serverTimestamp(), ct: Date.now() }); }
  };
};
