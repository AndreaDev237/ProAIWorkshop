"""
Script di test per l'API usando requests.
Esegui l'app con 'python app.py' poi lancia questo script.
"""
import requests
import json
from datetime import datetime

BASE_URL = "http://localhost:5000"


def print_response(response, test_name):
    """Helper per stampare le risposte"""
    print(f"\n{'=' * 60}")
    print(f"TEST: {test_name}")
    print(f"{'=' * 60}")
    print(f"Status Code: {response.status_code}")
    print(f"Response:")
    print(json.dumps(response.json(), indent=2))
    print()


def test_home():
    """Test endpoint home"""
    response = requests.get(f"{BASE_URL}/")
    print_response(response, "GET / - Home Endpoint")


def test_health():
    """Test health check"""
    response = requests.get(f"{BASE_URL}/health")
    print_response(response, "GET /health - Health Check")


def test_model_info():
    """Test info modello"""
    response = requests.get(f"{BASE_URL}/model/info")
    print_response(response, "GET /model/info - Model Information")


def test_valid_prediction_1():
    """Test predizione valida - Cliente alto valore"""
    data = {
        "visit_frequency": 15,
        "abandoned_carts": 1,
        "days_since_last_visit": 2,
        "total_spent": 350.75,
        "product_views": 25,
        "is_mobile": 0,
        "newsletter_subscriber": 1
    }
    response = requests.post(f"{BASE_URL}/predict", json=data)
    print_response(response, "POST /predict - High Value Customer")


def test_valid_prediction_2():
    """Test predizione valida - Cliente basso coinvolgimento"""
    data = {
        "visit_frequency": 2,
        "abandoned_carts": 5,
        "days_since_last_visit": 45,
        "total_spent": 25.00,
        "product_views": 3,
        "is_mobile": 1,
        "newsletter_subscriber": 0
    }
    response = requests.post(f"{BASE_URL}/predict", json=data)
    print_response(response, "POST /predict - Low Engagement Customer")


def test_missing_field():
    """Test con campo mancante"""
    data = {
        "visit_frequency": 5,
        "abandoned_carts": 2,
        "total_spent": 150.50,
        "product_views": 15,
        "is_mobile": 1,
        "newsletter_subscriber": 1
    }
    response = requests.post(f"{BASE_URL}/predict", json=data)
    print_response(response, "POST /predict - Missing Field")


def test_wrong_type():
    """Test con tipo sbagliato"""
    data = {
        "visit_frequency": "cinque",
        "abandoned_carts": 2,
        "days_since_last_visit": 3,
        "total_spent": 150.50,
        "product_views": 15,
        "is_mobile": 1,
        "newsletter_subscriber": 1
    }
    response = requests.post(f"{BASE_URL}/predict", json=data)
    print_response(response, "POST /predict - Wrong Data Type")


def test_negative_value():
    """Test con valore negativo"""
    data = {
        "visit_frequency": -5,
        "abandoned_carts": 2,
        "days_since_last_visit": 3,
        "total_spent": 150.50,
        "product_views": 15,
        "is_mobile": 1,
        "newsletter_subscriber": 1
    }
    response = requests.post(f"{BASE_URL}/predict", json=data)
    print_response(response, "POST /predict - Negative Value")


def test_logical_inconsistency():
    """Test con inconsistenza logica"""
    data = {
        "visit_frequency": 0,
        "abandoned_carts": 5,
        "days_since_last_visit": 10,
        "total_spent": 0.0,
        "product_views": 0,
        "is_mobile": 1,
        "newsletter_subscriber": 0
    }
    response = requests.post(f"{BASE_URL}/predict", json=data)
    print_response(response, "POST /predict - Logical Inconsistency")


def test_batch_prediction():
    """Test batch prediction"""
    data = [
        {
            "visit_frequency": 15,
            "abandoned_carts": 1,
            "days_since_last_visit": 2,
            "total_spent": 350.75,
            "product_views": 25,
            "is_mobile": 0,
            "newsletter_subscriber": 1
        },
        {
            "visit_frequency": 2,
            "abandoned_carts": 5,
            "days_since_last_visit": 45,
            "total_spent": 25.00,
            "product_views": 3,
            "is_mobile": 1,
            "newsletter_subscriber": 0
        }
    ]
    response = requests.post(f"{BASE_URL}/predict/batch", json=data)
    print_response(response, "POST /predict/batch - Batch Prediction")


def run_all_tests():
    """Esegui tutti i test"""
    print("\n" + "=" * 60)
    print("INIZIANDO TEST SUITE")
    print("=" * 60)
    print(f"Timestamp: {datetime.now().isoformat()}")
    print(f"Target URL: {BASE_URL}")

    try:
        test_home()
        test_health()
        test_model_info()
        test_valid_prediction_1()
        test_valid_prediction_2()
        test_missing_field()
        test_wrong_type()
        test_negative_value()
        test_logical_inconsistency()
        test_batch_prediction()

        print("\n" + "=" * 60)
        print("TEST SUITE COMPLETATA")
        print("=" * 60)

    except requests.exceptions.ConnectionError:
        print("\n❌ ERRORE: Non riesco a connettermi all'API")
        print("Assicurati che l'app sia in esecuzione su http://localhost:5000")
        print("Esegui: python app.py")


if __name__ == "__main__":
    run_all_tests()