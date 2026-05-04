# app/services/cache_service.py
from typing import Optional, Tuple

class CacheService:
    def __init__(self, redis_url: str = None):
        self.redis_url = redis_url
        print("⚠️ 使用内存缓存模式（无Redis）")
    
    async def get_exact(self, text: str) -> Optional[Tuple[int, float]]:
        return None
    
    async def set_exact(self, text: str, sentiment: int, confidence: float, ttl: int = 86400):
        pass
    
    async def get_user_quota(self, user_id: int, date: str) -> int:
        return 0
    
    async def incr_user_quota(self, user_id: int, date: str, count: int = 1) -> int:
        return count
    
    async def record_alert(self, review_id: str, hours: int = 24) -> bool:
        return True

cache_service = CacheService()