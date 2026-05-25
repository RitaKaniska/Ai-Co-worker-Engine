def generate_learner_report(user_id: str, trust_score: float) -> str:
    return f"Learner report for {user_id}: current trust score {trust_score:.2f}; next step is evidence-backed planning."
