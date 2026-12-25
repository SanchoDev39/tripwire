from receipt import PRICES, sell, receipt_total

def test_old_receipt_keeps_its_total(monkeypatch):
    monkeypatch.setitem(PRICES, "coffee", 5.00)
    sale = sell("coffee", 2)
    monkeypatch.setitem(PRICES, "coffee", 6.00)
    assert receipt_total(sale) == 10.00
    