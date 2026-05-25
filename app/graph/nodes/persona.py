from app.agents import PERSONAS
from app.graph.state import AgentState


def load_persona_node(state: AgentState) -> AgentState:
    persona_id = state.get("persona_id", "chro")
    state["persona"] = PERSONAS.get(persona_id, PERSONAS["chro"])
    return state
