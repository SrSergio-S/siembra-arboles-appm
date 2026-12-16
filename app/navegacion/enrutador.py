"""Enrutador: monta y desmonta vistas dentro de un contenedor."""

from typing import Any, Callable, Dict, List, Optional, Protocol


class VistaMontable(Protocol):
    """Lo mínimo que el enrutador necesita de una vista."""

    def montar(self, contenedor: Any) -> None: ...

    def desmontar(self) -> None: ...


FabricaVista = Callable[[], VistaMontable]
OyenteRuta = Callable[[str], None]


class Enrutador:
    """Garantiza que solo haya una vista montada a la vez.

    Antes de mostrar una vista nueva desmonta la anterior, liberando sus
    eventos: este es el protocolo de limpieza central de la interfaz.
    """

    def __init__(self, contenedor: Any) -> None:
        self._contenedor = contenedor
        self._fabricas: Dict[str, FabricaVista] = {}
        self._oyentes: List[OyenteRuta] = []
        self._vista_actual: Optional[VistaMontable] = None
        self._ruta_actual: Optional[str] = None

    @property
    def ruta_actual(self) -> Optional[str]:
        return self._ruta_actual

    def registrar(self, ruta: str, fabrica: FabricaVista) -> None:
        """Asocia una ruta con la función que crea su vista."""
        if ruta in self._fabricas:
            raise ValueError(f"La ruta '{ruta}' ya está registrada.")
        self._fabricas[ruta] = fabrica

    def al_cambiar(self, oyente: OyenteRuta) -> None:
        """Suscribe una función que se llama tras cada navegación."""
        self._oyentes.append(oyente)

    def navegar(self, ruta: str) -> None:
        """Desmonta la vista actual y monta la de ``ruta``."""
        if ruta not in self._fabricas:
            raise KeyError(f"Ruta desconocida: '{ruta}'")
        self.cerrar()
        self._vista_actual = self._fabricas[ruta]()
        self._vista_actual.montar(self._contenedor)
        self._ruta_actual = ruta
        for oyente in self._oyentes:
            oyente(ruta)

    def cerrar(self) -> None:
        """Desmonta la vista actual, si existe."""
        if self._vista_actual is not None:
            self._vista_actual.desmontar()
        self._vista_actual = None
        self._ruta_actual = None
