# 数据采集模块 (collectors)

## 负责角色

Scraper (采集专家) - sdc-collector Worktree

---

## 模块职责

- 数据采集器基类（`base.py`）
- 数据源注册表（`registry.py`）
- 各类数据源采集器（`official/`, `health/`, `finance/`）

---

## 目录结构

```
collectors/
├── __init__.py
├── base.py           # 采集器基类
├── registry.py       # 数据源注册表
├── official/         # 官方数据源
│   ├── __init__.py
│   └── mohrss.py   # 人社部官网
├── health/          # 健康数据源
│   └── __init__.py
└── finance/         # 理财数据源
    ├── __init__.py
    └── chinalc.py  # 中国理财网
```

---

## 核心功能

### BaseCollector
采集器基类，提供以下能力：
- Playwright 浏览器驱动
- 反爬机制处理（User-Agent 轮换、请求延迟）
- 数据指纹化（去重）
- 溯源信息记录

### Registry
数据源注册表，管理所有采集器：
- 注册新数据源
- 按类别查询采集器
- 批量触发采集任务

---

## 新增数据源流程

1. 继承 `BaseCollector` 类
2. 实现 `fetch()` 方法（抓取数据）
3. 实现 `parse()` 方法（解析数据）
4. 在 `registry.py` 中注册采集器
5. 在 `config/sources.yaml` 中添加配置

---

## 变更记录

| 日期 | 变更内容 | 负责人 |
|------|----------|--------|
| 2025-01-30 | 初始创建 | Scraper |
