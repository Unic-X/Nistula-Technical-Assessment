import math

from app.usecase.classify import QUERY_RULES


BASE_SCORES = {
    "pre_sales_availability": 0.85,
    "pre_sales_pricing": 0.80,
    "post_sales_checkin": 0.82,
    "special_request": 0.73,
    "general_enquiry": 0.65,
    "complaint": 0.40
}


WEIGHTS = {
    "base": 0.60,
    "keyword_coverage": 0.25,
    "reply_length": 0.15
}


def calculate_confidence(
    query_types: list[str],
    drafted_reply: str
) -> float:
    """
    Dynamic confidence calculation supporting multi-label classification.
    """

    reply = drafted_reply.lower()

    base = min(
        BASE_SCORES.get(query_type, 0.60)
        for query_type in query_types
    )

    all_keywords = []

    for query_type in query_types:
        all_keywords.extend(
            QUERY_RULES.get(query_type, [])
        )

    all_keywords = list(set(all_keywords))

    if all_keywords:
        covered = sum(
            1 for keyword in all_keywords
            if keyword in reply
        )

        coverage = covered / len(all_keywords)

    else:
        coverage = 0.50

    length = len(drafted_reply.strip().split())

    if length < 8:
        len_score = 0.50

    elif 8 <= length <= 55:

        peak = 22
        stddev = 8

        gaussian = math.exp(
            -((length - peak) ** 2) /
            (2 * stddev ** 2)
        )

        len_score = 0.70 + (0.30 * gaussian)

    else:
        len_score = 0.50

    confidence = (
        (WEIGHTS["base"] * base) +
        (WEIGHTS["keyword_coverage"] * coverage) +
        (WEIGHTS["reply_length"] * len_score)
    )

    return round(
        max(0.0, min(1.0, confidence)),
        3
    )


def determine_action(
    query_types: list[str],
    confidence_score: float
) -> str:
    """
    Determine operational action.
    """

    if "complaint" in query_types:
        return "escalate"

    if confidence_score >= 0.85:
        return "auto_send"

    if confidence_score >= 0.60:
        return "agent_review"

    return "escalate"