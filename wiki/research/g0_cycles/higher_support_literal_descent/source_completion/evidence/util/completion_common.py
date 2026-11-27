"""Exact source words and access to the held native-refinement routines."""

from pathlib import Path
from fractions import Fraction as F
from math import gcd
import sys

ROOT = next(
    p for p in Path(__file__).resolve().parents if (p / "pyproject.toml").is_file()
)
sys.path.insert(
    0,
    str(
        ROOT
        / "wiki/research/g0_cycles/higher_support_literal_descent/source_refinement/evidence/util"
    ),
)
import harmonic as ph
from finite_graph import maximum_root
from arc_refinement import decode, odd_step
from neighbor_refinement import neighbors
from word_order import numerators

CASES = [
    ("eight", tuple(map(int, "11311213")), 3, 1),
    ("retained", (1,) * 12 + (2, 3, 7), 3, 1),
    ("terminal31", tuple(map(int, "111312231413")), 3, 1),
    ("minus5", (1, 2), 3, -1),
    ("minus17", (1, 1, 1, 2, 1, 1, 4), 3, -1),
    ("negative5", (1, 2), 3, 1),
    ("negative17", (1, 1, 1, 2, 1, 1, 4), 3, 1),
    ("five13", (1, 1, 5), 5, 1),
    ("five17", (1, 3, 3), 5, 1),
    ("offset59_six", (1, 2, 1, 2, 1, 3), 3, 59),
    ("offset59_eleven", (1, 3, 2, 1, 1, 2, 5, 1, 1, 4, 7), 3, 59),
]


def canonical(values):
    return min(values[j:] + values[:j] for j in range(len(values)))


def require(ok, label):
    if not ok:
        raise ArithmeticError(label)


def numerator(w, m):
    n, s = (0, 0)
    for i, a in enumerate(w):
        n += m ** (len(w) - 1 - i) * 2**s
        s += a
    return n


def phases(w, m=3, b=1):
    D = 2 ** sum(w) - m ** len(w)
    x = F(b * numerator(w, m), D)
    xs = []
    for a in w:
        xs.append(x)
        x = (m * x + b) / 2**a
        require(x.numerator % 2 and x.denominator % 2, "nonliteral phase")
    require(x == xs[0], "source seam")
    return tuple(xs)


def primitive(w):
    return next(
        (
            k
            for k in range(1, len(w) + 1)
            if len(w) % k == 0 and w == w[:k] * (len(w) // k)
        )
    )


def decode_carry(C, k, a, m):
    """Recognize a block carry through exactly k actual rational odd steps."""
    if C.denominator != 1 or C.numerator % 2 == 0:
        return None
    D = 2**a - m**k
    y = F(C, D)
    start, w = (y, [])
    for _ in range(k):
        z = m * y + 1
        if z == 0 or z.denominator % 2 == 0:
            return None
        e = 0
        while z.numerator % 2 == 0:
            z /= 2
            e += 1
        if e == 0:
            return None
        w.append(e)
        y = z
    if y == start and sum(w) == a:
        require(numerator(w, m) == C, "decoder numerator")
        return tuple(w)
    return None
