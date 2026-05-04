# backend/app/config.py
from pydantic_settings import BaseSettings
from pydantic import ConfigDict
from typing import Optional

class Settings(BaseSettings):
    # 应用配置
    APP_NAME: str = "稳链护航舆情分析API"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = False
    
    # 数据库配置（优先使用PostgreSQL，没有则SQLite）
    DATABASE_URL: str = "sqlite+aiosqlite:///./saas.db"
    # DATABASE_URL: str = "postgresql+asyncpg://user:pass@localhost:5432/saas"
    
    # Redis配置
    REDIS_URL: str = "redis://localhost:6379/0"
    
    # JWT配置
    SECRET_KEY: str = "your-secret-key-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7  # 7天
    
    # 模型配置
    MODEL_PATH: str = "models/model_best.pt"
    WORD2IDX_PATH: str = "models/word2idx.pt"
    MAX_SEQ_LEN: int = 128
    EMBEDDING_DIM: int = 128
    
    # 预警配置
    DEFAULT_DINGTALK_WEBHOOK: Optional[str] = None
    DEFAULT_WECOM_WEBHOOK: Optional[str] = None
    
    # 套餐配额（每日调用次数）
    QUOTA_FREE: int = 100
    QUOTA_PRO: int = 5000
    QUOTA_BUSINESS: int = 50000
    
    model_config = ConfigDict(env_file=".env", env_file_encoding="utf-8")

settings = Settings()