def classify_query(message: str) -> str:
    text = message.lower()

    if any(word in text for word in [
        "available",
        "availability",
        "dates"
    ]):
        return "pre_sales_availability"

    if any(word in text for word in [
        "rate",
        "price",
        "pricing",
        "cost"
    ]):
        return "pre_sales_pricing"

    if any(word in text for word in [
        "check in",
        "wifi",
        "check-in",
        "check out",
        "checkout"
    ]):
        return "post_sales_checkin"

    if any(word in text for word in [
        "airport transfer",
        "early check",
        "chef"
    ]):
        return "special_request"

    if any(word in text for word in [
        "not happy",
        "bad",
        "issue",
        "problem",
        "ac is not working",
        "complaint"
    ]):
        return "complaint"

    return "general_enquiry"