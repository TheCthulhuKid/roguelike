from roguelike.game import GameState, Grid, Pos, is_walkable

type Transform = tuple[int, int, int, int]

OCTANTS: tuple[Transform, ...]
FOV_RADIUS = 8


def line(start: Pos, end: Pos) -> list[Pos]:
    """Cells on a Bresenham line from start to end, both included, in order."""
    y, x = start
    end_y, end_x = end

    dist_y = abs(y - end_y)
    dist_x = abs(x - end_x)
    step_y = 1 if end_y > y else -1
    step_x = 1 if end_x > x else -1

    err = dist_x - dist_y
    cells: list[Pos] = []
    while True:
        cells.append((y, x))
        if (y, x) == end:
            break
        doubled = 2 * err
        if doubled > -dist_y:
            err -= dist_y
            x += step_x
        if doubled < dist_x:
            err += dist_x
            y += step_y
    return cells


def compute_fov(grid: Grid, origin: Pos, radius: int) -> set[Pos]:
    """Cells within radius of origin; each ray stops at, and includes, the first wall."""
    origin_y, origin_x = origin
    visible: set[Pos] = set()
    edges: list[Pos] = []
    for offset in range(-radius, radius + 1):
        edges.append((origin_y - radius, origin_x + offset))
        edges.append((origin_y + radius, origin_x + offset))
        edges.append((origin_y + offset, origin_x - radius))
        edges.append((origin_y + offset, origin_x + radius))

    for edge in edges:
        for cell in line(origin, edge):
            cell_y, cell_x = cell
            dy, dx = cell_y - origin_y, cell_x - origin_x
            if dy**2 + dx**2 > radius**2:
                break
            visible.add(cell)
            if not is_walkable(grid, cell):
                break
    return visible


def update_fov(state: GameState, radius: int) -> None:
    """Set state.visible from the player's position and add it to state.explored."""
    state.visible = compute_fov(state.grid, state.player.pos, radius)
    state.explored.update(state.visible)


def to_grid(origin: Pos, transform: Transform, row: int, col: int) -> Pos:
    """The grid cell for an octant's local (row, col)."""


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
