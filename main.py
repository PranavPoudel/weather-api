from fastapi import FastAPI
from config import settings

app = FastAPI()

@app.get ("/health")
async def check_health():
    return {
        "status": "OK",
        "redis" : settings.redis_host
    }