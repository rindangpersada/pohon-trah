import re
import os
SRC=os.path.dirname(os.path.abspath(__file__))
ROOT=os.path.dirname(SRC)
a=open(os.path.join(SRC,'prototype.html')).read()
def rep(o,n,c=1):
    global a
    assert a.count(o)==c,(o[:90],a.count(o)); a=a.replace(o,n)
# --- head: PWA
rep('<title>Pohon Trah Keluarga</title>','''<title>Pohon Trah Keluarga</title>
<meta name="theme-color" content="#5a3418">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" href="icon-192.png">
<link rel="apple-touch-icon" href="icon-192.png">''')
# --- header
rep('''  <h1>Pohon Trah Keluarga</h1>
  <p>Pilih siapa Anda — semua orang di pohon langsung disebut dari sudut pandang Anda.</p>
  <div class="me-bar"><label for="ego">Saya adalah</label><select id="ego"></select></div>
  <p class="note" id="st">Memuat data bersama…</p>''','''  <h1>Pohon Trah Keluarga</h1>
  <div class="me-bar"><label for="ego">Lihat sebagai</label><select id="ego"></select></div>
  <p class="note"><span id="st">Memuat…</span> <span id="acct"></span></p>''')
# --- gate overlay styles + markup after header
rep('</header>','''</header>
<style>
.gatev{position:fixed;inset:0;z-index:15;background:var(--sog);color:#fff;display:flex;align-items:center;justify-content:center;padding:24px;overflow:auto}
.gatev[hidden]{display:none}
.gcard{background:var(--bg);color:var(--ink);border-radius:20px;padding:24px 20px;width:min(460px,100%);max-height:90vh;overflow:auto}
.gcard h2{margin:0 0 6px;font-size:24px;line-height:1.15}
.gcard p{margin:0 0 14px;color:var(--mut)}
.glist{display:flex;flex-direction:column;gap:8px;margin:10px 0}
.glist .btn{text-align:left;width:100%}
.gbig{min-height:52px;font-size:17px;width:100%}
#acct button{background:none;border:0;color:#fff;text-decoration:underline;font:inherit;cursor:pointer;padding:6px 2px}
</style>
<div class="gatev" id="gateV"><div class="gcard" id="gateC"><h2>Memuat…</h2></div></div>''')
# --- remove sample-only bits
rep('  <p class="mini">Pesan contoh · chat belum sungguhan</p>\n','')
s=a.index('<section class="tips">');e=a.index('</section>',s)+len('</section>')
a=a[:s]+'''<section class="tips">
  <h2>Cara pakai</h2>
  <ul>
    <li><b>Isi pohon</b> lewat tombol <b>+ Anggota</b>, mulai dari Mbah yang paling atas, lalu anak-anaknya. Tahun lahir penting untuk Mas/Mbak/Dhik dan Pakdhe/Paklik.</li>
    <li><b>Ketuk kartu</b> siapa saja untuk melihat sebutan, jalur hubungan, mengubah data, atau chat. Di tampilan Gelembung, ketuk orang langsung membuka chat pribadi.</li>
    <li><b>Undang keluarga</b>: ketuk kartunya, lalu <b>Undang lewat WhatsApp</b>. Mereka masuk dengan akun Google lalu memilih kartunya sendiri. (Selama uji coba, hanya email yang terdaftar yang bisa masuk.)</li>
    <li><b>Lihat sebagai</b> di bagian atas mengganti sudut pandang, untuk melihat sebutan dari mata orang lain. Pesan tetap hanya bisa dikirim sebagai diri sendiri.</li>
    <li><b>Pasang di layar utama</b>: di Chrome, ketuk menu ⋮ lalu <b>Instal aplikasi</b> atau <b>Tambahkan ke layar utama</b>.</li>
  </ul>
</section>'''+a[e:]
# --- scripts: local files
rep('<script src="https://cdn.jsdelivr.net/npm/d3-hierarchy@3.1.2/dist/d3-hierarchy.min.js"></script>',
    '<script src="d3-hierarchy.min.js?v=__V__"></script>\n<script src="config.js?v=__V__"></script>\n<script src="store-firebase.js?v=__V__"></script>\n<script src="store-mock.js?v=__V__"></script>')
rep("<script>\n/*KIN*/\n</script>",'<script src="kin.js?v=__V__"></script>')
# --- data layer: replace old db/local code
s=a.index("let mode='loading',db=null");e=a.index("const ini=n=>")
a=a[:s]+r'''let mode='loading',canWrite=true,busy=Promise.resolve();
const MOCK=new URLSearchParams(location.search).has('mock');
const CFG_OK=!!(window.FIREBASE_CONFIG&&FIREBASE_CONFIG.apiKey&&!/^ISI/.test(FIREBASE_CONFIG.apiKey));
let S=null;try{S=MOCK?makeMockStore():(CFG_OK?makeFirebaseStore(FIREBASE_CONFIG):null)}catch(e){S=null}
const ALLOWED=(window.ALLOWED_EMAILS||[]).map(x=>String(x).toLowerCase()).filter(x=>x&&!/^email\./.test(x));
let user=null,me=null,ACC=[],MSGS=[],firstEgo=true,first=true,started=false,claimAfterAdd=false,curChat=null;
const ANN={};
const clean=p=>{const o={};for(const k of['n','p','g','b','d','f','m','s','o'])if(p[k]!=null&&p[k]!=='')o[k]=p[k];return o};
const snap=()=>{const m={};for(const k in P)m[k]=JSON.stringify(clean(P[k]));return m};
function status(t){$('#st').textContent=t}
function save(){try{localStorage.setItem(KEY+'-ego',ego)}catch(e){}}
function egoFix(){if(firstEgo&&me){ego=me;firstEgo=false;return}if(!P[ego])ego=me&&P[me]?me:Object.keys(P)[0]||''}
function gate(){document.body.classList.toggle('ro',!canWrite)}
function errMsg(e){const c=e&&e.code||'';if(/permission/.test(c))return'Akses ditolak. Pastikan email Anda terdaftar.';if(/unavailable|network/.test(c))return'Sedang offline. Perubahan dikirim saat tersambung lagi.';return'Gagal menyimpan: '+(c||e&&e.message||'coba lagi')}
function commit(before){const after=snap();const ch=Object.keys(after).filter(k=>after[k]!==before[k]),rm=Object.keys(before).filter(k=>!(k in after));
 if(!S)return;status('Menyimpan…');
 busy=busy.then(async()=>{try{for(const k of ch)await S.set('people',k,JSON.parse(after[k]));for(const k of rm)await S.del('people',k);status('Tersimpan · terlihat juga di HP keluarga')}catch(e){status(errMsg(e))}})}
function gateShow(html){$('#gateC').innerHTML=html;$('#gateV').hidden=false}
function gateHide(){$('#gateV').hidden=true}
function showSetup(){gateShow(`<h2>Belum tersambung ke Firebase</h2><p>Isi berkas <b>config.js</b> dengan firebaseConfig dari proyek Firebase Anda, lalu muat ulang halaman ini.</p>`)}
function showLogin(){const em=(S&&S.savedEmail&&S.savedEmail())||'';
 if(S&&S.isLink&&S.isLink()){gateShow(`<h2>Menyelesaikan masuk…</h2><p>Konfirmasi alamat Gmail yang tadi Anda pakai untuk meminta tautan.</p><form id="gFin"><input class="srch" id="gEm" type="email" autocomplete="email" value="${esc(em)}" placeholder="nama@gmail.com" required><button class="btn pri gbig" type="submit">Masuk</button></form><p class="mini" style="padding:0;margin-top:12px" id="gErr"></p>`);if(em)finishLink(em);return}
 gateShow(`<h2>Pohon Trah Keluarga</h2><p>Silsilah dan chat keluarga, dengan sebutan yang dihitung dari sudut pandang Anda.</p>
 <form id="gLinkF"><label class="mini" style="padding:0" for="gEm">Alamat Gmail Anda</label><input class="srch" id="gEm" type="email" autocomplete="email" value="${esc(em)}" placeholder="nama@gmail.com" required><button class="btn pri gbig" type="submit">Kirim tautan masuk ke email</button></form>
 <p class="mini" style="padding:0;margin-top:12px" id="gErr"></p>
 <p class="mini" style="padding:0;margin-top:14px">Atau <button class="btn" id="gLogin" style="min-height:36px">Masuk dengan Google</button> (bisa gagal di sebagian browser HP).</p>`)}
async function finishLink(email){const g=$('#gErr');if(g)g.textContent='Memeriksa tautan…';try{await S.finishLink(email.trim().toLowerCase())}catch(er){const c=er&&er.code||'';if(g)g.innerHTML='<b>Gagal masuk.</b> '+(c==='auth/invalid-action-code'||c==='auth/expired-action-code'?'Tautan sudah kedaluwarsa atau sudah dipakai. Minta tautan baru.':c==='auth/invalid-email'?'Alamat email tidak cocok dengan email penerima tautan.':'')+' <span style="opacity:.7">(kode: '+esc(c||er.message)+')</span>'}}
document.addEventListener('submit',async e=>{if(e.target.id==='gLinkF'){e.preventDefault();const em=$('#gEm').value.trim().toLowerCase(),g=$('#gErr');
  if(ALLOWED.length&&!ALLOWED.includes(em)){g.innerHTML='<b>Email ini belum terdaftar</b> untuk uji coba.';return}
  g.textContent='Mengirim…';try{await S.sendLink(em);g.innerHTML='<b>Tautan terkirim ke '+esc(em)+'.</b> Buka Gmail di HP ini (cek juga folder Spam), lalu ketuk tautan "Sign in to …" dari Pohon Keluarga. Anda akan langsung masuk.'}catch(er){const c=er&&er.code||'';g.innerHTML='<b>Gagal mengirim.</b> '+(c==='auth/operation-not-allowed'?'Login lewat tautan email belum diaktifkan di Firebase.':'')+' <span style="opacity:.7">(kode: '+esc(c||er.message)+')</span>'}}
 if(e.target.id==='gFin'){e.preventDefault();finishLink($('#gEm').value)}});
function showDenied(){gateShow(`<h2>Email belum terdaftar</h2><p>Akun <b>${esc(user&&user.email)}</b> belum diizinkan masuk selama uji coba. Minta pengurus menambahkannya, atau masuk dengan akun lain.</p><button class="btn gbig" id="gOut">Masuk dengan akun lain</button>`)}
function showClaim(){const free=Object.values(P).filter(p=>!p.d&&!ACC.some(a=>a.pid===p.id)).sort((a,b)=>gen(a.id)-gen(b.id)||byAge(a,b));
 gateShow(`<h2>Anda yang mana?</h2><p>Pilih kartu Anda di pohon. Semua sebutan akan dihitung dari sudut pandang kartu ini.</p>
 ${free.length?`<div class="glist">${free.map(p=>`<button class="btn" data-claim="${esc(p.id)}"><b>${esc(pn(p))}</b>${p.p&&p.p!==p.n?' — '+esc(p.n):''}${p.b?' ('+p.b+')':''}</button>`).join('')}</div>`:`<p>${Object.keys(P).length?'Semua kartu sudah diklaim.':'Pohon masih kosong. Tambahkan diri Anda dulu; orang tua, pasangan, dan saudara bisa menyusul.'}</p>`}
 <button class="btn pri gbig" id="gAddMe">Saya belum ada di pohon, tambahkan</button>
 <p class="mini" style="padding:0;margin-top:12px">Masuk sebagai ${esc(user.email)} · <button class="btn" id="gOut" style="min-height:36px">Keluar</button></p>`)}
async function claim(pid){gateShow('<h2>Menyimpan…</h2>');try{await S.set('accounts',user.uid,{email:user.email,pid,read:{}})}catch(e){gateShow(`<h2>Gagal</h2><p>${esc(errMsg(e))}</p>`)}}
function buildMsg(){for(const k in MSG)delete MSG[k];const rd=(ACC.find(a=>a.id===user?.uid)||{}).read||{};
 MSGS.forEach(m=>{if(!m.room)return;const R=MSG[m.room]??={u:0,m:[],t:0};R.m.push([m.from,m.text,m.t]);R.t=Math.max(R.t,m.t||0);if(m.from!==me&&(m.t||0)>(rd[m.room]||0))R.u++});
 CG.forEach(g=>MSG[g.id]??={u:0,m:[],t:0});if(ego!==me)for(const k in MSG)MSG[k].u=0}
function markRead(k){if(!user||ego!==me||!MSG[k]||!MSG[k].m.length)return;const last=MSG[k].t||0,rd=(ACC.find(a=>a.id===user.uid)||{}).read||{};if(last>(rd[k]||0))S.merge('accounts',user.uid,{read:{[k]:last}}).catch(()=>{})}
function refreshChat(){if(curChat&&!$('#sh').hidden&&$('#sendF')){const v=$('#sendI').value,f=document.activeElement===$('#sendI');openChat(curChat);$('#sendI').value=v;if(f)$('#sendI').focus()}else if(curChat&&!$('#sh').hidden&&$('#msgs'))openChat(curChat)}
function afterData(){if(!user)return;const a=ACC.find(x=>x.id===user.uid);me=a&&P[a.pid]?a.pid:null;
 if(!me){if(!$('#sh').hidden&&claimAfterAdd)return;showClaim();return}
 gateHide();egoFix();buildMsg();render(first);first=false;
 $('#acct').innerHTML=`· ${esc(user.email)} <button id="gOut2">Keluar</button>`;
 status(Object.keys(P).length?'Tersambung · perubahan langsung terlihat di HP keluarga':'Pohon masih kosong. Tekan + Anggota untuk mulai.')}
function startData(){if(started)return;started=true;status('Memuat data…');let got={people:0,accounts:0};
 const err=e=>{if(/permission/.test(e&&e.code||'')){showDenied()}else status('Koneksi terputus. Data akan tersambung lagi otomatis.')};
 S.sub('people',list=>{load(list);got.people=1;if(got.accounts)afterData()},err);
 S.sub('accounts',list=>{ACC=list;got.accounts=1;if(got.people)afterData()},err);
 S.sub('msgs',list=>{MSGS=list;if(!me)return;buildMsg();drawStrip();drawTree();drawRad();refreshChat();if(curChat&&!$('#sh').hidden)markRead(curChat)},err);
 S.sub('groups',list=>{CG=list;if(!me)return;buildMsg();drawStrip()},err)}
function connect(){if(!S){showSetup();return}
 S.onUser(u=>{user=u;if(!u){started=false;showLogin();return}
  if(ALLOWED.length&&!ALLOWED.includes(u.email)){showDenied();return}startData()})}
document.addEventListener('click',async e=>{const t=e.target;
 if(t.closest('#gLogin')){const g=$('#gErr');if(g)g.textContent='Membuka jendela login Google…';try{await S.signIn();if(g)g.textContent=''}catch(er){const c=er&&er.code||'';const M={'auth/popup-blocked':'Chrome memblokir jendela login. Ketuk ikon di kiri bilah alamat → Setelan situs → Pop-up dan pengalihan → Izinkan, lalu coba lagi.','auth/popup-closed-by-user':'Jendela login tertutup sebelum selesai. Coba lagi dan pilih akun sampai selesai.','auth/cancelled-popup-request':'Proses login sebelumnya belum selesai. Coba tekan sekali lagi.','auth/unauthorized-domain':'Alamat ini belum diizinkan di Firebase (Authorized domains).','auth/operation-not-allowed':'Login Google belum diaktifkan di Firebase (Sign-in method → Google).','auth/network-request-failed':'Koneksi internet bermasalah. Coba lagi.'};if(g)g.innerHTML='<b>Login gagal.</b> '+esc(M[c]||'')+' <span style="opacity:.7">(kode: '+esc(c||er.message)+')</span>'}return}
 if(t.closest('#gOut')||t.closest('#gOut2')){await S.signOut();location.reload();return}
 const c=t.closest('[data-claim]');if(c){claim(c.dataset.claim);return}
 if(t.closest('#gAddMe')){claimAfterAdd=true;form();return}});
'''+a[e:]
# --- ego default
rep("let ego='bayu',zoom=null;","let ego='',zoom=null;")
# --- remove sample org & messages; keep structures empty
s=a.index("const ORG={root:");e=a.index("Object.keys(OP).forEach(k=>OP[k].id=k);")
a=a[:s]+"const ORG={};\nconst OP={};\n"+a[e:]
s=a.index("const MSG={'g:it'");e=a.index("let PREF={}")
a=a[:s]+"const MSG={};\nconst REQ={};\n"+a[e:]
rep("let CG=[];try{CG=JSON.parse(localStorage.getItem(KEY+'-cg'))||[]}catch(e){}\nCG.forEach(g=>{MSG[g.id]??={u:0,m:[]};if(g.req)REQ[g.id]=g.req});","let CG=[];")
rep("const ADMIN=['bambang'];","const ADMIN=[];")
rep("const VER={marni:'none',kirana:'kid',raka:'kid',nadia:'kid',rina:{wit:['sri'],no:[]},dimas:{wit:[],no:[]}};","const VER={};")
# verification derived from accounts
rep("function vs(id){if(isOrgP(id))return'ok';if(P[id]&&P[id].d)return'alm';const v=VER[id];if(!v)return'ok';if(typeof v==='string')return v;return v.no.length?'hold':'wait'}",
    "function vs(id){if(isOrgP(id))return'ok';const p=P[id];if(!p)return'none';if(p.d)return'alm';if(ACC.some(a=>a.pid===id))return'ok';if(p.b&&new Date().getFullYear()-p.b<17)return'kid';return'none'}")
rep("if(s==='ok')return`<div class=\"vbox\"><b>✓ Terverifikasi</b><p class=\"mini\">Akun ini sudah diakui oleh keluarganya.</p></div>`;",
    "if(s==='ok')return`<div class=\"vbox\"><b>✓ Sudah bergabung</b><p class=\"mini\">${esc(pn(p))} sudah masuk ke aplikasi. (Selama uji coba, verifikasi 2 saksi belum diaktifkan.)</p></div>`;")
# invite: real WhatsApp link
s=a.index(" const iv=t.closest('[data-inv]');");e=a.index("});",s)
a=a[:s]+" const iv=t.closest('[data-inv]');if(iv){const id=iv.dataset.inv,url=location.origin+location.pathname;const msg=`Assalamualaikum ${pn(P[id])}. Yuk gabung ke Pohon Trah keluarga kita: ${url} — masuk dengan akun Google, lalu pilih kartu \"${pn(P[id])}\".`;location.href='https://wa.me/?text='+encodeURIComponent(msg)}"+a[e:]
# org guards
rep("forEach(p=>{const c='u:'+canon(p.id);if(!out.includes(c))out.push(c)});out.push('ou:root');return out}","forEach(p=>{const c='u:'+canon(p.id);if(!out.includes(c))out.push(c)});if(ORG.root)out.push('ou:root');return out}")
rep("function OC(u){const c=uChain(u||'root');return c.length<2?'#2d4372':OCOL[(ORG.root.kids.indexOf(c[1])+1)%OCOL.length]}","function OC(u){if(!ORG.root)return'#2d4372';const c=uChain(u||'root');return c.length<2?'#2d4372':OCOL[(ORG.root.kids.indexOf(c[1])+1)%OCOL.length]}")
# ann local map
rep("ann=!!(R&&R.ann)","ann=!!ANN[key]")
rep("MSG[k]??={u:0,m:[]};MSG[k].ann=an.dataset.ann==='1';openChat(k)","ANN[k]=an.dataset.ann==='1';openChat(k)")
# openChat: track + read + send only as self
rep("function openChat(key){const i=info(key);if(!i)return;","function openChat(key){const i=info(key);if(!i)return;curChat=key;")
rep(" const R=MSG[key];if(R)R.u=0;drawStrip();drawTree();drawRad();"," const R=MSG[key];if(R&&R.u){R.u=0;drawStrip();drawTree();drawRad()}markRead(key);")
rep(",canSend=(!ann||!i.room||owner)&&!(W&&ms.length);",",canSend=(!ann||!i.room||owner)&&!(W&&ms.length)&&ego===me;")
rep("${wait}${canSend?","${wait}${ego!==me?`<p class=\"mini\" style=\"padding:0\">Anda sedang melihat sebagai ${esc(pn(P[ego]))}. Kembali ke diri sendiri untuk mengirim pesan.</p>`:''}${canSend?")
# send: real
rep("  MSG[k]??={u:0,m:[]};MSG[k].m.push([ego,v]);MSG[k].t=Date.now();openChat(k);$('#sendI')?.focus()}",
    "  $('#sendI').value='';S.send(k,me,v).catch(er=>status(errMsg(er)));$('#sendI')?.focus()}")
# groups: real
rep("  CG.push(g);MSG[id]={u:0,m:[[ego,'Membuat grup \"'+g.name+'\"']]};try{localStorage.setItem(KEY+'-cg',JSON.stringify(CG))}catch(e){}close();drawStrip();openChat(id)}});",
    "  if(ego!==me){status('Buat grup sebagai diri sendiri.');close();return}const doc={name:g.name,ids:g.ids,by:me};S.set('groups',id,doc).then(()=>S.send(id,me,'Membuat grup \"'+g.name+'\"')).catch(er=>status(errMsg(er)));CG.push({...doc,id});MSG[id]={u:0,m:[],t:0};close();drawStrip();openChat(id)}});")
# close resets curChat
rep("function close(){$('#sh').hidden=true}","function close(){$('#sh').hidden=true;curChat=null}")
# after adding self -> claim
rep(" P[p.id]=p;if(!P[ego])ego=p.id;commit(before);close();"," P[p.id]=p;if(!P[ego])ego=p.id;commit(before);close();const wasClaim=claimAfterAdd;if(claimAfterAdd){claimAfterAdd=false;busy.then(()=>claim(p.id))}")
rep("if(!id)setTimeout(()=>detail(p.id),50)}","if(!id&&!wasClaim)setTimeout(()=>detail(p.id),50)}")
# form validation: allow first person when tree empty -> already; for claimAfterAdd tree non-empty user must link
# remove old tip handlers referencing data-ego / rst
rep(" const eg=e.target.closest('[data-ego]');if(eg){setEgo(eg.dataset.ego);tab('tree');$('#tw').scrollIntoView({behavior:'smooth',block:'start'})}","")
rep("$('#rst').onclick=()=>{if(mode!=='local')return;load(SAMPLE);ego='bayu';zoom=null;save();render(true)};","")
# egoFix in setEgo uses save; ok. Service worker registration at end
rep("render(false);setTimeout(connect,0);","render(false);setTimeout(connect,0);\nif('serviceWorker' in navigator&&location.protocol==='https:')navigator.serviceWorker.register('sw.js').catch(()=>{});")
rep("function setEgo(id){ego=id;expanded.clear();bpath=null;save();render(true)}","function setEgo(id){ego=id;expanded.clear();bpath=null;save();buildMsg();render(true)}")

rep('<label for="fb">Tahun lahir</label><input id="fb" type="number" inputmode="numeric" min="1850" max="2026" required value="${esc(p.b||\'\')}">',
    '<label for="fb">Tahun lahir (boleh perkiraan, boleh kosong)</label><input id="fb" type="number" inputmode="numeric" min="1850" max="2026" value="${esc(p.b||\'\')}">\n <label for="fo">Anak ke- (urutan lahir di antara saudara kandung)</label><input id="fo" type="number" inputmode="numeric" min="1" max="30" value="${esc(p.o||\'\')}"><p class="hint">Cukup isi salah satu: tahun lahir <b>atau</b> anak ke-. Untuk menantu, boleh dikosongkan dua-duanya.</p>')
rep("b=+$('#fb').value,","b=+$('#fb').value||0,o=+$('#fo').value||0,")
rep("if(!b){er.textContent='Tahun lahir belum diisi.';return}","")
rep("Object.assign(p,{n,g,b});","Object.assign(p,{n,g});if(b)p.b=b;else delete p.b;if(o)p.o=o;else delete p.o;")
rep("if(par&&P[par].b&&b<=P[par].b)","if(b&&par&&P[par].b&&b<=P[par].b)")
rep("if(d&&d<b)","if(d&&b&&d<b)")
a=a.replace("Tahun lahir penting: dipakai untuk menentukan Mas/Mbak/Dhik dan Pakdhe/Paklik.","Tahun lahir atau urutan anak dipakai untuk menentukan Mas/Mbak/Dhik dan Pakdhe/Paklik. Kalau dua-duanya kosong, sebutan itu bisa keliru.")

rep("const spOpts=list.filter(","const anc=id?Object.keys(ups(id).dist):[];const chOpts=list.filter(x=>!anc.includes(x.id)&&x.id!==p.s).map(x=>o(x,false)).join('');\n const spOpts=list.filter(")
rep('<label for="fs">Suami/istri</label><select id="fs"><option value="">— Belum/tidak ada —</option>${spOpts}</select>',
    '<label for="fs">Suami/istri</label><select id="fs"><option value="">— Belum/tidak ada —</option>${spOpts}</select>\n <label for="fc">Orang tua dari (opsional)</label><select id="fc"><option value="">— Tidak dipakai —</option>${chOpts}</select><p class="hint">Untuk menambahkan <b>orang tua</b> dari anggota yang sudah ada (misalnya mertua): pilih anaknya di sini. Isi "Anak dari" dan "Suami/istri" boleh dikosongkan.</p>')
rep(",par=$('#fp').value,sp=$('#fs').value,er=$('#er');",",par=$('#fp').value,sp=$('#fs').value,ch=$('#fc')?$('#fc').value:'',er=$('#er');")
rep("if(!par&&!sp&&Object.keys(P).length>(id?1:0)){","if(ch){const C=P[ch],slot=g==='L'?'f':'m';if(C[slot]&&P[C[slot]]&&C[slot]!==id){er.textContent=`${pn(C)} sudah tercatat punya ${g==='L'?'bapak':'ibu'}: ${pn(P[C[slot]])}.`;return}}\n if(!par&&!sp&&!ch&&Object.keys(P).length>(id?1:0)){")
rep(" if(sp){if(P[sp].s&&P[P[sp].s])delete P[P[sp].s].s;p.s=sp;P[sp].s=p.id}else delete p.s;",
    " if(sp){if(P[sp].s&&P[P[sp].s])delete P[P[sp].s].s;p.s=sp;P[sp].s=p.id;const sl=g==='L'?'f':'m';Object.values(P).forEach(c=>{if((c.f===sp||c.m===sp)&&!c[sl])c[sl]=p.id})}else delete p.s;\n if(ch){const C=P[ch],sl=g==='L'?'f':'m',ot=g==='L'?'m':'f';C[sl]=p.id;const O=C[ot]&&P[C[ot]];if(O&&!p.s&&(!O.s||!P[O.s])){p.s=O.id;O.s=p.id}}")

rep('<label for="fn">Nama lengkap</label><input id="fn" required autocomplete="off" value="${esc(p.n||\'\')}">',
    '<label for="fn">Nama lengkap (kalau tahu)</label><input id="fn" autocomplete="off" value="${esc(p.p&&p.n===p.p?\'\':p.n||\'\')}">')
rep('<label for="fk">Nama panggilan (tampil di pohon)</label>','<label for="fk">Nama panggilan (tampil di pohon)</label><p class="hint" style="margin:0 0 4px">Cukup isi salah satu: nama lengkap atau nama panggilan.</p>')
rep("if(!n){er.textContent='Nama lengkap belum diisi.';return}","if(!n&&!nick){er.textContent='Isi nama lengkap atau nama panggilan.';return}")
rep("Object.assign(p,{n,g});","Object.assign(p,{n:n||nick,g});")
rep("if(nick&&nick!==n)p.p=nick;else delete p.p;","if(nick&&n&&nick!==n)p.p=nick;else delete p.p;")
# ---- Pendaftaran terbuka + verifikasi 2 saksi
rep("const ALLOWED=(window.ALLOWED_EMAILS||[]).map(x=>String(x).toLowerCase()).filter(x=>x&&!/^email\\./.test(x));",
    "const ADMINS=(window.ADMIN_EMAILS||window.ALLOWED_EMAILS||[]).map(x=>String(x).toLowerCase()).filter(x=>x&&!/^email\\./.test(x));const isAdminEmail=e=>ADMINS.includes(String(e||'').toLowerCase());const CID=String(window.GOOGLE_CLIENT_ID||'').trim();")
rep("  if(ALLOWED.length&&!ALLOWED.includes(em)){g.innerHTML='<b>Email ini belum terdaftar</b> untuk uji coba.';return}\n","")
# connect: members check
rep("""function connect(){if(!S){showSetup();return}
 S.onUser(u=>{user=u;if(!u){started=false;showLogin();return}
  if(ALLOWED.length&&!ALLOWED.includes(u.email)){showDenied();return}startData()})}""",
r"""function connect(){if(!S){showSetup();return}
 S.onUser(u=>{user=u;if(!u){started=false;showLogin();return}
  if(isAdminEmail(u.email)){startData();return}watchMember()})}
let memWatch=false,REQ_ME=undefined,DIR=null,pendWatch=false,REQS=[];
function watchMember(){if(memWatch)return;memWatch=true;gateShow('<h2>Memeriksa keanggotaan…</h2>');
 S.subDoc('members',user.email,d=>{if(d){startData()}else pendingFlow()},()=>pendingFlow())}
function pendingFlow(){if(started)return;if(!pendWatch){pendWatch=true;
  S.subDoc('requests',user.uid,d=>{REQ_ME=d;showPending()},()=>{REQ_ME=null;showPending()});
  S.subDoc('directory','names',d=>{DIR=d;showPending()},()=>{DIR=null;showPending()})}showPending()}
const RELN={klaim:'Nama saya sudah ada di pohon',anak:'Saya anak dari…',pasangan:'Saya suami/istri dari…',ortu:'Saya orang tua dari…'};
function showPending(){if(started)return;if(REQ_ME===undefined){gateShow('<h2>Memuat…</h2>');return}
 const out=`<p class="mini" style="padding:0;margin-top:14px">Masuk sebagai ${esc(user.email)} · <button class="btn" id="gOut" style="min-height:36px">Keluar</button></p>`;
 if(REQ_ME){const r=REQ_ME,an=(DIR&&DIR.list||[]).find(x=>x.id===(r.claim||r.anchor));
  const what=r.rel==='klaim'?`mengaku sebagai <b>${esc(an?an.nm:'kartu yang ada')}</b>`:`<b>${esc(r.nick||r.name)}</b>, ${{anak:'anak dari',pasangan:'suami/istri dari',ortu:'orang tua dari'}[r.rel]} <b>${esc(an?an.nm:'…')}</b>`;
  if(r.status==='rejected'){gateShow(`<h2>Pengajuan belum disetujui</h2><p>Keluarga belum dapat mengonfirmasi pengajuan Anda (${what}). Hubungi anggota keluarga Anda, lalu ajukan ulang.</p><button class="btn pri gbig" id="rqDel">Ajukan ulang</button>${out}`);return}
  gateShow(`<h2>Menunggu konfirmasi keluarga</h2><p>Pengajuan Anda: ${what}.</p><div class="vbox"><b>${(r.wit||[]).length}/2 saksi</b><p class="mini">${r.status==='hold'?'Ada keluarga yang meragukan pengajuan ini; sedang ditinjau pengurus.':'Dua anggota yang sudah terverifikasi (minimal satu keluarga dekat) perlu menyetujui. Halaman ini akan terbuka otomatis setelah disetujui.'}</p></div><p class="mini" style="padding:0">Minta keluarga membuka aplikasi dan mengetuk <b>Perlu konfirmasi</b>.</p><button class="btn" id="rqDel" style="margin-top:10px">Batalkan pengajuan</button>${out}`);return}
 const L=(DIR&&DIR.list||[]).slice().sort((a,b)=>a.nm.localeCompare(b.nm));
 const opt=(free)=>L.filter(x=>!free||!x.cl).map(x=>`<option value="${esc(x.id)}">${esc(x.nm)}${x.full?' — '+esc(x.full):''}</option>`).join('');
 gateShow(`<h2>Daftar ke Pohon Trah</h2><p>Ceritakan siapa Anda. Dua anggota keluarga akan mengonfirmasi sebelum Anda bisa melihat pohon dan chat.</p>
 ${L.length?`<form class="fm" id="rqF"><label for="rqRel">Hubungan Anda</label><select id="rqRel">${Object.entries(RELN).map(([k,v])=>`<option value="${k}">${v}</option>`).join('')}</select>
 <label for="rqA" id="rqAL">Kartu Anda</label><select id="rqA" data-all="${esc(opt(false))}" data-free="${esc(opt(true))}">${opt(true)}</select>
 <div id="rqNew" hidden><label for="rqK">Nama panggilan</label><input id="rqK" autocomplete="off"><label for="rqN">Nama lengkap (kalau mau)</label><input id="rqN" autocomplete="off">
 <label for="rqG">Jenis kelamin</label><select id="rqG"><option value="L">Laki-laki</option><option value="P">Perempuan</option></select>
 <label for="rqB">Tahun lahir (boleh kosong)</label><input id="rqB" type="number" inputmode="numeric" min="1850" max="2026"><label for="rqO">Anak ke- (boleh kosong)</label><input id="rqO" type="number" inputmode="numeric" min="1" max="30"></div>
 <p class="err" id="rqE"></p><button class="btn pri gbig" type="submit">Kirim pengajuan</button></form>`:'<p>Daftar nama keluarga belum tersedia. Minta anggota keluarga membuka aplikasinya sekali, lalu muat ulang halaman ini.</p>'}${out}`)}
document.addEventListener('change',e=>{if(e.target.id==='rqRel'){const k=e.target.value==='klaim',s=$('#rqA');$('#rqNew').hidden=k;$('#rqAL').textContent=k?'Kartu Anda':'Nama anggota';s.innerHTML=k?s.dataset.free:s.dataset.all}});
document.addEventListener('submit',async e=>{if(e.target.id!=='rqF')return;e.preventDefault();const rel=$('#rqRel').value,a=$('#rqA').value,E=$('#rqE');
 if(!a){E.textContent='Pilih nama dulu.';return}
 const r={uid:user.uid,email:user.email,rel,status:'wait',wit:[],no:[],at:Date.now()};
 if(rel==='klaim')r.claim=a;else{r.anchor=a;r.nick=$('#rqK').value.trim();r.name=$('#rqN').value.trim();r.g=$('#rqG').value;const b=+$('#rqB').value,o=+$('#rqO').value;if(b)r.b=b;if(o)r.o=o;if(!r.nick&&!r.name){E.textContent='Isi nama panggilan atau nama lengkap.';return}}
 E.textContent='Mengirim…';try{await S.set('requests',user.uid,r)}catch(er){E.textContent=errMsg(er)}});
document.addEventListener('click',async e=>{if(e.target.closest('#rqDel')){try{await S.del('requests',user.uid)}catch(er){}}});""")
# admin pids + directory + requests subscription
rep(" gateHide();egoFix();buildMsg();render(first);first=false;",
    " ADMIN.length=0;ACC.filter(x=>isAdminEmail(x.email)).forEach(x=>ADMIN.push(x.pid));gateHide();egoFix();buildMsg();render(first);first=false;syncDir();")
rep(" S.sub('groups',list=>{CG=list;if(!me)return;buildMsg();drawStrip()},err)}",
    " S.sub('groups',list=>{CG=list;if(!me)return;buildMsg();drawStrip()},err);\n S.sub('requests',list=>{REQS=list;if(!me)return;drawStrip();if(!$('#sh').hidden&&$('#shb h3')&&$('#shb h3').textContent.startsWith('Perlu konfirmasi'))verList()},()=>{})}\nlet lastDir='';function syncDir(){const d={list:Object.values(P).filter(p=>!p.d).map(p=>({id:p.id,nm:pn(p),full:p.n!==pn(p)?p.n:'',cl:ACC.some(a=>a.pid===p.id)}))};const j=JSON.stringify(d);if(j!==lastDir){lastDir=j;S.set('directory','names',d).catch(()=>{})}}")
# verification: requests-based
rep("function verifTodo(){return Object.keys(P).filter(c=>{const s=vs(c),v=VER[c];if(s==='wait')return eligible(ego,c)&&!v.wit.includes(ego)&&!v.no.includes(ego);return s==='hold'&&ADMIN.includes(ego)})}",
r"""const anchorClose=r=>{const a=r.claim||r.anchor,s=P[a]?closeOf(a):new Set();s.add(a);return s};
const eligibleReq=(w,r)=>!!w&&ACC.some(x=>x.pid===w)&&(ADMIN.includes(w)||anchorClose(r).has(w));
function verifTodo(){if(!me)return[];return REQS.filter(r=>(r.status==='wait'&&eligibleReq(me,r)&&!(r.wit||[]).includes(me)&&!(r.no||[]).includes(me))||(r.status==='hold'&&ADMIN.includes(me)))}
function relTxt(r){const a=P[r.claim||r.anchor],an=a?who(a.id):'(anggota tidak ditemukan)';return r.rel==='klaim'?`mengaku sebagai ${an} (kartu yang sudah ada)`:`${r.nick||r.name} — ${{anak:'anak dari',pasangan:'suami/istri dari',ortu:'orang tua dari'}[r.rel]} ${an}`}
async function finalize(r,wit){const before=snap();let pid=r.claim;
 if(!pid){const X=P[r.anchor];if(!X){status('Anggota acuan tidak ditemukan.');return}
  pid='u'+Date.now();const p={id:pid,n:r.name||r.nick,g:r.g||'L'};if(r.nick&&r.name&&r.nick!==r.name)p.p=r.nick;if(r.b)p.b=r.b;if(r.o)p.o=r.o;
  if(r.rel==='anak'){if(X.g==='L'){p.f=X.id;if(X.s&&P[X.s])p.m=X.s}else{p.m=X.id;if(X.s&&P[X.s])p.f=X.s}}
  if(r.rel==='pasangan'){if(X.s&&P[X.s]){status(pn(X)+' sudah tercatat punya pasangan; tinjau dulu.');S.merge('requests',r.uid,{status:'hold',wit}).catch(()=>{});return}p.s=X.id;X.s=pid;const sl=p.g==='L'?'f':'m';Object.values(P).forEach(c=>{if((c.f===X.id||c.m===X.id)&&!c[sl])c[sl]=pid})}
  if(r.rel==='ortu'){const sl=p.g==='L'?'f':'m',ot=p.g==='L'?'m':'f';if(X[sl]&&P[X[sl]]){status(pn(X)+' sudah tercatat punya '+(p.g==='L'?'bapak':'ibu')+'; tinjau dulu.');S.merge('requests',r.uid,{status:'hold',wit}).catch(()=>{});return}X[sl]=pid;const O=X[ot]&&P[X[ot]];if(O&&(!O.s||!P[O.s])){p.s=O.id;O.s=pid}}
  P[pid]=p;commit(before)}
 busy=busy.then(async()=>{try{await S.set('accounts',r.uid,{email:r.email,pid,read:{}});await S.set('members',r.email,{uid:r.uid,pid,wit,at:Date.now()});await S.merge('requests',r.uid,{status:'ok',wit,pid});status(pn(P[pid])+' resmi bergabung.')}catch(e){status(errMsg(e))}})}
async function witnessReq(uid,yes){const r=REQS.find(x=>x.uid===uid||x.id===uid);if(!r)return;
 if(yes){const wit=[...new Set([...(r.wit||[]),me])];if(wit.length>=2&&wit.some(w=>anchorClose(r).has(w)))await finalize(r,wit);else await S.merge('requests',r.id,{wit}).catch(er=>status(errMsg(er)))}
 else await S.merge('requests',r.id,{no:[...new Set([...(r.no||[]),me])],status:'hold'}).catch(er=>status(errMsg(er)))}""")
rep(r"""function verList(){const L=verifTodo();open(`<h3 style="margin:0 40px 4px 0;font-size:22px">Perlu konfirmasi Anda</h3><p class="rel">Anda diminta menjadi saksi karena termasuk keluarga dekat${ADMIN.includes(ego)?' atau pengurus trah':''}.</p>
 ${L.length?L.map(c=>`<div class="vbox"><b>${esc(who(c))}</b><p class="mini">${esc(relOf(c))}</p><div class="acts" style="margin-top:8px">${vs(c)==='hold'?`<button class="btn pri" data-wa="${esc(c)}">Setujui setelah ditinjau</button><button class="btn del" data-wr="${esc(c)}">Tolak</button>`:`<button class="btn pri" data-wy="${esc(c)}">Ya, ini benar ${esc(pn(P[c]))}</button><button class="btn" data-wn="${esc(c)}">Bukan dia</button>`}</div></div>`).join(''):'<p class="mini" style="padding:0">Tidak ada yang perlu dikonfirmasi.</p>'}""",
r"""function verList(){const L=verifTodo();open(`<h3 style="margin:0 40px 4px 0;font-size:22px">Perlu konfirmasi Anda</h3><p class="rel">Orang yang ingin bergabung ke pohon. Setujui hanya kalau Anda yakin orangnya benar.</p>
 ${L.length?L.map(r=>`<div class="vbox"><b>${esc(r.nick||r.name||r.email)}</b><p class="mini">${esc(r.email)}</p><p style="margin:6px 0">${esc(relTxt(r))}</p><p class="mini">Saksi: ${(r.wit||[]).length}/2${(r.wit||[]).length?' ('+(r.wit||[]).map(w=>esc(who(w))).join(', ')+')':''}</p><div class="acts" style="margin-top:8px">${r.status==='hold'?`<button class="btn pri" data-ra="${esc(r.id)}">Setujui setelah ditinjau</button><button class="btn del" data-rr="${esc(r.id)}">Tolak</button>`:`<button class="btn pri" data-ry="${esc(r.id)}">Ya, saya kenal dan benar</button><button class="btn" data-rn="${esc(r.id)}">Bukan / ragu</button>`}</div></div>`).join(''):'<p class="mini" style="padding:0">Tidak ada yang perlu dikonfirmasi.</p>'}""")
rep(" if(t.closest('#verBtn')){verList();return}",
    r""" if(t.closest('#verBtn')){verList();return}
 const ry=t.closest('[data-ry]');if(ry){ry.disabled=true;witnessReq(ry.dataset.ry,true).then(()=>setTimeout(verList,300));return}
 const rn=t.closest('[data-rn]');if(rn){witnessReq(rn.dataset.rn,false).then(()=>setTimeout(verList,300));return}
 const ra=t.closest('[data-ra]');if(ra){const r=REQS.find(x=>x.id===ra.dataset.ra);if(r)finalize(r,[...new Set([...(r.wit||[]),me])]).then(()=>setTimeout(verList,300));return}
 const rr=t.closest('[data-rr]');if(rr){S.merge('requests',rr.dataset.rr,{status:'rejected'}).then(()=>setTimeout(verList,300));return}""")
rep("const RULE='Aturan: perlu 2 saksi yang sudah terverifikasi, minimal satu keluarga dekat orang tersebut. Pengurus trah boleh menjadi salah satu saksi, tapi tidak bisa sendirian. Kalau satu keluarga dekat menyatakan \"bukan dia\", status ditahan dan ditinjau pengurus.';",
    "const RULE='Aturan: perlu 2 saksi yang sudah bergabung, minimal satu keluarga dekat orang tersebut. Pengurus boleh menjadi salah satu saksi. Kalau ada yang menyatakan ragu, pengajuan ditahan dan ditinjau pengurus.';")
# vbox ok text
rep("(Selama uji coba, verifikasi 2 saksi belum diaktifkan.)","")
# GIS button on login
rep("""<p class="mini" style="padding:0;margin-top:14px">Atau <button class="btn" id="gLogin" style="min-height:36px">Masuk dengan Google</button> (bisa gagal di sebagian browser HP).</p>`)}""",
r"""<p class="mini" style="padding:0;margin-top:14px">${CID?'':'Atau <button class="btn" id="gLogin" style="min-height:36px">Masuk dengan Google</button> (bisa gagal di sebagian browser HP).'}</p>`);if(CID)gsi()}
function gsi(){const host=$('#gateC');if(!host||$('#gsiBox'))return;const box=document.createElement('div');box.id='gsiBox';box.style.cssText='margin:6px 0 18px;min-height:44px';box.innerHTML='<div id="gsiBtn"></div><p class="mini" style="padding:0;margin-top:10px">atau lewat tautan email:</p>';const f=$('#gLinkF');f.parentNode.insertBefore(box,f);
 const go=()=>{try{google.accounts.id.initialize({client_id:CID,callback:async r=>{const g=$('#gErr');try{await S.signInIdToken(r.credential)}catch(er){if(g)g.textContent='Login gagal: '+(er.code||er.message)}},use_fedcm_for_prompt:true,use_fedcm_for_button:true});google.accounts.id.renderButton($('#gsiBtn'),{theme:'filled_black',size:'large',shape:'pill',text:'continue_with',locale:'id',width:Math.min(360,($('#gsiBtn').clientWidth||300))})}catch(e){}};
 if(window.google&&google.accounts&&google.accounts.id)go();else{const s=document.createElement('script');s.src='https://accounts.google.com/gsi/client';s.async=true;s.onload=go;document.head.appendChild(s)}}""")

# ===== Pasangan lebih dari satu (pasangan terdahulu, ibu/bapak sambung, saudara seayah/tiri) =====
rep("const clean=p=>{const o={};for(const k of['n','p','g','b','d','f','m','s','o'])if(p[k]!=null&&p[k]!=='')o[k]=p[k];return o};",
"const clean=p=>{const o={};for(const k of['n','p','g','b','d','f','m','s','o'])if(p[k]!=null&&p[k]!=='')o[k]=p[k];if(p.ex&&p.ex.length)o.ex=[...p.ex].sort();return o};")
rep("function subtree(id){const out=new Set(),q=[id];while(q.length){const x=q.shift();if(out.has(x))continue;out.add(x);const s=P[x].s;if(s&&P[s]&&!(P[s].f||P[s].m))out.add(s);kidsOf(x,s&&P[s]?s:'__').forEach(k=>q.push(k.id))}return out}",
"const inMar=y=>y&&P[y]&&!(P[y].f||P[y].m);\nfunction spsOf(x){const s=P[x].s&&P[P[x].s]?P[x].s:null;return[...(s?[s]:[]),...exOf(x),...(s?exOf(s).filter(y=>y!==x):[])]}\nfunction subtree(id,noEx){const out=new Set(),q=[id];while(q.length){const x=q.shift();if(out.has(x))continue;out.add(x);const s=P[x].s;if(s&&P[s]&&!(P[s].f||P[s].m))out.add(s);const sp=spsOf(x);if(!noEx)sp.forEach(y=>{if(inMar(y))out.add(y)});kidsOf(x,...(sp.length?sp:['__'])).forEach(k=>q.push(k.id))}return out}\nfunction isRoot(p){if(p.f||p.m)return false;if(p.s&&P[p.s]&&(P[p.s].f||P[p.s].m))return false;if(!(p.s&&P[p.s])&&exOf(p.id).some(x=>(P[x].s&&P[P[x].s])||P[x].f||P[x].m||exOf(x).length>1))return false;return true}")
rep("!p.f&&!p.m&&!(p.s&&P[p.s]&&(P[p.s].f||P[p.s].m))","isRoot(p)",2)
# unit(): tampilkan pasangan terdahulu di samping kepala keluarga; anak dari semua pasangan
rep(" seen.add(id);const sp=p.s&&P[p.s]&&!seen.has(p.s)&&!(P[p.s].f||P[p.s].m)?P[p.s]:null;if(sp)seen.add(sp.id);\n const ks=kidsOf(id,sp?sp.id:'__').filter(k=>!seen.has(k.id));",
" seen.add(id);const sp=p.s&&P[p.s]&&!seen.has(p.s)&&!(P[p.s].f||P[p.s].m)?P[p.s]:null;if(sp)seen.add(sp.id);\n const exs=exOf(id).filter(y=>!seen.has(y)&&inMar(y)).map(y=>P[y]),sxs=sp?exOf(sp.id).filter(y=>y!==id&&!seen.has(y)&&inMar(y)).map(y=>P[y]):[];exs.concat(sxs).forEach(y=>seen.add(y.id));\n const cpl=()=>p.g==='L'?[...exs,p,sp,...sxs]:[...sxs,sp,p,...exs];\n const ks=kidsOf(id,...(sp?[sp.id]:[]),...exs.map(y=>y.id),...sxs.map(y=>y.id)).filter(k=>!seen.has(k.id));")
rep("p.g==='L'||!sp?[p,sp]:[sp,p]","cpl()",2)
# gelembung: unit keluarga memuat pasangan terdahulu & semua anak
rep("const s=p.s&&P[p.s]?p.s:null;const out=[{t:'p',id:x}];if(s)out.push({t:'p',id:s});\n kidsOf(x,s||'__')",
"const s=p.s&&P[p.s]?p.s:null;const out=[{t:'p',id:x}];if(s)out.push({t:'p',id:s});const sp=spsOf(x);sp.filter(y=>y!==s&&inMar(y)).forEach(y=>out.push({t:'p',id:y}));\n kidsOf(x,...(sp.length?sp:['__']))")
# grup trah: pasangan terdahulu yang masih hidup tidak ikut grup
rep("function turunan(x){const S=subtree(x);","function turunan(x){const S=subtree(x,true);")
# hapus: bersihkan daftar pasangan terdahulu
rep("Object.values(P).forEach(p=>{if(p.s===id)delete p.s});delete P[id];",
"Object.values(P).forEach(p=>{if(p.s===id)delete p.s;if(p.ex){p.ex=p.ex.filter(x=>x!==id);if(!p.ex.length)delete p.ex}});delete P[id];")
# detail
rep("${rel(p.s,p.g==='L'?'Istri':'Suami')}","${rel(p.s,p.g==='L'?'Istri':'Suami')}${exOf(id).map(x=>rel(x,(p.g==='L'?'Istri':'Suami')+' terdahulu')).join('')}")
# form: pilihan ibu/bapak yang mana, pasangan terdahulu, centang anak otomatis
rep(" const ks=id?kidsOf(id):[];\n open(`<h3",
" const ks=id?kidsOf(id):[];const myEx=id?exOf(id):[];\n const exOpts=list.filter(x=>!ds.has(x.id)&&x.id!==p.f&&x.id!==p.m&&x.id!==p.s&&!myEx.includes(x.id)).map(x=>o(x,false)).join('');\n open(`<h3")
rep("<select id=\"fp\"><option value=\"\">— Bukan anak siapa pun di trah ini —</option>${parOpts}</select>",
"<select id=\"fp\" data-cur=\"${esc(p.f===curPar?(p.m||''):(p.f||''))}\"><option value=\"\">— Bukan anak siapa pun di trah ini —</option>${parOpts}</select>\n <div id=\"fp2w\" hidden><label for=\"fp2\" id=\"fp2l\">Ibunya yang mana</label><select id=\"fp2\"></select></div>")
rep("<label for=\"fs\">Suami/istri</label><select id=\"fs\"><option value=\"\">— Belum/tidak ada —</option>${spOpts}</select>",
"<label for=\"fs\">Suami/istri sekarang</label><select id=\"fs\"><option value=\"\">— Belum/tidak ada —</option>${spOpts}</select>\n <label style=\"display:flex;gap:8px;align-items:flex-start;font-weight:400\"><input type=\"checkbox\" id=\"fa\" ${id?'':'checked'} style=\"width:22px;height:22px;flex:none;margin:2px 0 0;padding:0\"> Anak-anak pasangan ini yang belum tercatat ${p.g==='P'?'bapaknya':'bapak/ibunya'} juga anak saya</label><p class=\"hint\">Hapus centang untuk <b>ibu/bapak sambung</b> (menikah dengan orang tua yang sudah punya anak).</p>\n <label>Suami/istri terdahulu (sudah wafat atau berpisah)</label>${myEx.map(x=>`<label style=\"display:flex;gap:10px;align-items:center;font-weight:400;margin:6px 0\"><input type=\"checkbox\" data-exk value=\"${esc(x)}\" checked style=\"width:22px;height:22px;flex:none;margin:2px 0 0;padding:0\"> ${esc(disp(P[x]))}</label>`).join('')}<select id=\"fx\"><option value=\"\">— ${myEx.length?'Tambah lagi':'Tidak ada'} —</option>${exOpts}</select><p class=\"hint\">Contoh: ibu kandung yang sudah wafat, lalu bapak menikah lagi — isi di data bapak.</p>")
rep("data-x>Batal</button></div></form>`)}\nfunction submit(e){",
"data-x>Batal</button></div></form>`);fillP2(true)}\nfunction fillP2(first){const f=$('#fp'),w=$('#fp2w');if(!f||!w)return;const X=P[f.value];const opts=X?[...(X.s&&P[X.s]?[X.s]:[]),...exOf(X.id)].filter(y=>y!==editing):[];\n if(!X||!opts.length){w.hidden=true;return}const cur=first?f.dataset.cur:'';const pick=opts.includes(cur)?cur:opts[0];\n $('#fp2l').textContent=X.g==='L'?'Ibunya yang mana':'Bapaknya yang mana';$('#fp2').innerHTML=opts.map(y=>`<option value=\"${esc(y)}\"${y===pick?' selected':''}>${esc(disp(P[y]))}${y===X.s?'':' (terdahulu)'}</option>`).join('')+'<option value=\"\">— Bukan dari pasangan ini / tidak tercatat —</option>';w.hidden=false}\naddEventListener('change',e=>{if(e.target.id==='fp')fillP2(false)});\nfunction submit(e){")
# submit: orang tua kedua sesuai pilihan
rep("if(par){const X=P[par];const o=X.s&&X.s!==p.id&&P[X.s]?X.s:null;",
"if(par){const X=P[par];const w2=$('#fp2w'),o2=w2&&!w2.hidden?($('#fp2').value||null):(X.s&&P[X.s]?X.s:null);const o=o2&&o2!==p.id&&P[o2]?o2:null;")
# submit: validasi & simpan pasangan terdahulu
rep(" if(sp&&P[sp].g===g){er.textContent='Jenis kelamin pasangan harus berbeda.';return}",
" if(sp&&P[sp].g===g){er.textContent='Jenis kelamin pasangan harus berbeda.';return}\n const fx=$('#fx')?$('#fx').value:'',keepEx=[...document.querySelectorAll('[data-exk]')].filter(c=>c.checked).map(c=>c.value),autoK=$('#fa')?$('#fa').checked:true;\n if(fx&&P[fx].g===g){er.textContent='Jenis kelamin pasangan terdahulu harus berbeda.';return}\n if(fx&&fx===sp){er.textContent='Orang yang sama tidak bisa jadi pasangan sekarang sekaligus terdahulu.';return}\n if(ch&&(ch===sp||ch===fx||keepEx.includes(ch))){er.textContent=`${pn(P[ch])} tidak bisa jadi pasangan sekaligus anak orang ini. Kosongkan \"Orang tua dari\".`;return}")
rep("const sl=g==='L'?'f':'m';Object.values(P).forEach(c=>{if((c.f===sp||c.m===sp)&&!c[sl])c[sl]=p.id})}else delete p.s;",
"const sl=g==='L'?'f':'m';if(autoK)Object.values(P).forEach(c=>{if((c.f===sp||c.m===sp)&&!c[sl])c[sl]=p.id})}else delete p.s;\n {const oldEx=exOf(p.id),nx=[...new Set([...keepEx,...(fx?[fx]:[])])].filter(x=>P[x]&&x!==p.s&&x!==p.id);oldEx.filter(x=>!nx.includes(x)).forEach(x=>{const X=P[x];X.ex=(X.ex||[]).filter(y=>y!==p.id);if(!X.ex.length)delete X.ex});nx.forEach(x=>{const X=P[x];X.ex=X.ex||[];if(!X.ex.includes(p.id))X.ex.push(p.id)});if(nx.length)p.ex=nx;else delete p.ex}")
# "Orang tua dari": kalau orang tua yang lain sudah punya pasangan sekarang, catat sebagai pasangan terdahulu
rep("const O=C[ot]&&P[C[ot]];if(O&&!p.s&&(!O.s||!P[O.s])){p.s=O.id;O.s=p.id}}",
"const O=C[ot]&&P[C[ot]];if(O&&!p.s&&(!O.s||!P[O.s])){p.s=O.id;O.s=p.id}else if(O&&O.s!==p.id&&!exOf(p.id).includes(O.id)){p.ex=[...(p.ex||[]),O.id];O.ex=[...(O.ex||[]),p.id]}}")

rep("if(U.dist[k]>=1&&U.dist[k]<=2)kidsOf(k)","if(U.dist[k]>=1&&U.dist[k]<=2)kidsOf(k,...(U.dist[k]===1?spsOf(k):[]))")
# ===== Pasangan yang juga punya orang tua di pohon: tampil sebagai kartu penghubung =====
rep("const cpl=()=>p.g==='L'?[...exs,p,sp,...sxs]:[...sxs,sp,p,...exs];",
"const lk=!sp&&p.s&&P[p.s]&&(P[p.s].f||P[p.s].m)?P[p.s]:null,s2=sp||lk,nd2=x=>x===lk?node(x).replace('class=\"nd ','class=\"nd lk '):node(x);\n const cpl=()=>p.g==='L'?[...exs,p,s2,...sxs]:[...sxs,s2,p,...exs];")
rep(".filter(Boolean).map(node).join('')",".filter(Boolean).map(nd2).join('')",2)
rep("const roots=Object.values(P).filter(p=>isRoot(p)).sort(byAge);",
"const hasE=r=>subtree(r.id).has(ego)?1:0;const roots=Object.values(P).filter(p=>isRoot(p)).sort((a,b)=>hasE(b)-hasE(a)||byAge(a,b));")
rep("\n.more{bord","\n.nd.lk{border:2px dashed var(--line);background:transparent}\n.more{bord")
# ===== Cegah & perbaiki data melingkar (orang jadi orang tua sekaligus anak), dan pastikan semua orang tampil =====
rep(".map(r=>seen.has(r.id)?'':unit(r.id,seen)).join('')}</ul>`;",".map(r=>seen.has(r.id)?'':unit(r.id,seen)).join('')}${restTree(seen)}</ul>`;")
rep("function drawTree(){","function restTree(seen){let h='',g=0;for(;;){const L=Object.values(P).filter(p=>!seen.has(p.id)).sort(byAge);if(!L.length||g++>300)break;let x=L[0].id;const v=new Set([x]);for(;;){const q=P[x],up=[q.f,q.m].find(y=>y&&P[y]&&!seen.has(y)&&!v.has(y));if(!up)break;v.add(up);x=up}const n=seen.size;h+=unit(x,seen);if(seen.size===n)seen.add(x)}return h}\nfunction fixCycles(){let ch=false;const t=n=>parseInt(String(n).replace(/\\D/g,''))||0;for(const p of Object.values(P))for(const k of['f','m'])if(p[k]&&(p[k]===p.s||exOf(p.id).includes(p[k]))){delete p[k];ch=true}for(let g=0;g<50;g++){let bad=null;for(const p of Object.values(P))for(const k of['f','m']){const x=p[k];if(x&&P[x]&&(x===p.id||ups(x).dist[p.id]!=null||(P[x].s&&P[P[x].s]&&ups(P[x].s).dist[p.id]!=null))&&(!bad||t(p.id)>t(bad[0].id)))bad=[p,k]}if(!bad)break;const[q,k]=bad,o=k==='f'?'m':'f',X=P[q[k]];if(q[o]&&X&&X.s===q[o])delete q[o];delete q[k];ch=true}return ch}\nfunction drawTree(){")
rep("function render(c){G={};","function render(c){if(Object.keys(P).length){const bf=snap();if(fixCycles()&&canWrite)commit(bf)}G={};")
rep(" if(sp&&P[sp].g===g){er.textContent='Jenis kelamin pasangan harus berbeda.';return}",
" if(ch&&par&&(par===ch||descOf(ch).has(par))){er.textContent=`\"Anak dari\" tidak boleh diisi ${pn(P[par])}, karena orang ini justru orang tua ${pn(P[ch])}. Kosongkan \"Anak dari\".`;return}\n if(sp&&P[sp].g===g){er.textContent='Jenis kelamin pasangan harus berbeda.';return}")
rep("er.textContent=`${pn(C)} sudah tercatat punya ${g==='L'?'bapak':'ibu'}: ${pn(P[C[slot]])}.`;return","er.textContent=`${pn(C)} sudah tercatat punya ${g==='L'?'bapak':'ibu'}: ${pn(P[C[slot]])}. Kalau itu keliru (misalnya ${pn(P[C[slot]])} sebenarnya ${g==='L'?'bapak':'ibu'} sambung), tambahkan dulu orang ini tanpa mengisi kolom ini, lalu buka data ${pn(C)} dan ganti pilihan \"${g==='L'?'Bapaknya':'Ibunya'} yang mana\".`;return")
rep(".tree>ul{padding-top:0}",".tree>ul{padding-top:0;align-items:flex-start;gap:28px}\n.tree>ul>li::before,.tree>ul>li::after{display:none}\n.tree>ul>li{padding-top:0}")
rep("const ks=kidsOf(id,...(sp?[sp.id]:[]),...exs.map(y=>y.id),...sxs.map(y=>y.id)).filter(k=>!seen.has(k.id));","const ks=kidsOf(id,...(sp?[sp.id]:[]),...exs.map(y=>y.id),...sxs.map(y=>y.id)).filter(k=>!seen.has(k.id));if(exs.length||sxs.length){const grp=k=>{const pr=[k.f,k.m];const e=exs.findIndex(y=>pr.includes(y.id));if(e>=0)return e;if(pr.includes(id))return exs.length;if(sp&&pr.includes(sp.id))return exs.length+1;return exs.length+2},sgn=p.g==='L'?1:-1;ks.sort((a,b)=>sgn*(grp(a)-grp(b))||byAge(a,b))}")
# ===== Organisasi: data di Firestore, struktur, pohon organisasi, sudut pandang =====
ORGMOD=open(os.path.join(SRC,'org_mod.js')).read()
ORGCSS='.ou-box{display:inline-flex;flex-direction:column;align-items:center;padding:6px;border-radius:16px;border:1px solid var(--bd);background:light-dark(#efe7de,#2a2018)}\n.ou-n{font-weight:800;font-size:13px;padding:2px 8px 6px;max-width:230px;text-align:center;line-height:1.25}\n.ou-box>ul{padding-top:0!important}.ou-box>ul::before{display:none!important}.ou-box>ul>li::before,.ou-box>ul>li::after{display:none}\n.ovw{display:flex;gap:8px;align-items:center;margin:0 0 14px;font-size:14px;font-weight:700}.ovw select{max-width:250px;font-size:14px}\n.om-u{border-left:3px solid var(--line);padding:6px 0 10px 10px;margin-top:6px}.om-h small{display:block;color:var(--mut);font-size:13px}\n.om-p{display:flex;flex-wrap:wrap;gap:6px;margin:6px 0}.chip{border:1px solid var(--bd);background:var(--card);border-radius:999px;padding:6px 12px;font-size:14px;cursor:pointer;min-height:36px;color:inherit}\n.om-a{display:flex;flex-wrap:wrap;gap:6px}.om-a .btn{padding:6px 10px;font-size:13px;min-height:36px}\n.t-org{background:light-dark(#e3e8f4,#25304a);color:light-dark(#2d4372,#c9d6f2)}\nbody.orgv #fNear,body.orgv #fAll{display:none}\n'
rep("function orgRel(id){",ORGMOD+"\nfunction orgRel(id){")
rep("function orgRel(id){const p=PX(id),hon=(p.g==='L'?'Pak ':'Bu ')+pn(p),eu=HOME[ego],ou=HOME[id];","function orgRel(id){const p=PX(id),hon=(p.g==='L'?'Pak ':'Bu ')+pn(p),E=oe(),eu=HOME[E],ou=HOME[id];")
rep("eHead=ORG[eu].head===ego,sup=[];for(let i=ec.length-1-(eHead?1:0);i>=0;i--)sup.push(ORG[ec[i]].head);","eHead=ORG[eu].head===E,sup=[];for(let i=ec.length-1-(eHead?1:0);i>=0;i--)if(ORG[ec[i]].head)sup.push(ORG[ec[i]].head);")
rep("s=lca&&lca!=='root'?'Satu direktorat':'Direktorat lain'","s=lca&&lca!=='root'?'Satu induk unit':'Unit lain'")
rep("const ouAll=u=>{const U=ORG[u];return[U.head,...U.staff,...U.kids.flatMap(ouAll)]};","const ouAll=u=>{const U=ORG[u];return[U.head,...U.staff,...U.kids.flatMap(ouAll)].filter(Boolean)};")
rep("return[{t:'p',id:U.head},...U.staff.map(id=>({t:'p',id}))","return[...(U.head?[{t:'p',id:U.head}]:[]),...U.staff.map(id=>({t:'p',id}))")
rep("function drawTree(){CLOSE=closeSet();","function drawTree(){if(orgView&&ORG.root){drawOrgTree();return}CLOSE=closeSet();")
rep("function render(c){if(Object.keys(P).length)","function render(c){rebuildOrg();if(Object.keys(P).length)")
rep("S.sub('groups',list=>{CG=list;if(!me)return;buildMsg();drawStrip()},err);","S.sub('groups',list=>{CG=list;if(!me)return;buildMsg();drawStrip()},err);\n if(user&&isAdminEmail(user.email))S.sub('org',list=>{ORGL=list;if(me)render(false)},()=>{});")
rep('<button class="btn" id="privBtn">Privasi saya</button></div>','<button class="btn" id="privBtn">Privasi saya</button><div class="seg treeonly" id="cmSeg" role="group" aria-label="Komunitas" hidden><button id="cmKel" aria-pressed="true">Keluarga</button><button id="cmOrg" aria-pressed="false">Organisasi</button></div><button class="btn" id="orgBtn" hidden>Atur organisasi</button></div>')
rep("\n.more{bord","\n"+ORGCSS+".more{bord")
rep("""<div class="chacts"><button class="btn pri" data-chat="${esc(pairKey(ego,id))}">Chat pribadi dengan ${esc(R2.call)}</button>${grpBtn('g:'+u,ORG[u].name)}</div>
 <p class="mini" style="padding:0">Contoh fiktif. Di kantor, sebutan dihitung dari struktur organisasi: atasan langsung, rekan satu tim, bawahan, dan seterusnya.</p>`)}""","""<div class="chacts">${grpBtn('g:'+u,ORG[u].name)}<button class="btn" data-ovw="${esc(id)}">Lihat struktur dari sudut ${esc(pn(p))}</button>${isAdm()?`<button class="btn" data-oedp="${esc(ODOC[id]||'')}">Ubah data / pindah unit</button>`:''}</div>
 <p class="mini" style="padding:0">Sebutan dihitung dari struktur organisasi: atasan langsung, rekan satu tim, bawahan, dan seterusnya. Chat pribadi tersedia setelah orangnya bergabung.</p>`)}""")
rep("else if(UPAR[ou]&&UPAR[ou]===UPAR[eu])s='Rekan di '+ORG[UPAR[ou]].name;","else if(UPAR[ou]&&UPAR[ou]===UPAR[eu])s=(ORG[ou].head===id&&eHead)?'Rekan setingkat':'Rekan lintas unit';")
rep("$('#addBtn').onclick=()=>form();","$('#addBtn').onclick=()=>{const rad=document.body.classList.contains('vrad'),bl=bpath&&bpath.length?bpath[bpath.length-1]:'';if(ORG.root&&isAdm()&&(rad?bl.startsWith('ou:'):orgView)){personForm(null,rad?bl.slice(3):(HOME[oe()]||'root'));return}form()};")
rep("function drawRad(){","function drawRad(){if(typeof orgUI==='function')orgUI();")
rep("if(!par&&!sp&&!ch&&Object.keys(P).length>(id?1:0)){er.textContent='Pilih orang tua atau pasangannya, supaya tersambung ke pohon.';return}","if(!par&&!sp&&!ch&&!($('#fx')&&$('#fx').value)&&!document.querySelector('[data-exk]:checked')&&!(id&&kidsOf(id).length)&&Object.keys(P).length>(id?1:0)){er.textContent='Pilih orang tua, pasangan, atau pasangan terdahulunya, supaya tersambung ke pohon.';return}")
rep("box.innerHTML='<div id=\"gsiBtn\"></div><p class=\"mini\" style=\"padding:0;margin-top:10px\">atau lewat tautan email:</p>';","box.innerHTML='<div id=\"gsiBtn\"></div>'+(navigator.brave?'<p class=\"mini\" style=\"padding:0;margin-top:10px\"><b>Memakai Brave?</b> Tombol Google sering macet di Brave. Buka alamat ini di <b>Chrome</b>, atau pakai tautan email di bawah.</p>':'')+'<p class=\"mini\" style=\"padding:0;margin-top:10px\">atau lewat tautan email:</p>';")
rep('<button id="vRad" aria-pressed="true">Gelembung</button><button id="vTree" aria-pressed="false">Pohon</button>','<button id="vRad" aria-pressed="true" aria-label="Gelembung" title="Gelembung" class="ico"><svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2"><circle cx="8" cy="9" r="5"/><circle cx="17" cy="7" r="3"/><circle cx="16" cy="17" r="4"/></svg></button><button id="vTree" aria-pressed="false" aria-label="Pohon" title="Pohon" class="ico"><svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><rect x="9" y="2.5" width="6" height="5" rx="1.5"/><rect x="2.5" y="16.5" width="6" height="5" rx="1.5"/><rect x="15.5" y="16.5" width="6" height="5" rx="1.5"/><path d="M12 7.5v4.5M5.5 16.5V12h13v4.5"/></svg></button>')
rep("\n.more{bord","\n.seg .ico{padding:8px 16px;display:inline-flex;align-items:center;justify-content:center;min-width:56px}\nbody.orgv .seg:has(#fNear){display:none}\n.more{bord")
rep('<div class="seg treeonly" id="cmSeg" role="group" aria-label="Komunitas" hidden><button id="cmKel" aria-pressed="true">Keluarga</button><button id="cmOrg" aria-pressed="false">Organisasi</button></div><button class="btn" id="orgBtn" hidden>','<button class="btn" id="orgBtn" hidden>')
rep('<div class="seg treeonly" role="group" aria-label="Tampilan pohon">','<div class="seg" id="cmSeg" role="group" aria-label="Komunitas" hidden><button id="cmKel" aria-pressed="true">Keluarga</button><button id="cmOrg" aria-pressed="false">Organisasi</button></div><div class="seg treeonly" role="group" aria-label="Tampilan pohon">')
# ===== Pengaturan (Terdekat/Semua pindah ke sini) & ketuk orang di Pohon = chat =====
rep('<div class="seg treeonly" role="group" aria-label="Tampilan pohon"><button id="fNear" aria-pressed="true">Terdekat</button><button id="fAll" aria-pressed="false">Semua</button></div>','<div style="display:none"><button id="fNear" aria-pressed="true">Terdekat</button><button id="fAll" aria-pressed="false">Semua</button></div>')
rep('<button class="btn" id="privBtn">Privasi saya</button>','<button class="btn" id="privBtn">Privasi saya</button><button class="btn ico" id="setBtn" aria-label="Pengaturan" title="Pengaturan"><svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-1.8-.3 1.7 1.7 0 0 0-1 1.5V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-1.1-1.5 1.7 1.7 0 0 0-1.8.3l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1a1.7 1.7 0 0 0 .3-1.8 1.7 1.7 0 0 0-1.5-1H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.5-1.1 1.7 1.7 0 0 0-.3-1.8l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1a1.7 1.7 0 0 0 1.8.3H9a1.7 1.7 0 0 0 1-1.5V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 1 1.5 1.7 1.7 0 0 0 1.8-.3l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1a1.7 1.7 0 0 0-.3 1.8V9a1.7 1.7 0 0 0 1.5 1H21a2 2 0 1 1 0 4h-.1a1.7 1.7 0 0 0-1.5 1z"/></svg></button>')
rep("let focus=true,expanded=new Set(),CLOSE=new Set();","let focus=(()=>{try{return localStorage.getItem('pt-focus')!=='all'}catch(e){return true}})(),expanded=new Set(),CLOSE=new Set();")
rep("function setFocus(f){focus=f;","function settings(){open(`<h3 style=\"margin:0 40px 4px 0\">Pengaturan</h3><form class=\"fm\" onsubmit=\"return false\"><label>Pohon keluarga menampilkan</label>\n <label style=\"display:flex;gap:10px;align-items:center;font-weight:400;margin:6px 0\"><input type=\"radio\" name=\"sfoc\" value=\"near\" ${focus?'checked':''} style=\"width:22px;height:22px;flex:none;margin:0\"> Keluarga terdekat saja (disarankan)</label>\n <label style=\"display:flex;gap:10px;align-items:center;font-weight:400;margin:6px 0\"><input type=\"radio\" name=\"sfoc\" value=\"all\" ${focus?'':'checked'} style=\"width:22px;height:22px;flex:none;margin:0\"> Semua anggota trah</label>\n <p class=\"hint\">Keluarga yang jauh tetap bisa dibuka dengan mengetuk kotak bergaris di pohon.</p>\n <div class=\"acts\"><button class=\"btn\" type=\"button\" id=\"setPriv\">Privasi saya</button><button class=\"btn pri\" type=\"button\" data-x>Selesai</button></div></form>`)}\naddEventListener('change',e=>{if(e.target.name==='sfoc'){const f=e.target.value==='near';try{localStorage.setItem('pt-focus',f?'near':'all')}catch(er){}setFocus(f)}});\ndocument.addEventListener('click',e=>{if(e.target.closest('#setBtn')){settings();return}if(e.target.closest('#setPriv')){privacy()}});\nfunction setFocus(f){focus=f;")
rep(" const n=e.target.closest('.nd,.row,.rn');if(n&&n.dataset.id){detail(n.dataset.id);return}"," const nd=e.target.closest('.nd');if(nd&&nd.dataset.id){const id=nd.dataset.id;P[id]&&id!==ego&&vs(id)==='ok'?openChat(pairKey(ego,id)):detail(id);return}\n const n=e.target.closest('.row,.rn');if(n&&n.dataset.id){detail(n.dataset.id);return}")
# ===== Privasi pindah ke Pengaturan; navigasi gelembung pakai tombol kembali, ketuk area kosong, dan tombol kembali HP =====
rep('<button class="btn" id="privBtn">Privasi saya</button>','')
rep("""$('#crumb').innerHTML=`${lvl?'<button data-bk="0">Semua</button>':'<b>Semua</b>'}`+bpath.map((u,i)=>`<span>›</span>${i===lvl-1?`<b>${esc(uName(u,i))}</b>`:`<button data-bk="${i+1}">${esc(uName(u,i))}</button>`}`).join('');""",
"""{const up=lvl>1?uName(bpath[lvl-2],lvl-2):'Semua';$('#crumb').innerHTML=`${lvl?`<button class="bback" data-bk="${lvl-1}" aria-label="Kembali ke ${esc(up)}" title="Kembali ke ${esc(up)}"><svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M15 5l-7 7 7 7"/></svg></button>`:''}<div class="btit"><b>${esc(lvl?uName(cur,lvl-1):'Semua komunitas')}</b>${lvl?`<small>di ${esc(up)}</small>`:''}</div>`}""")
rep("\n if(!radRO){radRO=","\n if(lvl)$('#bhint').textContent+='. Ketuk area kosong untuk keluar satu tingkat.';\n if(!radRO){radRO=")
rep("function bubIn(u,el){const b=$('#rad').getBoundingClientRect(),r=el.getBoundingClientRect();bpath=[...(bpath||[]),u];","let bubHist=0;\nfunction bubUp(){const n=(bpath||[]).length;if(!n)return;if(bubHist>0){history.back()}else bubTo(n-1)}\naddEventListener('popstate',()=>{if(bubHist>0)bubHist--;if(document.body.classList.contains('vrad')&&bpath&&bpath.length)bubTo(bpath.length-1)});\ndocument.addEventListener('click',e=>{if(picking)return;const bk=e.target.closest('.bback');if(bk){e.stopImmediatePropagation();bubUp();return}if(e.target.closest('#rad')&&!e.target.closest('.bu,.bpn,button,a')&&bpath&&bpath.length){bubUp()}},true);\nfunction bubIn(u,el){const b=$('#rad').getBoundingClientRect(),r=el.getBoundingClientRect();bpath=[...(bpath||[]),u];try{history.pushState({bub:bpath.length},'');bubHist++}catch(er){}")
rep("\n.more{bord","\n.crumb{flex-wrap:nowrap;gap:12px;min-height:52px}.crumb .bback{flex:none;width:46px;height:46px;border-radius:50%;border:1px solid var(--bd);background:var(--card);color:inherit;display:inline-flex;align-items:center;justify-content:center;text-decoration:none;padding:0}\n.crumb .btit{min-width:0}.crumb .btit b{display:block;padding:0;font-size:17px;line-height:1.25;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}.crumb .btit small{display:block;color:var(--mut);font-size:13px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}\n.more{bord")
rep("bpath=bpath.filter(u=>u.startsWith('ou:')?ORG[u.slice(3)]:P[u.slice(2)]);","bpath=bpath.filter(u=>u.startsWith('ou:')?ORG[u.slice(3)]:P[u.slice(2)]);if(bpath.length&&!rootUnits().includes(bpath[0]))bpath=pathToEgo();")
rep("\n.more{bord","\n[hidden]{display:none!important}\n.more{bord")
# ===== Hapus fitur "Lihat sebagai" keluarga: sudut pandang selalu pemilik akun =====
rep('<div class="me-bar"><label for="ego">Lihat sebagai</label>','<div class="me-bar" hidden><label for="ego">Lihat sebagai</label>')
rep("function egoFix(){if(firstEgo&&me){ego=me;firstEgo=false;return}","function egoFix(){if(me&&P[me]){ego=me;firstEgo=false;return}if(firstEgo&&me){ego=me;firstEgo=false;return}")
rep("function setEgo(id){ego=id;","function setEgo(id){if(me&&P[me])id=me;ego=id;")
rep("${id!==ego?`<button class=\"btn\" data-be=\"${esc(id)}\">Lihat sebagai ${esc(pn(p))}</button>`:''}","")
rep("<li><b>Lihat sebagai</b> di bagian atas mengganti sudut pandang, untuk melihat sebutan dari mata orang lain. Pesan tetap hanya bisa dikirim sebagai diri sendiri.</li>\n","")
rep('<button class="btn" data-ovw="${esc(id)}">Lihat struktur dari sudut ${esc(pn(p))}</button>','')
# ===== Mode edit (ganti tombol Atur struktur): tombol Edit, tahan lama, goyang =====
EDITMOD=open(os.path.join(SRC,'edit_mod.js')).read()
rep("render(false);setTimeout(connect,0);",EDITMOD+"\nrender(false);setTimeout(connect,0);")
rep('<div class="radwrap radonly">','<div class="edbar"><p id="edHint"></p><button class="btn" id="editBtn" hidden aria-pressed="false"></button></div>\n  <div class="radwrap radonly">')
rep("\n if(!radRO){radRO=","\n if(typeof edUI==='function')edUI();\n if(!radRO){radRO=")
rep("\n.more{bord","""\n.edbar{display:flex;justify-content:flex-end;align-items:center;gap:10px;padding:8px max(5vw,16px) 0}.edbar p{margin:0;flex:1;font-size:13px;color:var(--mut)}
#editBtn{display:inline-flex;gap:6px;align-items:center;min-height:40px;padding:6px 14px}body.editing #editBtn{background:var(--acc);border-color:var(--acc);color:#1b1206;font-weight:800}
.nd,.bpn,.bu,.ou-n{-webkit-touch-callout:none;-webkit-user-select:none;user-select:none}
@keyframes wig{from{rotate:-1.6deg}to{rotate:1.6deg}}
body.editing .nd,body.editing .bpn,body.editing .ou-n{animation:wig .2s ease-in-out infinite alternate}
body.editing li:nth-child(2n)>.nd,body.editing .bpn:nth-child(2n),body.editing .cp>.nd:nth-child(2n){animation-delay:-.1s}
body.editing .ou-n{cursor:pointer;text-decoration:underline dotted}
@media (prefers-reduced-motion:reduce){body.editing .nd,body.editing .bpn,body.editing .ou-n{animation:none;outline:2px dashed var(--acc);outline-offset:3px}}
.more{bord""")
rep("render(true);if(!id&&!wasClaim)setTimeout(()=>detail(p.id),50)}","render(true);if(!id&&!wasClaim&&!(typeof EDIT!=='undefined'&&EDIT))setTimeout(()=>detail(p.id),50)}")
# ===== Tombol Edit dibuat kecil mengambang; pita petunjuk hanya saat mode edit =====
rep("\n.more{bord","""\n.edbar{position:relative;height:0;padding:0;z-index:6}.edbar p{display:none}
.edbar #editBtn{position:absolute;right:max(5vw,16px);top:6px;width:46px;height:46px;min-height:0;border-radius:50%;padding:0;justify-content:center;box-shadow:0 2px 10px light-dark(#0002,#0008)}
.edbar #editBtn span{display:none}.crumb{padding-right:76px}
body.editing .edbar{position:sticky;top:0;height:auto;display:flex;align-items:center;gap:10px;padding:8px max(5vw,16px);background:color-mix(in srgb,var(--acc) 20%,var(--card));border-bottom:1px solid var(--bd)}
body.editing .edbar p{display:block}
body.editing .edbar #editBtn{position:static;width:auto;height:40px;border-radius:999px;padding:6px 14px;box-shadow:none}
body.editing .edbar #editBtn span{display:inline}
.more{bord""")
# ===== Mode edit hanya dari Pengaturan (tidak ada tombol pensil di bagan, tidak ada tahan lama) =====
rep('<div class="acts"><button class="btn" type="button" id="setPriv">Privasi saya</button>','${(typeof canEditCtx===\'function\'&&canEditCtx())?`<label>Ubah data</label><button class="btn" type="button" id="setEdit" style="width:100%;text-align:left">✎ ${inOrgCtx()?\'Ubah struktur kantor\':\'Ubah silsilah keluarga\'}</button><p class="hint">Kartu akan bergoyang. Ketuk orang untuk mengubah atau menambah keluarganya, lalu ketuk <b>Selesai</b>.</p>`:\'\'}<div class="acts"><button class="btn" type="button" id="setPriv">Privasi saya</button>')
# ===== Saran edit (usulan) + riwayat & urungkan =====
USULMOD=open(os.path.join(SRC,'usul_mod.js')).read()
rep("render(false);setTimeout(connect,0);",USULMOD+"\nrender(false);setTimeout(connect,0);")
rep("""function commit(before){const after=snap();const ch=Object.keys(after).filter(k=>after[k]!==before[k]),rm=Object.keys(before).filter(k=>!(k in after));
 if(!S)return;status('Menyimpan…');
 busy=busy.then(async()=>{try{for(const k of ch)await S.set('people',k,JSON.parse(after[k]));for(const k of rm)await S.del('people',k);status('Tersimpan · terlihat juga di HP keluarga')}catch(e){status(errMsg(e))}})}""",
"""function commit(before,opt){opt=opt||{};const after=snap();const ch=Object.keys(after).filter(k=>after[k]!==before[k]),rm=Object.keys(before).filter(k=>!(k in after));
 if(!S||(!ch.length&&!rm.length))return;
 if(!opt.direct&&me&&typeof isAdm==='function'&&!isAdm()){propose(before,after,ch,rm);return}
 status('Menyimpan…');const prev={},next={};ch.forEach(k=>{prev[k]=before[k]?JSON.parse(before[k]):null;next[k]=JSON.parse(after[k])});rm.forEach(k=>{prev[k]=JSON.parse(before[k]);next[k]=null});
 busy=busy.then(async()=>{try{for(const k of ch)await S.set('people',k,JSON.parse(after[k]));for(const k of rm)await S.del('people',k);histAdd(prev,next,opt.via||'langsung');status('Tersimpan · terlihat juga di HP keluarga')}catch(e){status(errMsg(e))}})}""")
rep("if(fixCycles()&&canWrite)commit(bf)","if(fixCycles()&&canWrite&&isAdm())commit(bf,{via:'perbaikan otomatis'})")
rep("P[pid]=p;commit(before)}","P[pid]=p;commit(before,{direct:true,via:'pendaftaran'})}")
rep("commit(before);close();const wasClaim=cl","commit(before,{direct:claimAfterAdd});close();const wasClaim=cl")
rep("setTimeout(()=>detail(p.id),50)}","setTimeout(()=>P[p.id]&&detail(p.id),50)}")
rep("S.sub('requests',list=>{","S.sub('proposals',list=>{PROPS=list;if(!me)return;drawStrip();if(!$('#sh').hidden&&$('#shb h3')&&$('#shb h3').textContent==='Usulan perubahan')propList()},()=>{});\n S.sub('history',list=>{HIST=list},()=>{});\n S.sub('requests',list=>{")
rep('+(pv?`<button class="ch" id="verBtn">','+(propTodo().length?`<button class="ch" id="propBtn"><em class="bdg">${propTodo().length}</em><span class="av" style="background:#6b4fa0">✎</span><span class="lb">Usulan</span></button>`:\'\')+(pv?`<button class="ch" id="verBtn">')
rep('<div class="acts"><button class="btn" type="button" id="setPriv">','<label>Perubahan silsilah</label><div class="acts" style="margin-top:0"><button class="btn" type="button" id="setProp">Usulan perubahan${propTodo().length?` (${propTodo().length})`:\'\'}</button><button class="btn" type="button" id="setHist">Riwayat perubahan</button></div><div class="acts"><button class="btn" type="button" id="setPriv">')
rep("\n.more{bord","\n.pc{border:1px solid var(--bd);border-radius:12px;padding:10px 12px;margin:8px 0;background:var(--card)}.pl{margin:6px 0 4px;padding-left:18px;font-size:14px;line-height:1.4}.pc .acts{margin-top:6px}\n.more{bord")
# ===== Ketuk orang kantor (Pohon/Gelembung organisasi) = langsung chat =====
rep("const bp=e.target.closest('.bpn');if(bp){const id=bp.dataset.id;id===ego||vs(id)!=='ok'?detail(id):openChat(pairKey(ego,id));return}","const bp=e.target.closest('.bpn');if(bp){const id=bp.dataset.id;id!==ego&&(vs(id)==='ok'||isOrgP(id)||inOrgCtx())?openChat(pairKey(ego,id)):detail(id);return}")
rep("const nd=e.target.closest('.nd');if(nd&&nd.dataset.id){const id=nd.dataset.id;P[id]&&id!==ego&&vs(id)==='ok'?openChat(pairKey(ego,id)):detail(id);return}","const nd=e.target.closest('.nd');if(nd&&nd.dataset.id){const id=nd.dataset.id;id!==ego&&((P[id]&&vs(id)==='ok')||isOrgP(id)||inOrgCtx())?openChat(pairKey(ego,id)):detail(id);return}")
rep(" ${i.dm?'':`<div class=\"mem\">${chips}</div>`}\n ${note}"," ${i.dm&&!ACC.some(a=>a.pid===i.other)?`<p class=\"mini\" style=\"padding:6px 10px;margin:6px 0;border-radius:10px;background:color-mix(in srgb,var(--acc) 16%,var(--card))\">${esc(pn(PX(i.other)))} belum punya akun di aplikasi ini. Pesan tetap tersimpan dan bisa dibaca setelah ${PX(i.other).g==='P'?'ia':'ia'} bergabung.</p>`:''}\n ${i.dm?'':`<div class=\"mem\">${chips}</div>`}\n ${note}")
# ===== Pengaturan: pilihan Terdekat/Semua dihapus (selalu Terdekat); tombol "Ubah struktur" =====
rep("""<label>Pohon keluarga menampilkan</label>
 <label style="display:flex;gap:10px;align-items:center;font-weight:400;margin:6px 0"><input type="radio" name="sfoc" value="near" ${focus?'checked':''} style="width:22px;height:22px;flex:none;margin:0"> Keluarga terdekat saja (disarankan)</label>
 <label style="display:flex;gap:10px;align-items:center;font-weight:400;margin:6px 0"><input type="radio" name="sfoc" value="all" ${focus?'':'checked'} style="width:22px;height:22px;flex:none;margin:0"> Semua anggota trah</label>
 <p class="hint">Keluarga yang jauh tetap bisa dibuka dengan mengetuk kotak bergaris di pohon.</p>
 ""","")
rep("✎ ${inOrgCtx()?'Ubah struktur kantor':'Ubah silsilah keluarga'}","✎ Ubah struktur")
rep("let focus=(()=>{try{return localStorage.getItem('pt-focus')!=='all'}catch(e){return true}})(),","let focus=true,")
import time as _t
a=a.replace('__V__',str(int(_t.time())))
open(os.path.join(ROOT,'index.html'),'w').write(a)
print('ok',len(a))
