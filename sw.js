/* Offline-Speicher für Meine Tagesringe.
   Bei jeder Änderung an den Dateien VERSION hochzählen, dann holt sich die App die neue Fassung. */
const VERSION = 'tagesringe-2026-12-24-12b';
const FILES = [
  './', './index.html', './manifest.webmanifest',
  './fonts/lexend.css', './fonts/lexend-latin.woff2', './fonts/lexend-latin-ext.woff2',
  './icons/icon-192.png', './icons/icon-512.png', './icons/apple-touch-icon.png', './icons/favicon-32.png'
  /* vendor/three.min.js (3D-Avatar) wird beim ersten Gebrauch gespeichert */
];

self.addEventListener('install', e => {
  e.waitUntil(caches.open(VERSION).then(c => c.addAll(FILES)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys()
    .then(keys => Promise.all(keys.filter(k => k !== VERSION).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET' || new URL(req.url).origin !== location.origin) return;
  /* Seite selbst: zuerst aus dem Netz (damit Updates sofort ankommen), offline aus dem Speicher */
  if (req.mode === 'navigate') {
    e.respondWith(fetch(req).then(r => { const copy = r.clone(); caches.open(VERSION).then(c => c.put('./index.html', copy)); return r; })
      .catch(() => caches.match('./index.html')));
    return;
  }
  /* alles andere: aus dem Speicher, sonst aus dem Netz und merken */
  e.respondWith(caches.match(req).then(hit => hit || fetch(req).then(r => {
    if (r.ok) { const copy = r.clone(); caches.open(VERSION).then(c => c.put(req, copy)); }
    return r;
  })));
});
