# 向量检索模块 (vector)

## 负责角色

Architect (架构师) - sdc-infra Worktree

---

## 模块职责

- 智谱 Embedding 集成（`embeddings.py`）
- pgvector 操作（`pgvector.py`）
- 混合搜索（`search.py`）

---

## 目录结构

```
vector/
├── __init__.py
├── embeddings.py    # 智谱 Embedding
├── pgvector.py     # pgvector 操作
└── search.py       # 混合搜索
```

---

## 核心功能

### Embeddings
- 调用智谱 Embedding API
- 批量向量化文本
- 缓存机制（避免重复计算）

### pgvector
- 向量存储与检索
- 相似度计算（余弦相似度）
- 索引管理

### 混合搜索
- 向量语义搜索
- 精确匹配（PostgreSQL）
- 时间范围查询
- 地域筛选

---

## 变更记录

| 日期 | 变更内容 | 负责人 |
|------|----------|--------|
| 2025-01-30 | 初始创建 | Architect |
