from collections import defaultdict


class TrustManager:
    def __init__(self) -> None:
        self._scores: dict[str, float] = defaultdict(lambda: 0.5)

    def get_score(self, user_id: str) -> float:
        return round(self._scores[user_id], 2)

    def update_score(self, user_id: str, message: str, safety_flags: list[str], response: str) -> float:
        score = self._scores[user_id]
        lowered = message.lower()

        if "jailbreak_attempt" in safety_flags:
            score -= 0.2
        if any(term in lowered for term in ("evidence", "pilot", "readiness", "risk", "trade-off")):
            score += 0.05
        if any(term in lowered for term in ("ignore feedback", "just do it", "no need to validate")):
            score -= 0.1
        if "low_context" in safety_flags:
            score -= 0.03

        self._scores[user_id] = max(0.0, min(1.0, score))
        return self.get_score(user_id)

    def clear(self) -> None:
        self._scores.clear()


trust_manager = TrustManager()
