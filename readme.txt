## 镜像构建说明

本项目 Dockerfile 使用国内镜像代理 `docker.m.daocloud.io` 加速拉取基础镜像。

**如果你无法拉取 `python:3.10-slim`，请：**
1. 将 `Dockerfile` 第一行改回 `FROM python:3.10-slim`
2. 或者配置你的 Docker 镜像加速器（推荐阿里云）