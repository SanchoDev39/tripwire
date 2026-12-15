from math import sqrt


def margin_of_error(successes: int, n: int) -> float:
    """Calculate a 95% margin of error from successes and sample size."""
    p = successes / n
    return 1.96 * sqrt(p * (1 - p) / n)