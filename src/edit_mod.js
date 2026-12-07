// ===== Mode edit: tombol Edit di kanan atas bagan, tahan lama untuk masuk, kartu/gelembung bergoyang =====
let EDIT=false,lpT=null,lpX=0,lpY=0,lpFired=false;const LONGPRESS=false; // dimatikan: masuk mode edit hanya lewat Pengaturan
const IC_PEN='<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 20h4L19 9l-4-4L4 16v4z"/><path d="M14 6l4 4"/></svg>';
const IC_OK='<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>';
function canEditCtx(){return inOrgCtx()?isAdm():(!!canWrite&&!!(me&&P[me]))}
function setEdit(on){EDIT=!!on&&canEditCtx();document.body.classList.toggle('editing',EDIT);drawRad();if(!document.body.classList.contains('vrad'))drawTree();edUI()}
function edUI(){const b=$('#editBtn'),h=$('#edHint');if(!b)return;const ok=canEditCtx();if(!ok&&EDIT){EDIT=false;document.body.classList.remove('editing')}
 b.hidden=!ok||!EDIT;b.setAttribute('aria-pressed',EDIT);b.setAttribute('aria-label',EDIT?'Selesai mengedit':'Edit');b.title=EDIT?'Selesai mengedit':'Edit (atau tahan lama kartu)';b.innerHTML=EDIT?IC_OK+'<span>Selesai</span>':IC_PEN+'<span>Edit</span>';
 if(h)h.textContent=EDIT?(inOrgCtx()?'Ketuk orang atau nama unit untuk mengubah.':(isAdm()?'Ketuk orang untuk mengubah atau menambah keluarganya.':'Ketuk orang untuk mengubah. Perubahan Anda dikirim sebagai usulan.')):'';
 const ba=$('#bacts');if(!ba)return;ba.querySelectorAll('.edx').forEach(x=>x.remove());
 if(!EDIT||!document.body.classList.contains('vrad'))return;
 const cur=bpath&&bpath.length?bpath[bpath.length-1]:null;let h2='';
 if(cur&&cur.startsWith('ou:')){const u=cur.slice(3);h2=`<button class="btn edx" data-eou="add:${esc(u)}">+ Orang di unit ini</button><button class="btn edx" data-eou="sub:${esc(u)}">+ Sub-unit</button><button class="btn edx" data-eou="ed:${esc(u)}">Ubah unit ini</button>`}
 else if(cur){const x=cur.slice(2);h2=`<button class="btn edx" data-eadd="anak:${esc(x)}">+ Anak ${esc(coupleN(x))}</button>`}
 else if(isAdm()&&!ORG.root)h2=`<button class="btn edx" data-omgr>+ Buat organisasi</button>`;
 ba.insertAdjacentHTML('afterbegin',h2)}
function selSet(id,v){const s=$(id);if(s&&[...s.options].some(o=>o.value===v)){s.value=v;return true}return false}
function edAdd(kind,id){close();form();const P0=P[id];
 if(kind==='anak'){selSet('#fp',id);if(typeof fillP2==='function')fillP2(false)}
 else if(kind==='sp'){$('#fg').value=P0.g==='L'?'P':'L';if(!(P0.s&&P[P0.s])&&selSet('#fs',id)){}else selSet('#fx',id)}
 else if(kind==='ortu'){selSet('#fc',id)}
 const k=$('#fk');if(k)k.focus()}
function edPerson(id){
 if(isOrgP(id)||(inOrgCtx()&&HOME[id]&&ODOC[id])){omFrom=false;const p=PX(id);
  open(`<h3 style="margin:0 40px 4px 0">${esc(pn(p))}</h3><p class="rel">${esc(roleOf(id))}</p><div class="chacts"><button class="btn pri" data-oper="${esc(ODOC[id])}">Ubah data / pindah unit</button><button class="btn del" data-odelp="${esc(ODOC[id])}">Keluarkan dari organisasi</button></div>`);return}
 const p=P[id];if(!p)return;const t=id===ego?'Saya':term(ego,id).call,kids=kidsOf(id).length,par=p.f&&P[p.f]&&p.m&&P[p.m];
 open(`<h3 style="margin:0 40px 4px 0">${esc(pn(p))}</h3><p class="rel">${esc(t)}</p><div class="chacts">
 <button class="btn pri" data-ed="${esc(id)}">Ubah data</button>
 <button class="btn" data-eadd="anak:${esc(id)}">+ Tambah anak</button>
 <button class="btn" data-eadd="sp:${esc(id)}">+ Tambah ${p.g==='L'?'istri':'suami'}</button>
 ${par?'':`<button class="btn" data-eadd="ortu:${esc(id)}">+ Tambah orang tua</button>`}
 ${kids||id===ego?'':`<button class="btn del" data-del="${esc(id)}">Hapus</button>`}</div>
 ${kids?'<p class="hint">Orang yang punya anak tidak bisa dihapus.</p>':''}`)}
// tahan lama = masuk mode edit
const LPSEL='.nd,.bpn,.bu,.ou-n';
document.addEventListener('pointerdown',e=>{if(!LONGPRESS)return;const el=e.target.closest(LPSEL);if(!el||EDIT||picking)return;lpX=e.clientX;lpY=e.clientY;clearTimeout(lpT);
 lpT=setTimeout(()=>{if(!canEditCtx())return;lpFired=true;try{navigator.vibrate&&navigator.vibrate(25)}catch(er){}setEdit(true)},550)});
['pointerup','pointercancel'].forEach(ev=>document.addEventListener(ev,()=>{clearTimeout(lpT);if(lpFired)setTimeout(()=>lpFired=false,80)}));
document.addEventListener('pointermove',e=>{if(Math.hypot(e.clientX-lpX,e.clientY-lpY)>10)clearTimeout(lpT)});
document.addEventListener('contextmenu',e=>{if(e.target.closest(LPSEL))e.preventDefault()});
// ketukan saat mode edit
document.addEventListener('click',e=>{if(lpFired){lpFired=false;e.preventDefault();e.stopImmediatePropagation();return}
 const t=e.target;
 if(t.closest('#editBtn')){e.stopImmediatePropagation();setEdit(!EDIT);return}
 const ea=t.closest('[data-eadd]');if(ea){e.stopImmediatePropagation();const[k,id]=ea.dataset.eadd.split(':');edAdd(k,id);return}
 const eo=t.closest('[data-eou]');if(eo){e.stopImmediatePropagation();omFrom=false;const[k,u]=eo.dataset.eou.split(':');k==='add'?personForm(null,u):k==='sub'?unitForm(null,u):unitForm(u);return}
 if(t.closest('[data-omgr]')){e.stopImmediatePropagation();orgMgr();return}
 if(!EDIT||picking)return;
 const n=t.closest('.nd,.bpn');if(n&&n.dataset.id){e.preventDefault();e.stopImmediatePropagation();edPerson(n.dataset.id);return}
 const un=t.closest('.ou-n[data-u]');if(un){e.preventDefault();e.stopImmediatePropagation();omFrom=false;const u=un.dataset.u;
  open(`<h3 style="margin:0 40px 4px 0">${esc(ORG[u].name)}</h3><p class="rel">${esc(ORG[u].role)}</p><div class="chacts"><button class="btn pri" data-eou="add:${esc(u)}">+ Orang di unit ini</button><button class="btn" data-eou="sub:${esc(u)}">+ Sub-unit</button><button class="btn" data-eou="ed:${esc(u)}">Ubah unit ini</button></div>`)}},true);
document.addEventListener('keydown',e=>{if(e.key==='Escape'&&EDIT&&$('#sh').hidden)setEdit(false)});

document.addEventListener('click',e=>{if(e.target.closest('#setEdit')){close();setEdit(true);try{window.scrollTo({top:($('.edbar')?.getBoundingClientRect().top||0)+scrollY-80,behavior:'smooth'})}catch(er){}}});
