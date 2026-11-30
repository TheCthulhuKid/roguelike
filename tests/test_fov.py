from roguelike.entities import make_player
from roguelike.fov import compute_fov, update_fov
from roguelike.game import FLOOR, WALL, GameState

RADIUS = 8


def wall_in_corridor() -> dict[tuple[int, int], str]:
    """A one-cell-high corridor: floor, floor, wall, floor. Everything else is wall."""
    return {(5, 5): FLOOR, (5, 6): FLOOR, (5, 7): WALL, (5, 8): FLOOR}


def test_wall_blocks_sight_beyond_it() -> None:
    visible = compute_fov(wall_in_corridor(), (5, 5), RADIUS)
    assert (5, 8) not in visible


def test_the_blocking_wall_is_visible() -> None:
    visible = compute_fov(wall_in_corridor(), (5, 5), RADIUS)
    assert (5, 7) in visible


def test_view_is_a_circle() -> None:
    grid = {(y, x): FLOOR for y in range(21) for x in range(21)}
    visible = compute_fov(grid, (10, 10), RADIUS)
    assert (10, 18) in visible
    # Six down and six across is inside the square but 8.5 away, outside the circle.
    assert (16, 16) not in visible


def test_gap_in_a_far_wall_shows_the_floor_behind_it() -> None:
    # An open room with a wall six rows above the player and a gap in it two columns to the right.
    # The straight line to the floor behind the gap passes through the gap alone.
    grid = {(y, x): FLOOR for y in range(1, 9) for x in range(7)}
    grid.update({(2, x): WALL for x in range(7) if x != 5})
    visible = compute_fov(grid, (8, 3), RADIUS)
    assert (1, 5) in visible


def test_explored_keeps_tiles_seen_earlier() -> None:
    grid = {(1, x): FLOOR for x in range(1, 21)}
    state = GameState(grid=grid, player=make_player((1, 1)))
    update_fov(state, RADIUS)
    state.player.pos = (1, 20)
    update_fov(state, RADIUS)
    assert (1, 1) not in state.visible
    assert (1, 1) in state.explored
