import random

from roguelike.entities import (
    BOSS_RADIUS,
    DREAM_KING,
    FLOORS,
    POTION_GLYPH,
    POTION_NAME,
    POWERUP_GLYPH,
    Item,
    make_player,
)
from roguelike.game import STAIRS, GameState, build_floor, descend, is_won, manhattan, new_game

HEIGHT = 20
WIDTH = 78


def test_going_down_keeps_hp_and_the_carried_potion() -> None:
    rng = random.Random(7)
    state = new_game(rng, HEIGHT, WIDTH)
    state.player.hp = 4
    flask = Item(pos=state.player.pos, glyph=POTION_GLYPH, name=POTION_NAME)
    state.inventory = flask
    below = descend(state, rng, HEIGHT, WIDTH)
    assert below.player.hp == 4
    assert below.inventory is flask


def test_going_down_increases_the_depth() -> None:
    rng = random.Random(7)
    below = descend(new_game(rng, HEIGHT, WIDTH), rng, HEIGHT, WIDTH)
    assert below.depth == 2


def test_floor_two_has_more_enemies_than_floor_one() -> None:
    first = build_floor(random.Random(7), HEIGHT, WIDTH, depth=1)
    second = build_floor(random.Random(7), HEIGHT, WIDTH, depth=2)
    assert len(second.enemies) > len(first.enemies)


def test_stairs_above_the_last_floor_do_not_win() -> None:
    state = GameState(grid={(1, 1): STAIRS}, player=make_player((1, 1)), depth=1)
    assert not is_won(state)


def test_going_down_starts_the_player_in_view_on_the_new_floor() -> None:
    rng = random.Random(7)
    state = new_game(rng, HEIGHT, WIDTH)
    state.player.pos = next(pos for pos, tile in state.grid.items() if tile == STAIRS)
    below = descend(state, rng, HEIGHT, WIDTH)
    assert below.player.pos in below.visible


def test_floor_1_has_no_powerup() -> None:
    state = build_floor(random.Random(7), HEIGHT, WIDTH, depth=1)
    assert [item.glyph for item in state.items].count(POWERUP_GLYPH) == 0


def test_floor_2_has_exactly_one_powerup() -> None:
    state = build_floor(random.Random(7), HEIGHT, WIDTH, depth=2)
    assert [item.glyph for item in state.items].count(POWERUP_GLYPH) == 1


def test_last_floor_has_exactly_one_boss() -> None:
    state = build_floor(random.Random(7), HEIGHT, WIDTH, depth=len(FLOORS))
    assert [enemy.glyph for enemy in state.enemies].count(DREAM_KING.glyph) == 1


def test_boss_spawns_near_the_stairs() -> None:
    state = build_floor(random.Random(7), HEIGHT, WIDTH, depth=len(FLOORS))
    stairs = next(pos for pos, tile in state.grid.items() if tile == STAIRS)
    boss = next(enemy for enemy in state.enemies if enemy.glyph == DREAM_KING.glyph)
    assert 1 <= manhattan(boss.pos, stairs) <= BOSS_RADIUS
