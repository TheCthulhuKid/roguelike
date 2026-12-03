# Roguelike

A small dungeon crawler for the terminal. You wake up in a dungeon of rooms and corridors, and the
dream creatures come for you as soon as they see you. The dungeon has two floors. The stairs on the
first lead down to the second, and the stairs on the second lead out, but the dream king guards
them. Defeat him and reach those stairs and you win. Run out of HP first and you don't.

I wrote it to learn how a roguelike fits together: map generation, field of view, turns and combat.
It is plain Python and `curses`, with no other dependencies.

```text
                                                      ...#######
                                                     ^...S...@.#######
                                                      ........S.......#
                                                      ................#
                                                      ...####..#######
                                                       .    ##.######
                                                #########    #......#
                                                ........######....!.#
                                               ...................###
                                                ....###.#########.#
                                                      #.#        .#
                                                      #.#         #
                                                      #.#     #
                                                #.#####.####..#
                                                #...............
                                                ###........####
                                                  ##########
Floor: 2 | HP: 10 | Power: 1 | Inventory: a healing potion
A dream creature died!
You drank the healing potion and gained 5 HP.
You picked up a healing potion!
```

That is 26 turns into the second floor of one run: the dream shard `^` at the far end of the room,
two dream lords between you and it, a potion in your hands and another one seen in the room below.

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
| Move onto a shard    | Take its power, whatever you carry    |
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
lords live there, and so does the dream king:

| Floor | Dream creatures | Dream lords | Dream king | Healing potions | Dream shards |
| ----- | --------------- | ----------- | ---------- | --------------- | ------------ |
| 1     | 5               | 0           | 0          | 2               | 1            |
| 2     | 5               | 3           | 1          | 3               | 1            |

Each floor has one dream shard, and both are worth finding. Walking onto one adds 1 to your power
for the rest of the run, so with both you hit for 3 where you started at 1. Without at least one,
the dream king is too much for you. A shard does not use your hands, so a potion you carry stays
where it is.

The dream king waits within a few steps of the stairs of the second floor. He is the strongest
thing in the dungeon, and like the others he comes for you once he sees you. While he lives the
stairs are sealed: stepping onto them only tells you so, and it is no shelter, because he and
the others keep attacking.

There is no way back up. The stairs of the second floor are the way out, and stepping onto them
once the dream king is dead wins the game. Playing again with `r` always starts on the first
floor, with full HP, power 1 and empty hands.

## What you are looking at

| Glyph | Meaning                               |
| ----- | ------------------------------------- |
| `@`   | You. 10 HP, and you hit for 1 to 3    |
| `Q`   | A dream creature. 3 HP, hits for 1    |
| `S`   | A dream lord. 5 HP, hits for 2        |
| `$`   | The dream king. 10 HP, hits for 2     |
| `#`   | Wall                                  |
| `.`   | Floor                                 |
| `>`   | The stairs: down on floor 1, out on 2 |
| `!`   | A healing potion. Gives back 5 HP     |
| `^`   | A dream shard. Adds 1 to your power   |

You only see what is in your line of sight, up to 8 tiles away. Places you have been stay on the
map, drawn dimmer, and so do potions and shards once seen, but a creature shows only while you
can see it. A creature that has lost sight of you stops, so a corner and a head start can save you.

On a terminal with colour, each glyph has its own: yellow walls, cyan floor, magenta stairs, a
green `@`, red dream creatures, blue dream lords, a bright magenta dream king, white potions and a
bright yellow shards. Without colour the game plays the same in plain text.

The line under the map is the floor you are on, your HP, your power and what you carry, and the
three lines below it are the latest events.

## Tests

```sh
.venv/bin/python -m pytest
.venv/bin/python -m ruff check .
.venv/bin/python -m ruff format --check .
```

The rules of the game are tested without `curses`. What only shows on screen is in the manual
checklists in `tests/CHECKLIST.md`.
