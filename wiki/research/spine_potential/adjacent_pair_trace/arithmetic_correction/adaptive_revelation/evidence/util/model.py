"""Exact finite trajectories, fair branch recursion, and word-count enclosures."""

from fractions import Fraction
from functools import lru_cache


def trajectory(m, horizon, multiplier=3, offset=1):
    """Return the path and its first descent, or horizon+1 if not yet seen."""
    xs = [m]
    for _ in range(horizon):
        x = xs[-1]
        xs.append((multiplier * x + offset) // 2 if x & 1 else x // 2)
    tau = next((i for i in range(1, horizon + 1) if xs[i] < m), horizon + 1)
    return xs, tau


def cut(xs, t, horizon):
    cap = (horizon - t) // 4
    return next((j for j in range(1, cap + 1) if xs[t + j] <= xs[t]), cap)


@lru_cache(maxsize=50000)
def reference(x, m, length, multiplier=3, offset=1):
    """Killed fair mass; x is a Fraction, so every branch is exact."""
    if x < m:
        return Fraction(0)
    if length == 0:
        return Fraction(1)
    return (
        reference(x / 2, m, length - 1, multiplier, offset)
        + reference((multiplier * x + offset) / 2, m, length - 1, multiplier, offset)
    ) / 2


def fair_cut_mean(x, m, length, cap, multiplier=3, offset=1):
    """Average over the whole fair stopping tree, including prefix weights."""
    baseline = x

    def visit(y, j):
        if y < m:
            return Fraction(0)
        if j == cap or (j > 0 and y <= baseline):
            return reference(y, m, length - j, multiplier, offset)
        return (
            visit(y / 2, j + 1)
            + visit((multiplier * y + offset) / 2, j + 1)
        ) / 2

    return visit(x, 0)


def word_bounds(x, m, length, multiplier=3, offset=1):
    """Sufficient and necessary prefix-product word counts, divided by 2^length.

    On every live prefix, the odd relative multiplier lies between
    (multiplier+min(offset,0)/m)/2 and (multiplier+max(offset,0)/m)/2.
    Induction makes all lower-product prefixes sufficient for survival;
    all upper-product prefixes are necessary. Counts retain every prefix.
    """
    if x < m:
        return Fraction(0), Fraction(0)
    result = []
    for correction in (min(offset, 0), max(offset, 0)):
        q = Fraction(multiplier * m + correction, m)
        powers = [q**a for a in range(length + 1)]
        counts = {0: 1}
        for i in range(1, length + 1):
            following = {}
            for a, count in counts.items():
                for next_a in (a, a + 1):
                    if x * powers[next_a] >= m * 2**i:
                        following[next_a] = following.get(next_a, 0) + count
            counts = following
        result.append(Fraction(sum(counts.values()), 2**length))
    return tuple(result)
