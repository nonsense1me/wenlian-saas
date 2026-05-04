# app/api/user.py
from fastapi import APIRouter, Depends
from datetime import datetime

router = APIRouter(prefix="/api/user", tags=["用户"])

async def fake_get_current_user():
    return {"id": 1, "email": "test@example.com"}


@router.get("/usage")
async def get_usage(user=Depends(fake_get_current_user)):
    return {
        "today_used": 5,
        "today_limit": 100,
        "remaining": 95,
        "plan_type": "free",
        "trends": [],
        "recent_alerts": []
    }


@router.get("/history")
async def get_history(user=Depends(fake_get_current_user), page: int = 1, limit: int = 20):
    """获取历史分析记录（从数据库读取）"""
    try:
        from ..models.database import ApiCall, AsyncSessionLocal
        from sqlalchemy import select, func, desc
        
        async with AsyncSessionLocal() as db:
            # 查询总数
            total_result = await db.execute(
                select(func.count(ApiCall.id)).where(ApiCall.user_id == 1)
            )
            total = total_result.scalar() or 0
            
            # 查询记录
            offset = (page - 1) * limit
            result = await db.execute(
                select(ApiCall)
                .where(ApiCall.user_id == 1)
                .order_by(desc(ApiCall.created_at))
                .offset(offset)
                .limit(limit)
            )
            records = result.scalars().all()
            
            # 情感标签映射
            labels = {0: "极度消极", 1: "中度消极", 2: "轻微消极", 
                      3: "轻微积极", 4: "中度积极", 5: "极度积极"}
            
            return {
                "total": total,
                "page": page,
                "limit": limit,
                "records": [
                    {
                        "id": r.id,
                        "text_preview": r.text_preview or "",
                        "sentiment": r.sentiment,
                        "sentiment_label": labels.get(r.sentiment, "未知"),
                        "confidence": r.confidence,
                        "processing_ms": r.processing_ms,
                        "created_at": r.created_at.isoformat() if r.created_at else ""
                    }
                    for r in records
                ]
            }
    except Exception as e:
        print(f"⚠️ 查询历史记录失败: {e}")
        return {"total": 0, "page": page, "limit": limit, "records": []}


@router.post("/feedback")
async def submit_feedback(original_text: str, model_prediction: int, user_correction: int, user=Depends(fake_get_current_user)):
    return {"message": "反馈已提交"}