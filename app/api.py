"""Rutas HTTP del chatbot."""

import json

from fastapi import APIRouter, Depends, HTTPException, Request, status

from fastapi.responses import StreamingResponse

from app.chatbot import ChatbotError, ChatbotService
from app.ratelimit import enforce_rate_limit
from app.schemas import ChatRequest, ChatResponse

router = APIRouter(prefix="/api/v1", tags=["chat"])


def get_chatbot(request: Request) -> ChatbotService:
    return request.app.state.chatbot


@router.post(
    "/chat",
    response_model=ChatResponse,
    dependencies=[Depends(enforce_rate_limit)],
)
async def chat(payload: ChatRequest, chatbot: ChatbotService = Depends(get_chatbot)):
    try:
        session_id, answer = await chatbot.ask(payload.message, payload.session_id)
    except ChatbotError:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="No se pudo generar una respuesta. Intenta nuevamente.",
        )
    return ChatResponse(session_id=session_id, answer=answer)


@router.delete("/chat/{session_id}", status_code=status.HTTP_204_NO_CONTENT)
async def reset_chat(session_id: str, chatbot: ChatbotService = Depends(get_chatbot)):
    chatbot.reset(session_id)


def _sse(event: str, data: dict) -> str:
    return f"event: {event}\ndata: {json.dumps(data, ensure_ascii=False)}\n\n"


@router.post("/chat/stream", dependencies=[Depends(enforce_rate_limit)])
async def chat_stream(payload: ChatRequest, chatbot: ChatbotService = Depends(get_chatbot)):
    """Respuesta en streaming (Server-Sent Events).

    Eventos: session -> token* -> done  (o error).
    """
    session_id, tokens = await chatbot.ask_stream(payload.message, payload.session_id)

    async def event_stream():
        yield _sse("session", {"session_id": session_id})
        try:
            async for text in tokens:
                yield _sse("token", {"text": text})
        except ChatbotError:
            yield _sse(
                "error",
                {"detail": "No se pudo generar una respuesta. Intenta nuevamente."},
            )
            return
        yield _sse("done", {})

    return StreamingResponse(
        event_stream(),
        media_type="text/event-stream",
        headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"},
    )
