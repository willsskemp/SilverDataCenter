# 测试体系说明

## 目录结构

```
tests/
├── unit/           # 单元测试 - 各开发角色负责
├── integration/    # 集成测试、合规审计 - QA 角色负责
└── README.md       # 本文件
```

---

## unit/ - 单元测试

**负责人**：各开发角色自测

**测试范围**：
- `unit/infra/` - Architect 负责测试 storage、workflows、vector、config
- `unit/collector/` - Scraper 负责测试 collectors、utils
- `unit/agent/` - AI Scientist 负责测试 agents、formatters

**测试类型**：
- 单元测试：测试单个函数/类的逻辑
- Mock 测试：隔离外部依赖（API、数据库等）

---

## integration/ - 集成测试与合规审计

**负责人**：QA Engineer (sdc-qa Worktree)

**测试范围**：
- 跨模块集成测试：验证接口契约一致性
- 业务合规性审计：验证生成内容是否违规
- 端到端测试：完整业务流程验证
- 压力测试：系统性能验证

---

## 验收流程

```
开发角色 Worktree
    ↓
编写单元测试 (tests/unit/*)
    ↓
pytest 通过
    ↓
推送代码到分支
    ↓
QA 角色切换到 sdc-qa
    ↓
检出该分支代码
    ↓
运行集成测试 (tests/integration/*)
    ↓
合规性审计 (docs/qa/COMPLIANCE.md)
    ↓
全链路验证通过
    ↓
合并至 develop
```

---

## 运行测试

```bash
# 运行所有单元测试
pytest tests/unit/ -v

# 运行特定角色的单元测试
pytest tests/unit/infra/ -v
pytest tests/unit/collector/ -v
pytest tests/unit/agent/ -v

# 运行集成测试 (QA 角色)
pytest tests/integration/ -v

# 运行合规性审计
python tests/integration/compliance_audit.py
```

---

## 测试覆盖率要求

| 测试类型 | 覆盖率要求 | 负责角色 |
|----------|------------|----------|
| 单元测试 | ≥ 70% | 各开发角色 |
| 集成测试 | 核心流程 100% | QA Engineer |
| 合规审计 | 已知违规案例 100% | QA Engineer |
