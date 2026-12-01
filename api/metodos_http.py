"""Funciones que hacen las peticiones HTTP a JSONPlaceholder.

Los tests importan estas funciones y solo se encargan de validar:
la lógica de la petición queda separada de las aserciones.
"""
import logging

import requests

logger = logging.getLogger(__name__)

BASE_URL = "https://jsonplaceholder.typicode.com"
TIMEOUT = 10  # segundos


def obtener_publicacion(post_id=1):
    """GET /posts/{id}"""
    url = f"{BASE_URL}/posts/{post_id}"
    logger.info("GET %s", url)
    return requests.get(url, timeout=TIMEOUT)


def crear_publicacion(datos):
    """POST /posts, con los datos enviados como JSON."""
    url = f"{BASE_URL}/posts"
    logger.info("POST %s con datos: %s", url, datos)
    headers = {"Content-type": "application/json; charset=UTF-8"}
    return requests.post(url, json=datos, headers=headers, timeout=TIMEOUT)


def eliminar_publicacion(post_id=1):
    """DELETE /posts/{id}"""
    url = f"{BASE_URL}/posts/{post_id}"
    logger.info("DELETE %s", url)
    return requests.delete(url, timeout=TIMEOUT)


def obtener_usuario(user_id):
    """GET /users/{id}"""
    url = f"{BASE_URL}/users/{user_id}"
    logger.info("GET %s", url)
    return requests.get(url, timeout=TIMEOUT)


def obtener_endpoint_inexistente():
    """GET a un endpoint que no existe (escenario de error)."""
    url = f"{BASE_URL}/endpoint-inexistente"
    logger.info("GET %s (endpoint inexistente)", url)
    return requests.get(url, timeout=TIMEOUT)
