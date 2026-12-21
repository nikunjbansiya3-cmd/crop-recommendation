"""Live weather and geocoding helpers powered by Open-Meteo (free, no API key)."""

from datetime import datetime
from typing import Any, Dict, List, Optional, Tuple

import requests

GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST_URL = "https://api.open-meteo.com/v1/forecast"
REQUEST_TIMEOUT_SECONDS = 10


class WeatherServiceError(Exception):
    """Raised when live weather or geocoding data cannot be fetched."""


def search_indian_locations(query: str, count: int = 8) -> List[Dict[str, Any]]:
    """Search Indian cities, districts, or towns using Open-Meteo Geocoding API."""
    cleaned = (query or "").strip()
    if len(cleaned) < 2:
        return []

    params = {
        "name": cleaned,
        "count": count,
        "language": "en",
        "format": "json",
        "countryCode": "IN",
    }

    try:
        response = requests.get(
            GEOCODING_URL, params=params, timeout=REQUEST_TIMEOUT_SECONDS
        )
        response.raise_for_status()
        payload = response.json()
    except requests.RequestException as exc:
        raise WeatherServiceError(f"Geocoding request failed: {exc}") from exc
    except ValueError as exc:
        raise WeatherServiceError("Invalid JSON received from geocoding API.") from exc

    results = payload.get("results") or []
    locations: List[Dict[str, Any]] = []
    for item in results:
        if item.get("country_code") and item.get("country_code") != "IN":
            continue
        name = item.get("name", "").strip()
        admin1 = item.get("admin1", "").strip()
        admin2 = item.get("admin2", "").strip()
        parts = [part for part in (name, admin2, admin1) if part]
        # Avoid duplicates like "Pune, Pune, Maharashtra"
        unique_parts: List[str] = []
        for part in parts:
            if part not in unique_parts:
                unique_parts.append(part)
        locations.append(
            {
                "name": name,
                "admin1": admin1,
                "admin2": admin2,
                "latitude": float(item["latitude"]),
                "longitude": float(item["longitude"]),
                "display": ", ".join(unique_parts),
            }
        )
    return locations


def _safe_mean(values: List[Optional[float]]) -> Optional[float]:
    valid = [float(v) for v in values if v is not None]
    if not valid:
        return None
    return sum(valid) / len(valid)


def get_weather_condition_key(weather_code: Optional[int]) -> str:
    """Map WMO weather interpretation codes to translation keys."""
    if weather_code is None:
        return "weather_unknown"
    code = int(weather_code)
    if code == 0:
        return "weather_clear"
    if code in (1, 2, 3):
        return "weather_partly_cloudy"
    if code in (45, 48):
        return "weather_fog"
    if code in (51, 53, 55, 56, 57):
        return "weather_drizzle"
    if code in (61, 63, 65, 66, 67, 80, 81, 82):
        return "weather_rain"
    if code in (71, 73, 75, 77, 85, 86):
        return "weather_snow"
    if code in (95, 96, 99):
        return "weather_thunderstorm"
    return "weather_unknown"


def fetch_weather_data(latitude: float, longitude: float) -> Dict[str, Any]:
    """Fetch current weather plus past 30 days daily climate summary from Open-Meteo."""
    params = {
        "latitude": round(float(latitude), 4),
        "longitude": round(float(longitude), 4),
        "current": (
            "temperature_2m,relative_humidity_2m,precipitation,"
            "weather_code,wind_speed_10m"
        ),
        "daily": (
            "temperature_2m_max,temperature_2m_min,"
            "relative_humidity_2m_mean,precipitation_sum"
        ),
        "past_days": 30,
        "forecast_days": 1,
        "timezone": "auto",
    }

    try:
        response = requests.get(
            FORECAST_URL, params=params, timeout=REQUEST_TIMEOUT_SECONDS
        )
        response.raise_for_status()
        payload = response.json()
    except requests.RequestException as exc:
        raise WeatherServiceError(f"Weather request failed: {exc}") from exc
    except ValueError as exc:
        raise WeatherServiceError("Invalid JSON received from weather API.") from exc

    current = payload.get("current") or {}
    daily = payload.get("daily") or {}

    if "temperature_2m" not in current or "relative_humidity_2m" not in current:
        raise WeatherServiceError("Incomplete current weather data received.")

    dates: List[str] = list(daily.get("time") or [])
    t_max_list: List[Optional[float]] = list(daily.get("temperature_2m_max") or [])
    t_min_list: List[Optional[float]] = list(daily.get("temperature_2m_min") or [])
    hum_list: List[Optional[float]] = list(daily.get("relative_humidity_2m_mean") or [])
    rain_list: List[Optional[float]] = list(daily.get("precipitation_sum") or [])

    # Exclude the last row if it represents today's partial forecast when computing 30 full past days
    slice_len = min(len(dates), len(rain_list))
    history_end = slice_len - 1 if slice_len > 30 else slice_len
    history_start = max(0, history_end - 30)

    daily_records: List[Dict[str, Any]] = []
    daily_means: List[Optional[float]] = []
    rain_30d_values: List[float] = []
    hum_30d_values: List[Optional[float]] = []

    for idx in range(history_start, history_end):
        t_max = t_max_list[idx] if idx < len(t_max_list) else None
        t_min = t_min_list[idx] if idx < len(t_min_list) else None
        hum = hum_list[idx] if idx < len(hum_list) else None
        rain = rain_list[idx] if idx < len(rain_list) else None

        mean_temp: Optional[float] = None
        if t_max is not None and t_min is not None:
            mean_temp = (float(t_max) + float(t_min)) / 2.0
        elif t_max is not None:
            mean_temp = float(t_max)
        elif t_min is not None:
            mean_temp = float(t_min)

        rain_val = float(rain) if rain is not None else 0.0
        daily_means.append(mean_temp)
        hum_30d_values.append(hum)
        rain_30d_values.append(max(0.0, rain_val))
        daily_records.append(
            {
                "date": dates[idx],
                "temp_avg": round(mean_temp, 1) if mean_temp is not None else None,
                "humidity_avg": round(float(hum), 1) if hum is not None else None,
                "rain_mm": round(max(0.0, rain_val), 2),
            }
        )

    current_temp = float(current["temperature_2m"])
    current_hum = float(current["relative_humidity_2m"])
    current_rain = float(current.get("precipitation") or 0.0)
    current_wind = float(current.get("wind_speed_10m") or 0.0)
    weather_code = current.get("weather_code")

    avg_temp = _safe_mean(daily_means)
    avg_hum = _safe_mean(hum_30d_values)
    rain_30d_mm = sum(rain_30d_values)

    fetched_time = current.get("time") or datetime.now().isoformat(timespec="minutes")

    return {
        "latitude": float(payload.get("latitude", latitude)),
        "longitude": float(payload.get("longitude", longitude)),
        "timezone": payload.get("timezone", "Asia/Kolkata"),
        "observed_at": fetched_time,
        "current_temp": round(current_temp, 1),
        "current_humidity": round(current_hum, 1),
        "current_rain_mm": round(current_rain, 1),
        "current_wind_kmh": round(current_wind, 1),
        "weather_code": int(weather_code) if weather_code is not None else None,
        "condition_key": get_weather_condition_key(weather_code),
        "rain_30d_mm": round(rain_30d_mm, 1),
        "temp_30d_avg": round(avg_temp, 1) if avg_temp is not None else round(current_temp, 1),
        "humidity_30d_avg": (
            round(avg_hum, 1) if avg_hum is not None else round(current_hum, 1)
        ),
        "history_days": len(daily_records),
        "daily_history": daily_records,
        "source": "live",
    }


def build_fallback_weather(
    temperature: float,
    humidity: float,
    rainfall: float,
    latitude: float,
    longitude: float,
) -> Dict[str, Any]:
    """Build a fallback weather payload when Open-Meteo is unreachable."""
    return {
        "latitude": float(latitude),
        "longitude": float(longitude),
        "timezone": "Asia/Kolkata",
        "observed_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "current_temp": round(float(temperature), 1),
        "current_humidity": round(float(humidity), 1),
        "current_rain_mm": 0.0,
        "current_wind_kmh": 0.0,
        "weather_code": None,
        "condition_key": "weather_unknown",
        "rain_30d_mm": round(float(rainfall), 1),
        "temp_30d_avg": round(float(temperature), 1),
        "humidity_30d_avg": round(float(humidity), 1),
        "history_days": 0,
        "daily_history": [],
        "source": "fallback",
    }


def clamp_model_weather(
    temperature: float, humidity: float, rainfall: float
) -> Tuple[float, float, float]:
    """Clamp weather inputs safely inside the Streamlit form's valid input bounds."""
    temp = max(0.0, min(55.0, float(temperature)))
    hum = max(0.0, min(100.0, float(humidity)))
    rain = max(0.0, min(500.0, float(rainfall)))
    return round(temp, 1), round(hum, 1), round(rain, 1)
