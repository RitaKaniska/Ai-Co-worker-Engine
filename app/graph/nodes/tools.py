from app.graph.state import AgentState
from app.tools.kpi_tool import calculate_retention_rate
from app.tools.policy_tool import lookup_policy
from app.tools.simulation_tool import compare_communication_strategy


def tool_node(state: AgentState) -> AgentState:
    message = state["message"].lower()
    results: list[str] = []

    if any(term in message for term in ("policy", "guideline", "regional", "roll out", "rollout")):
        results.append(lookup_policy(message))

    if any(term in message for term in ("retention", "attrition", "kpi")):
        results.append(calculate_retention_rate(start_count=100, end_count=92))

    if any(term in message for term in ("compare", "strategy", "approach", "roll out", "rollout")):
        results.append(compare_communication_strategy(message))

    state["tool_results"] = results
    return state
