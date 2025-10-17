"""
Preprocessing dei dati prima della predizione
"""
import numpy as np
from utils.logger import setup_logger

logger = setup_logger(__name__)


class DataPreprocessor:
    """Gestisce il preprocessing dei dati per il modello"""

    def __init__(self, scaler):
        """
        Inizializza il preprocessor con lo scaler trainato

        Args:
            scaler: sklearn scaler object (già fittato sui dati di training)
        """
        self.scaler = scaler
        self.feature_names = [
            'visit_frequency',
            'abandoned_carts',
            'days_since_last_visit',
            'total_spent',
            'product_views',
            'is_mobile',
            'newsletter_subscriber'
        ]
        logger.info("DataPreprocessor initialized")

    def prepare_features(self, input_data):
        """
        Prepara le features nell'ordine corretto per il modello

        Args:
            input_data: dict con i dati validati

        Returns:
            numpy array con features nell'ordine corretto
        """
        try:
            # Estrai le features nell'ordine corretto
            features = [input_data[name] for name in self.feature_names]
            features_array = np.array(features).reshape(1, -1)

            logger.debug(f"Raw features: {features}")

            # Applica lo stesso preprocessing del training
            scaled_features = self.scaler.transform(features_array)

            logger.debug(f"Scaled features shape: {scaled_features.shape}")

            return scaled_features

        except KeyError as e:
            logger.error(f"Missing feature in input data: {e}")
            raise ValueError(f"Missing required feature: {e}")
        except Exception as e:
            logger.error(f"Error in feature preparation: {e}")
            raise

    def create_feature_dict(self, input_data):
        """Crea un dizionario ordinato delle features per debugging"""
        return {name: input_data[name] for name in self.feature_names}