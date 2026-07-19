from fastapi import FastAPI , Query
from config import settings
from models import WeatherResponse
from service.weather_services import fetch_weather_from_api

app = FastAPI()

@app.get ("/health")
async def check_health():
    return {
        "status": "OK",
        "redis" : settings.redis_host
    }

@app.get ("/weather", response_model= WeatherResponse)
async def fetch_weather(city:str = Query(..., min_length=2, max_length=100, description="city name or code")):
    weather_data = await fetch_weather_from_api(city)

    return weather_data
