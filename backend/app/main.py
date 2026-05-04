# backend/app/main.py
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import RedirectResponse
import os

from .config import settings
from .models.database import init_db
from .services.model_service import model_service
from .api import predict, auth, user


@asynccontextmanager
async def lifespan(app: FastAPI):
    """应用生命周期管理"""
    print("🚀 正在启动稳链护航舆情分析服务...")
    
    # 初始化数据库
    await init_db()
    print("✅ 数据库连接成功")
    
    # 加载模型
    await model_service.initialize(
        model_path=settings.MODEL_PATH,
        word2idx_path=settings.WORD2IDX_PATH,
        max_len=settings.MAX_SEQ_LEN
    )
    
    print(f"✅ 服务启动完成 | 环境: {'生产' if not settings.DEBUG else '开发'}")
    
    yield
    
    print("👋 服务正在关闭...")


# 创建应用
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="基于轻量化TextCNN的中英双语情感分析服务 | 稳链护航跨境电商舆情卫士",
    lifespan=lifespan
)

# CORS配置（允许前端调用）
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 挂载前端静态文件
frontend_path = os.path.join(os.path.dirname(__file__), "../../frontend")
if os.path.exists(frontend_path):
    app.mount("/frontend", StaticFiles(directory=frontend_path, html=True), name="frontend")
    print(f"✅ 前端静态文件已挂载: {frontend_path}")
else:
    print(f"⚠️ 前端目录不存在: {frontend_path}")

# 根路径重定向到前端页面
@app.get("/")
async def root():
    return RedirectResponse(url="/frontend/index.html")

# 兼容旧的 dashboard 路径
@app.get("/dashboard.html")
async def dashboard_redirect():
    return RedirectResponse(url="/frontend/dashboard.html")

# 注册路由
app.include_router(auth.router)
app.include_router(user.router)
app.include_router(predict.router)


# 健康检查
@app.get("/health")
async def health():
    return {"status": "ok", "model_ready": model_service.is_ready}