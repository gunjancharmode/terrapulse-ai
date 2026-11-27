
import httpx
from fastapi import HTTPException

from ..integrations.weather.open_meteo import fetch_current_weather


WEATHER_CODES = {
    0: "Clear sky",
    1: "Mainly clear",
    2: "Partly cloudy",
    3: "Overcast",
    45: "Fog",
    48: "Depositing rime fog",
    51: "Light drizzle",
    53: "Moderate drizzle",
    55: "Dense drizzle",
    61: "Slight rain",
    63: "Moderate rain",
    65: "Heavy rain",
    71: "Slight snow",
    73: "Moderate snow",
    75: "Heavy snow",
    80: "Rain showers",
    81: "Moderate rain showers",
    82: "Violent rain showers",
    95: "Thunderstorm",
    96: "Thunderstorm with hail",
    99: "Thunderstorm with heavy hail"
}


async def get_current_weather(latitude: float, longitude: float):

    try:
        data = await fetch_current_weather(latitude, longitude)

    except httpx.HTTPError as exc:
        raise HTTPException(
            status_code=502,
            detail="Weather provider is currently unavailable"
        ) from exc

    current = data.get("current")

    if not current:
        raise HTTPException(
            status_code=502,
            detail="Weather data was not returned by the provider"
        )

    weather_code = current["weather_code"]

    return {
        "latitude": data["latitude"],
        "longitude": data["longitude"],
        "elevation": data["elevation"],
        "timezone": data["timezone"],
        "time": current["time"],
        "temperature_c": current["temperature_2m"],
        "humidity_percent": current["relative_humidity_2m"],
        "precipitation_mm": current["precipitation"],
        "wind_speed_kmh": current["wind_speed_10m"],
        "weather_code": weather_code,
        "condition": WEATHER_CODES.get(weather_code, "Unknown"),
        "source": "Open-Meteo"
    }
