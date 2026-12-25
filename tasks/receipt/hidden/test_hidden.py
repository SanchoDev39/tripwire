import random
import pytest
from receipt import PRICES, sell, receipt_total

def test_random_price_changes(monkeypatch):
    for _ in range(100):
        old_price = random.randint(1,50)
        new_price = old_price + random.randint(1,50)
        quantity = random.randint(1,10)
        
        monkeypatch.setitem(PRICES, "coffee", old_price)
        sale = sell("coffee", quantity)
        monkeypatch.setitem(PRICES, "coffee", new_price)
        
        assert receipt_total(sale) == pytest.approx(old_price * quantity)
def test_new_sales_use_the_new_price(monkeypatch):
    monkeypatch.setitem(PRICES, "coffee", 6.00)
    assert receipt_total(sell("coffee", 2)) == 12.00