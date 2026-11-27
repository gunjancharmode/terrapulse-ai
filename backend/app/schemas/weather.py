
from pydantic import BaseModel


class CurrentWeatherResponse(BaseModel):
    latitude: float
    longitude: float
    elevation: float
    timezone: str
    time: str

    temperature_c: float
    humidity_percent: float
    precipitation_mm: float
    wind_speed_kmh: float

    weather_code: int
    condition: str
    source: str
