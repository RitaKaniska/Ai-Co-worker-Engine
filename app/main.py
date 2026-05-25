from fastapi import FastAPI
from pydantic import BaseModel, Field

from app.graph.workflow import run_workflow


app = FastAPI(
    title="AI Co-worker Engine",
    description="Stateful AI workplace simulation with persona, memory, trust, RAG, tools, and supervision.",
    version="0.1.0",
)


class ChatRequest(BaseModel):
    user_id: str = Field(..., examples=["hung"])
    message: str = Field(..., examples=["I want to globally roll out the framework in one quarter."])
    persona_id: str = Field(default="chro", examples=["chro"])


class ChatResponse(BaseModel):
    response: str
    trust_score: float
    retrieved_docs: list[str]
    tool_results: list[str]
    safety_flags: list[str]


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest) -> ChatResponse:
    state = run_workflow(
        {
            "user_id": request.user_id,
            "message": request.message,
            "persona_id": request.persona_id,
            "persona": {},
            "memories": [],
            "retrieved_docs": [],
            "trust_score": 0.5,
            "tool_results": [],
            "safety_flags": [],
            "response": "",
            "supervisor_guidance": "",
        }
    )
    return ChatResponse(
        response=state["response"],
        trust_score=state["trust_score"],
        retrieved_docs=state["retrieved_docs"],
        tool_results=state["tool_results"],
        safety_flags=state["safety_flags"],
    )
