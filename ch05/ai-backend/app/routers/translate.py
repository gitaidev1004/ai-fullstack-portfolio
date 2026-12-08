"""번역 API"""
from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field

from app.models.user import User
from app.routers.auth import get_current_user
from app.services import translate_service

router = APIRouter(prefix="/api/translate", tags=["translate"])


class TranslateRequest(BaseModel):
    content: str = Field(..., min_length=1, max_length=6000)
    source: str = Field("ko", max_length=5)
    target: str = Field("en", max_length=5)
    domain: str = Field("it", description="it, biz, none")


@router.get("/languages", summary="지원 언어와 용어집 목록")
async def languages():
    """화면의 선택 상자를 채우는 데 사용한다"""
    return {
        "languages": [{"code": k, "name": v}
                      for k, v in translate_service.LANGUAGES.items()],
        "domains": [{"code": "it", "name": "IT 기술"},
                    {"code": "biz", "name": "비즈니스"},
                    {"code": "none", "name": "사용 안 함"}],
    }


@router.post("", summary="번역 실행")
async def translate(body: TranslateRequest,
                    user: User = Depends(get_current_user)):
    """용어집을 적용해 번역한다"""
    return await translate_service.translate(
        body.content, body.source, body.target, body.domain)
