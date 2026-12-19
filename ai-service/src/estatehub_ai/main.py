from fastapi import FastAPI

from estatehub_ai.api.v1.health import router as health_router
from estatehub_ai.api.v1.chat import router as chat_router

app = FastAPI(
    title="EstateHub AI Service",
    description="AI chatbot and Simple RAG service for EstateHub",
    version="0.1.0"
)


app.include_router(health_router)
app.include_router(chat_router)


@app.get("/")
def root():
    return {
        "message": "Welcome to EstateHub AI Service"
    }