import httpx
from config import settings

async def fetch_weather_from_api (city:str) -> dict:
    async with httpx.AsyncClient() as client:
        url = f"https://weather.visualcrossing.com/VisualCrossingWebServices/rest/services/timeline/{city}"
        api_key = settings.visual_crossing_api_key
        response = await client.get(url, params={"key": api_key})
        print (response.json())
    return response.json()