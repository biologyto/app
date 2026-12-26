// Guarda la app para usarla sin conexión. La versión cambia con cada publicación.
const V='app-da13c3a0',BASE=["./", "privacidad.html", "app.webmanifest", "letra/schibsted.woff2", "icono-192.png", "icono-180.png", "datos/unidades.json", "datos/preguntas-3eso.json", "datos/preguntas-4eso.json", "datos/preguntas-1bach.json", "datos/preguntas-pau.json", "datos/mundo.json", "datos/figuras.json", "datos/escritas.json", "datos/listas.json", "datos/preguntas-mundo.json", "datos/preguntas-ibo.json"];
self.addEventListener('install',e=>e.waitUntil(caches.open(V).then(c=>Promise.all(BASE.map(u=>(u.startsWith('datos/')?fetch(u+'?v=0584a846'):fetch(u+'?v='+V,{cache:'reload'})).then(r=>{if(!r.ok)throw Error(u);return c.put(u,r)})))).then(()=>self.skipWaiting())));
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('app-')&&x!=V).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{
  const u=new URL(e.request.url);if(e.request.method!='GET'||u.origin!=location.origin)return;
  // si la copia guardada falla, o la app pide una descarga nueva (r=), se va a la red
  const guarda=async(n,k,op,mete)=>{let c;try{c=await caches.open(n);const g=await c.match(k,op);if(g)return g}catch(x){}const r=await fetch(e.request);if(mete&&c&&r.ok)c.put(k,r.clone()).catch(()=>{});return r};
  if(u.searchParams.has('r'))return;
  if(u.pathname.endsWith('/pago.bin'))return e.respondWith(guarda('pago',e.request,{},false));
  if(u.pathname.includes('/posters/'))e.respondWith(guarda('posters',e.request,{},true));
  else e.respondWith(guarda(V,e.request.mode=='navigate'&&!u.pathname.endsWith('privacidad.html')?'./':e.request,{ignoreSearch:true}));
});
