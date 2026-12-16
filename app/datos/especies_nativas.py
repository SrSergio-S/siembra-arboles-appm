"""Lista de especies nativas disponibles para sembrar.

Los valores de CO₂ son estimaciones promedio por árbol adulto y año, con
fines educativos; varían según clima, suelo y edad del árbol.
"""

from typing import Tuple

from app.modelos.especie import Especie

ESPECIES_NATIVAS: Tuple[Especie, ...] = (
    Especie("guayacan", "Guayacán amarillo", "Handroanthus chrysanthus", 18.0, 25, "🌼"),
    Especie("ceiba", "Ceiba", "Ceiba pentandra", 25.0, 60, "🌳"),
    Especie("saman", "Samán", "Samanea saman", 24.0, 30, "🌳"),
    Especie("cedro", "Cedro", "Cedrela odorata", 20.0, 35, "🌲"),
    Especie("roble", "Roble andino", "Quercus humboldtii", 22.0, 25, "🌰"),
    Especie("nogal", "Nogal cafetero", "Cordia alliodora", 16.0, 30, "🍃"),
    Especie("caoba", "Caoba", "Swietenia macrophylla", 21.0, 40, "🪵"),
    Especie("jacaranda", "Jacaranda", "Jacaranda mimosifolia", 14.0, 15, "💜"),
    Especie("arrayan", "Arrayán", "Myrcia popayanensis", 10.0, 12, "🌿"),
)
