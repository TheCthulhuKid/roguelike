import random

from roguelike.game import FLOOR, STAIRS, WALL
from roguelike.mapgen import Rect, flood_fill, generate_dungeon

HEIGHT, WIDTH = 20, 78


def test_rects_intersect_only_when_they_overlap() -> None:
    room = Rect(y=0, x=0, height=5, width=5)
    assert room.intersects(Rect(y=2, x=2, height=5, width=5))
    # A wide, short room: its right edge comes from its width, not its height.
    assert Rect(y=0, x=15, height=5, width=5).intersects(Rect(y=0, x=10, height=3, width=20))
    # Rooms that share a wall do not overlap.
    assert not room.intersects(Rect(y=0, x=4, height=5, width=5))


def test_flood_fill_stops_at_walls() -> None:
    grid = {(1, 1): FLOOR, (1, 2): FLOOR, (1, 3): WALL, (1, 4): FLOOR}
    assert flood_fill(grid, (1, 1)) == {(1, 1), (1, 2)}


def test_same_seed_gives_the_same_map() -> None:
    grid, rooms = generate_dungeon(random.Random(42), HEIGHT, WIDTH)
    again, again_rooms = generate_dungeon(random.Random(42), HEIGHT, WIDTH)
    assert grid == again
    assert rooms == again_rooms


def test_stairs_are_reachable_from_the_start() -> None:
    for seed in range(50):
        grid, rooms = generate_dungeon(random.Random(seed), HEIGHT, WIDTH)
        start = rooms[0].center()
        stairs = [pos for pos, tile in grid.items() if tile == STAIRS]
        assert stairs, f"seed {seed}: no stairs"
        assert stairs[0] in flood_fill(grid, start), f"seed {seed}: stairs unreachable"
