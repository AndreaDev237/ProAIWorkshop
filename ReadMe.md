# E-commerce Purchase Prediction API

API REST per predire la propensione all'acquisto di clienti e-commerce.

## 🚀 Quick Start

### 1. Setup

```bash
# Crea virtual environment
python -m venv venv

# Attiva (Linux/Mac)
source venv/bin/activate
# Attiva (Windows)
venv\Scripts\activate

# Installa dipendenze
pip install -r requirements.txt
```

### 2. Crea Modello

```bash
python model/model_trainer.py
```

Output atteso:
```
Generazione dataset sintetico e-commerce...
Training modello...
Model accuracy: XX.XX%
✓ Modello salvato: .../model/model.pkl
✓ Scaler salvato: .../model/scaler.pkl
```

### 3. Avvia API

```bash
# Development
python app.py

# Production
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

API disponibile su: `http://localhost:5000`

### 4. Test

```bash
# Health check
curl http://localhost:5000/health

# Predizione
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d '{
    "visit_frequency": 15,
    "abandoned_carts": 1,
    "days_since_last_visit": 2,
    "total_spent": 350.75,
    "product_views": 25,
    "is_mobile": 0,
    "newsletter_subscriber": 1
  }'

# Test suite completa
python tests/test_requests.py
```

## 📋 Struttura Progetto

```
ecommerce-prediction-api/
├── app.py                      # API Flask principale
├── config.py                   # Configurazione
├── requirements.txt            # Dipendenze
├── model/
│   ├── model_trainer.py       # Genera modello
│   ├── model.pkl              # Modello (generato)
│   └── scaler.pkl             # Scaler (generato)
├── utils/
│   ├── validators.py          # Validazione input
│   ├── preprocessor.py        # Preprocessing
│   └── logger.py              # Logging
├── tests/
│   └── test_requests.py       # Test
└── postman/
    └── API_Collection.json    # Postman collection
```

## 🔌 Endpoints

### `GET /`
Welcome message e lista endpoints

### `GET /health`
Health check - verifica che API e modello siano funzionanti

### `GET /model/info`
Informazioni sul modello (features, versione, ecc.)

### `POST /predict`
Predizione singola

**Request:**
```json
{
  "visit_frequency": 15,
  "abandoned_carts": 1,
  "days_since_last_visit": 2,
  "total_spent": 350.75,
  "product_views": 25,
  "is_mobile": 0,
  "newsletter_subscriber": 1
}
```

**Response:**
```json
{
  "status": "success",
  "data": {
    "purchase_probability": 0.7345,
    "confidence_score": 0.8521,
    "prediction_timestamp": "2024-10-23T14:30:00Z",
    "model_version": "1.0.0"
  }
}
```

### `POST /predict/batch`
Predizioni multiple (max 100 per batch)

**Request:** Array di oggetti predizione

## 🎯 Features Input

| Feature | Type | Range | Descrizione |
|---------|------|-------|-------------|
| visit_frequency | int | 0-1000 | Visite ultimi 30 giorni |
| abandoned_carts | int | 0-100 | Carrelli abbandonati |
| days_since_last_visit | int | 0-365 | Giorni dall'ultima visita |
| total_spent | float | 0-1000000 | Totale speso (€) |
| product_views | int | 0-10000 | Prodotti visti |
| is_mobile | int | 0/1 | Device mobile |
| newsletter_subscriber | int | 0/1 | Iscritto newsletter |

## ⚙️ Configurazione

Via environment variables:

```bash
export FLASK_ENV=production
export DEBUG=false
export PORT=5000
export LOG_LEVEL=INFO
```

## 🐳 Docker

```bash
# Build
docker build -t ecommerce-api .

# Run
docker run -p 5000:5000 ecommerce-api
```

## 🧪 Testing

### Con Python
```bash
python tests/test_requests.py
```

### Con Postman
Importa `postman/API_Collection.json`

### Con curl
Vedi sezione Quick Start sopra

## 🔧 Troubleshooting

### "Model files not found"
Esegui: `python model/model_trainer.py`

### "Port 5000 already in use"
```bash
# Trova processo
lsof -i :5000
# Oppure cambia porta
export PORT=8000
python app.py
```

### Import errors
```bash
# Verifica venv attivo
which python

# Reinstalla dipendenze
pip install -r requirements.txt
```

## 📝 Note

- Il modello è mockato per scopi didattici
- In produzione: usa modello già trainato dal team data science
- Sempre UTC per timestamp
- Validazione a 3 livelli: tipo, range, logica business

---

## 📋 Indice

- [Descrizione](#descrizione)
- [Prerequisiti](#prerequisiti)
- [Installazione](#installazione)
- [Uso](#uso)
- [API Documentation](#api-documentation)
- [Testing](#testing)
- [Deployment](#deployment)
- [Troubleshooting](#troubleshooting)

---

## 🎯 Descrizione

Questa API utilizza un modello Random Forest per predire la probabilità che un cliente effettui un acquisto nei prossimi 7 giorni, basandosi su 7 feature comportamentali:

- **visit_frequency**: Numero di visite negli ultimi 30 giorni
- **abandoned_carts**: Carrelli abbandonati negli ultimi 30 giorni
- **days_since_last_visit**: Giorni dall'ultima visita
- **total_spent**: Totale speso in euro
- **product_views**: Prodotti visti nell'ultima sessione
- **is_mobile**: Device utilizzato (0=desktop, 1=mobile)
- **newsletter_subscriber**: Iscrizione newsletter (0=no, 1=sì)

### Caratteristiche principali

✅ Validazione robusta dell'input (tipo, range, logica di business)  
✅ Error handling completo con messaggi chiari  
✅ Logging strutturato per debugging  
✅ Health checks per monitoring  
✅ Confidence score insieme alle predizioni  
✅ Support per batch predictions  
✅ Production-ready code

---

## 📦 Prerequisiti

- Python 3.9 o superiore
- pip (package manager Python)
- (Opzionale) Docker per containerizzazione
- (Opzionale) Postman per testing

---

## 🚀 Installazione

### 1. Clone del repository

```bash
git clone <repository-url>
cd ecommerce-prediction-api
```

### 2. Creazione ambiente virtuale

```bash
# Crea ambiente virtuale
python -m venv venv

# Attiva ambiente virtuale
# Su Linux/Mac:
source venv/bin/activate
# Su Windows:
venv\Scripts\activate
```

### 3. Installazione dipendenze

```bash
pip install -r requirements.txt
```

### 4. Creazione file modello

Prima di avviare l'API, devi creare i file del modello mockato:

```bash
python model/model_trainer.py
```

Questo creerà:
- `model/model.pkl` - Il modello Random Forest
- `model/scaler.pkl` - Lo scaler per preprocessing

**Output atteso**:
```
Creating mock model and scaler...
Model saved to: /path/to/model/model.pkl
Scaler saved to: /path/to/model/scaler.pkl
Model accuracy on training set: 0.XX
Mock model and scaler created successfully!
```

---

## 💻 Uso

### Avvio in modalità Development

```bash
python app.py
```

L'API sarà disponibile su: `http://localhost:5000`

### Avvio in modalità Production

```bash
# Con gunicorn (consigliato per produzione)
gunicorn -w 4 -b 0.0.0.0:5000 app:app

# Con più opzioni
gunicorn -w 4 \
         -b 0.0.0.0:5000 \
         --timeout 30 \
         --access-logfile - \
         --error-logfile - \
         app:app
```

**Spiegazione parametri**:
- `-w 4`: 4 worker processes
- `-b 0.0.0.0:5000`: Bind su tutte le interfacce, porta 5000
- `--timeout 30`: Timeout request di 30 secondi
- `--access-logfile -`: Log access su stdout
- `--error-logfile -`: Log errori su stdout

### Configurazione tramite Environment Variables

```bash
# Imposta modalità produzione
export FLASK_ENV=production
export DEBUG=false

# Cambia porta
export PORT=8000

# Cambia livello di logging
export LOG_LEVEL=INFO

# Avvia applicazione
python app.py
```

---

## 📚 API Documentation

### Base URL

```
http://localhost:5000
```

### Endpoints

#### 1. GET `/` - Home

Informazioni base sull'API.

**Response**:
```json
{
  "message": "E-commerce Purchase Prediction API",
  "version": "1.0.0",
  "endpoints": {
    "health": "/health",
    "model_info": "/model/info",
    "predict": "/predict (POST)",
    "predict_batch": "/predict/batch (POST)"
  }
}
```

---

#### 2. GET `/health` - Health Check

Verifica che l'API e il modello siano funzionanti.

**Response Success (200)**:
```json
{
  "status": "healthy",
  "model_loaded": true,
  "model_version": "1.0.0",
  "timestamp": "2024-10-23T14:30:00Z"
}
```

**Response Error (503)**:
```json
{
  "status": "error",
  "message": "Health check failed",
  "error_code": "HEALTH_CHECK_FAILED"
}
```

**Uso**: Chiamato da load balancer e monitoring systems.

---

#### 3. GET `/model/info` - Model Information

Informazioni sul modello e features richieste.

**Response**:
```json
{
  "status": "success",
  "data": {
    "model_type": "RandomForestClassifier",
    "model_version": "1.0.0",
    "trained_date": "2024-10-01",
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
    },
    "n_estimators": 100
  }
}
```

---

#### 4. POST `/predict` - Predizione Singola

Effettua una predizione per un singolo cliente.

**Headers**:
```
Content-Type: application/json
```

**Request Body**:
```json
{
  "visit_frequency": 15,
  "abandoned_carts": 1,
  "days_since_last_visit": 2,
  "total_spent": 350.75,
  "product_views": 25,
  "is_mobile": 0,
  "newsletter_subscriber": 1
}
```

**Response Success (200)**:
```json
{
  "status": "success",
  "data": {
    "purchase_probability": 0.7345,
    "confidence_score": 0.8521,
    "prediction_timestamp": "2024-10-23T14:30:00Z",
    "model_version": "1.0.0"
  }
}
```

**Response Error (400 - Validation Error)**:
```json
{
  "status": "error",
  "message": "Validation error: visit_frequency must be non-negative",
  "error_code": "VALIDATION_ERROR"
}
```

**Validazioni**:
- Tutti i campi sono obbligatori
- `visit_frequency`: int, >= 0, <= 1000
- `abandoned_carts`: int, >= 0, <= 100
- `days_since_last_visit`: int, >= 0, <= 365
- `total_spent`: float, >= 0, <= 1000000
- `product_views`: int, >= 0, <= 10000
- `is_mobile`: int, 0 o 1
- `newsletter_subscriber`: int, 0 o 1
- Consistenza logica: es. non possono esserci carrelli abbandonati senza visite

---

#### 5. POST `/predict/batch` - Predizioni Multiple

Effettua predizioni per multipli clienti in una singola chiamata.

**Headers**:
```
Content-Type: application/json
```

**Request Body** (array di oggetti):
```json
[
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
```

**Response (200)**:
```json
{
  "status": "success",
  "data": {
    "predictions": [
      {
        "index": 0,
        "purchase_probability": 0.7345,
        "confidence_score": 0.8521
      },
      {
        "index": 1,
        "purchase_probability": 0.2134,
        "confidence_score": 0.7823
      }
    ],
    "errors": [],
    "total_processed": 2,
    "successful": 2,
    "failed": 0,
    "prediction_timestamp": "2024-10-23T14:30:00Z",
    "model_version": "1.0.0"
  }
}
```

**Limiti**:
- Massimo 100 elementi per batch
- Ogni elemento validato indipendentemente
- Elementi validi processati, invalidi in array `errors`

---

## 🧪 Testing

### Testing con Python Script

```bash
# Assicurati che l'API sia in esecuzione
python app.py

# In un altro terminale, esegui i test
python tests/test_requests.py
```

Lo script eseguirà automaticamente:
- 3 test con dati validi
- 7 test con vari tipi di errore
- 2 test batch
- 1 test con payload troppo grande

### Testing con Postman

1. Importa la collection: `postman/API_Collection.json`
2. La variabile `{{base_url}}` è già configurata su `http://localhost:5000`
3. Esegui le richieste nell'ordine delle cartelle

**Cartelle nella collection**:
- **1. Health & Info**: Test degli endpoint base
- **2. Predizioni Valide**: Test con dati corretti
- **3. Test Errori**: Test di validazione e edge cases
- **4. Batch Predictions**: Test endpoint batch

### Testing con cURL

```bash
# Health check
curl http://localhost:5000/health

# Model info
curl http://localhost:5000/model/info

# Predizione
curl -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d '{
    "visit_frequency": 15,
    "abandoned_carts": 1,
    "days_since_last_visit": 2,
    "total_spent": 350.75,
    "product_views": 25,
    "is_mobile": 0,
    "newsletter_subscriber": 1
  }'
```

---

## 🐳 Deployment

### Con Docker

#### Build dell'immagine

```bash
docker build -t ecommerce-prediction-api:1.0.0 .
```

#### Run del container

```bash
docker run -d \
  --name ecommerce-api \
  -p 5000:5000 \
  -e FLASK_ENV=production \
  -e LOG_LEVEL=INFO \
  ecommerce-prediction-api:1.0.0
```

#### Verifica che sia running

```bash
# Check logs
docker logs ecommerce-api

# Health check
curl http://localhost:5000/health
```

#### Stop del container

```bash
docker stop ecommerce-api
docker rm ecommerce-api
```

### Con Docker Compose

Crea `docker-compose.yml`:

```yaml
version: '3.8'

services:
  api:
    build: .
    container_name: ecommerce-api
    ports:
      - "5000:5000"
    environment:
      - FLASK_ENV=production
      - LOG_LEVEL=INFO
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:5000/health"]
      interval: 30s
      timeout: 3s
      retries: 3
```

```bash
# Avvia
docker-compose up -d

# Stop
docker-compose down
```

### Deployment su Cloud

#### Heroku

```bash
# Login
heroku login

# Crea app
heroku create your-app-name

# Deploy
git push heroku main

# Scale
heroku ps:scale web=2
```

#### AWS (EC2)

1. Lancia EC2 instance con Python 3.10
2. Clone repository
3. Setup come sopra
4. Usa systemd per auto-restart:

```bash
# /etc/systemd/system/ecommerce-api.service
[Unit]
Description=E-commerce Prediction API
After=network.target

[Service]
User=ubuntu
WorkingDirectory=/home/ubuntu/ecommerce-prediction-api
ExecStart=/home/ubuntu/ecommerce-prediction-api/venv/bin/gunicorn -w 4 -b 0.0.0.0:5000 app:app
Restart=always

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl enable ecommerce-api
sudo systemctl start ecommerce-api
```

---

## 🔧 Troubleshooting

### Problema: "Model files not found"

**Causa**: File model.pkl e scaler.pkl non esistono.

**Soluzione**:
```bash
python model/model_trainer.py
```

---

### Problema: API non risponde / timeout

**Possibili cause**:
1. Modello non caricato correttamente
2. Worker gunicorn insufficienti
3. Request troppo complesse

**Debug**:
```bash
# Check logs
tail -f logs/app.log  # Se hai configurato file logging

# Test health
curl http://localhost:5000/health

# Aumenta worker
gunicorn -w 8 -b 0.0.0.0:5000 app:app
```

---

### Problema: Predizioni sembrano sbagliate

**Possibili cause**:
1. Versioni librerie diverse tra training e produzione
2. Ordine features sbagliato
3. Preprocessing diverso

**Debug**:
```bash
# Verifica versioni
pip list | grep scikit-learn
pip list | grep numpy

# Verifica info modello
curl http://localhost:5000/model/info

# Abilita debug logging
export LOG_LEVEL=DEBUG
python app.py
```

---

### Problema: Import errors

**Causa**: Dipendenze non installate o ambiente virtuale non attivato.

**Soluzione**:
```bash
# Assicurati che venv sia attivo
which python  # Dovrebbe puntare a venv/bin/python

# Reinstalla dipendenze
pip install -r requirements.txt --force-reinstall
```

---

### Problema: Errori di validazione strani

**Debug**:
Usa Postman o curl con `-v` per vedere request/response completi:

```bash
curl -v -X POST http://localhost:5000/predict \
  -H "Content-Type: application/json" \
  -d @test_data.json
```

Controlla:
- Content-Type header
- JSON valido
- Tipi di dato corretti (int vs string)
- Tutti i campi presenti

---

## 📊 Performance Tips

### Ottimizzazione Worker

```bash
# Calcola worker ottimali
# Formula: (2 × CPU_CORES) + 1

# Per CPU 4 core:
gunicorn -w 9 -b 0.0.0.0:5000 app:app
```

### Timeout Configuration

```bash
# Per modelli lenti
gunicorn -w 4 --timeout 60 -b 0.0.0.0:5000 app:app
```

### Memory Optimization

Se il modello è molto grande:

```bash
# Usa --max-requests per riciclare worker
gunicorn -w 4 --max-requests 1000 --max-requests-jitter 100 -b 0.0.0.0:5000 app:app
```

---

## 📝 Note Aggiuntive

### Struttura File

```
ecommerce-prediction-api/
├── app.py                  # Main Flask application
├── config.py               # Configuration
├── requirements.txt        # Python dependencies
├── Dockerfile             # Docker configuration
├── README.md              # This file
├── model/
│   ├── model.pkl          # Trained model
│   ├── scaler.pkl         # Feature scaler
│   └── model_trainer.py   # Script to create model files
├── utils/
│   ├── validators.py      # Input validation
│   ├── preprocessor.py    # Data preprocessing
│   └── logger.py          # Logging configuration
├── tests/
│   └── test_requests.py   # Test script
└── postman/
    └── API_Collection.json # Postman collection
```

### Best Practices Implementate

✅ **Separation of Concerns**: Config, validation, preprocessing separati  
✅ **Error Handling**: Try-except con logging e response chiare  
✅ **Validation**: A tre livelli (tipo, range, logica)  
✅ **Logging**: Strutturato e consistente  
✅ **Documentation**: Docstring e commenti abbondanti  
✅ **Production-Ready**: Health checks, error handlers, stateless  
✅ **Security**: Input validation protegge da injection  
✅ **Scalability**: Stateless design permette horizontal scaling

### Cosa NON è incluso (ma dovresti aggiungere in produzione reale)

❌ **Authentication/Authorization**: Nessun API key o OAuth  
❌ **Rate Limiting**: Nessun limite di request per IP  
❌ **CORS**: Non configurato  
❌ **Database**: Nessuna persistenza  
❌ **Caching**: Nessun layer di cache  
❌ **Monitoring**: No Prometheus/Grafana metrics  
❌ **A/B Testing**: No support per multiple model versions  
❌ **Model Versioning**: No automatic versioning system  

---

## 🤝 Contributi

Questo è materiale didattico per workshop. Per suggerimenti o miglioramenti, contatta gli organizzatori.

---

## 📄 Licenza

Materiale didattico © 2024 ProfessionAI - Uso educativo

---

## 📧 Supporto

Per domande sul workshop: workshop@professionai.it

---

**Ultima modifica**: Ottobre 2024  
**Versione API**: 1.0.0  
**Python**: 3.9+  
**Flask**: 2.3.0