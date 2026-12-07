// ===== Saran edit (usulan) + riwayat & urungkan =====
// Anggota biasa: perubahan silsilah menjadi USULAN, berlaku setelah disetujui 1 pengurus atau 2 anggota lain.
// Pengurus: perubahan langsung berlaku. Semua perubahan yang berlaku dicatat di RIWAYAT; pengurus bisa mengurungkan.
let PROPS=[],HIST=[];
const FLB={n:'Nama lengkap',p:'Panggilan',g:'Jenis kelamin',b:'Tahun lahir',o:'Anak ke-',d:'Tahun wafat',f:'Bapak',m:'Ibu',s:'Suami/istri',ex:'Pasangan terdahulu'};
function nmOf(id,alt){const x=P[id]||(alt&&alt[id]);return x?pn(x):'(orang terhapus)'}
function fv(k,v,alt){if(v==null||v===''||(Array.isArray(v)&&!v.length))return'(kosong)';if(k==='g')return v==='L'?'Laki-laki':'Perempuan';if(k==='f'||k==='m'||k==='s')return nmOf(v,alt);if(k==='ex')return v.map(x=>nmOf(x,alt)).join(', ');return String(v)}
function chgLines(prev,next){const alt={};for(const k in next||{})if(next[k])alt[k]=next[k];for(const k in prev||{})if(prev[k]&&!alt[k])alt[k]=prev[k];const L=[];
 for(const id of new Set([...Object.keys(prev||{}),...Object.keys(next||{})])){const a=prev&&prev[id],b=next&&next[id];
  if(!a&&b){const r=[];if(b.f)r.push('anak dari '+nmOf(b.f,alt));else if(b.m)r.push('anak dari '+nmOf(b.m,alt));if(b.s)r.push((b.g==='L'?'suami ':'istri ')+nmOf(b.s,alt));L.push(`<b>Tambah</b> ${esc(pn(b))}${r.length?' · '+esc(r.join(', ')):''}`);continue}
  if(a&&!b){L.push(`<b>Hapus</b> ${esc(pn(a))}`);continue}
  const ks=[...new Set([...Object.keys(a),...Object.keys(b)])].filter(k=>JSON.stringify(a[k])!==JSON.stringify(b[k])&&FLB[k]);
  // perubahan pasangan yang otomatis di sisi lain tidak perlu diulang
  if(!ks.length)continue;L.push(`<b>${esc(pn(b))}</b>: `+ks.map(k=>`${FLB[k]} ${esc(fv(k,a[k],alt))} → ${esc(fv(k,b[k],alt))}`).join('; '))}
 return L.length?L:['(tidak ada perubahan berarti)']}
function tAgo(t){const d=(Date.now()-(t||0))/1000;if(d<60)return'baru saja';if(d<3600)return Math.floor(d/60)+' menit lalu';if(d<86400)return Math.floor(d/3600)+' jam lalu';const D=new Date(t);return D.getDate()+'/'+(D.getMonth()+1)+'/'+D.getFullYear()}
function whoN(pid){return pid===me?'Saya':P[pid]?pn(P[pid]):'Anggota'}
function restoreSnap(before){load(Object.entries(before).map(([k,v])=>({id:k,...JSON.parse(v)})))}
function propose(before,after,ch,rm){const changes={},prev={};
 ch.forEach(k=>{changes[k]=JSON.parse(after[k]);prev[k]=before[k]?JSON.parse(before[k]):null});rm.forEach(k=>{changes[k]=null;prev[k]=JSON.parse(before[k])});
 restoreSnap(before);const id='pr'+Date.now();const doc={t:Date.now(),by:me,changes,prev,st:'wait',ok:[],no:[]};
 PROPS=PROPS.filter(x=>x.id!==id).concat([{...doc,id}]);
 S.set('proposals',id,doc).then(()=>status('Usulan terkirim · menunggu persetujuan')).catch(e=>status(errMsg(e)));
 setTimeout(()=>{render(false);open(`<h3 style="margin:0 40px 4px 0">Usulan terkirim</h3><p class="rel">Perubahan ini akan berlaku setelah disetujui <b>pengurus</b> atau <b>2 anggota keluarga</b> lain.</p><ul class="pl">${chgLines(prev,changes).map(x=>`<li>${x}</li>`).join('')}</ul><div class="acts"><button class="btn pri" data-x>Mengerti</button></div>`)},120)}
function histAdd(prev,next,via,extra){const id='h'+Date.now()+Math.floor(Math.random()*1000);S.set('history',id,{t:Date.now(),by:me||null,prev,changes:next,via:via||'langsung',...(extra||{})}).catch(()=>{})}
function propTodo(){if(!me)return[];return PROPS.filter(r=>r.st==='wait'&&r.by!==me&&!(r.ok||[]).includes(me)&&!(r.no||[]).includes(me))}
function propMine(){return PROPS.filter(r=>r.st==='wait'&&r.by===me)}
function conflictOf(r){return Object.keys(r.prev||{}).some(k=>{const cur=P[k]?JSON.stringify(clean(P[k])):null,pv=r.prev[k]?JSON.stringify(clean({...r.prev[k]})):null;return cur!==pv})}
async function applyProp(r,okList){for(const k in r.changes){const v=r.changes[k];if(v)await S.set('people',k,v);else await S.del('people',k)}
 histAdd(r.prev,r.changes,'usulan',{prop:r.id,proposer:r.by,ok:okList});await S.merge('proposals',r.id,{st:'ok',ok:okList,done:Date.now()})}
async function voteProp(id,yes){const r=PROPS.find(x=>x.id===id);if(!r||r.st!=='wait')return;const adm=isAdm();
 const ok=[...new Set([...(r.ok||[]),...(yes?[me]:[])])],no=[...new Set([...(r.no||[]),...(yes?[]:[me])])];
 try{if(yes&&(adm||ok.length>=2)){await applyProp(r,ok);status('Usulan disetujui dan diterapkan')}
  else if(!yes&&(adm||no.length>=2)){await S.merge('proposals',id,{st:'no',no,done:Date.now()});status('Usulan ditolak')}
  else{await S.merge('proposals',id,{ok,no});status(yes?'Persetujuan Anda tercatat · butuh 1 lagi':'Penolakan Anda tercatat')}}catch(e){status(errMsg(e))}}
function propList(){const todo=propTodo(),mine=propMine(),done=PROPS.filter(r=>r.st!=='wait').sort((a,b)=>(b.done||b.t)-(a.done||a.t)).slice(0,10);
 const card=(r,act)=>`<div class="pc"><p class="mini" style="padding:0">${esc(whoN(r.by))} · ${tAgo(r.t)}${r.st==='wait'?` · disetujui ${(r.ok||[]).length}${isAdm()?'':' dari 2'}`:r.st==='ok'?' · <b>diterapkan</b>':' · <b>ditolak</b>'}</p><ul class="pl">${chgLines(r.prev,r.changes).map(x=>`<li>${x}</li>`).join('')}</ul>${r.st==='wait'&&conflictOf(r)?'<p class="hint" style="color:var(--warn,#b45309)">Data sudah berubah sejak usulan ini dibuat. Periksa dulu sebelum menyetujui.</p>':''}${act||''}</div>`;
 open(`<h3 style="margin:0 40px 4px 0">Usulan perubahan</h3><p class="rel">${isAdm()?'Sebagai pengurus, satu persetujuan Anda langsung menerapkan usulan.':'Usulan berlaku setelah disetujui pengurus atau 2 anggota.'}</p>
 ${todo.length?'<h4>Perlu tanggapan Anda</h4>'+todo.map(r=>card(r,`<div class="acts"><button class="btn pri" data-pv="${esc(r.id)}:1">Setujui</button><button class="btn" data-pv="${esc(r.id)}:0">Tolak</button></div>`)).join(''):''}
 ${mine.length?'<h4>Usulan saya</h4>'+mine.map(r=>card(r,`<div class="acts"><button class="btn" data-pc="${esc(r.id)}">Batalkan usulan</button></div>`)).join(''):''}
 ${done.length?'<h4>Sudah selesai</h4>'+done.map(r=>card(r)).join(''):''}
 ${!todo.length&&!mine.length&&!done.length?'<p class="mini" style="padding:0">Belum ada usulan.</p>':''}`)}
function histList(){const H=[...HIST].sort((a,b)=>b.t-a.t).slice(0,40);
 open(`<h3 style="margin:0 40px 4px 0">Riwayat perubahan</h3><p class="rel">Perubahan silsilah terbaru.${isAdm()?' Sebagai pengurus, Anda bisa mengurungkan perubahan.':''}</p>
 ${H.length?H.map(h=>`<div class="pc"><p class="mini" style="padding:0">${esc(whoN(h.by))}${h.via==='usulan'?` (usulan ${esc(whoN(h.proposer))})`:h.via==='urungkan'?' · mengurungkan':h.via==='pendaftaran'?' · pendaftaran anggota':''} · ${tAgo(h.t)}</p><ul class="pl">${chgLines(h.prev,h.changes).map(x=>`<li>${x}</li>`).join('')}</ul>${isAdm()&&!h.undone?`<div class="acts"><button class="btn" data-hu="${esc(h.id)}">Urungkan</button></div>`:h.undone?'<p class="mini" style="padding:0">Sudah diurungkan</p>':''}</div>`).join(''):'<p class="mini" style="padding:0">Belum ada riwayat.</p>'}`)}
function undoHist(id){const h=HIST.find(x=>x.id===id);if(!h||!isAdm())return;const before=snap();
 for(const k in h.prev){const v=h.prev[k];if(v)P[k]={...v,id:k};else delete P[k]}
 load(Object.values(P));commit(before,{direct:true,via:'urungkan'});S.merge('history',id,{undone:Date.now()}).catch(()=>{});render(false);setTimeout(histList,200)}
document.addEventListener('click',e=>{const t=e.target;
 if(t.closest('#propBtn')||t.closest('#setProp')){propList();return}
 if(t.closest('#setHist')){histList();return}
 const pv=t.closest('[data-pv]');if(pv){pv.disabled=true;const[id,y]=pv.dataset.pv.split(':');voteProp(id,y==='1').then(()=>setTimeout(propList,250));return}
 const pc=t.closest('[data-pc]');if(pc){S.del('proposals',pc.dataset.pc).then(()=>setTimeout(propList,250)).catch(er=>status(errMsg(er)));return}
 const hu=t.closest('[data-hu]');if(hu){hu.disabled=true;undoHist(hu.dataset.hu)}});
