import numpy as np
import pandas as pd
import streamlit as st
from sklearn.ensemble import RandomForestClassifier

DATASET_PATH = "Crop_recommendation.csv"

st.set_page_config(
    page_title="Crop Recommendation System",
    page_icon="🌱",
    layout="centered",
)

@st.cache_resource
def load_model():
    df = pd.read_csv(DATASET_PATH)
    X = df[["N", "P", "K", "temperature", "humidity", "ph", "rainfall"]]
    y = df["label"]
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X, y)
    return model

st.title("🌱 Crop Recommendation System")
st.write(
    "Enter soil nutrient levels and local weather conditions to find the most suitable crops."
)

model = load_model()

with st.form("crop_form"):
    st.subheader("Soil & Weather Parameters")
    col1, col2 = st.columns(2)

    with col1:
        nitrogen = st.number_input("Nitrogen (N) [kg/ha]", min_value=0, max_value=200, value=90)
        phosphorus = st.number_input("Phosphorus (P) [kg/ha]", min_value=0, max_value=200, value=42)
        potassium = st.number_input("Potassium (K) [kg/ha]", min_value=0, max_value=250, value=43)
        ph = st.number_input("Soil pH", min_value=0.0, max_value=14.0, value=6.5, step=0.1)

    with col2:
        temperature = st.number_input("Temperature (°C)", min_value=0.0, max_value=55.0, value=25.0, step=0.5)
        humidity = st.number_input("Humidity (%)", min_value=0.0, max_value=100.0, value=80.0, step=1.0)
        rainfall = st.number_input("Rainfall (mm)", min_value=0.0, max_value=500.0, value=200.0, step=5.0)

    submitted = st.form_submit_button("Recommend Crop", use_container_width=True)

if submitted:
    input_data = pd.DataFrame(
        [[nitrogen, phosphorus, potassium, temperature, humidity, ph, rainfall]],
        columns=["N", "P", "K", "temperature", "humidity", "ph", "rainfall"],
    )

    probabilities = model.predict_proba(input_data)[0]
    classes = model.classes_

    top_indices = np.argsort(probabilities)[::-1]
    top_3 = [(classes[i], probabilities[i] * 100) for i in top_indices[:3]]

    best_crop, best_conf = top_3[0]
    st.success(f"### Recommended Crop: **{best_crop.capitalize()}** ({best_conf:.1f}% confidence)")

    st.subheader("Top 3 Suitable Crops")
    cols = st.columns(3)
    for idx, (crop, conf) in enumerate(top_3):
        with cols[idx]:
            st.metric(label=f"#{idx + 1} Choice", value=crop.capitalize(), delta=f"{conf:.1f}% match")

    st.subheader("Suitability Comparison (Top 5)")
    top_5_df = pd.DataFrame(
        {
            "Crop": [classes[i].capitalize() for i in top_indices[:5]],
            "Confidence (%)": [round(probabilities[i] * 100, 2) for i in top_indices[:5]],
        }
    ).set_index("Crop")
    st.bar_chart(top_5_df)
