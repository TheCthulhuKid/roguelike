import curses

from roguelike.game import GameState


def render(stdscr: curses.window, state: GameState) -> None:
    """Draw the map and the player."""
    stdscr.erase()
    for pos, tile in state.grid.items():
        stdscr.addch(*pos, tile)
    stdscr.addch(*state.player, "@")
    stdscr.refresh()
