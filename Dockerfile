FROM docker.m.daocloud.io/library/python:3.10-slim

WORKDIR /app

RUN apt-get update && apt-get install -y gcc g++ && rm -rf /var/lib/apt/lists/*

COPY backend/requirements_simple.txt .
RUN pip install --no-cache-dir -r requirements_simple.txt
RUN pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
RUN pip install jieba email-validator

COPY backend/ ./backend/
COPY models/ ./models/
COPY frontend/ ./frontend/

WORKDIR /app/backend

EXPOSE 8000

CMD ["python", "-m", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]