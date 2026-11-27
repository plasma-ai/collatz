"""Complete fixed-coset boundary searches, using exact integers/Fractions.

From the repository root:
uv run --no-sync python -O wiki/theory/g0_cycles/L9052_finite_boundary_coset/evidence/main.py

Seven complete finite domains; no external inputs, outputs or convergence premise.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import gcd

from tools import Checker, evidence_parser


def require(ok, message):
    if not ok:
        raise ArithmeticError(message)


def numerator(w, m=3):
    n = a = 0
    for e in w:
        n, a = m * n + 2**a, a + e
    return n


def conductor(w, m=3):
    return 2**sum(w) - m**len(w)


def affine(w):
    return F(3**len(w), 2**sum(w)), F(numerator(w), 2**sum(w))


def compose(f, g):
    return f[0] * g[0], f[0] * g[1] + f[1]


def state(p, st):
    s, u = st
    z = F(p) * F(2)**u * F(3)**(-s)
    return z, 1-z


@lru_cache(None)
def first_return(p, r, s, u, cap):
    x = 1 - 2 * state(p, (s, u))[0] * (1 - F(2, 3)**r)
    w = []
    for _ in range(cap + 1):
        if x == 1:
            return tuple(w)
        if len(w) == cap or (x.denominator == 1 and x < 0):
            return None
        z = 3*x + 1
        if not z:
            return None
        v = abs(z.numerator)
        e = (v & -v).bit_length() - 1
        if z.denominator % 2 == 0 or e < 1:
            return None
        x = z / 2**e
        w.append(e)
    raise ArithmeticError('bounded loop exhausted incorrectly')


def solve(runs, p):
    require(p > 0 and gcd(p, 6) == 1, 'positive multiplier coprime to six')
    require(bool(runs) and all(r >= 1 and n >= 1 for r, n in runs), 'nonconstant binary blocks')
    w = sum(((1,)*r + (2,)*n for r, n in runs), ())
    cap = len(w)
    initial = [(s, u) for s in range(1-runs[0][0], runs[-1][1]+1) for u in (0, 1)]
    loops = []
    for start in initial:
        st, pieces, used = start, [], 0
        for i, (r, n) in enumerate(runs):
            s, u = st
            if not 1-r <= s <= runs[i-1][1]:
                break
            x = first_return(p, r, s, u, cap)
            if x is None:
                break
            k, a = len(x), sum(x)
            j = u - 2*s + 2*k - a - r
            up = j % 2
            sp = (up-j)//2
            h = k-r-s+sp
            if n < h:
                break
            y = x + (2,)*(n-h)
            if used + len(y) > cap:
                break
            dest = sp, up
            require((len(y)-r-n, sum(y)-r-2*n) == (s-sp, u-up), 'both count changes')
            require(compose(affine(y), state(p, st)) == compose(state(p, dest), affine((1,)*r+(2,)*n)), 'both edge coefficients')
            pieces.append(y)
            used += len(y)
            st = dest
        else:
            if st == start:
                target = sum(pieces, ())
                require((len(target), sum(target)) == (cap, sum(w)), 'complete counts')
                lam, mu = state(p, start)
                require(numerator(target) == lam*numerator(w) + mu*conductor(w), 'complete numerator identity')
                loops.append((start, target))
    return w, len(initial), loops


def root(w):
    for k in range(1, len(w)+1):
        if len(w) % k == 0 and w[:k]*(len(w)//k) == w:
            return w[:k]
    raise ArithmeticError('primitive root missing')


def rank(w):
    w = root(w)
    return sum(w)-len(w), sum(e > 1 for e in w)


def rotations(w, g):
    d, initial = conductor(w), numerator(w)
    n = initial
    for e in w:
        require(gcd(n, d) == g, 'rotation gcd')
        n, rem = divmod(3*n+d, 2**e)
        require(rem == 0 and n % 2, 'rotation numerator')
    require(n == initial, 'rotation closure')


def check_searches():
    hard = [(1,15),(22,53),(2,15),(4,14),(3,13)]
    cases = (
        ([(1,17),(14,20)], 614269, 42, 0, 0),
        ([(1,17),(14,20)], 93997, 42, 1, 1),
        (hard, 4338091, 28, 0, 0),
        ([(4,14),(1,15),(5,12),(3,12),(2,15),(30,60)], 4338091, 128, 1, 1),
        ([(1,15),(2,15),(3,13),(22,53),(21,53)], 4338091, 108, 1, 1),
        ([(1,1)], 1, 4, 1, 0),
        (hard, 1, 28, 1, 0),
    )
    for runs, p, count, expected, strict in cases:
        w, states, loops = solve(runs, p)
        require((states, len(loops), sum(max(t)>2 for _, t in loops)) == (count, expected, strict), 'complete declared search result')
        require(root(w) == w, 'test source primitive')
        offset = 0
        for i, (r, n) in enumerate(runs):
            v = w[offset:]+w[:offset]
            z = numerator(v)-conductor(v)
            exponent = 0
            while z % 3 == 0:
                z //= 3
                exponent += 1
            require(exponent == runs[i-1][1], 'exact source denominator bound')
            offset += r+n
        for st, t in loops:
            d, nw, nt = conductor(w), numerator(w), numerator(t)
            if d <= 0:
                continue
            g, gt = gcd(nw, d), gcd(nt, d)
            require(gt == g*gcd(p, d//g), 'full gcd factor')
            rotations(w, g)
            rotations(t, gt)
            if max(t) > 2:
                require(rank(t) < rank(w), 'strict original primitive rank')
            for m in (2,3):
                ww, tt = w*m, t*m
                q, rem = divmod(conductor(ww), d)
                require(rem == 0 and numerator(ww) == q*nw and numerator(tt) == q*nt, 'complete repeat multiplier')
                require(gcd(numerator(tt), conductor(ww)) == q*gt, 'full repeated gcd')
                if max(t) > 2:
                    require(rank(tt) < rank(ww), 'repeated primitive rank')


def native(start, w, multiplier=3, forcing=1):
    x = start
    for e in w:
        x, rem = divmod(multiplier*x+forcing, 2**e)
        require(rem == 0 and x % 2, 'native exact valuation')
    require(x == start, 'native closure')


def check_controls():
    for x, w in ((1,(1,)), (5,(1,2)), (17,(1,1,1,2,1,1,4))):
        native(x, w, forcing=-1)
        native(-x, w)
    native(13, (1,1,5), multiplier=5)
    native(17, (1,3,3), multiplier=5)
    native(1, (2,))
    native(1, (2,2))
    require(numerator((2,2)) == conductor((2,2)) == 7, 'excluded boundary')
    for s in (-3,0,12):
        for u in range(2,9):
            require(compose(affine((2,)), state(614269,(s,u))) == state(614269,(s-1,u-2)), 'leading-two boundary normalization')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    for label, run in (
        ('seven exhaustive normalized searches and complete certificates', check_searches),
        ('boundary normalization and native controls', check_controls),
    ):
        try:
            run()
        except Exception as exc:
            checker.check(label, False, repr(exc))
        else:
            checker.check(label, True)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
