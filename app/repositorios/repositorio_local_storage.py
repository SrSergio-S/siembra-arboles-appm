"""Repositorio persistente sobre el ``localStorage`` del navegador."""

import json
from typing import List, Optional, Protocol

from app.modelos.siembra import Siembra
from app.repositorios.repositorio_memoria import RepositorioMemoria


class AlmacenamientoClaveValor(Protocol):
    """Interfaz mínima que cumple ``window.localStorage``.

    Definirla como ``Protocol`` permite inyectar un objeto falso en las
    pruebas sin depender del navegador.
    """

    def getItem(self, clave: str) -> Optional[str]:  # noqa: N802 (API de JS)
        ...

    def setItem(self, clave: str, valor: str) -> None:  # noqa: N802 (API de JS)
        ...


class RepositorioLocalStorage(RepositorioMemoria):
    """Mantiene una copia en memoria y la sincroniza con ``localStorage``.

    Se lee una sola vez al construirse y se escribe tras cada cambio, de modo
    que las consultas son rápidas y los datos sobreviven al cerrar la app.
    """

    def __init__(self, almacenamiento: AlmacenamientoClaveValor, clave: str) -> None:
        self._almacenamiento = almacenamiento
        self._clave = clave
        super().__init__(self._cargar())

    # --- Operaciones de escritura (sincronizan con el almacenamiento) -------
    def guardar(self, siembra: Siembra) -> None:
        super().guardar(siembra)
        self._persistir()

    def eliminar(self, identificador: str) -> bool:
        eliminada = super().eliminar(identificador)
        if eliminada:
            self._persistir()
        return eliminada

    # --- Métodos privados ---------------------------------------------------
    def _cargar(self) -> List[Siembra]:
        """Lee y deserializa las siembras; ignora datos corruptos."""
        contenido = self._almacenamiento.getItem(self._clave)
        if not contenido:
            return []
        try:
            registros = json.loads(contenido)
            return [Siembra.desde_diccionario(registro) for registro in registros]
        except (ValueError, KeyError, TypeError):
            # Datos dañados o de un formato antiguo: se empieza de cero
            # en lugar de bloquear la aplicación.
            return []

    def _persistir(self) -> None:
        """Serializa todas las siembras y las escribe en el almacenamiento."""
        registros = [siembra.a_diccionario() for siembra in self.listar()]
        self._almacenamiento.setItem(self._clave, json.dumps(registros, ensure_ascii=False))
