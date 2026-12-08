"""문서 업로드와 질의응답 API"""
import os
import uuid

from fastapi import (APIRouter, Depends, File, Form, HTTPException,
                     UploadFile)
from pydantic import BaseModel, Field
from sqlalchemy import text as sql_text
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.user import User
from app.routers.auth import get_current_user
from app.services import rag_service

router = APIRouter(prefix="/api/rag", tags=["rag"])
UPLOAD_DIR = "uploads"
MAX_MB = 20


class AskRequest(BaseModel):
    document_id: int
    question: str = Field(..., min_length=2, max_length=500)


@router.post("/documents", summary="PDF 업로드와 색인")
async def upload(file: UploadFile = File(...),
                 title: str = Form(...),
                 user: User = Depends(get_current_user),
                 db: Session = Depends(get_db)):
    """PDF를 올려 검색할 수 있게 색인한다"""
    if not (file.filename or "").lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="PDF 파일만 올릴 수 있습니다")

    content = await file.read()
    if len(content) > MAX_MB * 1024 * 1024:
        raise HTTPException(status_code=413,
                            detail="{}MB 이하만 올릴 수 있습니다".format(MAX_MB))

    os.makedirs(UPLOAD_DIR, exist_ok=True)
    saved = os.path.join(UPLOAD_DIR,
                         "{}_{}".format(uuid.uuid4().hex[:8], file.filename))
    with open(saved, "wb") as f:
        f.write(content)

    try:
        result = await rag_service.index_document(
            db, user.id, title, file.filename, saved)
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
    return result


@router.get("/documents", summary="내 문서 목록")
async def documents(user: User = Depends(get_current_user),
                    db: Session = Depends(get_db)):
    """내가 올린 문서 목록을 돌려준다"""
    rows = db.execute(sql_text(
        "SELECT id, title, page_count, chunk_count, created_at "
        "  FROM document WHERE user_id = :u ORDER BY id DESC"),
        {"u": user.id}).mappings().all()
    return {"documents": [dict(r) for r in rows]}


@router.post("/ask", summary="문서에 질문하기")
async def ask(body: AskRequest,
              user: User = Depends(get_current_user),
              db: Session = Depends(get_db)):
    """업로드한 문서를 근거로 답변을 생성한다"""
    return await rag_service.ask(db, body.document_id, body.question)
