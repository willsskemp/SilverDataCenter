# 数据存储模块 (storage)

## 负责角色

Architect (架构师) - sdc-infra Worktree

---

## 模块职责

- PostgreSQL 连接管理（`postgresql.py`）
- SQLAlchemy 数据模型（`models/`）
- 数据库迁移与版本管理

---

## 目录结构

```
storage/
├── __init__.py
├── postgresql.py      # PostgreSQL 连接管理
└── models/
    ├── __init__.py
    ├── base.py        # 基础模型类
    ├── policy.py      # 政策数据模型
    ├── health.py      # 健康数据模型
    ├── finance.py     # 理财数据模型
    ├── generated.py   # 生成内容模型
    └── citation.py    # 溯源数据模型
```

---

## 数据模型

### policies (政策表)
- 存储官方政策信息
- 包含地域编码 (JSONB)
- 包含时效性字段 (effective_date, expiry_date)
- 包含向量列 (pgvector)

### generated_contents (生成内容表)
- 存储AI生成的内容
- 包含审计状态字段
- 包含 Agent 信息

### citations (溯源表)
- 记录生成内容与原始数据的关联
- 支持来源追溯

---

## 变更记录

| 日期 | 变更内容 | 负责人 |
|------|----------|--------|
| 2025-01-30 | 初始创建 | Architect |
