"""Cálculo de las métricas de impacto ambiental."""

from collections import Counter
from typing import Dict, Iterable

from app.datos.catalogo_especies import CatalogoEspecies
from app.modelos.resumen_impacto import ResumenImpacto
from app.modelos.siembra import Siembra


class CalculadoraImpacto:
    """Agrega las siembras activas en un :class:`ResumenImpacto`."""

    def __init__(self, catalogo: CatalogoEspecies) -> None:
        self._catalogo = catalogo

    def calcular(self, siembras: Iterable[Siembra]) -> ResumenImpacto:
        """Calcula el resumen considerando solo las siembras activas."""
        activas = [siembra for siembra in siembras if siembra.es_activa]
        return ResumenImpacto(
            total_arboles=sum(siembra.cantidad for siembra in activas),
            total_siembras=len(activas),
            especies_distintas=len({siembra.codigo_especie for siembra in activas}),
            co2_kg_anual=round(sum(self._co2_de(siembra) for siembra in activas), 1),
        )

    @staticmethod
    def arboles_por_especie(siembras: Iterable[Siembra]) -> Dict[str, int]:
        """Total de árboles activos agrupados por código de especie."""
        conteo: Counter = Counter()
        for siembra in siembras:
            if siembra.es_activa:
                conteo[siembra.codigo_especie] += siembra.cantidad
        return dict(conteo)

    def _co2_de(self, siembra: Siembra) -> float:
        """CO₂ anual estimado de una siembra (0 si la especie no existe)."""
        especie = self._catalogo.obtener(siembra.codigo_especie)
        return especie.co2_kg_anual * siembra.cantidad if especie else 0.0
