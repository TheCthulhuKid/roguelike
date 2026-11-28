# Manual checklists

Tick these off by playing. Run the game with `.venv/bin/python -m roguelike`.

## Step 1: A moving @

Covered by tests: `clamp` keeps a value inside its range (`tests/test_main.py`).
Everything below only shows on screen.

- [x] The game starts and shows an `@`. No blinking cursor is visible.
- [x] The arrow keys move the `@` one cell up, down, left and right.
- [x] `w` moves up, `a` left, `s` down and `d` right.
- [x] Any other key leaves the `@` where it is.
- [x] Holding a key at each of the four edges stops the `@` at the edge, with no crash.
- [x] The `@` can be walked into all four corners, including the bottom-right, with no crash.
- [x] `q` quits. Afterwards the shell prompt is back, typed characters are echoed and Enter works.
- [x] Ctrl-C while the game is running shows a readable traceback, and the terminal is intact as above.

## Step 2: The map as data

Covered by tests: walls block the player, floor lets them move, and the box room has walls on its
edge and floor inside (`tests/test_game.py`). Everything below only shows on screen.

- [ ] The game starts with a box room drawn in `#` and `.`, and the `@` inside it.
- [ ] The `@` can walk to every floor tile, including those next to each corner.
- [ ] Walking into each of the four walls leaves the `@` where it was, with no crash.
- [ ] No old `@` is left behind as you walk.
- [ ] `q` still quits and leaves the terminal intact.
