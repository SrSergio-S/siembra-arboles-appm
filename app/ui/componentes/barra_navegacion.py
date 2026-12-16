"""Barra inferior de navegación con tres pestañas."""

from typing import Any, Callable, Dict, Sequence

from app.navegacion.rutas import EntradaMenu
from app.ui.dom import Dom
from app.ui.gestor_eventos import GestorEventos


class BarraNavegacion:
    """Pestañas fijas que permiten cambiar entre las vistas principales."""

    CLASE_ACTIVA = "activa"

    def __init__(
        self,
        dom: Dom,
        gestor: GestorEventos,
        entradas: Sequence[EntradaMenu],
        al_seleccionar: Callable[[str], None],
    ) -> None:
        self._dom = dom
        self._gestor = gestor
        self._entradas = entradas
        self._al_seleccionar = al_seleccionar
        self._botones: Dict[str, Any] = {}

    def renderizar(self, contenedor: Any) -> None:
        """Dibuja un botón por entrada dentro del contenedor."""
        self._dom.vaciar(contenedor)
        for entrada in self._entradas:
            boton = self._crear_boton(entrada)
            self._botones[entrada.ruta] = boton
            self._dom.agregar(contenedor, boton)

    def marcar_activa(self, ruta: str) -> None:
        """Resalta la pestaña de la ruta actual."""
        for ruta_boton, boton in self._botones.items():
            boton.classList.toggle(self.CLASE_ACTIVA, ruta_boton == ruta)

    def _crear_boton(self, entrada: EntradaMenu) -> Any:
        boton = self._dom.crear(
            "button",
            "pestana",
            atributos={"type": "button", "data-ruta": entrada.ruta},
        )
        self._dom.agregar(
            boton,
            self._dom.crear("span", "pestana-icono", entrada.icono, {"aria-hidden": "true"}),
            self._dom.crear("span", "pestana-texto", entrada.etiqueta),
        )
        self._gestor.escuchar(boton, "click", lambda _evento: self._al_seleccionar(entrada.ruta))
        return boton
