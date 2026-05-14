import httpx

from app.config.config import GROQ_API_KEY, GROQ_MODEL
from app.models.unified_message import UnifiedMessage
from app.repository.prompts import build_guest_reply_prompt


class GroqRepository:

    async def generate_reply(
        self,
        unified_message: UnifiedMessage
    ) -> str:

        prompt = build_guest_reply_prompt(
            unified_message
        )

        headers = {
            "Authorization": f"Bearer {GROQ_API_KEY}",
            "Content-Type": "application/json",
        }

        payload = {
            "model": GROQ_MODEL,
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "temperature": 0.4,
            "max_tokens": 300,
        }

        try:

            async with httpx.AsyncClient(
                timeout=30.0
            ) as client:

                response = await client.post(
                    "https://api.groq.com/openai/v1/chat/completions",
                    headers=headers,
                    json=payload,
                )

                if response.status_code != 200:
                    print("STATUS:", response.status_code)
                    print("RESPONSE:", response.text)

                response.raise_for_status()

                data = response.json()

                return (
                    data["choices"][0]
                    ["message"]["content"]
                    .strip()
                )

        except httpx.TimeoutException:

            return (
                "We are currently experiencing delays "
                "in generating automated replies. "
                "A guest relations agent will assist shortly."
            )

        except Exception as e:

            print("Groq API Error:", str(e))

            return (
                "We are currently unable to generate "
                "an automated response. "
                "A guest relations agent will assist shortly."
            )