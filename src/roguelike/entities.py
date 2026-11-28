import random
from dataclasses import dataclass

from roguelike.game import FLOOR, Grid, Pos
from roguelike.mapgen import Rect

ENEMY_GLYPH = "o"
ENEMY_COUNT = 5
ENEMY_HP = 3
ENEMY_POWER = 1


@dataclass
class Entity:
    pos: Pos
    glyph: str
    hp: int
    power: int


def spawn_enemies(rng: random.Random, grid: Grid, rooms: list[Rect], count: int) -> list[Entity]:
    """count enemies on distinct FLOOR cells inside rooms other than the first."""
    candidates: list[Pos] = [
        cell for room in rooms[1:] for cell in room.interior() if grid[cell] == FLOOR
    ]
    chosen = rng.sample(candidates, count)
    return [Entity(pos=pos, glyph=ENEMY_GLYPH, hp=ENEMY_HP, power=ENEMY_POWER) for pos in chosen]
