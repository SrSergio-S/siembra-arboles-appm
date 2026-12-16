"""Tarjeta con el detalle de una siembra y sus acciones."""

from dataclasses import dataclass
from typing import Any, Callable, Optional

from app.modelos.especie import Especie
from app.modelos.siembra import Siembra
from app.ui.dom import Dom
from app.ui.formato import formatear_fecha, formatear_numero
from app.ui.gestor_eventos import GestorEventos

AccionSiembra = Callable[[str], None]


@dataclass(frozen=True)
class AccionesSiembra:
    """Callbacks opcionales; si no se indican, la tarjeta es de solo lectura."""

    avanzar: Optional[AccionSiembra] = None
    marcar_perdida: Optional[AccionSiembra] = None
    eliminar: Optional[AccionSiembra] = None


# Instancia compartida para tarjetas de solo lectura (es inmutable).
SIN_ACCIONES = AccionesSiembra()


class TarjetaSiembra:
    """Ocupa las tres columnas; sus botones se reparten en tres columnas."""

    def __init__(
        self,
        dom: Dom,
        gestor: GestorEventos,
        siembra: Siembra,
        especie: Optional[Especie],
        acciones: AccionesSiembra = SIN_ACCIONES,
    ) -> None:
        self._dom = dom
        self._gestor = gestor
        self._siembra = siembra
        self._especie = especie
        self._acciones = acciones

    def renderizar(self) -> Any:
        estado = self._siembra.estado
        tarjeta = self._dom.crear("article", f"tarjeta siembra ocupa-3 estado-{estado.value}")
        self._dom.agregar(tarjeta, self._crear_cabecera(), self._crear_detalle())
        if self._tiene_acciones():
            self._dom.agregar(tarjeta, self._crear_acciones())
        return tarjeta

    # --- Partes de la tarjeta ------------------------------------------------
    def _crear_cabecera(self) -> Any:
        icono = self._especie.icono if self._especie else "🌱"
        nombre = self._especie.nombre_comun if self._especie else self._siembra.codigo_especie
        cabecera = self._dom.crear("div", "siembra-cabecera")
        return self._dom.agregar(
            cabecera,
            self._dom.crear("span", "siembra-icono", icono, {"aria-hidden": "true"}),
            self._dom.crear("strong", "siembra-titulo", f"{formatear_numero(self._siembra.cantidad)} × {nombre}"),
            self._dom.crear("span", f"insignia {self._siembra.estado.value}", self._siembra.estado.etiqueta),
        )

    def _crear_detalle(self) -> Any:
        siembra = self._siembra
        detalle = self._dom.crear("div", "siembra-detalle")
        self._dom.agregar(
            detalle,
            self._dom.crear("span", texto=f"📍 {siembra.ubicacion}"),
            self._dom.crear("span", texto=f"👤 {siembra.responsable}"),
            self._dom.crear("span", texto=f"📅 {formatear_fecha(siembra.fecha)}"),
        )
        if siembra.notas:
            self._dom.agregar(detalle, self._dom.crear("p", "siembra-notas", siembra.notas))
        return detalle

    def _crear_acciones(self) -> Any:
        """Tres botones, uno por columna; los no aplicables se deshabilitan."""
        siembra = self._siembra
        contenedor = self._dom.crear("div", "siembra-acciones")
        siguiente = siembra.estado.siguiente()
        self._dom.agregar(
            contenedor,
            self._crear_boton(
                f"⏩ {siguiente.etiqueta}" if siguiente else "⏩ Avanzar",
                "secundario",
                self._acciones.avanzar,
                habilitado=siguiente is not None,
            ),
            self._crear_boton("🥀 Perdida", "advertencia", self._acciones.marcar_perdida, habilitado=siembra.es_activa),
            self._crear_boton("🗑️ Eliminar", "peligro", self._acciones.eliminar, habilitado=True),
        )
        return contenedor

    def _crear_boton(self, texto: str, variante: str, accion: Optional[AccionSiembra], habilitado: bool) -> Any:
        boton = self._dom.crear("button", f"boton pequeno {variante}", texto, {"type": "button"})
        if accion is None or not habilitado:
            boton.disabled = True
            return boton
        identificador = self._siembra.identificador
        self._gestor.escuchar(boton, "click", lambda _evento: accion(identificador))
        return boton

    def _tiene_acciones(self) -> bool:
        acciones = self._acciones
        return any((acciones.avanzar, acciones.marcar_perdida, acciones.eliminar))
