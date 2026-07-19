from config import settings
from redis.asyncio import Redis
import json
redis_client = Redis.from_url(
    settings.redis_host,
    decode_responses = True #returns strings instead of raw bytes
)


async def check_redis_health():
    try:
        return await redis_client.ping()
    except Exception as e:
        print (f"Redis connection failed: {e}")
        return False

async def get_cached_weather(city: str) -> dict |None:
    key = f"weather:{city.lower()}"
    fetched_string = await redis_client.get(key)
    if fetched_string:
        weather = json.loads(fetched_string)
    return weather

async def set_cached_weather(city: str, data :dict):
    key =f"weather:{city.lower()}"
    value = json.dumps(data)
    await redis_client.set(key, value, ex = settings.cache_ttl_seconds)


    