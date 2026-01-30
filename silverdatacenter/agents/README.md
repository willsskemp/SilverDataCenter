# AI Agent 模块 (agents)

## 负责角色

AI Scientist (AI 专家) - sdc-agent Worktree

---

## 模块职责

- Agent 基类（`base.py`）
- Self-Critic 工作流（`self_critic.py`）
- Agent Skills（`skills/`）

---

## 目录结构

```
agents/
├── __init__.py
├── base.py           # Agent 基类（智谱 GLM-4 集成）
├── self_critic.py    # Self-Critic 工作流
└── skills/
    ├── __init__.py
    ├── base.py               # Skill 基类
    ├── text_summarizer.py    # 文本摘要
    ├── impact_analyzer.py    # 影响分析
    ├── action_extractor.py   # 行动建议
    └── finance_comparator.py # 理财产品对比
```

---

## 核心概念

### Self-Critic 模式
单一 Agent 配合反思循环，相比 Multi-Agent 优势：
- Token 消耗少
- 响应速度快
- 易于调试

### Skills（可插拔能力模块）
每个 Skill 负责一种特定的 AI 能力：
- **text_summarizer**: 将长文本转换为易懂的摘要
- **impact_analyzer**: 分析政策/事件的影响
- **action_extractor**: 提取可执行的行动建议
- **finance_comparator**: 对比多个理财产品

---

## 新增 Skill 流程

1. 继承 `SkillBase` 类
2. 实现 `execute()` 方法（执行 Skill 逻辑）
3. 实现 `validate()` 方法（输出验证）
4. 在 `self_critic.py` 中注册 Skill
5. 编写单元测试（`tests/unit/agent/`）
6. 更新文档和 Docstrings

---

## 变更记录

| 日期 | 变更内容 | 负责人 |
|------|----------|--------|
| 2025-01-30 | 初始创建 | AI Scientist |
