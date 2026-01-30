# FastAPI 服务模块 (api)

## 负责角色

- **Architect (架构师)** - 基础架构（FastAPI 实例、中间件、认证、响应基类）
- **Scraper (采集专家)** - `/api/v1/collect/*` 路由
- **AI Scientist (AI 专家)** - `/api/v1/agent/*` 路由
- **QA Engineer (测试专家)** - API 黑盒测试（sdc-qa Worktree）

---

## 模块职责

- FastAPI 入口（`main.py`）
- API 路由（`routers/`）
- Pydantic 模型（`schemas/`）

---

## 目录结构

```
api/
├── __init__.py
├── main.py              # FastAPI 入口
├── routers/
│   ├── __init__.py
│   ├── data.py         # 数据查询
│   ├── search.py       # 语义检索
│   ├── generate.py      # 内容生成
│   ├── citation.py      # 溯源查询
│   ├── collect.py      # 采集状态 (Scraper 负责)
│   └── miniapp.py      # 小程序对接
└── schemas/
    ├── __init__.py
    ├── policy.py
    └── content.py
```

---

## API 契约

### 基础架构（Architect 负责）
- FastAPI 实例配置
- 全局中间件（CORS、日志、异常处理）
- 认证逻辑（预留接口）
- 响应基类（统一响应格式）

### 数据采集 API（Scraper 负责）
```
POST   /api/v1/collect/trigger   # 触发数据采集
GET    /api/v1/collect/status     # 查询采集状态
GET    /api/v1/collect/sources    # 列出数据源
```

### AI 推理 API（AI Scientist 负责）
```
POST   /api/v1/agent/query       # AI 查询
POST   /api/v1/agent/summarize   # 文本摘要
POST   /api/v1/agent/compare     # 理财对比
```

### 数据查询 API（Architect 负责）
```
GET    /api/v1/policies          # 查询政策
GET    /api/v1/policies/{id}     # 获取单条政策
```

### 语义检索 API（Architect 负责）
```
POST   /api/v1/search            # 语义检索
```

### 内容生成 API（Architect 负责）
```
POST   /api/v1/generate         # 生成内容
GET    /api/v1/content/{id}     # 获取生成内容
GET    /api/v1/content/{id}/image # 获取长图
```

### 溯源 API（Architect 负责）
```
GET    /api/v1/citations/{id}    # 查询溯源
```

---

## 响应格式

```json
{
  "code": 0,
  "message": "success",
  "data": {}
}
```

---

## 变更记录

| 日期 | 变更内容 | 负责人 |
|------|----------|--------|
| 2025-01-30 | 初始创建 | Architect |
