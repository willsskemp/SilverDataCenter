# API 接口文档

> **维护角色**：Architect (架构师) 主导，各角色补充业务路由

---

## 基础信息

| 项目 | 值 |
|------|-----|
| 基础路径 | `/api/v1` |
| 协议 | HTTPS |
| 响应格式 | JSON |
| 认证方式 | JWT (预留) |

---

## 统一响应格式

### 成功响应
```json
{
  "code": 0,
  "message": "success",
  "data": {}
}
```

### 错误响应
```json
{
  "code": 400,
  "message": "参数错误",
  "details": "缺少必填参数: query"
}
```

### 错误码

| code | 说明 |
|------|------|
| 0 | 成功 |
| 400 | 参数错误 |
| 401 | 未授权 |
| 403 | 禁止访问 |
| 404 | 资源不存在 |
| 500 | 服务器错误 |

---

## 接口列表

### 数据采集 (Scraper 负责)

| 方法 | 路径 | 说明 |
|------|------|------|
| POST | `/api/v1/collect/trigger` | 触发数据采集 |
| GET | `/api/v1/collect/status` | 查询采集状态 |
| GET | `/api/v1/collect/sources` | 列出数据源 |

### AI 推理 (AI Scientist 负责)

| 方法 | 路径 | 说明 |
|------|------|------|
| POST | `/api/v1/agent/query` | AI 查询 |
| POST | `/api/v1/agent/summarize` | 文本摘要 |
| POST | `/api/v1/agent/compare` | 理财对比 |

### 数据查询 (Architect 负责)

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/api/v1/policies` | 查询政策 |
| GET | `/api/v1/policies/{id}` | 获取单条政策 |

### 语义检索 (Architect 负责)

| 方法 | 路径 | 说明 |
|------|------|------|
| POST | `/api/v1/search` | 语义检索 |

### 内容生成 (Architect 负责)

| 方法 | 路径 | 说明 |
|------|------|------|
| POST | `/api/v1/generate` | 生成内容 |
| GET | `/api/v1/content/{id}` | 获取生成内容 |
| GET | `/api/v1/content/{id}/image` | 获取长图 |

### 溯源查询 (Architect 负责)

| 方法 | 路径 | 说明 |
|------|------|------|
| GET | `/api/v1/citations/{id}` | 查询溯源 |

---

## 接口详情模板

### POST /api/v1/collect/trigger

**说明**: 触发数据采集任务

**请求参数**:
```json
{
  "source": "mohrss",
  "category": "policy",
  "force": false
}
```

**响应**:
```json
{
  "code": 0,
  "message": "success",
  "data": {
    "task_id": "uuid",
    "status": "running"
  }
}
```

---

## 接口契约规范

### 数据采集 API (Scraper)

```python
# 采集任务状态
class CollectionStatus(str, Enum):
    PENDING = "pending"
    RUNNING = "running"
    SUCCESS = "success"
    FAILED = "failed"

# 采集任务响应
class CollectionTaskResponse(BaseModel):
    task_id: str
    source: str
    status: CollectionStatus
    start_time: datetime
    end_time: Optional[datetime] = None
    items_collected: int = 0
    error_message: Optional[str] = None
```

### AI 推理 API (AI Scientist)

```python
# AI 查询请求
class AgentQueryRequest(BaseModel):
    query: str
    context: Optional[Dict] = None
    max_tokens: int = 500

# AI 查询响应
class AgentQueryResponse(BaseModel):
    answer: str
    sources: List[Citation]
    confidence: float
    model_used: str
```

---

## 变更记录

| 日期 | 变更内容 | 负责人 |
|------|----------|--------|
| 2025-01-30 | 初始创建 API 文档模板 | Architect |
