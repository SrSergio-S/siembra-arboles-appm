"""Clase base de todas las vistas (patrón *Template Method*)."""

from abc import ABC, abstractmethod
from typing import Any, Optional

from app.ui.gestor_eventos import GestorEventos
from app.ui.vistas.contexto_vista import ContextoVista


class VistaBase(ABC):
    """Define el ciclo de vida común: montar → (refrescar) → desmontar.

    Las subclases solo implementan :meth:`_construir`; la creación y
    liberación de eventos la gestiona siempre esta clase, de forma que
    ninguna vista puede olvidar limpiar sus recursos.
    """

    def __init__(self, contexto: ContextoVista) -> None:
        self._ctx = contexto
        self._contenedor: Optional[Any] = None
        self._gestor: Optional[GestorEventos] = None

    # --- Ciclo de vida -------------------------------------------------------
    def montar(self, contenedor: Any) -> None:
        """Dibuja la vista dentro del contenedor."""
        self._contenedor = contenedor
        self._gestor = self._ctx.crear_gestor_eventos()
        self._construir(contenedor)

    def desmontar(self) -> None:
        """Libera los eventos y vacía el contenedor."""
        if self._gestor is not None:
            self._gestor.liberar()
            self._gestor = None
        if self._contenedor is not None:
            self._ctx.dom.vaciar(self._contenedor)

    def refrescar(self) -> None:
        """Vuelve a dibujar la vista conservando su estado interno."""
        contenedor = self._contenedor
        self.desmontar()
        if contenedor is not None:
            self.montar(contenedor)

    # --- Utilidades para subclases -----------------------------------------
    @property
    def gestor(self) -> GestorEventos:
        """Gestor de eventos de la vista montada."""
        if self._gestor is None:
            raise RuntimeError("La vista no está montada.")
        return self._gestor

    def _agregar(self, *elementos: Any) -> None:
        """Inserta elementos en el contenedor de la vista."""
        self._ctx.dom.agregar(self._contenedor, *elementos)

    @abstractmethod
    def _construir(self, contenedor: Any) -> None:
        """Crea los elementos propios de la vista."""
