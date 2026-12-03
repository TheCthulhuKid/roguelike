import itertools
import random
from collections import deque
from dataclasses import dataclass

from roguelike.game import DIRECTIONS, FLOOR, STAIRS, WALL, Grid, Pos, is_walkable

ROOM_MIN = 3
ROOM_MAX = 10
MAX_ATTEMPTS = 30


@dataclass(frozen=True)
class Rect:
    """A room's outline, walls included: top-left corner and size."""

    y: int
    x: int
    height: int
    width: int

    @property
    def bottom(self) -> int:
        return self.y + self.height - 1

    @property
    def right(self) -> int:
        return self.x + self.width - 1

    def intersects(self, other: Rect) -> bool:
        return not (
            self.bottom <= other.y
            or self.y >= other.bottom
            or self.right <= other.x
            or self.x >= other.right
        )

    def center(self) -> Pos:
        y = self.y + self.height // 2
        x = self.x + self.width // 2
        return y, x

    def interior(self) -> list[Pos]:
        """The cells inside the walls, row by row."""
        return list(
            itertools.product(range(self.y + 1, self.bottom), range(self.x + 1, self.right))
        )


def carve_room(grid: Grid, room: Rect) -> None:
    for tile in room.interior():
        grid[tile] = FLOOR


def carve_corridor(grid: Grid, start: Pos, end: Pos, rng: random.Random) -> None:
    y1, x1 = start
    y2, x2 = end
    corner = rng.choice([(y1, x2), (y2, x1)])
    carve_line(grid, start, corner)
    carve_line(grid, corner, end)


def carve_line(grid: Grid, start: Pos, end: Pos) -> None:
    start_y, start_x = start
    end_y, end_x = end
    for row in range(min(start_y, end_y), max(start_y, end_y) + 1):
        for col in range(min(start_x, end_x), max(start_x, end_x) + 1):
            grid[(row, col)] = FLOOR


def generate_dungeon(rng: random.Random, height: int, width: int) -> tuple[Grid, list[Rect]]:
    grid = {(y, x): WALL for y in range(height) for x in range(width)}
    rooms = []

    for _ in range(MAX_ATTEMPTS):
        room_h = rng.randint(ROOM_MIN, ROOM_MAX)
        room_w = rng.randint(ROOM_MIN, ROOM_MAX)
        y = rng.randint(0, height - room_h)
        x = rng.randint(0, width - room_w)
        room = Rect(y=y, x=x, height=room_h, width=room_w)

        if any(room.intersects(other_room) for other_room in rooms):
            continue

        carve_room(grid, room)
        if rooms:
            carve_corridor(grid, rooms[-1].center(), room.center(), rng)
        rooms.append(room)

    grid[rooms[-1].center()] = STAIRS
    return grid, rooms


def flood_fill(grid: Grid, start: Pos) -> set[Pos]:
    """Return every position reachable from start by walking up, down, left and right."""
    visited = {start}
    to_visit = deque([start])

    while to_visit:
        y, x = to_visit.popleft()
        for dy, dx in DIRECTIONS:
            neighbour = (y + dy, x + dx)
            if neighbour not in visited and is_walkable(grid, neighbour):
                visited.add(neighbour)
                to_visit.append(neighbour)
    return visited


def cells_within(grid: Grid, start: Pos, steps: int) -> list[Pos]:
    """Return every position within `steps` steps' walk of start, start included, nearest first."""
    distance = {start: 0}
    to_visit = deque([start])

    while to_visit:
        y, x = to_visit.popleft()
        if distance[(y, x)] == steps:
            continue
        for dy, dx in DIRECTIONS:
            neighbour = (y + dy, x + dx)
            if neighbour not in distance and is_walkable(grid, neighbour):
                distance[neighbour] = distance[(y, x)] + 1
                to_visit.append(neighbour)
    return list(distance)
