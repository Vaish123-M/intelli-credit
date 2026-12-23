from __future__ import annotations

import json

from sklearn.metrics import (
    accuracy_score,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)
from sklearn.model_selection import train_test_split

from app.services.ml.recommendation_engine import MODEL, _training_samples


def evaluate_model() -> dict[str, float | int | str]:
    samples, labels = _training_samples()
    _, test_samples, _, test_labels = train_test_split(
        samples,
        labels,
        test_size=0.33,
        random_state=42,
        stratify=labels,
    )
    probabilities = MODEL.predict_proba(test_samples)[:, 1]
    predictions = (probabilities >= 0.5).astype(int)
    return {
        "accuracy": float(accuracy_score(test_labels, predictions)),
        "precision": float(precision_score(test_labels, predictions, zero_division=0)),
        "recall": float(recall_score(test_labels, predictions, zero_division=0)),
        "f1_score": float(f1_score(test_labels, predictions, zero_division=0)),
        "roc_auc": float(roc_auc_score(test_labels, probabilities)),
        "dataset_type": "synthetic_demo",
        "dataset_size": int(len(samples)),
        "test_set_size": int(len(test_labels)),
        "random_state": 42,
    }


if __name__ == "__main__":
    print(json.dumps(evaluate_model(), indent=2))
