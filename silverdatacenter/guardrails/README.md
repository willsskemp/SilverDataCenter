# 合规护栏模块 (guardrails)

## 负责角色

QA Engineer (测试专家) - sdc-qa Worktree

---

## 模块职责

- 业务边界检查（`boundary_checker.py`）
- 内容审核（`content_audit.py`）

---

## 目录结构

```
guardrails/
├── __init__.py
├── boundary_checker.py    # 业务边界检查
└── content_audit.py       # 内容审核
```

---

## 核心功能

### 业务边界检查
- 禁用关键词检测
- 官方来源验证
- 违规内容拦截

### 内容审核
- LLM 审计（使用智谱 GLM-4）
- 人工抽检接口
- 违规案例记录（`docs/qa/COMPLIANCE.md`）

---

## 禁用关键词

配置在 `settings.FORBIDDEN_KEYWORDS`：
- 处方
- 诊断
- 用药
- 治疗
- 开药

### 官方来源例外

配置在 `settings.ALLOWED_OFFICIAL_DOMAINS`：
- mohrss.gov.cn
- mca.gov.cn
- nhsa.gov.cn
- gov.cn

---

## 审计流程

```
生成内容 → 关键词检测 → 来源验证 → LLM 审计 → [PASS/REJECT]
                                       ↓
                               记录到 COMPLIANCE.md
```

---

## 变更记录

| 日期 | 变更内容 | 负责人 |
|------|----------|--------|
| 2025-01-30 | 初始创建 | QA Engineer |
