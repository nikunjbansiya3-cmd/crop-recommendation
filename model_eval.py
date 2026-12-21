"""Shared model training, cross-validation, and sanity-check helpers."""

from typing import Any, Dict, List

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix,
    precision_recall_fscore_support,
)
from sklearn.model_selection import StratifiedKFold, cross_val_score, train_test_split
from sklearn.tree import DecisionTreeClassifier

from soil_data import SANITY_TEST_CASES

FEATURES: List[str] = ["N", "P", "K", "temperature", "humidity", "ph", "rainfall"]


def evaluate_models(df: pd.DataFrame) -> Dict[str, Any]:
    """Run holdout evaluation, 5-fold stratified CV, confusion matrix & feature importance."""
    X = df[FEATURES]
    y = df["label"]
    labels = sorted(y.unique().tolist())

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    dt_model = DecisionTreeClassifier(random_state=42)
    dt_model.fit(X_train, y_train)
    dt_pred = dt_model.predict(X_test)
    dt_acc = accuracy_score(y_test, dt_pred)

    rf_model = RandomForestClassifier(n_estimators=100, random_state=42)
    rf_model.fit(X_train, y_train)
    rf_pred = rf_model.predict(X_test)
    rf_acc = accuracy_score(y_test, rf_pred)

    precision, recall, f1, _ = precision_recall_fscore_support(
        y_test, rf_pred, average="macro", zero_division=0
    )

    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    cv_scores = cross_val_score(
        RandomForestClassifier(n_estimators=100, random_state=42),
        X,
        y,
        cv=cv,
        scoring="accuracy",
    )

    report = classification_report(
        y_test, rf_pred, labels=labels, output_dict=True, zero_division=0
    )
    per_crop: List[Dict[str, Any]] = []
    for crop in labels:
        row = report.get(crop, {})
        per_crop.append(
            {
                "crop": crop,
                "precision": round(float(row.get("precision", 0.0)) * 100, 1),
                "recall": round(float(row.get("recall", 0.0)) * 100, 1),
                "f1": round(float(row.get("f1-score", 0.0)) * 100, 1),
                "support": int(row.get("support", 0)),
            }
        )

    cm = confusion_matrix(y_test, rf_pred, labels=labels)
    misclassifications: List[Dict[str, Any]] = []
    for i, actual in enumerate(labels):
        for j, predicted in enumerate(labels):
            if i != j and cm[i, j] > 0:
                misclassifications.append(
                    {
                        "actual": actual,
                        "predicted": predicted,
                        "count": int(cm[i, j]),
                    }
                )
    misclassifications.sort(key=lambda item: item["count"], reverse=True)

    importances = {
        feat: round(float(score) * 100, 2)
        for feat, score in zip(FEATURES, rf_model.feature_importances_)
    }

    return {
        "model_name": "RandomForestClassifier",
        "n_estimators": 100,
        "rows": int(df.shape[0]),
        "num_crops": len(labels),
        "test_samples": int(len(y_test)),
        "decision_tree_accuracy": round(float(dt_acc) * 100, 2),
        "random_forest_accuracy": round(float(rf_acc) * 100, 2),
        "macro_precision": round(float(precision) * 100, 2),
        "macro_recall": round(float(recall) * 100, 2),
        "macro_f1": round(float(f1) * 100, 2),
        "cv_scores": [round(float(s) * 100, 2) for s in cv_scores],
        "cv_mean": round(float(np.mean(cv_scores)) * 100, 2),
        "cv_std": round(float(np.std(cv_scores)) * 100, 2),
        "features": FEATURES,
        "feature_importance": importances,
        "labels": labels,
        "confusion_matrix": cm.tolist(),
        "per_crop_metrics": per_crop,
        "misclassifications": misclassifications,
    }


def run_sanity_tests(model: RandomForestClassifier) -> List[Dict[str, Any]]:
    """Evaluate real-world Indian regional profiles against the trained model."""
    results: List[Dict[str, Any]] = []
    classes = list(model.classes_)

    for case in SANITY_TEST_CASES:
        inp = case["inputs"]
        row_df = pd.DataFrame(
            [[inp[f] for f in FEATURES]],
            columns=FEATURES,
        )
        probs = model.predict_proba(row_df)[0]
        top_idx = int(np.argmax(probs))
        predicted = classes[top_idx]
        confidence = round(float(probs[top_idx]) * 100, 1)
        expected = case["expected_crop"]
        results.append(
            {
                "region_key": case["region_key"],
                "expected": expected,
                "predicted": predicted,
                "confidence": confidence,
                "passed": predicted == expected,
            }
        )
    return results
