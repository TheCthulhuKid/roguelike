import argparse
import contextlib
import curses
import random

from roguelike.game import (
    DOWN,
    LEFT,
    MESSAGE_LINES,
    RIGHT,
    UP,
    descend,
    drink_turn,
    is_dead,
    is_won,
    new_game,
    on_stairs,
    stairs_open,
    take_turn,
)
from roguelike.render import init_colours, render

MOVES: dict[int, tuple[int, int]] = {
    curses.KEY_UP: UP,
    ord("w"): UP,
    curses.KEY_DOWN: DOWN,
    ord("s"): DOWN,
    curses.KEY_LEFT: LEFT,
    ord("a"): LEFT,
    curses.KEY_RIGHT: RIGHT,
    ord("d"): RIGHT,
}
MAP_HEIGHT = 20
MAP_WIDTH = 78
SCREEN_HEIGHT = MAP_HEIGHT + 1 + MESSAGE_LINES


def run(stdscr: curses.window, rng: random.Random) -> None:
    """The game loop. Read a key and play a turn. Calls `render` to display the game."""
    rows, cols = stdscr.getmaxyx()
    if rows < SCREEN_HEIGHT or cols < MAP_WIDTH:
        raise SystemExit(
            f"The terminal is {cols} × {rows}; the game needs {MAP_WIDTH} × {SCREEN_HEIGHT}."
        )
    state = new_game(rng, MAP_HEIGHT, MAP_WIDTH)
    # Some terminals, vt100 among them, cannot hide the cursor; the game plays fine with it shown.
    with contextlib.suppress(curses.error):
        curses.curs_set(0)
    init_colours()
    while True:
        render(stdscr, state)
        key = stdscr.getch()
        if key == ord("q"):
            break
        if is_won(state) or is_dead(state):
            # Reusing the same rng gives the next map, so a --seed run plays out the same way
            # every time.
            if key == ord("r"):
                state = new_game(rng, MAP_HEIGHT, MAP_WIDTH)
            continue
        if key == ord("e"):
            drink_turn(state)
        elif key in MOVES:
            take_turn(state, *MOVES[key])
            if on_stairs(state) and stairs_open(state) and not is_won(state):
                state = descend(state, rng, MAP_HEIGHT, MAP_WIDTH)


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="roguelike", description="A roguelike that runs in your terminal."
    )
    parser.add_argument(
        "--seed",
        type=int,
        help="Seed for the map.",
    )
    args = parser.parse_args()
    rng = random.Random(args.seed)

    curses.wrapper(run, rng)


if __name__ == "__main__":
    main()
