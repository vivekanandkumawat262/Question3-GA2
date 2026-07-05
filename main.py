from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
import yaml
import os

app = FastAPI()

# Allow browser requests from any origin for this assignment.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

load_dotenv()

# --------------------
# Default values
# --------------------

config = {
    "port": 8000,
    "workers": 1,
    "debug": False,
    "log_level": "info",
    "api_key": "default-secret-000",
}

# --------------------
# YAML
# --------------------

with open("config.development.yaml") as f:
    y = yaml.safe_load(f)

config.update(y)

# --------------------
# .env
# --------------------

if os.getenv("APP_PORT"):
    config["port"] = int(os.getenv("APP_PORT"))

if os.getenv("NUM_WORKERS"):
    config["workers"] = int(os.getenv("NUM_WORKERS"))

if os.getenv("APP_DEBUG"):
    config["debug"] = os.getenv("APP_DEBUG").lower() in [
        "true",
        "1",
        "yes",
        "on",
    ]

if os.getenv("APP_LOG_LEVEL"):
    config["log_level"] = os.getenv("APP_LOG_LEVEL")

# --------------------
# OS Environment
# --------------------

if os.getenv("APP_WORKERS"):
    config["workers"] = int(os.getenv("APP_WORKERS"))

if os.getenv("APP_DEBUG"):
    config["debug"] = os.getenv("APP_DEBUG").lower() in [
        "true",
        "1",
        "yes",
        "on",
    ]

if os.getenv("APP_API_KEY"):
    config["api_key"] = os.getenv("APP_API_KEY")


@app.get("/effective-config")
def effective_config(
    set: list[str] | None = Query(default=None)
):

    final = config.copy()

    if set:

        for item in set:

            if "=" not in item:
                continue

            key, value = item.split("=", 1)

            if key in ["port", "workers"]:
                final[key] = int(value)

            elif key == "debug":
                final[key] = value.lower() in [
                    "true",
                    "1",
                    "yes",
                    "on",
                ]

            else:
                final[key] = value

    final["api_key"] = "****"

    return final