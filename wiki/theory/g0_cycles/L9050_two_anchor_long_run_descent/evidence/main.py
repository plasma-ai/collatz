"""Exact certificates and finite composition tests for the two-anchor descent.

From the repository root:
uv run --no-sync python -O wiki/theory/g0_cycles/L9050_two_anchor_long_run_descent/evidence/main.py

Python integers/Fractions, tools.Checker; a few seconds, no external inputs.
The proof supplies unbounded composition; the finite grid does not prove coverage.
"""
from fractions import Fraction as F
from itertools import product
from math import gcd

from tools import Checker, evidence_parser

V = (2, 1, 1, 3, 1, 2, 2, 1, 1, 2, 2, 1, 3, 1, 1, 4)
W = (1, 1, 2, 1, 1, 1, 1, 1, 1, 1, 1, 2)
ALPHA, SCALE = 614269, 16384


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def numerator(w, multiplier=3):
    n = a = 0
    for e in w:
        n, a = multiplier * n + 2**a, a + e
    return n


def conductor(w, multiplier=3):
    return 2**sum(w) - multiplier**len(w)


def affine(w, multiplier=3):
    return F(multiplier**len(w), 2**sum(w)), F(numerator(w, multiplier), 2**sum(w))


def compose(f, g):
    return f[0] * g[0], f[0] * g[1] + f[1]


def root(w):
    for k in range(1, len(w) + 1):
        if len(w) % k == 0 and w[:k] * (len(w) // k) == w:
            return w[:k]
    raise ArithmeticError('missing primitive root')


def rank(w):
    w = root(w)
    return sum(w) - len(w), sum(e > 1 for e in w)


def target(r, n):
    return (1,) * (r - 14) + V + (2,) * (n - 14) + W


def check_cores():
    require((len(V), sum(V), numerator(V)) == (16, 28, 300425335), 'V data')
    require((len(W), sum(W), numerator(W)) == (12, 14, 680713), 'W data')
    a = F(ALPHA, SCALE), F(ALPHA, SCALE) - 1
    b = F(ALPHA, 531441), 1 - F(ALPHA, 531441)
    require(compose(affine(W), b) == a, 'B to A coefficients')
    require(compose(affine(V), a) == compose(b, affine((1,) * 14 + (2,) * 14)), 'A to B coefficients')
    require(compose(a, affine((1,))) == compose(affine((1,)), a), 'A commutation')
    require(compose(b, affine((2,))) == compose(affine((2,)), b), 'B commutation')
    require(sum(e > 1 for e in V + W) == 10, 'four saved blocks')


def check_rotations(w, d, g):
    n = numerator(w)
    for e in w:
        require(gcd(n, d) == g, 'full gcd at rotation')
        z, rem = divmod(3 * n + d, 2**e)
        require(rem == 0 and z % 2 == 1, 'exact rotation numerator')
        n = z
    require(n == numerator(w), 'complete numerator closure')


def check_compositions():
    blocks = list(product((14, 15, 20, 31), repeat=2))
    words = [(z,) for z in blocks] + list(product(blocks, repeat=2))
    words.append(((14, 21), (15, 22)))
    require(len(words) == 273, 'declared grid')
    for pairs in words:
        w = sum(((1,) * r + (2,) * n for r, n in pairs), ())
        t = sum((target(r, n) for r, n in pairs), ())
        nw, nt, d = numerator(w), numerator(t), conductor(w)
        require((len(w), sum(w)) == (len(t), sum(t)), 'same cell')
        require(SCALE * nt == ALPHA * nw + (ALPHA - SCALE) * d, 'complete identity')
        require(sum(e > 1 for e in w) - sum(e > 1 for e in t) == 4 * len(pairs), 'block charge')
        if d <= 0:
            continue
        g, gt = gcd(nw, d), gcd(nt, d)
        require(gt == g * gcd(ALPHA, d // g), 'exact rational gcd factor')
        check_rotations(w, d, g)
        check_rotations(t, d, gt)
        require(rank(t) < rank(w), 'primitive rank')
        for m in (2, 3):
            ww, tt = w * m, t * m
            dd = conductor(ww)
            q, rem = divmod(dd, d)
            require(rem == 0 and numerator(ww) == q * nw and numerator(tt) == q * nt, 'repetition transport')
            require(gcd(numerator(tt), dd) == q * gt, 'original repeated gcd')
            require(rank(tt) < rank(ww), 'original repeated primitive rank')


def native(start, w, multiplier=3, forcing=1):
    x = start
    for e in w:
        z, rem = divmod(multiplier * x + forcing, 2**e)
        require(rem == 0 and z % 2, 'native exact valuation')
        x = z
    require(x == start, 'native closure')


def check_controls():
    native(1, (2,))
    native(1, (2, 2))
    native(1, (1,), forcing=-1)
    native(5, (1, 2), forcing=-1)
    native(17, (1, 1, 1, 2, 1, 1, 4), forcing=-1)
    native(-1, (1,))
    native(-5, (1, 2))
    native(-17, (1, 1, 1, 2, 1, 1, 4))
    native(13, (1, 1, 5), multiplier=5)
    native(17, (1, 3, 3), multiplier=5)
    w = (1,) * 14 + (2,) * 20
    t = target(14, 20)
    require(SCALE * numerator(t, 5) != ALPHA * numerator(w, 5) + (ALPHA - SCALE) * conductor(w, 5), 'multiplier-five identity fails')
    require(conductor((2, 2)) == numerator((2, 2)) == 7, 'excluded boundary 22')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    for name, run in (('exact universal core certificates', check_cores),
                      ('273 compositions, full rotations, repeats and ranks', check_compositions),
                      ('native controls and excluded boundary', check_controls)):
        try:
            run()
        except Exception as exc:
            checker.check(name, False, repr(exc))
        else:
            checker.check(name, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
