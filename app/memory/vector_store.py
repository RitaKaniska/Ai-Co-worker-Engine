import math
import re
from collections import defaultdict
from dataclasses import dataclass


TOKEN_RE = re.compile(r"[a-zA-Z][a-zA-Z0-9_-]*")


@dataclass
class MemoryRecord:
    user_id: str
    text: str
    vector: dict[str, float]


def _embed(text: str) -> dict[str, float]:
    tokens = [token.lower() for token in TOKEN_RE.findall(text)]
    counts: dict[str, float] = {}
    for token in tokens:
        counts[token] = counts.get(token, 0.0) + 1.0
    norm = math.sqrt(sum(value * value for value in counts.values())) or 1.0
    return {key: value / norm for key, value in counts.items()}


def _cosine(left: dict[str, float], right: dict[str, float]) -> float:
    return sum(value * right.get(key, 0.0) for key, value in left.items())


class VectorMemory:
    """Tiny semantic memory using normalized token vectors for local demos."""

    def __init__(self) -> None:
        self._records: dict[str, list[MemoryRecord]] = defaultdict(list)

    def add(self, user_id: str, text: str) -> None:
        self._records[user_id].append(MemoryRecord(user_id=user_id, text=text, vector=_embed(text)))

    def search(self, user_id: str, query: str, limit: int = 3) -> list[str]:
        query_vector = _embed(query)
        scored = [(_cosine(query_vector, record.vector), record.text) for record in self._records[user_id]]
        return [text for score, text in sorted(scored, reverse=True)[:limit] if score > 0]

    def clear(self) -> None:
        self._records.clear()


vector_memory = VectorMemory()
