"""Dependencias compartidas que reciben todas las vistas."""

from dataclasses import dataclass
from datetime import date
from typing import Callable

from app.datos.catalogo_especies import CatalogoEspecies
from app.servicios.servicio_siembras import ServicioSiembras
from app.ui.componentes.notificador import Notificador
from app.ui.dom import Dom
from app.ui.gestor_eventos import GestorEventos


@dataclass(frozen=True)
class ContextoVista:
    """Agrupa las dependencias para no pasar muchos parámetros sueltos.

    Atributos:
        dom: Fachada para crear elementos HTML.
        servicio: Casos de uso de siembras.
        catalogo: Especies disponibles.
        notificador: Avisos emergentes.
        navegar: Función para cambiar de vista.
        crear_gestor_eventos: Fábrica de gestores (uno por vista montada).
        confirmar: Pregunta sí/no al usuario.
        obtener_hoy: Fecha actual (inyectable para pruebas).
    """

    dom: Dom
    servicio: ServicioSiembras
    catalogo: CatalogoEspecies
    notificador: Notificador
    navegar: Callable[[str], None]
    crear_gestor_eventos: Callable[[], GestorEventos]
    confirmar: Callable[[str], bool]
    obtener_hoy: Callable[[], date]
