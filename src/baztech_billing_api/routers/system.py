import time
from datetime import UTC, datetime

from fastapi import APIRouter
from pydantic import BaseModel

from baztech_billing_api.core import app_config

system_router = APIRouter()

START_TIME = time.monotonic()


class RootResponse(BaseModel):
    app: str
    version: str
    environment: str
    description: str
    docs_url: str
    redoc_url: str


class HealthResponse(BaseModel):
    status: str
    uptime_seconds: float
    timestamp: datetime


@system_router.get("/", response_model=RootResponse, summary="Informasi Utama Aplikasi")
def get_root() -> RootResponse:
    return RootResponse(
        app=app_config.title,
        version=app_config.version,
        environment=app_config.environment,
        description=app_config.description,
        docs_url="/docs",
        redoc_url="/redoc",
    )


@system_router.get(
    "/health", response_model=HealthResponse, summary="Pengecekan Kesahatan Server"
)
def healt_check() -> HealthResponse:
    uptime = round(time.monotonic() - START_TIME, 2)
    return HealthResponse(
        status="ok", uptime_seconds=uptime, timestamp=datetime.now(UTC)
    )
