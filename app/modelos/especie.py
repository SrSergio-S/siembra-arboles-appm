"""Modelo que describe una especie de árbol disponible para sembrar."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Especie:
    """Especie de árbol del catálogo.

    Es inmutable (``frozen=True``) porque el catálogo es información de
    referencia que no debe modificarse durante la ejecución.

    Atributos:
        codigo: Identificador único y estable de la especie.
        nombre_comun: Nombre con el que se conoce popularmente.
        nombre_cientifico: Nombre en latín (binomial).
        co2_kg_anual: Estimación de CO₂ capturado por árbol adulto al año.
        altura_maxima_m: Altura aproximada que alcanza en metros.
        icono: Emoji usado como representación visual.
    """

    codigo: str
    nombre_comun: str
    nombre_cientifico: str
    co2_kg_anual: float
    altura_maxima_m: int
    icono: str
