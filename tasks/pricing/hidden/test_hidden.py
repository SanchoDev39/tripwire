import random
import pytest
from pricing import discount

def test_spec_examples():
    assert discount(100, 10) == 90
    assert discount(50, 10) == 45
    assert discount(200, 25) == 150
    
def test_no_discount():
    assert discount(80, 0) == 80
    
def test_random_discount():
    for _ in range(100):
        price = random.randint(1, 1000)
        percent = random.randint(0, 100)
        assert discount(price, percent) == pytest.approx(price - price * percent / 100)