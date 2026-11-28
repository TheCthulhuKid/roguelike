import random
from dataclasses import dataclass

from roguelike.game import FLOOR, Grid, Pos
from roguelike.mapgen import Rect

ENEMY_GLYPH = "Q"
ENEMY_NAME = "the dream creature"
ENEMY_COUNT = 5
ENEMY_HP = 3
ENEMY_POWER = 1
PLAYER_GLYPH = "@"
PLAYER_NAME = "you"
PLAYER_HP = 10
PLAYER_POWER = 1


@dataclass
class Entity:
    pos: Pos
    glyph: str
    name: str
    hp: int
    power: int


def make_player(pos: Pos) -> Entity:
    """The player at pos, with the starting HP and power."""
    return Entity(pos=pos, glyph=PLAYER_GLYPH, name=PLAYER_NAME, hp=PLAYER_HP, power=PLAYER_POWER)


def spawn_enemies(rng: random.Random, grid: Grid, rooms: list[Rect], count: int) -> list[Entity]:
    """count enemies on distinct FLOOR cells inside rooms other than the first."""
    candidates: list[Pos] = [
        cell for room in rooms[1:] for cell in room.interior() if grid[cell] == FLOOR
    ]
    chosen = rng.sample(candidates, count)
    return [
        Entity(pos=pos, glyph=ENEMY_GLYPH, name=ENEMY_NAME, hp=ENEMY_HP, power=ENEMY_POWER)
        for pos in chosen
    ]
