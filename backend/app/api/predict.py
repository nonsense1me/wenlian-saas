# app/api/predict.py
from fastapi import APIRouter, Depends
from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime
import time
import random

router = APIRouter(prefix="/api/v1", tags=["预测"])

# 临时用户依赖
async def fake_get_current_user():
    from ..models.database import User
    user = User()
    user.id = 1
    user.email = "test@example.com"
    user.api_key = "test_key"
    user.plan_type = "free"
    user.daily_limit = 100
    return user

class PredictRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=5000)
    skip_cache: bool = False

class PredictResponse(BaseModel):
    sentiment: int
    label: str
    emoji: str
    confidence: float
    processing_ms: float
    from_cache: bool
    created_at: Optional[str] = None

SENTIMENT_LABELS = {
    0: {"name": "极度消极", "emoji": "😡"},
    1: {"name": "中度消极", "emoji": "😞"},
    2: {"name": "轻微消极", "emoji": "🙁"},
    3: {"name": "轻微积极", "emoji": "🙂"},
    4: {"name": "中度积极", "emoji": "😊"},
    5: {"name": "极度积极", "emoji": "🎉"}
}


@router.post("/predict", response_model=PredictResponse)
async def predict(request: PredictRequest, user=Depends(fake_get_current_user)):
    """单条文本情感分析（带记录保存）"""
    start_time = time.time()
    
    # 随机返回情感结果
    sentiment = random.randint(0, 5)
    confidence = round(random.uniform(0.7, 0.99), 4)
    processing_ms = round((time.time() - start_time) * 1000, 2)
    now = datetime.now().isoformat()
    
    # 保存到数据库（模拟）
    try:
        from ..models.database import ApiCall, AsyncSessionLocal
        async with AsyncSessionLocal() as db:
            api_call = ApiCall(
                user_id=user.id,
                api_key=user.api_key,
                endpoint="/predict",
                text_preview=request.text[:100],
                sentiment=sentiment,
                confidence=confidence,
                processing_ms=processing_ms,
                created_at=datetime.now()
            )
            db.add(api_call)
            await db.commit()
        print(f"✅ 记录已保存: {request.text[:30]}... -> {SENTIMENT_LABELS[sentiment]['name']}")
    except Exception as e:
        print(f"⚠️ 保存记录失败: {e}")
    
    return PredictResponse(
        sentiment=sentiment,
        label=SENTIMENT_LABELS[sentiment]["name"],
        emoji=SENTIMENT_LABELS[sentiment]["emoji"],
        confidence=confidence,
        processing_ms=processing_ms,
        from_cache=False,
        created_at=now
    )


@router.post("/batch_predict")
async def batch_predict(request: PredictRequest, user=Depends(fake_get_current_user)):
    """批量预测（简化版）"""
    return await predict(request, user)