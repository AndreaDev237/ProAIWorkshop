"""
Configurazione centralizzata dell'applicazione
"""
import os


class Config:
    """Configurazione base dell'applicazione"""

    # Versione del modello
    MODEL_VERSION = "1.0.0"
    MODEL_TRAINED_DATE = "2024-10-01"

    # Paths
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    MODEL_DIR = os.path.join(BASE_DIR, 'model')
    MODEL_PATH = os.path.join(MODEL_DIR, 'model.pkl')
    SCALER_PATH = os.path.join(MODEL_DIR, 'scaler.pkl')

    # Limiti validazione
    MAX_VISIT_FREQUENCY = 1000
    MAX_ABANDONED_CARTS = 100
    MAX_DAYS_SINCE_VISIT = 365
    MAX_TOTAL_SPENT = 1000000.0
    MAX_PRODUCT_VIEWS = 10000

    # Settings applicazione
    DEBUG = os.getenv('DEBUG', 'False').lower() == 'true'
    HOST = os.getenv('HOST', '0.0.0.0')
    PORT = int(os.getenv('PORT', 5000))

    # Timezone UTC per timestamp
    TIMEZONE = 'UTC'

    # Logging
    LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
    LOG_FORMAT = '%(asctime)s - %(name)s - %(levelname)s - %(message)s'


class ProductionConfig(Config):
    """Configurazione per ambiente di produzione"""
    DEBUG = False


class DevelopmentConfig(Config):
    """Configurazione per ambiente di sviluppo"""
    DEBUG = True


# Seleziona configurazione in base all'ambiente
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}


def get_config(env='default'):
    return config.get(env, config['default'])