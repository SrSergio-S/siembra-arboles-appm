/**
 * Cargador de la aplicación.
 *
 * Su única responsabilidad es preparar el entorno: registrar el service
 * worker, descargar Pyodide (Python compilado a WebAssembly), copiar los
 * módulos de la app al sistema de archivos virtual y llamar a
 * `app.main.iniciar()`. Toda la lógica de la aplicación vive en Python.
 */
"use strict";

const CONFIGURACION = Object.freeze({
  urlPyodide: "https://cdn.jsdelivr.net/npm/pyodide@314.0.8/",
  listaArchivos: "app_archivos.json",
  directorioDestino: "/home/pyodide",
  serviceWorker: "sw.js",
});

/** Muestra un mensaje en la pantalla de carga. */
function informar(mensaje) {
  document.getElementById("carga-mensaje").textContent = mensaje;
}

/** Inserta un <script> y espera a que termine de cargar. */
function cargarScript(url) {
  return new Promise((resolver, rechazar) => {
    const script = document.createElement("script");
    script.src = url;
    script.onload = resolver;
    script.onerror = () => rechazar(new Error(`No se pudo cargar ${url}`));
    document.head.appendChild(script);
  });
}

/** Descarga un recurso de la propia app y falla si la respuesta no es 2xx. */
async function descargar(ruta, tipo) {
  const respuesta = await fetch(ruta);
  if (!respuesta.ok) {
    throw new Error(`Error ${respuesta.status} al descargar ${ruta}`);
  }
  return tipo === "json" ? respuesta.json() : respuesta.text();
}

/** Copia los módulos Python de la app al sistema de archivos de Pyodide. */
async function instalarModulos(pyodide) {
  const archivos = await descargar(CONFIGURACION.listaArchivos, "json");
  const contenidos = await Promise.all(archivos.map((ruta) => descargar(ruta, "texto")));
  archivos.forEach((ruta, indice) => {
    const destino = `${CONFIGURACION.directorioDestino}/${ruta}`;
    pyodide.FS.mkdirTree(destino.substring(0, destino.lastIndexOf("/")));
    pyodide.FS.writeFile(destino, contenidos[indice]);
  });
}

/** Registra el service worker para uso sin conexión e instalación. */
function registrarServiceWorker() {
  if ("serviceWorker" in navigator) {
    navigator.serviceWorker.register(CONFIGURACION.serviceWorker).catch((error) => {
      console.warn("Service worker no registrado:", error);
    });
  }
}

/** Punto de entrada. */
async function iniciar() {
  registrarServiceWorker();
  try {
    informar("Descargando Python…");
    await cargarScript(`${CONFIGURACION.urlPyodide}pyodide.js`);
    const pyodide = await loadPyodide({ indexURL: CONFIGURACION.urlPyodide });

    informar("Cargando módulos de la aplicación…");
    await instalarModulos(pyodide);

    informar("Iniciando…");
    pyodide.runPython("from app.main import iniciar\niniciar()");
    document.getElementById("carga").hidden = true;
  } catch (error) {
    console.error(error);
    informar("No se pudo iniciar la aplicación. Revisa tu conexión y recarga la página.");
  }
}

// Si el navegador restaura la página desde caché (botón atrás), la app ya
// liberó sus recursos en "pagehide"; se recarga para iniciarla limpia.
window.addEventListener("pageshow", (evento) => {
  if (evento.persisted) {
    window.location.reload();
  }
});

iniciar();
