from estatehub_ai.llm.client import generate_response

def process_chat(message: str):
    reply = generate_response(message)
    return {
        "message": message,
        "reply": reply,
    }