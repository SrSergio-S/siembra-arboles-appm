"""Funciones puras de formato de datos para la interfaz."""

from datetime import date

_MESES = ("ene", "feb", "mar", "abr", "may", "jun", "jul", "ago", "sep", "oct", "nov", "dic")


def formatear_numero(valor: float) -> str:
    """Formatea con separador de miles español: ``12500.5`` → ``12.500,5``."""
    texto = f"{int(valor):,}" if float(valor).is_integer() else f"{valor:,.1f}"
    # Intercambia separadores del formato inglés al español.
    return texto.replace(",", "_").replace(".", ",").replace("_", ".")


def formatear_fecha(fecha: date) -> str:
    """Formatea una fecha de forma corta: ``2026-12-16`` → ``16 dic 2026``."""
    return f"{fecha.day} {_MESES[fecha.month - 1]} {fecha.year}"
