# Quality review: <game name>

| Item | Details |
|---|---|
| Review date | YYYY-MM-DD |
| Version reviewed | Version number, commit, or file modification date |
| Genre and stage | For example: endless runner, full version |
| Target platform | For example: desktop browser |
| Review method | Played + code check / static review only (say why) |
| Play environment and coverage | Browser, viewport size; time played, number of runs, furthest progress; which parts were script-driven or reached by skipping |
| Not covered | Content not played or not verifiable |

## Verdict: (pick one for the stage)

Full version: Ready to ship / Ship after polish / Needs rework.
Prototype: Gameplay works, keep building / Gameplay works, but fill the gaps first / Gameplay does not work, redesign needed.

The first sentence answers the question the user asked. Then one or two sentences on what the game is trying to do, whether it did it, and the biggest problem now. Mention every critical issue here by number, without expanding it.

## Fix these first

Three to five items in order. One sentence each: what to change and why it sits at this position, with the issue number.

1. 

## Gate checks

| Item | Result | Basis | Evidence |
|---|---|---|---|
| Stability | Pass / Player must work around it / Fail / Not checked | What was tested and what was seen | Sufficient / Partial |
| Performance | | | |
| Controls and input | | | |
| UI readability and adaptation | | | |

## Experience scores

| Dimension | Score | Reason in one sentence | Evidence |
|---|---|---|---|
| Core gameplay | 1-5 / Not applicable / Not checked | | Sufficient / Partial |
| Difficulty and pacing | | | |
| Onboarding and goal clarity | | | |
| Game feel and feedback | | | |
| Visuals | | | |
| Audio | | | |
| Narrative and writing | | | |
| Content and completeness | | | |

Scale: 5 excellent, 4 good, 3 acceptable, 2 flawed, 1 does not work. The verdict is a separate judgment, not the average of these scores.

## Strengths

Things to keep when revising. Two to four items, one sentence each on what is good about it.

- 

## Issues

Ordered by severity. Expand critical and major issues one by one; merge minor issues into the table that follows.

### P1 Issue title
- **Level / Dimension / Source**: Critical or Major / the dimension / Played, Code inference, or Needs human confirmation
- **What the player sees**: 
- **Evidence**: reproduction steps, screenshot path, exact error text, `file:line`; for conclusions with numbers, how they were calculated
- **Suggested fix**: what to change, specifically

### P2 Issue title
(same as above)

### Minor issues

| No. | Issue | Dimension | Source | Evidence | Fix |
|---|---|---|---|---|---|
| P7 | | | | `file:line` or reproduction steps | |

## Needs human confirmation

Things you cannot judge and a person must confirm by playing. One or two sentences each: what you observed and what you want confirmed.

- 

<!-- Everything below is guidance for the reviewer. Do not copy it into the report. -->

## Fixed terms in Chinese

Use these when the report is in Chinese, so that reports stay consistent with each other.

| English | 中文 |
|---|---|
| Ready to ship / Ship after polish / Needs rework | 可以发布 / 打磨后发布 / 需要返工 |
| Gameplay works, keep building | 玩法成立，可以继续做 |
| Gameplay works, but fill the gaps first | 玩法成立，但要先补上缺的部分 |
| Gameplay does not work, redesign needed | 玩法不成立，需要重新设计 |
| Pass / Player must work around it / Fail / Not checked | 通过 / 需玩家自行绕过 / 不通过 / 未检验 |
| Played / Code inference / Needs human confirmation | 实测 / 代码推断 / 待真人确认 |
| Critical / Major / Minor | 严重 / 重要 / 轻微 |
| Sufficient / Partial | 充分 / 部分 |
| Not applicable | 不适用 |
| Section titles: Verdict, Fix these first, Gate checks, Experience scores, Strengths, Issues, Minor issues, Needs human confirmation | 总评、最该先改的事、门槛检查、体验评分、亮点、问题清单、轻微问题、待真人确认 |
| Dimensions: Stability, Performance, Controls and input, UI readability and adaptation | 稳定性、性能、操控与输入、界面可读性与适配 |
| Core gameplay, Difficulty and pacing, Onboarding and goal clarity, Game feel and feedback | 核心玩法、难度与节奏、上手与目标清晰度、操作手感与反馈 |
| Visuals, Audio, Narrative and writing, Content and completeness | 视觉表现、音频、叙事与文案、内容量与完成度 |
