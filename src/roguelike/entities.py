import random
from dataclasses import dataclass

from roguelike.game import FLOOR, Grid, Pos
from roguelike.mapgen import Rect, cells_within

PLAYER_GLYPH = "@"
PLAYER_NAME = "you"
PLAYER_HP = 10
PLAYER_POWER = 1
POTION_GLYPH = "!"
POTION_NAME = "a healing potion"
POTION_HEAL = 5
POWERUP_GLYPH = "^"
POWERUP_NAME = "a dream shard"
POWERUP_POWER = 1
BOSS_RADIUS = 3


@dataclass(frozen=True)
class EnemyType:
    glyph: str
    name: str
    hp: int
    power: int
    is_boss: bool = False


DREAM_CREATURE: EnemyType = EnemyType(glyph="Q", name="a dream creature", hp=3, power=1)
DREAM_LORD: EnemyType = EnemyType(glyph="S", name="a dream lord", hp=5, power=2)
DREAM_KING: EnemyType = EnemyType(glyph="$", name="the dream king", hp=10, power=2, is_boss=True)


@dataclass(frozen=True)
class Floor:
    enemies: tuple[tuple[EnemyType, int], ...]
    potion_count: int
    powerup_count: int
    boss: EnemyType | None = None

    @property
    def enemy_count(self) -> int:
        return sum(count for _, count in self.enemies)


FLOORS: tuple[Floor, ...] = (
    Floor(enemies=((DREAM_CREATURE, 5),), potion_count=2, powerup_count=1),
    Floor(
        enemies=((DREAM_CREATURE, 5), (DREAM_LORD, 3)),
        potion_count=3,
        powerup_count=1,
        boss=DREAM_KING,
    ),
)


@dataclass
class Item:
    pos: Pos
    glyph: str
    name: str

    def __str__(self) -> str:
        return self.name


@dataclass
class Entity:
    pos: Pos
    glyph: str
    name: str
    hp: int
    power: int
    is_boss: bool = False

    def __str__(self) -> str:
        return self.name


def make_player(pos: Pos) -> Entity:
    """The player at pos, with the starting HP and power."""
    return Entity(pos=pos, glyph=PLAYER_GLYPH, name=PLAYER_NAME, hp=PLAYER_HP, power=PLAYER_POWER)


def make_enemy(kind: EnemyType, pos: Pos) -> Entity:
    """The enemy at pos, with starting values."""
    return Entity(
        pos=pos,
        glyph=kind.glyph,
        name=kind.name,
        hp=kind.hp,
        power=kind.power,
        is_boss=kind.is_boss,
    )


def spawn_cells(rng: random.Random, grid: Grid, rooms: list[Rect], count: int) -> list[Pos]:
    """Return cell positions where something can be spawned."""
    candidates: list[Pos] = [
        cell for room in rooms[1:] for cell in room.interior() if grid[cell] == FLOOR
    ]
    return rng.sample(candidates, count)


def spawn_boss(
    rng: random.Random, grid: Grid, rooms: list[Rect], kind: EnemyType, taken: set[Pos]
) -> Entity:
    """The boss on a free walkable cell within BOSS_RADIUS steps of the stairs.

    Raises a RunTimeError if there are no candidate cells.
    """
    stairs = rooms[-1].center()
    candidates = [
        cell
        for cell in cells_within(grid, stairs, BOSS_RADIUS)
        if cell != stairs and cell not in taken
    ]
    if not candidates:
        raise RuntimeError(f"No free cell within {BOSS_RADIUS} steps of the stairs for {kind.name}")
    return make_enemy(kind, rng.choice(candidates))


def spawn_enemies(rng: random.Random, grid: Grid, rooms: list[Rect], floor: Floor) -> list[Entity]:
    """Spawn enemies on distinct FLOOR cells inside rooms other than the first."""
    kinds: list[EnemyType] = []
    for kind, count in floor.enemies:
        kinds.extend([kind] * count)
    chosen = spawn_cells(rng, grid, rooms, floor.enemy_count)
    return [make_enemy(kind, pos) for kind, pos in zip(kinds, chosen, strict=True)]


def spawn_items(
    rng: random.Random, grid: Grid, rooms: list[Rect], count: int, name: str, glyph: str
) -> list[Item]:
    """Spawn items at random FLOOR cells, other than the first room."""
    chosen = spawn_cells(rng, grid, rooms, count)
    return [Item(pos=pos, glyph=glyph, name=name) for pos in chosen]
