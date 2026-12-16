"""Excepciones propias del dominio de la aplicación."""

from typing import Dict


class ErrorDominio(Exception):
    """Clase base de todos los errores de negocio de la aplicación."""


class ErrorValidacion(ErrorDominio):
    """Los datos de entrada no cumplen las reglas de negocio.

    Atributos:
        errores: Diccionario ``campo -> mensaje`` para mostrar en el formulario.
    """

    def __init__(self, errores: Dict[str, str]) -> None:
        super().__init__("Los datos de la siembra no son válidos.")
        self.errores = dict(errores)


class SiembraNoEncontrada(ErrorDominio):
    """Se intentó operar sobre una siembra que no existe."""

    def __init__(self, identificador: str) -> None:
        super().__init__(f"No existe la siembra '{identificador}'.")
        self.identificador = identificador
