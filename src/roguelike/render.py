import curses

from roguelike.game import GameState


def render(stdscr: curses.window, state: GameState) -> None:
    """Draw the seen parts of the map, dimming those out of view, and the player."""
    stdscr.erase()
    for pos, tile in state.grid.items():
        if pos in state.visible:
            stdscr.addch(*pos, tile)
        elif pos in state.explored:
            stdscr.addch(*pos, tile, curses.A_DIM)
    stdscr.addch(*state.player, "@")
    stdscr.refresh()
