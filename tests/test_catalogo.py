"""Pruebas del catálogo de especies."""

import pytest

from app.datos.catalogo_especies import CatalogoEspecies
from app.datos.especies_nativas import ESPECIES_NATIVAS


def test_catalogo_tiene_multiplo_de_tres_para_la_rejilla(catalogo):
    # La vista de especies usa 3 columnas: se ve completa con múltiplos de 3.
    assert len(catalogo.listar()) % 3 == 0


def test_obtener_y_existe(catalogo):
    assert catalogo.obtener("ceiba").nombre_comun == "Ceiba"
    assert catalogo.existe("ceiba")
    assert catalogo.obtener("inexistente") is None


def test_codigos_duplicados_lanzan_error():
    with pytest.raises(ValueError):
        CatalogoEspecies([ESPECIES_NATIVAS[0], ESPECIES_NATIVAS[0]])
