"""Multi-language translations for Indian languages (EN, HI, KN, GU, TA, TE)."""

from typing import Dict

LANGUAGES: Dict[str, str] = {
    "en": "English",
    "hi": "हिन्दी (Hindi)",
    "kn": "ಕನ್ನಡ (Kannada)",
    "gu": "ગુજરાતી (Gujarati)",
    "ta": "தமிழ் (Tamil)",
    "te": "తెలుగు (Telugu)",
}

UI_TEXT: Dict[str, Dict[str, str]] = {
    "en": {
        "page_title": "Crop Recommendation System",
        "title": "🌱 Crop Recommendation System",
        "subtitle": (
            "Real-time weather data from Open-Meteo and regional Indian soil baselines "
            "combined with Machine Learning to recommend the most suitable crops."
        ),
        "sidebar_settings": "Settings",
        "select_language": "Language",
        "weather_mode_label": "Weather Data Mode",
        "weather_mode_live": "Live current + 30-day rainfall",
        "weather_mode_avg": "30-day average climate",
        "sidebar_about": "About Model & Data Sources",
        "about_model": (
            "**Model:** Random Forest Classifier ({n_trees} trees)\n\n"
            "**Dataset:** {rows} samples across {crops} crops (`Crop_recommendation.csv`)\n\n"
            "**Test Accuracy:** {acc}\n\n"
            "**Live Weather:** Open-Meteo Forecast & Geocoding API (free, no API key)\n\n"
            "**Soil Defaults:** ICAR-aligned regional soil group baselines "
            "(editable using your Soil Health Card)"
        ),
        "step_location": "1. Location & Live Weather",
        "location_mode": "Select location using",
        "mode_state": "Indian State / UT",
        "mode_search": "Search City / Village",
        "select_state": "Select State / UT",
        "search_city_label": "Enter Indian city, district, or town",
        "search_city_placeholder": "e.g., Pune, Jaipur, Mysuru, Ahmedabad, Coimbatore",
        "search_button": "Search",
        "select_match": "Select matching location",
        "no_location_found": "No matching Indian location found. Try another city name.",
        "fetch_weather_btn": "Fetch Live Weather",
        "fetching_weather": "Fetching live weather from Open-Meteo...",
        "live_badge": "Live data for {location} ({lat:.2f}°N, {lon:.2f}°E) • Updated: {time}",
        "fallback_warning": (
            "Could not reach Open-Meteo right now. Showing typical regional climate "
            "fallback for {location}. Check internet or edit values manually."
        ),
        "weather_temp_now": "Temperature (Now)",
        "weather_hum_now": "Humidity (Now)",
        "weather_rain_30d": "Rainfall (Last 30 Days)",
        "weather_wind": "Wind Speed",
        "weather_condition": "Condition",
        "weather_applied_live": "Applied live temperature & humidity with 30-day rainfall to the form.",
        "weather_applied_avg": "Applied 30-day average temperature, humidity & total rainfall to the form.",
        "weather_dry_note": (
            "Note: Past 30-day rainfall at this location is very low ({rain:.1f} mm). "
            "The ML model was trained on seasonal/monthly rainfall (20–300 mm). "
            "For irrigated or monsoon planning, feel free to adjust Rainfall below."
        ),
        "weather_history_expander": "View 30-Day Weather Trend (Open-Meteo)",
        "chart_daily_rain": "Daily Rainfall (mm)",
        "chart_daily_temp": "Daily Average Temperature (°C)",
        "step_soil": "2. Soil & Climate Parameters (Editable)",
        "select_soil_type": "Soil Type (Regional Baseline)",
        "soil_note": (
            "Soil values auto-fill from regional baselines for the selected soil type. "
            "For exact farm advice, replace them with your **Soil Health Card** values."
        ),
        "label_n": "Nitrogen (N) [kg/ha]",
        "label_p": "Phosphorus (P) [kg/ha]",
        "label_k": "Potassium (K) [kg/ha]",
        "label_ph": "Soil pH",
        "label_temp": "Temperature (°C)",
        "label_hum": "Humidity (%)",
        "label_rain": "Rainfall (mm / month or season)",
        "help_rain": "Dataset range: 20–300 mm. Uses past 30-day Open-Meteo total by default.",
        "submit_btn": "Recommend Crop",
        "result_title": "Recommended Crop: {crop}",
        "confidence_label": "{conf:.1f}% confidence",
        "top_3_heading": "Top 3 Suitable Crops",
        "choice_label": "#{rank} Choice",
        "match_label": "{conf:.1f}% match",
        "comparison_heading": "Suitability Comparison (Top 5)",
        "chart_col_confidence": "Confidence (%)",
        "season_label": "Season",
        "water_label": "Water Need",
        "input_vs_ideal_expander": "Compare Your Inputs vs. Recommended Crop Ideal Average",
        "col_parameter": "Parameter",
        "col_yours": "Your Input",
        "col_ideal": "Crop Dataset Avg",
        "footer_note": (
            "Data sources: Live weather via Open-Meteo API • Regional soil presets are "
            "ICAR-aligned baselines for educational & planning use."
        ),
        "weather_clear": "Clear sky",
        "weather_partly_cloudy": "Partly cloudy",
        "weather_fog": "Foggy",
        "weather_drizzle": "Drizzle",
        "weather_rain": "Rain",
        "weather_snow": "Snow",
        "weather_thunderstorm": "Thunderstorm",
        "weather_unknown": "Unavailable",
        "season_kharif": "Kharif (Monsoon)",
        "season_rabi": "Rabi (Winter)",
        "season_zaid": "Zaid (Summer)",
        "season_perennial": "Perennial / Year-round",
        "water_low": "Low",
        "water_moderate": "Moderate",
        "water_high": "High",
        "soil_alluvial": "Alluvial Soil",
        "soil_black": "Black (Regur) Soil",
        "soil_red": "Red & Yellow Soil",
        "soil_laterite": "Laterite Soil",
        "soil_arid": "Arid / Desert Soil",
        "soil_mountain": "Mountain / Forest Soil",
        "soil_saline": "Saline / Alkaline Soil",
        "soil_peaty": "Peaty / Marshy Soil",
        "search_error": "Unable to search locations right now. Please check your connection.",
        "tab_recommend": "🌾 Crop Recommender",
        "tab_validate": "📊 Model Validation & Proof",
        "val_heading": "Model Validation & Accuracy Proof",
        "val_subtitle": (
            "Objective evaluation using unseen test data (80/20 stratified split), "
            "5-fold cross-validation, and real-world Indian regional benchmark checks."
        ),
        "val_dt_acc": "Decision Tree (Test)",
        "val_rf_acc": "Random Forest (Test)",
        "val_cv_acc": "5-Fold CV Accuracy",
        "val_f1_score": "Macro F1-Score",
        "val_precision": "Macro Precision",
        "val_recall": "Macro Recall",
        "val_cv_detail": "5-Fold scores: {scores} (std: ±{std:.2f}%)",
        "val_feat_heading": "Feature Importance (What Drives Predictions?)",
        "val_feat_col": "Importance (%)",
        "val_per_crop_heading": "Per-Crop Precision, Recall & F1 (Unseen Test Set)",
        "val_col_crop": "Crop",
        "val_col_precision": "Precision (%)",
        "val_col_recall": "Recall (%)",
        "val_col_f1": "F1 (%)",
        "val_col_support": "Test Samples",
        "val_errors_heading": "Error Analysis (Misclassified Test Samples)",
        "val_no_errors": "No misclassifications on the holdout test split!",
        "val_col_actual": "Actual Crop",
        "val_col_predicted": "Predicted Crop",
        "val_col_count": "Count",
        "val_cm_expander": "View Full 22×22 Confusion Matrix (Rows = Actual, Columns = Predicted)",
        "val_sanity_heading": "Real-World Indian Sanity Test Cases",
        "val_sanity_summary": "{passed}/{total} benchmark regional profiles matched expected crops.",
        "val_col_region": "Region & Condition",
        "val_col_expected": "Expected Crop",
        "val_col_conf": "Confidence (%)",
        "val_col_status": "Status",
        "val_status_pass": "✅ Pass",
        "val_status_review": "⚠️ Review",
        "sanity_kerala": "Kerala Coast (High rain, humid, coastal soil)",
        "sanity_assam_wb": "Assam / West Bengal (Heavy monsoon alluvial)",
        "sanity_kashmir_hp": "Kashmir / Himachal (Cool high-K/P hills)",
        "sanity_gujarat_mh": "Gujarat / Vidarbha (Black soil, moderate rain)",
        "sanity_rajasthan": "Rajasthan (Semi-arid, low rain & humidity)",
        "sanity_coorg_ka": "Coorg / Chikmagalur (Humid hills, good rain)",
        "val_limitations_heading": "Honest Limitations (Important for Real-Field Use)",
        "val_limitations_body": (
            "- Accuracy scores prove performance on `Crop_recommendation.csv` (2,200 rows, 22 crops), "
            "not a 100% guarantee for every real farm.\n"
            "- Regional soil NPK/pH defaults are baseline estimates — use a **Soil Health Card** "
            "lab report for field-level decisions.\n"
            "- The dataset expects **monthly/seasonal rainfall (20–300 mm)**; during dry months, "
            "adjust rainfall for irrigation or monsoon planning."
        ),
    },
    "hi": {
        "page_title": "फसल सिफारिश प्रणाली",
        "title": "🌱 फसल सिफारिश प्रणाली",
        "subtitle": (
            "सबसे उपयुक्त फसलों की सिफारिश के लिए Open-Meteo का लाइव मौसम डेटा और "
            "भारत की क्षेत्रीय मिट्टी के अनुमान को मशीन लर्निंग के साथ जोड़ा गया है।"
        ),
        "sidebar_settings": "सेटिंग्स",
        "select_language": "भाषा",
        "weather_mode_label": "मौसम डेटा मोड",
        "weather_mode_live": "लाइव तापमान + 30 दिन की बारिश",
        "weather_mode_avg": "30 दिन का औसत मौसम",
        "sidebar_about": "मॉडल और डेटा स्रोत",
        "about_model": (
            "**मॉडल:** Random Forest Classifier ({n_trees} ट्री)\n\n"
            "**डेटासेट:** {crops} फसलों के {rows} सैंपल (`Crop_recommendation.csv`)\n\n"
            "**टेस्ट एक्यूरेसी:** {acc}\n\n"
            "**लाइव मौसम:** Open-Meteo API (मुफ़्त, बिना API की के)\n\n"
            "**मिट्टी के मान:** ICAR आधारित क्षेत्रीय अनुमान "
            "(अपने सॉइल हेल्थ कार्ड से बदल सकते हैं)"
        ),
        "step_location": "1. स्थान और लाइव मौसम",
        "location_mode": "स्थान चुनने का तरीका",
        "mode_state": "भारतीय राज्य / केंद्र शासित प्रदेश",
        "mode_search": "शहर / गांव खोजें",
        "select_state": "राज्य / केंद्र शासित प्रदेश चुनें",
        "search_city_label": "भारतीय शहर, जिला या कस्बा लिखें",
        "search_city_placeholder": "जैसे: पुणे, जयपुर, इंदौर, लखनऊ, कोयंबटूर",
        "search_button": "खोजें",
        "select_match": "मिलता-जुलता स्थान चुनें",
        "no_location_found": "कोई भारतीय स्थान नहीं मिला। दूसरा नाम आज़माएं।",
        "fetch_weather_btn": "लाइव मौसम लाएं",
        "fetching_weather": "Open-Meteo से लाइव मौसम लाया जा रहा है...",
        "live_badge": "{location} ({lat:.2f}°N, {lon:.2f}°E) का लाइव डेटा • अपडेट: {time}",
        "fallback_warning": (
            "अभी Open-Meteo से संपर्क नहीं हो पाया। {location} के लिए सामान्य क्षेत्रीय मौसम "
            "दिखाया जा रहा है। इंटरनेट जांचें या मान खुद बदलें।"
        ),
        "weather_temp_now": "तापमान (अभी)",
        "weather_hum_now": "नमी (अभी)",
        "weather_rain_30d": "बारिश (पिछले 30 दिन)",
        "weather_wind": "हवा की गति",
        "weather_condition": "मौसम स्थिति",
        "weather_applied_live": "लाइव तापमान, नमी और 30 दिन की बारिश फ़ॉर्म में भर दी गई है।",
        "weather_applied_avg": "पिछले 30 दिन का औसत तापमान, नमी और कुल बारिश फ़ॉर्म में भर दी गई है।",
        "weather_dry_note": (
            "ध्यान दें: पिछले 30 दिन की बारिश बहुत कम है ({rain:.1f} मिमी)। "
            "मॉडल मौसमी/मासिक बारिश (20–300 मिमी) पर प्रशिक्षित है। "
            "सिंचाई या मानसून योजना के लिए नीचे बारिश का मान बदल सकते हैं।"
        ),
        "weather_history_expander": "पिछले 30 दिन का मौसम ग्राफ देखें (Open-Meteo)",
        "chart_daily_rain": "दैनिक बारिश (मिमी)",
        "chart_daily_temp": "दैनिक औसत तापमान (°C)",
        "step_soil": "2. मिट्टी और जलवायु मान (बदल सकते हैं)",
        "select_soil_type": "मिट्टी का प्रकार (क्षेत्रीय अनुमान)",
        "soil_note": (
            "चुनी गई मिट्टी के आधार पर मान अपने-आप भरे गए हैं। "
            "सटीक सलाह के लिए अपने **सॉइल हेल्थ कार्ड** के मान डालें।"
        ),
        "label_n": "नाइट्रोजन (N) [kg/ha]",
        "label_p": "फॉस्फोरस (P) [kg/ha]",
        "label_k": "पोटेशियम (K) [kg/ha]",
        "label_ph": "मिट्टी का pH",
        "label_temp": "तापमान (°C)",
        "label_hum": "आर्द्रता / नमी (%)",
        "label_rain": "बारिश (मिमी / माह या सीजन)",
        "help_rain": "डेटासेट रेंज: 20–300 मिमी। डिफ़ॉल्ट रूप से पिछले 30 दिन की कुल बारिश।",
        "submit_btn": "फसल की सिफारिश करें",
        "result_title": "सुझाई गई फसल: {crop}",
        "confidence_label": "{conf:.1f}% विश्वसनीयता",
        "top_3_heading": "शीर्ष 3 उपयुक्त फसलें",
        "choice_label": "#{rank} पसंद",
        "match_label": "{conf:.1f}% मेल",
        "comparison_heading": "उपयुक्तता तुलना (शीर्ष 5)",
        "chart_col_confidence": "विश्वसनीयता (%)",
        "season_label": "मौसम / सीजन",
        "water_label": "पानी की जरूरत",
        "input_vs_ideal_expander": "आपके मान बनाम सुझाई गई फसल का औसत मान",
        "col_parameter": "मानदंड",
        "col_yours": "आपका मान",
        "col_ideal": "फसल डेटासेट औसत",
        "footer_note": (
            "डेटा स्रोत: Open-Meteo लाइव मौसम API • मिट्टी के मान ICAR आधारित अनुमान हैं।"
        ),
        "weather_clear": "साफ़ आसमान",
        "weather_partly_cloudy": "हल्के बादल",
        "weather_fog": "कोहरा",
        "weather_drizzle": "बूंदाबांदी",
        "weather_rain": "बारिश",
        "weather_snow": "बर्फबारी",
        "weather_thunderstorm": "आंधी-तूफान",
        "weather_unknown": "उपलब्ध नहीं",
        "season_kharif": "खरीफ (मानसून)",
        "season_rabi": "रबी (सर्दी)",
        "season_zaid": "जायद (गर्मी)",
        "season_perennial": "बारहमासी",
        "water_low": "कम",
        "water_moderate": "मध्यम",
        "water_high": "अधिक",
        "soil_alluvial": "जलोढ़ मिट्टी",
        "soil_black": "काली (रेगुर) मिट्टी",
        "soil_red": "लाल और पीली मिट्टी",
        "soil_laterite": "लैटेराइट मिट्टी",
        "soil_arid": "शुष्क / रेतीली मिट्टी",
        "soil_mountain": "पर्वतीय / वन मिट्टी",
        "soil_saline": "लवणीय / क्षारीय मिट्टी",
        "soil_peaty": "पीट / दलदली मिट्टी",
        "search_error": "अभी स्थान खोजने में दिक्कत आ रही है। कृपया इंटरनेट जांचें।",
        "tab_recommend": "🌾 फसल सुझाव",
        "tab_validate": "📊 मॉडल जांच और प्रमाण",
        "val_heading": "मॉडल वैलिडेशन और सटीकता का प्रमाण",
        "val_subtitle": (
            "अनदेखे टेस्ट डेटा (80/20 स्प्लिट), 5-फोल्ड क्रॉस-वैलिडेशन और भारत के "
            "वास्तविक क्षेत्रीय मामलों के आधार पर निष्पक्ष जांच।"
        ),
        "val_dt_acc": "Decision Tree (टेस्ट)",
        "val_rf_acc": "Random Forest (टेस्ट)",
        "val_cv_acc": "5-फोल्ड CV सटीकता",
        "val_f1_score": "मैक्रो F1-स्कोर",
        "val_precision": "मैक्रो Precision",
        "val_recall": "मैक्रो Recall",
        "val_cv_detail": "5-फोल्ड स्कोर: {scores} (std: ±{std:.2f}%)",
        "val_feat_heading": "फीचर महत्व (फैसले में किसका कितना असर?)",
        "val_feat_col": "महत्व (%)",
        "val_per_crop_heading": "हर फसल का Precision, Recall और F1 (टेस्ट डेटा)",
        "val_col_crop": "फसल",
        "val_col_precision": "Precision (%)",
        "val_col_recall": "Recall (%)",
        "val_col_f1": "F1 (%)",
        "val_col_support": "टेस्ट सैंपल",
        "val_errors_heading": "गलती विश्लेषण (गलत पहचानी गई फसलें)",
        "val_no_errors": "टेस्ट डेटा पर कोई गलती नहीं हुई!",
        "val_col_actual": "असली फसल",
        "val_col_predicted": "अनुमानित फसल",
        "val_col_count": "संख्या",
        "val_cm_expander": "पूरा 22×22 Confusion Matrix देखें (पंक्ति = असली, कॉलम = अनुमान)",
        "val_sanity_heading": "भारत के वास्तविक क्षेत्रीय टेस्ट केस",
        "val_sanity_summary": "{passed}/{total} क्षेत्रीय टेस्ट केस उम्मीद के मुताबिक सही आए।",
        "val_col_region": "क्षेत्र और स्थिति",
        "val_col_expected": "अपेक्षित फसल",
        "val_col_conf": "विश्वसनीयता (%)",
        "val_col_status": "स्थिति",
        "val_status_pass": "✅ सही",
        "val_status_review": "⚠️ जांचें",
        "sanity_kerala": "केरल तट (अधिक बारिश, नम मौसम)",
        "sanity_assam_wb": "असम / पश्चिम बंगाल (भारी मानसून, जलोढ़ मिट्टी)",
        "sanity_kashmir_hp": "कश्मीर / हिमाचल (ठंडी पहाड़ी, उच्च K/P)",
        "sanity_gujarat_mh": "गुजरात / विदर्भ (काली मिट्टी, मध्यम बारिश)",
        "sanity_rajasthan": "राजस्थान (शुष्क क्षेत्र, कम बारिश और नमी)",
        "sanity_coorg_ka": "कूर्ग / चिकमगलूर (पहाड़ी क्षेत्र, अच्छी बारिश)",
        "val_limitations_heading": "ईमानदार सीमाएं (असली खेत के लिए ज़रूरी नोट)",
        "val_limitations_body": (
            "- ये स्कोर `Crop_recommendation.csv` (2,200 सैंपल, 22 फसलें) पर प्रदर्शन दिखाते हैं, "
            "हर असली खेत के लिए 100% गारंटी नहीं।\n"
            "- क्षेत्रीय मिट्टी के NPK/pH मान अनुमान हैं — सटीक खेती के लिए **सॉइल हेल्थ कार्ड** "
            "की लैब रिपोर्ट डालें।\n"
            "- मॉडल **मासिक/मौसमी बारिश (20–300 मिमी)** पर प्रशिक्षित है; सूखे महीनों में "
            "सिंचाई या मानसून के अनुसार बारिश का मान बदलें।"
        ),
    },
    "kn": {
        "page_title": "ಬೆಳೆ ಶಿಫಾರಸು ವ್ಯವಸ್ಥೆ",
        "title": "🌱 ಬೆಳೆ ಶಿಫಾರಸು ವ್ಯವಸ್ಥೆ",
        "subtitle": (
            "ಸೂಕ್ತ ಬೆಳೆಗಳನ್ನು ಶಿಫಾರಸು ಮಾಡಲು Open-Meteo ನೇರ ಹವಾಮಾನ ಡೇಟಾ ಮತ್ತು "
            "ಭಾರತದ ಪ್ರಾದೇಶಿಕ ಮಣ್ಣಿನ ಅಂದಾಜುಗಳನ್ನು ಮೆಷಿನ್ ಲರ್ನಿಂಗ್ ಜೊತೆ ಸಂಯೋಜಿಸಲಾಗಿದೆ."
        ),
        "sidebar_settings": "ಸೆಟ್ಟಿಂಗ್‌ಗಳು",
        "select_language": "ಭಾಷೆ",
        "weather_mode_label": "ಹವಾಮಾನ ಡೇಟಾ ವಿಧಾನ",
        "weather_mode_live": "ಪ್ರಸ್ತುತ ಹವಾಮಾನ + 30 ದಿನದ ಮಳೆ",
        "weather_mode_avg": "30 ದಿನದ ಸರಾಸರಿ ಹವಾಮಾನ",
        "sidebar_about": "ಮಾದರಿ ಮತ್ತು ಡೇಟಾ ಮೂಲಗಳು",
        "about_model": (
            "**ಮಾದರಿ:** Random Forest Classifier ({n_trees} ಮರಗಳು)\n\n"
            "**ಡೇಟಾಸೆಟ್:** {crops} ಬೆಳೆಗಳ {rows} ಮಾದರಿಗಳು (`Crop_recommendation.csv`)\n\n"
            "**ಪರೀಕ್ಷಾ ನಿಖರತೆ:** {acc}\n\n"
            "**ನೇರ ಹವಾಮಾನ:** Open-Meteo API (ಉಚಿತ, API ಕೀ ಅಗತ್ಯವಿಲ್ಲ)\n\n"
            "**ಮಣ್ಣಿನ ಮೌಲ್ಯಗಳು:** ICAR ಆಧಾರಿತ ಪ್ರಾದೇಶಿಕ ಅಂದಾಜುಗಳು "
            "(ನಿಮ್ಮ ಮಣ್ಣಿನ ಆರೋಗ್ಯ ಕಾರ್ಡ್‌ನಿಂದ ಬದಲಾಯಿಸಬಹುದು)"
        ),
        "step_location": "1. ಸ್ಥಳ ಮತ್ತು ನೇರ ಹವಾಮಾನ",
        "location_mode": "ಸ್ಥಳ ಆಯ್ಕೆ ವಿಧಾನ",
        "mode_state": "ಭಾರತೀಯ ರಾಜ್ಯ / ಕೇಂದ್ರಾಡಳಿತ ಪ್ರದೇಶ",
        "mode_search": "ನಗರ / ಗ್ರಾಮ ಹುಡುಕಿ",
        "select_state": "ರಾಜ್ಯ / ಕೇಂದ್ರಾಡಳಿತ ಪ್ರದೇಶ ಆಯ್ಕೆಮಾಡಿ",
        "search_city_label": "ಭಾರತೀಯ ನಗರ, ಜಿಲ್ಲೆ ಅಥವಾ ಪಟ್ಟಣವನ್ನು ನಮೂದಿಸಿ",
        "search_city_placeholder": "ಉದಾ: ಬೆಂಗಳೂರು, ಮೈಸೂರು, ಹುಬ್ಬಳ್ಳಿ, ಪುಣೆ",
        "search_button": "ಹುಡುಕಿ",
        "select_match": "ಹೊಂದಾಣಿಕೆಯ ಸ್ಥಳವನ್ನು ಆಯ್ಕೆಮಾಡಿ",
        "no_location_found": "ಯಾವುದೇ ಭಾರತೀಯ ಸ್ಥಳ ಕಂಡುಬಂದಿಲ್ಲ. ಬೇರೆ ಹೆಸರು ಪ್ರಯತ್ನಿಸಿ.",
        "fetch_weather_btn": "ನೇರ ಹವಾಮಾನ ಪಡೆಯಿರಿ",
        "fetching_weather": "Open-Meteo ನಿಂದ ನೇರ ಹವಾಮಾನ ಪಡೆಯಲಾಗುತ್ತಿದೆ...",
        "live_badge": "{location} ({lat:.2f}°N, {lon:.2f}°E) ನೇರ ಡೇಟಾ • ನವೀಕರಣ: {time}",
        "fallback_warning": (
            "ಪ್ರಸ್ತುತ Open-Meteo ಸಂಪರ್ಕಿಸಲು ಸಾಧ್ಯವಾಗಲಿಲ್ಲ. {location} ಗೆ ಸಾಮಾನ್ಯ ಪ್ರಾದೇಶಿಕ "
            "ಹವಾಮಾನವನ್ನು ತೋರಿಸಲಾಗುತ್ತಿದೆ. ಇಂಟರ್ನೆಟ್ ಪರಿಶೀಲಿಸಿ ಅಥವಾ ಮೌಲ್ಯಗಳನ್ನು ಬದಲಾಯಿಸಿ."
        ),
        "weather_temp_now": "ತಾಪಮಾನ (ಈಗ)",
        "weather_hum_now": "ಆರ್ದ್ರತೆ (ಈಗ)",
        "weather_rain_30d": "ಮಳೆ (ಕಳೆದ 30 ದಿನ)",
        "weather_wind": "ಗಾಳಿಯ ವೇಗ",
        "weather_condition": "ಹವಾಮಾನ ಸ್ಥಿತಿ",
        "weather_applied_live": "ಪ್ರಸ್ತುತ ತಾಪಮಾನ, ಆರ್ದ್ರತೆ ಮತ್ತು 30 ದಿನದ ಮಳೆಯನ್ನು ಫಾರ್ಮ್‌ನಲ್ಲಿ ತುಂಬಲಾಗಿದೆ.",
        "weather_applied_avg": "30 ದಿನದ ಸರಾಸರಿ ತಾಪಮಾನ, ಆರ್ದ್ರತೆ ಮತ್ತು ಒಟ್ಟು ಮಳೆಯನ್ನು ತುಂಬಲಾಗಿದೆ.",
        "weather_dry_note": (
            "ಗಮನಿಸಿ: ಕಳೆದ 30 ದಿನಗಳ ಮಳೆ ತುಂಬಾ ಕಡಿಮೆ ಇದೆ ({rain:.1f} ಮಿ.ಮೀ). "
            "ಮಾದರಿಯು ಮಾಸಿಕ/ಋತುಮಾನದ ಮಳೆ (20–300 ಮಿ.ಮೀ) ಮೇಲೆ ತರಬೇತಿ ಪಡೆದಿದೆ. "
            "ನೀರಾವರಿ ಅಥವಾ ಮುಂಗಾರು ಯೋಜನೆಗಾಗಿ ಮಳೆಯ ಮೌಲ್ಯವನ್ನು ಬದಲಾಯಿಸಿ."
        ),
        "weather_history_expander": "30 ದಿನದ ಹವಾಮಾನ ಗ್ರಾಫ್ ನೋಡಿ (Open-Meteo)",
        "chart_daily_rain": "ದೈನಂದಿನ ಮಳೆ (ಮಿ.ಮೀ)",
        "chart_daily_temp": "ದೈನಂದಿನ ಸರಾಸರಿ ತಾಪಮಾನ (°C)",
        "step_soil": "2. ಮಣ್ಣು ಮತ್ತು ಹವಾಮಾನ ಮೌಲ್ಯಗಳು (ಬದಲಾಯಿಸಬಹುದು)",
        "select_soil_type": "ಮಣ್ಣಿನ ಪ್ರಕಾರ (ಪ್ರಾದೇಶಿಕ ಅಂದಾಜು)",
        "soil_note": (
            "ಆಯ್ಕೆಮಾಡಿದ ಮಣ್ಣಿಗೆ ತಕ್ಕಂತೆ ಮೌಲ್ಯಗಳು ಸ್ವಯಂಚಾಲಿತವಾಗಿ ತುಂಬಲ್ಪಟ್ಟಿವೆ. "
            "ನಿಖರ ಸಲಹೆಗಾಗಿ ನಿಮ್ಮ **ಮಣ್ಣಿನ ಆರೋಗ್ಯ ಕಾರ್ಡ್** ಮೌಲ್ಯಗಳನ್ನು ಬಳಸಿ."
        ),
        "label_n": "ಸಾರಜನಕ / ನೈಟ್ರೋಜನ್ (N) [kg/ha]",
        "label_p": "ರಂಜಕ / ಫಾಸ್ಫರಸ್ (P) [kg/ha]",
        "label_k": "ಪೊಟ್ಯಾಸಿಯಮ್ (K) [kg/ha]",
        "label_ph": "ಮಣ್ಣಿನ pH",
        "label_temp": "ತಾಪಮಾನ (°C)",
        "label_hum": "ಆರ್ದ್ರತೆ (%)",
        "label_rain": "ಮಳೆ (ಮಿ.ಮೀ / ತಿಂಗಳು ಅಥವಾ ಋತು)",
        "help_rain": "ಡೇಟಾಸೆಟ್ ವ್ಯಾಪ್ತಿ: 20–300 ಮಿ.ಮೀ.",
        "submit_btn": "ಬೆಳೆ ಶಿಫಾರಸು ಮಾಡಿ",
        "result_title": "ಶಿಫಾರಸು ಮಾಡಿದ ಬೆಳೆ: {crop}",
        "confidence_label": "{conf:.1f}% ವಿಶ್ವಾಸಾರ್ಹತೆ",
        "top_3_heading": "ಅಗ್ರ 3 ಸೂಕ್ತ ಬೆಳೆಗಳು",
        "choice_label": "#{rank} ಆಯ್ಕೆ",
        "match_label": "{conf:.1f}% ಹೊಂದಾಣಿಕೆ",
        "comparison_heading": "ಸೂಕ್ತತೆ ಹೋಲಿಕೆ (ಅಗ್ರ 5)",
        "chart_col_confidence": "ವಿಶ್ವಾಸಾರ್ಹತೆ (%)",
        "season_label": "ಋತು",
        "water_label": "ನೀರಿನ ಅಗತ್ಯ",
        "input_vs_ideal_expander": "ನಿಮ್ಮ ಮೌಲ್ಯಗಳು ಮತ್ತು ಶಿಫಾರಸು ಮಾಡಿದ ಬೆಳೆಯ ಸರಾಸರಿ ಮೌಲ್ಯ",
        "col_parameter": "ಮಾನದಂಡ",
        "col_yours": "ನಿಮ್ಮ ಮೌಲ್ಯ",
        "col_ideal": "ಬೆಳೆ ಡೇಟಾಸೆಟ್ ಸರಾಸರಿ",
        "footer_note": (
            "ಡೇಟಾ ಮೂಲಗಳು: Open-Meteo API • ಮಣ್ಣಿನ ಅಂದಾಜುಗಳು ICAR ಆಧಾರಿತವಾಗಿವೆ."
        ),
        "weather_clear": "ಸ್ಪಷ್ಟ ಆಕಾಶ",
        "weather_partly_cloudy": "ಭಾಗಶಃ ಮೋಡ",
        "weather_fog": "ಮಂಜು",
        "weather_drizzle": "ತುಂತುರು ಮಳೆ",
        "weather_rain": "ಮಳೆ",
        "weather_snow": "ಹಿಮಪಾತ",
        "weather_thunderstorm": "ಗುಡುಗು ಸಹಿತ ಮಳೆ",
        "weather_unknown": "ಲಭ್ಯವಿಲ್ಲ",
        "season_kharif": "ಖರೀಫ್ (ಮುಂಗಾರು)",
        "season_rabi": "ರಬಿ (ಚಳಿಗಾಲ)",
        "season_zaid": "ಜೈದ್ (ಬೇಸಿಗೆ)",
        "season_perennial": "ವರ್ಷಪೂರ್ತಿ / ಬಹುವಾರ್ಷಿಕ",
        "water_low": "ಕಡಿಮೆ",
        "water_moderate": "ಮಧ್ಯಮ",
        "water_high": "ಹೆಚ್ಚು",
        "soil_alluvial": "ಮೆಕ್ಕಲು ಮಣ್ಣು",
        "soil_black": "ಕಪ್ಪು (ರೇಗೂರ್) ಮಣ್ಣು",
        "soil_red": "ಕೆಂಪು ಮತ್ತು ಹಳದಿ ಮಣ್ಣು",
        "soil_laterite": "ಲ್ಯಾಟರೈಟ್ ಮಣ್ಣು",
        "soil_arid": "ಮರುಭೂಮಿ / ಒಣ ಮಣ್ಣು",
        "soil_mountain": "ಪರ್ವತ / ಅರಣ್ಯ ಮಣ್ಣು",
        "soil_saline": "ಲವಣಯುಕ್ತ / ಕ್ಷಾರೀಯ ಮಣ್ಣು",
        "soil_peaty": "ಪೀಟಿ / ಜವುಗು ಮಣ್ಣು",
        "search_error": "ಸ್ಥಳಗಳನ್ನು ಹುಡುಕಲು ಸಾಧ್ಯವಾಗಲಿಲ್ಲ. ಇಂಟರ್ನೆಟ್ ಸಂಪರ್ಕ ಪರಿಶೀಲಿಸಿ.",
        "tab_recommend": "🌾 ಬೆಳೆ ಶಿಫಾರಸು",
        "tab_validate": "📊 ಮಾದರಿ ಪರಿಶೀಲನೆ ಮತ್ತು ಪುರಾವೆ",
        "val_heading": "ಮಾದರಿ ಪರಿಶೀಲನೆ ಮತ್ತು ನಿಖರತೆಯ ಪುರಾವೆ",
        "val_subtitle": (
            "ಪರೀಕ್ಷಾ ಡೇಟಾ (80/20 ವಿಭಜನೆ), 5-ಫೋಲ್ಡ್ ಕ್ರಾಸ್-ವ್ಯಾಲಿಡೇಶನ್ ಮತ್ತು ಭಾರತದ "
            "ನೈಜ ಪ್ರಾದೇಶಿಕ ಪರೀಕ್ಷೆಗಳ ಮೂಲಕ ವಸ್ತುನಿಷ್ಠ ಮೌಲ್ಯಮಾಪನ."
        ),
        "val_dt_acc": "Decision Tree (ಪರೀಕ್ಷೆ)",
        "val_rf_acc": "Random Forest (ಪರೀಕ್ಷೆ)",
        "val_cv_acc": "5-ಫೋಲ್ಡ್ CV ನಿಖರತೆ",
        "val_f1_score": "ಮ್ಯಾಕ್ರೋ F1-ಸ್ಕೋರ್",
        "val_precision": "ಮ್ಯಾಕ್ರೋ Precision",
        "val_recall": "ಮ್ಯಾಕ್ರೋ Recall",
        "val_cv_detail": "5-ಫೋಲ್ಡ್ ಅಂಕಗಳು: {scores} (std: ±{std:.2f}%)",
        "val_feat_heading": "ಅಂಶಗಳ ಪ್ರಾಮುಖ್ಯತೆ (ಫಲಿತಾಂಶದ ಮೇಲೆ ಪ್ರಭಾವ)",
        "val_feat_col": "ಪ್ರಾಮುಖ್ಯತೆ (%)",
        "val_per_crop_heading": "ಪ್ರತಿ ಬೆಳೆಯ Precision, Recall ಮತ್ತು F1",
        "val_col_crop": "ಬೆಳೆ",
        "val_col_precision": "Precision (%)",
        "val_col_recall": "Recall (%)",
        "val_col_f1": "F1 (%)",
        "val_col_support": "ಪರೀಕ್ಷಾ ಮಾದರಿಗಳು",
        "val_errors_heading": "ದೋಷ ವಿಶ್ಲೇಷಣೆ (ತಪ್ಪಾಗಿ ಗುರುತಿಸಿದ ಬೆಳೆಗಳು)",
        "val_no_errors": "ಪರೀಕ್ಷಾ ಡೇಟಾದಲ್ಲಿ ಯಾವುದೇ ತಪ್ಪು ಕಂಡುಬಂದಿಲ್ಲ!",
        "val_col_actual": "ನಿಜವಾದ ಬೆಳೆ",
        "val_col_predicted": "ಊಹಿಸಿದ ಬೆಳೆ",
        "val_col_count": "ಸಂಖ್ಯೆ",
        "val_cm_expander": "ಪೂರ್ಣ 22×22 Confusion Matrix ನೋಡಿ",
        "val_sanity_heading": "ಭಾರತದ ನೈಜ ಪ್ರಾದೇಶಿಕ ಪರೀಕ್ಷಾ ಪ್ರಕರಣಗಳು",
        "val_sanity_summary": "{passed}/{total} ಪ್ರಾದೇಶಿಕ ಪರೀಕ್ಷೆಗಳು ನಿರೀಕ್ಷಿತ ಬೆಳೆಗೆ ಹೊಂದಾಣಿಕೆಯಾಗಿವೆ.",
        "val_col_region": "ಪ್ರದೇಶ ಮತ್ತು ಪರಿಸ್ಥಿತಿ",
        "val_col_expected": "ನಿರೀಕ್ಷಿತ ಬೆಳೆ",
        "val_col_conf": "ವಿಶ್ವಾಸಾರ್ಹತೆ (%)",
        "val_col_status": "ಸ್ಥಿತಿ",
        "val_status_pass": "✅ ಪಾಸ್",
        "val_status_review": "⚠️ ಪರಿಶೀಲಿಸಿ",
        "sanity_kerala": "ಕೇರಳ ಕರಾವಳಿ (ಹೆಚ್ಚು ಮಳೆ, ಆರ್ದ್ರ ಹವಾಮಾನ)",
        "sanity_assam_wb": "ಅಸ್ಸಾಂ / ಪಶ್ಚಿಮ ಬಂಗಾಳ (ಭಾರೀ ಮಳೆ, ಮೆಕ್ಕಲು ಮಣ್ಣು)",
        "sanity_kashmir_hp": "ಕಾಶ್ಮೀರ / ಹಿಮಾಚಲ (ತಂಪಾದ ಬೆಟ್ಟ, ಹೆಚ್ಚು K/P)",
        "sanity_gujarat_mh": "ಗುಜರಾತ್ / ವಿದರ್ಭ (ಕಪ್ಪು ಮಣ್ಣು, ಮಧ್ಯಮ ಮಳೆ)",
        "sanity_rajasthan": "ರಾಜಸ್ಥಾನ (ಒಣ ಪ್ರದೇಶ, ಕಡಿಮೆ ಮಳೆ)",
        "sanity_coorg_ka": "ಕೊಡಗು / ಚಿಕ್ಕಮಗಳೂರು (ಮಳೆಗಾಲದ ಬೆಟ್ಟ ಪ್ರದೇಶ)",
        "val_limitations_heading": "ಪ್ರಾಮಾಣಿಕ ಮಿತಿಗಳು (ನಿಜವಾದ ಕೃಷಿ ಬಳಕೆಗೆ)",
        "val_limitations_body": (
            "- ಈ ಅಂಕಗಳು `Crop_recommendation.csv` (2,200 ಮಾದರಿ, 22 ಬೆಳೆ) ಮೇಲಿನ ಕಾರ್ಯಕ್ಷಮತೆ "
            "ತೋರಿಸುತ್ತವೆ, ಪ್ರತಿಯೊಂದು ಹೊಲಕ್ಕೂ 100% ಖಾತರಿ ಅಲ್ಲ.\n"
            "- ಪ್ರಾದೇಶಿಕ NPK/pH ಮೌಲ್ಯಗಳು ಅಂದಾಜುಗಳು — ನಿಖರ ಸಲಹೆಗಾಗಿ **ಮಣ್ಣಿನ ಆರೋಗ್ಯ ಕಾರ್ಡ್** ಬಳಸಿ.\n"
            "- ಮಾದರಿಯು **ಮಾಸಿಕ/ಋತುಮಾನದ ಮಳೆ (20–300 ಮಿ.ಮೀ)** ಮೇಲೆ ತರಬೇತಿ ಪಡೆದಿದೆ."
        ),
    },
    "gu": {
        "page_title": "પાક ભલામણ સિસ્ટમ",
        "title": "🌱 પાક ભલામણ સિસ્ટમ",
        "subtitle": (
            "સૌથી યોગ્ય પાકની ભલામણ માટે Open-Meteo નો લાઇવ હવામાન ડેટા અને "
            "ભારતની પ્રાદેશિક માટીના અંદાજોને મશીન લર્નિંગ સાથે જોડવામાં આવ્યા છે."
        ),
        "sidebar_settings": "સેટિંગ્સ",
        "select_language": "ભાષા",
        "weather_mode_label": "હવામાન ડેટા મોડ",
        "weather_mode_live": "લાઇવ હવામાન + 30 દિવસનો વરસાદ",
        "weather_mode_avg": "30 દિવસનું સરેરાશ હવામાન",
        "sidebar_about": "મોડેલ અને ડેટા સ્ત્રોત",
        "about_model": (
            "**મોડેલ:** Random Forest Classifier ({n_trees} વૃક્ષો)\n\n"
            "**ડેટાસેટ:** {crops} પાકોના {rows} નમૂનાઓ (`Crop_recommendation.csv`)\n\n"
            "**ટેસ્ટ ચોકસાઈ:** {acc}\n\n"
            "**લાઇવ હવામાન:** Open-Meteo API (મફત, API કી વગર)\n\n"
            "**માટીના મૂલ્યો:** ICAR આધારિત પ્રાદેશિક અંદાજો "
            "(તમારા સોઇલ હેલ્થ કાર્ડ મુજબ બદલી શકો છો)"
        ),
        "step_location": "1. સ્થળ અને લાઇવ હવામાન",
        "location_mode": "સ્થળ પસંદ કરવાની રીત",
        "mode_state": "ભારતીય રાજ્ય / કેન્દ્રશાસિત પ્રદેશ",
        "mode_search": "શહેર / ગામ શોધો",
        "select_state": "રાજ્ય / કેન્દ્રશાસિત પ્રદેશ પસંદ કરો",
        "search_city_label": "ભારતીય શહેર, જિલ્લો અથવા નગર લખો",
        "search_city_placeholder": "દા.ત., અમદાવાદ, રાજકોટ, સુરત, પુણે",
        "search_button": "શોધો",
        "select_match": "મળતું સ્થળ પસંદ કરો",
        "no_location_found": "કોઈ ભારતીય સ્થળ મળ્યું નથી. બીજું નામ અજમાવો.",
        "fetch_weather_btn": "લાઇવ હવામાન મેળવો",
        "fetching_weather": "Open-Meteo પરથી લાઇવ હવામાન લાવી રહ્યા છીએ...",
        "live_badge": "{location} ({lat:.2f}°N, {lon:.2f}°E) લાઇવ ડેટા • અપડેટ: {time}",
        "fallback_warning": (
            "હાલમાં Open-Meteo સાથે જોડાણ થઈ શક્યું નથી. {location} માટે સામાન્ય પ્રાદેશિક "
            "હવામાન દર્શાવાઈ રહ્યું છે. ઇન્ટરનેટ તપાસો અથવા મૂલ્યો જાતે બદલો."
        ),
        "weather_temp_now": "તાપમાન (હાલ)",
        "weather_hum_now": "ભેજ (હાલ)",
        "weather_rain_30d": "વરસાદ (છેલ્લા 30 દિવસ)",
        "weather_wind": "પવનની ગતિ",
        "weather_condition": "હવામાન સ્થિતિ",
        "weather_applied_live": "લાઇવ તાપમાન, ભેજ અને 30 દિવસનો વરસાદ ફોર્મમાં ભરવામાં આવ્યો છે.",
        "weather_applied_avg": "30 દિવસનું સરેરાશ તાપમાન, ભેજ અને કુલ વરસાદ ફોર્મમાં ભરવામાં આવ્યો છે.",
        "weather_dry_note": (
            "નોંધ: છેલ્લા 30 દિવસનો વરસાદ ખૂબ ઓછો છે ({rain:.1f} મીમી). "
            "મોડેલ માસિક/મોસમી વરસાદ (20–300 મીમી) પર તાલીમ પામેલું છે. "
            "સિંચાઈ અથવા ચોમાસાની યોજના માટે નીચે વરસાદનું મૂલ્ય બદલી શકો છો."
        ),
        "weather_history_expander": "30 દિવસનો હવામાન ગ્રાફ જુઓ (Open-Meteo)",
        "chart_daily_rain": "દૈનિક વરસાદ (મીમી)",
        "chart_daily_temp": "દૈનિક સરેરાશ તાપમાન (°C)",
        "step_soil": "2. માટી અને હવામાનના મૂલ્યો (બદલી શકાય)",
        "select_soil_type": "માટીનો પ્રકાર (પ્રાદેશિક અંદાજ)",
        "soil_note": (
            "પસંદ કરેલ માટી મુજબ મૂલ્યો આપોઆપ ભરાયા છે. "
            "ચોક્કસ સલાહ માટે તમારા **સોઇલ હેલ્થ કાર્ડ** ના મૂલ્યો દાખલ કરો."
        ),
        "label_n": "નાઇટ્રોજન (N) [kg/ha]",
        "label_p": "ફોસ્ફરસ (P) [kg/ha]",
        "label_k": "પોટેશિયમ (K) [kg/ha]",
        "label_ph": "માટીનો pH",
        "label_temp": "તાપમાન (°C)",
        "label_hum": "ભેજ (%)",
        "label_rain": "વરસાદ (મીમી / મહિનો અથવા મોસમ)",
        "help_rain": "ડેટાસેટ મર્યાદા: 20–300 મીમી.",
        "submit_btn": "પાકની ભલામણ કરો",
        "result_title": "ભલામણ કરેલ પાક: {crop}",
        "confidence_label": "{conf:.1f}% વિશ્વસનીયતા",
        "top_3_heading": "ટોચના 3 યોગ્ય પાક",
        "choice_label": "#{rank} પસંદગી",
        "match_label": "{conf:.1f}% મેચ",
        "comparison_heading": "યોગ્યતા સરખામણી (ટોચના 5)",
        "chart_col_confidence": "વિશ્વસનીયતા (%)",
        "season_label": "મોસમ",
        "water_label": "પાણીની જરૂર",
        "input_vs_ideal_expander": "તમારા મૂલ્યો વિરુદ્ધ ભલામણ કરેલ પાકનું સરેરાશ મૂલ્ય",
        "col_parameter": "માપદંડ",
        "col_yours": "તમારું મૂલ્ય",
        "col_ideal": "પાક ડેટાસેટ સરેરાશ",
        "footer_note": (
            "ડેટા સ્ત્રોત: Open-Meteo લાઇવ API • માટીના અંદાજો ICAR આધારિત છે."
        ),
        "weather_clear": "સ્વચ્છ આકાશ",
        "weather_partly_cloudy": "આંશિક વાદળછાયું",
        "weather_fog": "ધુમ્મસ",
        "weather_drizzle": "ઝરમર વરસાદ",
        "weather_rain": "વરસાદ",
        "weather_snow": "હિમવર્ષા",
        "weather_thunderstorm": "ગાજવીજ સાથે વરસાદ",
        "weather_unknown": "ઉપલબ્ધ નથી",
        "season_kharif": "ખરીફ (ચોમાસુ)",
        "season_rabi": "રવિ (શિયાળો)",
        "season_zaid": "જાયદ (ઉનાળો)",
        "season_perennial": "બારમાસી",
        "water_low": "ઓછું",
        "water_moderate": "મધ્યમ",
        "water_high": "વધારે",
        "soil_alluvial": "કાંપવાળી માટી",
        "soil_black": "કાળી (રેગુર) માટી",
        "soil_red": "લાલ અને પીળી માટી",
        "soil_laterite": "લેટેરાઇટ માટી",
        "soil_arid": "સૂકી / રણની માટી",
        "soil_mountain": "પર્વતીય / જંગલ માટી",
        "soil_saline": "ક્ષારયુક્ત માટી",
        "soil_peaty": "કાદવવાળી / પીટી માટી",
        "search_error": "સ્થળ શોધી શકાયું નથી. ઇન્ટરનેટ કનેક્શન તપાસો.",
        "tab_recommend": "🌾 પાક ભલામણ",
        "tab_validate": "📊 મોડેલ ચકાસણી અને પુરાવો",
        "val_heading": "મોડેલ વેલિડેશન અને ચોકસાઈનો પુરાવો",
        "val_subtitle": (
            "અનસીન ટેસ્ટ ડેટા (80/20 વિભાજન), 5-ફોલ્ડ ક્રોસ-વેલિડેશન અને ભારતના "
            "વાસ્તવિક પ્રાદેશિક પરીક્ષણો દ્વારા મૂલ્યાંકન."
        ),
        "val_dt_acc": "Decision Tree (ટેસ્ટ)",
        "val_rf_acc": "Random Forest (ટેસ્ટ)",
        "val_cv_acc": "5-ફોલ્ડ CV ચોકસાઈ",
        "val_f1_score": "મેક્રો F1-સ્કોર",
        "val_precision": "મેક્રો Precision",
        "val_recall": "મેક્રો Recall",
        "val_cv_detail": "5-ફોલ્ડ સ્કોર: {scores} (std: ±{std:.2f}%)",
        "val_feat_heading": "ફીચર મહત્વ (પરિણામ પર કોની અસર વધારે?)",
        "val_feat_col": "મહત્વ (%)",
        "val_per_crop_heading": "દરેક પાકના Precision, Recall અને F1",
        "val_col_crop": "પાક",
        "val_col_precision": "Precision (%)",
        "val_col_recall": "Recall (%)",
        "val_col_f1": "F1 (%)",
        "val_col_support": "ટેસ્ટ નમૂના",
        "val_errors_heading": "ભૂલ વિશ્લેષણ (ખોટા વર્ગીકૃત પાક)",
        "val_no_errors": "ટેસ્ટ ડેટા પર કોઈ ભૂલ નથી થઈ!",
        "val_col_actual": "સાચો પાક",
        "val_col_predicted": "અનુમાનિત પાક",
        "val_col_count": "સંખ્યા",
        "val_cm_expander": "સંપૂર્ણ 22×22 Confusion Matrix જુઓ",
        "val_sanity_heading": "ભારતના વાસ્તવિક પ્રાદેશિક ટેસ્ટ કેસ",
        "val_sanity_summary": "{passed}/{total} પ્રાદેશિક ટેસ્ટ કેસ અપેક્ષિત પાક સાથે મેળ ખાધા.",
        "val_col_region": "પ્રદેશ અને સ્થિતિ",
        "val_col_expected": "અપેક્ષિત પાક",
        "val_col_conf": "વિશ્વસનીયતા (%)",
        "val_col_status": "સ્થિતિ",
        "val_status_pass": "✅ પાસ",
        "val_status_review": "⚠️ તપાસો",
        "sanity_kerala": "કેરળ કિનારો (વધારે વરસાદ, ભેજવાળું)",
        "sanity_assam_wb": "આસામ / પશ્ચિમ બંગાળ (ભારે ચોમાસુ, કાંપવાળી માટી)",
        "sanity_kashmir_hp": "કાશ્મીર / હિમાચલ (ઠંડા પર્વત, ઊંચા K/P)",
        "sanity_gujarat_mh": "ગુજરાત / વિદર્ભ (કાળી માટી, મધ્યમ વરસાદ)",
        "sanity_rajasthan": "રાજસ્થાન (સૂકો પ્રદેશ, ઓછો વરસાદ)",
        "sanity_coorg_ka": "કૂર્ગ / ચિકમગલુર (ભેજવાળા પર્વત, સારો વરસાદ)",
        "val_limitations_heading": "મર્યાદાઓ (ખેતરમાં ઉપયોગ માટે મહત્વની નોંધ)",
        "val_limitations_body": (
            "- આ સ્કોર `Crop_recommendation.csv` (2,200 નમૂના, 22 પાક) પરનું પ્રદર્શન બતાવે છે, "
            "દરેક ખેતર માટે 100% ગેરંટી નથી.\n"
            "- પ્રાદેશિક NPK/pH મૂલ્યો અંદાજિત છે — ચોક્કસ સલાહ માટે **સોઇલ હેલ્થ કાર્ડ** વાપરો.\n"
            "- મોડેલ **માસિક/મોસમી વરસાદ (20–300 મીમી)** પર તાલીમ પામેલું છે."
        ),
    },
    "ta": {
        "page_title": "பயிர் பரிந்துரை அமைப்பு",
        "title": "🌱 பயிர் பரிந்துரை அமைப்பு",
        "subtitle": (
            "மிகவும் பொருத்தமான பயிர்களை பரிந்துரைக்க Open-Meteo நேரலை வானிலை தரவும் "
            "இந்தியாவின் பிராந்திய மண் மதிப்பீடுகளும் இயந்திரக் கற்றலுடன் இணைக்கப்பட்டுள்ளன."
        ),
        "sidebar_settings": "அமைப்புகள்",
        "select_language": "மொழி",
        "weather_mode_label": "வானிலை தரவு முறை",
        "weather_mode_live": "நேரலை வானிலை + 30 நாள் மழை",
        "weather_mode_avg": "30 நாள் சராசரி வானிலை",
        "sidebar_about": "மாதிரி மற்றும் தரவு மூலங்கள்",
        "about_model": (
            "**மாதிரி:** Random Forest Classifier ({n_trees} மரங்கள்)\n\n"
            "**தரவுத்தொகுப்பு:** {crops} பயிர்களின் {rows} மாதிரிகள் (`Crop_recommendation.csv`)\n\n"
            "**சோதனை துல்லியம்:** {acc}\n\n"
            "**நேரலை வானிலை:** Open-Meteo API (இலவசம், API விசை தேவையில்லை)\n\n"
            "**மண் மதிப்புகள்:** ICAR அடிப்படையிலான பிராந்திய மதிப்பீடுகள் "
            "(மண் வள அட்டை மூலம் மாற்றலாம்)"
        ),
        "step_location": "1. இடம் மற்றும் நேரலை வானிலை",
        "location_mode": "இடத்தைத் தேர்ந்தெடுக்கும் முறை",
        "mode_state": "இந்திய மாநிலம் / யூனியன் பிரதேசம்",
        "mode_search": "நகரம் / கிராமம் தேடு",
        "select_state": "மாநிலம் / யூனியன் பிரதேசம் தேர்ந்தெடுக்கவும்",
        "search_city_label": "இந்திய நகரம், மாவட்டம் அல்லது ஊரை உள்ளிடவும்",
        "search_city_placeholder": "எ.கா: கோயம்புத்தூர், மதுரை, சென்னை, தஞ்சாவூர்",
        "search_button": "தேடு",
        "select_match": "பொருந்தும் இடத்தைத் தேர்ந்தெடுக்கவும்",
        "no_location_found": "பொருந்தும் இந்திய இடம் கிடைக்கவில்லை. வேறு பெயரை முயற்சிக்கவும்.",
        "fetch_weather_btn": "நேரலை வானிலை பெறு",
        "fetching_weather": "Open-Meteo-இலிருந்து நேரலை வானிலை பெறப்படுகிறது...",
        "live_badge": "{location} ({lat:.2f}°N, {lon:.2f}°E) நேரலை தரவு • புதுப்பிப்பு: {time}",
        "fallback_warning": (
            "இப்போது Open-Meteo-உடன் இணைக்க முடியவில்லை. {location} இடத்திற்கு பொதுவான "
            "பிராந்திய வானிலை காட்டப்படுகிறது. இணையத்தை சரிபார்க்கவும் அல்லது மதிப்புகளை மாற்றவும்."
        ),
        "weather_temp_now": "வெப்பநிலை (இப்போது)",
        "weather_hum_now": "ஈரப்பதம் (இப்போது)",
        "weather_rain_30d": "மழை (கடந்த 30 நாட்கள்)",
        "weather_wind": "காற்று வேகம்",
        "weather_condition": "வானிலை நிலை",
        "weather_applied_live": "நேரலை வெப்பநிலை, ஈரப்பதம் மற்றும் 30 நாள் மழை படிவத்தில் நிரப்பப்பட்டது.",
        "weather_applied_avg": "30 நாள் சராசரி வெப்பநிலை, ஈரப்பதம் மற்றும் மொத்த மழை நிரப்பப்பட்டது.",
        "weather_dry_note": (
            "குறிப்பு: கடந்த 30 நாள் மழை மிகவும் குறைவு ({rain:.1f} மி.மீ). "
            "இந்த மாதிரி மாதாந்திர/பருவ மழை (20–300 மி.மீ) மீது பயிற்சி அளிக்கப்பட்டது. "
            "நீர்ப்பாசனம் அல்லது பருவமழை திட்டமிடலுக்கு மழை மதிப்பை மாற்றலாம்."
        ),
        "weather_history_expander": "30 நாள் வானிலை வரைபடம் (Open-Meteo)",
        "chart_daily_rain": "தினசரி மழை (மி.மீ)",
        "chart_daily_temp": "தினசரி சராசரி வெப்பநிலை (°C)",
        "step_soil": "2. மண் மற்றும் வானிலை அளவுகள் (மாற்றலாம்)",
        "select_soil_type": "மண் வகை (பிராந்திய மதிப்பீடு)",
        "soil_note": (
            "தேர்ந்தெடுத்த மண் வகைக்கு ஏற்ப மதிப்புகள் தானாக நிரப்பப்பட்டுள்ளன. "
            "துல்லியமான ஆலோசனைக்கு உங்கள் **மண் வள அட்டை** மதிப்புகளை உள்ளிடவும்."
        ),
        "label_n": "நைட்ரஜன் (N) [kg/ha]",
        "label_p": "பாஸ்பரஸ் (P) [kg/ha]",
        "label_k": "பொட்டாசியம் (K) [kg/ha]",
        "label_ph": "மண் pH",
        "label_temp": "வெப்பநிலை (°C)",
        "label_hum": "ஈரப்பதம் (%)",
        "label_rain": "மழை (மி.மீ / மாதம் அல்லது பருவம்)",
        "help_rain": "தரவுத்தொகுப்பு வரம்பு: 20–300 மி.மீ.",
        "submit_btn": "பயிர் பரிந்துரை செய்",
        "result_title": "பரிந்துரைக்கப்பட்ட பயிர்: {crop}",
        "confidence_label": "{conf:.1f}% நம்பகத்தன்மை",
        "top_3_heading": "சிறந்த 3 பொருத்தமான பயிர்கள்",
        "choice_label": "#{rank} தேர்வு",
        "match_label": "{conf:.1f}% பொருத்தம்",
        "comparison_heading": "பொருத்த ஒப்பீடு (சிறந்த 5)",
        "chart_col_confidence": "நம்பகத்தன்மை (%)",
        "season_label": "பருவம்",
        "water_label": "நீர் தேவை",
        "input_vs_ideal_expander": "உங்கள் மதிப்புகள் vs பரிந்துரைக்கப்பட்ட பயிரின் சராசரி",
        "col_parameter": "அளவீடு",
        "col_yours": "உங்கள் மதிப்பு",
        "col_ideal": "தரவுத்தொகுப்பு சராசரி",
        "footer_note": (
            "தரவு மூலங்கள்: Open-Meteo API • மண் மதிப்பீடுகள் ICAR அடிப்படையிலானவை."
        ),
        "weather_clear": "தெளிவான வானம்",
        "weather_partly_cloudy": "பகுதி மேகமூட்டம்",
        "weather_fog": "மூடுபனி",
        "weather_drizzle": "சிறு தூறல்",
        "weather_rain": "மழை",
        "weather_snow": "பனிப்பொழிவு",
        "weather_thunderstorm": "இடி மின்னலுடன் மழை",
        "weather_unknown": "கிடைக்கவில்லை",
        "season_kharif": "காரீஃப் (மழைக்காலம்)",
        "season_rabi": "ரபி (குளிர்காலம்)",
        "season_zaid": "சையத் (கோடை)",
        "season_perennial": "பல்லாண்டு / ஆண்டு முழுவதும்",
        "water_low": "குறைவு",
        "water_moderate": "நடுத்தரம்",
        "water_high": "அதிகம்",
        "soil_alluvial": "வண்டல் மண்",
        "soil_black": "கரிசல் (கருப்பு) மண்",
        "soil_red": "செம்மண் / மஞ்சள் மண்",
        "soil_laterite": "சரளை மண்",
        "soil_arid": "வறண்ட / பாலைவன மண்",
        "soil_mountain": "மலை / வன மண்",
        "soil_saline": "உப்பு / கார மண்",
        "soil_peaty": "சதுப்பு நில மண்",
        "search_error": "இடங்களைத் தேட முடியவில்லை. இணைய இணைப்பைச் சரிபார்க்கவும்.",
        "tab_recommend": "🌾 பயிர் பரிந்துரை",
        "tab_validate": "📊 மாதிரி சரிபார்ப்பு & ஆதாரம்",
        "val_heading": "மாதிரி சரிபார்ப்பு மற்றும் துல்லிய ஆதாரம்",
        "val_subtitle": (
            "சோதனைத் தரவு (80/20 பிரிவு), 5-மடிப்பு குறுக்கு சரிபார்ப்பு மற்றும் இந்தியாவின் "
            "உண்மையான பிராந்திய சோதனைகள் மூலம் மதிப்பீடு."
        ),
        "val_dt_acc": "Decision Tree (சோதனை)",
        "val_rf_acc": "Random Forest (சோதனை)",
        "val_cv_acc": "5-மடிப்பு CV துல்லியம்",
        "val_f1_score": "மேக்ரோ F1-மதிப்பெண்",
        "val_precision": "மேக்ரோ Precision",
        "val_recall": "மேக்ரோ Recall",
        "val_cv_detail": "5-மடிப்பு மதிப்பெண்கள்: {scores} (std: ±{std:.2f}%)",
        "val_feat_heading": "காரணிகளின் முக்கியத்துவம்",
        "val_feat_col": "முக்கியத்துவம் (%)",
        "val_per_crop_heading": "ஒவ்வொரு பயிரின் Precision, Recall & F1",
        "val_col_crop": "பயிர்",
        "val_col_precision": "Precision (%)",
        "val_col_recall": "Recall (%)",
        "val_col_f1": "F1 (%)",
        "val_col_support": "சோதனை மாதிரிகள்",
        "val_errors_heading": "பிழைப் பகுப்பாய்வு (தவறாக கணிக்கப்பட்ட பயிர்கள்)",
        "val_no_errors": "சோதனைத் தரவில் எந்தப் பிழையும் இல்லை!",
        "val_col_actual": "உண்மையான பயிர்",
        "val_col_predicted": "கணிக்கப்பட்ட பயிர்",
        "val_col_count": "எண்ணிக்கை",
        "val_cm_expander": "முழு 22×22 Confusion Matrix பார்க்கவும்",
        "val_sanity_heading": "இந்திய பிராந்திய நடைமுறை சோதனைகள்",
        "val_sanity_summary": "{passed}/{total} பிராந்திய சோதனைகள் எதிர்பார்த்த பயிருடன் பொருந்தின.",
        "val_col_region": "பகுதி மற்றும் நிலை",
        "val_col_expected": "எதிர்பார்க்கப்படும் பயிர்",
        "val_col_conf": "நம்பகத்தன்மை (%)",
        "val_col_status": "நிலை",
        "val_status_pass": "✅ சரி",
        "val_status_review": "⚠️ பார்க்கவும்",
        "sanity_kerala": "கேரள கடற்கரை (அதிக மழை, ஈரப்பதம்)",
        "sanity_assam_wb": "அசாம் / மேற்கு வங்கம் (கனமழை, வண்டல் மண்)",
        "sanity_kashmir_hp": "காஷ்மீர் / இமாச்சலம் (குளிர் மலை, அதிக K/P)",
        "sanity_gujarat_mh": "குஜராத் / விதர்பா (கரிசல் மண், மிதமான மழை)",
        "sanity_rajasthan": "ராஜஸ்தான் (வறண்ட பகுதி, குறைந்த மழை)",
        "sanity_coorg_ka": "கூர்க் / சிக்மகளூர் (ஈரமான மலை, நல்ல மழை)",
        "val_limitations_heading": "நேர்மையான வரம்புகள்",
        "val_limitations_body": (
            "- இந்த மதிப்பெண்கள் `Crop_recommendation.csv` (2,200 மாதிரி, 22 பயிர்) மீதான "
            "செயல்திறனைக் காட்டுகின்றன; எல்லா வயல்களுக்கும் 100% உத்தரவாதம் இல்லை.\n"
            "- பிராந்திய NPK/pH மதிப்புகள் மதிப்பீடுகள் — துல்லிய ஆலோசனைக்கு **மண் வள அட்டை** பயன்படுத்தவும்.\n"
            "- இந்த மாதிரி **மாதாந்திர/பருவ மழை (20–300 மி.மீ)** மீது பயிற்சி அளிக்கப்பட்டுள்ளது."
        ),
    },
    "te": {
        "page_title": "పంట సిఫార్సు వ్యవస్థ",
        "title": "🌱 పంట సిఫార్సు వ్యవస్థ",
        "subtitle": (
            "అత్యంత అనుకూలమైన పంటలను సూచించడానికి Open-Meteo ప్రత్యక్ష వాతావరణ డేటా మరియు "
            "భారత ప్రాంతీయ నేల అంచనాలను మెషిన్ లెర్నింగ్‌తో కలిపాము."
        ),
        "sidebar_settings": "సెట్టింగులు",
        "select_language": "భాష",
        "weather_mode_label": "వాతావరణ డేటా విధానం",
        "weather_mode_live": "ప్రత్యక్ష వాతావరణం + 30 రోజుల వర్షపాతం",
        "weather_mode_avg": "30 రోజుల సగటు వాతావరణం",
        "sidebar_about": "మోడల్ & డేటా మూలాలు",
        "about_model": (
            "**మోడల్:** Random Forest Classifier ({n_trees} చెట్లు)\n\n"
            "**డేటాసెట్:** {crops} పంటల {rows} నమూనాలు (`Crop_recommendation.csv`)\n\n"
            "**టెస్ట్ ఖచ్చితత్వం:** {acc}\n\n"
            "**ప్రత్యక్ష వాతావరణం:** Open-Meteo API (ఉచితం, API కీ అవసరం లేదు)\n\n"
            "**నేల విలువలు:** ICAR ఆధారిత ప్రాంతీయ అంచనాలు "
            "(మీ సాయిల్ హెల్త్ కార్డ్ ద్వారా మార్చుకోవచ్చు)"
        ),
        "step_location": "1. ప్రాంతం మరియు ప్రత్యక్ష వాతావరణం",
        "location_mode": "ప్రాంతాన్ని ఎంచుకునే విధానం",
        "mode_state": "భారతీయ రాష్ట్రం / కేంద్రపాలిత ప్రాంతం",
        "mode_search": "నగరం / గ్రామం వెతకండి",
        "select_state": "రాష్ట్రం / కేంద్రపాలిత ప్రాంతం ఎంచుకోండి",
        "search_city_label": "భారతీయ నగరం, జిల్లా లేదా పట్టణం నమోదు చేయండి",
        "search_city_placeholder": "ఉదా: హైదరాబాద్, గుంటూరు, విజయవాడ, వరంగల్",
        "search_button": "వెతకండి",
        "select_match": "సరిపోలే ప్రాంతాన్ని ఎంచుకోండి",
        "no_location_found": "సరిపోలే భారతీయ ప్రాంతం కనబడలేదు. మరొక పేరు ప్రయత్నించండి.",
        "fetch_weather_btn": "ప్రత్యక్ష వాతావరణం పొందండి",
        "fetching_weather": "Open-Meteo నుండి ప్రత్యక్ష వాతావరణం పొందుతున్నాము...",
        "live_badge": "{location} ({lat:.2f}°N, {lon:.2f}°E) ప్రత్యక్ష డేటా • అప్‌డేట్: {time}",
        "fallback_warning": (
            "ప్రస్తుతం Open-Meteo తో కనెక్ట్ కాలేకపోయాము. {location} కు సాధారణ ప్రాంతీయ "
            "వాతావరణం చూపుతున్నాము. ఇంటర్నెట్ తనిఖీ చేయండి లేదా విలువలను మార్చండి."
        ),
        "weather_temp_now": "ఉష్ణోగ్రత (ఇప్పుడు)",
        "weather_hum_now": "తేమ (ఇప్పుడు)",
        "weather_rain_30d": "వర్షపాతం (గత 30 రోజులు)",
        "weather_wind": "గాలి వేగం",
        "weather_condition": "వాతావరణ స్థితి",
        "weather_applied_live": "ప్రత్యక్ష ఉష్ణోగ్రత, తేమ మరియు 30 రోజుల వర్షపాతం ఫారమ్‌లో నింపబడ్డాయి.",
        "weather_applied_avg": "30 రోజుల సగటు ఉష్ణోగ్రత, తేమ మరియు మొత్తం వర్షపాతం నింపబడ్డాయి.",
        "weather_dry_note": (
            "గమనిక: గత 30 రోజుల వర్షపాతం చాలా తక్కువ ({rain:.1f} మి.మీ). "
            "మోడల్ నెలవారీ/సీజనల్ వర్షపాతం (20–300 మి.మీ) పై శిక్షణ పొందింది. "
            "సాగునీటి లేదా వర్షాకాల ప్రణాళిక కోసం క్రింద వర్షపాతం విలువను మార్చండి."
        ),
        "weather_history_expander": "30 రోజుల వాతావరణ గ్రాఫ్ చూడండి (Open-Meteo)",
        "chart_daily_rain": "రోజువారీ వర్షపాతం (మి.మీ)",
        "chart_daily_temp": "రోజువారీ సగటు ఉష్ణోగ్రత (°C)",
        "step_soil": "2. నేల & వాతావరణ కొలతలు (మార్చుకోవచ్చు)",
        "select_soil_type": "నేల రకం (ప్రాంతీయ అంచనా)",
        "soil_note": (
            "ఎంచుకున్న నేల రకం ఆధారంగా విలువలు స్వయంచాలకంగా నింపబడ్డాయి. "
            "ఖచ్చితమైన సలహా కోసం మీ **సాయిల్ హెల్త్ కార్డ్** విలువలను ఉపయోగించండి."
        ),
        "label_n": "నత్రజని (N) [kg/ha]",
        "label_p": "భాస్వరం (P) [kg/ha]",
        "label_k": "పొటాషియం (K) [kg/ha]",
        "label_ph": "నేల pH",
        "label_temp": "ఉష్ణోగ్రత (°C)",
        "label_hum": "తేమ (%)",
        "label_rain": "వర్షపాతం (మి.మీ / నెల లేదా సీజన్)",
        "help_rain": "డేటాసెట్ పరిధి: 20–300 మి.మీ.",
        "submit_btn": "పంట సిఫార్సు చేయండి",
        "result_title": "సిఫార్సు చేసిన పంట: {crop}",
        "confidence_label": "{conf:.1f}% విశ్వసనీయత",
        "top_3_heading": "టాప్ 3 అనుకూలమైన పంటలు",
        "choice_label": "#{rank} ఎంపిక",
        "match_label": "{conf:.1f}% సరిపోలిక",
        "comparison_heading": "అనుకూలత పోలిక (టాప్ 5)",
        "chart_col_confidence": "విశ్వసనీయత (%)",
        "season_label": "సీజన్",
        "water_label": "నీటి అవసరం",
        "input_vs_ideal_expander": "మీ విలువలు vs సిఫార్సు చేసిన పంట సగటు విలువలు",
        "col_parameter": "ప్రమాణం",
        "col_yours": "మీ విలువ",
        "col_ideal": "డేటాసెట్ సగటు",
        "footer_note": (
            "డేటా మూలాలు: Open-Meteo API • నేల అంచనాలు ICAR ఆధారితమైనవి."
        ),
        "weather_clear": "నిర్మలమైన ఆకాశం",
        "weather_partly_cloudy": "పాక్షిక మేఘావృతం",
        "weather_fog": "పొగమంచు",
        "weather_drizzle": "చినుకులు",
        "weather_rain": "వర్షం",
        "weather_snow": "మంచు",
        "weather_thunderstorm": "ఉరుములతో కూడిన వర్షం",
        "weather_unknown": "అందుబాటులో లేదు",
        "season_kharif": "ఖరీఫ్ (వర్షాకాలం)",
        "season_rabi": "రబీ (చలికాలం)",
        "season_zaid": "జైద్ (వేసవి)",
        "season_perennial": "బహువార్షిక / సంవత్సరం పొడవునా",
        "water_low": "తక్కువ",
        "water_moderate": "మధ్యస్థం",
        "water_high": "ఎక్కువ",
        "soil_alluvial": "ఒండ్రు మట్టి",
        "soil_black": "నల్ల రేగడి మట్టి",
        "soil_red": "ఎరుపు & పసుపు మట్టి",
        "soil_laterite": "లాటరైట్ మట్టి",
        "soil_arid": "శుష్క / ఎడారి మట్టి",
        "soil_mountain": "పర్వత / అటవీ మట్టి",
        "soil_saline": "లవణ / క్షార మట్టి",
        "soil_peaty": "పీటీ / చిత్తడి నేల",
        "search_error": "ప్రాంతాన్ని వెతకలేకపోయాము. ఇంటర్నెట్ కనెక్షన్ తనిఖీ చేయండి.",
        "tab_recommend": "🌾 పంట సిఫార్సు",
        "tab_validate": "📊 మోడల్ పరీక్ష & రుజువు",
        "val_heading": "మోడల్ వ్యాలిడేషన్ మరియు ఖచ్చితత్వ రుజువు",
        "val_subtitle": (
            "టెస్ట్ డేటా (80/20 విభజన), 5-ఫోల్డ్ క్రాస్-వ్యాలిడేషన్ మరియు భారత "
            "వాస్తవ ప్రాంతీయ పరీక్షల ద్వారా మూల్యాంకనం."
        ),
        "val_dt_acc": "Decision Tree (టెస్ట్)",
        "val_rf_acc": "Random Forest (టెస్ట్)",
        "val_cv_acc": "5-ఫోల్డ్ CV ఖచ్చితత్వం",
        "val_f1_score": "మాక్రో F1-స్కోర్",
        "val_precision": "మాక్రో Precision",
        "val_recall": "మాక్రో Recall",
        "val_cv_detail": "5-ఫోల్డ్ స్కోర్లు: {scores} (std: ±{std:.2f}%)",
        "val_feat_heading": "ఫీచర్ ప్రాముఖ్యత (అంచనాను నడిపే కారకాలు)",
        "val_feat_col": "ప్రాముఖ్యత (%)",
        "val_per_crop_heading": "ప్రతి పంటకు Precision, Recall & F1",
        "val_col_crop": "పంట",
        "val_col_precision": "Precision (%)",
        "val_col_recall": "Recall (%)",
        "val_col_f1": "F1 (%)",
        "val_col_support": "టెస్ట్ నమూనాలు",
        "val_errors_heading": "తప్పుల విశ్లేషణ (తప్పుగా గుర్తించిన పంటలు)",
        "val_no_errors": "టెస్ట్ డేటాపై ఎలాంటి తప్పులు లేవు!",
        "val_col_actual": "అసలు పంట",
        "val_col_predicted": "అంచనా పంట",
        "val_col_count": "సంఖ్య",
        "val_cm_expander": "పూర్తి 22×22 Confusion Matrix చూడండి",
        "val_sanity_heading": "భారత వాస్తవ ప్రాంతీయ పరీక్షలు",
        "val_sanity_summary": "{passed}/{total} ప్రాంతీయ పరీక్షలు ఆశించిన పంటతో సరిపోలాయి.",
        "val_col_region": "ప్రాంతం మరియు పరిస్థితి",
        "val_col_expected": "ఆశించిన పంట",
        "val_col_conf": "విశ్వసనీయత (%)",
        "val_col_status": "స్థితి",
        "val_status_pass": "✅ పాస్",
        "val_status_review": "⚠️ సమీక్ష",
        "sanity_kerala": "కేరళ తీరం (ఎక్కువ వర్షం, తేమ వాతావరణం)",
        "sanity_assam_wb": "అస్సాం / పశ్చిమ బెంగాల్ (భారీ వర్షం, ఒండ్రు మట్టి)",
        "sanity_kashmir_hp": "కాశ్మీర్ / హిమాచల్ (చల్లని కొండలు, అధిక K/P)",
        "sanity_gujarat_mh": "గుజరాత్ / విదర్భ (నల్ల మట్టి, మధ్యస్థ వర్షం)",
        "sanity_rajasthan": "రాజస్థాన్ (శుష్క ప్రాంతం, తక్కువ వర్షం)",
        "sanity_coorg_ka": "కూర్గ్ / చిక్కమగళూరు (తేమ కొండలు, మంచి వర్షం)",
        "val_limitations_heading": "నిజాయితీ గల పరిమితులు",
        "val_limitations_body": (
            "- ఈ స్కోర్లు `Crop_recommendation.csv` (2,200 నమూనాలు, 22 పంటలు) పై పనితీరును "
            "చూపుతాయి; ప్రతి పొలానికి 100% హామీ కాదు.\n"
            "- ప్రాంతీయ NPK/pH విలువలు అంచనాలు — ఖచ్చితమైన సలహా కోసం **సాయిల్ హెల్త్ కార్డ్** వాడండి.\n"
            "- మోడల్ **నెలవారీ/సీజనల్ వర్షపాతం (20–300 మి.మీ)** పై శిక్షణ పొందింది."
        ),
    },
}

CROP_NAMES: Dict[str, Dict[str, str]] = {
    "apple": {
        "en": "Apple",
        "hi": "सेब",
        "kn": "ಸೇಬು",
        "gu": "સફરજન",
        "ta": "ஆப்பிள்",
        "te": "ఆపిల్",
    },
    "banana": {
        "en": "Banana",
        "hi": "केला",
        "kn": "ಬಾಳೆಹಣ್ಣು",
        "gu": "કેળાં",
        "ta": "வாழைப்பழம்",
        "te": "అరటి",
    },
    "blackgram": {
        "en": "Black Gram (Urad)",
        "hi": "उड़द",
        "kn": "ಉದ್ದಿನಬೇಳೆ",
        "gu": "અડદ",
        "ta": "உளுந்து",
        "te": "మినుములు",
    },
    "chickpea": {
        "en": "Chickpea (Chana)",
        "hi": "चना",
        "kn": "ಕಡಲೆ",
        "gu": "ચણા",
        "ta": "கொண்டைக்கடலை",
        "te": "శనగలు",
    },
    "coconut": {
        "en": "Coconut",
        "hi": "नारियल",
        "kn": "ತೆಂಗಿನಕಾಯಿ",
        "gu": "નાળિયેર",
        "ta": "தேங்காய்",
        "te": "కొబ్బరి",
    },
    "coffee": {
        "en": "Coffee",
        "hi": "कॉफी",
        "kn": "ಕಾಫಿ",
        "gu": "કોફી",
        "ta": "காபி",
        "te": "కాఫీ",
    },
    "cotton": {
        "en": "Cotton",
        "hi": "कपास",
        "kn": "ಹತ್ತಿ",
        "gu": "કપાસ",
        "ta": "பருத்தி",
        "te": "పత్తి",
    },
    "grapes": {
        "en": "Grapes",
        "hi": "अंगूर",
        "kn": "ದ್ರಾಕ್ಷಿ",
        "gu": "દ્રાક્ષ",
        "ta": "திராட்சை",
        "te": "ద్రాక్ష",
    },
    "jute": {
        "en": "Jute",
        "hi": "जूट (पटसन)",
        "kn": "ಸೆಣಬು",
        "gu": "શણ",
        "ta": "சணல்",
        "te": "జనపనార",
    },
    "kidneybeans": {
        "en": "Kidney Beans (Rajma)",
        "hi": "राजमा",
        "kn": "ರಾಜ್ಮಾ",
        "gu": "રાજમા",
        "ta": "ராஜ்மா",
        "te": "రాజ్మా",
    },
    "lentil": {
        "en": "Lentil (Masoor)",
        "hi": "मसूर",
        "kn": "ಮಸೂರ್ ದಾಲ್",
        "gu": "મસૂર",
        "ta": "மசூர் பருப்பு",
        "te": "మసూర్ పప్పు",
    },
    "maize": {
        "en": "Maize (Corn)",
        "hi": "मक्का",
        "kn": "ಮೆಕ್ಕೆಜೋಳ",
        "gu": "મકાઈ",
        "ta": "மக்காச்சோளம்",
        "te": "మొక్కజొన్న",
    },
    "mango": {
        "en": "Mango",
        "hi": "आम",
        "kn": "ಮಾವಿನಹಣ್ಣು",
        "gu": "કેરી",
        "ta": "மாம்பழம்",
        "te": "మామిడి",
    },
    "mothbeans": {
        "en": "Moth Beans",
        "hi": "मोठ",
        "kn": "ಮಡಿಕೆ ಕಾಳು",
        "gu": "મઠ",
        "ta": "மோத் பயறு",
        "te": "అలసందలు / మోత్",
    },
    "mungbean": {
        "en": "Mung Bean (Moong)",
        "hi": "मूंग",
        "kn": "ಹೆಸರುಕಾಳು",
        "gu": "મગ",
        "ta": "பாசிப்பயறு",
        "te": "పెసలు",
    },
    "muskmelon": {
        "en": "Muskmelon",
        "hi": "खरबूजा",
        "kn": "ಕರಬೂಜ",
        "gu": "ટેટી (શક્કરટેટી)",
        "ta": "முலாம்பழம்",
        "te": "ఖర్బూజా",
    },
    "orange": {
        "en": "Orange",
        "hi": "संतरा",
        "kn": "ಕಿತ್ತಳೆ",
        "gu": "નારંગી",
        "ta": "ஆரஞ்சு",
        "te": "నారింజ",
    },
    "papaya": {
        "en": "Papaya",
        "hi": "पपीता",
        "kn": "ಪಪ್ಪಾಯಿ",
        "gu": "પપૈયું",
        "ta": "பப்பாளி",
        "te": "బొప్పాయి",
    },
    "pigeonpeas": {
        "en": "Pigeon Peas (Arhar/Tur)",
        "hi": "अरहर (तूर)",
        "kn": "ತೊಗರಿಬೇಳೆ",
        "gu": "તુવેર",
        "ta": "துவரை",
        "te": "కందులు",
    },
    "pomegranate": {
        "en": "Pomegranate",
        "hi": "अनार",
        "kn": "ದಾಳಿಂಬೆ",
        "gu": "દાડમ",
        "ta": "மாதுளை",
        "te": "దానిమ్మ",
    },
    "rice": {
        "en": "Rice (Paddy)",
        "hi": "धान (चावल)",
        "kn": "ಭತ್ತ (ಅಕ್ಕಿ)",
        "gu": "ડાંગર (ચોખા)",
        "ta": "நெல் (அரிசி)",
        "te": "వరి (బియ్యం)",
    },
    "watermelon": {
        "en": "Watermelon",
        "hi": "तरबूज",
        "kn": "ಕಲ್ಲಂಗಡಿ",
        "gu": "તરબૂચ",
        "ta": "தர்பூசணி",
        "te": "పుచ్చకాయ",
    },
}


def t(key: str, lang: str = "en", **kwargs) -> str:
    """Return translated UI string with automatic English fallback."""
    lang_map = UI_TEXT.get(lang, UI_TEXT["en"])
    text = lang_map.get(key, UI_TEXT["en"].get(key, key))
    if kwargs:
        return text.format(**kwargs)
    return text


def crop_name(crop_key: str, lang: str = "en") -> str:
    """Return localized crop name (falls back to capitalized key)."""
    normalized = crop_key.strip().lower()
    entry = CROP_NAMES.get(normalized)
    if not entry:
        return crop_key.capitalize()
    return entry.get(lang, entry["en"])


def soil_name(soil_key: str, lang: str = "en") -> str:
    """Return localized soil group label."""
    return t(f"soil_{soil_key}", lang)
