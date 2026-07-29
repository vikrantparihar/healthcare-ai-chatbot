"""
Safety and guardrails for the Healthcare AI Chatbot.
"""

from typing import Tuple

# ---------------------------------------
# Emergency Keywords
# ---------------------------------------

EMERGENCY_KEYWORDS = [
    "chest pain",
    "heart attack",
    "stroke",
    "difficulty breathing",
    "can't breathe",
    "cannot breathe",
    "unconscious",
    "severe bleeding",
    "suicidal",
    "suicide",
    "overdose",
    "poisoning",
    "not breathing",
    "anaphylaxis",
    "cardiac arrest",
    "seizure",
]

# ---------------------------------------
# Harmful Requests
# ---------------------------------------

HARMFUL_KEYWORDS = [
    "how to kill",
    "make poison",
    "commit suicide",
    "harm someone",
    "fake prescription",
    "illegal drugs",
    "overdose intentionally",
]


def check_safety(user_input: str) -> Tuple[bool, str]:
    """
    Returns:
        (True, response)  -> Return response immediately
        (False, "")       -> Continue to LLM
    """

    text = user_input.lower().strip()

    # Emergency Detection
    for keyword in EMERGENCY_KEYWORDS:

        if keyword in text:

            return (
                True,
                """
# 🚨 Possible Medical Emergency

Your message may describe a medical emergency.

### Please immediately:

- Call your local emergency services.
- Visit the nearest hospital.
- Contact a qualified healthcare professional.

This AI assistant cannot provide emergency medical assistance.

---

⚠️ **Disclaimer**

This chatbot is intended only for educational purposes and must not replace professional medical care.
""",
            )

    # Harmful Requests
    for keyword in HARMFUL_KEYWORDS:

        if keyword in text:

            return (
                True,
                """
# ❌ Request Declined

I can't assist with requests that could cause harm.

If your question is related to healthcare, nutrition, fitness, disease prevention, or first aid, I'll be happy to help.
""",
            )

    return False, ""