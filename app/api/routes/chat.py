from fastapi import APIRouter, HTTPException

from app.schemas import (
    ChatRequest,
    ChatResponse,
    ClearRequest,
)
from app.services.chat_service import ChatService


router = APIRouter()

_chat_service = ChatService()


@router.get("/health")
async def health():
    return {"status": "ok"}


@router.post("/api/chat", response_model=ChatResponse)
async def chat(req: ChatRequest):

    if not req.message.strip():
        raise HTTPException(
            status_code=400,
            detail="message cannot be empty",
        )

    try:
        result = await _chat_service.process_message(
            conversation_id=req.contact_id,
            user_id=req.contact_id,
            user_query=req.message,
        )
    except Exception as e:
        raise HTTPException(status_code=502, detail=str(e))

    # ChatService returns {"response": ..., "used_rag": ..., ...}
    # Frontend expects {"reply": ...}
    return ChatResponse(reply=result["response"])


@router.delete("/api/history")
async def clear_history(req: ClearRequest):

    await _chat_service.clear_history(
        conversation_id=req.contact_id
    )
    return {"cleared": req.contact_id}


@router.get("/api/history/{contact_id}")
async def get_history(contact_id: str):

    msgs = await _chat_service.get_history(
        conversation_id=contact_id
    )
    return {
        "contact_id": contact_id,
        "message_count": len(msgs),
        "messages": [
            {
                "role": m["role"],
                "content": m["content"],
            }
            for m in msgs
        ],
    }
