import os
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

from chatbot.prompts import SYSTEM_PROMPT
from chatbot.rag import retrieve_context

# ---------------------------------------------------
# Load Environment Variables
# ---------------------------------------------------

env_path = Path(__file__).resolve().parent.parent / ".env"
load_dotenv(dotenv_path=env_path)

api_key = os.getenv("OPENROUTER_API_KEY")

print(f".env path: {env_path}")
print(f"API Key Loaded: {'Yes' if api_key else 'No'}")

if not api_key:
    raise ValueError(
        f"OPENROUTER_API_KEY not found.\nExpected .env at: {env_path}"
    )

client = OpenAI(
    api_key=api_key,
    base_url="https://openrouter.ai/api/v1",
)

# ---------------------------------------------------
# Free OpenRouter Models (Fallback Order)
# ---------------------------------------------------

MODELS = [
    "openai/gpt-oss-20b:free",
    "google/gemma-4-31b-it:free",
    "google/gemma-4-26b-a4b-it:free",
    "nvidia/nemotron-3-super-120b-a12b:free",
]

# ---------------------------------------------------
# Ask LLM
# ---------------------------------------------------

def ask_llm(user_message: str, history: list[str]) -> str:

    conversation = "\n".join(history)

    context, sources = retrieve_context(user_message)

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT,
        },
        {
            "role": "user",
            "content": f"""
Healthcare Knowledge Base

{context}

--------------------------------

Conversation History

{conversation}

--------------------------------

Current User Question

{user_message}

--------------------------------

Instructions

1. Use Healthcare Knowledge Base whenever possible.

2. If information is unavailable in the documents,
answer using general healthcare knowledge.

3. Never diagnose diseases.

4. Never prescribe medicines.

5. Recommend consulting a doctor whenever appropriate.

6. Keep answers concise and easy to understand.

7. Use bullet points whenever suitable.

8. Mention healthy lifestyle suggestions whenever relevant.

9. End EVERY response with:

⚠️ Disclaimer:
This chatbot provides educational information only and is not a substitute for professional medical advice.
"""
        },
    ]

    last_error = None

    for model in MODELS:

        try:

            print(f"Trying model -> {model}")

            response = client.chat.completions.create(
                model=model,
                messages=messages,
                temperature=0.3,
                max_tokens=700,
            )

            answer = response.choices[0].message.content

            source_text = "\n".join([f"• {s}" for s in sources])

            answer += (
                "\n\n---"
                "\n📚 **Knowledge Sources**\n"
                f"{source_text}"
                f"\n\n🤖 **Model Used:** {model}"
            )

            return answer

        except Exception as e:

            print(f"{model} failed -> {e}")

            last_error = e

            continue

    return (
        "❌ All available free OpenRouter models are currently unavailable.\n\n"
        "Possible reasons:\n"
        "- Free model rate limit exceeded\n"
        "- Provider temporarily busy\n"
        "- OpenRouter free capacity exhausted\n\n"
        f"Last Error:\n{last_error}"
    )