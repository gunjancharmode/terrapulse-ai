import httpx
from fastapi import HTTPException

from ..integrations.weather.open_meteo import fetch_weather_forecast
from .weather_service import WEATHER_CODES

async def get_weather_forecast(latitude: float, longitude: float):
    try:
        data = await fetch_weather_forecast(latitude,longitude)

    except httpx.HTTPError as exc:
        raise HTTPException(
            status_code=502,
            detail="weather provider is currently unavailable"
        ) from exc

    daily = data.get("daily")

    if not daily:
        raise HTTPException(
            status_code=502,
            detail= "Forecast data was not returned by the provider"
        )

    forecasts = []

    for index,date in enumerate(daily["time"]):
        weather_code = daily["weather_code"][index]

        forecasts.append({
            "date": date,
            "minimum_temperature_c": daily["temperature_2m_min"][index],
            "maximum_temperature_c": daily["temperature_2m_max"][index],
            "precipitation_mm": daily["precipitation_sum"][index],
            "maximum_wind_speed_kmh": daily["wind_speed_10m_max"][index],
            "weather_code": weather_code,
            "condition": WEATHER_CODES.get(weather_code, "Unknown")
        })

    return {
        "latitude": data["latitude"],
        "longitude": data["longitude"],
        "timezone": data["timezone"],
        "forecast": forecasts,
        "source": "Open-Meteo"
    }