from pathlib import Path

import yaml
from fastapi import FastAPI

from router.generate import router as generation_router
from router.health import router as health_router
from router.ingestion import router as ingestion_router
from router.retriever import router as retrieval_router

app = FastAPI()

app.include_router(health_router)
app.include_router(ingestion_router)
app.include_router(retrieval_router)
app.include_router(generation_router)


def custom_openapi():
    if app.openapi_schema:
        return app.openapi_schema

    yaml_path = Path("openapi.yaml")
    with yaml_path.open("r", encoding="utf-8") as f:
        app.openapi_schema = yaml.safe_load(f)

    return app.openapi_schema


app.openapi = custom_openapi
