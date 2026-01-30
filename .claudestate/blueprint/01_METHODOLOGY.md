# 01 - 项目方法论

> **定位**: 记录 BMAD + Git Worktree + 多角色协作 的全套逻辑

---

## 核心模式：BMAD-Worktree 隔离开发

### BMAD Method v6 概述
BMAD (Business Methodology for Agile Development) 是一套结构化的敏捷开发方法论，通过明确的阶段和工作流来管理项目开发。

**当前项目应用阶段**:
- Phase 1 (Analysis): ✅ 已完成 - Product Brief
- Phase 2 (Planning): ⏳ 待执行 - Tech Spec, Architecture
- Phase 3 (Solutioning): ⏳ 待执行 - Sprint Planning
- Phase 4 (Implementation): ⏳ 待执行 - 开发实现

---

## Git Worktree 并行开发体系

### 设计理念
基于"逻辑耦合度"和"环境冲突度"两个原则进行拆分：

| 拆分原则 | 说明 | 示例 |
|----------|------|------|
| **依赖冲突** | 模块间依赖不同，避免巨大的 requirements.txt | Playwright (爬虫) vs Pillow (图片) |
| **运行时长** | 采集器需要长时间挂机，API 需要频繁重启 | sdc-collector vs sdc-infra |
| **上下文大小** | Claude 扫描 50 个文件和 500 个文件的准确度完全不同 | 隔离特定功能代码 |

### Worktree 结构

```
worktrees/
├── sdc-infra       # Architect (架构师)
├── sdc-collector   # Scraper (采集专家)
├── sdc-agent       # AI Scientist (AI 专家)
└── sdc-qa          # QA Engineer (测试专家)
```

---

## 角色化体系

### 角色定义

| 角色 | Worktree | 核心职责 | 负责模块 |
|------|----------|----------|----------|
| **Architect** | sdc-infra | 定义 Schema、维护 Temporal 工作流基础、设计数据模型与 RAG 检索接口 | storage, workflows, vector, config, api(基础), citation(设计) |
| **Scraper** | sdc-collector | 处理反爬、动态网页解析、维护爬虫健壮性、确保原始数据指纹化 | collectors, utils, citation(落实), api(collect 路由) |
| **AI Scientist** | sdc-agent | 开发 LangGraph 状态机、Prompt 调优、设计 Deep Agent 的反思与 Skills 逻辑 | agents, formatters, api(agent 路由) |
| **QA Engineer** | sdc-qa | 独立验证各个分支，进行黑盒测试、契约测试、合规性审计及压力测试 | tests, guardrails |

### 协作模式

```
┌─────────────────────────────────────────────────────────────────┐
│                      协作流程图                              │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  Architect 优先合并 (Schema 变更必须最先合并)                 │
│                                                                 │
│     sdc-infra ───────────────────────────┐                     │
│         ↓                                  │                    │
│     develop (Schema 更新) ─────────────────┼─────────────────┐   │
│         ↑                                  │                 │   │
│         │  其他角色从 develop 拉取最新模型    │                 │   │
│         ↓                                  │                 │   │
│     sdc-collector ────────────────────────┼─────────────────┼───┼───┐   │
│         ↓                                  │                 │   │   │   │   │
│     QA 验证 ────────────────────────────────┼─────────────────┼───┼───┼───┐   │
│         ↓                                  │                 │   │   │   │   │   │   │
│     (Pass) → 合并至 develop ───────────────┼─────────────────┼───┼───┼───┼───┐│   │
│                                         │                 │   │   │   │   ││   ││   │
│     sdc-agent ────────────────────────────┼─────────────────┼───┼───┼───┼──┼───┼───┐│
│         ↓                                  │                 │   │   │   │   ││   ││   ││   │
│     QA 验证 ────────────────────────────────┼─────────────────┼───┼───┼───┼──┼───┼───┼───┐│
│         ↓                                  │                 │   │   │   │   ││   ││   ││   ││   │
│     (Pass) → 合并至 develop ───────────────┼─────────────────┼───┼───┼───┼──┼───┼───┼───┼───┐│
│                                                                                      │  │  │  │  │  │  │  │  │  │  │
│         ↓                                                                      │     │  │  │  │  │  │  │  │  │  │
│     里程碑合并 (每两周或每个功能闭环) ──────────────────────────────────────────────┘  │  │  │  │  │  │  │  │  │
│         ↓                                                                              │  │  │  │  │  │  │  │
│     master (稳定版本) ───────────────────────────────────────────────────────────────────┘  │  │  │  │  │  │  │
│                                                                                            │  │  │  │  │  │
└────────────────────────────────────────────────────────────────────────────────────────────────┘  │  │  │  │  │
                                                                                               │  │  │  │  │
```

---

## 模块归属原则

### 基于职责的归属

| 模块 | 归属角色 | 协作点 |
|------|----------|--------|
| config | Architect | 全局配置 |
| storage | Architect | 数据模型定义 |
| collectors | Scraper | 反爬处理、数据指纹化 |
| agents | AI Scientist | LangGraph 状态机、Skills |
| vector | Architect | RAG 检索接口设计 |
| workflows | Architect | Temporal 工作流基础 |
| api | Architect (主导) + 其他角色 | Architect 定义架构，其他角色填充业务路由 |
| formatters | AI Scientist | 内容格式化 |
| guardrails | QA Engineer | 合规性审计 |
| citation | Architect (设计) + Scraper (执行) + AI Scientist (使用) | 跨角色协作 |

### 协作说明

#### citation (溯源系统) 协作流程
```
Architect (设计者)
    ↓
定义 fingerprint、source_url、data_version 等字段
    ↓
Scraper (执行者)
    ↓
数据入库时打上"出生证明"（抓取时间、原始 HTML 快照、来源域名）
    ↓
AI Scientist (使用者)
    ↓
推理时通过接口查询溯源信息，挂载到生成内容
```

#### api (API 服务) 协作流程
```
Architect (架构师)
    ↓
定义 FastAPI 实例配置、全局中间件、认证逻辑、响应基类
    ↓
定义接口契约（Endpoint、Input/Output Schema）
    ↓
Scraper / AI Scientist (业务实现)
    ↓
填充具体业务路由（/api/v1/collect/*, /api/v1/agent/*）
```

---

## 测试体系

### 分层测试

| 层级 | 目录 | 负责角色 | 测试类型 |
|------|------|----------|----------|
| 单元测试 | tests/unit/ | 各开发角色自测 | 函数/类级别 |
| 集成测试 | tests/integration/ | QA Engineer | 跨模块、端到端 |

### 验收流程

```
开发角色 Worktree
    ↓
编写单元测试 (tests/unit/*)
    ↓
pytest 通过
    ↓
推送代码到分支
    ↓
QA 切换到 sdc-qa
    ↓
检出该分支代码
    ↓
运行集成测试 (tests/integration/*)
    ↓
合规性审计 (docs/qa/COMPLIANCE.md)
    ↓
全链路验证通过 → 合并至 develop
```

---

## 文档即代码

### 原则
拒绝脱离代码的独立文档，在模块目录下维护 README.md。

### 文档分类

| 类型 | 负责角色 | 说明 |
|------|----------|------|
| 模块 README.md | 各开发角色 | 每个模块目录下维护 |
| Docstrings | 各开发角色 | 功能完成前更新 |
| CHANGELOG | 各开发角色 | 功能完成前更新 |
| docs/根目录 | Architect | 全局架构图、数据库关系图、部署手册 |
| docs/qa/COMPLIANCE.md | QA | 违规案例记录 |

---

## 变更记录

| 日期 | 变更内容 | 负责角色 |
|------|----------|----------|
| 2025-01-30 | 创建方法论文档 | Claude Code |
