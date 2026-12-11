from fastapi import FastAPI

from baztech_billing_api.core import app_config
from baztech_billing_api.metadata import tags_meta
from baztech_billing_api.routers import api_router, system_router

app = FastAPI(
    title=app_config.title,
    summary=app_config.summary,
    description=app_config.description,
    version=app_config.version,
    openapi_tags=tags_meta,
    docs_url="/docs",
    redoc_url="/redoc",
)


app.include_router(system_router, tags=["System"])
app.include_router(api_router, prefix=app_config.api_prefix)
