import os
import mlflow
import joblib
from pathlib import Path

def setup_mlflow(config):
    # Tracking URI from config
    mlflow.set_tracking_uri(config["mlflow"]["tracking_uri"])

    # Credentials ONLY from environment
    if "MLFLOW_TRACKING_USERNAME" not in os.environ:
        os.environ["MLFLOW_TRACKING_USERNAME"] = os.getenv("DAGSHUB_USER", "")

    if "MLFLOW_TRACKING_PASSWORD" not in os.environ:
        os.environ["MLFLOW_TRACKING_PASSWORD"] = os.getenv("DAGSHUB_TOKEN", "")

def load_resources(config):
    preprocessor = joblib.load(Path("models/preprocessor.pkl"))

    model_uri = f"models:/{config['mlflow']['registry_name']}/Production"
    try:
        model = mlflow.sklearn.load_model(model_uri)
    except Exception:
        model = mlflow.sklearn.load_model(
            f"models:/{config['mlflow']['registry_name']}/None"
        )

    return preprocessor, model
