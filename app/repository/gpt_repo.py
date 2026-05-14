import httpx

from app.config.config import GPT_API_KEY, GPT_MODEL
from app.models.unified_message import UnifiedMessage
from app.repository.prompts import build_guest_reply_prompt


class GptRepository:
    async def generate_reply(self, unified_message: UnifiedMessage) -> str:
        prompt = build_guest_reply_prompt(unified_message)

        headers = {
            "Authorization": f"Bearer {GPT_API_KEY}",
            "Content-Type": "application/json",
        }

        payload = {
            "model": GPT_MODEL,
            "max_tokens": 300,
            "messages": [{"role": "user", "content": prompt}],
        }

        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.post(
                "https://api.openai.com/v1/chat/completions",
                headers=headers,
                json=payload,
            )

            if response.status_code != 200:
                print("STATUS:", response.status_code)
                print("RESPONSE:", response.text)

            response.raise_for_status()

            data = response.json()
            return data["choices"][0]["message"]["content"]
