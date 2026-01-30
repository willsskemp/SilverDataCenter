# 视觉格式化器模块 (formatters)

## 负责角色

AI Scientist (AI 专家) - sdc-agent Worktree

---

## 模块职责

- 格式化器基类（`base.py`）
- 图片生成器（`image_generator.py`）
- 模板（`templates/`）

---

## 目录结构

```
formatters/
├── __init__.py
├── base.py               # 格式化器基类
├── image_generator.py     # 图片生成器
└── templates/
    ├── __init__.py
    ├── brief_template.py      # 简报模板
    └── finance_compare.py    # 理财对比模板
```

---

## 核心功能

### 高对比度配色方案

```python
COLORS = {
    "background": "#FFFFFF",
    "text_primary": "#000000",
    "text_secondary": "#333333",
    "accent_red": "#E53935",      # 重要/负面信息
    "accent_green": "#43A047",     # 正面/好消息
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

### 图片生成
- 1080x1920 高对比度大字长图
- 支持多种模板（简报、对比表、摘要）
- 自动溯源信息附加

---

## 输出规格

- 分辨率：1080x1920
- 格式：PNG
- 质量：95%

---

## 变更记录

| 日期 | 变更内容 | 负责人 |
|------|----------|--------|
| 2025-01-30 | 初始创建 | AI Scientist |
