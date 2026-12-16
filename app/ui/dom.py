"""Envoltorio orientado a objetos sobre el ``document`` del navegador."""

from typing import Any, Mapping, Optional


class Dom:
    """Fachada mínima para crear y manipular elementos HTML.

    Centraliza el acceso al DOM para que los componentes no dependan
    directamente del módulo ``js`` de Pyodide. El texto siempre se asigna con
    ``textContent`` (nunca ``innerHTML``) para evitar inyección de HTML.
    """

    def __init__(self, documento: Any) -> None:
        self._documento = documento

    def buscar_por_id(self, identificador: str) -> Any:
        """Devuelve el elemento con ese ``id``; falla si no existe."""
        elemento = self._documento.getElementById(identificador)
        if elemento is None:
            raise LookupError(f"No se encontró el elemento #{identificador}")
        return elemento

    def crear(
        self,
        etiqueta: str,
        clases: str = "",
        texto: Optional[str] = None,
        atributos: Optional[Mapping[str, str]] = None,
    ) -> Any:
        """Crea un elemento con clases, texto y atributos opcionales."""
        elemento = self._documento.createElement(etiqueta)
        if clases:
            elemento.className = clases
        if texto is not None:
            elemento.textContent = texto
        for nombre, valor in (atributos or {}).items():
            elemento.setAttribute(nombre, valor)
        return elemento

    @staticmethod
    def agregar(padre: Any, *hijos: Any) -> Any:
        """Añade los hijos al padre en orden y devuelve el padre."""
        for hijo in hijos:
            padre.appendChild(hijo)
        return padre

    @staticmethod
    def vaciar(elemento: Any) -> None:
        """Elimina todos los hijos de un elemento."""
        elemento.replaceChildren()
