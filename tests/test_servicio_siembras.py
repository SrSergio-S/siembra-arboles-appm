"""Pruebas de los casos de uso del servicio."""

import pytest

from app.modelos.estado_siembra import EstadoSiembra
from app.servicios.errores import ErrorDominio, SiembraNoEncontrada


def test_registrar_y_listar_ordenado(servicio, entrada_valida):
    servicio.registrar(entrada_valida)
    servicio.registrar({**entrada_valida, "fecha": "2026-12-10"})
    fechas = [s.fecha.isoformat() for s in servicio.listar()]
    assert fechas == ["2026-12-10", "2026-12-01"]
    assert len(servicio.ultimas(1)) == 1


def test_resumen_ignora_siembras_perdidas(servicio, entrada_valida):
    ceiba = servicio.registrar(entrada_valida)  # 10 ceibas × 25 kg
    servicio.registrar({**entrada_valida, "especie": "arrayan", "cantidad": "4"})  # 4 × 10 kg
    resumen = servicio.resumen()
    assert (resumen.total_arboles, resumen.especies_distintas, resumen.co2_kg_anual) == (14, 2, 290.0)

    servicio.marcar_perdida(ceiba.identificador)
    resumen = servicio.resumen()
    assert (resumen.total_arboles, resumen.total_siembras, resumen.co2_kg_anual) == (4, 1, 40.0)
    assert servicio.arboles_por_especie() == {"arrayan": 4}


def test_avanzar_estado_hasta_el_final(servicio, entrada_valida):
    siembra = servicio.registrar({**entrada_valida, "estado": "planificada"})
    assert servicio.avanzar_estado(siembra.identificador).estado is EstadoSiembra.SEMBRADA
    assert servicio.avanzar_estado(siembra.identificador).estado is EstadoSiembra.EN_CRECIMIENTO
    with pytest.raises(ErrorDominio):
        servicio.avanzar_estado(siembra.identificador)


def test_marcar_perdida_dos_veces_falla(servicio, entrada_valida):
    siembra = servicio.registrar(entrada_valida)
    servicio.marcar_perdida(siembra.identificador)
    with pytest.raises(ErrorDominio):
        servicio.marcar_perdida(siembra.identificador)


def test_eliminar(servicio, entrada_valida):
    siembra = servicio.registrar(entrada_valida)
    servicio.eliminar(siembra.identificador)
    assert servicio.listar() == []
    with pytest.raises(SiembraNoEncontrada):
        servicio.eliminar(siembra.identificador)
