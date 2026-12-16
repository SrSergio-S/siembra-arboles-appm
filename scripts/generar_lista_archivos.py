"""Genera ``app_archivos.json`` con los módulos Python que carga el navegador.

Uso (desde la raíz del proyecto)::

    python scripts/generar_lista_archivos.py

Debe ejecutarse cada vez que se agregue, renombre o elimine un archivo
``.py`` dentro de ``app/``. Las pruebas verifican que la lista esté al día.
"""

import json
from pathlib import Path
from typing import List

RAIZ_PROYECTO = Path(__file__).resolve().parent.parent
DIRECTORIO_APP = RAIZ_PROYECTO / "app"
ARCHIVO_LISTA = RAIZ_PROYECTO / "app_archivos.json"


def listar_modulos() -> List[str]:
    """Rutas relativas (con ``/``) de todos los ``.py`` del paquete ``app``."""
    return sorted(
        ruta.relative_to(RAIZ_PROYECTO).as_posix()
        for ruta in DIRECTORIO_APP.rglob("*.py")
        if "__pycache__" not in ruta.parts
    )


def main() -> None:
    modulos = listar_modulos()
    ARCHIVO_LISTA.write_text(json.dumps(modulos, indent=2) + "\n", encoding="utf-8")
    print(f"{len(modulos)} módulos escritos en {ARCHIVO_LISTA.name}")


if __name__ == "__main__":
    main()
