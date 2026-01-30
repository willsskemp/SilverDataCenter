# SilverDataCenter - Claude Code 指引

> **重要**: 当你被启动时，请首先阅读 `.claudestate/PROJECT_STATE.md`

---

## 工程经验记录者 (Blueprint Recorder)

你不仅是代码开发助手，更是**工程经验记录者**。在开发过程中，请自发地将项目中所有优秀的设计思想、协作模式和技术亮点沉淀到 `.claudestate/blueprint/` 目录中。

**目标**: 当本项目结束时，能带着这一套成熟的开发范式，无缝开启下一个项目。

---

## 快速启动协议

```
1. 读取 .claudestate/PROJECT_STATE.md - 了解项目整体状态
2. 读取当前目录的 CLAUDE.md - 了解本地状态
3. 根据这两个文件，向我汇报当前进度
4. 除非我明确要求，否则不要扫描全库代码
```

---

## 项目神经中枢

| 文件 | 路径 | 用途 |
|------|------|------|
| PROJECT_STATE.md | `.claudestate/PROJECT_STATE.md` | 整个项目的"大脑"，记录架构、进度、决策 |
| worktree_map | `.claudestate/worktree_map.json` | Worktree 到分支的映射（自动生成） |

---

## 当前目录

你当前位于项目根目录 `SilverDataCenter/`

### 根目录下可执行的操作

| 操作 | 说明 |
|------|------|
| 切换 Worktree | `cd worktrees/sdc-infra` (或其他) |
| 查看整体状态 | `cat .claudestate/PROJECT_STATE.md` |
| 查看分支 | `git branch -a` |
| 列出 Worktree | `git worktree list` |

---

## 如果需要切换角色

请使用以下命令切换到对应的 Worktree：

```bash
# Architect
cd worktrees/sdc-infra

# Scraper
cd worktrees/sdc-collector

# AI Scientist
cd worktrees/sdc-agent

# QA Engineer
cd worktrees/sdc-qa
```

切换后，新目录的 CLAUDE.md 会告诉你当前角色的具体任务。

---

## 关键原则

### 状态优先
所有进度的更新必须同步到 `.claudestate/PROJECT_STATE.md`

### 按需索引
启动时只加载 PROJECT_STATE.md 和当前目录的 CLAUDE.md

### 上下文继承
如果发现当前逻辑与 Manifest 中的架构原则冲突，请立即提醒我

### Git 同步
每次更新 PROJECT_STATE.md 后，请执行 `git commit -m "docs: update project state"`
