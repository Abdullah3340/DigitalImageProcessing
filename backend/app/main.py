import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .routes import router as api_router
from .deps import bootstrap_db


def create_app() -> FastAPI:
    app = FastAPI(title="Amazon Scraper API", version="0.1.0")

    allowed_origins = os.getenv("CORS_ORIGINS", "*").split(",")
    app.add_middleware(
        CORSMiddleware,
        allow_origins=allowed_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(api_router, prefix="/api")
    return app


app = create_app()


@app.on_event("startup")
def _on_startup() -> None:
    bootstrap_db()
