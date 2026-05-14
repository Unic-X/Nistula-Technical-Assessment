from typing import Protocol

from app.models.unified_message import UnifiedMessage


class ReplyRepository(Protocol):
    async def generate_reply(self, unified_message: UnifiedMessage) -> str: ...
