"""비밀번호 해시와 JWT 토큰 처리"""
from datetime import datetime, timedelta, timezone
from typing import Any

from jose import JWTError, jwt
from passlib.context import CryptContext

from app.core.config import settings

# bcrypt 알고리즘으로 비밀번호를 해시한다
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password(plain: str) -> str:
    """평문 비밀번호를 해시 문자열로 바꾼다"""
    return pwd_context.hash(plain)


def verify_password(plain: str, hashed: str) -> bool:
    """입력한 비밀번호가 저장된 해시와 맞는지 확인한다"""
    return pwd_context.verify(plain, hashed)


def create_access_token(subject: str | int,
                        extra: dict[str, Any] | None = None) -> str:
    """사용자 식별자를 담은 JWT를 만든다"""
    now = datetime.now(timezone.utc)
    payload: dict[str, Any] = {
        "sub": str(subject),                 # 누구의 토큰인가
        "iat": int(now.timestamp()),         # 발급 시각
        "exp": int((now + timedelta(
            minutes=settings.jwt_expire_minutes)).timestamp()),
    }
    if extra:
        payload.update(extra)
    return jwt.encode(payload, settings.jwt_secret,
                      algorithm=settings.jwt_algorithm)


def decode_access_token(token: str) -> dict[str, Any] | None:
    """토큰을 검증하고 내용을 돌려준다. 실패하면 None"""
    try:
        return jwt.decode(token, settings.jwt_secret,
                          algorithms=[settings.jwt_algorithm])
    except JWTError:
        return None
