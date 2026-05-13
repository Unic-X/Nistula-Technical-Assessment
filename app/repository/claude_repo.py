import httpx
from app.config.config import ANTHROPIC_API_KEY, CLAUDE_MODEL


PROPERTY_CONTEXT = """
Property: Villa B1, Assagao, North Goa
Bedrooms: 3 | Max guests: 6 | Private pool: Yes
Check-in: 2pm | Check-out: 11am
Base rate: INR 18,000 per night (up to 4 guests)
Extra guest: INR 2,000 per night per person
WiFi password: Nistula@2024
Caretaker: Available 8am to 10pm
Chef on call: Yes, pre-booking required
Availability April 20-24: Available
Cancellation: Free up to 7 days before check-in
"""


class ClaudeRepository:

    async def generate_reply(self, unified_message):
        prompt = f"""
You are an AI guest relations assistant for Nistula Villas.

Guest Context:
{PROPERTY_CONTEXT}

Unified Message:
{unified_message.model_dump_json(indent=2)}

Instructions:
- Draft a warm and professional guest reply.
- Keep it concise.
- Mention availability/pricing/check-in info if relevant.
- If complaint, apologise empathetically.
"""

        headers = {
            "x-api-key": ANTHROPIC_API_KEY,
            "anthropic-version": "2023-06-01",
            "content-type": "application/json"
        }

        payload = {
            "model": CLAUDE_MODEL,
            "max_tokens": 300,
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        }

        async with httpx.AsyncClient(timeout=30.0) as client:
            response = await client.post(
                "https://api.anthropic.com/v1/messages",
                headers=headers,
                json=payload
            )

            response.raise_for_status()

            data = response.json()

            return data["content"][0]["text"]