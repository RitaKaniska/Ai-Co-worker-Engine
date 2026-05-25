from app.config import settings
from app.graph.state import AgentState
from app.rag.retriever import knowledge_retriever


def retrieve_rag_node(state: AgentState) -> AgentState:
    state["retrieved_docs"] = knowledge_retriever.search(state["message"], limit=settings.top_k_docs)
    return state
