"""AI 채팅 API"""
from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field

from app.models.user import User
from app.routers.auth import get_current_user
from app.services.openai_service import OpenAIService, openai_service

router = APIRouter(prefix="/api/chat", tags=["chat"])


class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1, max_length=2000)
    model: str | None = Field(None, description="비우면 기본 모델 사용")


class ChatResponse(BaseModel):
    reply: str
    model: str
    tokens: dict
    elapsed_ms: int


@router.post("", response_model=ChatResponse, summary="AI 대화 요청")
async def chat(body: ChatRequest,
               user: User = Depends(get_current_user)):
    """질문을 보내고 전체 답변을 한 번에 받는다"""
    service = OpenAIService(body.model) if body.model else openai_service
    try:
        result = await service.chat(body.message)
    except RuntimeError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    return result


@router.post("/stream", summary="AI 대화 요청 (스트리밍)")
async def chat_stream(body: ChatRequest,
                      user: User = Depends(get_current_user)):
    """답변을 생성되는 대로 조금씩 내려보낸다"""

    async def event_source():
        try:
            async for piece in openai_service.chat_stream(body.message):
                yield "data: {}\n\n".format(piece.replace("\n", "\\n"))
            yield "data: [DONE]\n\n"
        except Exception as exc:          # noqa: BLE001
            yield "data: [ERROR] {}\n\n".format(exc)

    return StreamingResponse(event_source(),
                             media_type="text/event-stream")
