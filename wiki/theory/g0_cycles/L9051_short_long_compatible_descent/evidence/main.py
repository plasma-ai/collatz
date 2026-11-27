"""Exact evidence for the compatible short/long three-state supplier.

From the repository root:
uv run --no-sync python -O wiki/theory/g0_cycles/L9051_short_long_compatible_descent/evidence/main.py

Python integers/Fractions, tools.Checker; a few seconds, no external inputs.
The finite tests supplement the unbounded algebra and award no review tier.
"""
from fractions import Fraction as F
from itertools import product
from math import gcd

from tools import Checker, evidence_parser

P = 4338091
W = tuple(map(int, '1112121123124'))
V = tuple(map(int, '44112411121311111111114111122121121112311212111113111422431154'))
ROWS = (
    (1, 13, 13, 15, '1212232213411114'),
    (2, 13, 13, 15, '11351111222312114'),
    (3, 13, 13, 13, '1111235111231123'),
    (21, 13, 13, 53, '11121211231274112411121311111111114111122121121112311212111113111422431154'),
    (2, 12, 13, 15, '1631111222312114'),
    (3, 12, 12, 12, '121123321312131'),
    (4, 12, 14, 14, '1222215221123141'),
    (4, 13, 14, 14, '11142113141123141'),
    (5, 13, 12, 12, '111222111211513211'),
    (1, 14, 13, 15, '11111122333411114'),
    (2, 14, 13, 15, '131131111142312114'),
)
EDGES = {(r, s): (sp, h, tuple(map(int, text))) for r, s, sp, h, text in ROWS}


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


def state(s):
    return F(P, 3**s), 1 - F(P, 3**s)


def edge(r, s):
    if r >= 22 and s == 13:
        return 13, 53, W + (1,) * (r - 22) + V
    return EDGES.get((r, s))


def root(w):
    for k in range(1, len(w) + 1):
        if len(w) % k == 0 and w[:k] * (len(w) // k) == w:
            return w[:k]
    raise ArithmeticError('primitive root missing')


def rank(w):
    w = root(w)
    return sum(w) - len(w), sum(e > 1 for e in w)


def check_cores():
    require(len(EDGES) == 11, 'eleven deterministic finite edges')
    for (r, s), (sp, h, x) in EDGES.items():
        require(len(x) == r + h + s - sp and sum(x) == r + 2 * h, 'edge count changes')
        require(min(x) > 0 and max(x) > 2, 'literal nonbinary core')
        require(numerator(x) - conductor(x) == 2 * P * 3**(h - sp) * (3**r - 2**r), 'edge integer certificate')
        require(compose(affine(x), state(s)) == compose(state(sp), affine((1,) * r + (2,) * h)), 'both finite edge coefficients')
    require((len(W), sum(W), numerator(W)) == (13, 22, 2887555), 'W certificate')
    require((len(V), sum(V), numerator(V)) == (62, 106, 81511053356965409635955016525091), 'V certificate')
    a = F(P, 2**22), F(P, 2**22) - 1
    require(compose(affine(W), state(13)) == a, 'B to A')
    require(compose(affine(V), a) == compose(state(13), affine((1,) * 22 + (2,) * 53)), 'A to B')
    require(compose(a, affine((1,))) == compose(affine((1,)), a), 'free one-run')
    for s in (12, 13, 14):
        require(compose(state(s), affine((2,))) == compose(affine((2,)), state(s)), 'free two-run')
    require(sum(e > 1 for e in V + W) == 29, 'long saving twenty-four')


def rotations(w, d, g):
    n = numerator(w)
    for e in w:
        require(gcd(n, d) == g, 'full rotation gcd')
        n, rem = divmod(3 * n + d, 2**e)
        require(rem == 0 and n % 2 == 1, 'literal rotation numerator')
    require(n == numerator(w), 'rotation closure')


def check_word(w, t, s):
    nw, nt, d = numerator(w), numerator(t), conductor(w)
    require((len(w), sum(w)) == (len(t), sum(t)), 'closed original counts')
    require(3**s * nt == P * nw + (3**s - P) * d, 'complete closing divisor identity')
    require(sum(e > 1 for e in t) < sum(e > 1 for e in w), 'strict presented block charge')
    if d <= 0:
        return
    g, gt = gcd(nw, d), gcd(nt, d)
    require(gt == g * gcd(P, d // g), 'exact full gcd factor')
    rotations(w, d, g)
    rotations(t, d, gt)
    require(rank(t) < rank(w), 'original primitive rank')
    for m in (2, 3):
        ww, tt = w * m, t * m
        dd = conductor(ww)
        q, rem = divmod(dd, d)
        require(rem == 0 and numerator(ww) == q * nw and numerator(tt) == q * nt, 'repeated numerator transport')
        require(gcd(numerator(tt), dd) == q * gt, 'complete repeated gcd')
        require(rank(tt) < rank(ww), 'repeated original primitive rank')


def check_compositions():
    alphabet = (1, 2, 3, 4, 5, 21, 22, 30)
    lists = [rs for m in (1, 2, 3) for rs in product(alphabet, repeat=m)]
    require(len(lists) == 584, 'declared grid')
    lists += [(1, 2, 3, 22, 21), (4, 1, 5, 3, 2, 30), (5, 3, 3, 2, 21), (1000,)]
    accepted = 0
    for rs in lists:
        for initial in (12, 13, 14):
            s = initial
            w = t = ()
            for j, r in enumerate(rs):
                z = edge(r, s)
                if z is None:
                    break
                sp, h, x = z
                n = max(h + 20 + j, 2 * r)
                w += (1,) * r + (2,) * n
                t += x + (2,) * (n - h)
                s = sp
            else:
                if s == initial:
                    check_word(w, t, initial)
                    accepted += 1
    require(accepted > 300, 'nonempty full composition domain')


def check_failure():
    x = 1 - 2 * F(P, 3**13) * (1 - F(2, 3)**4)
    core = EDGES[4, 13][2]
    for e in core:
        require(x != 1, 'first return occurs only at core end')
        z = 3 * x + 1
        a = abs(z.numerator)
        require(z.denominator % 2 == 1 and (a & -a).bit_length() - 1 == e, 'actual virtual valuation')
        x = z / 2**e
    require(x == 1 and len(core) == 17 and sum(core) == 32, 'r4 first return and two extra divisions')


def native(start, w, multiplier=3, forcing=1):
    x = start
    for e in w:
        x, rem = divmod(multiplier * x + forcing, 2**e)
        require(rem == 0 and x % 2, 'native exact valuation')
    require(x == start, 'native cycle closure')


def check_controls():
    native(1, (2,))
    native(1, (2, 2))
    for x, w in ((1, (1,)), (5, (1, 2)), (17, (1, 1, 1, 2, 1, 1, 4))):
        native(x, w, forcing=-1)
        native(-x, w)
    native(13, (1, 1, 5), multiplier=5)
    native(17, (1, 3, 3), multiplier=5)
    r, n = 2, 20
    sp, h, x = EDGES[r, 13]
    w, t = (1,) * r + (2,) * n, x + (2,) * (n - h)
    require(sp == 13 and 3**13 * numerator(t, 5) != P * numerator(w, 5) + (3**13 - P) * conductor(w, 5), 'multiplier-five identity fails')
    require(conductor((2, 2)) == numerator((2, 2)) == 7, 'excluded all-two boundary')


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    for label, run in (
        ('eleven finite and two universal core identities', check_cores),
        ('closed compositions, full gcds, rotations and primitive ranks', check_compositions),
        ('fixed-map failure and state-change repair counts', check_failure),
        ('native signed and multiplier-five controls', check_controls),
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
