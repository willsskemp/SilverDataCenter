# Temporal 工作流模块 (workflows)

## 负责角色

Architect (架构师) - sdc-infra Worktree

---

## 模块职责

- 数据采集工作流（`data_collection.py`）
- AI 处理工作流（`ai_processing.py`）
- 内容生成工作流（`content_generation.py`）
- 推送通知工作流（`notification.py`）

---

## 目录结构

```
workflows/
├── __init__.py
├── data_collection.py    # 数据采集流
├── ai_processing.py      # AI 处理流
├── content_generation.py # 内容生成流
└── notification.py       # 推送通知流
```

---

## 工作流编排

```
数据采集流 → 向量化 → AI 分析 → 合规检查 → 溯源记录 → 格式化输出 → 推送通知
```

---

## 核心工作流

### data_collection
- 触发数据采集任务
- 处理采集异常（重试、降级）
- 记录采集日志

### ai_processing
- 调用 AI Agent 处理数据
- Self-Critic 反思循环
- 生成结构化内容

### content_generation
- 格式化 AI 生成内容
- 生成高对比度长图
- 溯源信息附加

### notification
- 推送通知到小程序
- 邮件/企业微信告警
- 用户画像匹配

---

## 变更记录

| 日期 | 变更内容 | 负责人 |
|------|----------|--------|
| 2025-01-30 | 初始创建 | Architect |
