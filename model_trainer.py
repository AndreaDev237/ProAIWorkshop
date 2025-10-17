"""
Script per creare modello e scaler mockati per il workshop.

NOTA: In produzione ricevereste il modello già trainato dal team di data science.
Questo script serve solo per generare i file .pkl necessari per la demo.
"""
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
import joblib
import os


def create_mock_model():
    """Crea modello e scaler per il workshop"""

    print("Generazione dataset sintetico e-commerce...")

    # Seed per riproducibilità
    np.random.seed(42)
    n_samples = 10000

    # Dataset realistico con distribuzioni appropriate
    data = pd.DataFrame({
        'visit_frequency': np.random.poisson(3, n_samples),
        'abandoned_carts': np.random.poisson(1, n_samples),
        'days_since_last_visit': np.random.exponential(10, n_samples),
        'total_spent': np.random.gamma(2, 50, n_samples),
        'product_views': np.random.poisson(8, n_samples),
        'is_mobile': np.random.binomial(1, 0.6, n_samples),
        'newsletter_subscriber': np.random.binomial(1, 0.3, n_samples)
    })

    # Target: logica realistica di acquisto
    purchase_score = (
            data['visit_frequency'] * 0.2 +
            data['total_spent'] / 100 +
            data['newsletter_subscriber'] * 2 +
            data['product_views'] * 0.1 -
            data['days_since_last_visit'] * 0.05 -
            data['abandoned_carts'] * 0.3
    )
    purchase_probability = 1 / (1 + np.exp(-purchase_score / 3))
    y = (purchase_probability + np.random.normal(0, 0.1, n_samples) > 0.5).astype(int)

    # Train/test split
    X = data.values
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    print("Training modello...")

    # Crea e fita lo scaler
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)

    # Crea e traina il modello
    model = RandomForestClassifier(
        n_estimators=100,
        max_depth=10,
        random_state=42
    )
    model.fit(X_train_scaled, y_train)

    # Valuta performance
    accuracy = model.score(X_test_scaled, y_test)
    print(f"Model accuracy: {accuracy:.2%}")

    # Salva modello e scaler
    model_dir = os.path.dirname(os.path.abspath(__file__))
    model_path = os.path.join(model_dir, 'model.pkl')
    scaler_path = os.path.join(model_dir, 'scaler.pkl')

    # Usa joblib (ottimizzato per sklearn)
    joblib.dump(model, model_path)
    joblib.dump(scaler, scaler_path)

    print(f"\n✓ Modello salvato: {model_path}")
    print(f"✓ Scaler salvato: {scaler_path}")
    print("\nPuoi ora avviare l'API con: python app.py")


if __name__ == "__main__":
    create_mock_model()