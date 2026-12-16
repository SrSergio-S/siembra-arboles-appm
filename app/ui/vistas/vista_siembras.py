"""Pantalla con el listado completo de siembras, filtros y acciones."""

from typing import Any, Callable, Dict, List

from app.modelos.siembra import Siembra
from app.navegacion.rutas import Ruta
from app.servicios.errores import ErrorDominio
from app.ui.componentes.encabezado_seccion import EncabezadoSeccion
from app.ui.componentes.estado_vacio import EstadoVacio
from app.ui.componentes.tarjeta_siembra import AccionesSiembra, TarjetaSiembra
from app.ui.vistas.vista_base import VistaBase

Filtro = Callable[[Siembra], bool]


class VistaSiembras(VistaBase):
    """Lista filtrable; los filtros se distribuyen en tres columnas."""

    FILTRO_TODAS = "todas"
    FILTRO_ACTIVAS = "activas"
    FILTRO_PERDIDAS = "perdidas"

    # Orden de los botones de filtro (uno por columna) y su criterio.
    _FILTROS: Dict[str, Filtro] = {
        FILTRO_TODAS: lambda _siembra: True,
        FILTRO_ACTIVAS: lambda siembra: siembra.es_activa,
        FILTRO_PERDIDAS: lambda siembra: not siembra.es_activa,
    }
    _ETIQUETAS_FILTRO = {FILTRO_TODAS: "Todas", FILTRO_ACTIVAS: "Activas", FILTRO_PERDIDAS: "Perdidas"}

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        self._filtro_actual = self.FILTRO_TODAS

    def _construir(self, contenedor: Any) -> None:
        siembras = self._siembras_filtradas()
        self._agregar(EncabezadoSeccion(self._ctx.dom, "Mis siembras", f"{len(siembras)} registro(s)").renderizar())
        self._agregar(*self._crear_filtros())
        self._agregar(self._crear_boton_nueva())
        self._construir_listado(siembras)

    # --- Construcción -------------------------------------------------------
    def _crear_filtros(self) -> List[Any]:
        botones = []
        for clave, etiqueta in self._ETIQUETAS_FILTRO.items():
            activo = " activo" if clave == self._filtro_actual else ""
            boton = self._ctx.dom.crear(
                "button", f"chip ocupa-1{activo}", etiqueta, {"type": "button", "data-filtro": clave}
            )
            self.gestor.escuchar(boton, "click", lambda _evento, clave=clave: self._cambiar_filtro(clave))
            botones.append(boton)
        return botones

    def _crear_boton_nueva(self) -> Any:
        boton = self._ctx.dom.crear("button", "boton primario ocupa-3", "＋ Nueva siembra", {"type": "button"})
        self.gestor.escuchar(boton, "click", lambda _evento: self._ctx.navegar(Ruta.REGISTRO))
        return boton

    def _construir_listado(self, siembras: List[Siembra]) -> None:
        dom = self._ctx.dom
        if not siembras:
            self._agregar(EstadoVacio(dom, "🔍", "No hay siembras para este filtro.").renderizar())
            return
        acciones = AccionesSiembra(avanzar=self._avanzar, marcar_perdida=self._marcar_perdida, eliminar=self._eliminar)
        for siembra in siembras:
            especie = self._ctx.catalogo.obtener(siembra.codigo_especie)
            self._agregar(TarjetaSiembra(dom, self.gestor, siembra, especie, acciones).renderizar())

    def _siembras_filtradas(self) -> List[Siembra]:
        criterio = self._FILTROS[self._filtro_actual]
        return [siembra for siembra in self._ctx.servicio.listar() if criterio(siembra)]

    # --- Acciones del usuario ----------------------------------------------
    def _cambiar_filtro(self, clave: str) -> None:
        self._filtro_actual = clave
        self.refrescar()

    def _avanzar(self, identificador: str) -> None:
        self._ejecutar(lambda: self._ctx.servicio.avanzar_estado(identificador), "Estado actualizado ✅")

    def _marcar_perdida(self, identificador: str) -> None:
        if self._ctx.confirmar("¿Marcar esta siembra como perdida?"):
            self._ejecutar(lambda: self._ctx.servicio.marcar_perdida(identificador), "Siembra marcada como perdida")

    def _eliminar(self, identificador: str) -> None:
        if self._ctx.confirmar("¿Eliminar definitivamente esta siembra?"):
            self._ejecutar(lambda: self._ctx.servicio.eliminar(identificador), "Siembra eliminada")

    def _ejecutar(self, operacion: Callable[[], object], mensaje_exito: str) -> None:
        """Ejecuta una operación del servicio y comunica el resultado."""
        try:
            operacion()
        except ErrorDominio as error:
            self._ctx.notificador.error(str(error))
            return
        self._ctx.notificador.exito(mensaje_exito)
        self.refrescar()
