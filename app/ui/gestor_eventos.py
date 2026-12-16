"""Registro y liberación ordenada de manejadores de eventos del DOM."""

from typing import Any, Callable, List, Tuple

Manejador = Callable[[Any], None]


class GestorEventos:
    """Lleva la cuenta de los *listeners* para poder liberarlos.

    En Pyodide, cada función de Python que se entrega a JavaScript necesita
    un *proxy* que debe destruirse explícitamente; si no, se produce una fuga
    de memoria. Este gestor garantiza esa limpieza: cada vista crea uno al
    montarse y lo libera al desmontarse.
    """

    def __init__(self, crear_proxy: Callable[[Manejador], Any]) -> None:
        self._crear_proxy = crear_proxy
        self._registros: List[Tuple[Any, str, Any]] = []

    def escuchar(self, elemento: Any, evento: str, manejador: Manejador) -> None:
        """Asocia ``manejador`` al ``evento`` del ``elemento``."""
        proxy = self._crear_proxy(manejador)
        elemento.addEventListener(evento, proxy)
        self._registros.append((elemento, evento, proxy))

    def liberar(self) -> None:
        """Quita todos los listeners registrados y destruye sus proxies."""
        while self._registros:
            elemento, evento, proxy = self._registros.pop()
            elemento.removeEventListener(evento, proxy)
            proxy.destroy()

    @property
    def cantidad(self) -> int:
        """Número de listeners activos (útil para depurar fugas)."""
        return len(self._registros)
