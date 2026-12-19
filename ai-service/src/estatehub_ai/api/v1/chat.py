from fastapi import APIRouter
from estatehub_ai.schemas.chat import ChatRequest, ChatResponse
from estatehub_ai.services.chat_service import process_chat

router = APIRouter()


@router.post("/chat", response_model=ChatResponse)
def chat(request : ChatRequest):

    response = process_chat(request.message)
    return response
