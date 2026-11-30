# Playtest methods

## Getting the game running

**Web / HTML5 games** (an `index.html`, or a start script in `package.json`):
- For a purely static game, start a local server in the game directory: `python -m http.server 8765` (in the background). Opening it over `file://` often fails to load assets because of cross-origin limits, so use a server.
- With a `package.json`, look for `dev` or `start` under `scripts`, install dependencies, then start it.
- Then open `http://localhost:8765/` with whatever browser tool you have.

Which browser tool depends on the environment: a built-in browser pane, a Chrome extension or Playwright all work. You need to open a page, take screenshots, click and press keys, read the console, and run scripts in the page. With none of these, do a static review and state in the report that the game was not actually played.

**Other engines** (Unity, Godot, Cocos and so on): look for a web build first (`Build/`, `build/web-mobile/`, an exported `index.html`). If there is one, treat it as a web game. If there is only a desktop build and you can control the desktop, run it directly. Otherwise do a static review.

Stop any server you started when you finish.

## What to do while playing

### Keep evidence at every step
- **Screenshots**: the start screen, normal play, every problem you find, the end screen. Save them in the screenshots folder beside the report, with names that describe the content, such as `03-level-2-soft-lock.png`.
- **Console**: read it once after launch and again after each phase. Copy the exact error text into the report.
- **Reproduction steps**: when you find a bug, write down "did what → saw what → should have been what" straight away, then do it again to confirm it reproduces. Record one-off problems too and mark them "could not reproduce".

### What to record during blind play
Play as someone opening the game for the first time, and note as you go:
- How many seconds after opening did I know what to do?
- How did I learn the controls? (written on screen, guessed, found by trying)
- What caused my first failure? Did I understand why at the time?
- What on the interface could I not make sense of?

These notes become the evidence for "onboarding and goal clarity".

### What to try during deep play
- How far normal play gets, and where it fails.
- Lazy play: one key only, standing in a corner, only the cheapest unit, mindless clicking. If lazy play does better than normal play, that is a balance problem.
- Get to the ending or the late game if you can. If you cannot, use a page script to read or change the game state and jump ahead (see below), and note in the report that this part was skipped to and not played through.

### Destructive test checklist
- Click the start button rapidly; click the main in-game action rapidly
- Press opposite direction keys together; hold a key down
- Keep pressing game keys on the end screen and the pause screen
- Resize the window during play; switch to a phone-sized viewport
- Switch to another tab for a while and come back (many games fast-forward or kill the player on return)
- Refresh the page during play and check the save and the state
- Restart several rounds in a row and look for leftover state (score not reset, objects stacking, speed rising)
- Push the character past the edge of the screen
- Hold the start / restart key down until you fail, and see whether it restarts instantly and skips the result screen
- Lose window focus while holding a direction key, come back, and see whether the key is stuck down
- Edit the local save (localStorage and the like) to an invalid value or an old format, then load, and look for NaN, errors, or a save that can never be written again

## Dealing with real-time games

You play by "screenshot → think → act", with seconds between steps, so you will do badly at games that need fast reactions. That is your limit and not the game's fault. Do not call a game too hard because you could not beat it. What to do:

1. **Observe and drive with page scripts.** A script in the page can read the game's internal state (score, object positions, current speed) and dispatch keyboard events directly. Look first at what game objects are reachable in the global scope.
2. **Write a simple auto-player.** A few lines such as "jump when an obstacle is within some distance" can play for you while you watch how the game changes over time. This verifies the difficulty curve, late-game behaviour and stability over a long run.
3. **Slow down or skip.** If you can change the time scale or set the level or score directly, use that to see late content.
4. **Read the numbers.** The difficulty curve is finally set by parameters in the code. Calculating how speed, spawn interval and so on change over time is more reliable than judging by feel.

**When the picture does not move and the game does not advance**: when the browser tab is in the background or the pane is hidden, `requestAnimationFrame` is paused. The game looks frozen but is simply not running. Confirm that this is the cause (timers still tick, but logic that depends on frame callbacks does not). If so, do not report it as a bug in the game. Switch method at once: advance the game by calling its own update function in a loop from a page script (for example `for (let i = 0; i < 600; i++) update();`), or run it in a headless browser. You control the number of frames advanced this way; convert to time at 60 frames per second and note this in the report.

**Numbers games (idle, management, progression)**: do not wait in real time. Copy the numeric rules into a short script and simulate one or two typical play styles ("always buy the best value", "click only, buy nothing") into the late game, recording the time of key milestones; or speed up the real code by calling the game's timer callbacks in a loop in the page. Time figures in the report may only come from such a simulation, with the play-style assumptions stated.

For every conclusion reached with these methods, say how in the report ("observed while driven by script", "calculated from the numbers"). Game feel, tension and satisfaction, which only a person playing in real time can experience, go under "needs human confirmation".

## Record the play coverage

The info box of the report needs these, so note them as you play:
- How long you actually played, how many rounds, how far you got
- What was covered and what was not (levels not reached, modes not tried, devices not tested)
- The environment (browser, viewport size)
- Which parts you saw through scripts or by skipping
