from roguelike.entities import DREAM_KING, FLOORS, Entity, make_enemy, make_player
from roguelike.game import (
    FLOOR,
    STAIR_SEALED_TEXT,
    STAIRS,
    UP,
    GameState,
    Pos,
    attack,
    enemies_act,
    is_dead,
    is_won,
    move_player,
    take_turn,
)


def creature(pos: Pos, hp: int = 3, power: int = 1) -> Entity:
    return Entity(pos=pos, glyph="o", name="the dream creature", hp=hp, power=power)


def make_state(enemies: list[Entity]) -> GameState:
    """The player at (1, 1) in a corridor of floor, seeing all of it."""
    grid = {(1, x): FLOOR for x in range(6)}
    return GameState(grid=grid, player=make_player((1, 1)), enemies=enemies, visible=set(grid))


def test_attack_takes_power_off_hp() -> None:
    attacker, defender = creature((1, 2), power=2), creature((1, 3), hp=3)
    attack(make_state([attacker, defender]), attacker, defender)
    assert defender.hp == 1


def test_bumping_an_enemy_attacks_instead_of_moving() -> None:
    enemy = creature((1, 2))
    state = make_state([enemy])
    move_player(state, 0, 1)
    assert state.player.pos == (1, 1)
    assert enemy.hp == 3 - state.player.power


def test_enemy_next_to_the_player_attacks() -> None:
    enemy = creature((1, 2))
    state = make_state([enemy])
    hp_before = state.player.hp
    enemies_act(state)
    assert state.player.hp == hp_before - enemy.power


def test_walking_into_a_wall_takes_the_turn() -> None:
    enemy = creature((1, 2))
    state = make_state([enemy])
    hp_before = state.player.hp
    # Everything off the corridor is wall, so up from (1, 1) is blocked.
    take_turn(state, *UP)
    assert state.player.hp == hp_before - enemy.power


def test_dead_enemy_is_removed() -> None:
    enemy = creature((1, 2), hp=1)
    state = make_state([enemy])
    attack(state, state.player, enemy)
    assert enemy not in state.enemies


def test_attack_is_logged() -> None:
    enemy = creature((1, 2))
    state = make_state([enemy])
    attack(state, state.player, enemy)
    message = state.messages[-1]
    assert message.lower().startswith("you")
    assert "the dream creature" in message


def test_reaching_the_stairs_wins() -> None:
    state = make_state([])
    state.depth = len(FLOORS)
    state.grid[(1, 2)] = STAIRS
    assert not is_won(state)
    move_player(state, 0, 1)
    assert is_won(state)


def test_zero_hp_is_dead() -> None:
    state = make_state([])
    assert not is_dead(state)
    state.player.hp = 0
    assert is_dead(state)


def test_enemies_do_not_act_once_won() -> None:
    enemy = creature((1, 4))
    state = make_state([enemy])
    state.grid[(1, 2)] = STAIRS
    take_turn(state, 0, 1)
    assert enemy.pos == (1, 4)


def make_boss_state() -> GameState:
    """The last floor: the stairs right of the player and the dream king at the far end."""
    state = make_state([make_enemy(DREAM_KING, (1, 5))])
    state.depth = len(FLOORS)
    state.grid[(1, 2)] = STAIRS
    return state


def test_stairs_do_not_win_while_the_boss_lives() -> None:
    state = make_boss_state()
    move_player(state, 0, 1)
    assert not is_won(state)


def test_stairs_win_once_the_boss_is_dead() -> None:
    state = make_boss_state()
    king = state.enemies[0]
    king.hp = 1
    attack(state, state.player, king)
    move_player(state, 0, 1)
    assert is_won(state)


def test_enemies_act_while_the_boss_guards_the_stairs() -> None:
    state = make_boss_state()
    king = state.enemies[0]
    take_turn(state, 0, 1)
    assert king.pos == (1, 4)


def test_stepping_on_sealed_stairs_logs_a_message() -> None:
    state = make_boss_state()
    take_turn(state, 0, 1)
    assert STAIR_SEALED_TEXT in state.messages
