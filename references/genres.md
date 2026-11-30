# Focus points by genre

Find the closest genre and read that section. For a hybrid, read each section that applies. These are the places where each genre most often goes wrong and that decide whether it succeeds. They are not a full checklist; the full checks are in `rubric.md`.

## Action / platformer / runner / dodge
- **Most important**: game feel and feedback, difficulty and pacing.
- Collision must be fair: read the code and compare the hitbox with the drawn shape. A hitbox larger than the shape makes the player feel "that didn't touch me".
- For jumping games, look for forgiveness (a short window to jump after leaving a ledge, input buffering for an early jump press). Lacking it is not an error, but having it clearly improves the feel and is worth suggesting.
- Whether movement is time-based. A fixed step per frame runs faster on high-refresh screens.
- For endless games, whether the difficulty growth has a cap: speed that grows without limit ends up unplayable, and a cap that comes too early makes the late game dull.
- This is the genre you are worst at playing in real time. Lean on script driving and calculation.

## Puzzle
- **Most important**: core gameplay, onboarding and goal clarity, difficulty and pacing.
- Whether every level has a solution (read the level data or write a simple search to verify), and whether there are unintended shortcuts.
- Whether each new mechanic is introduced alone and then combined with earlier ones.
- Whether there are undo and reset. A puzzle game with no undo makes mistakes too costly.
- Whether the player can walk into a dead end with no warning from the game.
- You can play this genre in full, so the evidence should be sufficient.

## Strategy / tower defence / card
- **Most important**: core gameplay (depth of decisions), difficulty and pacing (balance).
- Look for a dominant strategy: a unit, card or layout so clearly better that the other choices lose their point. Read the data and calculate value for cost.
- Whether information is sufficient: can the player see the numbers they need when deciding (damage, range, cost).
- Whether the economy runs away: too many resources to spend late on, or one early mistake that can never be recovered.
- Pacing: is there a speed-up option, and are the waits too long.

## Idle / incremental / numeric progression
- **Most important**: difficulty and pacing (the numeric curve), content and completeness.
- Work out the growth formulas for cost and output, and find when the first wall arrives and whether numbers overflow.
- Whether offline earnings and saves are reliable. Losing a save is a critical issue for this genre.
- Whether large numbers are readable.
- Whether something new unlocks at regular intervals.

## Roguelike
- **Most important**: core gameplay, difficulty and pacing, content and completeness.
- Whether random generation can produce unwinnable or certain-death situations.
- Whether runs differ enough from each other (play several and compare).
- Whether build options are balanced, and whether one is a must-pick.
- Whether restarting after death is quick.

## Narrative / text adventure / visual novel
- **Most important**: narrative and writing, content and completeness.
- Whether choices have consequences, and whether every branch can be played through with no dead links. Read the story data and map the branches.
- Writing quality: typos, grammar, consistent person and tense.
- Whether there are fast-forward, backlog and save.
- Game feel and difficulty mostly do not apply.

## Casual / hyper-casual / mini game
- **Most important**: onboarding and goal clarity, game feel and feedback.
- It must be understood within seconds or the player leaves.
- A round should be short and a restart fast (count the clicks and the wait between failing and playing again).
- Mostly played on phones: touch controls, portrait layout, one-handed play.
- Thin content is not a problem. Judge it by its positioning.

## Simulation / management
- **Most important**: core gameplay, UI readability, difficulty and pacing.
- The interface carries a lot of information. Check that the hierarchy is clear and that frequent actions are convenient.
- Whether there are clear short-term and long-term goals, or the player is left adrift.
- Whether the systems interact, or are isolated numbers.

## Multiplayer / versus
- Local multiplayer can be verified at a basic level by controlling both sides yourself.
- You usually cannot verify online play properly. List network sync, matchmaking and latency behaviour as not covered.
- Look at balance and first-move advantage.

## Design document or prototype (no playable version)
- Judge only the design intent for core gameplay and for difficulty and pacing, and whether the rules have holes or contradictions.
- Every conclusion is a "design inference". Say what needs verifying once a playable version exists.
