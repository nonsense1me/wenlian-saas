\# 🛡️ 稳链护航 - 跨境电商舆情分析平台



> 基于轻量化 TextCNN 的中英双语情感分析服务 | 跨境电商舆情卫士



\## 📌 项目简介



本项目是一个面向跨境电商中小卖家的中英双语情感分析 SaaS 平台。基于改进型 TextCNN 深度学习模型，对商品评论进行 0-5 级情感分类（极度消极 → 极度积极），准确率达 97.36%。



核心能力：

\- 中英混合文本情感分析

\- 舆情趋势可视化看板

\- 差评实时预警（钉钉/企业微信）

\- 轻量化部署，支持 CPU 环境



\## 技术栈



| 领域 | 技术 |

|------|------|

| 后端框架 | FastAPI + Uvicorn |

| 深度学习 | PyTorch + TextCNN |

| 数据库 | SQLite + SQLAlchemy |

| 容器化 | Docker + Docker Compose |

| 部署 | 腾讯云轻量服务器 |

| 版本控制 | Git + GitHub |



\## 项目结构



wenlian-saas/

├── backend/                # 后端服务

│   ├── app/

│   │   ├── api/           # API 路由

│   │   ├── models/        # 数据库模型

│   │   ├── services/      # 业务逻辑

│   │   ├── utils/         # 工具函数

│   │   ├── config.py

│   │   └── main.py

│   └── requirements.txt

├── frontend/

│   ├── index.html

│   └── dashboard.html

├── models/

├── Dockerfile

└── .gitignore



\## 快速开始



\### Docker 运行（推荐）



git clone https://github.com/nonsense1me/wenlian-saas.git

cd wenlian-saas

docker build -t wenlian .

docker run -d --name wenlian -p 8000:8000 wenlian

\# 访问 http://localhost:8000



\### 本地运行



cd backend

pip install -r requirements.txt

python -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000

\# 另开终端：cd frontend \&\& python -m http.server 3000



\## API 接口



| 方法 | 路径 | 说明 |

|------|------|------|

| POST | /api/v1/predict | 情感分析 |

| POST | /api/auth/register | 注册 |

| POST | /api/auth/login | 登录 |

| GET | /health | 健康检查 |



\### 请求示例



curl -X POST http://localhost:8000/api/v1/predict -H "Content-Type: application/json" -d "{\\"text\\": \\"很好\\"}"



\### 响应示例



{

&#x20; "sentiment": 5,

&#x20; "label": "极度积极",

&#x20; "emoji": "🎉",

&#x20; "confidence": 0.9736,

&#x20; "processing\_ms": 12.5

}



\## 核心算法



\- 模型架构：改进型 TextCNN（3/5/7 多尺度卷积核 + Dropout + L2）

\- 准确率：97.36%



\## 在线演示



http://49.232.139.109



\## 团队信息



\- 项目名称：稳链护航

\- 参赛赛道：人工智能 OPC 新青年 · 青年飞谷专项赛道

\- 技术底座：改进型轻量化 TextCNN

\- 商业形态：一人公司（OPC）轻量化 SaaS



\## 联系方式



\- GitHub：https://github.com/nonsense1me

\- 邮箱：2207988212@qq.com

