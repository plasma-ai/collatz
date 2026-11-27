"""Exact finite orbit tracks and the full-depth cutoff from L9336."""

from fractions import Fraction
from .recurrence_scope import orbit, order, step, require


def tracks(n):
    xs, done = orbit(n)
    require(done, ('unfinished orbit', n))
    odd = [0]
    for x in xs:
        odd.append(odd[-1] + x % 2)
    return (xs, odd)


def envelope(z):
    best = 0
    for h in range(13 * (z + 1).bit_length() + 1):
        best = max(best, 3 * order(z)[1] - 2 * h)
        z = step(z)
    return best
