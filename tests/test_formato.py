"""Pruebas de las funciones de formato."""

from datetime import date

from app.ui.formato import formatear_fecha, formatear_numero


def test_formatear_numero():
    assert formatear_numero(12500) == "12.500"
    assert formatear_numero(1234.5) == "1.234,5"
    assert formatear_numero(0.0) == "0"


def test_formatear_fecha():
    assert formatear_fecha(date(2026, 12, 16)) == "16 dic 2026"
