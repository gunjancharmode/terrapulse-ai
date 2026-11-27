
from pydantic import BaseModel


class DailyForecast(BaseModel):
    date: str
    minimum_temperature_c: float
    maximum_temperature_c: float
    precipitation_mm: float
    maximum_wind_speed_kmh: float
    weather_code: int
    condition: str


class WeatherForecastResponse(BaseModel):
    latitude: float
    longitude: float
    timezone: str
    forecast: list[DailyForecast]
    source: str
