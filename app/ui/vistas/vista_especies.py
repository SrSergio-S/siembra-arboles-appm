"""Pantalla del catálogo de especies en una rejilla de tres columnas."""

from typing import Any

from app.ui.componentes.encabezado_seccion import EncabezadoSeccion
from app.ui.componentes.tarjeta_especie import TarjetaEspecie
from app.ui.vistas.vista_base import VistaBase


class VistaEspecies(VistaBase):
    """Muestra cada especie con su captura de CO₂ y árboles sembrados."""

    def _construir(self, contenedor: Any) -> None:
        dom = self._ctx.dom
        sembrados = self._ctx.servicio.arboles_por_especie()
        self._agregar(
            EncabezadoSeccion(dom, "Especies nativas", "Valores de CO₂ estimados por árbol adulto").renderizar()
        )
        for especie in self._ctx.catalogo.listar():
            self._agregar(TarjetaEspecie(dom, especie, sembrados.get(especie.codigo, 0)).renderizar())
