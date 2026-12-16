"""Tarjeta compacta que muestra una métrica (ocupa una columna)."""

from typing import Any

from app.ui.dom import Dom


class TarjetaEstadistica:
    """Muestra un icono, un valor destacado y una etiqueta."""

    def __init__(self, dom: Dom, icono: str, valor: str, etiqueta: str) -> None:
        self._dom = dom
        self._icono = icono
        self._valor = valor
        self._etiqueta = etiqueta

    def renderizar(self) -> Any:
        tarjeta = self._dom.crear("article", "tarjeta estadistica ocupa-1")
        return self._dom.agregar(
            tarjeta,
            self._dom.crear("span", "estadistica-icono", self._icono, {"aria-hidden": "true"}),
            self._dom.crear("strong", "estadistica-valor", self._valor),
            self._dom.crear("span", "estadistica-etiqueta", self._etiqueta),
        )
