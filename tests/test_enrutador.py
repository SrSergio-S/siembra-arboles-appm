"""Pruebas del enrutador y su protocolo de limpieza."""

import pytest

from app.navegacion.enrutador import Enrutador


class VistaFalsa:
    def __init__(self, registro: list, nombre: str) -> None:
        self._registro = registro
        self._nombre = nombre

    def montar(self, _contenedor) -> None:
        self._registro.append(f"montar:{self._nombre}")

    def desmontar(self) -> None:
        self._registro.append(f"desmontar:{self._nombre}")


def test_desmonta_la_vista_anterior_antes_de_montar_la_nueva():
    registro: list = []
    enrutador = Enrutador(contenedor=object())
    enrutador.registrar("a", lambda: VistaFalsa(registro, "a"))
    enrutador.registrar("b", lambda: VistaFalsa(registro, "b"))
    rutas: list = []
    enrutador.al_cambiar(rutas.append)

    enrutador.navegar("a")
    enrutador.navegar("b")
    enrutador.cerrar()

    assert registro == ["montar:a", "desmontar:a", "montar:b", "desmontar:b"]
    assert rutas == ["a", "b"]
    assert enrutador.ruta_actual is None


def test_ruta_desconocida_y_duplicada():
    enrutador = Enrutador(contenedor=object())
    enrutador.registrar("a", lambda: None)
    with pytest.raises(ValueError):
        enrutador.registrar("a", lambda: None)
    with pytest.raises(KeyError):
        enrutador.navegar("zzz")
