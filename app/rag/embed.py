from app.memory.vector_store import _embed


def embed_text(text: str) -> dict[str, float]:
    return _embed(text)
