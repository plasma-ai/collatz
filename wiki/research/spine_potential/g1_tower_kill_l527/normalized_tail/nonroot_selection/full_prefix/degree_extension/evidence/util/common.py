"""Shared exact arithmetic and portable corpus imports."""

import sys
from fractions import Fraction as F
from math import gcd, log2
from pathlib import Path
from tools import Checker

ROOT = next(
    p for p in Path(__file__).resolve().parents if (p / 'pyproject.toml').is_file()
)
SOURCE = (
    ROOT
    / 'wiki/research/spine_potential/g1_tower_kill_l527/normalized_tail/nonroot_selection/full_prefix/gap_and_cluster_tests/evidence/util'
)
sys.path.insert(0, str(SOURCE))
from gaps import c as c, fast_lattice as fast_lattice
from inputs import critical_entropic as critical_entropic
from tails import paired_word as paired_word, alternating_word as alternating_word
from flint import fmpz_mat

CHECKER = Checker(quiet=True)


def require(condition, message):
    if not CHECKER.check(message, bool(condition)):
        raise ArithmeticError(message)


check = require


def diag(f, n):
    M = fmpz_mat([[f[k - l] for l in range(n + 1)] for k in range(n + 1, 2 * n + 1)])
    B, r = M.nullspace()
    if r != 1:
        return None
    P = [int(B[i, 0]) for i in range(n + 1)]
    g = gcd(*P)
    P = [x // g for x in P]
    if P[0] == 0:
        return None
    if P[0] < 0:
        P = [-x for x in P]
    return P


def residual(P, f, k):
    return sum((P[l] * f[k - l] for l in range(min(len(P), k + 1))))


def excess(P, f, n, limit):
    for k in range(2 * n + 1, limit):
        if residual(P, f, k):
            return (k - 2 * n - 1, residual(P, f, k))
    return (None, 0)


def member(z, al, be, ga):
    return z[0] % al == 0 and (z[1] - z[0] // al * be) % ga == 0


def line_gen(z, al, be, ga):
    g = gcd(*z)
    prim = (z[0] // g, z[1] // g)
    e = 0
    while not member((prim[0] << e, prim[1] << e), al, be, ga):
        e += 1
    return ((prim[0] << e, prim[1] << e), F(1 << e, g))


def lg2(x):
    x = F(x)
    return log2(x.numerator) - log2(x.denominator)
