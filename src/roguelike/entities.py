import random
from dataclasses import dataclass

from roguelike.game import FLOOR, Grid, Pos
from roguelike.mapgen import Rect

ENEMY_GLYPH = "Q"
ENEMY_NAME = "the dream creature"
ENEMY_HP = 3
ENEMY_POWER = 1
PLAYER_GLYPH = "@"
PLAYER_NAME = "you"
PLAYER_HP = 10
PLAYER_POWER = 1
POTION_GLYPH = "!"
POTION_NAME = "a healing potion"
POTION_HEAL = 5


@dataclass(frozen=True)
class Floor:
    enemy_count: int
    potion_count: int

FLOORS: tuple[Floor, ...] = (
    Floor(enemy_count=5, potion_count=2),
    Floor(enemy_count=8, potion_count=3)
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

    def __str__(self) -> str:
        return self.name


def make_player(pos: Pos) -> Entity:
    """The player at pos, with the starting HP and power."""
    return Entity(pos=pos, glyph=PLAYER_GLYPH, name=PLAYER_NAME, hp=PLAYER_HP, power=PLAYER_POWER)


def spawn_cells(rng: random.Random, grid: Grid, rooms: list[Rect], count: int) -> list[Pos]:
    """Return cell positions where something can be spawned."""
    candidates: list[Pos] = [
        cell for room in rooms[1:] for cell in room.interior() if grid[cell] == FLOOR
    ]
    return rng.sample(candidates, count)


def spawn_enemies(rng: random.Random, grid: Grid, rooms: list[Rect], count: int) -> list[Entity]:
    """count enemies on distinct FLOOR cells inside rooms other than the first."""
    chosen = spawn_cells(rng, grid, rooms, count)
    return [
        Entity(pos=pos, glyph=ENEMY_GLYPH, name=ENEMY_NAME, hp=ENEMY_HP, power=ENEMY_POWER)
        for pos in chosen
    ]


def spawn_potions(rng: random.Random, grid: Grid, rooms: list[Rect], count: int) -> list[Item]:
    """Spawn potions at random FLOOR cells, other than the first room."""
    chosen = spawn_cells(rng, grid, rooms, count)
    return [Item(pos=pos, glyph=POTION_GLYPH, name=POTION_NAME) for pos in chosen]
