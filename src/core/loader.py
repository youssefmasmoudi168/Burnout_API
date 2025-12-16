import os
import mlflow
import joblib
from pathlib import Path

def setup_mlflow(config):
    os.environ.setdefault(
        "MLFLOW_TRACKING_USERNAME",
        config["mlflow"]["dagshub_user"]
    )
    os.environ.setdefault(
        "MLFLOW_TRACKING_PASSWORD",
        os.getenv("DAGSHUB_TOKEN", "")
    )

    uri = f"https://dagshub.com/{config['mlflow']['dagshub_user']}/{config['mlflow']['dagshub_repo']}.mlflow"
    mlflow.set_tracking_uri(uri)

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
