import json
from datetime import datetime
from pathlib import Path

LOG_DIR = Path("data/inference")
LOG_DIR.mkdir(parents=True, exist_ok=True)

def log_inference(input_data, output_data):
    record = {
        "timestamp": datetime.utcnow().isoformat(),
        "input": input_data,
        "output": output_data
    }
    with open(LOG_DIR / "predictions.jsonl", "a") as f:
        f.write(json.dumps(record) + "\n")
