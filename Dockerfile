FROM python:3.11-slim

# 设置工作目录
WORKDIR /app

# 设置环境变量
ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

# 安装系统依赖
RUN apt-get update && apt-get install -y \
    build-essential \
    curl \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# 复制依赖文件
COPY requirements.txt .

# 安装 Python 依赖
RUN pip install --upgrade pip && \
    pip install -r requirements.txt

# 安装 Playwright 浏览器
RUN playwright install chromium && \
    playwright install-deps chromium

# 复制应用代码
COPY silverdatacenter/ ./silverdatacenter/
COPY scripts/ ./scripts/

# 创建非 root 用户
RUN useradd -m -u 1000 appuser && \
    chown -R appuser:appuser /app
USER appuser

# 暴露端口
EXPOSE 8000

# 启动命令（根据需要选择）
# 开发模式:
# CMD ["uvicorn", "silverdatacenter.api.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]

# 生产模式:
CMD ["uvicorn", "silverdatacenter.api.main:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "4"]

# 或启动 Temporal Worker:
# CMD ["python", "-m", "silverdatacenter.workflows.data_collection", "worker"]
