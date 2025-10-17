# request.py - Script avanzato per testare l'API

import requests
import json
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

URL_BASE = 'http://127.0.0.1:5000'
URL_PREDICT = f'{URL_BASE}/predict'
URL_HEALTH = f'{URL_BASE}/health'
HEADERS = {'Content-Type': 'application/json'}

# Dati di esempio per i test
DATI_VALIDI = {'eta': 45, 'sessioni_mensili': 30, 'spesa_totale': 850.75}
DATI_MANCANTI = {'sessioni_mensili': 10, 'spesa_totale': 120.0}
DATI_TIPO_ERRATO = {'eta': 'cinquanta', 'sessioni_mensili': 5, 'spesa_totale': 50.0}


def test_health_check():
    """Testa l'endpoint di health check."""
    print("--- 1. Test dell'endpoint /health ---")
    try:
        response = requests.get(URL_HEALTH)
        response.raise_for_status()
        print(f"Status Code: {response.status_code}")
        print(f"Risposta: {response.json()}")
        print("=> Health check superato: il servizio è online.\n")
    except requests.exceptions.RequestException as e:
        print(f"ERRORE: Impossibile connettersi al servizio. È in esecuzione? Dettagli: {e}\n")
        return False
    return True


def run_validation_tests():
    """Esegue i test sequenziali di validazione."""
    print("--- 2. Test di validazione dell'input ---")

    # Test 2.1: Dati validi
    print("Test 2.1: Richiesta valida...")
    resp_valid = requests.post(URL_PREDICT, data=json.dumps(DATI_VALIDI), headers=HEADERS)
    print(f"Risposta (valida): {resp_valid.status_code}, {resp_valid.json()}\n")

    # Test 2.2: Dati con campo mancante
    print("Test 2.2: Richiesta con campo mancante...")
    resp_mancante = requests.post(URL_PREDICT, data=json.dumps(DATI_MANCANTI), headers=HEADERS)
    print(f"Risposta (campo mancante): {resp_mancante.status_code}, {resp_mancante.json()}\n")

    # Test 2.3: Dati con tipo errato
    print("Test 2.3: Richiesta con tipo di dato errato...")
    resp_errato = requests.post(URL_PREDICT, data=json.dumps(DATI_TIPO_ERRATO), headers=HEADERS)
    print(f"Risposta (tipo errato): {resp_errato.status_code}, {resp_errato.json()}\n")

    print("=> Test di validazione completati.\n")


def send_single_request(req_id):
    """Funzione che invia una singola richiesta, per il test di concorrenza."""
    try:
        response = requests.post(URL_PREDICT, data=json.dumps(DATI_VALIDI), headers=HEADERS)
        return req_id, response.status_code
    except requests.exceptions.RequestException:
        return req_id, "Errore di connessione"


def test_concurrency(num_requests=500):
    """
    Invia `num_requests` richieste in parallelo per simulare un carico e misurare le performance.
    Questa è la dimostrazione "wow" del perché si usa un server di produzione.
    """
    print(f"--- 3. Test di carico: invio di {num_requests} richieste concorrenti ---")
    start_time = time.time()

    # Usiamo un ThreadPoolExecutor per inviare le richieste in parallelo
    with ThreadPoolExecutor(max_workers=num_requests) as executor:
        # Creiamo un iteratore di "future" (task in esecuzione)
        futures = [executor.submit(send_single_request, i) for i in range(num_requests)]

        success_count = 0
        fail_count = 0

        # Man mano che i task finiscono, processiamo i risultati
        for future in as_completed(futures):
            req_id, status_code = future.result()
            if status_code == 200:
                success_count += 1
            else:
                fail_count += 1

    end_time = time.time()
    total_time = end_time - start_time

    print(f"\nRisultati del test di carico:")
    print(f"Richieste completate: {success_count} successo, {fail_count} fallimenti.")
    print(f"Tempo totale per {num_requests} richieste: {total_time:.4f} secondi.")
    if success_count > 0:
        print(f"Tempo medio per richiesta: {(total_time / success_count):.4f} secondi.")
    print("=> Test di carico completato.\n")


if __name__ == '__main__':
    print("TEST CON SERVER FLASK DEBUG")
    # Eseguiamo tutti i test in sequenza
    if test_health_check():
        run_validation_tests()
        test_concurrency()
    print("Cambio url di test con server waitress")
    print("TEST CON SERVER DEDICATO")
    URL_BASE = 'http://127.0.0.1:6000'
    URL_PREDICT = f'{URL_BASE}/predict'
    URL_HEALTH = f'{URL_BASE}/health'
    if test_health_check():
        run_validation_tests()
        test_concurrency()
    print("Cambio url di test con server Docker Gunicorn (multiworker)")
    print("TEST CON SERVER DOCKER")
    URL_BASE = 'http://127.0.0.1:7000'
    URL_PREDICT = f'{URL_BASE}/predict'
    URL_HEALTH = f'{URL_BASE}/health'
    if test_health_check():
        run_validation_tests()
        test_concurrency()