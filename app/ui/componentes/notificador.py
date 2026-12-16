"""Mensajes emergentes breves (*toasts*)."""

from typing import Any

from app.configuracion import ajustes
from app.ui.temporizador import Temporizador


class Notificador:
    """Muestra un aviso temporal en la parte inferior de la pantalla."""

    TIPO_EXITO = "exito"
    TIPO_ERROR = "error"

    def __init__(self, elemento: Any, temporizador: Temporizador) -> None:
        self._elemento = elemento
        self._temporizador = temporizador

    def exito(self, mensaje: str) -> None:
        """Muestra un mensaje de operación correcta."""
        self._mostrar(mensaje, self.TIPO_EXITO)

    def error(self, mensaje: str) -> None:
        """Muestra un mensaje de error."""
        self._mostrar(mensaje, self.TIPO_ERROR)

    def cerrar(self) -> None:
        """Oculta el aviso y cancela el temporizador pendiente."""
        self._temporizador.cancelar()
        self._ocultar()

    def _mostrar(self, mensaje: str, tipo: str) -> None:
        self._elemento.textContent = mensaje
        self._elemento.className = f"notificacion visible {tipo}"
        self._temporizador.programar(self._ocultar, ajustes.DURACION_NOTIFICACION_MS)

    def _ocultar(self) -> None:
        self._elemento.className = "notificacion"
