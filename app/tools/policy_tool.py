from app.rag.retriever import knowledge_retriever


def lookup_policy(query: str) -> str:
    matches = knowledge_retriever.search(query, limit=1)
    if not matches:
        return "Policy lookup: no directly relevant policy found."
    return f"Policy lookup: {matches[0]}"
