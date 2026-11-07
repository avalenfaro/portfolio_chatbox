"""Servicio del chatbot: encapsula Gemini, el conocimiento y las sesiones."""

import logging
from collections.abc import AsyncIterator

from google import genai
from google.genai import types

from app.config import Settings
from app.knowledge import load_knowledge
from app.prompts import build_system_instruction
from app.sessions import SessionStore

logger = logging.getLogger(__name__)


class ChatbotError(Exception):
    """Error al generar una respuesta."""


class ChatbotService:
    def __init__(self, settings: Settings):
        self._settings = settings
        self._client = genai.Client(api_key=settings.gemini_api_key)

        knowledge = load_knowledge(settings.knowledge_dir)
        self._config = types.GenerateContentConfig(
            system_instruction=build_system_instruction(knowledge),
            temperature=settings.temperature,
            max_output_tokens=settings.max_output_tokens,
        )
        self._sessions = SessionStore(
            factory=self._new_chat,
            ttl_seconds=settings.session_ttl_seconds,
            max_sessions=settings.max_sessions,
        )

    @property
    def model(self) -> str:
        return self._settings.gemini_model

    def _new_chat(self):
        return self._client.aio.chats.create(
            model=self._settings.gemini_model,
            config=self._config,
        )

    async def ask(self, message: str, session_id: str | None = None) -> tuple[str, str]:
        """Envía un mensaje y devuelve (session_id, respuesta)."""
        session_id, session = self._sessions.get_or_create(session_id)

        async with session.lock:
            try:
                response = await session.chat.send_message(message)
            except Exception as exc:
                logger.exception("Error al consultar Gemini")
                raise ChatbotError("Error al consultar el modelo") from exc

        answer = (response.text or "").strip()
        if not answer:
            raise ChatbotError("El modelo devolvió una respuesta vacía")

        return session_id, answer

    async def ask_stream(
        self, message: str, session_id: str | None = None
    ) -> tuple[str, AsyncIterator[str]]:
        """Devuelve (session_id, iterador de fragmentos de texto)."""
        session_id, session = self._sessions.get_or_create(session_id)

        async def _tokens() -> AsyncIterator[str]:
            async with session.lock:
                try:
                    stream = await session.chat.send_message_stream(message)
                    async for chunk in stream:
                        if chunk.text:
                            yield chunk.text
                except Exception as exc:
                    logger.exception("Error en streaming con Gemini")
                    raise ChatbotError("Error al consultar el modelo") from exc

        return session_id, _tokens()

    def reset(self, session_id: str) -> bool:
        return self._sessions.delete(session_id)

    def close(self) -> None:
        self._client.close()
