# game-review

[English](README.md) | 简体中文

一个用于审核游戏质量的 Claude skill：实际试玩游戏，按维度评分，列出带证据的问题清单，给出按优先级排序的改进建议，产出一份审核报告。

只管质量，不管合规（版号、内容红线、隐私、平台上架规则都不在范围内）。

> skill 本体是英文写的。审核报告会用你提问时的语言来写，中文报告有一套固定的中文术语。

## 它做什么

- 先盲玩，再深入试玩，再做破坏性测试，最后读代码核实
- 两层评分：门槛层（稳定性、性能、操控与输入、界面可读性与适配）只判定通过与否；体验层（核心玩法、难度与节奏、上手、手感与反馈、视觉、音频、文案、内容量）打 1–5 分
- 每条问题标明来源：实测、代码推断、待真人确认
- 按阶段收放标准：原型只回答"玩法成不成立"，完整版回答"能不能发布"
- 带数字的结论必须来自模拟或计算

适用对象：H5/网页游戏、小游戏、Unity/Godot/Cocos 等工程目录、可玩链接或策划案。

## 安装

**Claude Code（个人，所有项目可用）**

```bash
git clone https://github.com/liyouxin2025-del/game-review.git ~/.claude/skills/game-review
```

**Claude Code（单个项目）**

```bash
git clone https://github.com/liyouxin2025-del/game-review.git .claude/skills/game-review
```

**claude.ai**：把本仓库除 `evals/` 外的内容打成 zip，扩展名改为 `.skill`，在设置的 Skills 里上传。

安装后开一个新会话，说"帮我审核一下这个游戏"，或输入 `/game-review`。

## 目录

| 路径 | 内容 |
|---|---|
| `SKILL.md` | 主流程 |
| `references/rubric.md` | 各维度的判定标准和 1–5 分文字锚点 |
| `references/playtest.md` | 试玩的具体操作方法 |
| `references/genres.md` | 各游戏类型的侧重点 |
| `assets/report-template.md` | 报告模板 |
| `scripts/project_scan.py` | 工程体检脚本（仅用 Python 标准库） |
| `evals/` | 三个埋了已知缺陷的测试游戏和核对项，使用 skill 时不需要 |

## 已知局限

- 手感、紧张感、音频质量等只有真人实时游玩才能判断的内容，报告会列在"待真人确认"里，不下结论。
- 需要快速反应的实时游戏靠脚本驱动来观察，不是真人操作。
- 测试只覆盖了三个单文件网页小游戏，每个用例各跑一次；大型工程和非网页引擎未经验证。
