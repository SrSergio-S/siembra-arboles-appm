/**
 * Service worker: permite usar la app sin conexión una vez cargada.
 *
 * - Archivos propios: "red primero" para recibir siempre la última versión,
 *   con la caché como respaldo si no hay internet.
 * - Pyodide (CDN versionado e inmutable): "caché primero".
 */
"use strict";

const VERSION_CACHE = "siembra-verde-v1";
const ORIGEN_CDN = "https://cdn.jsdelivr.net";
const ARCHIVOS_BASE = [
  "./",
  "index.html",
  "manifest.webmanifest",
  "assets/css/estilos.css",
  "assets/js/cargador.js",
  "assets/iconos/icono.svg",
  "app_archivos.json",
];

self.addEventListener("install", (evento) => {
  evento.waitUntil(
    caches.open(VERSION_CACHE).then((cache) => cache.addAll(ARCHIVOS_BASE)).then(() => self.skipWaiting())
  );
});

// Limpieza: borra las cachés de versiones anteriores.
self.addEventListener("activate", (evento) => {
  evento.waitUntil(
    caches
      .keys()
      .then((claves) => Promise.all(claves.filter((c) => c !== VERSION_CACHE).map((c) => caches.delete(c))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener("fetch", (evento) => {
  const peticion = evento.request;
  if (peticion.method !== "GET") {
    return;
  }
  const url = new URL(peticion.url);
  if (url.origin === ORIGEN_CDN) {
    evento.respondWith(cachePrimero(peticion));
  } else if (url.origin === self.location.origin) {
    evento.respondWith(redPrimero(peticion));
  }
});

async function cachePrimero(peticion) {
  const enCache = await caches.match(peticion);
  if (enCache) {
    return enCache;
  }
  const respuesta = await fetch(peticion);
  if (respuesta.ok) {
    const cache = await caches.open(VERSION_CACHE);
    cache.put(peticion, respuesta.clone());
  }
  return respuesta;
}

async function redPrimero(peticion) {
  try {
    const respuesta = await fetch(peticion);
    if (respuesta.ok) {
      const cache = await caches.open(VERSION_CACHE);
      cache.put(peticion, respuesta.clone());
    }
    return respuesta;
  } catch (error) {
    const enCache = await caches.match(peticion);
    if (enCache) {
      return enCache;
    }
    throw error;
  }
}
