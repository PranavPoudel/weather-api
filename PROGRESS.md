#  Progress & Learning Journal: Weather API

**Project:** Weather API Service (FastAPI + Redis)
**Status:** Core Features Complete
**Stack:** Python 3.12, FastAPI, Redis, httpx, Pydantic

---

## ️ Level 1 & 2: Architecture & Setup
**Goal:** Understand the cache-aside flow and initialize the project.
**Key Learnings:**
- Separation of concerns (routes vs. services).
- Why virtual environments (`venv`) are non-negotiable for dependency isolation.
- FastAPI vs. Uvicorn: FastAPI is the framework (blueprint), Uvicorn is the ASGI server (construction crew).

## 🔐 Level 3: Environment Variables
**Goal:** Securely manage secrets and configuration.
**Key Learnings:**
- **Fail-Fast Principle:** Using `pydantic-settings` to validate env vars at startup. If a critical key is missing, the app shouldn't even start.
- **Type Casting:** Pydantic automatically converts string env vars to `int` or `bool`, preventing runtime type errors.

## 📝 Level 4 & 5: API Structure & 3rd Party Integration
**Goal:** Build the endpoint and fetch real data.
**Key Learnings:**
- **Async/Await:** Used `httpx.AsyncClient` with `async with` to make non-blocking HTTP requests. This keeps the FastAPI event loop free.
- **Data Transformation:** Never return raw 3rd party JSON. Extract only what's needed and map it to a strict Pydantic `response_model`.
- **Safe Extraction:** Used `.get()` on dictionaries to prevent `KeyError` crashes if the external API changes its payload.

## 🟥 Level 6 & 7: Redis Caching
**Goal:** Implement the Cache-Aside pattern to reduce latency and API costs.
**Key Learnings:**
- **Cache-Aside Pattern:** Check cache first. If miss, fetch from API, save to cache with TTL, then return.
- **Redis as a String Store:** Redis only stores strings. Used `json.dumps()` to save and `json.loads()` to retrieve Python dictionaries.
- **Bug Fix:** Fixed an `UnboundLocalError` by explicitly returning `None` on cache misses instead of relying on an uninitialized variable.
- **Bug Fix:** Fixed a silent crash caused by a typo (`decode_response` instead of `decode_responses` in the Redis client initialization).

## ️ Level 8: Error Handling
**Goal:** Fail gracefully without leaking stack traces.
**Key Learnings:**
- **Specific Exceptions:** Caught `httpx.HTTPStatusError` and `httpx.RequestError` instead of a blanket `except Exception:`.
- **Status Code Mapping:** Mapped external 401 (bad API key) to internal 500 (server misconfiguration), and external 404 to internal 404.

## 🚦 Level 9: Rate Limiting
**Goal:** Protect the API and external quota from abuse.
**Key Learnings:**
- **Dependency Hell:** Encountered severe import issues with `slowapi` and `fastapi-limiter`. 
- **Senior Pivot:** Instead of fighting broken third-party packages, built a custom 15-line rate limiter using Redis `INCR` and `EXPIRE`. 
- **Atomic Operations:** Redis `INCR` is atomic, preventing race conditions even under heavy concurrent load.

## 🚀 Level 10: Production Readiness
**Goal:** Polish the project for a portfolio.
**Key Learnings:**
- **Logging:** Replaced `print()` with the `logging` module to differentiate between `INFO` (cache hits) and `ERROR` (external API failures) for on-call debugging.
- **Documentation:** Wrote a comprehensive `README.md` detailing architecture, setup, and *why* specific technical decisions were made.

---

## 🎯 Next Steps / Future Improvements
- [ ] **Unit Testing:** Write `pytest` tests using `pytest-asyncio` and mock the Redis client and `httpx` calls.
- [ ] **Dockerization:** Create a `Dockerfile` and `docker-compose.yml` to spin up the FastAPI app and Redis together with one command.
- [ ] **CI/CD:** Set up a GitHub Action to run tests and linting on every pull request.
- [ ] **Metrics:** Add Prometheus metrics to track cache hit/miss ratios and average response times.