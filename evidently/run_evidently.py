import json
import pandas as pd
from pathlib import Path

from evidently.report import Report
from evidently.metric_preset import DataDriftPreset, DataQualityPreset


REFERENCE_PATH = Path("/data/reference/reference.csv")
INFERENCE_PATH = Path("/data/inference/predictions.jsonl")
REPORT_PATH = Path("/data/report/evidently_report.html")


def load_reference():
    if not REFERENCE_PATH.exists():
        raise FileNotFoundError(f"Reference data not found at {REFERENCE_PATH}")
    return pd.read_csv(REFERENCE_PATH)


def load_current():
    if not INFERENCE_PATH.exists():
        raise FileNotFoundError(f"Inference logs not found at {INFERENCE_PATH}")

    records = []
    with open(INFERENCE_PATH) as f:
        for line in f:
            obj = json.loads(line)
            records.append(obj["input"])

    if not records:
        raise ValueError("No inference records found")

    return pd.DataFrame(records)


def main():
    reference = load_reference()
    current = load_current()

    report = Report(
        metrics=[
            DataDriftPreset(),
            DataQualityPreset()
        ]
    )

    report.run(
        reference_data=reference,
        current_data=current
    )

    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    report.save_html(REPORT_PATH)

    print(f"Evidently report saved to {REPORT_PATH}")


if __name__ == "__main__":
    main()
