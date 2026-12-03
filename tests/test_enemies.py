import random

from roguelike.entities import (
    DREAM_CREATURE,
    DREAM_LORD,
    FLOORS,
    Entity,
    Floor,
    make_player,
    spawn_enemies,
)
from roguelike.game import FLOOR, WALL, GameState, Grid, Pos, enemies_act
from roguelike.mapgen import generate_dungeon


def creature(pos: Pos) -> Entity:
    return Entity(pos=pos, glyph="o", name="the dream creature", hp=3, power=1)


def make_state(player: Pos, enemies: list[Entity]) -> GameState:
    """A 7 × 7 open floor where the player can see every cell."""
    grid: Grid = {(y, x): FLOOR for y in range(7) for x in range(7)}
    return GameState(grid=grid, player=make_player(player), enemies=enemies, visible=set(grid))


def test_seen_enemy_steps_towards_the_player() -> None:
    enemy = creature((2, 5))
    state = make_state(player=(2, 1), enemies=[enemy])
    enemies_act(state)
    assert enemy.pos == (2, 4)


def test_unseen_enemy_waits() -> None:
    enemy = creature((2, 5))
    state = make_state(player=(1, 1), enemies=[enemy])
    state.visible = set()
    enemies_act(state)
    assert enemy.pos == (2, 5)


def test_enemy_steps_round_a_wall_on_the_other_axis() -> None:
    enemy = creature((2, 5))
    state = make_state(player=(1, 1), enemies=[enemy])
    state.grid[(2, 4)] = WALL
    enemies_act(state)
    assert enemy.pos == (1, 5)


def test_enemy_steps_round_another_enemy() -> None:
    enemy = creature((2, 5))
    # The enemy acts first, while the other one still stands in its way.
    state = make_state(player=(2, 1), enemies=[enemy, creature((2, 4))])
    enemies_act(state)
    assert enemy.pos in {(1, 5), (3, 5)}


def test_enemy_walks_round_a_u_shaped_wall() -> None:
    enemy = creature((0, 3))
    state = make_state(player=(3, 3), enemies=[enemy])
    # A U round the player, closed towards the enemy and open at the bottom, at (4, 3).
    for cell in [(2, 2), (2, 3), (2, 4), (3, 2), (3, 4), (4, 2), (4, 4)]:
        state.grid[cell] = WALL
    # The shortest way round to the opening is ten steps.
    for _ in range(10):
        enemies_act(state)
    assert enemy.pos == (4, 3)


def test_enemy_with_no_path_waits() -> None:
    enemy = creature((0, 3))
    state = make_state(player=(3, 3), enemies=[enemy])
    for cell in [(2, 3), (4, 3), (3, 2), (3, 4)]:
        state.grid[cell] = WALL
    enemies_act(state)
    assert enemy.pos == (0, 3)


def test_enemy_does_not_walk_onto_the_player() -> None:
    enemy = creature((2, 5))
    state = make_state(player=(2, 4), enemies=[enemy])
    enemies_act(state)
    assert enemy.pos == (2, 5)


def test_enemies_spawn_inside_rooms_other_than_the_first() -> None:
    # Many seeds, because only some maps tempt the spawner onto the stairs (seed 30 does).
    for seed in range(50):
        rng = random.Random(seed)
        grid, rooms = generate_dungeon(rng, 20, 78)
        count = FLOORS[0].enemy_count
        enemies = spawn_enemies(rng, grid, rooms, FLOORS[0])
        assert len({enemy.pos for enemy in enemies}) == count, f"seed {seed}"
        for enemy in enemies:
            y, x = enemy.pos
            assert grid[enemy.pos] == FLOOR, f"seed {seed}: enemy on {grid[enemy.pos]!r}"
            assert any(r.y < y < r.bottom and r.x < x < r.right for r in rooms[1:])


def spawn_on(floor: Floor) -> list[Entity]:
    """The enemies of floor, spawned on the seed 7 map."""
    rng = random.Random(7)
    grid, rooms = generate_dungeon(rng, 20, 78)
    return spawn_enemies(rng, grid, rooms, floor)


def test_each_enemy_type_spawns_with_its_own_hp_and_power() -> None:
    one_of_each = Floor(
        enemies=((DREAM_CREATURE, 1), (DREAM_LORD, 1)), potion_count=0, powerup_count=0
    )
    spawned = {(enemy.glyph, enemy.hp, enemy.power) for enemy in spawn_on(one_of_each)}
    assert spawned == {(kind.glyph, kind.hp, kind.power) for kind in (DREAM_CREATURE, DREAM_LORD)}


def test_floor_1_holds_only_dream_creatures() -> None:
    assert {enemy.glyph for enemy in spawn_on(FLOORS[0])} == {DREAM_CREATURE.glyph}


def test_floor_2_holds_at_least_one_dream_lord() -> None:
    assert DREAM_LORD.glyph in {enemy.glyph for enemy in spawn_on(FLOORS[1])}
