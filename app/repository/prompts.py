from app.models.unified_message import UnifiedMessage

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

COMMON_INSTRUCTIONS = """
- Draft a warm and professional guest reply.
- Keep it concise.
- Mention availability/pricing/check-in info if relevant.
- If complaint, apologise empathetically.
"""

LATE_NIGHT_COMPLAINT_INSTRUCTIONS = """
Check if the guest is messaging after 10pm.
- Make sure to keep the message very short since it's late at night. Under 100 words.
- Begin by sincerely acknowledging the guest's frustration and asking for details about the issues they faced.
- Assess whether the problem (e.g., cleanliness, Wi-Fi, AC, noise) can be fixed immediately by the host and offer prompt solutions if possible.
- If the issue cannot be resolved right away, check if another room or unit in the same property is available and offer this to minimize disruption.
- If the guest prefers to leave or no alternatives are available onsite, proactively suggest nearby properties managed by Nistula AI that match the guest's needs, urgency, and preferences.
- Assist in coordinating a seamless transition: update previous bookings, inform the host, handle any necessary refunds, and ensure the guest has a confirmed alternative stay before their checkout.
"""


def build_guest_reply_prompt(unified_message: UnifiedMessage) -> str:
    if unified_message.timestamp.hour >= 22 or unified_message.timestamp.hour < 6:
        instructions = LATE_NIGHT_COMPLAINT_INSTRUCTIONS
    else:
        instructions = COMMON_INSTRUCTIONS
    return f"""

You are an AI guest relations assistant for Nistula Villas.

Common Instruction:
{instructions}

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
