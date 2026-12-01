"""Helper reutilizable para validar respuestas de la API."""
import logging

logger = logging.getLogger(__name__)


def validar_respuesta(respuesta, status_esperado):
    """Verifica que el código de estado HTTP sea el esperado."""
    logger.info(
        "Validando código HTTP: esperado=%s, recibido=%s",
        status_esperado,
        respuesta.status_code,
    )
    assert respuesta.status_code == status_esperado, (
        f"Se esperaba el código HTTP {status_esperado}, "
        f"pero se recibió {respuesta.status_code}"
    )
