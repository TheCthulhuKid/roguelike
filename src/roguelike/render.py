import curses

from roguelike.entities import (
    DREAM_CREATURE,
    DREAM_KING,
    DREAM_LORD,
    PLAYER_GLYPH,
    POTION_GLYPH,
    POWERUP_GLYPH,
)
from roguelike.game import FLOOR, STAIRS, WALL, GameState, is_dead, is_won

WIN_TEXT = f"You defeated {DREAM_KING.name}, found the stairs and escaped!"
DEATH_TEXT = "The dream creatures got you."
END_HINT = "Press r to play again or q to quit."
GLYPH_PAIRS: dict[str, int] = {
    WALL: 1,
    FLOOR: 2,
    STAIRS: 3,
    PLAYER_GLYPH: 4,
    DREAM_CREATURE.glyph: 5,
    POTION_GLYPH: 6,
    DREAM_LORD.glyph: 7,
    POWERUP_GLYPH: 1,
    DREAM_KING.glyph: 3,
}
PAIR_COLOURS: dict[int, int] = {
    1: curses.COLOR_YELLOW,
    2: curses.COLOR_CYAN,
    3: curses.COLOR_MAGENTA,
    4: curses.COLOR_GREEN,
    5: curses.COLOR_RED,
    6: curses.COLOR_WHITE,
    7: curses.COLOR_BLUE,
}
BOLD_GLYPHS = {POWERUP_GLYPH, DREAM_KING.glyph}


def init_colours() -> None:
    """Define the colour pairs once; does nothing on a terminal without colour."""
    if not curses.has_colors():
        return
    # -1 as the background keeps the terminal's own, so a light terminal is not painted black.
    curses.use_default_colors()
    for pair, colour in PAIR_COLOURS.items():
        curses.init_pair(pair, colour, -1)


def glyph_attr(glyph: str) -> int:
    """The attribute to draw glyph with: its colour pair, or plain without colour."""
    if not curses.has_colors():
        return curses.A_NORMAL
    attr = curses.color_pair(GLYPH_PAIRS[glyph])
    if glyph in BOLD_GLYPHS:
        attr |= curses.A_BOLD
    return attr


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
    """Draw the seen parts of the map (dimming those out of view), the enemies in view, any potions,
    and the player."""
    for pos, tile in state.grid.items():
        if pos in state.visible:
            stdscr.addch(*pos, tile, glyph_attr(tile))
        elif pos in state.explored:
            stdscr.addch(*pos, tile, glyph_attr(tile) | curses.A_DIM)
    for item in state.items:
        if item.pos in state.visible:
            stdscr.addch(*item.pos, item.glyph, glyph_attr(item.glyph))
        elif item.pos in state.explored:
            stdscr.addch(*item.pos, item.glyph, glyph_attr(item.glyph) | curses.A_DIM)
    for enemy in state.enemies:
        if enemy.pos in state.visible:
            stdscr.addch(*enemy.pos, enemy.glyph, glyph_attr(enemy.glyph))
    stdscr.addch(*state.player.pos, state.player.glyph, glyph_attr(state.player.glyph))


def draw_status(stdscr: curses.window, state: GameState) -> None:
    """The floor, HP, power and inventory on the row under the map, then the message log,
    newest last."""
    status_row = max(y for y, _ in state.grid) + 1
    floor = f"Floor: {state.depth}"
    player = f"HP: {state.player.hp} | Power: {state.player.power}"
    slot = state.inventory.name if state.inventory is not None else "empty"
    status = f"{floor} | {player} | Inventory: {slot}"
    stdscr.addstr(status_row, 0, status)
    for offset, message in enumerate(state.messages, start=1):
        stdscr.addstr(status_row + offset, 0, message)


def draw_end_screen(stdscr: curses.window, title: str) -> None:
    """The title and the restart hint, near the middle of the screen."""
    stdscr.addstr(10, 2, title)
    stdscr.addstr(12, 2, END_HINT)
