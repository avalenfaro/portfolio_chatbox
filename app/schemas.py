"""Modelos de request/response de la API."""

from pydantic import BaseModel, ConfigDict, Field


class ChatRequest(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    message: str = Field(..., min_length=1, max_length=1000)
    session_id: str | None = Field(
        default=None,
        max_length=64,
        description="Omitir en el primer mensaje; reutilizar el devuelto después.",
    )


class ChatResponse(BaseModel):
    session_id: str
    answer: str
