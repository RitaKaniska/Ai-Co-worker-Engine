from collections import defaultdict, deque


class ConversationMemory:
    """Small in-process stand-in for Redis lists.

    Set USE_REDIS=true later to replace this class with Redis-backed storage
    without changing workflow nodes.
    """

    def __init__(self, max_turns: int = 8) -> None:
        self.max_turns = max_turns
        self._store: dict[str, deque[str]] = defaultdict(lambda: deque(maxlen=max_turns))

    def append(self, user_id: str, role: str, content: str) -> None:
        self._store[user_id].append(f"{role}: {content}")

    def get_recent(self, user_id: str) -> list[str]:
        return list(self._store[user_id])

    def clear(self) -> None:
        self._store.clear()


conversation_memory = ConversationMemory()
