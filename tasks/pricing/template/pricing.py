def discount(price, percent):
    """Return the price reduced by the given percentage.
    Example: discount(100, 10) -> 90"""
    return price + price * percent / 100  # Bug:  + instead of -
    