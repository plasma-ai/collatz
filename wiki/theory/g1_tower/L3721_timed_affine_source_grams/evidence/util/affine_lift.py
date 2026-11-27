"""Retain the original source coefficient in every graph label.

The independent-label norm is only a comparison. The actual norm sums signed
coefficients inside A*n+B fibers first. This tests a source-specific gain,
including its loss on a different integer in the same finite parity cylinder.
"""

from collections import defaultdict
from fractions import Fraction as Q
from pathlib import Path
import json

from source_tests import orbit, require, collisions


def lifted(xs, a=3, c=1):
    L = len(xs) - 1
    power, toll = 1, 0
    labels = []
    for t, x in enumerate(xs):
        A, B = power * (1 << (L - t)), toll * (1 << (L - t))
        require(A * xs[0] + B == (1 << L) * x, 'same original source in every row')
        labels.append((A, B))
        if x % 2:
            power *= a
            toll = a * toll + c * (1 << t)
    return labels


def mul(f, g):
    out = defaultdict(Q)
    for k, v in f.items():
        for ell, w in g.items():
            out[tuple(x + y for x, y in zip(k, ell))] += v * w
    return {k: v for k, v in out.items() if v}


def norm(f):
    return sum(v * v for v in f.values())


def evaluate(f, n):
    out = defaultdict(Q)
    for (t, A, B), v in f.items():
        out[t, A * n + B] += v
    return {k: v for k, v in out.items() if v}
