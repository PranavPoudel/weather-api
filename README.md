# Weather API

A robust, asynchronous REST API that fetches weather data from a third-party provider (Visual Crossing) and utilizes Redis for caching. This architecture optimizes performance, reduces latency, and minimizes external API rate limits and costs.

## Architecture and Design

This project implements a cache-first strategy. 

1. When a request is received, the API first checks the Redis cache for existing weather data for the requested city.
2. If the data exists (cache hit), it is returned immediately.
3. If the data does not exist (cache miss), the API calls the Visual Crossing API, transforms the response, saves it to Redis with a Time-To-Live (TTL), and then returns it to the client.

## Features

* Asynchronous request handling using FastAPI and HTTPX.
* Redis integration for high-performance in-memory caching with automatic expiration.
* Strict environment variable validation at startup using Pydantic Settings.
* Auto-generated interactive API documentation via Swagger UI.
* Clean separation of concerns (Routes, Services, Configuration).

## Tech Stack

* **Framework:** FastAPI (Python)
* **Server:** Uvicorn (ASGI)
* **Caching:** Redis
* **HTTP Client:** HTTPX (Async)
* **Validation and Config:** Pydantic / Pydantic Settings

## Project Structure

```text
weather-api/
├── .env.example          # Template for environment variables
├── .gitignore            # Excludes .env, venv, and cache files
├── config.py             # Pydantic settings for env var validation
├── main.py               # FastAPI application entry point and routes
├── models.py             # Pydantic models for request/response validation
── requirements.txt      # Python dependencies
└── services/
    └── weather_service.py # Business logic and 3rd party API integration