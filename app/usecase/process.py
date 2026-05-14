import uuid

from app.models.unified_message import UnifiedMessage
from app.models.response_model import DraftedReplyResponse
from app.repository.reply_repository import ReplyRepository

from app.usecase.classify import classify_query

from app.usecase.confidence import (
    calculate_confidence,
    determine_action
)


class ProcessMessageUseCase:

    def __init__(self, reply_repository: ReplyRepository):
        self.reply_repository = reply_repository

    async def execute(self, request):

        query_types = classify_query(
            request.message
        )

        unified_message = UnifiedMessage(
            message_id=str(uuid.uuid4()),
            source=request.source,
            guest_name=request.guest_name,
            message_text=request.message,
            timestamp=request.timestamp,
            booking_ref=request.booking_ref,
            property_id=request.property_id,
            query_type=query_types
        )

        drafted_reply = await self.reply_repository.generate_reply(
            unified_message
        )

        confidence_score = calculate_confidence(
            query_types=query_types,
            drafted_reply=drafted_reply
        )

        action = determine_action(
            query_types=query_types,
            confidence_score=confidence_score
        )

        return DraftedReplyResponse(
            message_id=unified_message.message_id,
            query_type=query_types,
            drafted_reply=drafted_reply,
            confidence_score=confidence_score,
            action=action
        )