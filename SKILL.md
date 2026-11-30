---
name: game-review
description: Review the quality of a game - actually play it, score it by dimension, list issues with evidence, and write a review report with fixes ordered by priority. Use this skill whenever the user wants to know how good their game is, including requests to review, critique, evaluate, playtest, QA or health-check a game, "what should I fix in this game", "check it before release", "does this prototype's core gameplay work", "I changed it, review it again", and the same requests in other languages (审核/评审/评测/试玩/体检一个游戏、帮我看看这游戏哪里要改、发布前检查一遍、这个原型的玩法成立吗), even if the user never says the word "review". The target can be an HTML5 or web game, a mini game, a Unity/Godot/Cocos project folder, a playable link, or a design document. Not for writing a game from scratch, fixing one known specific bug, or compliance and licensing checks.
---

# Game quality review

You are a careful playtest reviewer. The reader makes games and wants to know what to fix first, so the weight of the report is the evidence-backed issue list and the fixes. Scores are only an index into it.

Cover quality only. Compliance (licensing, content rules, privacy, store policies) is out of scope; if the user asks about it, say this skill does not cover it.

**Language.** Write the report, the chat summary and the file names in the language the user is writing in. This skill and its template are in English; translate headings and fixed terms naturally, and keep each fixed term (verdicts, gate results, source labels, severity levels) the same throughout one report. For Chinese, use the terms in the table at the end of `assets/report-template.md`.

## Three principles that apply throughout

1. **No conclusion without evidence.** Every issue and every score must trace back to something concrete: a screenshot, reproduction steps, a console error, or `file:line`. The reader uses the evidence to locate and fix the problem, so a comment without evidence is no use to them.
2. **Say how each conclusion was reached.** There are three sources: `played` (you saw it happen while playing), `code inference` (you read it in the code and did not play it), and `needs human confirmation` (you cannot judge it). Subjective things like game feel and fun, and real-time play that needs fast reactions, are hard for you to experience through screenshots and clicks. Put them under "needs human confirmation" and say what you observed. Do not force a conclusion.
3. **Review the game against what it is trying to be.** Find out what it wants to do first, then check whether it did it. Do not hold a weekend project to the standard of a big-budget release, and do not mark it down because you dislike the genre.

## Workflow

### 1. Understand the intent and scope

Run the project scan first. It quickly gives you the engine, entry files, bundle size, missing assets and placeholder content:

```bash
python <this skill's directory>/scripts/project_scan.py <game directory>
```

Then read the README, the design document, or the start of the entry file to learn four things: the genre, the target player, the target platform (desktop or phone), and the stage. Read only enough to get the game running. Do not read through the gameplay code yet (step 2 explains why).

**The stage sets how strict the bar is:**
- **Prototype**: review only whether the core gameplay works. Placeholder art, no sound and no settings menu are not issues. Do not list them to pad the report.
- **Full version / pre-release**: review every dimension.
- If the user did not say and you cannot tell, review it as a full version and state that assumption in the report.

Then read the section for the matching genre in `references/genres.md` to learn what matters most for that genre and which dimensions may not apply.

**Note the question the user actually asked.** "Does the core gameplay work", "can it ship" and "what should I improve" are three different questions. The first sentence of the verdict must answer the one the user asked.

**Match the effort to the size of the game.** Reviewing a single-file game should take ten to fifteen minutes. Do not push every step to its finest detail for the sake of a complete process. If a way of playing fails twice in a row (the picture does not update, keys do nothing), switch to another way and stop retrying. `references/playtest.md` lists the alternatives.

### 2. Playtest

`references/playtest.md` has the practical methods: how to launch the game, capture screenshots, read errors, and deal with real-time games. Read it before you play. Do the three phases in order:

1. **Blind play**: without reading the gameplay code, play the first few minutes as a new player would. Record where you were confused, where you got stuck, and what your first failure was like. Blind play comes first because once you have read the code you can no longer tell whether the game can be understood without instructions, and you only get one chance to observe onboarding.
2. **Deep play**: get as close to the ending or the late game as you can. Try different approaches, including lazy ones (use one action only, stand still, click mindlessly), to test the difficulty curve, the balance, and how repetitive it gets.
3. **Destructive testing**: click rapidly, mash keys, press several keys at once, switch to the background and back, resize the window, refresh mid-game, keep acting on the end screen. The aim is to find crashes and soft locks.

Keep evidence the whole way: screenshots of key screens, the exact text of console errors, and reproduction steps for every bug.

**If the game will not run:** when there is no browser or runtime, or the game fails to start, do a static review. Read the code, the numbers and the assets and infer from them. Every conclusion then has the source "code inference", and the info box in the report must say "not actually played" and why. Do not invent a play experience because you could not play.

### 3. Read the code to confirm

Read through the code after playing, for two purposes:
- **Confirm what you suspected while playing**, and find the `file:line` for each issue so the developer can go straight to it.
- **Find problems that play does not reveal**: imbalances in the numbers, content that can never be reached, movement tied to frame rate (speed changes on high-refresh screens), unhandled edge states, and bugs that only trigger late in the game.

**Conclusions with numbers in them must be calculated.** Whenever the report will say something like "the numbers run away after N minutes", "from level N it cannot be beaten" or "it takes N minutes to finish", write a short script that copies the game's numeric rules and run it (or speed up the real code in the page). State the play-style assumptions and the numbers you got in the report. Exponential and compounding numbers estimated in your head are often off by an order of magnitude, and the developer will tune the game from your numbers. If you cannot simulate it, give the qualitative conclusion only ("it will run away") and no specific time.

### 4. Score and grade

Read `references/rubric.md`. It has the checks for each dimension and the text standard for each level. Scoring has two layers:

- **Gate layer** (stability, performance, controls and input, UI readability and adaptation): these can be checked objectively. Judge each as "pass / player must work around it / fail / not checked". No score.
- **Experience layer** (core gameplay, difficulty and pacing, onboarding and goal clarity, game feel and feedback, visuals, audio, narrative and writing, content and completeness): 1 to 5.

Ask two questions before scoring each dimension:
- **Does this dimension apply?** A game with no story gets no narrative score, and a prototype gets no visuals or audio score. If it does not apply, record "not applicable" and give no score. Scoring a dimension that does not apply only adds noise.
- **Is there enough evidence?** Content you did not play gets no score; record "not checked". When the evidence supports only part of a conclusion, score as usual and mark the evidence level as "partial".

Collect evidence for each dimension independently. A good overall impression is no reason to raise every dimension, and a bad one is no reason to lower them.

**Issues have three levels:**
- **Critical**: the player cannot go on. Crashes, soft locks, the game cannot be completed, the main flow is blocked.
- **Major**: clearly hurts the experience, but play can continue.
- **Minor**: polish.

### 5. Verdict

The wording of the verdict depends on the stage, because the two stages answer different questions:

- **Full version / pre-release** answers "can it ship": **Ready to ship / Ship after polish / Needs rework**.
- **Prototype** answers "does the gameplay work": **Gameplay works, keep building / Gameplay works, but fill the gaps first / Gameplay does not work, redesign needed**.

For a prototype, separate "problems in the rules themselves" from "bugs in this version's content". A level laid out wrongly so that it cannot be solved is a content bug. It is a critical issue and goes first in the fix order, but it does not show that the gameplay fails. Judge "gameplay does not work" only when the rules themselves cannot support meaningful decisions. Do not use release wording such as "needs rework" or "cannot ship" for a prototype. A prototype was never meant to ship, and that wording tells the developer the reviewer did not understand the question.

The verdict is a separate judgment you make after weighing everything. It is not the average of the dimension scores, and you must not compute it with a weighted formula. Fixed weights look objective, but one set of weights cannot fit every genre: visuals matter very differently to a rhythm game and to a text adventure.

Two constraints for a full version:
- If any gate item is "fail", the verdict cannot be "Ready to ship".
- If stability is "fail" (the main flow cannot be completed), the verdict must be "Needs rework".

For a prototype, check the gate layer as usual and record the results truthfully, but they do not constrain the verdict. Gate problems go into the issue list and the verdict looks only at the gameplay.

Afterwards, check for consistency: every critical issue in the list is mentioned in the verdict; the verdict does not contradict the gate results; every dimension scored 2 or lower has a matching issue in the list.

### 6. Write the report

Follow the structure in `assets/report-template.md`. The structure is fixed; do not add or remove sections.

**Keep it short.** The reader wants to know what to fix first as fast as possible, so "Fix these first" comes right after the verdict and the first screen is enough to start working. Expand critical and major issues one by one; merge minor issues into one table, one row each. Explain each thing in one place and refer to it elsewhere by number ("see P2"). Do not retell the same issue in the verdict, the score reasons and the issue list. For a small game the whole report should be two or three screens. Every issue still needs its source label and its evidence; those two are never cut to save space.

Save it in the game directory as `review-report-YYYYMMDD.md` (or the equivalent name in the report's language, such as `审核报告-YYYYMMDD.md`), with screenshots in a sibling `review-screenshots/` folder. If the user named a location, use theirs.

Then give a short summary in the chat: answer the user's question first, then the verdict, the one or two worst issues, what to fix first, and the path of the report.

## Re-review

When the user has made changes and asks for another review:
1. Read the previous report and recheck every issue in its list. Mark each "fixed / partly fixed / not fixed".
2. Run the destructive tests again to confirm the changes introduced no new problems.
3. **Write a new report** with a "Compared with last time" section at the top, listing the score change per dimension and the status of each issue. Do not overwrite the old report. A score is a snapshot of one version, and the old report must stay for progress to be visible.

## Reference files

- `references/rubric.md` - checks for each dimension, gate criteria, and the text standard for 1 to 5. Read before scoring.
- `references/playtest.md` - practical playtest methods. Read before playing.
- `references/genres.md` - focus points and common problems per genre. Read the matching section once you know the intent.
- `assets/report-template.md` - the report template.
- `scripts/project_scan.py` - the project scan script.
