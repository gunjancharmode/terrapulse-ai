from fastapi import APIRouter,Query

from ..services.weather_service import get_current_weather
from ..schemas.weather import CurrentWeatherResponse
from ..services.forecast_service import get_weather_forecast
from ..schemas.forecast import WeatherForecastResponse

router = APIRouter(prefix="/weather",tags=["Weather"])

@router.get("/current", response_model= CurrentWeatherResponse)
async def current_weather(
    latitude: float = Query(ge=-90, le=90),
    longitude: float = Query(ge=-180, le=180)
):
    return await get_current_weather(latitude,longitude)

@router.get("/forecast",response_model=WeatherForecastResponse)
async def weather_forecast(
    latitude: float = Query(ge=-90, le=90),
        longitude: float = Query(ge=-180, le=180)
):
    return await get_weather_forecast(latitude,longitude)
