"""
Configurazione centralizzata del logging
"""
import logging
import sys
from config import Config


def setup_logger(name):
    """
    Configura un logger con formato standardizzato

    Args:
        name: nome del logger

    Returns:
        logging.Logger: logger configurato
    """
    logger = logging.getLogger(name)
    logger.setLevel(getattr(logging, Config.LOG_LEVEL))

    # Se il logger ha già handlers, non aggiungerne altri
    if not logger.handlers:
        handler = logging.StreamHandler(sys.stdout)
        handler.setLevel(getattr(logging, Config.LOG_LEVEL))

        formatter = logging.Formatter(Config.LOG_FORMAT)
        handler.setFormatter(formatter)

        logger.addHandler(handler)

    return logger


# Logger globale per l'applicazione
app_logger = setup_logger('ecommerce_api')