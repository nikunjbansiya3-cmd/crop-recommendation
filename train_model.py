import json
import os

import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

DATASET_PATH = "Crop_recommendation.csv"
MODEL_PATH = "crop_model.joblib"
METRICS_PATH = "model_metrics.json"
FEATURES = ["N", "P", "K", "temperature", "humidity", "ph", "rainfall"]


def main() -> None:
    if not os.path.exists(DATASET_PATH):
        print(f"Error: {DATASET_PATH} file nahi mili!")
        return

    # 1. Load dataset
    df = pd.read_csv(DATASET_PATH)
    print(f"Dataset loaded: {df.shape[0]} rows, {df.shape[1]} columns")

    # 2. Split features and target
    X = df[FEATURES]
    y = df["label"]

    # 3. Train/test split (80% train, 20% test, stratified)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    # 4. Decision Tree baseline (for comparison)
    dt_model = DecisionTreeClassifier(random_state=42)
    dt_model.fit(X_train, y_train)
    dt_acc = accuracy_score(y_test, dt_model.predict(X_test))

    # 5. Random Forest main model
    rf_model = RandomForestClassifier(n_estimators=100, random_state=42)
    rf_model.fit(X_train, y_train)
    rf_acc = accuracy_score(y_test, rf_model.predict(X_test))

    print(f"\nDecision Tree Accuracy : {dt_acc * 100:.2f}%")
    print(f"Random Forest Accuracy : {rf_acc * 100:.2f}%")

    # 6. Refit final production model on full dataset for deployment
    final_model = RandomForestClassifier(n_estimators=100, random_state=42)
    final_model.fit(X, y)
    joblib.dump(final_model, MODEL_PATH)

    metrics = {
        "model_name": "RandomForestClassifier",
        "n_estimators": 100,
        "rows": int(df.shape[0]),
        "num_crops": int(y.nunique()),
        "decision_tree_accuracy": round(float(dt_acc) * 100, 2),
        "random_forest_accuracy": round(float(rf_acc) * 100, 2),
        "features": FEATURES,
    }
    with open(METRICS_PATH, "w", encoding="utf-8") as f:
        json.dump(metrics, f, indent=2)

    print(f"\nModel saved successfully as '{MODEL_PATH}'!")
    print(f"Metrics saved successfully as '{METRICS_PATH}'!")


if __name__ == "__main__":
    main()
