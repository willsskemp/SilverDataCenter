# 数据库设计文档

---

## 数据库选型

- **主数据库**: PostgreSQL 15
- **向量扩展**: pgvector
- **理由**: 单一数据库，简化 DevOps，降低数据同步复杂度

---

## 数据表设计

### 1. policies (政策表)

存储官方政策信息，支持地域性和时效性。

| 字段 | 类型 | 说明 |
|------|------|------|
| id | UUID | 主键 |
| source | VARCHAR(50) | 数据源标识 |
| category | VARCHAR(20) | 分类 (policy/health/finance) |
| title | TEXT | 标题 |
| content | TEXT | 原始内容 |
| summary | TEXT | AI 生成摘要 |
| impact | TEXT | 影响分析 |
| action | TEXT | 行动建议 |
| keywords | TEXT[] | 关键词数组 |
| publish_time | TIMESTAMP | 发布时间 |
| effective_date | DATE | 生效日期 |
| expiry_date | DATE | 失效日期 (NULL=长期有效) |
| is_urgent | BOOLEAN | 是否紧急政策 |
| region_codes | JSONB | 地域编码 {"province": "湖北省", "city": ["武汉", "宜昌"]} |
| national_wide | BOOLEAN | 是否全国通用 |
| crawl_time | TIMESTAMP | 采集时间 |
| fingerprint | TEXT | 数据指纹 (去重用) |
| quality_score | DECIMAL(3,2) | 数据质量评分 (0-1) |
| vector_id | TEXT | pgvector 向量 ID |
| validated | BOOLEAN | 是否已验证 |
| audit_status | VARCHAR(20) | 审核状态 (pending/passed/rejected) |
| embedding | vector(1536) | 向量列 (pgvector) |

**索引**:
```sql
CREATE INDEX idx_source_time ON policies(source, publish_time);
CREATE INDEX idx_category_time ON policies(category, crawl_time);
CREATE INDEX idx_keywords ON policies USING gin(keywords);
CREATE INDEX idx_region ON policies USING gin(region_codes);
CREATE INDEX idx_effective ON policies(effective_date, expiry_date);
CREATE INDEX idx_embedding ON policies USING ivfflat(embedding vector_cosine_ops);
```

---

### 2. generated_contents (生成内容表)

存储 AI 生成的内容，包含审核状态。

| 字段 | 类型 | 说明 |
|------|------|------|
| id | UUID | 主键 |
| content_type | VARCHAR(20) | 内容类型 (brief/article/script/image) |
| title | TEXT | 标题 |
| content | JSONB | 结构化内容 |
| audit_status | VARCHAR(20) | 审核状态 (pending/passed/rejected) |
| guardrail_result | JSONB | 合规检查结果 |
| source_data_ids | UUID[] | 引用的原始数据 ID |
| agent_info | JSONB | Agent 生成信息 |
| model_used | VARCHAR(50) | 使用的模型 |
| created_at | TIMESTAMP | 创建时间 |
| published | BOOLEAN | 是否已发布 |

---

### 3. citations (溯源表)

记录生成内容与原始数据的关联。

| 字段 | 类型 | 说明 |
|------|------|------|
| id | UUID | 主键 |
| source_data_id | UUID | 原始数据 ID |
| source_type | VARCHAR(20) | 来源类型 (policy/health/finance) |
| source_title | TEXT | 原始标题 |
| source_url | TEXT | 原始 URL |
| cited_in_content_id | UUID | 引用此源的内容 ID |
| citation_type | VARCHAR(20) | 引用类型 (direct/indirect/derived) |
| quoted_text | TEXT | 引用的原文片段 |
| created_at | TIMESTAMP | 创建时间 |

**索引**:
```sql
CREATE INDEX idx_cited_in ON citations(cited_in_content_id);
CREATE INDEX idx_source ON citations(source_data_id);
```

---

## ER 图

```
┌─────────────────┐         ┌─────────────────────┐
│    policies     │         │ generated_contents   │
├─────────────────┤         ├─────────────────────┤
│ id (PK)        │◄────────│ source_data_ids[]   │
│ source         │         │                     │
│ category       │         │ id (PK)             │
│ title          │         │ content_type        │
│ content        │         │ title               │
│ summary        │         │ content (JSONB)     │
│ impact         │         │ audit_status        │
│ action         │         │ guardrail_result    │
│ keywords[]     │         │ agent_info          │
│ publish_time   │         │ created_at          │
│ effective_date │         └─────────┬───────────┘
│ expiry_date    │                   │
│ region_codes   │                   │
│ embedding      │                   │
└─────────────────┘                   │
                                     │
                              ┌──────┴────────┐
                              │               │
                        ┌─────▼─────┐  ┌────▼──────────┐
                        │ citations │  │ guardrails    │
                        ├───────────┤  └───────────────┘
                        │ id (PK)   │
                        │ source_id │
                        │ content_id│
                        └───────────┘
```

---

## 地域编码设计 (region_codes JSONB)

```json
{
  "province": "湖北省",
  "province_code": "42",
  "city": ["武汉", "宜昌"],
  "city_codes": ["4201", "4205"],
  "district": ["武昌区"],
  "district_codes": ["420106"]
}
```

**查询示例**:
```sql
-- 查询全国政策
SELECT * FROM policies WHERE national_wide = true;

-- 查询湖北省政策
SELECT * FROM policies WHERE region_codes->>'province' = '湖北省';

-- 查询武汉市政策
SELECT * FROM policies WHERE '武汉' = ANY(region_codes->'city');

-- 查询湖北省所有政策（包括下级）
SELECT * FROM policies
WHERE region_codes->>'province' = '湖北省'
   OR '武汉' = ANY(region_codes->'city')
   OR '4201' = ANY(region_codes->'city_codes');
```

---

## 向量检索设计

### pgvector 配置

```sql
-- 安装 pgvector 扩展
CREATE EXTENSION vector;

-- 创建向量列
ALTER TABLE policies ADD COLUMN embedding vector(1536);

-- 创建 IVFFlat 索引 (适合大规模数据)
CREATE INDEX idx_embedding ON policies
USING ivfflat(embedding vector_cosine_ops)
WITH (lists = 100);

-- 创建 HNSW 索引 (更高精度)
CREATE INDEX idx_embedding_hnsw ON policies
USING hnsw(embedding vector_cosine_ops)
WITH (m = 16, ef_construction = 64);
```

### 相似度查询

```sql
-- 查询最相似的 10 条政策
SELECT title, summary, 1 - (embedding <=> '[0.1,0.2,...]') AS similarity
FROM policies
ORDER BY embedding <=> '[0.1,0.2,...]'
LIMIT 10;

-- 混合查询 (语义 + 过滤)
SELECT title, summary, 1 - (embedding <=> '[0.1,0.2,...]') AS similarity
FROM policies
WHERE category = 'policy'
  AND national_wide = true
ORDER BY embedding <=> '[0.1,0.2,...]'
LIMIT 10;
```

---

## 数据迁移策略

使用 Alembic 进行数据库版本管理：

```bash
# 初始化 Alembic
alembic init alembic

# 创建迁移
alembic revision --autogenerate -m "add policies table"

# 执行迁移
alembic upgrade head
```

---

## 性能优化

### 索引策略
- 高频查询字段：`source`, `category`, `publish_time`
- 数组字段：GIN 索引 (`keywords[]`, `region_codes`)
- 向量列：IVFFlat/HNSW 索引 (`embedding`)

### 分区策略 (可选)
- 按时间分区：`publish_time` 或 `crawl_time`
- 按类别分区：`category`

### 缓存策略
- Redis 缓存热点数据
- 向量缓存（避免重复计算）

---

## 变更记录

| 日期 | 变更内容 | 负责人 |
|------|----------|--------|
| 2025-01-30 | 初始创建数据库设计文档 | Architect |
