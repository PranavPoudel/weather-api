from dotenv import load_dotenv
import os

load_dotenv() #loads .env file into python's environment

API_KEY = os.getenv("VISUAL_CROSSING_API_KEY") #taking the value form the env
REDIS_URL = os.getenv("REDIS_HOST")
CACHE_TTL_TIME = int(os.getenv("CACHE_TTL_SECONDS"))
PORT = int(os.getenv("PORT"))

if not API_KEY:
    raise ValueError("visual_crossing_api_key is missing, check env")

if not REDIS_URL:
    raise ValueError("redis url not set")

if not CACHE_TTL_TIME:
    CACHE_TTL_TIME = 43200

if not PORT:
    PORT = 8000