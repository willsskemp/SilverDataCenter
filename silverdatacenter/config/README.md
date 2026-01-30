# 配置管理模块 (config)

## 负责角色

Architect (架构师) - sdc-infra Worktree

---

## 模块职责

- 全局配置管理（`settings.py`）
- 数据源配置（`sources.yaml`）
- 行政区划编码（`region_codes.json`）

---

## 文件说明

| 文件 | 说明 |
|------|------|
| `settings.py` | 全局配置类，使用 Pydantic Settings |
| `sources.yaml` | 数据源配置（采集目标、反爬策略等） |
| `region_codes.json` | 中国行政区划编码数据 |

---

## 配置项

### 数据库配置
- `DATABASE_URL` - PostgreSQL 连接字符串
- `DB_HOST`, `DB_PORT`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`

### Redis 配置
- `REDIS_URL` - Redis 连接字符串

### Temporal 配置
- `TEMPORAL_HOST` - Temporal 服务地址
- `TEMPORAL_NAMESPACE` - 命名空间
- `TEMPORAL_TASK_QUEUE` - 任务队列名称

### 智谱 AI 配置
- `ZHIPUAI_API_KEY` - GLM-4 API Key
- `ZHIPUAI_EMBEDDING_API_KEY` - Embedding API Key
- `ZHIPUAI_MODEL` - 默认模型
- `ZHIPUAI_EMBEDDING_MODEL` - Embedding 模型

---

## 变更记录

| 日期 | 变更内容 | 负责人 |
|------|----------|--------|
| 2025-01-30 | 初始创建 | Architect |
