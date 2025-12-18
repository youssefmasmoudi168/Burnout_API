import json
import pandas as pd
from pathlib import Path

from evidently.report import Report
from evidently.metric_preset import DataDriftPreset, DataQualityPreset


REFERENCE_PATH = Path("/data/reference/reference.csv")
INFERENCE_PATH = Path("/data/inference/predictions.jsonl")
REPORT_PATH = Path("/data/report/evidently_report.html")
METRICS_PATH = Path("/data/report/drift_metrics.prom")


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


def extract_dataset_drift(report_dict: dict) -> float:
    """
    Extract share_of_drifted_columns from Evidently report dict.
    This is stable for Evidently 0.4.x.
    """
    for metric in report_dict["metrics"]:
        if metric["metric"] == "DataDriftTable":
            return metric["result"]["share_of_drifted_columns"]

    raise RuntimeError("DataDriftTable metric not found in Evidently report")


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

    # 1️⃣ Save HTML report
    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    report.save_html(str(REPORT_PATH))

    # 2️⃣ Extract drift value
    report_dict = report.as_dict()
    dataset_drift = extract_dataset_drift(report_dict)

    # 3️⃣ Write Prometheus metric
    with open(METRICS_PATH, "w") as f:
        f.write("# HELP evidently_dataset_drift_share Share of drifting features\n")
        f.write("# TYPE evidently_dataset_drift_share gauge\n")
        f.write(f"evidently_dataset_drift_share {dataset_drift}\n")

    print(f"Evidently report saved to {REPORT_PATH}")
    print(f"Dataset drift share: {dataset_drift}")


if __name__ == "__main__":
    main()
