from dataclasses import dataclass, field

lazy from roguelike.entities import Entity
lazy from roguelike.fov import FOV_RADIUS, update_fov

type Pos = tuple[int, int]
type Grid = dict[Pos, str]

PLAYER_GLYPH = "@"
WALL = "#"
FLOOR = "."
STAIRS = ">"
UP = (-1, 0)
DOWN = (1, 0)
LEFT = (0, -1)
RIGHT = (0, 1)
DIRECTIONS = (UP, DOWN, LEFT, RIGHT)


@dataclass
class GameState:
    grid: Grid
    player: Pos
    enemies: list[Entity] = field(default_factory=list)
    visible: set[Pos] = field(default_factory=set)
    explored: set[Pos] = field(default_factory=set)


def is_walkable(grid: Grid, pos: Pos) -> bool:
    return grid.get(pos, WALL) != WALL


def is_blocked(state: GameState, pos: Pos) -> bool:
    """True for walls, enemies and the player."""
    return (
        state.player == pos
        or any(enemy.pos == pos for enemy in state.enemies)
        or not is_walkable(state.grid, pos)
    )


def move_player(state: GameState, dy: int, dx: int) -> None:
    y, x = state.player
    new_pos = (y + dy, x + dx)
    if not is_blocked(state, new_pos):
        state.player = new_pos


def step_towards(state: GameState, enemy: Entity, target: Pos) -> None:
    """Greedy step along the axis with the bigger gap, else the other axis, else wait."""
    y, x = enemy.pos
    target_y, target_x = target
    dy, dx = target_y - y, target_x - x
    sign_y = sign(dy)
    sign_x = sign(dx)
    y_step = (y + sign_y, x)
    x_step = (y, x + sign_x)

    candidates = [y_step, x_step] if abs(dy) > abs(dx) else [x_step, y_step]
    for cell in candidates:
        if cell != enemy.pos and not is_blocked(state, cell):
            enemy.pos = cell
            return


def sign(n: int) -> int:
    """-1, 0 or 1, matching the sign of n."""
    return (n > 0) - (n < 0)


def enemies_act(state: GameState) -> None:
    """Each enemy in state.visible steps towards the player; the rest wait."""
    for enemy in state.enemies:
        if enemy.pos in state.visible:
            step_towards(state, enemy, state.player)


def take_turn(state: GameState, dy: int, dx: int) -> None:
    """The player moves, the view updates, then the enemies act."""
    move_player(state, dy, dx)
    update_fov(state, FOV_RADIUS)
    enemies_act(state)
