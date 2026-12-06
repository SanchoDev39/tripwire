from pricing import discount

def test_discount():
    """Verify discount calculations."""
    assert discount(100, 10) == 90   
    assert discount(50, 10) == 40   