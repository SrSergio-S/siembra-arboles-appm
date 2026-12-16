"""Mensaje que se muestra cuando una lista no tiene elementos."""

from typing import Any

from app.ui.dom import Dom


class EstadoVacio:
    """Bloque informativo que ocupa las tres columnas."""

    def __init__(self, dom: Dom, icono: str, mensaje: str) -> None:
        self._dom = dom
        self._icono = icono
        self._mensaje = mensaje

    def renderizar(self) -> Any:
        bloque = self._dom.crear("div", "estado-vacio ocupa-3")
        return self._dom.agregar(
            bloque,
            self._dom.crear("span", "estado-vacio-icono", self._icono, {"aria-hidden": "true"}),
            self._dom.crear("p", texto=self._mensaje),
        )
