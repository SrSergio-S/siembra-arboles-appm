"""Pruebas del repositorio persistente usando un almacenamiento falso."""

from datetime import date

from app.modelos.siembra import Siembra
from app.repositorios.repositorio_local_storage import RepositorioLocalStorage

CLAVE = "prueba"


class AlmacenamientoFalso:
    """Imita la API de ``window.localStorage``."""

    def __init__(self) -> None:
        self.datos: dict = {}

    def getItem(self, clave):  # noqa: N802
        return self.datos.get(clave)

    def setItem(self, clave, valor):  # noqa: N802
        self.datos[clave] = valor


def _siembra(identificador: str) -> Siembra:
    return Siembra(identificador, "ceiba", 3, "Parque", "Luis", date(2026, 1, 1))


def test_los_datos_persisten_entre_instancias():
    almacenamiento = AlmacenamientoFalso()
    RepositorioLocalStorage(almacenamiento, CLAVE).guardar(_siembra("a"))
    recargado = RepositorioLocalStorage(almacenamiento, CLAVE)
    assert recargado.obtener("a") == _siembra("a")


def test_eliminar_actualiza_el_almacenamiento():
    almacenamiento = AlmacenamientoFalso()
    repositorio = RepositorioLocalStorage(almacenamiento, CLAVE)
    repositorio.guardar(_siembra("a"))
    assert repositorio.eliminar("a")
    assert not repositorio.eliminar("a")
    assert RepositorioLocalStorage(almacenamiento, CLAVE).listar() == []


def test_datos_corruptos_no_rompen_la_app():
    almacenamiento = AlmacenamientoFalso()
    almacenamiento.setItem(CLAVE, "{esto no es json")
    assert RepositorioLocalStorage(almacenamiento, CLAVE).listar() == []
