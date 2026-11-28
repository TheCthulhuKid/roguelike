import curses

from roguelike.game import GameState, is_dead, is_won

WIN_TEXT = "You found the stairs and escaped!"
DEATH_TEXT = "The dream creatures got you."
END_HINT = "Press r to play again or q to quit."


def render(stdscr: curses.window, state: GameState) -> None:
    """Draw the game, or the end screen once the player has won or died."""
    stdscr.erase()
    if is_won(state):
        draw_end_screen(stdscr, WIN_TEXT)
    elif is_dead(state):
        draw_end_screen(stdscr, DEATH_TEXT)
    else:
        draw_map(stdscr, state)
        draw_status(stdscr, state)
    stdscr.refresh()


def draw_map(stdscr: curses.window, state: GameState) -> None:
    """Draw the seen parts of the map (dimming those out of view), the enemies in view, and the
    player."""
    for pos, tile in state.grid.items():
        if pos in state.visible:
            stdscr.addch(*pos, tile)
        elif pos in state.explored:
            stdscr.addch(*pos, tile, curses.A_DIM)
    for enemy in state.enemies:
        if enemy.pos in state.visible:
            stdscr.addch(*enemy.pos, enemy.glyph)
    stdscr.addch(*state.player.pos, state.player.glyph)


def draw_status(stdscr: curses.window, state: GameState) -> None:
    """The HP line on the row under the map, then the message log, newest last."""
    status_row = max(y for y, _ in state.grid) + 1
    stdscr.addstr(status_row, 0, f"HP: {state.player.hp}")
    for offset, message in enumerate(state.messages, start=1):
        stdscr.addstr(status_row + offset, 0, message)


def draw_end_screen(stdscr: curses.window, title: str) -> None:
    """The title and the restart hint, near the middle of the screen."""
    stdscr.addstr(10, 2, title)
    stdscr.addstr(12, 2, END_HINT)
