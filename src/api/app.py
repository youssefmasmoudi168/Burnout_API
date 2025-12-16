from flask import Flask, request, jsonify
from prometheus_client import generate_latest

from src.core.loader import setup_mlflow, load_resources
from src.core.predict import predict
from src.api.schemas import validate_payload
from src.api.monitoring import REQUESTS, LATENCY
from src.api.inference_logger import log_inference
import yaml

app = Flask(__name__)

# Startup
config = yaml.safe_load(open("config/config.yaml"))
setup_mlflow(config)
preprocessor, model = load_resources(config)
print("Loaded config:")
print(config)
@app.route("/health")
def health():
    return {"status": "ok"}

@app.route("/metrics")
def metrics():
    return generate_latest(), 200

@app.route("/predict", methods=["POST"])
def predict_route():
    with LATENCY.labels("/predict").time():
        payload = request.get_json()
        validate_payload(payload)

        results = predict(preprocessor, model, payload)
        log_inference(payload, results)

        REQUESTS.labels("/predict", "success").inc()
        return jsonify(results)
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)