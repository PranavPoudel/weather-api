from fastapi import FastAPI
from config import settings
from models import WeatherResponse
app = FastAPI()

@app.get ("/health")
async def check_health():
    return {
        "status": "OK",
        "redis" : settings.redis_host
    }

@app.get ("/weather")
async def fetch_weather(city:str):
    weather_data = WeatherResponse(
        city= city,
        temperature= 22.4,
        condition= "Sunny",
        source= "hardcorded"
    )

    return weather_data