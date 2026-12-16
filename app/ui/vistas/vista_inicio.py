"""Pantalla de inicio: resumen de impacto y últimas siembras."""

from typing import Any

from app.configuracion import ajustes
from app.navegacion.rutas import Ruta
from app.ui.componentes.encabezado_seccion import EncabezadoSeccion
from app.ui.componentes.estado_vacio import EstadoVacio
from app.ui.componentes.tarjeta_estadistica import TarjetaEstadistica
from app.ui.componentes.tarjeta_siembra import TarjetaSiembra
from app.ui.formato import formatear_numero
from app.ui.vistas.vista_base import VistaBase


class VistaInicio(VistaBase):
    """Tres métricas (una por columna) y un listado de lo más reciente."""

    def _construir(self, contenedor: Any) -> None:
        self._agregar(EncabezadoSeccion(self._ctx.dom, "Tu impacto verde", "Cada árbol cuenta 🌍").renderizar())
        self._construir_estadisticas()
        self._agregar(self._crear_boton_registrar())
        self._construir_ultimas_siembras()

    def _construir_estadisticas(self) -> None:
        resumen = self._ctx.servicio.resumen()
        dom = self._ctx.dom
        self._agregar(
            TarjetaEstadistica(dom, "🌳", formatear_numero(resumen.total_arboles), "Árboles").renderizar(),
            TarjetaEstadistica(dom, "💨", formatear_numero(resumen.co2_kg_anual), "kg CO₂/año").renderizar(),
            TarjetaEstadistica(dom, "🧬", formatear_numero(resumen.especies_distintas), "Especies").renderizar(),
        )

    def _crear_boton_registrar(self) -> Any:
        boton = self._ctx.dom.crear("button", "boton primario ocupa-3", "＋ Registrar siembra", {"type": "button"})
        self.gestor.escuchar(boton, "click", lambda _evento: self._ctx.navegar(Ruta.REGISTRO))
        return boton

    def _construir_ultimas_siembras(self) -> None:
        dom = self._ctx.dom
        self._agregar(EncabezadoSeccion(dom, "Últimas siembras").renderizar())
        siembras = self._ctx.servicio.ultimas(ajustes.CANTIDAD_ULTIMAS_SIEMBRAS)
        if not siembras:
            self._agregar(EstadoVacio(dom, "🌱", "Aún no hay siembras. ¡Registra la primera!").renderizar())
            return
        for siembra in siembras:
            especie = self._ctx.catalogo.obtener(siembra.codigo_especie)
            self._agregar(TarjetaSiembra(dom, self.gestor, siembra, especie).renderizar())
