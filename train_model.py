import json
import os

import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

from model_eval import FEATURES, evaluate_models, run_sanity_tests

DATASET_PATH = "Crop_recommendation.csv"
MODEL_PATH = "crop_model.joblib"
METRICS_PATH = "model_metrics.json"


def main() -> None:
    if not os.path.exists(DATASET_PATH):
        print(f"Error: {DATASET_PATH} file nahi mili!")
        return

    df = pd.read_csv(DATASET_PATH)
    print(f"Dataset loaded: {df.shape[0]} rows, {df.shape[1]} columns")

    metrics = evaluate_models(df)
    print(f"\nDecision Tree Accuracy (Test) : {metrics['decision_tree_accuracy']:.2f}%")
    print(f"Random Forest Accuracy (Test) : {metrics['random_forest_accuracy']:.2f}%")
    print(
        f"5-Fold CV Accuracy            : {metrics['cv_mean']:.2f}% ± {metrics['cv_std']:.2f}%"
    )
    print(f"Macro Precision / Recall / F1 : "
          f"{metrics['macro_precision']:.2f}% / {metrics['macro_recall']:.2f}% / {metrics['macro_f1']:.2f}%")
    print(f"Misclassifications (Test)     : {len(metrics['misclassifications'])} pairs")

    # Refit final production model on full dataset
    final_model = RandomForestClassifier(n_estimators=100, random_state=42)
    final_model.fit(df[FEATURES], df["label"])
    joblib.dump(final_model, MODEL_PATH)

    sanity = run_sanity_tests(final_model)
    passed = sum(1 for item in sanity if item["passed"])
    print(f"\nReal-World Indian Sanity Tests: {passed}/{len(sanity)} passed")
    for item in sanity:
        status = "PASS" if item["passed"] else "REVIEW"
        print(
            f"  [{status}] {item['region_key']}: expected={item['expected']}, "
            f"predicted={item['predicted']} ({item['confidence']:.1f}%)"
        )

    metrics["sanity_tests"] = sanity
    with open(METRICS_PATH, "w", encoding="utf-8") as f:
        json.dump(metrics, f, indent=2)

    print(f"\nModel saved successfully as '{MODEL_PATH}'!")
    print(f"Metrics saved successfully as '{METRICS_PATH}'!")


if __name__ == "__main__":
    main()
