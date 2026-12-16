"""Catálogo de especies: punto único de consulta de las especies."""

from typing import Dict, Iterable, Optional, Tuple

from app.modelos.especie import Especie


class CatalogoEspecies:
    """Colección de solo lectura de especies indexadas por código."""

    def __init__(self, especies: Iterable[Especie]) -> None:
        self._por_codigo: Dict[str, Especie] = {}
        for especie in especies:
            if especie.codigo in self._por_codigo:
                raise ValueError(f"Código de especie duplicado: {especie.codigo}")
            self._por_codigo[especie.codigo] = especie

    def listar(self) -> Tuple[Especie, ...]:
        """Devuelve todas las especies en el orden en que se registraron."""
        return tuple(self._por_codigo.values())

    def obtener(self, codigo: str) -> Optional[Especie]:
        """Busca una especie por su código; ``None`` si no existe."""
        return self._por_codigo.get(codigo)

    def existe(self, codigo: str) -> bool:
        """Indica si el código corresponde a una especie del catálogo."""
        return codigo in self._por_codigo
