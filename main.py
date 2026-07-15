from fastapi import FastAPI
import config

app = FastAPI()

@app.get ("/health")
async def check_health():
    return {
        "status": "OK"
    }