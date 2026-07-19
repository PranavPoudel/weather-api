from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    visual_crossing_api_key : str   #required
    redis_host:str                  #required
    cache_ttl_seconds : int = 43200 # optional/ defaults to 43200
    port : int = 8000               # optional/ defaults to 8000

    class Config:
        env_file = ".env"

settings = Settings()   #runs all validations
