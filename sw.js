const VERSAO='v4',CACHE='tantot-'+VERSAO,AUDIO='tantot-audio';
const BASE=['./','index.html','styles.css','data.js','lic.js','app.js','manifest.webmanifest','fonts/gabarito.woff2','fonts/figtree.woff2','icons/icon-192.png','icons/icon-512.png'];
importScripts('data.js?'+VERSAO,'lic.js?'+VERSAO);
const SONS=[...new Set(['fr','en'].flatMap(l=>[...FRASES[l].map(f=>f.id),...CONVERSAS[l].flatMap(c=>c.l.filter(f=>f.a).map(f=>f.a)),...LICOES[l].flatMap(m=>m.s.flatMap(s=>s.i.map(i=>i.i)))].map(i=>`audio/${l}-${i}.mp3`)))];
/* Os sons ficam em um cache próprio, que não muda com a versão: atualizar o app não baixa tudo de novo.
   Som corrigido ganha nome novo. O ADM mora no mesmo endereço e pode apagar caches: se faltar algo, guarda de novo. */
let repondo=null;
const repor=()=>repondo||(repondo=(async()=>{const c=await caches.open(CACHE),a=await caches.open(AUDIO);
 for(const u of BASE)if(!await c.match(u))await c.add(new Request(u,{cache:'reload'})).catch(()=>{});
 const tem=new Set((await a.keys()).map(r=>r.url)),f=SONS.filter(u=>!tem.has(new URL(u,location).href));
 await Promise.all([...Array(6)].map(async()=>{while(f.length){const u=f.shift();await a.add(new Request(u,{cache:'reload'})).catch(()=>{})}}))})().finally(()=>{repondo=null}));
self.addEventListener('install',e=>e.waitUntil(caches.open(CACHE).then(c=>c.addAll(BASE.map(u=>new Request(u,{cache:'reload'}))))));
self.addEventListener('message',e=>{if(e.data=='ativar')self.skipWaiting();if(e.data=='sons')e.waitUntil(repor())});
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('tantot-')&&x!=CACHE&&x!=AUDIO).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!='GET'||new URL(r.url).origin!=location.origin)return;
 e.respondWith((async()=>{const som=/\/audio\//.test(r.url),c=await caches.open(som?AUDIO:CACHE),url=r.url.split('#')[0];let g=await c.match(url,{ignoreSearch:true});
  if(!g){if(!som)e.waitUntil(repor());try{g=await fetch(r.mode=='navigate'?r:new Request(r.url));if(som&&g.status==200)await c.put(url,g.clone())}catch(x){return som?Response.error():(await caches.match('index.html'))||Response.error()}}
  const f=r.headers.get('range');if(!f||g.status!=200)return g;
  const b=await g.arrayBuffer(),m=/bytes=(\d+)-(\d*)/.exec(f);if(!m)return new Response(b,{headers:g.headers});const i=+m[1],z=m[2]?Math.min(+m[2],b.byteLength-1):b.byteLength-1;
  return new Response(b.slice(i,z+1),{status:206,headers:{'Content-Type':'audio/mpeg','Content-Range':`bytes ${i}-${z}/${b.byteLength}`,'Accept-Ranges':'bytes','Content-Length':String(z-i+1)}})})())});
