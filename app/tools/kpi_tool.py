def calculate_retention_rate(start_count: int, end_count: int) -> str:
    if start_count <= 0:
        return "KPI calculator: start_count must be greater than zero."
    rate = end_count / start_count
    return f"KPI calculator: estimated retention rate is {rate:.0%}."
