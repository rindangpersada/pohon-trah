// Penyimpanan tiruan untuk uji coba lokal (dibuka dengan ?mock=1&user=email). Tidak dipakai di aplikasi sungguhan.
window.makeMockStore = function () {
  const K = 'mock-db';
  const read = () => { try { return JSON.parse(localStorage.getItem(K) || '{}'); } catch (e) { return {}; } };
  const subs = [];
  function fire() {
    const d = read();
    subs.forEach(([c, cb]) => cb(Object.entries(d[c] || {}).map(([id, v]) => ({ ...v, id })).sort((a, b) => (a.t || 0) - (b.t || 0))));
  }
  const write = d => { localStorage.setItem(K, JSON.stringify(d)); setTimeout(fire, 0); };
  addEventListener('storage', e => { if (e.key === K) fire(); });
  const email = (new URLSearchParams(location.search).get('user') || 'saya@contoh.id').toLowerCase();
  const me = { uid: 'u_' + email.replace(/[^a-z0-9]/g, '_'), email, name: email.split('@')[0] };
  let ucb = null;
  return {
    kind: 'mock',
    onUser(cb) { ucb = cb; setTimeout(() => cb(localStorage.getItem('mock-in-' + email) ? me : null), 10); },
    async signIn() { localStorage.setItem('mock-in-' + email, '1'); ucb && ucb(me); },
    async sendLink(e) { localStorage.setItem('pt-email', e); },
    isLink() { return new URLSearchParams(location.search).has('oobCode'); },
    savedEmail() { return localStorage.getItem('pt-email') || ''; },
    async finishLink(e) { localStorage.setItem('mock-in-' + email, '1'); ucb && ucb(me); },
    async signOut() { localStorage.removeItem('mock-in-' + email); ucb && ucb(null); },
    subDoc(c, id, cb) { this.sub(c, list => cb(list.find(x => x.id === id) || null)); return () => {}; },
    async signInIdToken() { localStorage.setItem('mock-in-' + email, '1'); ucb && ucb(me); },
    sub(c, cb) { subs.push([c, cb]); setTimeout(fire, 5); return () => {}; },
    async set(c, id, v) { const d = read(); (d[c] = d[c] || {})[id] = v; write(d); },
    async merge(c, id, v) {
      const d = read(); d[c] = d[c] || {}; const o = d[c][id] || {};
      for (const k in v) o[k] = (v[k] && typeof v[k] === 'object' && !Array.isArray(v[k])) ? { ...(o[k] || {}), ...v[k] } : v[k];
      d[c][id] = o; write(d);
    },
    async del(c, id) { const d = read(); if (d[c]) delete d[c][id]; write(d); },
    async send(room, from, text) { const d = read(); (d.msgs = d.msgs || {})['m' + Date.now() + Math.random().toString(36).slice(2, 6)] = { room, from, text, t: Date.now() }; write(d); }
  };
};
