"""Tarjeta de una especie del catálogo (ocupa una columna)."""

from typing import Any

from app.modelos.especie import Especie
from app.ui.dom import Dom
from app.ui.formato import formatear_numero


class TarjetaEspecie:
    """Muestra la especie, su captura de CO₂ y cuántos árboles se han sembrado."""

    def __init__(self, dom: Dom, especie: Especie, arboles_sembrados: int) -> None:
        self._dom = dom
        self._especie = especie
        self._arboles_sembrados = arboles_sembrados

    def renderizar(self) -> Any:
        especie = self._especie
        tarjeta = self._dom.crear("article", "tarjeta especie ocupa-1", atributos={"title": especie.nombre_cientifico})
        return self._dom.agregar(
            tarjeta,
            self._dom.crear("span", "especie-icono", especie.icono, {"aria-hidden": "true"}),
            self._dom.crear("strong", "especie-nombre", especie.nombre_comun),
            self._dom.crear("em", "especie-cientifico", especie.nombre_cientifico),
            self._dom.crear("span", "especie-dato", f"{formatear_numero(especie.co2_kg_anual)} kg CO₂/año"),
            self._dom.crear("span", "especie-sembrados", f"🌱 {formatear_numero(self._arboles_sembrados)}"),
        )
