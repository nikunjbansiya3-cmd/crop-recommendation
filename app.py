import json
import os
from typing import Any, Dict, Tuple

import joblib
import numpy as np
import pandas as pd
import streamlit as st
from sklearn.ensemble import RandomForestClassifier

from model_eval import FEATURES, evaluate_models, run_sanity_tests
from soil_data import (
    CROP_METADATA,
    INDIAN_STATES,
    get_soil_keys,
    get_soil_preset,
    get_state_names,
)
from ui import hero, inject_css, ranking, result_card, tiles
from translations import LANGUAGES, crop_name, soil_name, t
from weather_service import (
    WeatherServiceError,
    build_fallback_weather,
    clamp_model_weather,
    fetch_weather_data,
    search_indian_locations,
)

DATASET_PATH = "Crop_recommendation.csv"
MODEL_PATH = "crop_model.joblib"
METRICS_PATH = "model_metrics.json"
DEFAULT_STATE = "Maharashtra"

initial_lang = st.session_state.get("lang", "en")
st.set_page_config(
    page_title=t("page_title", initial_lang),
    page_icon="🌱",
    layout="centered",
    initial_sidebar_state="collapsed",
)


inject_css()


@st.cache_data
def load_dataset() -> pd.DataFrame:
    return pd.read_csv(DATASET_PATH)


@st.cache_data
def compute_crop_averages() -> Dict[str, Dict[str, float]]:
    df = load_dataset()
    means = df.groupby("label")[FEATURES].mean().round(1)
    return {crop: row.to_dict() for crop, row in means.iterrows()}


@st.cache_resource
def load_model_and_metrics() -> Tuple[RandomForestClassifier, Dict[str, Any]]:
    df = load_dataset()
    X = df[FEATURES]
    y = df["label"]

    metrics: Dict[str, Any] = {}
    if os.path.exists(METRICS_PATH):
        try:
            with open(METRICS_PATH, "r", encoding="utf-8") as f:
                metrics = json.load(f)
        except (OSError, ValueError):
            metrics = {}

    model: RandomForestClassifier
    if os.path.exists(MODEL_PATH):
        try:
            model = joblib.load(MODEL_PATH)
        except Exception:
            model = RandomForestClassifier(n_estimators=100, random_state=42)
            model.fit(X, y)
    else:
        model = RandomForestClassifier(n_estimators=100, random_state=42)
        model.fit(X, y)
        try:
            joblib.dump(model, MODEL_PATH)
        except OSError:
            pass

    if "cv_mean" not in metrics or "confusion_matrix" not in metrics:
        metrics = evaluate_models(df)
        try:
            with open(METRICS_PATH, "w", encoding="utf-8") as f:
                json.dump(metrics, f, indent=2)
        except OSError:
            pass

    return model, metrics


@st.cache_data(ttl=900, show_spinner=False)
def cached_fetch_weather(latitude: float, longitude: float) -> Dict[str, Any]:
    return fetch_weather_data(latitude, longitude)


@st.cache_data(ttl=3600, show_spinner=False)
def cached_search_locations(query: str) -> list:
    return search_indian_locations(query, count=8)


def apply_soil_to_state(soil_key: str) -> None:
    preset = get_soil_preset(soil_key)
    st.session_state["input_n"] = int(preset["N"])
    st.session_state["input_p"] = int(preset["P"])
    st.session_state["input_k"] = int(preset["K"])
    st.session_state["input_ph"] = float(preset["ph"])


def apply_weather_to_state(weather: Dict[str, Any], weather_mode: str) -> None:
    if weather_mode == "avg":
        temp, hum, rain = clamp_model_weather(
            weather["temp_30d_avg"],
            weather["humidity_30d_avg"],
            weather["rain_30d_mm"],
        )
    else:
        temp, hum, rain = clamp_model_weather(
            weather["current_temp"],
            weather["current_humidity"],
            weather["rain_30d_mm"],
        )
    st.session_state["input_temp"] = float(temp)
    st.session_state["input_hum"] = float(hum)
    st.session_state["input_rain"] = float(rain)


def fetch_or_fallback(
    lat: float,
    lon: float,
    label: str,
    fallback_cfg: Dict[str, float],
    weather_mode: str,
) -> Dict[str, Any]:
    try:
        weather = cached_fetch_weather(lat, lon)
    except WeatherServiceError:
        weather = build_fallback_weather(
            temperature=fallback_cfg["temp"],
            humidity=fallback_cfg["humidity"],
            rainfall=fallback_cfg["rainfall"],
            latitude=lat,
            longitude=lon,
        )
    st.session_state["weather_data"] = weather
    st.session_state["weather_location_label"] = label
    apply_weather_to_state(weather, weather_mode)
    return weather


def init_session_state() -> None:
    if "lang" not in st.session_state:
        st.session_state["lang"] = "en"
    if "selected_state" not in st.session_state:
        st.session_state["selected_state"] = DEFAULT_STATE
    if "last_state" not in st.session_state:
        st.session_state["last_state"] = DEFAULT_STATE
    if "soil_type" not in st.session_state:
        st.session_state["soil_type"] = INDIAN_STATES[DEFAULT_STATE]["soil"]
    if "last_soil_type" not in st.session_state:
        st.session_state["last_soil_type"] = st.session_state["soil_type"]
    if "weather_mode" not in st.session_state:
        st.session_state["weather_mode"] = "live"
    if "last_weather_mode" not in st.session_state:
        st.session_state["last_weather_mode"] = "live"
    if "input_n" not in st.session_state:
        apply_soil_to_state(st.session_state["soil_type"])
    if "search_results" not in st.session_state:
        st.session_state["search_results"] = []
    if "last_target_coords" not in st.session_state:
        st.session_state["last_target_coords"] = None
    if "weather_data" not in st.session_state:
        state_cfg = INDIAN_STATES[DEFAULT_STATE]
        with st.spinner(t("fetching_weather", st.session_state["lang"])):
            fetch_or_fallback(
                state_cfg["lat"],
                state_cfg["lon"],
                f"{state_cfg['city']}, {DEFAULT_STATE}",
                state_cfg["fallback"],
                st.session_state["weather_mode"],
            )
        st.session_state["last_target_coords"] = (
            state_cfg["lat"],
            state_cfg["lon"],
        )


init_session_state()
model, metrics = load_model_and_metrics()
crop_averages = compute_crop_averages()

with st.sidebar:
    st.subheader(t("sidebar_about", st.session_state["lang"]))
    acc_value = metrics.get("random_forest_accuracy")
    st.markdown(
        t(
            "about_model",
            st.session_state["lang"],
            n_trees=metrics.get("n_estimators", 100),
            rows=metrics.get("rows", 2200),
            crops=metrics.get("num_crops", 22),
            acc=f"{acc_value:.2f}%" if acc_value is not None else "N/A",
        )
    )

# --- Header: title and language (visible on phones) ---
_, lang_col = st.columns([2, 1])
with lang_col:
    lang = st.selectbox(
        t("select_language", st.session_state["lang"]),
        options=list(LANGUAGES.keys()),
        format_func=lambda code: LANGUAGES[code],
        key="lang",
    )
hero(t("title", lang).replace("🌱", "").strip(), t("subtitle", lang))

tab_recommend, tab_validate = st.tabs(
    [t("tab_recommend", lang), t("tab_validate", lang)]
)

with tab_recommend:
    with st.container(key="card_location"):
        # --- Step 1: Location & Live Weather ---
        st.subheader(t("step_location", lang))

        location_mode = st.radio(
            t("location_mode", lang),
            options=["state", "search"],
            format_func=lambda m: (
                t("mode_state", lang) if m == "state" else t("mode_search", lang)
            ),
            horizontal=True,
            key="location_mode",
        )

        weather_mode = st.radio(
            t("weather_mode_label", lang),
            options=["live", "avg"],
            format_func=lambda m: t(f"weather_mode_{m}", lang),
            horizontal=True,
            key="weather_mode",
        )
        if weather_mode != st.session_state["last_weather_mode"]:
            st.session_state["last_weather_mode"] = weather_mode
            if st.session_state.get("weather_data"):
                apply_weather_to_state(st.session_state["weather_data"], weather_mode)

        target_lat: float
        target_lon: float
        target_label: str
        target_fallback: Dict[str, float] = INDIAN_STATES[st.session_state["selected_state"]]["fallback"]
        ready_to_fetch = True

        if location_mode == "state":
            state_names = get_state_names()
            selected_state = st.selectbox(
                t("select_state", lang),
                options=state_names,
                key="selected_state",
            )
            state_cfg = INDIAN_STATES[selected_state]
            target_lat = state_cfg["lat"]
            target_lon = state_cfg["lon"]
            target_label = f"{state_cfg['city']}, {selected_state}"
            target_fallback = state_cfg["fallback"]

            if selected_state != st.session_state["last_state"]:
                st.session_state["last_state"] = selected_state
                new_soil = state_cfg["soil"]
                st.session_state["soil_type"] = new_soil
                st.session_state["last_soil_type"] = new_soil
                apply_soil_to_state(new_soil)
                with st.spinner(t("fetching_weather", lang)):
                    fetch_or_fallback(
                        target_lat, target_lon, target_label, target_fallback, weather_mode
                    )
                st.session_state["last_target_coords"] = (target_lat, target_lon)
        else:
            search_col, btn_col = st.columns([4, 1])
            with search_col:
                query = st.text_input(
                    t("search_city_label", lang),
                    placeholder=t("search_city_placeholder", lang),
                    key="city_search_query",
                )
            with btn_col:
                st.write("")
                st.write("")
                do_search = st.button(t("search_button", lang), use_container_width=True)

            if do_search and query.strip():
                try:
                    matches = cached_search_locations(query.strip())
                    st.session_state["search_results"] = matches
                    if not matches:
                        st.warning(t("no_location_found", lang))
                except WeatherServiceError:
                    st.session_state["search_results"] = []
                    st.error(t("search_error", lang))

            results = st.session_state.get("search_results", [])
            if results:
                selected_idx = st.selectbox(
                    t("select_match", lang),
                    options=list(range(len(results))),
                    format_func=lambda idx: results[idx]["display"],
                    key="selected_search_idx",
                )
                chosen = results[selected_idx]
                target_lat = chosen["latitude"]
                target_lon = chosen["longitude"]
                target_label = chosen["display"]
                admin1 = chosen.get("admin1", "")
                if admin1 in INDIAN_STATES:
                    target_fallback = INDIAN_STATES[admin1]["fallback"]
                coords = (target_lat, target_lon)
                if coords != st.session_state.get("last_target_coords"):
                    with st.spinner(t("fetching_weather", lang)):
                        fetch_or_fallback(
                            target_lat, target_lon, target_label, target_fallback, weather_mode
                        )
                    st.session_state["last_target_coords"] = coords
            else:
                ready_to_fetch = False
                state_cfg = INDIAN_STATES[st.session_state["selected_state"]]
                target_lat = state_cfg["lat"]
                target_lon = state_cfg["lon"]
                target_label = f"{state_cfg['city']}, {st.session_state['selected_state']}"

        if st.button(
            "🔄 " + t("fetch_weather_btn", lang),
            disabled=not ready_to_fetch,
            use_container_width=False,
        ):
            cached_fetch_weather.clear()
            with st.spinner(t("fetching_weather", lang)):
                fetch_or_fallback(
                    target_lat, target_lon, target_label, target_fallback, weather_mode
                )
            st.session_state["last_target_coords"] = (target_lat, target_lon)

        # Display fetched weather metrics
        weather = st.session_state.get("weather_data")
        weather_label = st.session_state.get("weather_location_label", target_label)

        if weather:
            if weather.get("source") == "live":
                st.caption(
                    t(
                        "live_badge",
                        lang,
                        location=weather_label,
                        lat=weather["latitude"],
                        lon=weather["longitude"],
                        time=weather["observed_at"],
                    )
                )
            else:
                st.warning(t("fallback_warning", lang, location=weather_label))

            tiles([
                ("🌡️", t("weather_temp_now", lang), f"{weather['current_temp']:.1f} °C"),
                ("💧", t("weather_hum_now", lang), f"{weather['current_humidity']:.0f}%"),
                ("🌧️", t("weather_rain_30d", lang), f"{weather['rain_30d_mm']:.1f} mm"),
                ("⛅", t("weather_condition", lang), t(weather.get("condition_key", "weather_unknown"), lang)),
            ])

            if weather_mode == "avg":
                st.caption(t("weather_applied_avg", lang))
            else:
                st.caption(t("weather_applied_live", lang))

            if weather.get("source") == "live" and weather.get("rain_30d_mm", 0.0) < 20.0:
                st.info(t("weather_dry_note", lang, rain=weather["rain_30d_mm"]))

            daily_history = weather.get("daily_history") or []
            if daily_history:
                with st.expander(t("weather_history_expander", lang), expanded=False):
                    hist_df = pd.DataFrame(daily_history).set_index("date")
                    c_left, c_right = st.columns(2)
                    with c_left:
                        st.caption(t("chart_daily_rain", lang))
                        st.bar_chart(hist_df[["rain_mm"]])
                    with c_right:
                        st.caption(t("chart_daily_temp", lang))
                        st.line_chart(hist_df[["temp_avg"]])

    with st.container(key="card_soil"):
        # --- Step 2: Soil & Climate Parameters (Editable) ---
        st.subheader(t("step_soil", lang))

        soil_keys = get_soil_keys()
        selected_soil = st.selectbox(
            t("select_soil_type", lang),
            options=soil_keys,
            format_func=lambda k: soil_name(k, lang),
            key="soil_type",
        )

        if selected_soil != st.session_state["last_soil_type"]:
            st.session_state["last_soil_type"] = selected_soil
            apply_soil_to_state(selected_soil)

        st.caption(t("soil_note", lang))

        with st.form("crop_form"):
            col1, col2, col3 = st.columns(3)

            with col1:
                nitrogen = st.number_input(
                    t("label_n", lang), min_value=0, max_value=200, key="input_n"
                )
            with col2:
                phosphorus = st.number_input(
                    t("label_p", lang), min_value=0, max_value=200, key="input_p"
                )
            with col3:
                potassium = st.number_input(
                    t("label_k", lang), min_value=0, max_value=250, key="input_k"
                )
            col4, col5 = st.columns(2)
            with col4:
                ph = st.number_input(
                    t("label_ph", lang),
                    min_value=0.0,
                    max_value=14.0,
                    step=0.1,
                    key="input_ph",
                )

                temperature = st.number_input(
                    t("label_temp", lang),
                    min_value=0.0,
                    max_value=55.0,
                    step=0.5,
                    key="input_temp",
                )
            with col5:
                humidity = st.number_input(
                    t("label_hum", lang),
                    min_value=0.0,
                    max_value=100.0,
                    step=1.0,
                    key="input_hum",
                )
                rainfall = st.number_input(
                    t("label_rain", lang),
                    min_value=0.0,
                    max_value=500.0,
                    step=5.0,
                    help=t("help_rain", lang),
                    key="input_rain",
                )

            submitted = st.form_submit_button(
                t("submit_btn", lang), type="primary", use_container_width=True
            )

    # --- Step 3: Recommendations ---
    if submitted:
        input_data = pd.DataFrame(
            [[nitrogen, phosphorus, potassium, temperature, humidity, ph, rainfall]],
            columns=FEATURES,
        )

        probabilities = model.predict_proba(input_data)[0]
        classes = model.classes_

        top_indices = np.argsort(probabilities)[::-1]
        top_3 = [(classes[i], float(probabilities[i]) * 100.0) for i in top_indices[:3]]

        best_crop_key, best_conf = top_3[0]
        best_crop_label = crop_name(best_crop_key, lang)
        meta = CROP_METADATA.get(best_crop_key.lower(), {})

        facts = []
        if meta:
            facts = [
                (t("season_label", lang), t(f"season_{meta.get('season', 'kharif')}", lang)),
                (t("water_label", lang), t(f"water_{meta.get('water', 'moderate')}", lang)),
            ]
        result_card(
            t("result_title", lang, crop=best_crop_label),
            t("confidence_label", lang, conf=best_conf),
            facts,
            best_crop_key.lower(),
        )
        st.subheader(t("top_3_heading", lang))
        ranking([(key.lower(), crop_name(key, lang), conf) for key, conf in top_3])

        st.subheader(t("comparison_heading", lang))
        conf_col_name = t("chart_col_confidence", lang)
        top_5_df = pd.DataFrame(
            {
                "Crop": [crop_name(classes[i], lang) for i in top_indices[:5]],
                conf_col_name: [
                    round(float(probabilities[i]) * 100.0, 2) for i in top_indices[:5]
                ],
            }
        ).set_index("Crop")
        st.bar_chart(top_5_df)

        ideal = crop_averages.get(best_crop_key)
        if ideal:
            with st.expander(t("input_vs_ideal_expander", lang), expanded=False):
                param_labels = [
                    t("label_n", lang),
                    t("label_p", lang),
                    t("label_k", lang),
                    t("label_temp", lang),
                    t("label_hum", lang),
                    t("label_ph", lang),
                    t("label_rain", lang),
                ]
                your_values = [
                    round(float(nitrogen), 1),
                    round(float(phosphorus), 1),
                    round(float(potassium), 1),
                    round(float(temperature), 1),
                    round(float(humidity), 1),
                    round(float(ph), 1),
                    round(float(rainfall), 1),
                ]
                ideal_values = [ideal[feat] for feat in FEATURES]
                comp_df = pd.DataFrame(
                    {
                        t("col_parameter", lang): param_labels,
                        t("col_yours", lang): your_values,
                        t("col_ideal", lang): ideal_values,
                    }
                )
                st.dataframe(comp_df, use_container_width=True, hide_index=True)

with tab_validate:
    st.subheader(t("val_heading", lang))
    st.write(t("val_subtitle", lang))

    m1, m2, m3, m4 = st.columns(4)
    m1.metric(
        t("val_dt_acc", lang),
        f"{metrics.get('decision_tree_accuracy', 0.0):.2f}%",
    )
    m2.metric(
        t("val_rf_acc", lang),
        f"{metrics.get('random_forest_accuracy', 0.0):.2f}%",
    )
    m3.metric(
        t("val_cv_acc", lang),
        f"{metrics.get('cv_mean', 0.0):.2f}%",
    )
    m4.metric(
        t("val_f1_score", lang),
        f"{metrics.get('macro_f1', 0.0):.2f}%",
    )

    p_col, r_col = st.columns(2)
    p_col.metric(t("val_precision", lang), f"{metrics.get('macro_precision', 0.0):.2f}%")
    r_col.metric(t("val_recall", lang), f"{metrics.get('macro_recall', 0.0):.2f}%")

    cv_scores = metrics.get("cv_scores") or []
    if cv_scores:
        scores_str = ", ".join(f"{s:.2f}%" for s in cv_scores)
        st.caption(
            t("val_cv_detail", lang, scores=scores_str, std=metrics.get("cv_std", 0.0))
        )

    st.divider()

    # Feature importance
    st.subheader(t("val_feat_heading", lang))
    feat_imp = metrics.get("feature_importance") or {}
    if feat_imp:
        feat_label_map = {
            "N": t("label_n", lang),
            "P": t("label_p", lang),
            "K": t("label_k", lang),
            "temperature": t("label_temp", lang),
            "humidity": t("label_hum", lang),
            "ph": t("label_ph", lang),
            "rainfall": t("label_rain", lang),
        }
        imp_col = t("val_feat_col", lang)
        imp_df = (
            pd.DataFrame(
                [
                    {"Feature": feat_label_map.get(k, k), imp_col: v}
                    for k, v in feat_imp.items()
                ]
            )
            .sort_values(by=imp_col, ascending=False)
            .set_index("Feature")
        )
        st.bar_chart(imp_df)

    # Real-world sanity checks run live against the loaded model
    st.subheader(t("val_sanity_heading", lang))
    sanity_results = run_sanity_tests(model)
    passed_count = sum(1 for item in sanity_results if item["passed"])
    if passed_count == len(sanity_results):
        st.success(
            t("val_sanity_summary", lang, passed=passed_count, total=len(sanity_results))
        )
    else:
        st.info(
            t("val_sanity_summary", lang, passed=passed_count, total=len(sanity_results))
        )

    sanity_df = pd.DataFrame(
        [
            {
                t("val_col_region", lang): t(item["region_key"], lang),
                t("val_col_expected", lang): crop_name(item["expected"], lang),
                t("val_col_predicted", lang): crop_name(item["predicted"], lang),
                t("val_col_conf", lang): item["confidence"],
                t("val_col_status", lang): (
                    t("val_status_pass", lang)
                    if item["passed"]
                    else t("val_status_review", lang)
                ),
            }
            for item in sanity_results
        ]
    )
    st.dataframe(sanity_df, use_container_width=True, hide_index=True)

    st.divider()

    # Per-crop metrics & error analysis
    st.subheader(t("val_per_crop_heading", lang))
    per_crop_rows = metrics.get("per_crop_metrics") or []
    if per_crop_rows:
        pc_df = pd.DataFrame(
            [
                {
                    t("val_col_crop", lang): crop_name(row["crop"], lang),
                    t("val_col_precision", lang): row["precision"],
                    t("val_col_recall", lang): row["recall"],
                    t("val_col_f1", lang): row["f1"],
                    t("val_col_support", lang): row["support"],
                }
                for row in per_crop_rows
            ]
        )
        st.dataframe(pc_df, use_container_width=True, hide_index=True)

    st.subheader(t("val_errors_heading", lang))
    mis = metrics.get("misclassifications") or []
    if not mis:
        st.success(t("val_no_errors", lang))
    else:
        err_df = pd.DataFrame(
            [
                {
                    t("val_col_actual", lang): crop_name(item["actual"], lang),
                    t("val_col_predicted", lang): crop_name(item["predicted"], lang),
                    t("val_col_count", lang): item["count"],
                }
                for item in mis
            ]
        )
        st.dataframe(err_df, use_container_width=True, hide_index=True)

    cm_matrix = metrics.get("confusion_matrix") or []
    cm_labels = metrics.get("labels") or []
    if cm_matrix and cm_labels:
        with st.expander(t("val_cm_expander", lang), expanded=False):
            display_labels = [crop_name(c, lang) for c in cm_labels]
            cm_df = pd.DataFrame(cm_matrix, index=display_labels, columns=display_labels)
            st.dataframe(cm_df, use_container_width=True)

    st.warning(
        f"**{t('val_limitations_heading', lang)}**\n\n"
        f"{t('val_limitations_body', lang)}"
    )

st.divider()
st.caption(t("footer_note", lang))
