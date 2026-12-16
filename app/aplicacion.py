"""Raíz de composición: crea y conecta todos los objetos de la app."""

from dataclasses import dataclass
from datetime import date
from typing import Any, Callable

from app.configuracion import ajustes
from app.datos.catalogo_especies import CatalogoEspecies
from app.datos.especies_nativas import ESPECIES_NATIVAS
from app.navegacion.enrutador import Enrutador
from app.navegacion.rutas import MENU_PRINCIPAL, Ruta
from app.repositorios.repositorio_local_storage import RepositorioLocalStorage
from app.servicios.calculadora_impacto import CalculadoraImpacto
from app.servicios.servicio_siembras import ServicioSiembras
from app.servicios.validador_siembra import ValidadorSiembra
from app.ui.componentes.barra_navegacion import BarraNavegacion
from app.ui.componentes.notificador import Notificador
from app.ui.dom import Dom
from app.ui.gestor_eventos import GestorEventos
from app.ui.temporizador import Temporizador
from app.ui.vistas.contexto_vista import ContextoVista
from app.ui.vistas.vista_especies import VistaEspecies
from app.ui.vistas.vista_inicio import VistaInicio
from app.ui.vistas.vista_registro import VistaRegistro
from app.ui.vistas.vista_siembras import VistaSiembras


@dataclass(frozen=True)
class EntornoNavegador:
    """Objetos del navegador que la aplicación necesita.

    Se reciben desde fuera (``main.py``) para que este módulo no importe
    ``js`` ni ``pyodide`` y siga siendo fácil de razonar y de probar.
    """

    documento: Any
    ventana: Any
    almacenamiento: Any
    crear_proxy: Callable[[Callable[..., Any]], Any]


class Aplicacion:
    """Ensambla las capas (datos → servicios → interfaz) y controla su vida."""

    def __init__(self, entorno: EntornoNavegador) -> None:
        self._entorno = entorno
        self._dom = Dom(entorno.documento)

        # Capa de datos y negocio.
        self._catalogo = CatalogoEspecies(ESPECIES_NATIVAS)
        self._servicio = ServicioSiembras(
            repositorio=RepositorioLocalStorage(entorno.almacenamiento, ajustes.CLAVE_ALMACENAMIENTO),
            validador=ValidadorSiembra(self._catalogo),
            calculadora=CalculadoraImpacto(self._catalogo),
        )

        # Capa de presentación.
        self._notificador = Notificador(
            self._dom.buscar_por_id(ajustes.ID_NOTIFICACION),
            Temporizador(entorno.ventana, entorno.crear_proxy),
        )
        self._enrutador = Enrutador(self._dom.buscar_por_id(ajustes.ID_CONTENEDOR_VISTAS))
        # Eventos globales que viven tanto como la aplicación.
        self._gestor_global = self._crear_gestor_eventos()
        self._barra = BarraNavegacion(self._dom, self._gestor_global, MENU_PRINCIPAL, self._enrutador.navegar)
        self._registrar_vistas()

    # --- Ciclo de vida -------------------------------------------------------
    def iniciar(self) -> None:
        """Dibuja la barra, muestra la vista inicial y prepara la limpieza."""
        self._barra.renderizar(self._dom.buscar_por_id(ajustes.ID_BARRA_NAVEGACION))
        self._enrutador.al_cambiar(self._barra.marcar_activa)
        self._enrutador.al_cambiar(lambda _ruta: self._entorno.ventana.scrollTo(0, 0))
        self._gestor_global.escuchar(self._entorno.ventana, "pagehide", lambda _evento: self.cerrar())
        self._enrutador.navegar(Ruta.INICIO)

    def cerrar(self) -> None:
        """Protocolo de limpieza: desmonta la vista y libera todo proxy."""
        self._enrutador.cerrar()
        self._notificador.cerrar()
        self._gestor_global.liberar()

    # --- Construcción interna ----------------------------------------------
    def _registrar_vistas(self) -> None:
        contexto = ContextoVista(
            dom=self._dom,
            servicio=self._servicio,
            catalogo=self._catalogo,
            notificador=self._notificador,
            navegar=self._enrutador.navegar,
            crear_gestor_eventos=self._crear_gestor_eventos,
            confirmar=lambda mensaje: bool(self._entorno.ventana.confirm(mensaje)),
            obtener_hoy=date.today,
        )
        self._enrutador.registrar(Ruta.INICIO, lambda: VistaInicio(contexto))
        self._enrutador.registrar(Ruta.SIEMBRAS, lambda: VistaSiembras(contexto))
        self._enrutador.registrar(Ruta.REGISTRO, lambda: VistaRegistro(contexto))
        self._enrutador.registrar(Ruta.ESPECIES, lambda: VistaEspecies(contexto))

    def _crear_gestor_eventos(self) -> GestorEventos:
        return GestorEventos(self._entorno.crear_proxy)
