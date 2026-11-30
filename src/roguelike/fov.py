import math

from roguelike.game import GameState, Grid, Pos, is_walkable

type Transform = tuple[int, int, int, int]

# row->dy, col->dy, row->dx, col->dx
OCTANTS: tuple[Transform, ...] = (
    (-1, 0, 0, 1),
    (-1, 0, 0, -1),
    (1, 0, 0, 1),
    (1, 0, 0, -1),
    (0, 1, 1, 0),
    (0, -1, 1, 0),
    (0, 1, -1, 0),
    (0, -1, -1, 0),
)
FOV_RADIUS = 8


def compute_fov(grid: Grid, origin: Pos, radius: int) -> set[Pos]:
    """Return cells within radius of origin that are visible."""
    visible: set[Pos] = {origin}
    for transform in OCTANTS:
        scan_octant(grid, origin, radius, transform, 1, 0, 1, visible)
    return visible


def update_fov(state: GameState, radius: int) -> None:
    """Set state.visible from the player's position and add it to state.explored."""
    state.visible = compute_fov(state.grid, state.player.pos, radius)
    state.explored.update(state.visible)


def to_grid(origin: Pos, transform: Transform, row: int, col: int) -> Pos:
    """The grid cell for an octant's local (row, col)."""
    origin_y, origin_x = origin
    row_to_dy, col_to_dy, row_to_dx, col_to_dx = transform

    dy = row * row_to_dy + col * col_to_dy
    dx = row * row_to_dx + col * col_to_dx
    return origin_y + dy, origin_x + dx


def scan_octant(
    grid: Grid,
    origin: Pos,
    radius: int,
    transform: Transform,
    row: int,
    start_slope: float,
    end_slope: float,
    visible: set[Pos],
) -> None:
    """Add the lit cells of one octant from row outwards to visible."""
    if row > radius or start_slope > end_slope:
        return
    first_col = math.floor(row * start_slope + 0.5)
    last_col = math.ceil(row * end_slope - 0.5)
    previous_was_wall = None

    for col in range(first_col, last_col + 1):
        cell = to_grid(origin, transform, row, col)
        if row**2 + col**2 <= radius**2:
            visible.add(cell)
        is_wall = not is_walkable(grid, cell)
        if previous_was_wall and not is_wall:
            start_slope = (col - 0.5) / row
        if previous_was_wall is False and is_wall:
            scan_octant(
                grid, origin, radius, transform, row + 1, start_slope, (col - 0.5) / row, visible
            )
        previous_was_wall = is_wall

    if previous_was_wall is False:
        scan_octant(grid, origin, radius, transform, row + 1, start_slope, end_slope, visible)
