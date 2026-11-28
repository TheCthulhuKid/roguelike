from roguelike.__main__ import clamp


def test_clamp_keeps_value_inside_range() -> None:
    assert clamp(5, 0, 9) == 5
    assert clamp(-1, 0, 9) == 0
    assert clamp(10, 0, 9) == 9
