import os
import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

DATASET_PATH = "Crop_recommendation.csv"
MODEL_PATH = "crop_model.joblib"

if not os.path.exists(DATASET_PATH):
    print("Error: Crop_recommendation.csv file nahi mili!")
else:
    # 1. Dataset load karna
    df = pd.read_csv(DATASET_PATH)
    print(f"Dataset loaded: {df.shape[0]} rows, {df.shape[1]} columns")

    # 2. Features aur Target alag karna
    X = df[["N", "P", "K", "temperature", "humidity", "ph", "rainfall"]]
    y = df["label"]

    # 3. Train aur Test data split karna (80% train, 20% test)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    # 4. Decision Tree model (comparison ke liye)
    dt_model = DecisionTreeClassifier(random_state=42)
    dt_model.fit(X_train, y_train)
    dt_acc = accuracy_score(y_test, dt_model.predict(X_test))

    # 5. Random Forest model (main model)
    rf_model = RandomForestClassifier(n_estimators=100, random_state=42)
    rf_model.fit(X_train, y_train)
    rf_acc = accuracy_score(y_test, rf_model.predict(X_test))

    print(f"\nDecision Tree Accuracy : {dt_acc * 100:.2f}%")
    print(f"Random Forest Accuracy : {rf_acc * 100:.2f}%")

    # 6. Model save karna
    joblib.dump(rf_model, MODEL_PATH)
    print(f"\nModel saved successfully as '{MODEL_PATH}'!")
