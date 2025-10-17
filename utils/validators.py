"""
Validazione robusta degli input
"""
from marshmallow import Schema, fields, validates, ValidationError, post_load
from config import Config
from utils.logger import setup_logger

logger = setup_logger(__name__)


class PredictionInputSchema(Schema):
    """Schema di validazione per le predizioni"""

    visit_frequency = fields.Integer(required=True, strict=True)
    abandoned_carts = fields.Integer(required=True, strict=True)
    days_since_last_visit = fields.Integer(required=True, strict=True)
    total_spent = fields.Float(required=True, strict=True)
    product_views = fields.Integer(required=True, strict=True)
    is_mobile = fields.Integer(required=True, strict=True)
    newsletter_subscriber = fields.Integer(required=True, strict=True)

    @validates('visit_frequency')
    def validate_visit_frequency(self, value):
        if value < 0:
            raise ValidationError("visit_frequency must be non-negative")
        if value > Config.MAX_VISIT_FREQUENCY:
            raise ValidationError(f"visit_frequency cannot exceed {Config.MAX_VISIT_FREQUENCY}")

    @validates('abandoned_carts')
    def validate_abandoned_carts(self, value):
        if value < 0:
            raise ValidationError("abandoned_carts must be non-negative")
        if value > Config.MAX_ABANDONED_CARTS:
            raise ValidationError(f"abandoned_carts cannot exceed {Config.MAX_ABANDONED_CARTS}")

    @validates('days_since_last_visit')
    def validate_days_since_last_visit(self, value):
        if value < 0:
            raise ValidationError("days_since_last_visit must be non-negative")
        if value > Config.MAX_DAYS_SINCE_VISIT:
            raise ValidationError(f"days_since_last_visit cannot exceed {Config.MAX_DAYS_SINCE_VISIT}")

    @validates('total_spent')
    def validate_total_spent(self, value):
        if value < 0:
            raise ValidationError("total_spent must be non-negative")
        if value > Config.MAX_TOTAL_SPENT:
            raise ValidationError(f"total_spent cannot exceed {Config.MAX_TOTAL_SPENT}")

    @validates('product_views')
    def validate_product_views(self, value):
        if value < 0:
            raise ValidationError("product_views must be non-negative")
        if value > Config.MAX_PRODUCT_VIEWS:
            raise ValidationError(f"product_views cannot exceed {Config.MAX_PRODUCT_VIEWS}")

    @validates('is_mobile')
    def validate_is_mobile(self, value):
        if value not in [0, 1]:
            raise ValidationError("is_mobile must be 0 or 1")

    @validates('newsletter_subscriber')
    def validate_newsletter_subscriber(self, value):
        if value not in [0, 1]:
            raise ValidationError("newsletter_subscriber must be 0 or 1")

    @post_load
    def check_logical_consistency(self, data, **kwargs):
        """Valida la consistenza logica tra i campi"""

        # Se non ci sono visite, non possono esserci carrelli abbandonati
        if data['visit_frequency'] == 0 and data['abandoned_carts'] > 0:
            raise ValidationError(
                "Logical inconsistency: cannot have abandoned carts without visits"
            )

        # Se non ha mai visitato, days_since_last_visit dovrebbe essere alto
        if data['visit_frequency'] == 0 and data['days_since_last_visit'] < 30:
            logger.warning(
                f"Suspicious data: visit_frequency=0 but days_since_last_visit={data['days_since_last_visit']}"
            )

        # Se ha speso, deve aver visitato
        if data['total_spent'] > 0 and data['visit_frequency'] == 0:
            raise ValidationError(
                "Logical inconsistency: cannot have spent money without visits"
            )

        return data


def validate_prediction_input(data):
    """
    Valida l'input per una predizione

    Returns:
        tuple: (is_valid, validated_data_or_errors)
    """
    schema = PredictionInputSchema()
    try:
        validated_data = schema.load(data)
        logger.info("Input validation passed")
        return True, validated_data
    except ValidationError as e:
        logger.warning(f"Input validation failed: {e.messages}")
        return False, e.messages