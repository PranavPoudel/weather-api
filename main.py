from contextlib import asynccontextmanager
from fastapi import FastAPI, Query, Request, HTTPException, Depends
from fastapi.responses import JSONResponse
from redis.asyncio import Redis
from config import settings
from models import WeatherResponse
from service.weather_services import fetch_weather_from_api
from service.cache_service import check_redis_health

redis_client = Redis.from_url(settings.redis_host, decode_responses=True)

@asynccontextmanager
async def lifespan(app: FastAPI):
    yield  # Server runs here
    await redis_client.close() # Clean shutdown

app = FastAPI(lifespan=lifespan)

async def rate_limiter(request: Request):
    client_ip = request.client.host
    # Create a unique key for this IP and endpoint
    key = f"ratelimit:{client_ip}:/weather"
    
    # INCR adds 1 to the counter and returns the new value
    current_count = await redis_client.incr(key)
    
    # If this is the FIRST request, set the expiration time (60 seconds)
    if current_count == 1:
        await redis_client.expire(key, 60)
        
    # If they exceeded 5 requests, block
    if current_count > 5:
        raise HTTPException(
            status_code=429, 
            detail="Too many requests, please slow down."
        )

@app.exception_handler(HTTPException)
async def custom_http_exception_handler(request: Request, exc: HTTPException):
    return JSONResponse(status_code=exc.status_code, content={"error": exc.detail})

@app.get("/health")
async def check_health():
    return {
        "status": "OK",
        "redis": settings.redis_host,
        "redis_health": await check_redis_health()
    }

@app.get("/weather", response_model=WeatherResponse, dependencies=[Depends(rate_limiter)])
async def fetch_weather(city: str = Query(..., min_length=2, max_length=100, description="city name or code")):
    return await fetch_weather_from_api(city)