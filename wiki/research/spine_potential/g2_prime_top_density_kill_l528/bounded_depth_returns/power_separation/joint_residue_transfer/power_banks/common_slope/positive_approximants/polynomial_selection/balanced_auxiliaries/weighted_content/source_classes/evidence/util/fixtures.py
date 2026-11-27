"""Exact finite positive source for a prescribed binary guard."""

from checks import require
from lattice import orbit


def source_for_word(e, a, b, M, coset=None):
    mod = b ** len(e)
    y = -M * sum((v * b**j * pow(a, -j - 1, mod) for j, v in enumerate(e))) % mod
    if coset is not None:
        y += mod * ((coset - y) * pow(mod, -1, M) % M)
    if y == 0:
        y += mod * (M if coset is not None else 1)
    ys, act = orbit(y, a, b, M, len(e))
    require("act == e", act == e)
    return ys
