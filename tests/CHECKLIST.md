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

Covered by tests: walls block the player and floor lets them move (`tests/test_game.py`). The box
room test went with `make_box_room` when the generated dungeon replaced it in step 3. Everything
below only shows on screen.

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

- [x] `--seed 42` draws the whole map with no crash, and the `@` starts inside a room.
- [x] Quitting and running `--seed 42` again shows the same map.
- [x] Running without `--seed` twice shows two different maps.
- [x] There are several rooms, and none of them overlap.
- [x] Every room has a corridor into it, and the `@` can walk along the corridors.
- [x] One `>` is on the map, and the `@` can walk onto it.
- [x] `q` still quits and leaves the terminal intact.

## Step 4: Field of view

Covered by tests: a line runs from its start to its end one cell at a time, a wall blocks sight
but is itself visible, the view is a circle of radius 8, and explored tiles stay explored once out
of sight (`tests/test_fov.py`). Everything below only shows on screen. Use `--seed 42`.

- [x] At the start only the cells around the `@` are drawn, including the walls of the first room.
- [x] Cells the `@` has never seen are blank.
- [x] Walking into a corridor and round its corner reveals the corridor ahead.
- [x] A room the `@` has left stays on screen, drawn dimmer than the cells in view.
- [x] Walking back into a dim room draws it at full brightness again.
- [x] The `>` stays hidden until it comes into view.
- [x] `q` still quits and leaves the terminal intact.

## Step 5: Enemies and turns

Covered by tests: a seen enemy steps towards the player, an unseen one waits, a wall in the way
makes it step on the other axis, it never steps onto another enemy or the player, and enemies
spawn on floor inside rooms other than the first (`tests/test_enemies.py`). Everything below only
shows on screen. Use `--seed 42`.

- [x] No enemy starts in the first room.
- [x] An enemy `o` appears only once it is in view, and disappears again when it goes out of view.
- [x] Once seen, an enemy steps one cell closer each time the `@` moves.
- [x] Walking into an enemy leaves the `@` where it was, with no crash.
- [x] A key that is not a move (for example `x`) does nothing, and the enemies do not move.
- [x] With a lead of three or more cells, rounding a corner makes a chasing enemy stop.
- [x] `q` still quits and leaves the terminal intact.

## Step 6: Combat, winning and losing

Covered by tests: an attack takes power off HP, bumping an enemy attacks it instead of moving, an
enemy next to the player attacks, a dead enemy is removed, an attack is logged, reaching the
stairs wins, 0 HP is dead, and enemies do not act once the game is won (`tests/test_combat.py`). Everything below only shows on screen. Use an 80 × 24
terminal.

- [x] A status line under the map shows the player's HP, and it goes down when a dream creature hits.
- [x] The last three messages show under the status line, newest last, and older ones scroll off.
- [x] Killing a dream creature removes it from the map and logs its death.
- [x] Stepping onto `>` shows a win screen that says how to restart (`r`) and quit (`q`).
- [x] Being killed shows a death screen with the same two keys.
- [x] On either screen, movement keys do nothing.
- [x] `r` starts a new game on a different map, with full HP and an empty message log.
- [x] `q` on either screen quits and leaves the terminal intact.
- [x] Done when: I have won once and died once.

## Step 8: Colour

Covered by tests: none. Colour only shows on screen, so everything below is checked by hand. Use
an 80 × 24 terminal.

- [x] Walls are yellow, floor is cyan, the `@` is green and a dream creature `Q` is red.
- [x] The `>` is magenta once it comes into view.
- [x] A room the `@` has left keeps its colours, drawn dimmer than the cells in view.
- [x] The terminal's own background shows behind the map; no black boxes on a light terminal.
- [x] The status line, the messages and the win and death screens are still plain text.
- [x] `r` after winning or dying starts a new game that is still in colour.
- [x] `TERM=vt100 .venv/bin/python -m roguelike` starts with no crash and plays in plain text.
- [x] `q` still quits and leaves the terminal intact, with and without `TERM=vt100`.

## Step 9: Recursive shadowcasting

Covered by tests: a wall blocks sight but is itself visible, the view is a circle of radius 8,
explored tiles stay explored, and floor behind a gap in a far wall is seen (`tests/test_fov.py`).
Everything below only shows on screen. Use `--seed 7`.

- [x] Standing in a room, all four of its walls are drawn with no missing cells, corners included.
- [x] Looking along a corridor, both of its walls are drawn unbroken as far as the view reaches.
- [x] Standing in a doorway, the room beyond opens up as a wedge that widens with distance.
- [x] Nothing behind a wall is drawn until the `@` has a clear line to it.
- [x] Stepping left and right past a doorway moves the lit wedge in the room beyond the other way.
- [x] Dream creatures still appear only in view, and still chase once seen.

## Step 10: A* pathfinding

Covered by tests: a seen enemy steps towards the player, steps round a wall and round another
enemy, walks round a U-shaped wall, waits when there is no way through, and still attacks when
next to the player (`tests/test_enemies.py`, `tests/test_combat.py`). Everything below only shows
on screen. Use `--seed 7`.

- [x] A dream creature that has seen the `@` comes round a wall or a room corner to reach it.
- [x] Two creatures in a corridor do not stack; the one behind queues or takes another way.
- [x] A creature next to the `@` attacks and does not move.
- [x] A creature that loses sight of the `@` still stops, as before.
- [x] Moving stays instant with all five creatures in view.

## Step 11: A healing potion and a one-slot inventory

Covered by tests: walking onto a potion picks it up, a full slot leaves a second potion on the
floor, healing stops at the maximum HP, drinking empties the slot, drinking at full health keeps
the potion, and drinking lets the enemies act (`tests/test_items.py`). Everything below only
shows on screen. Use `--seed 7`.

- [x] Potions show as `!` in their own colour, and two are on the map.
- [x] A potion seen earlier stays drawn dim once it is out of view.
- [x] A creature standing on a potion hides it.
- [x] Walking onto a potion removes the `!` and logs the pick-up.
- [x] The status line shows the potion in the slot, and an empty slot when there is none.
- [x] Walking onto a second potion with a full slot leaves the `!` there and logs why.
- [x] `e` drinks: the HP goes up, the slot empties and the log says so.
- [x] `e` with an empty slot logs that there is nothing to drink, and no creature moves.
- [x] `e` at full HP logs that there is no need to drink, and no creature moves.
- [x] After a restart with `r` the slot is empty.
- [x] The README lists the `e` key.

## Step 12: A second, harder floor

Covered by tests: going down keeps the HP and the carried potion, going down increases the depth,
floor 2 has more enemies than floor 1, stairs above the last floor do not win, and the last
floor's stairs win (`tests/test_floors.py`, `tests/test_combat.py`). Everything below only shows
on screen. Use `--seed 7`.

- [x] The status line shows the depth, and it reads 1 at the start.
- [x] Stepping onto `>` on floor 1 shows a new map with the `@` in a room, and the depth reads 2.
- [x] The messages from floor 1 are still in the log straight after going down.
- [x] No creature hits the `@` in the turn it steps onto the stairs.
- [x] Floor 2 has eight creatures and three potions.
- [x] Stepping onto `>` on floor 2 shows the win screen.
- [x] Dying on floor 2 shows the death screen, and `r` starts again on floor 1 with 10 HP and an
      empty slot.
- [x] `--seed 7` gives the same floor 1 as before this step, and the same floor 2 on every run.
- [x] The README and the project overview in `AGENTS.md` no longer say "one floor".

## Step 13: Different enemies

Covered by tests: each type spawns with its own HP and power, floor 1 holds only dream creatures,
and floor 2 holds at least one dream lord (`tests/test_enemies.py`). Everything below only shows
on screen. Use `--seed 7`.

- [x] Floor 1 shows only `Q`, and `--seed 7` gives the same floor 1 as before this step.
- [x] Floor 2 shows at least one `S`, in a colour of its own.
- [x] A dream lord takes more hits to kill than a dream creature, and its hits take more HP.
- [x] The log names the right kind of enemy for each hit and each death, and the sentences read well.
- [x] The death screen text fits whichever kind of enemy made the kill.
- [x] The README mentions both kinds of enemy.
- [x] Done when: I have met both types in one run.

## Step 14: A powerup on floor 2

Covered by tests: floor 1 has no powerup, floor 2 has exactly one, walking onto it raises the
power and removes it from the floor, and a carried potion stays in the slot
(`tests/test_floors.py`, `tests/test_items.py`). Everything below only shows on screen. Use
`--seed 7`.

- [x] The status line shows the power, and it reads 1 at the start.
- [x] Floor 1 has no `^`.
- [x] Floor 2 has one `^` in bold yellow, brighter than the walls, and it is still easy to tell
      from them once it is out of view and drawn dim.
- [x] Walking onto the `^` removes it, logs the pick-up, and the power reads 2.
- [x] With a potion in the slot, the potion is still there after picking up the `^`.
- [x] After the pick-up a dream creature dies in two hits and a dream lord in three.
- [x] `--seed 7` gives the same maps, creatures and potions on both floors as before this step.
- [x] After dying or winning, `r` starts again with power 1.
- [x] The README lists the `^` and the power on the status line.
- [x] Done when: I have picked it up and felt the difference.

## Step 15: A boss

Covered by tests: the last floor has exactly one boss, it spawns near the stairs, the stairs do
not win while it lives and do win once it is dead, enemies still act while you stand on the sealed
stairs, and stepping on them too early logs a message (`tests/test_floors.py`,
`tests/test_combat.py`). Everything below only shows on screen. Use `--seed 7`.

- [x] Floor 1 has no `$`. `--seed 7` gives the same floor 1 map, creatures and potions as before
      this step, plus one `^`.
- [x] Floor 2 has one `^` and one `$`. Its `--seed 7` map is new, because the shard on floor 1
      takes one more random draw, and it is the same on every run.
- [x] Picking up both shards shows power 3 on the status line.
- [x] The `$` first comes into view within a few steps of the `>`, in a colour of its own, and the
      game does not crash when it does.
- [x] Stepping onto `>` with the king alive shows the message in the log, not the win screen, and
      the king keeps coming and hitting.
- [x] The log names the dream king for each hit and for its death, and the sentences read well.
- [x] With the king dead, stepping onto `>` shows the win screen, and its text mentions the king.
- [x] Dying to the king shows the death screen, and `r` starts again on floor 1.
- [x] The README and the project overview in `AGENTS.md` mention the boss and the sealed stairs.
- [x] Done when: I have beaten the boss and won, and died to it.
