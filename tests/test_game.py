from roguelike.game import FLOOR, WALL, GameState, move_player
from roguelike.mapgen import make_box_room


def make_state() -> GameState:
    """A player at (1, 1) with floor to the right and a wall above."""
    grid = {(0, 1): WALL, (1, 1): FLOOR, (1, 2): FLOOR}
    return GameState(grid=grid, player=(1, 1))


def test_moving_into_a_wall_leaves_the_player_in_place() -> None:
    state = make_state()
    move_player(state, -1, 0)
    assert state.player == (1, 1)


def test_moving_onto_floor_moves_the_player() -> None:
    state = make_state()
    move_player(state, 0, 1)
    assert state.player == (1, 2)


def test_box_room_has_walls_on_the_edge_and_floor_inside() -> None:
    grid = make_box_room(4, 5)
    assert grid[(0, 0)] == WALL
    assert grid[(0, 2)] == WALL
    assert grid[(3, 4)] == WALL
    assert grid[(1, 1)] == FLOOR
    assert grid[(2, 3)] == FLOOR
