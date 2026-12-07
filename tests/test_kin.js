// Uji mesin sebutan (kin.js) tanpa browser: node tests/test_kin.js
const K=require('../kin.js');let bad=0;
const cek=(e,t,call,relHas)=>{const r=K.term(e,t);const ok=r.call===call&&(!relHas||r.rel.includes(relHas));if(!ok){bad++;console.log('GAGAL',e,'->',t,':',r.call,'|',r.rel,'  (harusnya',call,relHas||'',')')}};
K.load([
 {id:'ayah',n:'Ayah',g:'L',b:1950,s:'tiri'},{id:'ibu',n:'Ibu',g:'P',b:1953,d:2010,ex:['ayah']},{id:'tiri',n:'Tini',g:'P',b:1960},
 {id:'rin',n:'Rindang',g:'L',b:1980,f:'ayah',m:'ibu',s:'ist'},{id:'kak',n:'Kakak',g:'P',b:1978,f:'ayah',m:'ibu'},{id:'ist',n:'Istri',g:'P',b:1983},
 {id:'half',n:'Dimas',g:'L',b:2013,f:'ayah',m:'tiri'},{id:'baw',n:'Wulan',g:'P',b:1985,m:'tiri'}]);
cek('rin','ayah','Bapak');cek('rin','ibu','Ibu','Orang tua');cek('rin','tiri','Ibu sambung');
cek('rin','kak','Mbak','kandung');cek('rin','half','Dhik','seayah');cek('rin','baw','Dhik','tiri');
cek('tiri','rin','Anak sambung');cek('ist','half','Dhik ipar','seayah');cek('ist','baw','Dhik ipar','tiri');
K.load(K.SAMPLE);let n=0;for(const a in K.P)for(const b in K.P){K.term(a,b);n++}
console.log(bad?`${bad} uji gagal`:`semua uji sebutan lulus (${n} pasangan contoh dihitung tanpa error)`);process.exit(bad?1:0);
