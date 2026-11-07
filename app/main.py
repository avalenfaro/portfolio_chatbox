"""Aplicación FastAPI.  Ejecutar: uvicorn app.main:app --reload"""

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import router
from app.chatbot import ChatbotService
from app.config import get_settings
from app.ratelimit import RateLimiter


def create_app() -> FastAPI:
    settings = get_settings()
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    )

    @asynccontextmanager
    async def lifespan(app: FastAPI):
        app.state.chatbot = ChatbotService(settings)
        app.state.rate_limiter = RateLimiter(
            settings.rate_limit_requests, settings.rate_limit_window_seconds
        )
        yield
        app.state.chatbot.close()

    app = FastAPI(title="Chatbot de perfil profesional", version="1.0.0", lifespan=lifespan)

    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.allowed_origins,
        allow_methods=["GET", "POST", "DELETE"],
        allow_headers=["Content-Type"],
    )

    app.include_router(router)

    @app.get("/health", tags=["health"])
    async def health():
        return {"status": "ok"}

    return app


app = create_app()
