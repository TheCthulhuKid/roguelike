import curses

MOVES: dict[int, tuple[int, int]] = {
    curses.KEY_UP: (-1, 0),
    ord("w"): (-1, 0),
    curses.KEY_DOWN: (1, 0),
    ord("s"): (1, 0),
    curses.KEY_LEFT: (0, -1),
    ord("a"): (0, -1),
    curses.KEY_RIGHT: (0, 1),
    ord("d"): (0, 1),
}


def clamp(value: int, low: int, high: int) -> int:
    """Make sure the value is within the limits."""
    return max(min(high, value), low)


def run(stdscr: curses.window) -> None:
    """The game loop. Capture the key and move the character."""
    row, col = 5, 10
    curses.curs_set(0)
    while True:
        stdscr.erase()
        stdscr.insch(row, col, "@")
        stdscr.refresh()
        key = stdscr.getch()
        if key == ord("q"):
            break
        height, width = stdscr.getmaxyx()
        dy, dx = MOVES.get(key, (0, 0))
        row = clamp(row + dy, 0, height - 1)
        col = clamp(col + dx, 0, width - 1)


def main() -> None:
    curses.wrapper(run)


if __name__ == "__main__":
    main()
