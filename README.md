# Roguelike

A small dungeon crawler for the terminal. You wake up in a dungeon of rooms and corridors, and the
dream creatures come for you as soon as they see you. The dungeon has two floors. The stairs on the
first lead down to the second, and the stairs on the second lead out. Reach those and you win. Run
out of HP first and you don't.

I wrote it to learn how a roguelike fits together: map generation, field of view, turns and combat.
It is plain Python and `curses`, with no other dependencies.

```text
                      #####
                      #...#
                      #...###
                      #..!..
                      #.Q.#
      #####            #@#
      #...#         ####Q#.#####
      #...#         #............
      #...###########.##.#.#####
      #.......................
      #...###########.##.#.###
      #...#         #........
      #####         #.########
                    ...
                    ...
                    ...
                    ###


Floor: 1 | HP: 5 | Inventory: empty
You hit a dream creature for 1 HP.
A dream creature died!
A dream creature hit you for 1 HP.
```

That is `--seed 7`, twenty-three turns in on the first floor: a healing potion two steps away, and
a creature on each side of you.

## Running it

You need Python 3.15, [uv](https://docs.astral.sh/uv/) and a terminal of at least 78 × 24. It runs on
Linux, macOS and WSL.

```sh
uv sync --locked --group dev
uv run roguelike
```

Every run gives a new dungeon. To get the same one again, pass a seed:

```sh
uv run roguelike --seed 7
```

## Controls

| Key                  | What it does                          |
| -------------------- | ------------------------------------- |
| Arrow keys or `wasd` | Move one tile                         |
| Move into a creature | Attack it                             |
| Move onto a potion   | Pick it up, if your hands are empty   |
| `e`                  | Drink the potion you carry            |
| `r`                  | Play again, once you have won or died |
| `q`                  | Quit                                  |

Only a move or a drink takes a turn. Walking into a wall counts as a move, so it uses the turn too.
The creatures stand still while you think.

You can carry one potion at a time. Drinking it gives back 5 HP, up to your full 10. At full HP you
keep the potion and no turn passes.

## The two floors

Stepping onto the stairs of the first floor takes you down to a new map. Your HP and the potion you
carry come with you; nothing is healed on the way. The second floor is harder, because the dream
lords live there:

| Floor | Dream creatures | Dream lords | Healing potions |
| ----- | --------------- | ----------- | --------------- |
| 1     | 5               | 0           | 2               |
| 2     | 5               | 3           | 3               |

There is no way back up. The stairs of the second floor are the way out, and stepping onto them
wins the game. Playing again with `r` always starts on the first floor, with full HP and empty
hands.

## What you are looking at

| Glyph | Meaning                               |
| ----- | ------------------------------------- |
| `@`   | You. 10 HP, and you hit for 1         |
| `Q`   | A dream creature. 3 HP, hits for 1    |
| `S`   | A dream lord. 5 HP, hits for 2        |
| `#`   | Wall                                  |
| `.`   | Floor                                 |
| `>`   | The stairs: down on floor 1, out on 2 |
| `!`   | A healing potion. Gives back 5 HP     |

You only see what is in your line of sight, up to 8 tiles away. Places you have been stay on the
map, drawn dimmer, and so do potions you have seen, but a creature shows only while you can see it.
A creature that has lost sight of you stops, so a corner and a head start can save you.

On a terminal with colour, each glyph has its own: yellow walls, cyan floor, magenta stairs, a
green `@`, red dream creatures, blue dream lords and white potions. Without colour the game plays
the same in plain text.

The line under the map is the floor you are on, your HP and what you carry, and the three lines
below it are the latest events.

## Tests

```sh
.venv/bin/python -m pytest
.venv/bin/python -m ruff check .
.venv/bin/python -m ruff format --check .
```

The rules of the game are tested without `curses`. What only shows on screen is in the manual
checklists in `tests/CHECKLIST.md`.
