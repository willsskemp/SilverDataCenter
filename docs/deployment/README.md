# 部署文档

> **维护角色**：Architect (架构师) - sdc-infra Worktree

---

## 环境配置

### 开发环境 (Development)

```yaml
# docker-compose.yml
version: '3.8'
services:
  postgres:
    image: pgvector/pgvector:pg15
    ports:
      - "5432:5432"
    environment:
      POSTGRES_DB: silverdata
      POSTGRES_USER: sdc_user
      POSTGRES_PASSWORD: password

  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"

  temporal:
    image: temporalio/auto-setup:1.21.5
    ports:
      - "7233:7233"
      - "8233:8233"
```

---

## 本地开发启动

### 1. 环境变量配置

```bash
# 复制环境变量模板
cp .env.example .env

# 编辑 .env 文件，配置必要参数
```

### 2. 启动基础设施

```bash
# 启动 Docker 服务
docker-compose up -d

# 查看服务状态
docker-compose ps

# 查看日志
docker-compose logs -f
```

### 3. 数据库初始化

```bash
# 安装依赖
pip install -r requirements.txt

# 初始化数据库
python scripts/setup_db.py
```

### 4. 启动服务

```bash
# 启动 FastAPI 服务
uvicorn silverdatacenter.api.main:app --reload --host 0.0.0.0 --port 8000

# 启动 Temporal Worker
python -m silverdatacenter.workflows.data_collection worker
```

---

## 生产环境部署

### K3s 集群部署

```yaml
# k8s/deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: silverdatacenter
spec:
  replicas: 3
  selector:
    matchLabels:
      app: silverdatacenter
  template:
    metadata:
      labels:
        app: silverdatacenter
    spec:
      containers:
      - name: api
        image: silverdatacenter:latest
        ports:
        - containerPort: 8000
        env:
        - name: DATABASE_URL
          valueFrom:
            secretKeyRef:
              name: silverdata-secret
              key: database-url
```

---

## CI/CD 流程

```
代码提交 → 单元测试 → 代码扫描 → 构建镜像 → 集成测试 → 部署到 staging → 验收 → 部署到 production
```

---

## 监控和告警

| 服务 | 监控指标 | 告警阈值 |
|------|----------|----------|
| API | 响应时间 | P95 > 2s |
| API | 错误率 | > 1% |
| PostgreSQL | 连接数 | > 80% |
| Redis | 内存使用 | > 80% |
| Temporal | 任务失败率 | > 5% |

---

## 变更记录

| 日期 | 变更内容 | 负责人 |
|------|----------|--------|
| 2025-01-30 | 初始创建部署文档 | Architect |
