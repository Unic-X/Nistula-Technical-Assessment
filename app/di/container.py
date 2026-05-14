from app.repository.groq_repo import GroqRepository
from app.repository.reply_repository import ReplyRepository
from app.usecase.process import ProcessMessageUseCase
from app.delivery.handler.webhook_handler import WebhookHandler


def get_reply_repository() -> ReplyRepository:
    return GroqRepository()

def get_webhook_handler():
    reply_repository = get_reply_repository()

    process_message_usecase = ProcessMessageUseCase(
        reply_repository
    )

    return WebhookHandler(process_message_usecase)