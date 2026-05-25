from app.graph.state import AgentState
from app.memory.redis_memory import conversation_memory
from app.memory.vector_store import vector_memory


def load_memory_node(state: AgentState) -> AgentState:
    recent = conversation_memory.get_recent(state["user_id"])
    semantic = vector_memory.search(state["user_id"], state["message"], limit=3)
    state["memories"] = recent + semantic
    return state


def update_memory_node(state: AgentState) -> AgentState:
    user_id = state["user_id"]
    conversation_memory.append(user_id, "user", state["message"])
    conversation_memory.append(user_id, "assistant", state["response"])
    vector_memory.add(user_id, f'User said: {state["message"]} | NPC replied: {state["response"]}')
    return state
