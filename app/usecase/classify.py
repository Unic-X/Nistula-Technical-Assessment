QUERY_RULES = {
    "pre_sales_availability": [
        "available",
        "availability",
        "dates"
    ],
    "pre_sales_pricing": [
        "rate",
        "price",
        "pricing",
        "cost"
    ],
    "post_sales_checkin": [
        "check in",
        "wifi",
        "check-in",
        "check out",
        "checkout"
    ],
    "special_request": [
        "airport transfer",
        "early check",
        "chef"
    ],
    "complaint": [
        "not happy",
        "bad",
        "issue",
        "problem",
        "ac is not working",
        "complaint"
    ]
}


def classify_query(message: str) -> list[str]:
    """
    Multi-label classification.
    Returns all matching categories.
    """

    text = message.lower()

    matched_categories = []

    for category, keywords in QUERY_RULES.items():

        if any(keyword in text for keyword in keywords):
            matched_categories.append(category)

    if not matched_categories:
        return ["general_enquiry"]

    return matched_categories