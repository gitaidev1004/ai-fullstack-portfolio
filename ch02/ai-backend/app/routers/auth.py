"""인증 API — 가입, 로그인, 내 정보 (DB 연동 버전)"""
from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.config import settings
from app.core.security import (create_access_token, decode_access_token,
                               hash_password, verify_password)
from app.db.session import get_db
from app.models.user import User
from app.schemas.auth import (LoginRequest, RegisterRequest, TokenResponse,
                              UserResponse)

router = APIRouter(prefix="/api/auth", tags=["auth"])
bearer = HTTPBearer(auto_error=False)


@router.post("/register", response_model=UserResponse,
             status_code=status.HTTP_201_CREATED, summary="회원 가입")
async def register(body: RegisterRequest, db: Session = Depends(get_db)):
    """새 사용자를 등록한다"""
    exists = db.scalar(select(User).where(User.email == body.email))
    if exists:
        raise HTTPException(status_code=409,
                            detail="이미 가입된 이메일입니다")

    user = User(
        email=body.email,
        username=body.username,
        password_hash=hash_password(body.password),
        role="USER",
    )
    db.add(user)
    db.commit()
    db.refresh(user)          # DB가 채운 id, created_at 을 다시 읽는다
    return user


@router.post("/login", response_model=TokenResponse,
             summary="로그인 — 토큰 발급")
async def login(body: LoginRequest, db: Session = Depends(get_db)):
    """이메일과 비밀번호를 확인하고 토큰을 발급한다"""
    user = db.scalar(select(User).where(User.email == body.email))
    if not user or not verify_password(body.password, user.password_hash):
        raise HTTPException(status_code=401,
                            detail="이메일 또는 비밀번호가 올바르지 않습니다")
    if not user.is_active:
        raise HTTPException(status_code=403, detail="비활성화된 계정입니다")

    token = create_access_token(user.id, {"role": user.role})
    return TokenResponse(
        access_token=token,
        expires_in=settings.jwt_expire_minutes * 60,
        user=UserResponse.model_validate(user),
    )


async def get_current_user(
        cred: HTTPAuthorizationCredentials | None = Depends(bearer),
        db: Session = Depends(get_db)) -> User:
    """토큰을 검사해 사용자 객체를 돌려준다"""
    if cred is None:
        raise HTTPException(status_code=401, detail="토큰이 필요합니다")

    payload = decode_access_token(cred.credentials)
    if payload is None:
        raise HTTPException(status_code=401,
                            detail="토큰이 만료되었거나 올바르지 않습니다")

    user = db.get(User, int(payload.get("sub", 0)))
    if user is None:
        raise HTTPException(status_code=401,
                            detail="사용자를 찾을 수 없습니다")
    return user


def require_admin(user: User = Depends(get_current_user)) -> User:
    """관리자 권한이 필요한 API에서 사용한다"""
    if user.role != "ADMIN":
        raise HTTPException(status_code=403, detail="관리자만 접근할 수 있습니다")
    return user


@router.get("/me", response_model=UserResponse,
            summary="내 정보 조회 (토큰 필요)")
async def me(user: User = Depends(get_current_user)):
    """토큰으로 식별된 사용자 정보를 돌려준다"""
    return user
