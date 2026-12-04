"""Finite two-length affine compiler with native prefix and phase-cap filters."""

import itertools
from fractions import Fraction as F

from .checks import require
from .words import affine


def words(p, k):
    for js in itertools.combinations(range(p), k):
        ss = set(js)
        w = "".join(("1" if j in ss else "0" for j in range(p)))
        S = sum((3 ** (k - 1 - i) * 2**j for i, j in enumerate(js)))
        yield (S, w)


def residue(w):
    A = 3 ** w.count("1")
    Q = 2 ** len(w)
    _, b, _ = affine(w)
    S = int(Q * b)
    return (Q - S) * pow(A, -1, 2 * Q) % (2 * Q)


def test(n, e0, e1):
    u = "1101" * n
    a0, b0, ph = affine(u)
    A = 3 ** (3 * n)
    C = int(b0 * 2 ** len(u))
    L0 = len(u) + e0
    L1 = len(u) + e1
    Q0 = 2**L0
    Q1 = 2**L1
    require(Q1 > Q0, "Q1 > Q0")
    table = {S: w for S, w in words(L1, 3 * n)}
    rhs = {}
    for S, w in table.items():
        key = (A - Q0) * S % C
        rhs.setdefault(key, []).append((S, w))
    modulus0 = 2 ** len(u)
    r0 = residue(u) % modulus0
    source_a, source_b = ph[4 * (n - 1) + 2]
    out = []
    dyadic = 0
    native = 0
    for S0, w0 in words(L0, 3 * n):
        key = -(Q1 - A) * S0 % C
        for S1, w1 in rhs.get(key, []):
            b = F(S1 - S0, Q1 - Q0)
            a = (S0 - (Q0 - A) * b) / C
            if a <= 0:
                continue
            if a.denominator & a.denominator - 1:
                continue
            if b.denominator & b.denominator - 1:
                continue
            dyadic += 1
            require(C * a + (Q0 - A) * b == S0, "C * a + (Q0 - A) * b == S0")
            require(C * a + (Q1 - A) * b == S1, "C * a + (Q1 - A) * b == S1")
            if (a * modulus0).denominator != 1 or (a * r0 + b).denominator != 1:
                continue
            native += 1
            threshold = F(0)
            if a * r0 + b <= 0:
                continue
            ok = True
            for w in (w0, w1):
                _, _, target = affine(w)
                for aa, bb in target:
                    slope = source_a - aa * a
                    intercept = source_b - aa * b - bb
                    if slope < 0 or (slope == 0 and intercept <= 0):
                        ok = False
                        break
                    if slope > 0:
                        threshold = max(threshold, -intercept / slope)
                if not ok:
                    break
            if ok:
                out.append(
                    {
                        "a": str(a),
                        "b": str(b),
                        "u": u,
                        "tails": [e0, e1],
                        "v0": w0,
                        "v1": w1,
                        "S0": S0,
                        "S1": S1,
                        "source_residue": r0,
                        "source_modulus": modulus0,
                        "cap_threshold": str(threshold),
                    }
                )
    return {
        "n": n,
        "tails": [e0, e1],
        "dyadic": dyadic,
        "native_on_prefix": native,
        "strict_caps": out,
    }
