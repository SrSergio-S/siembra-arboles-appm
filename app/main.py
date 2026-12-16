"""Punto de entrada que ejecuta Pyodide en el navegador.

Es el único módulo que importa ``js`` y ``pyodide``: el resto del código
recibe estas dependencias ya resueltas (inyección de dependencias).
"""

from typing import Optional

from app.aplicacion import Aplicacion, EntornoNavegador

# Referencia global para que el recolector de basura no destruya la app
# mientras la página está abierta.
_aplicacion: Optional[Aplicacion] = None


def iniciar() -> Aplicacion:
    """Crea la aplicación con los objetos reales del navegador y la arranca."""
    global _aplicacion  # noqa: PLW0603 (única instancia de la aplicación)

    import js  # type: ignore[import-not-found]  # Solo existe dentro de Pyodide.
    from pyodide.ffi import create_proxy  # type: ignore[import-not-found]

    if _aplicacion is not None:
        _aplicacion.cerrar()

    _aplicacion = Aplicacion(
        EntornoNavegador(
            documento=js.document,
            ventana=js.window,
            almacenamiento=js.window.localStorage,
            crear_proxy=create_proxy,
        )
    )
    _aplicacion.iniciar()
    return _aplicacion
