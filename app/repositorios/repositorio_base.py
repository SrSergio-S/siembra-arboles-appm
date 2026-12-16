"""Contrato común para cualquier mecanismo de persistencia de siembras."""

from abc import ABC, abstractmethod
from typing import List, Optional

from app.modelos.siembra import Siembra


class RepositorioSiembras(ABC):
    """Interfaz abstracta del repositorio (patrón Repository).

    Los servicios dependen de esta abstracción y no de una implementación
    concreta (principio de inversión de dependencias), lo que permite usar
    ``localStorage`` en el navegador y memoria en las pruebas.
    """

    @abstractmethod
    def listar(self) -> List[Siembra]:
        """Devuelve todas las siembras almacenadas."""

    @abstractmethod
    def obtener(self, identificador: str) -> Optional[Siembra]:
        """Devuelve una siembra por su identificador o ``None``."""

    @abstractmethod
    def guardar(self, siembra: Siembra) -> None:
        """Inserta la siembra o la reemplaza si ya existe."""

    @abstractmethod
    def eliminar(self, identificador: str) -> bool:
        """Elimina una siembra; devuelve ``True`` si existía."""
