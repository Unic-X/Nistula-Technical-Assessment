from app.repository.claude_repo import ClaudeRepository
from app.usecase.process import ProcessMessageUseCase
from app.delivery.handler.webhook_handler import WebhookHandler


def get_webhook_handler():
    claude_repository = ClaudeRepository()

    process_message_usecase = ProcessMessageUseCase(
        claude_repository
    )

    return WebhookHandler(process_message_usecase)