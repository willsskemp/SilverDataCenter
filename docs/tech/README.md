# 技术选型说明

> **维护角色**：Architect (架构师) - sdc-infra Worktree

---

## 核心技术栈

| 模块 | 选择 | 版本 | 决策理由 |
|------|------|------|----------|
| **LLM** | 智谱 GLM-4 | 4.0 | 国内大模型，中文支持好，API稳定 |
| **Embedding** | 智谱 Embedding | embedding-2 | 与 GLM-4 配合，API统一 |
| **向量数据库** | pgvector | 0.2.4 | 单一数据库，简化 DevOps，降低数据同步复杂度 |
| **AI Agent 架构** | Self-Critic | - | 单 Agent 反思循环，Token 消耗少，响应快 |
| **关系数据库** | PostgreSQL | 15 | 支持 JSONB、pgvector，稳定可靠 |
| **ORM** | SQLAlchemy | 2.0 | Python 标准 ORM，支持异步 |
| **Web 框架** | FastAPI | 0.104+ | 高性能异步框架，自动 API 文档 |
| **Web 爬虫** | Playwright | 1.40+ | 绕过复杂反爬机制，支持 JS 渲染 |
| **消息队列** | Redis | 7.0 | 轻量级，高性能 |
| **任务编排** | Temporal | 1.5+ | 确保复杂任务流 100% 可靠执行 |
| **图片生成** | Pillow | 10.1+ | 后端渲染，高对比度大字设计 |

---

## 技术决策记录

### 1. 为什么选择 pgvector 而不是 Milvus？

| 对比项 | pgvector | Milvus | 选择 |
|--------|----------|--------|------|
| 部署复杂度 | 低（PostgreSQL 扩展） | 高（独立服务） | pgvector |
| 数据一致性 | 强一致性（ACID） | 最终一致性 | pgvector |
| 运维成本 | 低（单一数据库） | 高（多个服务） | pgvector |
| 性能 | 中等（10万级数据） | 高（百万级数据） | pgvector (当前规模) |
| 扩展性 | 受限 | 高 | Milvus (未来考虑) |

**决策**：初期使用 pgvector，数据量超过 10 万级后评估迁移到 Milvus。

---

### 2. 为什么选择 Self-Critic 而不是 Multi-Agent？

| 对比项 | Self-Critic | Multi-Agent | 选择 |
|--------|-------------|-------------|------|
| Token 消耗 | 少（单 Agent） | 多（多 Agent 协作） | Self-Critic |
| 响应速度 | 快 | 慢 | Self-Critic |
| 调试难度 | 低（单流程） | 高（多流程） | Self-Critic |
| 可扩展性 | 中等 | 高 | Multi-Agent (未来考虑) |

**决策**：当前业务场景简单，使用 Self-Critic 模式降低复杂度。

---

### 3. 为什么选择 FastAPI 而不是 Flask/Django？

| 对比项 | FastAPI | Flask | Django |
|--------|---------|-------|--------|
| 性能 | 高（异步） | 中 | 中 |
| 自动文档 | 是 | 否 | 是（但不够美观） |
| 类型提示 | 原生支持 | 需要扩展 | 部分支持 |
| 学习曲线 | 低 | 低 | 高 |

**决策**：FastAPI 性能高、文档自动生成，适合 API 项目。

---

### 4. 为什么选择 Playwright 而不是 Selenium/BeautifulSoup？

| 对比项 | Playwright | Selenium | BeautifulSoup |
|--------|------------|----------|---------------|
| 反爬能力 | 强 | 中 | 弱 |
| JS 渲染 | 支持 | 支持 | 不支持 |
| 性能 | 快 | 慢 | 快（但受限） |
| API 设计 | 现代 | 传统 | 简单 |

**决策**：Playwright 反爬能力强，支持复杂 JS 渲染，适合官方数据源。

---

### 5. 为什么选择 Temporal 而不是 Celery/Airflow？

| 对比项 | Temporal | Celery | Airflow |
|--------|----------|--------|---------|
| 可靠性 | 100%（状态持久化） | 依赖 Redis | 依赖数据库 |
| 重试机制 | 内置 | 手动实现 | 内置 |
| 工作流复杂度 | 支持 DAG | 有限 | 支持 DAG |
| 可视化 | Web UI | 需要第三方 | Web UI |
| 学习曲线 | 中等 | 低 | 中等 |

**决策**：Temporal 可靠性高，支持复杂工作流，适合任务编排。

---

## 技术债务

| 项目 | 当前方案 | 问题 | 改进计划 |
|------|----------|------|----------|
| 向量数据库 | pgvector | 数据量大后性能不足 | 评估迁移到 Milvus |
| 认证 | 预留接口 | 未实现 | 引入 JWT 认证 |
| 测试覆盖 | 单元测试 | 缺少集成测试 | 完善 test/integration |
| 监控 | 日志 | 缺少监控面板 | 引入 Prometheus + Grafana |

---

## 未来技术评估

| 技术 | 应用场景 | 评估时间 | 状态 |
|------|----------|----------|------|
| Milvus | 向量数据库替代 | Q2 2025 | 待评估 |
| Kubernetes | 容器编排 | Q3 2025 | 待评估 |
| RabbitMQ | 消息队列（替代 Redis） | Q4 2025 | 待评估 |
| LangChain | Agent 框架（替代自研） | 2026 | 待评估 |

---

## 变更记录

| 日期 | 变更内容 | 负责人 |
|------|----------|--------|
| 2025-01-30 | 初始创建技术选型文档 | Architect |
