"""Regional soil nutrient baselines (ICAR-aligned estimates) and Indian state presets."""

from typing import Any, Dict, List

# Baseline N, P, K (kg/ha) and soil pH estimates for major Indian soil groups.
# Users should override these with exact Soil Health Card lab values whenever available.
SOIL_TYPES: Dict[str, Dict[str, Any]] = {
    "alluvial": {"N": 80, "P": 48, "K": 42, "ph": 6.8},
    "black": {"N": 65, "P": 44, "K": 48, "ph": 7.4},
    "red": {"N": 40, "P": 38, "K": 32, "ph": 6.2},
    "laterite": {"N": 35, "P": 24, "K": 28, "ph": 5.5},
    "arid": {"N": 22, "P": 35, "K": 38, "ph": 8.0},
    "mountain": {"N": 45, "P": 62, "K": 65, "ph": 5.9},
    "saline": {"N": 28, "P": 30, "K": 40, "ph": 8.4},
    "peaty": {"N": 75, "P": 45, "K": 38, "ph": 5.8},
}

# Indian States and Union Territories with a representative agricultural city,
# coordinates (for Open-Meteo live weather), dominant soil group, and offline climate fallback.
INDIAN_STATES: Dict[str, Dict[str, Any]] = {
    "Andhra Pradesh": {
        "city": "Guntur",
        "lat": 16.3067,
        "lon": 80.4365,
        "soil": "black",
        "fallback": {"temp": 29.0, "humidity": 72.0, "rainfall": 110.0},
    },
    "Arunachal Pradesh": {
        "city": "Itanagar",
        "lat": 27.0844,
        "lon": 93.6053,
        "soil": "mountain",
        "fallback": {"temp": 21.0, "humidity": 82.0, "rainfall": 190.0},
    },
    "Assam": {
        "city": "Guwahati",
        "lat": 26.1445,
        "lon": 91.7362,
        "soil": "alluvial",
        "fallback": {"temp": 25.5, "humidity": 83.0, "rainfall": 200.0},
    },
    "Bihar": {
        "city": "Patna",
        "lat": 25.5941,
        "lon": 85.1376,
        "soil": "alluvial",
        "fallback": {"temp": 26.5, "humidity": 74.0, "rainfall": 135.0},
    },
    "Chhattisgarh": {
        "city": "Raipur",
        "lat": 21.2514,
        "lon": 81.6296,
        "soil": "red",
        "fallback": {"temp": 27.5, "humidity": 68.0, "rainfall": 140.0},
    },
    "Delhi": {
        "city": "New Delhi",
        "lat": 28.6139,
        "lon": 77.2090,
        "soil": "alluvial",
        "fallback": {"temp": 26.0, "humidity": 58.0, "rainfall": 75.0},
    },
    "Goa": {
        "city": "Panaji",
        "lat": 15.4909,
        "lon": 73.8278,
        "soil": "laterite",
        "fallback": {"temp": 27.5, "humidity": 84.0, "rainfall": 220.0},
    },
    "Gujarat": {
        "city": "Ahmedabad",
        "lat": 23.0225,
        "lon": 72.5714,
        "soil": "black",
        "fallback": {"temp": 28.5, "humidity": 56.0, "rainfall": 82.0},
    },
    "Haryana": {
        "city": "Karnal",
        "lat": 29.6857,
        "lon": 76.9905,
        "soil": "alluvial",
        "fallback": {"temp": 25.0, "humidity": 62.0, "rainfall": 78.0},
    },
    "Himachal Pradesh": {
        "city": "Shimla",
        "lat": 31.1048,
        "lon": 77.1734,
        "soil": "mountain",
        "fallback": {"temp": 17.0, "humidity": 68.0, "rainfall": 115.0},
    },
    "Jammu & Kashmir": {
        "city": "Srinagar",
        "lat": 34.0837,
        "lon": 74.7973,
        "soil": "mountain",
        "fallback": {"temp": 16.0, "humidity": 65.0, "rainfall": 90.0},
    },
    "Jharkhand": {
        "city": "Ranchi",
        "lat": 23.3441,
        "lon": 85.3096,
        "soil": "red",
        "fallback": {"temp": 24.5, "humidity": 71.0, "rainfall": 145.0},
    },
    "Karnataka": {
        "city": "Bengaluru",
        "lat": 12.9716,
        "lon": 77.5946,
        "soil": "red",
        "fallback": {"temp": 24.5, "humidity": 70.0, "rainfall": 105.0},
    },
    "Kerala": {
        "city": "Thrissur",
        "lat": 10.5276,
        "lon": 76.2144,
        "soil": "laterite",
        "fallback": {"temp": 27.5, "humidity": 85.0, "rainfall": 225.0},
    },
    "Madhya Pradesh": {
        "city": "Indore",
        "lat": 22.7196,
        "lon": 75.8577,
        "soil": "black",
        "fallback": {"temp": 26.0, "humidity": 62.0, "rainfall": 98.0},
    },
    "Maharashtra": {
        "city": "Pune",
        "lat": 18.5204,
        "lon": 73.8567,
        "soil": "black",
        "fallback": {"temp": 25.5, "humidity": 66.0, "rainfall": 95.0},
    },
    "Manipur": {
        "city": "Imphal",
        "lat": 24.8170,
        "lon": 93.9368,
        "soil": "mountain",
        "fallback": {"temp": 21.5, "humidity": 78.0, "rainfall": 150.0},
    },
    "Meghalaya": {
        "city": "Shillong",
        "lat": 25.5788,
        "lon": 91.8933,
        "soil": "laterite",
        "fallback": {"temp": 18.5, "humidity": 84.0, "rainfall": 220.0},
    },
    "Mizoram": {
        "city": "Aizawl",
        "lat": 23.7271,
        "lon": 92.7176,
        "soil": "mountain",
        "fallback": {"temp": 21.0, "humidity": 80.0, "rainfall": 180.0},
    },
    "Nagaland": {
        "city": "Kohima",
        "lat": 25.6751,
        "lon": 94.1086,
        "soil": "mountain",
        "fallback": {"temp": 19.5, "humidity": 79.0, "rainfall": 165.0},
    },
    "Odisha": {
        "city": "Cuttack",
        "lat": 20.4625,
        "lon": 85.8828,
        "soil": "alluvial",
        "fallback": {"temp": 27.5, "humidity": 78.0, "rainfall": 175.0},
    },
    "Punjab": {
        "city": "Ludhiana",
        "lat": 30.9010,
        "lon": 75.8573,
        "soil": "alluvial",
        "fallback": {"temp": 24.5, "humidity": 65.0, "rainfall": 82.0},
    },
    "Rajasthan": {
        "city": "Jaipur",
        "lat": 26.9124,
        "lon": 75.7873,
        "soil": "arid",
        "fallback": {"temp": 28.0, "humidity": 46.0, "rainfall": 55.0},
    },
    "Sikkim": {
        "city": "Gangtok",
        "lat": 27.3389,
        "lon": 88.6065,
        "soil": "mountain",
        "fallback": {"temp": 16.5, "humidity": 82.0, "rainfall": 200.0},
    },
    "Tamil Nadu": {
        "city": "Coimbatore",
        "lat": 11.0168,
        "lon": 76.9558,
        "soil": "red",
        "fallback": {"temp": 27.5, "humidity": 72.0, "rainfall": 92.0},
    },
    "Telangana": {
        "city": "Hyderabad",
        "lat": 17.3850,
        "lon": 78.4867,
        "soil": "red",
        "fallback": {"temp": 27.0, "humidity": 63.0, "rainfall": 88.0},
    },
    "Tripura": {
        "city": "Agartala",
        "lat": 23.8315,
        "lon": 91.2868,
        "soil": "alluvial",
        "fallback": {"temp": 25.5, "humidity": 81.0, "rainfall": 190.0},
    },
    "Uttar Pradesh": {
        "city": "Lucknow",
        "lat": 26.8467,
        "lon": 80.9462,
        "soil": "alluvial",
        "fallback": {"temp": 26.0, "humidity": 67.0, "rainfall": 98.0},
    },
    "Uttarakhand": {
        "city": "Dehradun",
        "lat": 30.3165,
        "lon": 78.0322,
        "soil": "mountain",
        "fallback": {"temp": 21.5, "humidity": 72.0, "rainfall": 150.0},
    },
    "West Bengal": {
        "city": "Kolkata",
        "lat": 22.5726,
        "lon": 88.3639,
        "soil": "alluvial",
        "fallback": {"temp": 27.0, "humidity": 81.0, "rainfall": 180.0},
    },
}

# Practical crop metadata used to enrich recommendations.
# Season keys: "kharif", "rabi", "zaid", "perennial"
# Water keys: "low", "moderate", "high"
CROP_METADATA: Dict[str, Dict[str, str]] = {
    "apple": {"season": "perennial", "water": "moderate"},
    "banana": {"season": "perennial", "water": "high"},
    "blackgram": {"season": "kharif", "water": "low"},
    "chickpea": {"season": "rabi", "water": "low"},
    "coconut": {"season": "perennial", "water": "high"},
    "coffee": {"season": "perennial", "water": "high"},
    "cotton": {"season": "kharif", "water": "moderate"},
    "grapes": {"season": "perennial", "water": "moderate"},
    "jute": {"season": "kharif", "water": "high"},
    "kidneybeans": {"season": "kharif", "water": "moderate"},
    "lentil": {"season": "rabi", "water": "low"},
    "maize": {"season": "kharif", "water": "moderate"},
    "mango": {"season": "perennial", "water": "moderate"},
    "mothbeans": {"season": "kharif", "water": "low"},
    "mungbean": {"season": "zaid", "water": "low"},
    "muskmelon": {"season": "zaid", "water": "moderate"},
    "orange": {"season": "perennial", "water": "moderate"},
    "papaya": {"season": "perennial", "water": "moderate"},
    "pigeonpeas": {"season": "kharif", "water": "moderate"},
    "pomegranate": {"season": "perennial", "water": "low"},
    "rice": {"season": "kharif", "water": "high"},
    "watermelon": {"season": "zaid", "water": "moderate"},
}


def get_state_names() -> List[str]:
    return sorted(INDIAN_STATES.keys())


def get_soil_keys() -> List[str]:
    return list(SOIL_TYPES.keys())


def get_soil_preset(soil_key: str) -> Dict[str, Any]:
    return dict(SOIL_TYPES.get(soil_key, SOIL_TYPES["alluvial"]))


# Real-world Indian regional benchmark profiles for model sanity testing.
# Each profile represents a well-known Indian agricultural belt and its expected crop.
SANITY_TEST_CASES: List[Dict[str, Any]] = [
    {
        "region_key": "sanity_kerala",
        "expected_crop": "coconut",
        "inputs": {
            "N": 22,
            "P": 18,
            "K": 30,
            "temperature": 27.5,
            "humidity": 94.0,
            "ph": 6.0,
            "rainfall": 185.0,
        },
    },
    {
        "region_key": "sanity_assam_wb",
        "expected_crop": "rice",
        "inputs": {
            "N": 82,
            "P": 48,
            "K": 40,
            "temperature": 24.0,
            "humidity": 82.0,
            "ph": 6.4,
            "rainfall": 235.0,
        },
    },
    {
        "region_key": "sanity_kashmir_hp",
        "expected_crop": "apple",
        "inputs": {
            "N": 20,
            "P": 132,
            "K": 200,
            "temperature": 22.5,
            "humidity": 92.0,
            "ph": 5.9,
            "rainfall": 112.0,
        },
    },
    {
        "region_key": "sanity_gujarat_mh",
        "expected_crop": "cotton",
        "inputs": {
            "N": 118,
            "P": 46,
            "K": 20,
            "temperature": 24.2,
            "humidity": 80.0,
            "ph": 6.9,
            "rainfall": 80.0,
        },
    },
    {
        "region_key": "sanity_rajasthan",
        "expected_crop": "mothbeans",
        "inputs": {
            "N": 22,
            "P": 48,
            "K": 20,
            "temperature": 28.0,
            "humidity": 53.0,
            "ph": 7.4,
            "rainfall": 50.0,
        },
    },
    {
        "region_key": "sanity_coorg_ka",
        "expected_crop": "coffee",
        "inputs": {
            "N": 100,
            "P": 28,
            "K": 30,
            "temperature": 25.5,
            "humidity": 60.0,
            "ph": 6.6,
            "rainfall": 160.0,
        },
    },
]

