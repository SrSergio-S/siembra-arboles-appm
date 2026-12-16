"""Nombres de las rutas y entradas del menú inferior."""

from dataclasses import dataclass
from typing import Tuple


class Ruta:
    """Identificadores de las vistas (evita escribir textos sueltos)."""

    INICIO = "inicio"
    SIEMBRAS = "siembras"
    REGISTRO = "registro"
    ESPECIES = "especies"


@dataclass(frozen=True)
class EntradaMenu:
    """Pestaña de la barra de navegación."""

    ruta: str
    icono: str
    etiqueta: str


# Exactamente tres pestañas, una por columna de la barra inferior.
MENU_PRINCIPAL: Tuple[EntradaMenu, ...] = (
    EntradaMenu(Ruta.INICIO, "🏠", "Inicio"),
    EntradaMenu(Ruta.SIEMBRAS, "🌱", "Siembras"),
    EntradaMenu(Ruta.ESPECIES, "🌳", "Especies"),
)
