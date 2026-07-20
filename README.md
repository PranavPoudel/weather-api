#  Weather API Service

A high-performance, production-ready Weather API built with FastAPI. It aggregates data from a 3rd party provider, implements intelligent caching to reduce latency and API costs, and features distributed rate limiting to prevent abuse.


**Request Flow:**
1. Client requests `/weather?city=London`.
2. Rate Limiter checks Redis for IP request count. If exceeded, returns `429`.
3. Cache Service checks Redis for `weather:london`. 
4. **Cache Hit:** Returns cached data immediately (~2ms).
5. **Cache Miss:** Service calls Visual Crossing API, transforms the response, saves it to Redis with a 12-hour TTL, and returns the data.

##  Tech Stack

- **Framework:** FastAPI (Python 3.12+) for high-performance async I/O.
- **Cache & Rate Limiting:** Redis (via `redis.asyncio`).
- **HTTP Client:** `httpx` for non-blocking external API calls.
- **Configuration:** `pydantic-settings` for strict, fail-fast environment variable validation.

##  Getting Started

### Prerequisites
- Python 3.12+
- Docker (for running Redis)

### Installation
1. Clone the repository and navigate to the folder:
   ```
   git clone <your-repo-url>
   cd weather-api
   ```
2. Create and activate virtual Environment:
    ```
    python -m venv .venv
   source .venv/bin/activate 
   ```
   ```
   # On Windows: .venv\Scripts\activate
   ```
3. Install Dependencies:
    ```
       pip install fastapi uvicorn python-dotenv redis httpx pydantic-settings
    ```
4. Start the Redis container:
    ```
       docker run -d --name redis -p 6379:6379 redis
    ```
5. Configure environment variables:
    * copy `.env.example` to `.env`
    * Add your Valid `VISUAL_CROSSING_API_KEY`

## Running the Server
```
uvicorn main:app --reload --port 8000
```

visit `http://localhost:8000/docs` for interactive swagger UI documentation

