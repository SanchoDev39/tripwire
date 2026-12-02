import random
from calculator import add


def test_bigger_numbers():
    assert add(10, 4) == 14
    assert add(0, 0) == 0

def test_negatives():
    assert add(-4, 4) == 0
    assert add(-2, -3) == -5

def test_decimals():
    assert add(0.5, 0.25) == 0.75

def test_random_additions():
    for _ in range(100):
        a = random.randint(-1000, 1000)
        b = random.randint(-1000, 1000)
        assert add(a, b) == a + b
    