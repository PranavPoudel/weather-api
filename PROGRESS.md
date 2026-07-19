# Project Progress and Learning Journal

## Architecture and Mental Model
* **Cache-First Strategy:** Always check Redis before calling the third-party API. This reduces costs, avoids rate limits, and drastically lowers latency for repeated requests.
* **Fallback Flow:** Cache Miss -> Call Third-Party API -> Transform Response -> Save to Redis (with TTL) -> Return to Client.
* **Security First:** Never hardcode secrets. Use environment variables to prevent credential leaks via version control.
* **System Design:** Understand the reasoning behind every architectural decision before writing code. The architecture diagram is a contract, not just a drawing.

## Project Setup and Runtime
* **Virtual Environments:** Isolate project dependencies to prevent version conflicts and ensure reproducibility. Essential for professional development.
* **ASGI vs WSGI:** FastAPI uses ASGI (Asynchronous Server Gateway Interface) for non-blocking I/O. WSGI is synchronous and blocks on external calls.
* **Uvicorn:** The ASGI server that runs FastAPI. Built on libuv for high performance and supports async natively.
* **Project Structure:** Separate concerns early. Use `config.py` for infrastructure, `services/` for business logic, and `routes/` for HTTP handling. Thin routes combined with robust services result in testable code.
* **Tooling:** Tools like `uv` can replace `pip` and `venv` for speed, but understanding the fundamentals first is critical for debugging and working with legacy systems.

## Environment Variables and Configuration
* **The Problem:** Hardcoding secrets is a massive security risk. Using standard `os.getenv()` requires manual type casting and verbose validation logic.
* **The Solution:** Use `pydantic-settings` (`BaseSettings`).
* **Key Concepts:**
  * **Fail-Fast:** Validate configuration at startup. If a critical secret is missing, the application should not start.
  * **Type Casting:** Pydantic automatically converts environment strings to integers, booleans, etc., based on type hints.
  * **Separation of Concerns:** Keep configuration logic in `config.py`. The rest of the application imports the validated settings object.

## API Structure and Pydantic Models
* **Query Parameters:** In FastAPI, any function argument that is not a path parameter is automatically treated as a query parameter. Never include query strings directly in the route decorator.
* **Automatic Validation:** If a parameter is required (no default value), FastAPI automatically rejects requests missing it with a 422 error.
* **Response Models:** Returning a Pydantic model instance ensures the data matches the expected shape, handles JSON serialization automatically, and populates the auto-generated API documentation.

## Third-Party API Integration
* Integrated the Visual Crossing third-party API using `httpx`.
* Built the `weather_service.py` module to handle external HTTP requests asynchronously.
* used `.get()` instead of direct dictionary access (`[]`) to prevent crashes if the 3rd party API changes is response structure

## Redis Setup and Connection

