import curses

from roguelike.game import DOWN, LEFT, RIGHT, UP, GameState, move_player
from roguelike.mapgen import make_box_room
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


def run(stdscr: curses.window) -> None:
    """The game loop. Capture the key and move the character. Calls `render` to display the game."""
    y, x = stdscr.getmaxyx()
    state = GameState(grid=make_box_room(y - 1, x - 1), player=(1, 1))
    curses.curs_set(0)
    while True:
        render(stdscr, state)
        key = stdscr.getch()
        if key == ord("q"):
            break
        move_player(state, *MOVES.get(key, (0, 0)))


def main() -> None:
    curses.wrapper(run)


if __name__ == "__main__":
    main()
