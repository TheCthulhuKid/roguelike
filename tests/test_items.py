from roguelike.entities import (
    PLAYER_HP,
    PLAYER_POWER,
    POTION_GLYPH,
    POTION_NAME,
    POWERUP_GLYPH,
    POWERUP_NAME,
    POWERUP_POWER,
    Entity,
    Item,
    make_player,
)
from roguelike.game import FLOOR, RIGHT, GameState, Pos, drink, drink_turn, move_player


def potion(pos: Pos) -> Item:
    return Item(pos=pos, glyph=POTION_GLYPH, name=POTION_NAME)


def shard(pos: Pos) -> Item:
    return Item(pos=pos, glyph=POWERUP_GLYPH, name=POWERUP_NAME)


def make_state(items: list[Item], inventory: Item | None = None) -> GameState:
    """The player at (1, 1) in a corridor of floor, seeing all of it."""
    grid = {(1, x): FLOOR for x in range(6)}
    return GameState(
        grid=grid, player=make_player((1, 1)), items=items, inventory=inventory, visible=set(grid)
    )


def test_walking_onto_a_potion_picks_it_up() -> None:
    flask = potion((1, 2))
    state = make_state([flask])
    move_player(state, *RIGHT)
    assert state.inventory is flask
    assert state.items == []


def test_full_slot_leaves_a_second_potion_on_the_floor() -> None:
    held, second = potion((1, 1)), potion((1, 2))
    state = make_state([second], inventory=held)
    move_player(state, *RIGHT)
    assert state.inventory is held
    assert state.items == [second]


def test_healing_stops_at_the_maximum_hp() -> None:
    state = make_state([], inventory=potion((1, 1)))
    state.player.hp = PLAYER_HP - 1
    drink(state)
    assert state.player.hp == PLAYER_HP


def test_drinking_empties_the_slot() -> None:
    state = make_state([], inventory=potion((1, 1)))
    state.player.hp = 1
    drink(state)
    assert state.inventory is None


def test_drinking_at_full_health_keeps_the_potion() -> None:
    held = potion((1, 1))
    state = make_state([], inventory=held)
    drink(state)
    assert state.inventory is held


def test_drinking_lets_the_enemies_act() -> None:
    state = make_state([], inventory=potion((1, 1)))
    state.player.hp = 1
    enemy = Entity(pos=(1, 4), glyph="Q", name="the dream creature", hp=3, power=1)
    state.enemies.append(enemy)
    drink_turn(state)
    assert enemy.pos == (1, 3)


def test_drinking_logs_the_hp_gained() -> None:
    state = make_state([], inventory=potion((1, 1)))
    state.player.hp = PLAYER_HP - 2
    drink(state)
    assert "2 HP" in state.messages[-1]


def test_walking_onto_the_powerup_raises_power_and_removes_it() -> None:
    state = make_state([shard((1, 2))])
    move_player(state, *RIGHT)
    assert state.player.power == PLAYER_POWER + POWERUP_POWER
    assert state.items == []


def test_powerup_leaves_the_carried_potion_in_the_slot() -> None:
    held = potion((1, 1))
    state = make_state([shard((1, 2))], inventory=held)
    move_player(state, *RIGHT)
    assert state.inventory is held
    assert state.items == []
