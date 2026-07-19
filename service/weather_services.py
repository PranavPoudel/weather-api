import httpx
from config import settings
from service.cache_service import get_cached_weather,set_cached_weather


async def fetch_weather_from_api (city:str) -> dict:
    async with httpx.AsyncClient() as client:
        #checking cache
        cached_weather =await get_cached_weather(city) 
        if cached_weather:
            return cached_weather
        else:
            url = f"https://weather.visualcrossing.com/VisualCrossingWebServices/rest/services/timeline/{city}"
            api_key = settings.visual_crossing_api_key
            response = await client.get(url, params={"key": api_key})
            data = response.json()
        current = data.get("currentConditions",{})
        temp = current.get("temp")
        condition = current.get("conditions")
        set_cached_weather(city,{   "city": city,
                                    "temperature": temp,
                                    "condition" : condition,
                                    "source" : "visual_Crossing"})
    return {
        "city": city,
        "temperature": temp,
        "condition" : condition,
        "source" : "visual_Crossing"
    }

