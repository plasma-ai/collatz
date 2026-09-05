"""Exact arithmetic shared by the 126.1 GAP-B attack drivers.

Only Python's standard library is used.  The functions here implement the
literal +1 shortcut map, its gap-one binary-depth prefix cylinders, and the
depth-two return coordinate.  They deliberately do not import any tracked
evidence module: the attack is a fresh code path.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction


def vp(n: int, p: int) -> int:
    """p-adic valuation of a nonzero integer."""
    if n == 0:
        raise ValueError("vp(0) is not used by these drivers")
    n = abs(n)
    out = 0
    while n % p == 0:
        n //= p
        out += 1
    return out


def least_positive_residue(a: int, modulus: int) -> int:
    r = a % modulus
    return modulus if r == 0 else r


@dataclass(frozen=True)
class Prefix:
    """One gap-one binary-depth prefix cylinder.

    N is tape length, D is odd-step count, c is the compounded +1 carry,
    n is the least positive cylinder member, and x is its endpoint.
    """

    N: int
    D: int
    c: int
    n: int
    x: int


EMPTY_PREFIX = Prefix(N=0, D=0, c=0, n=1, x=1)


@dataclass(frozen=True)
class Extension:
    prefix: Prefix
    depth: int
    u: int
    t: int
    s: int


def extend_prefix(old: Prefix, depth: int) -> Extension:
    """Append 1^depth 0 and return N1's exact two-window split."""
    if depth not in (1, 2):
        raise ValueError("binary-depth driver expects depth 1 or 2")
    c = old.c
    D = old.D
    for offset in range(depth):
        c = 3 * c + (1 << (old.N + offset))
        D += 1
    N = old.N + depth + 1
    modulus = 1 << N
    n = least_positive_residue(-c * pow(pow(3, D), -1, modulus), modulus)
    numerator = pow(3, D) * n + c
    assert numerator % modulus == 0
    x = numerator // modulus
    assert (n - old.n) % (1 << old.N) == 0
    u = (n - old.n) >> old.N
    assert 0 <= u < (1 << (depth + 1))
    t = u & ((1 << depth) - 1)
    s = u >> depth
    assert s in (0, 1)
    return Extension(Prefix(N, D, c, n, x), depth, u, t, s)


def phi_gamma(prefix: Prefix) -> tuple[Fraction, Fraction, Fraction]:
    """Return (Phi, Gamma, 2^{-rho}) in exact rational form."""
    if prefix.D == 0:
        raise ValueError("nonempty prefix required")
    q = pow(3, prefix.D)
    rep = least_positive_residue(prefix.c * pow(1 << prefix.N, -1, q), q)
    phi = Fraction(rep * (1 << prefix.N), q)
    gamma = Fraction(prefix.c, q)
    eps = Fraction(1 << prefix.N, q)
    assert phi == prefix.n + gamma
    return phi, gamma, eps


def dict_coordinate(prefix: Prefix, next_depth: int) -> dict[str, object]:
    """DICT/N1 values at one prefix and one proposed next depth."""
    ext = extend_prefix(prefix, next_depth)
    phi, gamma, eps = phi_gamma(prefix)
    modulus = 1 << next_depth
    t_formula = (-(prefix.x + 1) * pow(pow(3, prefix.D), -1, modulus)) % modulus
    assert ext.t == t_formula
    Z = (phi + ext.t * (1 << prefix.N) + eps) / modulus
    assert modulus * Z == phi + ext.t * (1 << prefix.N) + eps
    return {
        "extension": ext,
        "phi": phi,
        "gamma": gamma,
        "eps": eps,
        "Z": Z,
        "t_formula": t_formula,
    }


def admitted_anchor(x: int) -> bool:
    """Literal gap-one, depth-{1,2} admission test at a positive odd anchor."""
    if x <= 0 or x % 2 == 0:
        return False
    d = vp(x + 1, 2)
    if d not in (1, 2):
        return False
    m = (x + 1) >> d
    after_odd_run = pow(3, d) * m - 1
    return vp(after_odd_run, 2) == 1


def anchor_depth(x: int) -> int:
    if not admitted_anchor(x):
        raise ValueError("anchor is not admitted")
    return vp(x + 1, 2)


def next_anchor(x: int) -> int:
    d = anchor_depth(x)
    m = (x + 1) >> d
    after_odd_run = pow(3, d) * m - 1
    assert vp(after_odd_run, 2) == 1
    return after_odd_run >> 1


@dataclass(frozen=True)
class ReturnRecord:
    X: int
    r: int
    unit: int
    next_X: int


def return_record(X: int, max_depth_one_run: int = 10_000) -> ReturnRecord | None:
    """Depth-two return data, or None when the candidate exits before return."""
    if not admitted_anchor(X) or anchor_depth(X) != 2:
        return None
    q = vp(3 * X - 1, 2)
    if q < 4 or q % 2:
        return None
    r_from_q = (q - 4) // 2
    cur = next_anchor(X)
    r = 0
    while admitted_anchor(cur) and anchor_depth(cur) == 1:
        r += 1
        if r > max_depth_one_run:
            raise RuntimeError("unexpectedly long depth-one run")
        cur = next_anchor(cur)
    if not admitted_anchor(cur) or anchor_depth(cur) != 2:
        return None
    if r != r_from_q:
        return None
    unit = (3 * X - 1) >> (2 * r + 4)
    assert unit > 0 and unit % 2 == 1 and unit % 3 != 0
    return ReturnRecord(X=X, r=r, unit=unit, next_X=cur)


def macro_instance(X: int) -> tuple[ReturnRecord, ReturnRecord] | None:
    first = return_record(X)
    if first is None:
        return None
    second = return_record(first.next_X)
    if second is None:
        return None
    lhs = (1 << (2 * second.r + 3)) * second.unit
    rhs = pow(3, first.r + 2) * first.unit + 1
    assert lhs == rhs
    return first, second


def fraction_pair(q: Fraction) -> tuple[int, int]:
    return q.numerator, q.denominator

