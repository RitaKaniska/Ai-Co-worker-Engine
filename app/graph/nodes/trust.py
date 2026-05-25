from app.graph.state import AgentState
from app.memory.trust_manager import trust_manager


def load_trust_node(state: AgentState) -> AgentState:
    state["trust_score"] = trust_manager.get_score(state["user_id"])
    return state


def update_trust_node(state: AgentState) -> AgentState:
    state["trust_score"] = trust_manager.update_score(
        user_id=state["user_id"],
        message=state["message"],
        safety_flags=state["safety_flags"],
        response=state["response"],
    )
    return state
