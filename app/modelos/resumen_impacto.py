"""Objeto de valor con las métricas agregadas de impacto ambiental."""

from dataclasses import dataclass


@dataclass(frozen=True)
class ResumenImpacto:
    """Métricas globales calculadas a partir de las siembras activas.

    Atributos:
        total_arboles: Suma de árboles en siembras activas.
        total_siembras: Número de registros de siembra activos.
        especies_distintas: Cantidad de especies diferentes sembradas.
        co2_kg_anual: CO₂ estimado capturado al año (kg).
    """

    total_arboles: int = 0
    total_siembras: int = 0
    especies_distintas: int = 0
    co2_kg_anual: float = 0.0
