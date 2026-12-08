"""인증 관련 요청·응답 형식"""
from datetime import datetime

from pydantic import BaseModel, EmailStr, Field


class RegisterRequest(BaseModel):
    """회원 가입 요청"""
    email: EmailStr = Field(..., description="로그인에 사용할 이메일")
    username: str = Field(..., min_length=2, max_length=30)
    password: str = Field(..., min_length=8, max_length=64,
                          description="8자 이상")


class LoginRequest(BaseModel):
    """로그인 요청"""
    email: EmailStr
    password: str


class UserResponse(BaseModel):
    """사용자 정보 응답 (비밀번호는 절대 포함하지 않는다)"""
    id: int
    email: EmailStr
    username: str
    role: str
    created_at: datetime

    model_config = {"from_attributes": True}   # ORM 객체에서 변환 허용


class TokenResponse(BaseModel):
    """로그인 성공 응답"""
    access_token: str
    token_type: str = "bearer"
    expires_in: int
    user: UserResponse
