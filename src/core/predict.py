import pandas as pd

def predict(preprocessor, model, records):
    if isinstance(records, dict):
        records = [records]

    df = pd.DataFrame(records)
    X = preprocessor.transform(df)

    preds = model.predict(X)
    probs = (
        model.predict_proba(X)[:, 1]
        if hasattr(model, "predict_proba")
        else None
    )

    results = []
    for i, p in enumerate(preds):
        results.append({
            "turnover_prediction": "Yes" if p == 1 else "No",
            "probability": round(float(probs[i]), 4) if probs is not None else None
        })

    return results
