"""Pruebas de los modelos de dominio."""

from datetime import date

from app.modelos.estado_siembra import EstadoSiembra
from app.modelos.siembra import Siembra


def _siembra(**cambios) -> Siembra:
    datos = dict(
        identificador="abc",
        codigo_especie="ceiba",
        cantidad=5,
        ubicacion="Vereda El Roble",
        responsable="Ana",
        fecha=date(2026, 5, 1),
    )
    datos.update(cambios)
    return Siembra(**datos)


def test_flujo_de_estados():
    assert EstadoSiembra.PLANIFICADA.siguiente() is EstadoSiembra.SEMBRADA
    assert EstadoSiembra.SEMBRADA.siguiente() is EstadoSiembra.EN_CRECIMIENTO
    assert EstadoSiembra.EN_CRECIMIENTO.siguiente() is None
    assert EstadoSiembra.PERDIDA.siguiente() is None


def test_estado_perdida_no_es_activo():
    assert not EstadoSiembra.PERDIDA.es_activa
    assert all(e.es_activa for e in EstadoSiembra if e is not EstadoSiembra.PERDIDA)


def test_serializacion_ida_y_vuelta():
    original = _siembra(estado=EstadoSiembra.PLANIFICADA, notas="Con abono")
    assert Siembra.desde_diccionario(original.a_diccionario()) == original


def test_con_estado_no_modifica_el_original():
    original = _siembra()
    nueva = original.con_estado(EstadoSiembra.PERDIDA)
    assert original.estado is EstadoSiembra.SEMBRADA
    assert nueva.estado is EstadoSiembra.PERDIDA
    assert not nueva.es_activa
