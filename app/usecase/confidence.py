def calculate_confidence(query_type: str, drafted_reply: str) -> float:
    base_scores = {
        "pre_sales_availability": 0.93,
        "pre_sales_pricing": 0.90,
        "post_sales_checkin": 0.92,
        "special_request": 0.82,
        "general_enquiry": 0.78,
        "complaint": 0.45
    }

    return base_scores.get(query_type, 0.60)


def determine_action(query_type: str, confidence_score: float) -> str:
    if query_type == "complaint":
        return "escalate"

    if confidence_score > 0.85:
        return "auto_send"

    if confidence_score >= 0.60:
        return "agent_review"

    return "escalate"