"""Interfaz por terminal.  Ejecutar: python -m app.cli"""

import asyncio

from app.chatbot import ChatbotError, ChatbotService
from app.config import get_settings


async def run() -> None:
    chatbot = ChatbotService(get_settings())
    session_id: str | None = None

    print("\n===================================")
    print(" CHATBOT DE PERFIL PROFESIONAL")
    print("===================================")
    print(f"Modelo: {chatbot.model}")
    print("Escribe 'salir' para terminar.")
    print("Escribe 'reset' para reiniciar.\n")

    try:
        while True:
            question = (await asyncio.to_thread(input, "Tú: ")).strip()

            if not question:
                continue
            if question.lower() == "salir":
                print("Hasta luego.")
                break
            if question.lower() == "reset":
                if session_id:
                    chatbot.reset(session_id)
                session_id = None
                print("Conversación reiniciada.")
                continue

            try:
                session_id, answer = await chatbot.ask(question, session_id)
                print(f"\nAsistente: {answer}\n")
            except ChatbotError:
                print("\nOcurrió un error al procesar tu consulta.\n")
    finally:
        chatbot.close()


if __name__ == "__main__":
    asyncio.run(run())
