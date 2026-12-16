"""Estados del ciclo de vida de una siembra."""

from enum import Enum
from typing import Optional


class EstadoSiembra(Enum):
    """Etapas por las que pasa una siembra.

    El flujo normal es: PLANIFICADA → SEMBRADA → EN_CRECIMIENTO.
    Cualquier estado activo puede terminar en PERDIDA.
    """

    PLANIFICADA = "planificada"
    SEMBRADA = "sembrada"
    EN_CRECIMIENTO = "en_crecimiento"
    PERDIDA = "perdida"

    @property
    def etiqueta(self) -> str:
        """Texto legible para mostrar en la interfaz."""
        return _ETIQUETAS[self]

    @property
    def es_activa(self) -> bool:
        """Indica si los árboles de este estado siguen contando."""
        return self is not EstadoSiembra.PERDIDA

    def siguiente(self) -> Optional["EstadoSiembra"]:
        """Devuelve el próximo estado del flujo normal, o ``None`` si es final."""
        return _SIGUIENTE_ESTADO.get(self)

    @classmethod
    def desde_valor(cls, valor: str) -> "EstadoSiembra":
        """Convierte un texto en estado; lanza ``ValueError`` si no existe."""
        return cls(valor)


# Tablas de apoyo definidas fuera de la clase para no convertirse en miembros
# del Enum.
_ETIQUETAS = {
    EstadoSiembra.PLANIFICADA: "Planificada",
    EstadoSiembra.SEMBRADA: "Sembrada",
    EstadoSiembra.EN_CRECIMIENTO: "En crecimiento",
    EstadoSiembra.PERDIDA: "Perdida",
}

_SIGUIENTE_ESTADO = {
    EstadoSiembra.PLANIFICADA: EstadoSiembra.SEMBRADA,
    EstadoSiembra.SEMBRADA: EstadoSiembra.EN_CRECIMIENTO,
}
