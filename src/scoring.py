SEVERITY = {
    "toxicity": 1.0,
    "severe_toxicity": 1.8,
    "obscene": 0.8,
    "threats": 2.0,
    "hate_speech": 1.6,
    "harassment": 1.2,
}


def calculate(scores):
    weighted = {}

    for category, value in scores.items():
        weighted[category] = value * SEVERITY[category]

    top_category = max(weighted, key=weighted.get)

    risk_score = weighted[top_category]

    if risk_score >= 0.85:
        decision = "Needs Immediate Review"

    elif risk_score >= 0.55:
        decision = "Needs Human Review"

    else:
        decision = "Safe"

    return {
        "risk_score": round(risk_score, 3),
        "decision": decision,
        "top_category": top_category,
    }