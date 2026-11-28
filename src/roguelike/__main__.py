import argparse
import curses
import random

from roguelike.fov import FOV_RADIUS, update_fov
from roguelike.game import DOWN, LEFT, RIGHT, UP, GameState, move_player
from roguelike.mapgen import generate_dungeon
from roguelike.render import render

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


def run(stdscr: curses.window, rng: random.Random) -> None:
    """The game loop. Capture the key and move the character. Calls `render` to display the game."""
    grid, start = generate_dungeon(rng, MAP_HEIGHT, MAP_WIDTH)
    state = GameState(grid=grid, player=start)
    curses.curs_set(0)
    update_fov(state, FOV_RADIUS)
    while True:
        render(stdscr, state)
        key = stdscr.getch()
        if key == ord("q"):
            break
        move_player(state, *MOVES.get(key, (0, 0)))
        update_fov(state, FOV_RADIUS)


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
