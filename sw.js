const VERSAO='v3',CACHE='tantot-'+VERSAO;
const BASE=['./','index.html','styles.css','data.js','app.js','manifest.webmanifest','fonts/gabarito.woff2','fonts/figtree.woff2','icons/icon-192.png','icons/icon-512.png'];
importScripts('data.js?'+VERSAO);
const SONS=['fr','en'].flatMap(l=>[...FRASES[l].map(f=>f.id),...CONVERSAS[l].flatMap(c=>c.l.filter(f=>f.a).map(f=>f.a))].map(i=>`audio/${l}-${i}.mp3`));
// O ADM mora no mesmo endereço e apaga caches de outros apps ao atualizar: se faltar arquivo, guarda tudo de novo.
let repondo=null;const repor=()=>repondo||(repondo=caches.open(CACHE).then(async c=>{for(const u of [...BASE,...SONS])if(!await c.match(u,{ignoreSearch:true}))await c.add(new Request(u,{cache:'reload'})).catch(()=>{})}).finally(()=>{repondo=null}));
self.addEventListener('install',e=>e.waitUntil(caches.open(CACHE).then(async c=>{await c.addAll(BASE.map(u=>new Request(u,{cache:'reload'})));await Promise.all(SONS.map(u=>c.add(new Request(u,{cache:'reload'})).catch(()=>{})))})));
self.addEventListener('message',e=>{if(e.data=='ativar')self.skipWaiting()});
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('tantot-')&&x!=CACHE).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!='GET'||new URL(r.url).origin!=location.origin)return;
 e.respondWith(caches.open(CACHE).then(async c=>{const g=await c.match(r.url.split('#')[0],{ignoreSearch:true});if(!g){repor();return fetch(r.mode=='navigate'?r:new Request(r.url)).catch(()=>c.match('index.html'))}
  const f=r.headers.get('range');if(!f)return g;
  const b=await g.arrayBuffer(),m=/bytes=(\d+)-(\d*)/.exec(f);if(!m)return new Response(b,{headers:g.headers});const i=+m[1],z=m[2]?Math.min(+m[2],b.byteLength-1):b.byteLength-1;
  return new Response(b.slice(i,z+1),{status:206,headers:{'Content-Type':'audio/mpeg','Content-Range':`bytes ${i}-${z}/${b.byteLength}`,'Accept-Ranges':'bytes','Content-Length':String(z-i+1)}})}))});
