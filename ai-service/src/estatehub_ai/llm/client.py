from groq import Groq
from estatehub_ai.core.config import settings

client = Groq(
    api_key=settings.GROQ_API_KEY
)

def generate_response(message: str) -> str:
    completion = client.chat.completions.create(
        model=settings.GROQ_MODEL,
        messages=[
            {
                "role":"user",
                "content": message
            }
        ],
        temperature=0.2,
        max_tokens=1024

    )

    return completion.choices[0].message.content or ""