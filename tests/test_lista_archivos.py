"""Verifica que el navegador cargue todos los módulos de la app."""

import json

from scripts.generar_lista_archivos import ARCHIVO_LISTA, listar_modulos


def test_lista_de_archivos_actualizada():
    registrados = json.loads(ARCHIVO_LISTA.read_text(encoding="utf-8"))
    assert registrados == listar_modulos(), "Ejecuta: python scripts/generar_lista_archivos.py"
