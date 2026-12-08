import json
import re
import time
from pathlib import Path

from fastapi import APIRouter, HTTPException, Request
from pydantic import BaseModel, Field

router = APIRouter(prefix="/api/contact", tags=["contact"])

DATA = Path("data")
DATA.mkdir(exist_ok=True)
FILE = DATA / "messages.jsonl"       # 한 줄에 한 건씩 쌓는다

EMAIL = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

# 같은 사람이 연달아 보내는 것을 막기 위한 기록
_last_sent: dict[str, float] = {}
COOLDOWN = 60       # 초


class Message(BaseModel):
    name: str = Field(min_length=2, max_length=40)
    email: str = Field(max_length=120)
    content: str = Field(min_length=10, max_length=2000)
    website: str = ""        # 사람은 비워 두는 칸(아래 설명 참고)


@router.post("")
def create(msg: Message, request: Request):
    # 1) 자동 프로그램 거르기: 사람에게는 보이지 않는 칸이 채워져 있으면 무시
    if msg.website:
        return {"ok": True}          # 조용히 버린다

    # 2) 형식 확인
    if not EMAIL.match(msg.email):
        raise HTTPException(status_code=400, detail="이메일 형식이 올바르지 않습니다")

    # 3) 연속 전송 막기
    ip = request.client.host if request.client else "unknown"
    now = time.time()
    if now - _last_sent.get(ip, 0) < COOLDOWN:
        raise HTTPException(status_code=429, detail="잠시 후 다시 시도해 주세요")
    _last_sent[ip] = now

    # 4) 저장
    row = {
        "at": time.strftime("%Y-%m-%d %H:%M:%S"),
        "name": msg.name,
        "email": msg.email,
        "content": msg.content,
    }
    with FILE.open("a", encoding="utf-8") as f:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")

    return {"ok": True}
