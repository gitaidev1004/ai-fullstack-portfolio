"""블로그 생성 API"""
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field

from app.models.user import User
from app.routers.auth import get_current_user
from app.services import blog_service

router = APIRouter(prefix="/api/blog", tags=["blog"])


class OutlineRequest(BaseModel):
    topic: str = Field(..., min_length=2, max_length=100)
    audience: str = Field("주니어 개발자", max_length=50)
    tone: str = Field("friendly", description="friendly, formal, concise")


class ArticleRequest(OutlineRequest):
    outline: str = Field(..., min_length=10)


@router.post("/outline", summary="개요 생성")
async def outline(body: OutlineRequest,
                  user: User = Depends(get_current_user)):
    """주제를 받아 소제목 5개를 만든다"""
    try:
        text = await blog_service.make_outline(
            body.topic, body.audience, body.tone)
    except Exception as exc:          # noqa: BLE001
        raise HTTPException(status_code=503, detail=str(exc)) from exc

    return {
        "topic": body.topic,
        "raw": text,
        "items": blog_service.parse_outline(text),
    }


@router.post("/article", summary="본문 생성")
async def article(body: ArticleRequest,
                  user: User = Depends(get_current_user)):
    """개요를 받아 본문 초안을 만든다"""
    text = await blog_service.make_article(
        body.topic, body.outline, body.audience, body.tone)
    return {"topic": body.topic, "markdown": text,
            "length": len(text)}
