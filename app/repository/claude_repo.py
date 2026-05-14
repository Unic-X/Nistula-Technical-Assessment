import httpx

from app.config.config import ANTHROPIC_API_KEY, CLAUDE_MODEL
from app.models.unified_message import UnifiedMessage
from app.repository.prompts import build_guest_reply_prompt


class ClaudeRepository:
    async def generate_reply(self, unified_message: UnifiedMessage) -> str:
        prompt = build_guest_reply_prompt(unified_message)

        headers = {
            "x-api-key": ANTHROPIC_API_KEY,
            "anthropic-version": "2023-06-01",
            "content-type": "application/json",
        }

        payload = {
            "model": CLAUDE_MODEL,
            "max_tokens": 300,
            "messages": [
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
        }

        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.post(
                "https://api.anthropic.com/v1/messages",
                headers=headers,
                json=payload,
            )

            if response.status_code != 200:
                print("STATUS:", response.status_code)
                print("RESPONSE:", response.text)

            response.raise_for_status()

            data = response.json()

            return data["content"][0]["text"]
