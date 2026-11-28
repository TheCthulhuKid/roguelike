from dataclasses import dataclass

type Pos = tuple[int, int]
type Grid = dict[Pos, str]

WALL = "#"
FLOOR = "."
STAIRS = ">"
UP = (-1, 0)
DOWN = (1, 0)
LEFT = (0, -1)
RIGHT = (0, 1)
DIRECTIONS = (UP, DOWN, LEFT, RIGHT)


@dataclass
class GameState:
    grid: Grid
    player: Pos


def is_walkable(grid: Grid, pos: Pos) -> bool:
    return grid.get(pos, WALL) != WALL


def move_player(state: GameState, dy: int, dx: int) -> None:
    y, x = state.player
    new_pos = (y + dy, x + dx)
    if is_walkable(state.grid, new_pos):
        state.player = new_pos
