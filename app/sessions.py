"""Almacén de sesiones de chat en memoria, con TTL y límite de tamaño."""

import asyncio
import time
import uuid
from dataclasses import dataclass, field
from typing import Any, Callable


@dataclass
class ChatSession:
    chat: Any
    last_used: float = field(default_factory=time.monotonic)
    # Serializa mensajes concurrentes de una misma sesión.
    lock: asyncio.Lock = field(default_factory=asyncio.Lock)

    def touch(self) -> None:
        self.last_used = time.monotonic()


class SessionStore:
    def __init__(self, factory: Callable[[], Any], ttl_seconds: int, max_sessions: int):
        self._factory = factory
        self._ttl = ttl_seconds
        self._max = max_sessions
        self._sessions: dict[str, ChatSession] = {}

    def __len__(self) -> int:
        return len(self._sessions)

    def get_or_create(self, session_id: str | None) -> tuple[str, ChatSession]:
        """Devuelve la sesión existente o crea una nueva si no existe/expiró."""
        self._purge_expired()

        if session_id and session_id in self._sessions:
            session = self._sessions[session_id]
            session.touch()
            return session_id, session

        if len(self._sessions) >= self._max:
            oldest = min(self._sessions, key=lambda k: self._sessions[k].last_used)
            del self._sessions[oldest]

        new_id = uuid.uuid4().hex
        session = ChatSession(chat=self._factory())
        self._sessions[new_id] = session
        return new_id, session

    def delete(self, session_id: str) -> bool:
        return self._sessions.pop(session_id, None) is not None

    def _purge_expired(self) -> None:
        now = time.monotonic()
        expired = [k for k, s in self._sessions.items() if now - s.last_used > self._ttl]
        for key in expired:
            del self._sessions[key]
