"""Modelo principal: un registro de siembra de árboles."""

from dataclasses import dataclass, field, replace
from datetime import date
from typing import Any, Dict

from app.modelos.estado_siembra import EstadoSiembra


@dataclass(frozen=True)
class Siembra:
    """Registro de una jornada de siembra.

    Es inmutable: cualquier cambio produce una nueva instancia
    (ver :meth:`con_estado`). Esto evita efectos secundarios ocultos entre
    la interfaz, el servicio y el repositorio.
    """

    identificador: str
    codigo_especie: str
    cantidad: int
    ubicacion: str
    responsable: str
    fecha: date
    estado: EstadoSiembra = EstadoSiembra.SEMBRADA
    notas: str = field(default="")

    # --- Comportamiento de dominio ------------------------------------------
    @property
    def es_activa(self) -> bool:
        """``True`` si los árboles de esta siembra siguen contando."""
        return self.estado.es_activa

    def con_estado(self, nuevo_estado: EstadoSiembra) -> "Siembra":
        """Devuelve una copia de la siembra con otro estado."""
        return replace(self, estado=nuevo_estado)

    # --- Serialización ------------------------------------------------------
    def a_diccionario(self) -> Dict[str, Any]:
        """Convierte la siembra en un diccionario apto para JSON."""
        return {
            "identificador": self.identificador,
            "codigo_especie": self.codigo_especie,
            "cantidad": self.cantidad,
            "ubicacion": self.ubicacion,
            "responsable": self.responsable,
            "fecha": self.fecha.isoformat(),
            "estado": self.estado.value,
            "notas": self.notas,
        }

    @classmethod
    def desde_diccionario(cls, datos: Dict[str, Any]) -> "Siembra":
        """Reconstruye una siembra a partir de un diccionario serializado."""
        return cls(
            identificador=str(datos["identificador"]),
            codigo_especie=str(datos["codigo_especie"]),
            cantidad=int(datos["cantidad"]),
            ubicacion=str(datos["ubicacion"]),
            responsable=str(datos["responsable"]),
            fecha=date.fromisoformat(datos["fecha"]),
            estado=EstadoSiembra.desde_valor(datos["estado"]),
            notas=str(datos.get("notas", "")),
        )
