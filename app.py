"""
API Flask per servire predizioni di propensione all'acquisto e-commerce
"""
from flask import Flask, request, jsonify
import joblib
import numpy as np
from datetime import datetime
import os
import traceback

from config import get_config, Config
from utils.logger import app_logger
from utils.validators import validate_prediction_input
from utils.preprocessor import DataPreprocessor

# Inizializza Flask
app = Flask(__name__)
app.config.from_object(get_config(os.getenv('FLASK_ENV', 'development')))

# Caricamento modello e scaler UNA SOLA VOLTA all'avvio
app_logger.info("Loading model and scaler...")

try:
    model = joblib.load(Config.MODEL_PATH)
    scaler = joblib.load(Config.SCALER_PATH)
    preprocessor = DataPreprocessor(scaler)

    app_logger.info("Model and scaler loaded successfully")
    app_logger.info(f"Model type: {type(model).__name__}")
    app_logger.info(f"Model version: {Config.MODEL_VERSION}")

except FileNotFoundError as e:
    app_logger.error(f"Model files not found: {e}")
    app_logger.error("Run 'python model/model_trainer.py' first to create model files")
    raise
except Exception as e:
    app_logger.error(f"Error loading model: {e}")
    raise


# Helper functions
def create_error_response(message, error_code="ERROR", status_code=400):
    """Crea risposta di errore standardizzata"""
    return jsonify({
        "status": "error",
        "message": message,
        "error_code": error_code
    }), status_code


def create_success_response(data):
    """Crea risposta di successo standardizzata"""
    return jsonify({
        "status": "success",
        "data": data
    }), 200


# Endpoints
@app.route('/', methods=['GET'])
def home():
    """Endpoint di benvenuto"""
    return jsonify({
        "message": "E-commerce Purchase Prediction API",
        "version": Config.MODEL_VERSION,
        "endpoints": {
            "health": "/health",
            "model_info": "/model/info",
            "predict": "/predict (POST)",
            "predict_batch": "/predict/batch (POST)"
        }
    })


@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    try:
        if model is None:
            return create_error_response(
                "Model not loaded",
                "MODEL_NOT_LOADED",
                503
            )

        # Test veloce del modello
        test_data = np.array([[10, 2, 5, 100.0, 15, 1, 1]])
        test_scaled = scaler.transform(test_data)
        _ = model.predict_proba(test_scaled)

        return jsonify({
            "status": "healthy",
            "model_loaded": True,
            "model_version": Config.MODEL_VERSION,
            "timestamp": datetime.utcnow().isoformat() + 'Z'
        }), 200

    except Exception as e:
        app_logger.error(f"Health check failed: {e}")
        return create_error_response(
            "Health check failed",
            "HEALTH_CHECK_FAILED",
            503
        )


@app.route('/model/info', methods=['GET'])
def model_info():
    """Restituisce informazioni sul modello"""
    try:
        info = {
            "model_type": type(model).__name__,
            "model_version": Config.MODEL_VERSION,
            "trained_date": Config.MODEL_TRAINED_DATE,
            "features": [
                "visit_frequency",
                "abandoned_carts",
                "days_since_last_visit",
                "total_spent",
                "product_views",
                "is_mobile",
                "newsletter_subscriber"
            ],
            "output": {
                "purchase_probability": "float (0.0-1.0)",
                "confidence_score": "float",
                "prediction_timestamp": "ISO datetime",
                "model_version": "string"
            }
        }

        if hasattr(model, 'n_estimators'):
            info['n_estimators'] = model.n_estimators

        return create_success_response(info)

    except Exception as e:
        app_logger.error(f"Error getting model info: {e}")
        return create_error_response(
            "Error retrieving model information",
            "MODEL_INFO_ERROR"
        )


@app.route('/predict', methods=['POST'])
def predict():
    """Endpoint principale per predizioni singole"""
    try:
        # Valida Content-Type
        if not request.is_json:
            app_logger.warning("Request without JSON content-type")
            return create_error_response(
                "Content-Type must be application/json",
                "INVALID_CONTENT_TYPE",
                415
            )

        # Ottieni dati
        input_data = request.get_json()

        if not input_data:
            return create_error_response(
                "Empty request body",
                "EMPTY_REQUEST"
            )

        app_logger.info(f"Received prediction request: {input_data}")

        # Valida input
        is_valid, result = validate_prediction_input(input_data)

        if not is_valid:
            return create_error_response(
                f"Validation error: {result}",
                "VALIDATION_ERROR"
            )

        validated_data = result

        # Preprocessing
        try:
            features = preprocessor.prepare_features(validated_data)
        except ValueError as e:
            return create_error_response(
                f"Preprocessing error: {str(e)}",
                "PREPROCESSING_ERROR"
            )

        # Predizione
        try:
            prediction_proba = model.predict_proba(features)[0][1]

            # Calcola confidence score
            if hasattr(model, 'estimators_'):
                tree_predictions = np.array([
                    tree.predict_proba(features)[0][1]
                    for tree in model.estimators_
                ])
                confidence = 1.0 - min(np.std(tree_predictions), 0.5) * 2
            else:
                confidence = 0.85

            app_logger.info(
                f"Prediction: {prediction_proba:.3f}, Confidence: {confidence:.3f}"
            )

        except Exception as e:
            app_logger.error(f"Prediction error: {e}")
            app_logger.error(traceback.format_exc())
            return create_error_response(
                "Error during model prediction",
                "PREDICTION_ERROR",
                500
            )

        # Prepara risposta
        response_data = {
            "purchase_probability": round(float(prediction_proba), 4),
            "confidence_score": round(float(confidence), 4),
            "prediction_timestamp": datetime.utcnow().isoformat() + 'Z',
            "model_version": Config.MODEL_VERSION
        }

        app_logger.info("Prediction successful")
        return create_success_response(response_data)

    except Exception as e:
        app_logger.error(f"Unexpected error in /predict: {e}")
        app_logger.error(traceback.format_exc())
        return create_error_response(
            "Internal server error",
            "INTERNAL_ERROR",
            500
        )


@app.route('/predict/batch', methods=['POST'])
def predict_batch():
    """Endpoint per predizioni multiple (batch)"""
    try:
        if not request.is_json:
            return create_error_response(
                "Content-Type must be application/json",
                "INVALID_CONTENT_TYPE",
                415
            )

        input_data = request.get_json()

        if not isinstance(input_data, list):
            return create_error_response(
                "Request body must be a list of prediction requests",
                "INVALID_FORMAT"
            )

        MAX_BATCH_SIZE = 100
        if len(input_data) > MAX_BATCH_SIZE:
            return create_error_response(
                f"Batch size exceeds maximum of {MAX_BATCH_SIZE}",
                "BATCH_TOO_LARGE"
            )

        app_logger.info(f"Received batch prediction request with {len(input_data)} items")

        results = []
        errors = []

        for idx, item in enumerate(input_data):
            try:
                is_valid, validation_result = validate_prediction_input(item)

                if not is_valid:
                    errors.append({
                        "index": idx,
                        "error": validation_result
                    })
                    continue

                features = preprocessor.prepare_features(validation_result)
                prediction_proba = model.predict_proba(features)[0][1]

                if hasattr(model, 'estimators_'):
                    tree_predictions = np.array([
                        tree.predict_proba(features)[0][1]
                        for tree in model.estimators_
                    ])
                    confidence = 1.0 - min(np.std(tree_predictions), 0.5) * 2
                else:
                    confidence = 0.85

                results.append({
                    "index": idx,
                    "purchase_probability": round(float(prediction_proba), 4),
                    "confidence_score": round(float(confidence), 4)
                })

            except Exception as e:
                app_logger.error(f"Error processing batch item {idx}: {e}")
                errors.append({
                    "index": idx,
                    "error": str(e)
                })

        response_data = {
            "predictions": results,
            "errors": errors,
            "total_processed": len(input_data),
            "successful": len(results),
            "failed": len(errors),
            "prediction_timestamp": datetime.utcnow().isoformat() + 'Z',
            "model_version": Config.MODEL_VERSION
        }

        app_logger.info(
            f"Batch prediction completed: {len(results)} successful, {len(errors)} failed"
        )

        return create_success_response(response_data)

    except Exception as e:
        app_logger.error(f"Unexpected error in /predict/batch: {e}")
        app_logger.error(traceback.format_exc())
        return create_error_response(
            "Internal server error",
            "INTERNAL_ERROR",
            500
        )


# Error handlers
@app.errorhandler(404)
def not_found(error):
    """Handler per endpoint non trovati"""
    return create_error_response(
        "Endpoint not found",
        "NOT_FOUND",
        404
    )


@app.errorhandler(405)
def method_not_allowed(error):
    """Handler per metodi HTTP non permessi"""
    return create_error_response(
        "Method not allowed",
        "METHOD_NOT_ALLOWED",
        405
    )


@app.errorhandler(500)
def internal_error(error):
    """Handler per errori interni del server"""
    app_logger.error(f"Internal server error: {error}")
    return create_error_response(
        "Internal server error",
        "INTERNAL_ERROR",
        500
    )


if __name__ == '__main__':
    app_logger.info(f"Starting application in {os.getenv('FLASK_ENV', 'development')} mode")
    app_logger.info(f"Model version: {Config.MODEL_VERSION}")

    app.run(
        host=Config.HOST,
        port=Config.PORT,
        debug=Config.DEBUG
    )