# app/api/auth.py
from fastapi import APIRouter, Depends
from pydantic import BaseModel, EmailStr, Field
from typing import Optional
import uuid

router = APIRouter(prefix="/api/auth", tags=["认证"])

# 临时用户依赖
async def fake_get_current_user():
    return {"id": 1, "email": "test@example.com"}

class RegisterRequest(BaseModel):
    email: EmailStr
    password: str = Field(..., min_length=6)
    company_name: Optional[str] = None

class RegisterResponse(BaseModel):
    id: int
    email: str
    api_key: str
    plan_type: str
    access_token: str

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

class LoginResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user_id: int
    email: str
    plan_type: str
    api_key: str


@router.post("/register", response_model=RegisterResponse)
async def register(request: RegisterRequest):
    api_key = str(uuid.uuid4()).replace('-', '')[:32]
    return RegisterResponse(
        id=1,
        email=request.email,
        api_key=api_key,
        plan_type="free",
        access_token="fake_token"
    )


@router.post("/login", response_model=LoginResponse)
async def login(request: LoginRequest):
    return LoginResponse(
        access_token="fake_token",
        user_id=1,
        email=request.email,
        plan_type="free",
        api_key="test_key"
    )


@router.get("/me")
async def get_me(user=Depends(fake_get_current_user)):
    return {
        "id": 1,
        "email": "test@example.com",
        "company_name": "测试公司",
        "plan_type": "free",
        "daily_limit": 100,
        "api_key": "test_key",
        "dingtalk_webhook": None,
        "wecom_webhook": None,
        "email_notify": False,
        "notify_email": None
    }