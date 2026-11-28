# Manual checklists

Tick these off by playing. Run the game with `.venv/bin/python -m roguelike`.

## Step 1: A moving @

Covered by tests: `clamp` keeps a value inside its range (`tests/test_main.py`).
Everything below only shows on screen.

- [x] The game starts and shows an `@`. No blinking cursor is visible.
- [x] The arrow keys move the `@` one cell up, down, left and right.
- [x] `w` moves up, `a` left, `s` down and `d` right.
- [x] Any other key leaves the `@` where it is.
- [ ] Holding a key at each of the four edges stops the `@` at the edge, with no crash.
- [ ] The `@` can be walked into all four corners, including the bottom-right, with no crash.
- [ ] `q` quits. Afterwards the shell prompt is back, typed characters are echoed and Enter works.
- [ ] Ctrl-C while the game is running shows a readable traceback, and the terminal is intact as above.
