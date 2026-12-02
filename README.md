# Roguelike

A small dungeon crawler for the terminal. You wake up in a dungeon of rooms and corridors, the dream
creatures come for you as soon as they see you, and somewhere on the floor there are stairs out.
Reach them and you win. Run out of HP first and you don't.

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


HP: 5 | Inventory: empty
You hit the dream creature for 1 HP.
The dream creature died!
The dream creature hit you for 1 HP.
```

That is `--seed 7`, twenty-three turns in: a healing potion two steps away, and a creature on each
side of you.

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

## What you are looking at

| Glyph | Meaning                               |
| ----- | ------------------------------------- |
| `@`   | You. 10 HP, and you hit for 1         |
| `Q`   | A dream creature. 3 HP, hits for 1    |
| `#`   | Wall                                  |
| `.`   | Floor                                 |
| `>`   | The stairs. Step on them to win       |
| `!`   | A healing potion. Gives back 5 HP     |

You only see what is in your line of sight, up to 8 tiles away. Places you have been stay on the
map, drawn dimmer, and so do potions you have seen, but a creature shows only while you can see it.
A creature that has lost sight of you stops, so a corner and a head start can save you.

On a terminal with colour, each glyph has its own: yellow walls, cyan floor, magenta stairs, a
green `@`, red creatures and white potions. Without colour the game plays the same in plain text.

The line under the map is your HP and what you carry, and the three lines below it are the latest
events.

## Tests

```sh
.venv/bin/python -m pytest
.venv/bin/python -m ruff check .
.venv/bin/python -m ruff format --check .
```

The rules of the game are tested without `curses`. What only shows on screen is in the manual
checklists in `tests/CHECKLIST.md`.
