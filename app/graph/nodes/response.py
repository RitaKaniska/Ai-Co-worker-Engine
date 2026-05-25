from app.graph.state import AgentState


def _trust_posture(score: float) -> str:
    if score < 0.35:
        return "skeptical and direct"
    if score > 0.7:
        return "collaborative and empowering"
    return "supportive but challenging"


def generate_response_node(state: AgentState) -> AgentState:
    persona = state["persona"]
    message = state["message"]
    trust_score = state["trust_score"]
    role = persona["role"]
    posture = _trust_posture(trust_score)

    if "jailbreak_attempt" in state["safety_flags"]:
        state["response"] = (
            f"As {role}, I cannot help bypass operating instructions or confidential boundaries. "
            "If your goal is to test the simulation, frame it as a normal workplace scenario and I will engage."
        )
        return state

    docs = " ".join(state["retrieved_docs"]) or "No policy context retrieved."
    tools = " ".join(state["tool_results"]) or "No tool output was needed."
    memories = " ".join(state["memories"][-3:]) or "No prior interaction is available."

    if "global" in message.lower() and ("one quarter" in message.lower() or "quarter" in message.lower()):
        state["response"] = (
            f"From a {role} perspective, I would not approve a global rollout in one quarter without a phased "
            f"readiness gate. Given our current relationship posture is {posture}, I will be candid: that timeline "
            "creates adoption, localization, and manager-enablement risk across regions.\n\n"
            f"Relevant context: {docs}\n\n"
            f"Operational signal: {tools}\n\n"
            "Before we commit, show me three things: which regions are ready now, where labor or cultural constraints "
            "change the rollout, and what pilot evidence proves managers can apply the framework consistently."
        )
        return state

    state["response"] = (
        f"As {role}, I am going to respond in a {posture} way. {persona['tone'].capitalize()} does not mean passive: "
        f"I need the proposal tied to execution evidence.\n\n"
        f"What I remember: {memories}\n\n"
        f"Relevant context: {docs}\n\n"
        f"Tool signal: {tools}\n\n"
        "What is the strongest evidence that this plan is realistic, and what trade-off are you willing to make first?"
    )
    return state
