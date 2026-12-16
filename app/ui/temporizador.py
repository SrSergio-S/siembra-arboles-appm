"""Temporizador seguro sobre ``window.setTimeout``."""

from typing import Any, Callable, Optional


class Temporizador:
    """Programa una única acción diferida y libera su proxy al terminar.

    Si se programa una nueva acción antes de que se ejecute la anterior,
    la anterior se cancela; así nunca quedan proxies huérfanos.
    """

    def __init__(self, ventana: Any, crear_proxy: Callable[[Callable[[], None]], Any]) -> None:
        self._ventana = ventana
        self._crear_proxy = crear_proxy
        self._id_tarea: Optional[int] = None
        self._proxy: Optional[Any] = None

    def programar(self, accion: Callable[[], None], milisegundos: int) -> None:
        """Ejecuta ``accion`` tras ``milisegundos``, cancelando la previa."""
        self.cancelar()

        def ejecutar(*_argumentos: Any) -> None:
            try:
                accion()
            finally:
                self._liberar_proxy()

        self._proxy = self._crear_proxy(ejecutar)
        self._id_tarea = self._ventana.setTimeout(self._proxy, milisegundos)

    def cancelar(self) -> None:
        """Cancela la tarea pendiente, si existe."""
        if self._id_tarea is not None:
            self._ventana.clearTimeout(self._id_tarea)
        self._liberar_proxy()

    def _liberar_proxy(self) -> None:
        if self._proxy is not None:
            self._proxy.destroy()
        self._proxy = None
        self._id_tarea = None
