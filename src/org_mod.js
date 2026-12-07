const ODOC={};
let ORGL=[],orgView=false,OEGO=null;
const oe=()=>OEGO&&PX(OEGO)&&HOME[OEGO]?OEGO:ego;
function rebuildOrg(){for(const o of[ORG,OP,HOME,UPAR,ODOC])for(const k in o)delete o[k];
 const U=ORGL.filter(d=>d.k==='unit'),M=ORGL.filter(d=>d.k==='person');
 U.forEach(d=>ORG[d.id]={name:d.name||'Unit',role:d.role||('Kepala '+(d.name||'unit')),parent:d.parent||null,head:null,staff:[],kids:[]});
 Object.keys(ORG).forEach(u=>{if(u==='root')return;let pa=ORG[u].parent;if(!pa||!ORG[pa]||pa===u)pa=ORG.root?'root':null;ORG[u].parent=pa;if(pa)ORG[pa].kids.push(u)});
 M.forEach(d=>{const id=d.link?(P[d.link]?d.link:null):d.id;if(!id)return;if(!d.link)OP[id]={id,n:d.n||d.p||'?',p:d.p,g:d.g||'L',doc:d.id};ODOC[id]=d.id;const X=ORG[d.u];if(!X)return;if(d.lead&&!X.head)X.head=id;else X.staff.push(id)});
 Object.keys(ORG).forEach(u=>{const X=ORG[u];X.kids.sort((a,b)=>ORG[a].name.localeCompare(ORG[b].name));X.staff.sort((a,b)=>pn(PX(a)).localeCompare(pn(PX(b))));if(X.head)HOME[X.head]=u;X.staff.forEach(s=>HOME[s]=u);X.kids.forEach(c=>UPAR[c]=u)});
 // buang unit yatim yang membentuk lingkaran
 Object.keys(UPAR).forEach(c=>{const seen=new Set();let x=c;while(x&&!seen.has(x)){seen.add(x);x=UPAR[x]}if(x){delete UPAR[c]}});
 orgUI()}
function isAdm(){return!!(user&&isAdminEmail(user.email))}
function inOrgCtx(){const rad=document.body.classList.contains('vrad'),bl=bpath&&bpath.length?bpath[bpath.length-1]:'';return!!ORG.root&&(rad?String(bl).startsWith('ou:'):orgView)}
function orgUI(){const b=$('#orgBtn'),sg=$('#cmSeg');if(b){b.hidden=!isAdm()||(!!ORG.root&&!inOrgCtx());b.textContent=ORG.root?'Atur struktur':'+ Buat organisasi'}if(sg)sg.hidden=!ORG.root;if(!ORG.root)orgView=false;if(sg){const o=document.body.classList.contains('vrad')?inOrgCtx():orgView;$('#cmKel').setAttribute('aria-pressed',!o);$('#cmOrg').setAttribute('aria-pressed',o)}
 document.body.classList.toggle('orgv',orgView)}
function onode(id){const p=PX(id);if(!p)return'';const isMe=id===oe(),inS=!!HOME[oe()],lab=isMe?(id===ego?'Saya':'Sudut pandang'):inS?orgRel(id).short:'';
 return `<button class="nd ${p.g}${isMe?' me':''}" data-id="${esc(id)}"><span class="av">${esc(ini(p.n))}</span><b>${esc(pn(p))}</b><small>${esc(roleOf(id))}</small>${lab?`<em class="tag t-org">${esc(lab)}</em>`:''}</button>`}
function orgLi(u){const U=ORG[u];const st=U.staff.length?`<ul>${U.staff.map(x=>`<li>${onode(x)}</li>`).join('')}</ul>`:'';
 const inner=U.head?`<ul><li>${onode(U.head)}${st}</li></ul>`:st?st:'<p class="mini" style="padding:4px 8px">Belum ada orang</p>';
 return `<li><div class="ou-box"><div class="ou-n">${esc(U.name)}</div>${inner}</div>${U.kids.length?`<ul>${U.kids.map(orgLi).join('')}</ul>`:''}</li>`}
function oegSel(){const opts=Object.keys(HOME).filter(x=>PX(x)).sort((a,b)=>pn(PX(a)).localeCompare(pn(PX(b))));
 return `<select id="oeg">${HOME[ego]?'':'<option value="">— Saya (belum masuk struktur) —</option>'}${opts.map(x=>`<option value="${esc(x)}"${x===oe()?' selected':''}>${esc(pn(PX(x)))} · ${esc(roleOf(x))}</option>`).join('')}</select>`}
function drawOrgTree(){const o=oe();
 const sel=o!==ego&&PX(o)?`<div class="ovw">Dilihat dari sudut ${esc(pn(PX(o)))} <button class="btn" data-ovback style="padding:6px 12px;min-height:36px;font-size:13px">Kembali ke saya</button></div>`:'';
 $('#tree').innerHTML=sel+`<ul>${orgLi('root')}</ul>`;
 if(zoom==null){const w=$('#tree').scrollWidth,cw=$('#tw').clientWidth;zoom=Math.max(.55,Math.min(1,cw/w))}$('#tree').style.zoom=zoom}
addEventListener('change',e=>{if(e.target.id==='oeg'){OEGO=e.target.value||null;close();setOrgView(true);drawRad()}});
function setOrgView(v){orgView=v&&!!ORG.root;zoom=null;if(document.body.classList.contains('vrad')){const p=pathToEgo(orgView?1:0);bpath=p.length?p:(orgView?['ou:root']:null);drawRad()}orgUI();drawTree();requestAnimationFrame(center)}
// ---- Pengelolaan struktur (pengurus) ----
function oDescUnits(u){const s=new Set([u]);let ch=true;while(ch){ch=false;Object.keys(ORG).forEach(x=>{if(!s.has(x)&&s.has(ORG[x].parent)){s.add(x);ch=true}})}return s}
function orgMgr(){if(!ORG.root){open(`<h3 style="margin:0 40px 4px 0">Buat struktur organisasi</h3><p class="rel">Uji coba: pakai nama samaran dulu. Hanya pengurus yang bisa melihat bagian ini.</p>
 <form class="fm" id="ofRoot"><label for="on">Nama organisasi</label><input id="on" placeholder="Misal: Kantor Cabang Contoh" autocomplete="off"><label for="or">Jabatan pimpinannya</label><input id="or" placeholder="Misal: Pemimpin Cabang" autocomplete="off"><p class="err" id="oer"></p><div class="acts"><button class="btn pri" type="submit">Buat</button><button class="btn" type="button" data-x>Batal</button></div></form>`);return}
 const row=(u,d)=>{const U=ORG[u],ppl=[U.head,...U.staff].filter(Boolean);
  return `<div class="om-u" style="margin-left:${d*14}px"><div class="om-h"><b>${esc(U.name)}</b><small>${esc(U.role)}</small></div>
  <div class="om-p">${ppl.map(x=>`<button class="chip" data-oper="${esc(ODOC[x]||'')}">${x===U.head?'★ ':''}${esc(pn(PX(x)))}</button>`).join('')||'<span class="mini" style="padding:0">Belum ada orang</span>'}</div>
  <div class="om-a"><button class="btn" data-oadd="${esc(u)}">+ Orang</button><button class="btn" data-osub="${esc(u)}">+ Sub-unit</button><button class="btn" data-oued="${esc(u)}">Ubah unit</button></div></div>`+U.kids.map(k=>row(k,d+1)).join('')};
 open(`<h3 style="margin:0 40px 4px 0">Struktur organisasi</h3><p class="rel">★ = kepala unit. Ketuk nama untuk mengubah atau memindahkan orang (mutasi).</p>${row('root',0)}
 <div class="om-x" style="margin-top:18px;border-top:1px solid var(--line);padding-top:12px"><div class="om-h"><b>Periksa sudut pandang</b><small>Lihat sebutan di bagan dari mata orang lain, untuk mengecek struktur sudah benar.</small></div><div style="margin-top:8px">${oegSel()}</div></div>`)}
function unitOpts(sel,exclude){const ex=exclude||new Set();const out=[];const walk=(u,d)=>{if(ex.has(u))return;out.push(`<option value="${esc(u)}"${u===sel?' selected':''}>${'— '.repeat(d)}${esc(ORG[u].name)}</option>`);ORG[u].kids.forEach(k=>walk(k,d+1))};walk('root',0);return out.join('')}
function unitForm(id,parent){const U=id?ORG[id]:{name:'',role:''};const isRoot=id==='root';
 open(`<h3 style="margin:0 40px 4px 0">${id?'Ubah unit':'Tambah sub-unit'}</h3><form class="fm" id="ofUnit" data-id="${esc(id||'')}">
 <label for="on">Nama unit</label><input id="on" value="${esc(U.name)}" placeholder="Misal: Bidang Pengadaan" autocomplete="off">
 <label for="or">Jabatan kepala unit</label><input id="or" value="${esc(U.role)}" placeholder="Misal: Kepala Bidang Pengadaan" autocomplete="off">
 ${isRoot?'':`<label for="opa">Di bawah unit</label><select id="opa">${unitOpts(id?U.parent:parent,id?oDescUnits(id):null)}</select>`}
 <p class="err" id="oer"></p><div class="acts"><button class="btn pri" type="submit">Simpan</button>${id&&!isRoot?'<button class="btn del" type="button" data-odelu="'+esc(id)+'">Hapus unit</button>':''}<button class="btn" type="button" data-x>Batal</button></div></form>`)}
function personForm(doc,unit){const d=doc?ORGL.find(x=>x.id===doc)||{}:{u:unit};const meIn=Object.values(ODOC).includes('L_'+me);
 open(`<h3 style="margin:0 40px 4px 0">${doc?'Ubah data orang':'Tambah orang ke '+esc(ORG.root.name)}</h3><form class="fm" id="ofPer" data-id="${esc(doc||'')}">
 ${doc?'':`<label for="owho">Siapa</label><select id="owho"><option value="new">Orang lain (isi nama di bawah)</option>${meIn?'':`<option value="me">Saya sendiri (${esc(pn(P[me]))})</option>`}</select>`}
 <div id="oNew"${d.link?' hidden':''}><label for="ok">Nama panggilan</label><input id="ok" value="${esc(d.p||'')}" autocomplete="off"><label for="ofn">Nama lengkap (kalau tahu)</label><input id="ofn" value="${esc(d.n&&d.n!==d.p?d.n:'')}" autocomplete="off">
 <label for="og">Jenis kelamin</label><select id="og"><option value="L"${d.g!=='P'?' selected':''}>Laki-laki</option><option value="P"${d.g==='P'?' selected':''}>Perempuan</option></select></div>
 ${d.link?`<p class="rel">${esc(pn(P[d.link]||{n:'?'}))} (terhubung ke kartu di pohon keluarga)</p>`:(doc&&!meIn?`<label style="display:flex;gap:10px;align-items:center;font-weight:400;margin:6px 0"><input type="checkbox" id="oisme" style="width:22px;height:22px;flex:none;margin:0;padding:0"> Ini saya (${esc(pn(P[me]))}) — sambungkan ke kartu saya</label>`:'')}
 <label for="ou">Unit</label><select id="ou">${unitOpts(d.u||'root')}</select><p class="hint">Mutasi = ganti unit di sini.</p>
 <label style="display:flex;gap:10px;align-items:center;font-weight:400;margin:6px 0"><input type="checkbox" id="olead"${d.lead?' checked':''} style="width:22px;height:22px;flex:none;margin:0;padding:0"> Kepala unit ini</label>
 <p class="err" id="oer"></p><div class="acts"><button class="btn pri" type="submit">Simpan</button>${doc?'<button class="btn del" type="button" data-odelp="'+esc(doc)+'">Keluarkan</button>':''}<button class="btn" type="button" data-x>Batal</button></div></form>`)}
addEventListener('change',e=>{if(e.target.id==='owho')$('#oNew').hidden=e.target.value==='me'});
async function oSave(id,doc){ORGL=ORGL.filter(x=>x.id!==id).concat([{...doc,id}]);render(false);try{await S.set('org',id,doc)}catch(er){status(errMsg(er))}}
async function oDel(id){ORGL=ORGL.filter(x=>x.id!==id);render(false);try{await S.del('org',id)}catch(er){status(errMsg(er))}}
document.addEventListener('submit',async e=>{const f=e.target;if(!['ofRoot','ofUnit','ofPer'].includes(f.id))return;e.preventDefault();const er=$('#oer');
 if(f.id==='ofRoot'){const n=$('#on').value.trim();if(!n){er.textContent='Isi nama organisasi.';return}await oSave('root',{k:'unit',name:n,role:$('#or').value.trim()||'Pimpinan'});orgMgr();return}
 if(f.id==='ofUnit'){const n=$('#on').value.trim();if(!n){er.textContent='Isi nama unit.';return}const id=f.dataset.id||('un'+Date.now());const doc={k:'unit',name:n,role:$('#or').value.trim()||('Kepala '+n)};if(id!=='root')doc.parent=$('#opa').value||'root';await oSave(id,doc);orgMgr();return}
 if(f.id==='ofPer'){const id0=f.dataset.id,old=id0?ORGL.find(x=>x.id===id0):null,who=$('#owho')?$('#owho').value:'new',u=$('#ou').value,lead=$('#olead').checked;
  let id,doc;const isMe=$('#oisme')&&$('#oisme').checked;if((who==='me'&&!id0)||isMe){id='L_'+me;doc={k:'person',link:me,u,lead};if(isMe&&id0)await oDel(id0)}else if(old&&old.link){id=id0;doc={...old,u,lead};delete doc.id}
  else{const k=$('#ok').value.trim(),n=$('#ofn').value.trim();if(!k&&!n){er.textContent='Isi nama panggilan atau nama lengkap.';return}id=id0||('o_'+Date.now());doc={k:'person',n:n||k,g:$('#og').value,u,lead};if(k&&k!==(n||k))doc.p=k;else if(k)doc.p=k}
  if(lead){const cur=ORGL.find(x=>x.k==='person'&&x.u===u&&x.lead&&x.id!==id);if(cur){const c2={...cur};delete c2.id;c2.lead=false;await oSave(cur.id,c2)}}
  await oSave(id,doc);orgMgr();return}});
document.addEventListener('click',e=>{const t=e.target;
 if(t.closest('#orgBtn')){orgMgr();return}
 if(t.closest('#cmKel')){setOrgView(false);return}if(t.closest('#cmOrg')){setOrgView(true);return}
 const a=t.closest('[data-oadd]');if(a){personForm(null,a.dataset.oadd);return}
 const sb=t.closest('[data-osub]');if(sb){unitForm(null,sb.dataset.osub);return}
 const ue=t.closest('[data-oued]');if(ue){unitForm(ue.dataset.oued);return}
 const pe=t.closest('[data-oper]');if(pe&&pe.dataset.oper){personForm(pe.dataset.oper);return}
 const du=t.closest('[data-odelu]');if(du){const u=du.dataset.odelu,U=ORG[u];if(U.kids.length||U.head||U.staff.length){$('#oer').textContent='Kosongkan dulu: pindahkan orang dan sub-unitnya ke unit lain.';return}oDel(u).then(orgMgr);return}
 const dp=t.closest('[data-odelp]');if(dp){oDel(dp.dataset.odelp).then(orgMgr);return}
 if(t.closest('[data-ovback]')){OEGO=null;drawTree();drawRad();return}
 const ov=t.closest('[data-ovw]');if(ov){OEGO=ov.dataset.ovw;close();if(!orgView)setOrgView(true);else{drawOrgTree()}drawRad();return}
 const oed=t.closest('[data-oedp]');if(oed){personForm(oed.dataset.oedp);return}});
