from dataclasses import dataclass

type Pos = tuple[int, int]
type Grid = dict[Pos, str]

WALL = "#"
FLOOR = "."


@dataclass
class GameState:
    grid: Grid
    player: Pos


def is_walkable(grid: Grid, pos: Pos) -> bool: ...


def move_player(state: GameState, dy: int, dx: int) -> None: ...
