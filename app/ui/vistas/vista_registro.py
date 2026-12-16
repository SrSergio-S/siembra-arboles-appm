"""Pantalla con el formulario para registrar una siembra."""

from typing import Any, Dict, Optional

from app.navegacion.rutas import Ruta
from app.servicios.errores import ErrorValidacion
from app.ui.componentes.encabezado_seccion import EncabezadoSeccion
from app.ui.componentes.formulario_siembra import FormularioSiembra
from app.ui.vistas.vista_base import VistaBase


class VistaRegistro(VistaBase):
    """Coordina el formulario con el servicio de siembras."""

    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        self._formulario: Optional[FormularioSiembra] = None

    def _construir(self, contenedor: Any) -> None:
        ctx = self._ctx
        self._formulario = FormularioSiembra(
            dom=ctx.dom,
            gestor=self.gestor,
            catalogo=ctx.catalogo,
            hoy=ctx.obtener_hoy(),
            al_enviar=self._registrar,
            al_cancelar=lambda: ctx.navegar(Ruta.SIEMBRAS),
        )
        self._agregar(
            EncabezadoSeccion(ctx.dom, "Nueva siembra", "Completa los datos de la jornada").renderizar(),
            self._formulario.renderizar(),
        )

    def _registrar(self, entrada: Dict[str, str]) -> None:
        """Intenta guardar; si hay errores los muestra en el formulario."""
        try:
            siembra = self._ctx.servicio.registrar(entrada)
        except ErrorValidacion as error:
            if self._formulario is not None:
                self._formulario.mostrar_errores(error.errores)
            self._ctx.notificador.error("Revisa los campos marcados.")
            return
        self._ctx.notificador.exito(f"¡{siembra.cantidad} árbol(es) registrados! 🌳")
        self._ctx.navegar(Ruta.SIEMBRAS)
