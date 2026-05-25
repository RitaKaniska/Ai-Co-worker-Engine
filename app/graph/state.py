from typing import Any, TypedDict


class AgentState(TypedDict):
    user_id: str
    message: str
    persona_id: str
    persona: dict[str, Any]
    memories: list[str]
    retrieved_docs: list[str]
    trust_score: float
    tool_results: list[str]
    safety_flags: list[str]
    supervisor_guidance: str
    response: str
