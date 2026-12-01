"""Lectura de datos de prueba desde archivos JSON externos (carpeta data/)."""
import json
from pathlib import Path

import pytest

CARPETA_DATA = Path(__file__).resolve().parent.parent / "data"


def cargar_json(nombre_archivo):
    """Devuelve el contenido de data/<nombre_archivo> como dict."""
    with open(CARPETA_DATA / nombre_archivo, encoding="utf-8") as archivo:
        return json.load(archivo)


def casos_parametrizados(nombre_archivo, clave):
    """Convierte una lista del JSON en parámetros de pytest.

    Cada caso usa su campo "id" como nombre visible en el reporte,
    por ejemplo test_login_invalido[usuario_bloqueado].
    """
    casos = cargar_json(nombre_archivo)[clave]
    return [pytest.param(caso, id=caso["id"]) for caso in casos]
