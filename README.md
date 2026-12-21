# 🌱 Crop Recommendation System (India)

A Streamlit + Machine Learning web application that combines **real-time Indian weather data**, **regional soil baselines**, and **multi-language support** to recommend suitable crops.

## ✨ What's Included

- **Live Weather Data (Open-Meteo — Free, No API Key Required)**
  - Choose any of **30 Indian States / UTs** or search any **Indian city, district, or town** via Open-Meteo Geocoding API.
  - Fetches real-time temperature, humidity, wind speed, weather condition, and **past 30 days of daily rainfall & temperature** for trend charts.
  - Switch between **Live current + 30-day rainfall** and **30-day average climate** modes.
  - Graceful offline fallback if the weather API is temporarily unreachable.
- **Regional Indian Soil Baselines (Editable)**
  - Auto-fills N, P, K, and soil pH based on **8 major Indian soil groups** (Alluvial, Black/Regur, Red & Yellow, Laterite, Arid, Mountain, Saline, Peaty) aligned with ICAR profiles.
  - Every soil and weather parameter stays editable so farmers can enter exact **Soil Health Card** lab values.
- **6 Indian Languages**
  - English
  - हिन्दी (Hindi)
  - ಕನ್ನಡ (Kannada)
  - ગુજરાતી (Gujarati)
  - தமிழ் (Tamil)
  - తెలుగు (Telugu)
  - Translates UI labels, weather conditions, soil types, seasons, water needs, and all **22 crop names**.
- **ML Model, Validation & Proof**
  - Random Forest classifier trained on `Crop_recommendation.csv` (2,200 rows, 22 crops, 7 features).
  - Loads pre-trained `crop_model.joblib` (auto-trains & caches if missing).
  - Dedicated **Model Validation & Proof** tab with **Decision Tree vs Random Forest**, **5-Fold Stratified Cross-Validation**, **Macro Precision / Recall / F1**, **Feature Importance** chart, **Per-Crop Performance** table, **Misclassification Analysis**, **22×22 Confusion Matrix**, and **6 Real-World Indian Sanity Test Cases**.
  - Shows recommended crop with **confidence score**, **season (Kharif/Rabi/Zaid/Perennial)**, **water need**, **Top 3 choices**, **Top 5 comparison chart**, and **Your Inputs vs. Crop Dataset Average**.

## 🗂️ Project Structure

```text
crop-recommendation/
├── app.py                   # Streamlit web app (Recommender + Validation tabs)
├── train_model.py           # Model training, CV & sanity test script
├── model_eval.py            # Shared evaluation, CV, confusion matrix & sanity checks
├── weather_service.py       # Open-Meteo live weather & geocoding client
├── soil_data.py             # Indian state presets, soil baselines, crop metadata & sanity cases
├── translations.py          # 6-language i18n dictionary (EN, HI, KN, GU, TA, TE)
├── Crop_recommendation.csv  # Dataset (2,200 rows, 22 crops)
├── requirements.txt         # Python dependencies
└── .gitignore
```

## 🚀 Run Locally

```bash
pip install -r requirements.txt
python train_model.py
streamlit run app.py
```

## ☁️ Deploy on Streamlit Community Cloud

1. Push these changes to your GitHub repository.
2. Go to [share.streamlit.io](https://share.streamlit.io) and connect your repo.
3. Set the main file path to `app.py` and deploy. *(No API keys or secrets needed!)*

## 📊 Data Sources & Disclaimer

- **Weather & Geocoding:** [Open-Meteo](https://open-meteo.com/) free API.
- **Soil Baselines:** Regional estimates aligned with major Indian soil groups (ICAR) for educational and planning purposes. For exact farm decisions, enter laboratory values from your **Soil Health Card**.
- **Dataset:** `Crop_recommendation.csv` uses monthly/seasonal rainfall (20–300 mm). During dry months when 30-day rainfall is low, adjust the rainfall value to reflect planned irrigation or expected monsoon rainfall.
