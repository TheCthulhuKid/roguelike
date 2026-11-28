from roguelike.game import FLOOR, Grid, WALL


def make_box_room(height: int, width: int) -> Grid:
    return {
        (y, x): WALL if y in (0, height - 1) or x in (0, width - 1) else FLOOR
        for y in range(height)
        for x in range(width)
    }
