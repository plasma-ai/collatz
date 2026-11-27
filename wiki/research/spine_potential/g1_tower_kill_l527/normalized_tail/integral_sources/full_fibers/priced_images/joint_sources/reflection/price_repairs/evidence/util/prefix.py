"""Complete original prefix for the fixed Thue depth tape."""

from __future__ import annotations


def prefix(i):
    """Return the two accumulated exponents, affine offset and next depth."""
    S = T = E = 0
    for j in range(i):
        dj = 6 + j + j.bit_count() % 2
        E = 3**dj * E + (1 << T)
        S += dj
        T += 8 + j + (j + 1).bit_count() % 2
    return S, T, E, 6 + i + i.bit_count() % 2
