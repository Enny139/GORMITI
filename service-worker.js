const CACHE_NAME = 'gormiti-checklist-v47-apertura-corretta-65';
const CORE_ASSETS = [
  './',
  './index.html',
  './manifest.webmanifest',
  './artwork-manifest.json',
  './icon-192.png',
  './icon-512.png',
  "./artwork-scaricati/cartoon/cartoon-popolo-della-terra-01.webp",
  "./artwork-scaricati/cartoon/cartoon-popolo-della-terra-02.webp",
  "./artwork-scaricati/cartoon/cartoon-popolo-della-terra-03.webp",
  "./artwork-scaricati/cartoon/cartoon-popolo-della-terra-04.webp",
  "./artwork-scaricati/cartoon/cartoon-popolo-della-terra-05.webp",
  "./artwork-scaricati/cartoon/cartoon-popolo-della-foresta-01.webp",
  "./artwork-scaricati/cartoon/cartoon-popolo-della-foresta-02.webp",
  "./artwork-scaricati/cartoon/cartoon-popolo-della-foresta-03.webp",
  "./artwork-scaricati/cartoon/cartoon-popolo-della-foresta-04.webp",
  "./artwork-scaricati/cartoon/cartoon-popolo-della-foresta-05.webp",
  "./artwork-scaricati/cartoon/cartoon-popolo-del-mare-01.webp",
  "./artwork-scaricati/cartoon/cartoon-popolo-del-mare-02.webp",
  "./artwork-scaricati/cartoon/cartoon-popolo-del-mare-03.webp",
  "./artwork-scaricati/cartoon/cartoon-popolo-del-mare-04.webp",
  "./artwork-scaricati/cartoon/cartoon-popolo-del-mare-05.webp",
  "./artwork-scaricati/cartoon/cartoon-popolo-dell-aria-01.webp",
  "./artwork-scaricati/cartoon/cartoon-popolo-dell-aria-02.webp",
  "./artwork-scaricati/cartoon/cartoon-popolo-dell-aria-03.webp",
  "./artwork-scaricati/cartoon/cartoon-popolo-dell-aria-04.webp",
  "./artwork-scaricati/cartoon/cartoon-popolo-dell-aria-05.webp",
  "./artwork-scaricati/cartoon/cartoon-popolo-del-vulcano-01.webp",
  "./artwork-scaricati/cartoon/cartoon-popolo-del-vulcano-02.webp",
  "./artwork-scaricati/cartoon/cartoon-popolo-del-vulcano-03.webp",
  "./artwork-scaricati/cartoon/cartoon-popolo-del-vulcano-04.webp",
  "./artwork-scaricati/cartoon/cartoon-popolo-del-vulcano-05.webp",
  "./artwork-scaricati/cartoon/cartoon-popolo-del-vulcano-06.webp",
  "./artwork-scaricati/cartoon/cartoon-popolo-del-vulcano-07.webp",
  "./artwork-scaricati/cartoon/cartoon-popolo-del-vulcano-08.webp",
  "./artwork-scaricati/cartoon/cartoon-popolo-del-vulcano-09.webp",
  "./artwork-scaricati/cartoon/cartoon-popolo-del-vulcano-10.webp",
  "./artwork-scaricati/elemental-fusion/elemental-fusion-popolo-della-terra-01.webp",
  "./artwork-scaricati/elemental-fusion/elemental-fusion-popolo-della-terra-02.webp",
  "./artwork-scaricati/elemental-fusion/elemental-fusion-popolo-della-terra-03.webp",
  "./artwork-scaricati/elemental-fusion/elemental-fusion-popolo-della-terra-04.webp",
  "./artwork-scaricati/elemental-fusion/elemental-fusion-popolo-della-terra-05.webp",
  "./artwork-scaricati/elemental-fusion/elemental-fusion-popolo-della-terra-06.webp",
  "./artwork-scaricati/elemental-fusion/elemental-fusion-popolo-della-terra-07.webp",
  "./artwork-scaricati/elemental-fusion/elemental-fusion-popolo-della-foresta-01.webp",
  "./artwork-scaricati/elemental-fusion/elemental-fusion-popolo-della-foresta-02.webp",
  "./artwork-scaricati/elemental-fusion/elemental-fusion-popolo-della-foresta-03.webp",
  "./artwork-scaricati/elemental-fusion/elemental-fusion-popolo-della-foresta-04.webp",
  "./artwork-scaricati/elemental-fusion/elemental-fusion-popolo-della-foresta-05.webp",
  "./artwork-scaricati/elemental-fusion/elemental-fusion-popolo-della-foresta-06.webp",
  "./artwork-scaricati/elemental-fusion/elemental-fusion-popolo-della-foresta-07.webp",
  "./artwork-scaricati/elemental-fusion/elemental-fusion-popolo-del-mare-01.webp",
  "./artwork-scaricati/elemental-fusion/elemental-fusion-popolo-del-mare-02.webp",
  "./artwork-scaricati/elemental-fusion/elemental-fusion-popolo-del-mare-03.webp",
  "./artwork-scaricati/elemental-fusion/elemental-fusion-popolo-del-mare-04.webp",
  "./artwork-scaricati/elemental-fusion/elemental-fusion-popolo-del-mare-05.webp",
  "./artwork-scaricati/elemental-fusion/elemental-fusion-popolo-del-mare-06.webp",
  "./artwork-scaricati/elemental-fusion/elemental-fusion-popolo-del-mare-07.webp",
  "./artwork-scaricati/elemental-fusion/elemental-fusion-popolo-dell-aria-01.webp",
  "./artwork-scaricati/elemental-fusion/elemental-fusion-popolo-dell-aria-02.webp",
  "./artwork-scaricati/elemental-fusion/elemental-fusion-popolo-dell-aria-03.webp",
  "./artwork-scaricati/elemental-fusion/elemental-fusion-popolo-dell-aria-04.webp",
  "./artwork-scaricati/elemental-fusion/elemental-fusion-popolo-dell-aria-05.webp",
  "./artwork-scaricati/elemental-fusion/elemental-fusion-popolo-dell-aria-06.webp",
  "./artwork-scaricati/elemental-fusion/elemental-fusion-popolo-del-vulcano-01.webp",
  "./artwork-scaricati/elemental-fusion/elemental-fusion-popolo-del-vulcano-02.webp",
  "./artwork-scaricati/elemental-fusion/elemental-fusion-popolo-del-vulcano-03.webp",
  "./artwork-scaricati/elemental-fusion/elemental-fusion-popolo-del-vulcano-04.webp",
  "./artwork-scaricati/elemental-fusion/elemental-fusion-popolo-del-vulcano-05.webp",
  "./artwork-scaricati/elemental-fusion/elemental-fusion-popolo-del-vulcano-06.webp",
  "./artwork-scaricati/elemental-fusion/elemental-fusion-popolo-del-vulcano-07.webp",
  "./artwork-scaricati/elemental-fusion/elemental-fusion-popolo-del-vulcano-08.webp"
];

self.addEventListener('install', event => {
  self.skipWaiting();
  event.waitUntil(
    caches.open(CACHE_NAME).then(cache => cache.addAll(CORE_ASSETS).catch(() => undefined))
  );
});

self.addEventListener('activate', event => {
  event.waitUntil(
    caches.keys().then(keys => Promise.all(keys.map(key => key === CACHE_NAME ? undefined : caches.delete(key))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', event => {
  const request = event.request;
  if (request.method !== 'GET') return;
  const url = new URL(request.url);
  if (url.origin !== self.location.origin) return;

  if (request.mode === 'navigate' || url.pathname.endsWith('/index.html') || url.pathname.endsWith('/artwork-manifest.json')) {
    event.respondWith(
      fetch(request, { cache: 'no-store' })
        .then(response => {
          const copy = response.clone();
          caches.open(CACHE_NAME).then(cache => cache.put(url.pathname.endsWith('/artwork-manifest.json') ? './artwork-manifest.json' : './index.html', copy));
          return response;
        })
        .catch(() => caches.match(url.pathname.endsWith('/artwork-manifest.json') ? './artwork-manifest.json' : './index.html').then(cached => cached || caches.match('./')))
    );
    return;
  }

  event.respondWith(
    caches.match(request).then(cached => cached || fetch(request).then(response => {
      const copy = response.clone();
      caches.open(CACHE_NAME).then(cache => cache.put(request, copy));
      return response;
    }))
  );
});
