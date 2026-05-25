from app.graph.nodes.memory import load_memory_node, update_memory_node
from app.graph.nodes.persona import load_persona_node
from app.graph.nodes.rag import retrieve_rag_node
from app.graph.nodes.response import generate_response_node
from app.graph.nodes.supervisor import supervisor_node
from app.graph.nodes.tools import tool_node
from app.graph.nodes.trust import load_trust_node, update_trust_node
from app.graph.state import AgentState


def run_workflow(state: AgentState) -> AgentState:
    """Run the MVP workflow in LangGraph order.

    The function is intentionally framework-light for local demos and tests.
    The node boundaries mirror a LangGraph graph and can be swapped into a
    StateGraph without changing the business logic.
    """
    for node in (
        load_persona_node,
        load_memory_node,
        load_trust_node,
        retrieve_rag_node,
        tool_node,
        supervisor_node,
        generate_response_node,
        update_memory_node,
        update_trust_node,
    ):
        state = node(state)
    return state
