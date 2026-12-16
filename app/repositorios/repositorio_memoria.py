"""Repositorio en memoria, útil para pruebas y como base de otros."""

from typing import Dict, Iterable, List, Optional

from app.modelos.siembra import Siembra
from app.repositorios.repositorio_base import RepositorioSiembras


class RepositorioMemoria(RepositorioSiembras):
    """Guarda las siembras en un diccionario que vive mientras dure el proceso."""

    def __init__(self, siembras_iniciales: Iterable[Siembra] = ()) -> None:
        self._siembras: Dict[str, Siembra] = {siembra.identificador: siembra for siembra in siembras_iniciales}

    def listar(self) -> List[Siembra]:
        return list(self._siembras.values())

    def obtener(self, identificador: str) -> Optional[Siembra]:
        return self._siembras.get(identificador)

    def guardar(self, siembra: Siembra) -> None:
        self._siembras[siembra.identificador] = siembra

    def eliminar(self, identificador: str) -> bool:
        return self._siembras.pop(identificador, None) is not None
