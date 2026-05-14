from pydantic import BaseModel


class DraftedReplyResponse(BaseModel):
    message_id: str
    query_type: list[str]
    drafted_reply: str
    confidence_score: float
    action: str