# 🌳 Siembra Verde – App móvil de siembra de árboles

**▶️ Abrir la app:** https://srsergio-s.github.io/siembra-arboles-appm/

Aplicación móvil escrita en **Python** con **Programación Orientada a Objetos**, que
se ejecuta directamente en el navegador gracias a [Pyodide](https://pyodide.org)
(Python compilado a WebAssembly). Se publica en **GitHub Pages** y puede
**instalarse en el teléfono** como una app independiente (PWA).

## Funcionalidades

- **Inicio:** árboles sembrados, CO₂ capturado al año y especies distintas (3 tarjetas, una por columna).
- **Siembras:** listado filtrable (Todas / Activas / Perdidas) con acciones para avanzar de estado,
  marcar como perdida o eliminar.
- **Registro:** formulario validado (especie, cantidad, fecha, estado, ubicación, responsable, notas).
- **Especies:** catálogo de 9 especies nativas en rejilla de 3 × 3.
- Los datos se guardan en el teléfono (`localStorage`) y la app funciona sin conexión después de la primera carga.

## Diseño móvil en 3 columnas

Toda la interfaz usa una rejilla CSS de **3 columnas** (`assets/css/estilos.css`), con un
ancho máximo de 480 px. Cada componente indica cuántas columnas ocupa con las
clases `ocupa-1`, `ocupa-2` u `ocupa-3`; la barra de navegación inferior también tiene 3 pestañas.

## Arquitectura

El código está organizado en capas; cada clase vive en su propio archivo y cada
capa solo depende de las capas inferiores:

```
app/
├── main.py                  # Punto de entrada (único módulo que usa js/pyodide)
├── aplicacion.py            # Raíz de composición: crea y conecta los objetos
├── configuracion/ajustes.py # Constantes (sin "números mágicos" en el código)
├── modelos/                 # Dominio: Especie, Siembra, EstadoSiembra, ResumenImpacto
├── datos/                   # Catálogo de especies nativas
├── repositorios/            # Persistencia (patrón Repository)
│   ├── repositorio_base.py          # Interfaz abstracta (ABC)
│   ├── repositorio_memoria.py       # Implementación en memoria
│   └── repositorio_local_storage.py # Implementación sobre localStorage
├── servicios/               # Reglas de negocio
│   ├── validador_siembra.py         # Validación campo por campo
│   ├── calculadora_impacto.py       # Métricas de CO₂ y árboles
│   ├── servicio_siembras.py         # Casos de uso (fachada para la UI)
│   └── errores.py                   # Excepciones del dominio
├── navegacion/              # Rutas y enrutador entre vistas
└── ui/
    ├── dom.py               # Fachada sobre el DOM (usa textContent, nunca innerHTML)
    ├── gestor_eventos.py    # Registro y liberación de eventos
    ├── temporizador.py      # setTimeout seguro
    ├── componentes/         # Tarjetas, formulario, barra de navegación, notificador…
    └── vistas/              # Pantallas: inicio, siembras, registro, especies
```

Principios aplicados:

- **POO y responsabilidad única:** cada clase hace una sola cosa (validar, calcular, persistir, dibujar…).
- **Inversión de dependencias:** los servicios dependen de `RepositorioSiembras` (abstracción) y la
  aplicación recibe los objetos del navegador desde `main.py`, por lo que la lógica se prueba sin navegador.
- **Template Method:** `VistaBase` define el ciclo de vida `montar → refrescar → desmontar`; las vistas
  solo implementan `_construir`.
- **Modelos inmutables** (`dataclass(frozen=True)`): los cambios generan nuevas instancias.

### Protocolos de limpieza

En Pyodide cada función de Python que se entrega a JavaScript crea un *proxy* que debe
destruirse para no perder memoria. Por eso:

1. Cada vista crea su propio `GestorEventos` al montarse y lo **libera al desmontarse**
   (quita los listeners y destruye los proxies).
2. El `Enrutador` garantiza que solo haya **una vista montada**: siempre desmonta la anterior.
3. El `Temporizador` cancela la tarea previa y destruye su proxy al ejecutarse o cancelarse.
4. Al cerrar la página (`pagehide`) la `Aplicacion` ejecuta `cerrar()` y libera todo.
5. El service worker borra las cachés de versiones anteriores al activarse.

## Ejecutar en local

```bash
python -m http.server 8000
```

Luego abre <http://localhost:8000> (en el navegador, usa el modo de dispositivo móvil).

## Calidad de código

```bash
pip install pytest ruff
```

```bash
pytest
```

```bash
ruff check . && ruff format --check .
```

`ruff` revisa estilo, nombres, orden de imports y **complejidad ciclomática (máx. 6)** para evitar
funciones largas tipo "espagueti". GitHub Actions ejecuta estas comprobaciones en cada *push*.

Si agregas, renombras o eliminas un archivo `.py` dentro de `app/`, regenera la lista que carga el navegador:

```bash
python scripts/generar_lista_archivos.py
```

## Instalar en el teléfono

1. Abre la URL de GitHub Pages en Chrome (Android) o Safari (iPhone).
2. Android: menú ⋮ → **Instalar aplicación**. iPhone: botón Compartir → **Agregar a inicio**.
3. La app se abre a pantalla completa, sin barra del navegador, como una app nativa.

> Los valores de CO₂ son estimaciones educativas por árbol adulto y año.
