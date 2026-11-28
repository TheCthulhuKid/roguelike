from roguelike.entities import make_player
from roguelike.game import FLOOR, WALL, GameState, move_player


def make_state() -> GameState:
    """A player at (1, 1) with floor to the right and a wall above."""
    grid = {(0, 1): WALL, (1, 1): FLOOR, (1, 2): FLOOR}
    return GameState(grid=grid, player=make_player((1, 1)))


def test_moving_into_a_wall_leaves_the_player_in_place() -> None:
    state = make_state()
    move_player(state, -1, 0)
    assert state.player.pos == (1, 1)


def test_moving_onto_floor_moves_the_player() -> None:
    state = make_state()
    move_player(state, 0, 1)
    assert state.player.pos == (1, 2)
