import httpx

BASE_URL = "https://api.open-meteo.com/v1/forecast"

async def fetch_current_weather(latitude: float, longitude: float):

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": (
            "temperature_2m,"
            "relative_humidity_2m,"
            "precipitation,"
            "weather_code,"
            "wind_speed_10m"
        ),
        "timezone": "auto"
    }

    async with httpx.AsyncClient(timeout=15.0) as client:
        response = await client.get(BASE_URL, params=params)
        response.raise_for_status()

        return response.json()


async def fetch_weather_forecast(latitude: float, longitude: float):

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "daily": (
            "weather_code,"
            "temperature_2m_max,"
            "temperature_2m_min,"
            "precipitation_sum,"
            "wind_speed_10m_max"
        ),
        "forecast_days": 7,
        "timezone": "auto"
    }

    async with httpx.AsyncClient(timeout=15.0) as client:
        response = await client.get(BASE_URL,params=params)
        response.raise_for_status()

        return response.json()

