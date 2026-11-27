"""Exact nested-run endpoints and Gram bands."""

from util import dominance as cd
from util.boundary import data, macro

require = cd.require


def bands(t: list[list[int]], width: int, band: int, power: int) -> list[list[int]]:
    d0 = 2**width
    size = d0 * band
    g = [[0] * size for _ in range(size)]
    for h in range(2, len(t)):
        vec = sum((t[h + j] if h + j < len(t) else [0] * d0 for j in range(band)), [])
        for a, va in enumerate(vec):
            for b, vb in enumerate(vec):
                g[a][b] += h**power * va * vb
    return g


def endpoints(u: int, k: int, depth: int, exit_s: int = 2) -> tuple[int, int]:
    run = (u << (k + 1)) - 2
    x = (4 * run - 2) // 3
    require(3 * x == 4 * run - 2 and x % 3 != 0, "literal integral preimage and unit")
    y = (3**k * u - 1) // 2 ** (exit_s - 1)
    require((y - x) % 2**depth == 0, "matched parity cylinder")
    t, kk, ss, _ = macro(x)
    require((t, kk, ss) == (run, 1, 1), "entry block is 01")
    t, kk, ss, _ = macro(run)
    require((t, kk, ss) == (y, k, exit_s), "long literal odd run")
    dx, dy = data(x), data(y)
    require(tuple(dx[z] for z in ("k", "s", "d")) == (1, 1, 2), "source run data")
    require(tuple(dy[z] for z in ("k", "s", "d")) == (1, 1, 2), "target run data")
    return x, y
