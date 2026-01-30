# SilverDataCenter - 中老年健康理财数据中心

## 项目概述与愿景

### 核心目标
构建**高信任度的银发数据中枢**，利用技术手段解决中老年领域"信息乱、计算难、信任低"的问题。

### 业务边界
**优先切入领域**：
- 健康饮食
- 理财计算
- 养老政策

**禁区**：
- 药物处方（除非仅引用官方原文）
- 医学诊断（除非仅引用官方原文）

### 系统定位
采用云原生架构，整合数据采集、AI Agent 内容生成、语义检索、向量存储等能力，为后续小程序开发提供数据支撑。

---

## 技术决策（已确认）

| 模块 | 选择 | 理由 |
|------|------|------|
| **LLM** | 智谱 GLM-4 | 国内大模型，中文支持好，API稳定 |
| **Embedding** | 智谱 Embedding | 与 GLM-4 配合，API统一 |
| **向量数据库** | pgvector | 单一数据库，简化 DevOps，降低数据同步复杂度 |
| **AI Agent 架构** | Self-Critic | 单 Agent 反思循环，Token 消耗少，响应快 |
| **关系数据库** | PostgreSQL 15 | 支持 JSONB、pgvector，稳定可靠 |
| **ORM** | SQLAlchemy | Python 标准 ORM，支持异步 |
| **Web 框架** | FastAPI | 高性能异步框架，自动 API 文档 |
| **Web 爬虫** | Playwright | 绕过复杂反爬机制，支持 JS 渲染 |
| **消息队列** | Redis 7 | 轻量级，高性能 |
| **任务编排** | Temporal | 确保复杂任务流 100% 可靠执行 |
| **图片生成** | Pillow | 后端渲染，高对比度大字设计 |

---

## 系统架构

```
┌─────────────────────────────────────────────────────────────────────────────────────┐
│                              Docker / K3s 集群                               │
│  ┌──────────────────────────────────────────────────────────────────────────────┐   │
│  │                         Temporal 工作流引擎                              │   │
│  │  ┌──────────┐   ┌──────────┐   ┌──────────┐   ┌──────────┐        │   │
│  │  │数据采集流  │ → │ AI处理流  │ → │内容生成流  │ → │推送通知流  │        │   │
│  │  └──────────┘   └──────────┘   └──────────┘   └──────────┘        │   │
│  └──────────────────────────────────────────────────────────────────────────────┘   │
│                                │                                          │
│      ┌─────────────────────────┬─┴─────────────────────────┬─────────────┐    │
│      ▼                     ▼                         ▼             ▼    │
│  ┌─────────┐        ┌─────────────┐        ┌──────────┐  ┌──────────┐  │
│  │ 数据源   │        │  Redis消息   │        │PostgreSQL│  │pgvector  │  │
│  │ 采集器   │───────│   队列      │───────│  关系库  │  │ 向量检索 │  │
│  └─────────┘        └─────────────┘        └──────────┘  └──────────┘  │
│                                                                              │
│  ┌──────────────────────────────────────────────────────────────────────────────┐   │
│  │                    Self-Critic Agent 框架                               │   │
│  │  ┌────────────┐  ┌────────────┐  ┌────────────┐  ┌────────────┐  │   │
│  │  │ 采集Agent  │  │ 分析Agent  │  │ 生成Agent  │  │ 审核Agent  │  │   │
│  │  └────────────┘  └────────────┘  └────────────┘  └────────────┘  │   │
│  └──────────────────────────────────────────────────────────────────────────────┘   │
│                                                                              │
│  ┌──────────────────────────────────────────────────────────────────────────────┐   │
│  │                      FastAPI 服务层                                     │   │
│  │  ┌─────────────────────────────────────────────────────────────────────┐    │   │
│  │  │  数据查询API | 语义检索API | 内容生成API | 小程序对接API         │    │   │
│  │  └─────────────────────────────────────────────────────────────────────┘    │   │
│  └──────────────────────────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────────────────────────┘
```

---

## 项目目录结构

```
E:\WorkSpace\SilverDataCenter/
├── silverdatacenter/           # 主应用包
│   ├── __init__.py
│   │
│   ├── config/                # 配置管理
│   │   ├── __init__.py
│   │   ├── settings.py       # 全局配置
│   │   ├── sources.yaml     # 数据源配置
│   │   └── region_codes.json # 行政区划编码
│   │
│   ├── collectors/            # 数据采集模块
│   │   ├── __init__.py
│   │   ├── base.py          # 采集器基类
│   │   ├── registry.py      # 数据源注册表
│   │   ├── official/        # 官方数据源
│   │   │   ├── __init__.py
│   │   │   └── mohrss.py   # 人社部官网
│   │   ├── health/         # 健康数据源
│   │   └── finance/        # 理财数据源
│   │       ├── __init__.py
│   │       └── chinalc.py  # 中国理财网
│   │
│   ├── agents/               # AI Agent 模块
│   │   ├── __init__.py
│   │   ├── base.py         # Agent 基类（智谱 GLM-4 集成）
│   │   ├── self_critic.py  # Self-Critic 工作流
│   │   └── skills/         # Agent Skills
│   │       ├── __init__.py
│   │       ├── base.py     # Skill 基类
│   │       ├── text_summarizer.py    # 文本摘要
│   │       ├── impact_analyzer.py    # 影响分析
│   │       ├── action_extractor.py   # 行动建议
│   │       └── finance_comparator.py # 理财产品对比
│   │
│   ├── vector/               # 向量检索模块
│   │   ├── __init__.py
│   │   ├── embeddings.py    # 智谱 Embedding
│   │   ├── pgvector.py     # pgvector 操作
│   │   └── search.py       # 混合搜索
│   │
│   ├── storage/              # 数据存储模块
│   │   ├── __init__.py
│   │   ├── postgresql.py   # PostgreSQL 连接
│   │   └── models/         # SQLAlchemy 模型
│   │       ├── __init__.py
│   │       ├── base.py
│   │       ├── policy.py    # 政策数据
│   │       ├── health.py    # 健康数据
│   │       ├── finance.py   # 理财数据
│   │       ├── generated.py # 生成内容
│   │       └── citation.py  # 溯源数据
│   │
│   ├── workflows/            # Temporal 工作流
│   │   ├── __init__.py
│   │   ├── data_collection.py
│   │   ├── ai_processing.py
│   │   ├── content_generation.py
│   │   └── notification.py
│   │
│   ├── api/                 # FastAPI 服务
│   │   ├── __init__.py
│   │   ├── main.py         # FastAPI 入口
│   │   ├── routers/
│   │   │   ├── __init__.py
│   │   │   ├── data.py     # 数据查询
│   │   │   ├── search.py   # 语义检索
│   │   │   ├── generate.py  # 内容生成
│   │   │   ├── citation.py # 溯源查询
│   │   │   └── miniapp.py  # 小程序对接
│   │   └── schemas/        # Pydantic 模型
│   │       ├── __init__.py
│   │       ├── policy.py
│   │       └── content.py
│   │
│   ├── formatters/           # 视觉格式化器
│   │   ├── __init__.py
│   │   ├── base.py         # 格式化器基类
│   │   ├── image_generator.py
│   │   └── templates/
│   │       ├── __init__.py
│   │       ├── brief_template.py
│   │       └── finance_compare.py
│   │
│   ├── guardrails/           # 合规护栏模块
│   │   ├── __init__.py
│   │   ├── boundary_checker.py
│   │   └── content_audit.py
│   │
│   ├── citation/            # 溯源系统
│   │   ├── __init__.py
│   │   ├── model.py
│   │   ├── manager.py
│   │   └── renderer.py
│   │
│   └── utils/               # 工具函数
│       ├── __init__.py
│       ├── logger.py
│       └── deduplicator.py
│
├── scripts/                # 辅助脚本
│   ├── setup_db.py         # 数据库初始化
│   ├── test_collector.py   # 测试采集器
│   └── mvp_demo.py        # MVP 演示
│
├── tests/                  # 测试
│   └── __init__.py
│
├── logs/                   # 日志目录
├── docker-compose.yml      # 本地开发环境
├── Dockerfile
├── requirements.txt
├── .env.example           # 环境变量示例
└── README.md
```

---

## 核心模块说明

### 1. 安全与合规层

**业务边界检查**：
- 禁用关键词：处方、诊断、用药、治疗、开药
- 官方来源例外：人社部、卫健委、医保局

**合规护栏**：
- 内建 Prompt 审计（使用智谱 GLM-4）
- 预留第三方审核 API 接口

### 2. 溯源系统

记录生成内容与原始数据的关联，支持"点击查看原文"链接渲染。

### 3. 数据采集模块

按信源模块化：
- `official/` - 官方数据源（人社部、民政部等）
- `health/` - 健康类数据源
- `finance/` - 理财类数据源
- `social/` - 社交媒体数据源

### 4. AI Agent 框架（Self-Critic 模式）

单一 Agent 配合反思循环，相比 Multi-Agent 优势：
- Token 消耗少
- 响应速度快
- 易于调试

**Agent Skills**（可插拔能力模块）：
- 文本摘要
- 影响分析
- 行动建议
- 辟谣检测
- 理财产品对比

### 5. 语义检索模块

**混合搜索方案**：
- pgvector 负责语义搜索
- PostgreSQL 负责精确匹配、时间范围查询、地域筛选

### 6. 数据存储层

**PostgreSQL 数据模型**：
- `policies` - 政策表（含 region_codes JSONB）
- `generated_contents` - 生成内容表
- `citations` - 溯源表

**地域编码**：
- 初期使用 JSONB 存储
- 数据量大后优化为独立关联表

### 7. 工作流编排

Temporal 工作流确保复杂任务流的可靠执行：
- 数据采集 → 向量化 → AI 分析 → 合规检查 → 溯源记录 → 格式化输出

### 8. API 服务层

FastAPI 提供 RESTful API：
- `POST /api/v1/collect` - 触发数据采集
- `GET /api/v1/policies` - 查询政策
- `GET /api/v1/search` - 语义检索
- `POST /api/v1/generate` - 生成内容
- `GET /api/v1/citations/{id}` - 查询溯源
- `GET /api/v1/content/{id}/image` - 获取长图

---

## 数据库 Schema

```sql
-- 政策表（考虑地域和时效性）
CREATE TABLE policies (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    source VARCHAR(50) NOT NULL,
    category VARCHAR(20) NOT NULL,
    title TEXT NOT NULL,
    content TEXT,
    summary TEXT,              -- AI 生成摘要
    impact TEXT,              -- 影响分析
    action TEXT,              -- 行动建议
    keywords TEXT[],

    -- 时效性字段
    publish_time TIMESTAMP NOT NULL,
    effective_date DATE,        -- 政策生效日期
    expiry_date DATE,          -- 政策失效日期（NULL 表示长期有效）
    is_urgent BOOLEAN DEFAULT FALSE,  -- 是否紧急政策

    -- 地域性字段（JSONB 存储）
    region_codes JSONB,        -- {"province": "湖北省", "city": ["武汉", "宜昌"]}
    national_wide BOOLEAN DEFAULT FALSE,  -- 是否全国通用

    -- 数据质量
    crawl_time TIMESTAMP DEFAULT NOW(),
    fingerprint TEXT,          -- 用于去重
    quality_score DECIMAL(3,2), -- 数据质量评分
    vector_id TEXT,           -- pgvector 向量 ID
    validated BOOLEAN DEFAULT FALSE,
    audit_status VARCHAR(20) DEFAULT 'pending',  -- pending/passed/rejected

    -- 向量列（pgvector）
    embedding vector(1536),

    INDEX idx_source_time (source, publish_time),
    INDEX idx_category_time (category, crawl_time),
    INDEX idx_keywords (keywords USING gin),
    INDEX idx_region (region_codes USING gin),
    INDEX idx_effective (effective_date, expiry_date),
    INDEX idx_embedding (embedding vector_cosine_ops)
);

-- 溯源表
CREATE TABLE citations (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    source_data_id UUID NOT NULL REFERENCES policies(id),
    source_type VARCHAR(20) NOT NULL,     -- policy/health/finance
    source_title TEXT NOT NULL,
    source_url TEXT,
    cited_in_content_id UUID NOT NULL REFERENCES generated_contents(id),
    citation_type VARCHAR(20),            -- direct/indirect/derived
    quoted_text TEXT,                    -- 引用的原文片段
    created_at TIMESTAMP DEFAULT NOW(),
    INDEX idx_cited_in (cited_in_content_id),
    INDEX idx_source (source_data_id)
);

-- 生成内容表
CREATE TABLE generated_contents (
    id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    content_type VARCHAR(20),  -- brief/article/script/image
    title TEXT,
    content JSONB,            -- 结构化内容

    -- 安全与合规
    audit_status VARCHAR(20) DEFAULT 'pending',  -- pending/passed/rejected
    guardrail_result JSONB,   -- 合规检查结果

    -- 溯源
    source_data_ids UUID[],    -- 引用的原始数据 ID

    -- Agent 信息
    agent_info JSONB,         -- Agent 生成信息
    model_used VARCHAR(50),    -- 使用的模型

    created_at TIMESTAMP DEFAULT NOW(),
    published BOOLEAN DEFAULT FALSE
);
```

---

## 视觉格式化器设计

### 高对比度配色方案

```python
COLORS = {
    "background": "#FFFFFF",
    "text_primary": "#000000",
    "text_secondary": "#333333",
    "accent_red": "#E53935",      # 用于重要/负面信息
    "accent_green": "#43A047",     # 用于正面/好消息
    "border": "#000000",           # 高对比度边框
}
```

### 字体配置

```python
FONTS = {
    "title": ("SimHei", 48, "bold"),      # 黑体 48pt
    "subtitle": ("SimHei", 32, "bold"),
    "body": ("SimKai", 24, "normal"),     # 楷体 24pt 更易读
    "caption": ("SimKai", 18, "normal"),
}
```

---

## 环境变量

```env
# 数据库
DATABASE_URL=postgresql://sdc_user:password@localhost:5432/silverdata

# Redis
REDIS_URL=redis://localhost:6379/0

# Temporal
TEMPORAL_HOST=localhost:7233

# 智谱 AI
ZHIPUAI_API_KEY=your_zhipu_api_key
ZHIPUAI_EMBEDDING_API_KEY=your_zhipu_embedding_key

# 应用配置
LOG_LEVEL=INFO
MAX_RETRIES=3
REQUEST_TIMEOUT=30
```

---

## Python 依赖

```txt
# 核心框架
fastapi>=0.104.0
uvicorn[standard]>=0.24.0
pydantic>=2.5.0
pydantic-settings>=2.1.0

# 数据库
sqlalchemy>=2.0.23
asyncpg>=0.29.0
psycopg2-binary>=2.9.9

# 向量数据库
pgvector>=0.2.4

# 消息队列
redis>=5.0.1
hiredis>=2.2.3

# 任务编排
temporalio>=1.5.0

# Web 爬虫
playwright>=1.40.0

# AI
zhipuai>=4.0.0
langgraph>=0.0.20

# 图片生成
Pillow>=10.1.0

# 工具库
python-dotenv>=1.0.0
httpx>=0.25.2
aiofiles>=23.2.1
```

---

## 启动步骤

### 1. 安装依赖

```bash
# 创建虚拟环境
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# 安装 Python 依赖
pip install -r requirements.txt

# 安装 Playwright 浏览器
playwright install chromium
```

### 2. 启动基础设施

```bash
# 启动 Docker 服务
docker-compose up -d

# 等待服务启动
docker-compose logs -f
```

### 3. 初始化数据库

```bash
python scripts/setup_db.py
```

### 4. 启动 API 服务

```bash
uvicorn silverdatacenter.api.main:app --reload --host 0.0.0.0 --port 8000
```

### 5. 启动 Temporal Worker

```bash
python -m silverdatacenter.workflows.data_collection worker
```

---

## API 文档

服务启动后访问：
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

---

## 后续扩展计划

### Phase 2: 内容生成增强
- ArticleWriterAgent: 长文生成
- ScriptWriterAgent: 视频脚本生成
- 内容质量评分 Agent

### Phase 3: 小程序开发
- Next.js 前端框架
- 计算器工具（健康数据转换器、理财模拟器）
- 推送通知

### Phase 4: 运营功能
- 数据质量监控 Dashboard
- 采集任务监控
- 告警通知（邮件、企业微信）

---

## 许可证

MIT License
