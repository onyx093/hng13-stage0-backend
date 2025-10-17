import os
import logging
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from datetime import datetime, timezone
import httpx

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)

logger = logging.getLogger(__name__)

USER_EMAIL = os.getenv("USER_EMAIL", "olaleyeobidiya@gmail.com")
USER_NAME = os.getenv("USER_NAME", "Olaleye Obidiya")
USER_STACK = os.getenv("USER_STACK", "Python/FastAPI")
CAT_FACT_API_URL = os.getenv("CAT_FACT_API_URL", "https://catfact.ninja/fact")
REQUEST_TIMEOUT = int(os.getenv("REQUEST_TIMEOUT", "10"))

app = FastAPI(title="HNG 13 Backend Task", version="1.0.0")

# CORS setup
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def read_root():
    logger.info(f"Root endpoint accessed")
    return {
        "message": "Welcome to HNG 13 Backend Task",
        "status": "Stage 0",
    }

@app.get("/me")
async def read_me():
    logger.info(f"Me endpoint accessed")
    my_profile_response = {
        "status": "success",
        "user": {
            "email": USER_EMAIL,
            "name": USER_NAME,
            "stack": USER_STACK
        },
        "timestamp": datetime.now(timezone.utc).isoformat(timespec='milliseconds').replace('+00:00', 'Z'),
    }

    default_error_message = "Come back later for a cat fact!"

    try:
        logger.info(f"Fetching cat fact from {CAT_FACT_API_URL}")
        async with httpx.AsyncClient(timeout=REQUEST_TIMEOUT) as client:
            response = await client.get(CAT_FACT_API_URL)
            response.raise_for_status()
            data = response.json()
            my_profile_response["fact"] = data.get("fact", default_error_message)
            logger.info("Cat fact fetched successfully")
    except (httpx.RequestError, httpx.HTTPStatusError) as e:
        logger.error(f"Error fetching cat fact: {e}")
        my_profile_response["fact"] = default_error_message

    return my_profile_response