# 项目文档 (docs)

> **维护角色**：Architect (架构师) - sdc-infra Worktree

---

## 文档结构

```
docs/
├── README.md              # 本文件
├── architecture/         # 系统架构文档
├── database/             # 数据库设计文档
├── api/                  # API 接口文档
├── prompt/               # Prompt 设计文档
├── tech/                 # 技术选型说明
├── deployment/           # 部署文档
└── qa/                   # QA 文档
    └── COMPLIANCE.md     # 合规性审计记录
```

---

## 文档说明

| 目录 | 内容 | 负责角色 |
|------|------|----------|
| `architecture/` | 系统架构、模块关系、技术蓝图 | Architect |
| `database/` | 数据库表设计、ER 图、索引策略 | Architect |
| `api/` | API 接口规范、请求/响应示例 | Architect + 各角色 |
| `prompt/` | AI Prompt 设计、角色设定、Skill 提示词 | AI Scientist |
| `tech/` | 技术选型理由、决策记录 | Architect |
| `deployment/` | 部署流程、环境配置、CI/CD | Architect |
| `qa/` | 合规审计记录、测试用例 | QA Engineer |

---

## 文档维护规范

### 新增功能时
1. 更新 `architecture/` 中的架构图
2. 更新 `database/` 中的表设计（如有数据库变更）
3. 更新 `api/` 中的接口文档（如有 API 变更）
4. 更新 `prompt/` 中的 Prompt 设计（如有 AI 变更）

### 代码变更时
1. 同步更新对应的文档
2. 在文档末尾添加变更记录
3. 确保文档与代码一致

---

## 快速导航

- [系统架构](architecture/) - 了解整体设计
- [数据库设计](database/) - 查看表结构和关系
- [API 文档](api/) - 接口规范和示例
- [Prompt 设计](prompt/) - AI 提示词和角色设定
- [技术选型](tech/) - 技术决策理由
- [部署文档](deployment/) - 部署和运维指南

---

## 变更记录

| 日期 | 变更内容 | 负责人 |
|------|----------|--------|
| 2025-01-30 | 初始创建文档结构 | Architect |
