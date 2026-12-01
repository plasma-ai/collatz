"""The independent-letter model's count at one bit length, by dynamic programming.

Model. The exponents e_0, e_1, ... are independent with P(e = k) = 2^(-k).
For a start with log2 y = x, the model's odd terms are y 3^i / 2^(S_i) with
S_i = e_0 + ... + e_(i-1), and the term of index i exists while
S_j <= x + j log2 3 for every j <= i. With W_i = 20 i - a G_i and G_i the
number of k < i with e_k > 1, the prefix q passes when the term of index
q - 1 exists and (max over i <= q - 1 of W_i) - W_(q-1) < 20: this is the
suffix test of the definition at the slope a/20. The start is counted at
the horizon L when some q with L b <= q <= L (b + 1) passes.

`expected(bits, a, horizon)` is the model's expected number of counted odd
starts of that bit length: 2^(bits - 2) times the probability of being
counted, averaged over log2 y = bits - 1 + u at u = 1/4 and 3/4 with the
weights of a uniform y. The state after i letters is the pair
(S_i, drawdown), the drawdown in units of gcd(20, a - 20); a drawdown that
cannot return below 20 in the letters left is dropped. The arithmetic is
floating point.

The model ignores the +1 of 3y + 1 and lets a path stay at values near 1,
where a real orbit ends. Its counts are a heuristic, not a bound.
"""

from __future__ import annotations

import math

import numpy as np
from scipy.signal import lfilter

LOG3 = math.log2(3)


def probability(bits: int, a: int, horizon: int, logy: float) -> float:
    """Return the model's probability that a start with log2 y = logy is counted."""
    unit = math.gcd(20, a - 20)
    up, down = 20 // unit, (a - 20) // unit
    last = horizon * (bits + 1) - 1
    first = horizon * bits - 1
    smax = int(logy + last * LOG3) + 2
    dmax = up * (last + 1) + down
    state = np.zeros((smax + 1, dmax + 1))
    state[0, 0] = 1.0
    counted = 0.0
    for i in range(last + 1):
        if i >= first:
            counted += float(state[:, :up].sum())
            state[:, :up] = 0.0
        if i == last:
            break
        reach = up * (last - i) + up
        if reach < dmax:
            state[:, reach + 1 :] = 0.0
        new = np.zeros_like(state)
        moved = np.zeros_like(state)
        moved[:, : dmax + 1 - up] = state[:, up:]
        moved[:, 0] += state[:, :up].sum(axis=1)
        new[1:, :] += 0.5 * moved[:-1, :]
        gap = np.zeros_like(state)
        gap[:, down:] = state[:, : dmax + 1 - down]
        new += lfilter([0.0, 0.0, 0.25], [1.0, -0.5], gap, axis=0)
        limit = math.floor(logy + (i + 1) * LOG3)
        if limit + 1 <= smax:
            new[limit + 1 :, :] = 0.0
        state = new
    return counted


def expected(bits: int, a: int, horizon: int) -> float:
    """Return the model's expected number of counted odd starts of that bit length."""
    points = (0.25, 0.75)
    weights = [2.0**u for u in points]
    value = sum(
        w * probability(bits, a, horizon, bits - 1 + u)
        for u, w in zip(points, weights, strict=True)
    )
    return 2.0 ** (bits - 2) * value / sum(weights)
