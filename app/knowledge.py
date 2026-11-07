"""Carga de la base de conocimiento desde archivos Markdown."""

import logging
from pathlib import Path

logger = logging.getLogger(__name__)

_SEPARATOR = "=" * 40


def load_knowledge(directory: Path) -> str:
    """Lee todos los .md del directorio y los combina en un solo contexto."""
    if not directory.is_dir():
        raise FileNotFoundError(f"No existe el directorio: {directory}")

    documents = sorted(directory.glob("*.md"))
    if not documents:
        raise FileNotFoundError(f"No se encontraron documentos en: {directory}")

    parts = [
        f"{_SEPARATOR}\nDOCUMENTO: {doc.name}\n{_SEPARATOR}\n\n"
        f"{doc.read_text(encoding='utf-8').strip()}"
        for doc in documents
    ]

    logger.info("Documentos cargados: %d", len(documents))
    return "\n\n".join(parts)
