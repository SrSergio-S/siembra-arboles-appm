"""Fixtures compartidas por las pruebas."""

from datetime import date
from itertools import count

import pytest

from app.datos.catalogo_especies import CatalogoEspecies
from app.datos.especies_nativas import ESPECIES_NATIVAS
from app.repositorios.repositorio_memoria import RepositorioMemoria
from app.servicios.calculadora_impacto import CalculadoraImpacto
from app.servicios.servicio_siembras import ServicioSiembras
from app.servicios.validador_siembra import ValidadorSiembra

HOY = date(2026, 12, 16)


@pytest.fixture
def catalogo() -> CatalogoEspecies:
    return CatalogoEspecies(ESPECIES_NATIVAS)


@pytest.fixture
def validador(catalogo: CatalogoEspecies) -> ValidadorSiembra:
    return ValidadorSiembra(catalogo, obtener_hoy=lambda: HOY)


@pytest.fixture
def servicio(catalogo: CatalogoEspecies, validador: ValidadorSiembra) -> ServicioSiembras:
    contador = count(1)
    return ServicioSiembras(
        repositorio=RepositorioMemoria(),
        validador=validador,
        calculadora=CalculadoraImpacto(catalogo),
        generar_identificador=lambda: f"id-{next(contador)}",
    )


@pytest.fixture
def entrada_valida() -> dict:
    return {
        "especie": "ceiba",
        "cantidad": "10",
        "ubicacion": "Parque central",
        "responsable": "Grupo ecológico",
        "fecha": "2026-12-01",
        "estado": "sembrada",
        "notas": "",
    }
