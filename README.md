# game-review

English | [简体中文](README.zh-CN.md)

A Claude skill for reviewing the quality of a game. It plays the game, scores it by dimension, lists issues with evidence, and writes a review report with fixes ordered by priority.

It covers quality only. Compliance topics such as licensing, content rules, privacy, and store policies are out of scope.

> The skill's instructions and the reports it produces are written in Chinese. Claude follows them regardless of the language you talk to it in, but the report template is Chinese unless you ask for another language.

## What it does

- Plays blind first, then plays in depth, then runs destructive tests, and reads the code last to confirm what it saw.
- Scores in two layers:
  - **Gate layer** (stability, performance, controls and input, UI readability and adaptation): pass or fail, no score.
  - **Experience layer** (core gameplay, difficulty and pacing, onboarding, game feel and feedback, visuals, audio, writing, content and completeness): 1 to 5.
- Labels every issue with how it was found: played, inferred from code, or needs a human to confirm.
- Adjusts the bar to the stage. A prototype review answers "does the core gameplay work?"; a full release review answers "can this ship?"
- Requires any conclusion with a number in it to come from a simulation or calculation.

It works on HTML5 and web games, mini games, Unity/Godot/Cocos project folders, playable links, and design documents.

## Install

**Claude Code, personal (available in all projects)**

```bash
git clone https://github.com/liyouxin2025-del/game-review.git ~/.claude/skills/game-review
```

**Claude Code, single project**

```bash
git clone https://github.com/liyouxin2025-del/game-review.git .claude/skills/game-review
```

**claude.ai**: zip everything in this repository except `evals/`, rename the extension to `.skill`, and upload it under Skills in Settings.

After installing, start a new session and ask Claude to review a game, or type `/game-review`.

## Layout

| Path | Contents |
|---|---|
| `SKILL.md` | Main workflow |
| `references/rubric.md` | Criteria for each dimension and text anchors for the 1 to 5 scale |
| `references/playtest.md` | How to run and playtest a game |
| `references/genres.md` | What to focus on for each genre |
| `assets/report-template.md` | Report template |
| `scripts/project_scan.py` | Project scan script (Python standard library only) |
| `evals/` | Three test games with planted defects, plus grading criteria. Not needed to use the skill. |

## Known limitations

- Game feel, tension, and audio quality can only be judged by a person playing in real time. The report lists these under "needs human confirmation" and does not draw a conclusion.
- Real-time games that need fast reactions are observed by driving them with scripts, not by a person at the controls.
- Testing covered three single-file web games, one run each. Large projects and non-web engines have not been verified.
