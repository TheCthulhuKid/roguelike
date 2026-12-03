import heapq
import random
from collections import deque
from dataclasses import dataclass, field

lazy from roguelike.entities import (
    FLOORS,
    PLAYER_HP,
    POTION_GLYPH,
    POTION_HEAL,
    POTION_NAME,
    POWERUP_GLYPH,
    POWERUP_NAME,
    POWERUP_POWER,
    Entity,
    Item,
    make_player,
    spawn_boss,
    spawn_enemies,
    spawn_items,
)
lazy from roguelike.fov import FOV_RADIUS, update_fov
lazy from roguelike.mapgen import generate_dungeon

type Pos = tuple[int, int]
type Grid = dict[Pos, str]

WALL = "#"
FLOOR = "."
STAIRS = ">"
UP = (-1, 0)
DOWN = (1, 0)
LEFT = (0, -1)
RIGHT = (0, 1)
DIRECTIONS = (UP, DOWN, LEFT, RIGHT)
MESSAGE_LINES = 3
STAIR_SEALED_TEXT = "You must first defeat the dream king before you can escape."


@dataclass
class GameState:
    grid: Grid
    player: Entity
    enemies: list[Entity] = field(default_factory=list)
    visible: set[Pos] = field(default_factory=set)
    explored: set[Pos] = field(default_factory=set)
    messages: deque[str] = field(default_factory=lambda: deque(maxlen=MESSAGE_LINES))
    items: list[Item] = field(default_factory=list)
    inventory: Item | None = None
    depth: int = 1


def new_game(rng: random.Random, height: int, width: int) -> GameState:
    """A fresh dungeon setting the depth to 1; used at start-up and on restart."""
    return build_floor(rng, height, width, depth=1)


def build_floor(rng: random.Random, height: int, width: int, depth: int) -> GameState:
    """Build the floor at the given depth with player, enemies and items."""
    if not 0 < depth <= len(FLOORS):
        raise ValueError(f"The given depth ({depth}) does not exist")
    grid, rooms = generate_dungeon(rng, height, width)
    floor = FLOORS[depth - 1]
    enemies = spawn_enemies(rng, grid, rooms, floor)
    items = spawn_items(rng, grid, rooms, floor.potion_count, name=POTION_NAME, glyph=POTION_GLYPH)
    items.extend(
        spawn_items(rng, grid, rooms, floor.powerup_count, name=POWERUP_NAME, glyph=POWERUP_GLYPH)
    )
    player_pos = rooms[0].center()
    if floor.boss is not None:
        taken = {enemy.pos for enemy in enemies} | {item.pos for item in items} | {player_pos}
        enemies.append(spawn_boss(rng, grid, rooms, floor.boss, taken))
    state = GameState(
        grid=grid,
        player=make_player(player_pos),
        enemies=enemies,
        items=items,
        depth=depth,
    )
    update_fov(state, FOV_RADIUS)
    return state


def descend(state: GameState, rng: random.Random, height: int, width: int) -> GameState:
    """The player, inventory and log are carried to the next level of the dungeon."""
    below = build_floor(rng, height, width, depth=state.depth + 1)
    state.player.pos = below.player.pos
    below.player = state.player
    below.inventory = state.inventory
    below.messages = state.messages
    return below


def on_stairs(state: GameState) -> bool:
    """True while the player stands on the stairs."""
    return state.grid.get(state.player.pos) == STAIRS


def stairs_open(state: GameState) -> bool:
    """True unless a boss is still alive on this floor."""
    return not any(enemy.is_boss for enemy in state.enemies)


def attack(state: GameState, attacker: Entity, defender: Entity) -> None:
    """Take attacker.power off defender.hp and log it; a dead enemy leaves the game."""
    defender.hp -= attacker.power
    state.messages.append(
        f"{attacker.name.capitalize()} hit {defender.name} for {attacker.power} HP."
    )
    if defender.hp > 0:
        return
    state.messages.append(f"{defender.name.capitalize()} died!")
    if defender is not state.player:
        state.enemies.remove(defender)


def enemy_at(state: GameState, pos: Pos) -> Entity | None:
    """The enemy standing on pos, if there is one."""
    return next((enemy for enemy in state.enemies if enemy.pos == pos), None)


def is_won(state: GameState) -> bool:
    """True once the player stands on the open stairs of the final level."""
    return on_stairs(state) and state.depth == len(FLOORS) and stairs_open(state)


def is_dead(state: GameState) -> bool:
    """True once the player's HP is 0 or less."""
    return state.player.hp <= 0


def is_walkable(grid: Grid, pos: Pos) -> bool:
    return grid.get(pos, WALL) != WALL


def is_blocked(state: GameState, pos: Pos) -> bool:
    """True for walls, enemies and the player."""
    return (
        state.player.pos == pos
        or any(enemy.pos == pos for enemy in state.enemies)
        or not is_walkable(state.grid, pos)
    )


def move_player(state: GameState, dy: int, dx: int) -> None:
    y, x = state.player.pos
    new_pos = (y + dy, x + dx)
    target = enemy_at(state, new_pos)
    if target is not None:
        attack(state, state.player, target)
        return
    if not is_blocked(state, new_pos):
        state.player.pos = new_pos
        pick_up(state)
        if on_stairs(state) and not stairs_open(state):
            state.messages.append(STAIR_SEALED_TEXT)


def manhattan(a: Pos, b: Pos) -> int:
    """Steps between a and b when moving in four directions with nothing in the way."""
    ay, ax = a
    by, bx = b
    return abs(ay - by) + abs(ax - bx)


def find_path(state: GameState, start: Pos, goal: Pos) -> list[Pos]:
    """Cells to walk from start to goal: start left out, goal included. Empty if there is no way."""
    frontier: list[tuple[int, Pos]] = [(0, start)]
    came_from: dict[Pos, Pos] = {}
    cost: dict[Pos, int] = {start: 0}
    while frontier:
        _, current = heapq.heappop(frontier)
        if current == goal:
            break
        y, x = current
        for dy, dx in DIRECTIONS:
            neighbour = (y + dy, x + dx)
            if is_blocked(state, neighbour) and neighbour != goal:
                continue
            new_cost = cost[current] + 1
            if neighbour not in cost or new_cost < cost[neighbour]:
                cost[neighbour] = new_cost
                came_from[neighbour] = current
                heapq.heappush(frontier, (new_cost + manhattan(neighbour, goal), neighbour))

    if goal not in came_from:
        return []

    path: list[Pos] = []
    cell = goal
    while cell in came_from:
        path.append(cell)
        cell = came_from[cell]
    path.reverse()
    return path


def step_towards(state: GameState, enemy: Entity, target: Pos) -> None:
    """One step towards the target; attack if that cell is the player; wait if there is no path."""
    path = find_path(state, enemy.pos, target)
    if not path:
        return
    next_cell = path[0]
    if next_cell == state.player.pos:
        attack(state, enemy, state.player)
        return
    enemy.pos = next_cell


def enemies_act(state: GameState) -> None:
    """Each enemy in state.visible steps towards the player; the rest wait."""
    for enemy in state.enemies:
        if is_dead(state):
            return
        if enemy.pos in state.visible:
            step_towards(state, enemy, state.player.pos)


def take_turn(state: GameState, dy: int, dx: int) -> None:
    """The player moves and completes the turn."""
    move_player(state, dy, dx)
    end_turn(state)


def item_at(state: GameState, pos: Pos) -> Item | None:
    """Return the item, if available, at the given position."""
    return next((item for item in state.items if item.pos == pos), None)


def pick_up(state: GameState) -> None:
    """Pick up an item if there is space in the inventory."""
    item = item_at(state, state.player.pos)
    if item is None:
        return
    if item.glyph == POWERUP_GLYPH:
        apply_powerup(state, item)
        return
    if state.inventory is not None:
        state.messages.append("Your hands are full.")
        return
    state.items.remove(item)
    state.inventory = item
    state.messages.append(f"{state.player.name.capitalize()} picked up {item}!")


def drink(state: GameState) -> bool:
    """Return `True` if a potion is in the inventory and drunk. The player heals up to the max."""
    if state.inventory is None:
        state.messages.append("Nothing to drink.")
        return False
    if state.player.hp == PLAYER_HP:
        state.messages.append("You are at full health, no need to drink.")
        return False
    hp_before = state.player.hp
    state.player.hp = min(POTION_HEAL + hp_before, PLAYER_HP)
    gained = state.player.hp - hp_before
    state.messages.append(f"You drank the healing potion and gained {gained} HP.")
    state.inventory = None
    return True


def apply_powerup(state: GameState, item: Item) -> None:
    """Apply the power up to the player's power increasing it by the powerup value."""
    state.player.power += POWERUP_POWER
    state.messages.append(f"You found {item.name} and gained {POWERUP_POWER} power!")
    state.items.remove(item)


def end_turn(state: GameState) -> None:
    """The view updates, then the enemies act unless the player stands on open stairs."""
    update_fov(state, FOV_RADIUS)
    if on_stairs(state) and stairs_open(state):
        return
    enemies_act(state)


def drink_turn(state: GameState) -> None:
    """Drink if possible. If so then end turn."""
    if drink(state):
        end_turn(state)
