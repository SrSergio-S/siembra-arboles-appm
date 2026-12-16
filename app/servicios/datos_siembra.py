"""Objeto de transferencia con los datos ya validados de una siembra."""

from dataclasses import dataclass
from datetime import date

from app.modelos.estado_siembra import EstadoSiembra


@dataclass(frozen=True)
class DatosSiembra:
    """Datos limpios y tipados producidos por :class:`ValidadorSiembra`."""

    codigo_especie: str
    cantidad: int
    ubicacion: str
    responsable: str
    fecha: date
    estado: EstadoSiembra
    notas: str
