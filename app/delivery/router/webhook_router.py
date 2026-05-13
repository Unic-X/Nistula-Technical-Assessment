from fastapi import APIRouter, Depends

from app.models.request_model import WebhookMessageRequest
from app.models.response_model import DraftedReplyResponse
from app.di.container import get_webhook_handler

router = APIRouter()


@router.post(
    "/webhook/message",
    response_model=DraftedReplyResponse
)
async def webhook_message(
    request: WebhookMessageRequest,
    handler=Depends(get_webhook_handler)
):
    return await handler.handle(request)