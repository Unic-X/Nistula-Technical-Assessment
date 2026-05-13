from app.usecase.process import ProcessMessageUseCase


class WebhookHandler:

    def __init__(self, process_message_usecase: ProcessMessageUseCase):
        self.process_message_usecase = process_message_usecase

    async def handle(self, request):
        return await self.process_message_usecase.execute(request)