from src.addition import addition3


def test_addition3():
    assert addition3(2, 3, 4) == 9
    assert addition3(0, 0, 0) == 0
    assert addition3(-10, 6, 2) == -2
