import httpx
from fastapi import HTTPException, status
from config import settings
from service.cache_service import get_cached_weather, set_cached_weather


async def fetch_weather_from_api (city:str) -> dict:
        #checking cache
        cached_weather =await get_cached_weather(city) 
        if cached_weather:
            return cached_weather
        url = f"https://weather.visualcrossing.com/VisualCrossingWebServices/rest/services/timeline/{city}"
        try:
            async with httpx.AsyncClient() as client:
                api_key = settings.visual_crossing_api_key
                response = await client.get(url, params={"key": api_key})
                response.raise_for_status()

                data = response.json()

        except httpx.HTTPStatusError as e:
            if e.response.status_code == 401:
                raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Wrong API Key")
            elif e.response.status_code == 404:
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="City not found")
            else:
                raise HTTPException(status_code=status.HTTP_502_BAD_GATEWAY, detail="Network Error")
        
        except httpx.RequestError as e:
            raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail="External network issues")
        
        except Exception as e:
                raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="unexpected error occurred")
        

        current = data.get("currentConditions", {})
    
        weather_data = {
        "city": city,
        "temperature": current.get("temp"),
        "condition": current.get("conditions"),
        "source": "visual_crossing"
    }
    
        await set_cached_weather(city, weather_data)
        return weather_data

