# Scoring standard

Scoring has two layers. The gate layer covers things that can be checked objectively and gets a judgment with no score. The experience layer is scored 1 to 5.

## Contents
- Gate layer: stability, performance, controls and input, UI readability and adaptation
- Shared levels for the experience layer
- Experience dimensions: core gameplay, difficulty and pacing, onboarding and goal clarity, game feel and feedback, visuals, audio, narrative and writing, content and completeness
- Evidence level

---

## Gate layer

Give each item one of four results:

| Result | Meaning |
|---|---|
| Pass | No problem found |
| Player must work around it | There is a problem, but the player can continue by refreshing, using another input method, resizing the window, and so on |
| Fail | There is a problem and the player cannot work around it, or it sits on the main flow |
| Not checked | Could not be checked (for example, the game could not be run). Say why |

A gate result needs "what was tested, in what environment, and what was seen" beside it. A bare conclusion is not enough.

For a prototype, check the gate layer as usual and record the results truthfully, but they do not constrain the verdict (a prototype's verdict only answers whether the gameplay works). If one level or one piece of content in a prototype is laid out wrongly and cannot be completed, stability is still "fail": name the piece of content, and say in the basis that the rest runs normally, so the reader does not think the whole prototype is broken.

### Stability
Check: does it start; can the main flow be played from beginning to end; are there crashes, blank screens or soft locks (the picture is still there but play cannot continue); are there uncaught errors in the console; did every asset load; do saving and loading work; is the state clean after a restart.

- **Fail**: does not start; the main flow cannot be completed; crashes or soft locks in normal play; state left over after a restart makes play impossible.
- **Player must work around it**: crashes or soft locks only under unusual input (mashing, switching to the background), and a refresh recovers.
- **Pass**: no problem in normal play or in destructive testing. Console warnings that do not affect play do not block a pass, but list them as minor issues.

### Performance
Check: load time; whether play is smooth, especially when the most objects are on screen; whether it gets slower the longer you play (objects not released); whether the bundle size fits the content.

Look at frame rate together with stutter: a high average with occasional hitches feels worse than a steady lower rate. Leave loading and menu screens out.

- **Fail**: constant stutter that affects control; becomes unplayable or freezes after a while, every time.
- **Player must work around it**: clear frame drops in particular scenes but play can continue; loading takes too long.
- **Pass**: smooth throughout.

You usually cannot measure frame rate precisely. What you can do: read the code to see whether objects are released and whether loops waste work; read object counts over time with a page script; observe after a long run. When you cannot measure, say "code inference".

### Controls and input
Check: does every stated control work; are all input methods of the target platform supported (a game that claims phone support needs touch controls); is input dropped or clearly delayed; do keys conflict with browser defaults (space and arrow keys scrolling the page); does input work after losing and regaining focus; is movement tied to frame rate (a fixed step per frame, where time-based movement is needed, runs faster on high-refresh screens).

- **Fail**: a core control does not work; the game cannot be controlled at all on the target platform.
- **Player must work around it**: one control has a problem but there is an alternative; the player must click the game once before the keyboard responds.
- **Pass**: every control is reliable on the target platform.

### UI readability and adaptation
Check: is text readable on the target screen (size, contrast); is important information covered or off screen; does the layout hold at different window sizes and orientations; are the basics there (pause, restart, mute); is colour the only way some information is conveyed.

- **Fail**: key information cannot be seen or read; the layout breaks at common screen sizes of the target platform and the game cannot be played.
- **Player must work around it**: the layout breaks at some sizes but is fine after resizing; pause or restart is missing.
- **Pass**: clear and usable at the common sizes of the target platform.

---

## Shared levels for the experience layer

Every experience dimension uses these levels. Each dimension then has its own, more specific wording.

| Score | Name | Meaning |
|---|---|---|
| 5 | Excellent | This dimension is itself a reason to play the game. Rare; do not give it lightly. |
| 4 | Good | Done well, with small flaws that do not affect the experience. |
| 3 | Acceptable | Works, with no clear problem and no highlight. Most dimensions of most games belong here. |
| 2 | Flawed | Clear problems that players will notice and dislike. |
| 1 | Does not work | The dimension was basically not achieved and drags the whole game down. |

3 means "acceptable", not "bad". Do not crowd the scores into 4 and 5: if every dimension is a 4, the scores no longer show what to fix first. Whole numbers only.

A dimension that does not apply is recorded as "not applicable", and one you did not check as "not checked". Neither gets a score.

---

## Experience dimensions

### Core gameplay
The question: is the thing the player does over and over interesting in itself?

Check: what decisions the player makes moment to moment, and whether they matter (different choices lead to different results); whether one "no-brainer" option makes every other choice pointless; whether success comes from skill or judgment, or from pure luck or pure repetition; whether there is still something new to learn after a few rounds.

- 5: the core loop makes you want one more round, decisions have depth, and new approaches keep turning up.
- 4: the loop works and is fun; depth is limited or the late game is a little repetitive.
- 3: the loop works and is playable but has nothing memorable.
- 2: there is gameplay, but decisions do not matter, a no-brainer option exists, or it quickly becomes repetitive labour.
- 1: it is unclear what the player should do, or doing it has no feedback and no consequence.

### Difficulty and pacing
The question: does the challenge match the player's growth, and does the time have a good rhythm of tension and rest?

Check: is the start too hard and off-putting or too easy and dull; does difficulty rise with progress, and smoothly; are there sudden walls or unwinnable situations; is there a strategy that always wins; does failure feel like "my mistake, I can do better next time"; is a round the right length; are there long stretches with nothing to do.

Confirm the numbers in the code: simulate with a script how the difficulty parameters (speed, spawn interval, health, score, cost and output) change over time or by level, and look for runaway growth or an early cap. Specific times and amounts in the report must come from a simulation and never from mental arithmetic. If you cannot simulate, give a qualitative conclusion only.

- 5: the curve is carefully tuned and always stays in the "challenging but achievable" range.
- 4: right overall; some stages are a little hard or easy.
- 3: playable, but difficulty barely changes or rises in a monotonous way.
- 2: clearly unbalanced: a wall, a strategy that always wins, unwinnable situations, or long dead time.
- 1: the difficulty makes the game unplayable (it cannot be won, or it cannot be lost).

### Onboarding and goal clarity
The question: can a new player work out what to do and how, without outside instructions?

Check: does the player know the goal within seconds of starting; is the player told the controls; are the rules learned naturally through play, through a wall of text, or not taught at all; does the player know why they failed the first time; do the numbers and icons on screen explain themselves.

This dimension can only be judged for real during blind play. Write down your own confusion as it happens.

- 5: no text needed; you learn by playing, and every new mechanic is introduced well.
- 4: quick to pick up; a few rules take trial and error.
- 3: instructions exist and are enough, but you learn by reading and not by being guided.
- 2: key information is missing; the player has to guess the controls or the goal.
- 1: no idea what to do.

### Game feel and feedback
The question: does the game answer each of the player's actions clearly, promptly and satisfyingly?

Check: does the character or interface respond at once to input; do events such as scoring, taking damage, dying and levelling up have clear visual or audio feedback; can the player always see the current state (health, score, cooldowns); does collision match what is drawn; are key moments emphasised (screen shake, hit pause, particles, sound).

You can hardly experience game feel through screenshots and clicks. What you can confirm is whether feedback exists and whether collision is reasonable (read the code and compare the hitbox with the drawn shape). Whether it feels good goes under "needs human confirmation".

- 5: every action gets a response that is just right, and controlling the game is fun in itself.
- 4: feedback is complete and clear but lacks some emphasis.
- 3: the basic feedback is there but flat.
- 2: important events have no feedback, or collision does not match the picture and feels unfair.
- 1: after acting, you do not know what happened.

### Visuals
The question: is the picture consistent, clear, and in keeping with the mood the game wants? Judge the quality of execution and not the scale of production: simple geometric shapes can score high if they are consistent and clear.

Check: is the art style consistent; are game objects easy to tell apart from each other and from the background; are animations smooth; is there placeholder art, stretching or misalignment.

For a prototype, record "not applicable".

- 5: a distinct, consistent style; the picture is attractive in itself.
- 4: consistent, clear and clean.
- 3: fine to look at, with no clear problem and no style.
- 2: mixed styles, objects hard to tell apart, or obvious placeholder art and misalignment.
- 1: the picture gets in the way of play.

### Audio
The question: does sound support the experience?

Check: are there sound effects and music; do the effects match the events; is the volume balanced; can it be muted; does the music loop naturally.

You cannot hear. All you can confirm is whether the code has audio and which events trigger sound. Quality goes under "needs human confirmation". When a game has no audio at all: for a prototype, record "not applicable"; for a full version it is an issue, and the score is 1 or 2.

- 5: sound effects and music clearly improve the experience.
- 4: complete effects and fitting music.
- 3: basic sound effects.
- 2: many effects missing, or harsh or mismatched sounds.
- 1: a full version with no sound at all.

### Narrative and writing
The question: is the text clear, correct and in keeping with the game's mood?

Check: for games with a story, whether the story is complete, the characters hold up, and the text ties in with the gameplay; for every game, whether interface text has typos, grammar errors, mixed languages, untranslated strings or placeholder text.

For a game with no story and very little interface text, judge only whether the text is correct. With almost no text at all, record "not applicable".

- 5: the writing is a highlight in itself.
- 4: fluent, accurate, with style.
- 3: correct and sufficient.
- 2: typos, grammar errors or placeholder text.
- 1: so many errors that the text is hard to understand.

### Content and completeness
The question: is this a complete game, and is there enough content to carry the experience it wants to give?

Check: is there a full structure of start, middle and end; is there a win or an ending, or can you only play until you fail; does the amount of content fit the game's positioning; are there clearly unfinished parts (buttons that do nothing, empty menus); is there a reason to replay (high score, different levels, unlocks).

For a prototype, record "not applicable".

- 5: rich content, high completeness, replay value.
- 4: complete structure, content that fits the positioning.
- 3: complete structure, thin content.
- 2: basic structure such as an ending or a high score is missing, or there are clearly unfinished parts.
- 1: only a fragment, not a complete game.

---

## Evidence level

Mark one beside each judgment or score:

- **Sufficient**: you played the main content this dimension concerns, and confirmed it in the code.
- **Partial**: you covered only part (for example, only the early game), or you have code inference with no play.
- **Insufficient**: too little evidence. Give no score and record "not checked".
