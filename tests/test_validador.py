"""Pruebas de las reglas de validación."""

import pytest

from app.modelos.estado_siembra import EstadoSiembra
from app.servicios.errores import ErrorValidacion


def test_entrada_valida_produce_datos_limpios(validador, entrada_valida):
    entrada_valida["ubicacion"] = "  Parque    central  "
    datos = validador.validar(entrada_valida)
    assert datos.cantidad == 10
    assert datos.ubicacion == "Parque central"
    assert datos.estado is EstadoSiembra.SEMBRADA


@pytest.mark.parametrize(
    "campo, valor",
    [
        ("especie", "pino_inventado"),
        ("cantidad", "abc"),
        ("cantidad", "0"),
        ("cantidad", "10001"),
        ("ubicacion", "ab"),
        ("responsable", ""),
        ("fecha", "no-es-fecha"),
        ("estado", "perdida"),
        ("estado", "desconocido"),
        ("notas", "x" * 301),
    ],
)
def test_campos_invalidos(validador, entrada_valida, campo, valor):
    entrada_valida[campo] = valor
    with pytest.raises(ErrorValidacion) as error:
        validador.validar(entrada_valida)
    assert campo in error.value.errores


def test_fecha_futura_solo_si_planificada(validador, entrada_valida):
    entrada_valida["fecha"] = "2027-03-01"
    with pytest.raises(ErrorValidacion) as error:
        validador.validar(entrada_valida)
    assert "fecha" in error.value.errores

    entrada_valida["estado"] = "planificada"
    assert validador.validar(entrada_valida).estado is EstadoSiembra.PLANIFICADA


def test_acumula_todos_los_errores(validador):
    with pytest.raises(ErrorValidacion) as error:
        validador.validar({})
    assert {"especie", "cantidad", "ubicacion", "responsable", "fecha", "estado"} <= set(error.value.errores)
