/* Le site s'ouvre comme une application. On prend toujours la version en ligne ;
   la copie gardée sur l'appareil sert seulement quand il n'y a pas de connexion. */
const C='si-v1';
self.addEventListener('install',e=>self.skipWaiting());
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
self.addEventListener('fetch',e=>{
  const r=e.request,u=new URL(r.url);
  if(r.method!=='GET'||u.origin!==location.origin)return;
  /* no-cache : on redemande toujours au serveur si le fichier a changé, pour voir les mises à jour tout de suite. */
  e.respondWith(fetch(u.href,{cache:'no-cache',credentials:'same-origin'}).then(res=>{if(res.ok){const c=res.clone();caches.open(C).then(x=>x.put(r,c))}return res}).catch(()=>caches.match(r).then(m=>m||caches.match('./'))));
});
