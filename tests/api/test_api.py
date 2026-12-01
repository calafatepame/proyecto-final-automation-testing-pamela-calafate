"""Pruebas de API sobre JSONPlaceholder: GET, POST, DELETE, error y flujo encadenado."""
import logging

from api.metodos_http import (
    crear_publicacion,
    eliminar_publicacion,
    obtener_endpoint_inexistente,
    obtener_publicacion,
    obtener_usuario,
)
from api.validaciones import validar_respuesta

logger = logging.getLogger(__name__)


def test_obtener_publicacion():
    """GET: código 200, estructura y contenido de la respuesta."""
    logger.info("Iniciando test: obtener publicación")
    respuesta = obtener_publicacion(1)

    validar_respuesta(respuesta, 200)

    datos = respuesta.json()
    logger.info("Validando estructura de la respuesta")
    assert isinstance(datos, dict)
    for clave in ("userId", "id", "title", "body"):
        assert clave in datos, f"Falta la clave '{clave}' en la respuesta"

    logger.info("Validando contenido de la respuesta")
    assert datos["id"] == 1
    assert datos["userId"] == 1
    assert isinstance(datos["title"], str) and datos["title"] != ""


def test_crear_publicacion():
    """POST: código 201 y lo creado coincide con lo enviado."""
    logger.info("Iniciando test: crear publicación")
    nueva = {
        "title": "Mi primera publicación",
        "body": "Estoy aprendiendo API con Python y requests",
        "userId": 1,
    }
    respuesta = crear_publicacion(nueva)

    validar_respuesta(respuesta, 201)

    datos = respuesta.json()
    logger.info("Validando estructura de la respuesta")
    assert isinstance(datos, dict)
    assert "id" in datos

    logger.info("Validando contenido de la respuesta")
    assert datos["title"] == nueva["title"]
    assert datos["body"] == nueva["body"]
    assert datos["userId"] == nueva["userId"]


def test_eliminar_publicacion():
    """DELETE: código 200 y cuerpo vacío."""
    logger.info("Iniciando test: eliminar publicación")
    respuesta = eliminar_publicacion(1)

    validar_respuesta(respuesta, 200)

    logger.info("Validando que el cuerpo de la respuesta esté vacío")
    datos = respuesta.json()
    assert isinstance(datos, dict)
    assert datos == {}


def test_endpoint_inexistente():
    """Escenario de error: un endpoint que no existe devuelve 404."""
    logger.info("Iniciando test: endpoint inexistente")
    respuesta = obtener_endpoint_inexistente()

    validar_respuesta(respuesta, 404)


def test_flujo_encadenado_publicacion_y_autor():
    """Encadenamiento: el resultado de la 1.ª petición alimenta la 2.ª.

    1) GET de una publicación -> se toma su userId.
    2) GET del usuario con ese userId -> debe ser el autor de la publicación.
    """
    logger.info("Iniciando test: flujo encadenado publicación -> autor")

    respuesta_post = obtener_publicacion(1)
    validar_respuesta(respuesta_post, 200)
    user_id = respuesta_post.json()["userId"]
    logger.info("userId obtenido de la publicación: %s", user_id)

    respuesta_usuario = obtener_usuario(user_id)
    validar_respuesta(respuesta_usuario, 200)

    usuario = respuesta_usuario.json()
    logger.info("Validando que el usuario sea el autor de la publicación")
    assert isinstance(usuario, dict)
    assert usuario["id"] == user_id
    assert "name" in usuario and "email" in usuario
