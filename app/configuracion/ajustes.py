"""Constantes de configuración de la aplicación.

Mantener todos los valores "mágicos" en un único módulo evita que queden
dispersos por el código y facilita ajustarlos sin tocar la lógica.
"""

from typing import Final

# --- Identidad de la aplicación -------------------------------------------
NOMBRE_APLICACION: Final[str] = "Siembra Verde"

# --- Persistencia ------------------------------------------------------------
# El sufijo de versión permite migrar el formato de datos en el futuro.
CLAVE_ALMACENAMIENTO: Final[str] = "siembra_arboles.siembras.v1"

# --- Reglas de validación ---------------------------------------------------
CANTIDAD_MINIMA: Final[int] = 1
CANTIDAD_MAXIMA: Final[int] = 10_000
LONGITUD_MINIMA_TEXTO: Final[int] = 3
LONGITUD_MAXIMA_UBICACION: Final[int] = 120
LONGITUD_MAXIMA_RESPONSABLE: Final[int] = 80
LONGITUD_MAXIMA_NOTAS: Final[int] = 300

# --- Interfaz ---------------------------------------------------------------
CANTIDAD_ULTIMAS_SIEMBRAS: Final[int] = 5
DURACION_NOTIFICACION_MS: Final[int] = 2500
ID_CONTENEDOR_VISTAS: Final[str] = "contenido"
ID_BARRA_NAVEGACION: Final[str] = "navegacion"
ID_NOTIFICACION: Final[str] = "notificacion"
