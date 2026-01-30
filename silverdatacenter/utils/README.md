# 工具函数模块 (utils)

## 负责角色

Scraper (采集专家) - sdc-collector Worktree

---

## 模块职责

- 日志记录（`logger.py`）
- 数据去重（`deduplicator.py`）
- 数据验证（`validators.py`）

---

## 目录结构

```
utils/
├── __init__.py
├── logger.py          # 日志记录
├── deduplicator.py    # 数据去重
└── validators.py      # 数据验证
```

---

## 核心功能

### logger.py
- 基于 loguru 的日志配置
- 按模块划分日志文件
- 日志轮转与归档

### deduplicator.py
- 数据指纹生成
- 去重检测
- 去重统计

### validators.py
- 数据格式验证
- 业务规则验证
- 溯源信息验证

---

## 变更记录

| 日期 | 变更内容 | 负责人 |
|------|----------|--------|
| 2025-01-30 | 初始创建 | Scraper |
