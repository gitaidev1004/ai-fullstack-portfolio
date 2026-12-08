"""AI 채팅 API — 대화방, 스트리밍, 기록 저장"""
import json

from fastapi import APIRouter, Depends, HTTPException
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field
from sqlalchemy import text as sql_text
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.user import User
from app.routers.auth import get_current_user
from app.services.openai_service import openai_service

router = APIRouter(prefix="/api/chat", tags=["chat"])


class ChatRequest(BaseModel):
    message: str = Field(..., min_length=1, max_length=2000)
    room_id: int | None = Field(None, description="비우면 새 대화방 생성")


def _ensure_room(db: Session, user_id: int, room_id: int | None,
                 first_message: str) -> int:
    """대화방이 없으면 만들고, 있으면 그대로 쓴다"""
    if room_id:
        owner = db.execute(sql_text(
            "SELECT user_id FROM chat_room WHERE id = :r"),
            {"r": room_id}).scalar()
        if owner is None:
            raise HTTPException(status_code=404, detail="대화방이 없습니다")
        if owner != user_id:
            raise HTTPException(status_code=403, detail="내 대화방이 아닙니다")
        return room_id

    # 첫 메시지 앞부분을 제목으로 쓴다
    title = first_message[:30]
    return db.execute(sql_text(
        "INSERT INTO chat_room (user_id, title) VALUES (:u, :t) "
        "RETURNING id"), {"u": user_id, "t": title}).scalar_one()


def _save(db: Session, room_id: int, role: str, content: str,
          tokens: int = 0) -> None:
    db.execute(sql_text(
        "INSERT INTO chat_message (room_id, role, content, tokens) "
        "VALUES (:r, :ro, :c, :t)"),
        {"r": room_id, "ro": role, "c": content, "t": tokens})
    db.commit()


def _history(db: Session, room_id: int, limit: int = 10) -> list[dict]:
    """최근 대화를 OpenAI 형식으로 돌려준다"""
    rows = db.execute(sql_text(
        "SELECT role, content FROM chat_message "
        " WHERE room_id = :r ORDER BY id DESC LIMIT :n"),
        {"r": room_id, "n": limit}).mappings().all()
    return [{"role": r["role"], "content": r["content"]}
            for r in reversed(rows)]


@router.get("/rooms", summary="내 대화방 목록")
async def rooms(user: User = Depends(get_current_user),
                db: Session = Depends(get_db)):
    """내가 만든 대화방을 최근 순으로 돌려준다"""
    rows = db.execute(sql_text(
        "SELECT r.id, r.title, r.created_at, "
        "       (SELECT COUNT(*) FROM chat_message m "
        "         WHERE m.room_id = r.id) AS message_count "
        "  FROM chat_room r WHERE r.user_id = :u "
        " ORDER BY r.created_at DESC LIMIT 20"),
        {"u": user.id}).mappings().all()
    return {"rooms": [dict(r) for r in rows]}


@router.get("/rooms/{room_id}", summary="대화 내용 조회")
async def messages(room_id: int, user: User = Depends(get_current_user),
                   db: Session = Depends(get_db)):
    """대화방의 모든 말풍선을 순서대로 돌려준다"""
    owner = db.execute(sql_text(
        "SELECT user_id FROM chat_room WHERE id = :r"),
        {"r": room_id}).scalar()
    if owner != user.id:
        raise HTTPException(status_code=403, detail="내 대화방이 아닙니다")

    rows = db.execute(sql_text(
        "SELECT id, role, content, created_at FROM chat_message "
        " WHERE room_id = :r ORDER BY id"),
        {"r": room_id}).mappings().all()
    return {"room_id": room_id, "messages": [dict(r) for r in rows]}


@router.post("", summary="대화 요청 (전체 응답)")
async def chat(body: ChatRequest,
               user: User = Depends(get_current_user),
               db: Session = Depends(get_db)):
    """질문을 보내고 답변을 한 번에 받는다"""
    room_id = _ensure_room(db, user.id, body.room_id, body.message)
    history = _history(db, room_id)

    _save(db, room_id, "user", body.message)
    try:
        result = await openai_service.chat(body.message, history)
    except RuntimeError as exc:
        raise HTTPException(status_code=503, detail=str(exc)) from exc

    _save(db, room_id, "assistant", result["reply"],
          result["tokens"]["completion"])
    result["room_id"] = room_id
    return result


@router.post("/stream", summary="대화 요청 (스트리밍)")
async def chat_stream(body: ChatRequest,
                      user: User = Depends(get_current_user),
                      db: Session = Depends(get_db)):
    """답변을 생성되는 대로 조금씩 내려보낸다"""
    room_id = _ensure_room(db, user.id, body.room_id, body.message)
    _save(db, room_id, "user", body.message)

    async def event_source():
        collected = []
        # 첫 줄로 대화방 번호를 알려 준다
        yield "data: {}\n\n".format(
            json.dumps({"room_id": room_id}, ensure_ascii=False))
        try:
            async for piece in openai_service.chat_stream(body.message):
                collected.append(piece)
                yield "data: {}\n\n".format(
                    json.dumps({"delta": piece}, ensure_ascii=False))
        except Exception as exc:          # noqa: BLE001
            yield "data: {}\n\n".format(
                json.dumps({"error": str(exc)}, ensure_ascii=False))
        finally:
            answer = "".join(collected)
            if answer:
                _save(db, room_id, "assistant", answer)
            yield "data: [DONE]\n\n"

    return StreamingResponse(event_source(),
                             media_type="text/event-stream")
