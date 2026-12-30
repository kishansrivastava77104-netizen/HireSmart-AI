from fastapi import FastAPI

from backend.api import health
from backend.config import get_settings

settings = get_settings()

app = FastAPI(title=settings.app_name, version=settings.app_version)
app.include_router(health.router)
