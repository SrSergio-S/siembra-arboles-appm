"""Título de sección que ocupa todo el ancho (tres columnas)."""

from typing import Any, Optional

from app.ui.dom import Dom


class EncabezadoSeccion:
    """Título con subtítulo opcional."""

    def __init__(self, dom: Dom, titulo: str, subtitulo: Optional[str] = None) -> None:
        self._dom = dom
        self._titulo = titulo
        self._subtitulo = subtitulo

    def renderizar(self) -> Any:
        encabezado = self._dom.crear("header", "encabezado-seccion ocupa-3")
        self._dom.agregar(encabezado, self._dom.crear("h2", texto=self._titulo))
        if self._subtitulo:
            self._dom.agregar(encabezado, self._dom.crear("p", "subtitulo", self._subtitulo))
        return encabezado
