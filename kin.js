// Logika sebutan kekerabatan Jawa (relatif terhadap "saya")
const SAMPLE=[
{id:'harjo',n:'Harjo Suwito',p:'Harjo',g:'L',b:1930,d:2015},
{id:'marni',n:'Sumarni',p:'Marni',g:'P',b:1934,s:'harjo'},
{id:'bambang',n:'Bambang',g:'L',b:1955,f:'harjo',m:'marni'},
{id:'endang',n:'Endang',g:'P',b:1957,s:'bambang'},
{id:'sri',n:'Sri Wahyuni',p:'Sri',g:'P',b:1958,f:'harjo',m:'marni'},
{id:'joko',n:'Joko Santoso',p:'Joko',g:'L',b:1954,s:'sri'},
{id:'heru',n:'Heru',g:'L',b:1962,f:'harjo',m:'marni'},
{id:'tutik',n:'Tutik',g:'P',b:1965,s:'heru'},
{id:'ani',n:'Ani',g:'P',b:1966,f:'harjo',m:'marni'},
{id:'agus',n:'Agus',g:'L',b:1963,s:'ani'},
{id:'dewi',n:'Dewi',g:'P',b:1980,f:'bambang',m:'endang'},
{id:'rudi',n:'Rudi',g:'L',b:1978,s:'dewi'},
{id:'arif',n:'Arif',g:'L',b:1991,f:'bambang',m:'endang'},
{id:'rina',n:'Rina',g:'P',b:1985,f:'joko',m:'sri'},
{id:'fajar',n:'Fajar',g:'L',b:1983,s:'rina'},
{id:'bayu',n:'Bayu',g:'L',b:1988,f:'joko',m:'sri'},
{id:'putri',n:'Putri',g:'P',b:1987,f:'heru',m:'tutik'},
{id:'dimas',n:'Dimas',g:'L',b:1993,f:'heru',m:'tutik'},
{id:'lukman',n:'Lukman',g:'L',b:1995,f:'agus',m:'ani'},
{id:'kirana',n:'Kirana',g:'P',b:2008,f:'rudi',m:'dewi'},
{id:'raka',n:'Raka',g:'L',b:2011,f:'rudi',m:'dewi'},
{id:'nadia',n:'Nadia',g:'P',b:2014,f:'fajar',m:'rina'}
];
let P={};
function load(list){P={};list.forEach(p=>{P[p.id]={...p};if(p.ex)P[p.id].ex=[...p.ex]});Object.values(P).forEach(p=>{if(p.s&&P[p.s])P[p.s].s=p.id});
 Object.values(P).forEach(p=>{if(!p.ex)return;p.ex=p.ex.filter(x=>P[x]&&x!==p.id&&x!==p.s);p.ex.forEach(x=>{const X=P[x];X.ex=X.ex||[];if(!X.ex.includes(p.id))X.ex.push(p.id)});if(!p.ex.length)delete p.ex});G={}}
const exOf=id=>(P[id]&&P[id].ex||[]).filter(x=>P[x]);
let G={};
function gen(id,seen){seen=seen||new Set();if(G[id]!=null)return G[id];if(seen.has(id))return 0;seen.add(id);const p=P[id];let v;
 if((p.f&&P[p.f])||(p.m&&P[p.m]))v=Math.max(p.f&&P[p.f]?gen(p.f,seen):-1,p.m&&P[p.m]?gen(p.m,seen):-1)+1;
 else if(p.s&&P[p.s]&&(P[p.s].f||P[p.s].m))v=gen(p.s,seen);else v=0;return G[id]=v}
function isOlder(a,b){const A=P[a],B=P[b];const sib=A.f===B.f&&A.m===B.m;if(sib&&A.o&&B.o&&A.o!==B.o)return A.o<B.o;if(A.b&&B.b&&A.b!==B.b)return A.b<B.b;if(A.o&&B.o&&A.o!==B.o)return A.o<B.o;const x=A.b||9999,y=B.b||9999;return x<y||(x===y&&A.n<B.n)}
function ups(id){const dist={[id]:0},prev={},q=[id];while(q.length){const x=q.shift(),p=P[x];for(const k of[p.f,p.m])if(k&&P[k]&&!(k in dist)){dist[k]=dist[x]+1;prev[k]=x;q.push(k)}}return{dist,prev}}
function chain(U,k){const a=[k];let x=k;while(U.prev[x]!==undefined){x=U.prev[x];a.push(x)}return a}
function blood(e,t){const A=ups(e),B=ups(t);let best=null;for(const k in A.dist)if(k in B.dist){const s=A.dist[k]+B.dist[k];if(!best||s<best.s)best={k,s}}
 if(!best)return null;const k=best.k,cE=chain(A,k),cT=chain(B,k);
 return{dE:A.dist[k],dT:B.dist[k],k,brE:cE[1],brT:cT[1],parE:cE[cE.length-2],parT:cT[cT.length-2]}}
const HON=['Mas','Mbak','Dhik','Pakdhe','Budhe','Paklik','Bulik','Mbah','Mbah Kakung','Mbah Putri','Bapak','Ibu','Ibu sambung','Bapak sambung'];
const nk=id=>P[id].p||P[id].n;
function addr(call,name){return HON.includes(call)?call+' '+name:name}
function bterm(e,t,b){const T=P[t],L=T.g==='L',dE=b.dE,dT=b.dT;
 if(dT===0){const call=dE===1?(L?'Bapak':'Ibu'):dE===2?(L?'Mbah Kakung':'Mbah Putri'):(['','','','Mbah Buyut','Mbah Canggah','Mbah Wareng'][dE]||'Leluhur');
  return{call,rel:['','Orang tua','Simbah (kakek/nenek)','Buyut (orang tua simbah)','Canggah (orang tua buyut)','Wareng'][dE]||'Leluhur',cat:'anc',d:dE}}
 if(dE===0){return{call:['','Anak','Putu','Buyut','Canggah','Wareng'][dT]||'Keturunan',rel:['','Anak kandung','Cucu','Cicit','Anak cicit','Cucu cicit'][dT]||'Keturunan',cat:'desc',d:dT}}
 const g=dE-dT,older=isOlder(b.brT,b.brE);
 if(g===0){if(dE===1){const o=isOlder(t,e),E=P[e],half=(E.f&&T.f&&E.f!==T.f)||(E.m&&T.m&&E.m!==T.m);return{call:o?(L?'Mas':'Mbak'):'Dhik',rel:(o?'Kakak':'Adik')+(half?(P[b.k].g==='L'?' seayah':' seibu')+' · beda '+(P[b.k].g==='L'?'ibu':'bapak'):' kandung'),cat:'sib',older:o,d:1,half,hk:half?(P[b.k].g==='L'?'seayah':'seibu'):''}}
  const kind=['','','misan','mindhoan','mentelu'][dE]||'jauh',pt=term(e,b.parT);
  return{call:older?(L?'Mas':'Mbak'):'Dhik',rel:'Sedulur '+kind+' · anak '+addr(pt.call,nk(b.parT)),cat:'sib',older,d:dE}}
 if(g===1){const pk=P[b.parE].g==='L'?'bapak':'ibu';
  const rel=dT===1?(older?'Kakak ':'Adik ')+pk:'Sedulur '+(['','','misan','mindhoan'][dT]||'jauh')+' '+pk;
  return{call:older?(L?'Pakdhe':'Budhe'):(L?'Paklik':'Bulik'),rel,cat:'up1',older}}
 if(g>=2)return{call:g===2?'Mbah':'Mbah Buyut',rel:g===2?'Saudara simbah':'Saudara buyut',cat:'up2'};
 const pt=term(e,b.parT);
 return{call:g===-1?'Ponakan':g===-2?'Putu ponakan':'Buyut ponakan',rel:'Anak dari '+addr(pt.call,nk(b.parT)),cat:'down',d:-g}}
function affine(base,T,sid,ex){const L=T.g==='L',S=P[sid],rel=(L?'Suami':'Istri')+(ex?' terdahulu':'')+' dari '+addr(base.call,nk(sid));let call=base.call,cat='aff';
 switch(base.cat){
  case'anc':call=base.d===1?(ex?(L?'Bapak':'Ibu'):(L?'Bapak sambung':'Ibu sambung')):base.d===2?(L?'Mbah Kakung':'Mbah Putri'):base.call;break;
  case'desc':call=base.d===1?'Mantu':base.d===2?'Putu mantu':base.call;break;
  case'sib':call=base.older?(L?'Mas':'Mbak'):'Dhik';if(base.d===1)cat='ipar';break;
  case'up1':call=base.older?(L?'Pakdhe':'Budhe'):(L?'Paklik':'Bulik');break}
 if(base.cat==='anc'&&base.d===1&&!ex)cat='step';
 return{call,rel:(cat==='ipar'?'Ipar · ':cat==='step'?(L?'Bapak':'Ibu')+' sambung · ':'')+rel,cat,older:base.older,d:base.d}}
function viaSpouse(base,T){const L=T.g==='L';
 if(base.cat==='desc'&&base.d===1)return{call:'Anak sambung',rel:'Anak garwa dari pernikahan sebelumnya',cat:'via'};
 if(base.cat==='desc'&&base.d===2)return{call:'Putu',rel:'Cucu dari pihak garwa',cat:'via'};
 if(base.cat==='exsp')return{call:'Kerabat',rel:(L?'Suami':'Istri')+' terdahulu garwa',cat:'via'};
 if(base.cat==='anc'&&base.d===1)return{call:L?'Bapak mertua':'Ibu mertua',rel:'Orang tua garwa',cat:'via'};
 if(base.cat==='sib'&&base.d===1)return{call:(base.older?(L?'Mas':'Mbak'):'Dhik')+' ipar',rel:base.step?'Saudara tiri garwa':base.half?'Saudara '+base.hk+' garwa':'Saudara kandung garwa',cat:'via'};
 if(base.cat==='ipar')return{call:base.call,rel:'Ipar dari pihak garwa',cat:'via'};
 return{call:base.call,rel:base.rel+' (pihak garwa)',cat:'via'}}
function term(e,t,depth){depth=depth||0;const T=P[t],E=P[e],L=T.g==='L';
 if(e===t)return{call:'Saya',rel:'Anda sendiri',cat:'me'};
 if(E.s===t)return{call:'Garwa',rel:L?'Suami':'Istri',cat:'sp'};
 if(exOf(e).includes(t))return{call:'Garwa',rel:(L?'Suami':'Istri')+' terdahulu'+(T.d?' (sudah wafat)':''),cat:'exsp'};
 const b=blood(e,t);if(b)return bterm(e,t,b);
 if(T.s&&P[T.s]){const bb=blood(e,T.s);if(bb)return affine(bterm(e,T.s,bb),T,T.s)}
 for(const x of exOf(t)){const bb=blood(e,x);if(bb)return affine(bterm(e,x,bb),T,x,1)}
 const myPar=[E.f,E.m].filter(x=>x&&P[x]);
 for(const q of[T.f,T.m])if(q&&P[q]&&!myPar.includes(q)){const Q=P[q],pp=[Q.s,...exOf(q)].find(x=>myPar.includes(x));if(pp){const o=isOlder(t,e);return{call:o?(L?'Mas':'Mbak'):'Dhik',rel:'Saudara tiri · anak '+addr(term(e,q,depth+1).call,nk(q)),cat:'sib',older:o,d:1,step:1}}}
 if(depth===0&&T.s&&P[T.s]){const st=term(e,T.s,1);if(st.step)return{call:st.older?(L?'Mas':'Mbak'):'Dhik',rel:'Ipar · '+(L?'Suami':'Istri')+' dari saudara tiri '+nk(T.s),cat:'aff',older:st.older}}
 if(depth===0&&E.s&&P[E.s]){const base=term(E.s,t,1);if(base&&base.cat!=='far')return viaSpouse(base,T)}
 for(const c of Object.values(P))if((c.f===e||c.m===e)&&c.s&&P[c.s]&&(P[c.s].f===t||P[c.s].m===t))return{call:'Besan',rel:'Mertua dari anak Anda, '+nk(c.id),cat:'aff'};
 return{call:'Kerabat',rel:'Hubungan jauh',cat:'far'}}
function pathBetween(e,t){const prev={[e]:null},q=[e];
 const nb=x=>{const p=P[x],r=[];if(p.f&&P[p.f])r.push([p.f,'bapaknya']);if(p.m&&P[p.m])r.push([p.m,'ibunya']);
  if(p.s&&P[p.s])r.push([p.s,P[p.s].g==='L'?'suaminya':'istrinya']);exOf(x).forEach(y=>r.push([y,P[y].g==='L'?'suami terdahulunya':'istri terdahulunya']));Object.values(P).forEach(c=>{if(c.f===x||c.m===x)r.push([c.id,'anaknya'])});return r};
 while(q.length){const x=q.shift();if(x===t)break;for(const[y,l]of nb(x))if(!(y in prev)){prev[y]=[x,l];q.push(y)}}
 if(!(t in prev))return[];const out=[];let x=t;while(prev[x]){out.unshift([x,prev[x][1]]);x=prev[x][0]}return out}
if(typeof module!=='undefined')module.exports={SAMPLE,load,term,gen,pathBetween,exOf,get P(){return P}};
