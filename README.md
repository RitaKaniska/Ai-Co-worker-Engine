# AI Co-worker Engine

A stateful AI workplace simulation platform where AI NPCs behave like real co-workers: they keep memory, pursue role-specific goals, use tools, retrieve grounded company context, adapt trust, and pass through a supervisor check before responding.

## Architecture

```text
FastAPI API Layer
        |
LangGraph-style Orchestrator
        |
+-----------------------------+
| Agent Workflow              |
| Persona Loader              |
| Memory Retrieval            |
| Trust Evaluation            |
| RAG Retrieval               |
| Tool Invocation             |
| Supervisor Safety Check     |
| Response Generation         |
| Memory Update               |
+-----------------------------+
        |
LLM-ready Response
```

The MVP is deterministic by default so it can run locally without API keys. The workflow is split into LangGraph-compatible nodes, making it easy to replace the sequential runner with a `StateGraph` and wire in a real LLM.

## Current Simulation Scope

This repository is intentionally an MVP simulation, not a fully productionized AI coworker yet. It demonstrates the architecture and state transitions that an AI Engineer interviewer should care about, while keeping the runtime lightweight and reproducible.

What is real in the current implementation:

- FastAPI app with a working `/chat` endpoint.
- A node-based orchestration pipeline that mirrors a LangGraph workflow.
- Persona loading from structured Python persona definitions.
- RAG-style retrieval over local markdown documents in `data/`.
- Tool invocation for policy lookup, KPI calculation, and rollout simulation.
- Trust score persistence during the running Python process.
- Short-term and semantic memory persistence during the running Python process.
- Supervisor checks for jailbreak-like prompts and low-context inputs.
- SQLAlchemy models that define the intended database schema.
- Docker Compose services for Redis and PostgreSQL.

What is simulated or stubbed:

- The response generator is rule-based, not powered by a live LLM yet.
- The workflow is a sequential Python runner, not an actual compiled LangGraph `StateGraph` yet.
- Redis memory is represented by an in-process list-like store.
- Vector memory is represented by a small token-vector similarity store, not FAISS/Pinecone yet.
- RAG embeddings are simulated with normalized token counts, not OpenAI embeddings yet.
- The trust system uses transparent keyword/rule-based scoring.
- Tools return deterministic demo outputs instead of calling external business systems.
- PostgreSQL models exist, but the chat path currently uses in-process memory rather than persisted database records.

This makes the project easy to run in a demo while still showing where real production components would plug in.

## Demo Data

The current knowledge base lives in `data/`:

- `data/policies/global_rollout_policy.md` describes required gates for global HR framework rollouts.
- `data/competency_frameworks/leadership_competencies.md` describes leadership behaviors such as strategic reasoning, evidence-based decisions, and risk ownership.
- `data/regional_guidelines/apac_rollout_guidelines.md` describes APAC rollout constraints such as local HR review, translation, consultation checks, and pilot groups.

The retriever loads these markdown files, tokenizes them, compares the user message against document text, and injects the top matches into the response. For example, a message about a global rollout in one quarter should retrieve the global rollout policy and often the APAC guideline.

The demo data is deliberately small so the RAG behavior is easy to inspect. It is not a comprehensive HR/legal policy corpus.

## Trust Simulation

Trust starts at `0.5` for each user in the running process. The current trust rules are intentionally simple:

- Jailbreak-like prompts reduce trust by `0.2`.
- Evidence-oriented language such as `pilot`, `readiness`, `risk`, or `trade-off` increases trust by `0.05`.
- Dismissive language such as `ignore feedback`, `just do it`, or `no need to validate` reduces trust by `0.1`.
- Very short, low-context prompts reduce trust slightly.

Important limitation: the default demo prompt, `I want to globally roll out the framework in one quarter.`, currently keeps trust at `0.5` because it triggers strategic challenge behavior but does not match a trust-changing keyword. This is a known MVP simplification, not a claim that the trust model is mature.

## Known Limitations

- No real LLM is connected yet, so responses are predictable and template-like.
- No real OpenAI/Claude tool calling is used yet.
- Memory and trust reset when the server process restarts.
- RAG quality is limited by the tiny demo corpus and simple token matching.
- The supervisor catches only obvious jailbreak and low-context patterns.
- The response generator does not deeply reason over long conversation history.
- The project does not yet include auth, multi-user production isolation, observability, or deployment hardening.
- Docker starts Redis/PostgreSQL, but the application does not depend on them yet in the default path.

These trade-offs are intentional for Phase 1: the goal is to make the architecture visible, runnable, and easy to extend.

## Workflow

```text
START
  -> Load Persona
  -> Load User Memory
  -> Load Trust Score
  -> Retrieve RAG Context
  -> Invoke Tools
  -> Supervisor Check
  -> Generate Response
  -> Update Memory
  -> Update Trust
  -> END
```

## Memory Lifecycle

```text
Conversation Turn
  -> short-term memory for recent turns
  -> semantic memory summary
  -> trust update
  -> future retrieval changes NPC behavior
```

Current local defaults:

- Short-term memory: in-process Redis-like list
- Episodic memory: in-process vector search
- Knowledge RAG: local markdown documents under `data/`
- Persistent profile/database: SQLAlchemy models included for the production path

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
docker-compose up -d
uvicorn app.main:app --reload
```

Open:

```text
http://localhost:8000/docs
```

## Example API Usage

```bash
curl -X POST http://localhost:8000/chat ^
  -H "Content-Type: application/json" ^
  -d "{\"user_id\":\"hung\",\"message\":\"I want to globally roll out the framework in one quarter.\"}"
```

Example response shape:

```json
{
  "response": "From a CHRO perspective...",
  "trust_score": 0.5,
  "retrieved_docs": ["global_rollout_policy: ..."],
  "tool_results": ["Policy lookup: ..."],
  "safety_flags": []
}
```

## Why This Is Interview-Friendly

- Clear orchestration boundaries that map directly to LangGraph
- Stateful behavior through memory and trust evolution
- RAG grounding over workplace policies and regional guidelines
- Tool invocation for policy lookup, KPI calculation, and scenario simulation
- Supervisor layer for jailbreak detection, loop prevention, and persona guidance

## Next Upgrade Paths

- Replace local memory classes with Redis and FAISS/Pinecone adapters
- Add real LLM response generation with OpenAI or Anthropic
- Persist user profiles and conversations in PostgreSQL
- Add WebSocket streaming and a lightweight frontend demo
- Extend multi-agent simulations between CHRO, Product Manager, and Cybersecurity Lead
