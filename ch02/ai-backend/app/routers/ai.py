"""LangChain 기반 AI 기능 API"""
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field

from app.models.user import User
from app.routers.auth import get_current_user
from app.services import chain_service

router = APIRouter(prefix="/api/ai", tags=["ai"])


class OutlineRequest(BaseModel):
    topic: str = Field(..., min_length=2, max_length=100)
    audience: str = Field("주니어 개발자", max_length=50)


class SummaryRequest(BaseModel):
    content: str = Field(..., min_length=20, max_length=20000)
    sentences: int = Field(3, ge=1, le=10)


class AnalyzeRequest(BaseModel):
    content: str = Field(..., min_length=5, max_length=10000)


@router.post("/outline", summary="블로그 개요 생성")
async def outline(body: OutlineRequest,
                  user: User = Depends(get_current_user)):
    """주제를 받아 글의 개요를 만든다"""
    try:
        text = await chain_service.make_outline(body.topic, body.audience)
    except Exception as exc:          # noqa: BLE001
        raise HTTPException(status_code=503, detail=str(exc)) from exc
    return {"topic": body.topic, "outline": text}


@router.post("/summary", summary="문서 요약")
async def summary(body: SummaryRequest,
                  user: User = Depends(get_current_user)):
    """긴 글을 지정한 문장 수로 요약한다"""
    text = await chain_service.summarize(body.content, body.sentences)
    return {"sentences": body.sentences, "summary": text}


@router.post("/analyze", summary="감성·키워드 분석")
async def analyze(body: AnalyzeRequest,
                  user: User = Depends(get_current_user)):
    """감성과 키워드를 JSON으로 분석한다"""
    return await chain_service.analyze(body.content)
