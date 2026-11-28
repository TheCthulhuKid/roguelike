# Manual checklists

Tick these off by playing. Run the game with `.venv/bin/python -m roguelike`.

## Step 1: A moving @

Covered by tests: none. Everything below was checked by hand. The `clamp` test that kept the `@`
on screen went when walls took over that job in step 2.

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

- [x] The game starts with a box room drawn in `#` and `.`, and the `@` inside it.
- [x] The `@` can walk to every floor tile, including those next to each corner.
- [x] Walking into each of the four walls leaves the `@` where it was, with no crash.
- [x] No old `@` is left behind as you walk.
- [x] The walls stay straight on the `@`'s row as you walk.
- [x] `q` still quits and leaves the terminal intact.

## Step 3: Dungeon generation

Covered by tests: rooms overlap only when they share more than a wall, the flood fill stops at
walls, the same seed gives the same map, and the stairs are reachable for 50 seeds
(`tests/test_mapgen.py`). Everything below only shows on screen. Use an 80 × 24 terminal.

- [ ] `--seed 42` draws the whole map with no crash, and the `@` starts inside a room.
- [ ] Quitting and running `--seed 42` again shows the same map.
- [ ] Running without `--seed` twice shows two different maps.
- [ ] There are several rooms, and none of them overlap.
- [ ] Every room has a corridor into it, and the `@` can walk along the corridors.
- [ ] One `>` is on the map, and the `@` can walk onto it.
- [ ] `q` still quits and leaves the terminal intact.
