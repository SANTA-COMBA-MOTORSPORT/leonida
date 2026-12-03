// Leonida al 100%: abre sin conexión. Sirve lo guardado al momento y se actualiza por detrás.
const CACHE = 'leonida-20261203', TILES = 'leonida-tiles-v1'; // las teselas van aparte: no se borran al actualizar datos
const BASE = ['./', 'index.html', 'app.js', 'app.css', 'config.js', 'data.json', 'places.json', 'labels.json', 'pois.json', 'manifest.webmanifest', 'icon.svg', 'icon-192.png',
  'vendor/leaflet.js', 'vendor/leaflet.css', 'vendor/leaflet.markercluster.js', 'vendor/MarkerCluster.css'];
self.addEventListener('install', e => { e.waitUntil(caches.open(CACHE).then(c => c.addAll(BASE.map(u => new Request(u, { cache: 'reload' })))  /* sin pasar por la caché del navegador: siempre la versión recién publicada */).then(() => self.skipWaiting())); });
self.addEventListener('activate', e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE && k !== TILES).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || u.origin !== location.origin) return; // la hoja de Google, siempre en directo
  const tile = u.pathname.includes('/tiles/');
  e.respondWith(caches.open(tile ? TILES : CACHE).then(async c => {
    const hit = await c.match(e.request, { ignoreSearch: !tile });
    const net = fetch(tile ? e.request : new Request(e.request, { cache: 'no-cache' })).then(r => { if (r.ok) c.put(e.request, r.clone()); return r; }).catch(() => hit);
    if (tile) return hit || net;
    if (hit) { try { e.waitUntil(net); } catch (_) {} return hit; }
    return net;
  }));
});
