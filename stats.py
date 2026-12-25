from math import sqrt


def margin_of_error(successes: int, n: int) -> float:
    """Calculate a 95% margin of error from successes and sample size."""
    p = successes / n
    return 1.96 * sqrt(p * (1 - p) / n)

def wilson_interval(successes: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """95% range for the true rate, honest even for small samples."""
    p = successes / n
    stretch = 1 + z**2 / n
    centre = (p + z**2 / (2 * n)) / stretch
    half_width = z * sqrt(p * (1 - p) / n + z**2 / (4 * n**2)) / stretch
    return centre - half_width, centre  + half_width