"""AI 백엔드 진입점 (2장 완성본)"""
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.db.session import check_connection
from app.routers import ai, auth, chat, rag


@asynccontextmanager
async def lifespan(app: FastAPI):
    """서버 시작과 종료 시 한 번씩 실행된다"""
    print("[시작] {} v{}".format(settings.app_name, settings.app_version))
    print("[DB] 접속 확인:", "성공" if check_connection() else "실패")
    yield
    print("[종료] 리소스를 정리했습니다.")


app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="FastAPI 기반 AI 백엔드 — 인증, 대화, 문서 질의응답",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[settings.frontend_url, settings.backend_url],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(chat.router)
app.include_router(ai.router)
app.include_router(rag.router)


@app.get("/", tags=["default"], summary="루트 — 서비스 정보")
async def root():
    """서비스 이름과 버전을 돌려준다"""
    return {"service": settings.app_name, "version": settings.app_version,
            "docs": "/docs"}


@app.get("/api/health", tags=["default"], summary="헬스 체크")
async def health():
    """서버와 데이터베이스 상태를 돌려준다"""
    return {"status": "UP", "service": "ai-backend",
            "database": "UP" if check_connection() else "DOWN"}
