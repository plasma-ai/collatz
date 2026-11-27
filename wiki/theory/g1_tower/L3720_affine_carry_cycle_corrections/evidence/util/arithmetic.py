"""Additive bidisk polynomials and a shared exact positive Gram solver."""

from collections import defaultdict
from pathlib import Path
import sys

COMMON = (
    Path(__file__).resolve().parents[3]
    / 'L3717_ordered_character_corrections/evidence/util'
)
sys.path.insert(0, str(COMMON))

from polynomials import checker, require, solve_bareiss


def orbit(n, N, a=3, c=1):
    result = []
    for _ in range(N):
        require(n > 0, 'positive original orbit state')
        result.append(n)
        n = n // 2 if n % 2 == 0 else (a * n + c) // 2
    return result


def mul(f, g):
    result = defaultdict(int)
    for (t, x), v in f.items():
        for (j, y), w in g.items():
            result[t + j, x + y] += v * w
    return {key: value for key, value in result.items() if value}


def norm(f):
    return sum(value * value for value in f.values())
