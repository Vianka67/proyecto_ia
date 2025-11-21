import logging
import sys


def setup_logger(name: str = "MedicalAppLogger", level: int = logging.DEBUG) -> logging.Logger:
    """
    Configura y devuelve una instancia de logger con un formato estándar.

    Args:
        name (str): El nombre del logger.
        level (int): El nivel mínimo de registro (e.g., logging.DEBUG, logging.INFO).

    Returns:
        logging.Logger: La instancia del logger configurado.
    """
    logger = logging.getLogger(name)
    logger.setLevel(level)

    # Evita añadir manejadores duplicados si el logger ya fue configurado en otro lugar
    if not logger.handlers:
        # Crear un manejador que envíe los registros a la salida estándar (consola)
        handler = logging.StreamHandler(sys.stdout)
        handler.setLevel(level)

        # Crear un formato para los mensajes de log
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)

    return logger

# Crear una instancia única del logger para ser importada en toda la aplicación
log = setup_logger()