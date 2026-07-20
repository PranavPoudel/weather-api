import httpx
from fastapi import HTTPException, status
from config import settings
from service.cache_service import get_cached_weather, set_cached_weather
import logging
logger = logging.getLogger(__name__)

async def fetch_weather_from_api (city:str) -> dict:
        #checking cache
        cached_weather =await get_cached_weather(city) 
        if cached_weather:
            logger.info("cache hit for city: {}",city)
            return cached_weather
        logger.info("cache miss for city : {}",city)
        url = f"https://weather.visualcrossing.com/VisualCrossingWebServices/rest/services/timeline/{city}"
        try:
            async with httpx.AsyncClient() as client:
                api_key = settings.visual_crossing_api_key
                response = await client.get(url, params={"key": api_key})
                response.raise_for_status()

                data = response.json()

        except httpx.HTTPStatusError as e:
            if e.response.status_code == 401:
                logger.error("Wrong api key")
                raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Wrong API Key")
            elif e.response.status_code == 404:
                logger.error("no city:{} with such name found",city)
                raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="City not found")
            else:
                logger.error("Bad-gateway 502: Network error")
                raise HTTPException(status_code=status.HTTP_502_BAD_GATEWAY, detail="Network Error")
        
        except httpx.RequestError as e:
            logger.error("Can't connect to service")
            raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail="External network issues")
        
        except Exception as e:
            logger.error("Fatal error occured")
            raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="unexpected error occurred")
        

        current = data.get("currentConditions", {})
    
        weather_data = {
        "city": city,
        "temperature": current.get("temp"),
        "condition": current.get("conditions"),
        "source": "visual_crossing"
    }
    
        await set_cached_weather(city, weather_data)
        logger.info("cache set for city {}",city)

        return weather_data

