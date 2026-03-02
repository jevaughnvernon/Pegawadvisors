def score_lead(info: dict) -> str:
    # Simplified scoring
    return 'HOT' if info.get('budget', 0) >= 1000 else 'WARM'