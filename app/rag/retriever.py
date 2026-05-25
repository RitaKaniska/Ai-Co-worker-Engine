import math
import re
from dataclasses import dataclass

from app.config import settings
from app.rag.loaders import load_text_documents


TOKEN_RE = re.compile(r"[a-zA-Z][a-zA-Z0-9_-]*")


@dataclass
class KnowledgeDocument:
    title: str
    text: str
    vector: dict[str, float]


def _embed(text: str) -> dict[str, float]:
    tokens = [token.lower() for token in TOKEN_RE.findall(text)]
    counts: dict[str, float] = {}
    for token in tokens:
        counts[token] = counts.get(token, 0.0) + 1.0
    norm = math.sqrt(sum(value * value for value in counts.values())) or 1.0
    return {key: value / norm for key, value in counts.items()}


def _score(query: dict[str, float], doc: dict[str, float]) -> float:
    return sum(value * doc.get(key, 0.0) for key, value in query.items())


class KnowledgeRetriever:
    def __init__(self) -> None:
        self._documents: list[KnowledgeDocument] = []
        self.reload()

    def reload(self) -> None:
        self._documents = [
            KnowledgeDocument(title=title, text=text, vector=_embed(text))
            for title, text in load_text_documents(settings.data_dir)
        ]

    def search(self, query: str, limit: int = 3) -> list[str]:
        if not self._documents:
            self.reload()
        query_vector = _embed(query)
        scored = [(_score(query_vector, doc.vector), doc) for doc in self._documents]
        docs = [doc for score, doc in sorted(scored, key=lambda item: item[0], reverse=True)[:limit] if score > 0]
        return [f"{doc.title}: {doc.text}" for doc in docs]


knowledge_retriever = KnowledgeRetriever()
