import random
from dataclasses import dataclass

from roguelike.game import FLOOR, STAIRS, WALL, Grid, Pos


@dataclass(frozen=True)
class Rect:
    """A room's outline, walls included: top-left corner and size."""

    y: int
    x: int
    height: int
    width: int

    def intersects(self, other: Rect) -> bool: ...

    def center(self) -> Pos: ...


def make_box_room(height: int, width: int) -> Grid:
    return {
        (y, x): WALL if y in (0, height - 1) or x in (0, width - 1) else FLOOR
        for y in range(height)
        for x in range(width)
    }


def carve_room(grid: Grid, room: Rect) -> None: ...


def carve_corridor(grid: Grid, start: Pos, end: Pos, rng: random.Random) -> None: ...


def generate_dungeon(rng: random.Random, height: int, width: int) -> tuple[Grid, Pos]: ...


def flood_fill(grid: Grid, start: Pos) -> set[Pos]: ...
