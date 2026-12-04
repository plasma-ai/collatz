"""Affine words, unique numerator peeling and exact native traces."""

from fractions import Fraction as F
from itertools import combinations
from math import gcd
from .checks import require

A = (1, 2)
B = (1, 2, 3)
H = (F(9213, 9928), F(4201, 9928))
GP = (F(3071, 19856), F(8571, 19856))
GM = (F(6142, 3723), F(-503, 3723))
T = (1, 1, 2, 1, 2, 1, 2, 2, 1, 2, 1, 2)
U = (
    1,
    1,
    2,
    1,
    2,
    4,
    2,
    1,
    2,
    1,
    2,
    1,
    2,
    1,
    1,
    2,
    1,
    1,
    1,
    4,
    2,
    3,
    4,
    1,
    3,
    2,
    1,
    2,
    1,
    2,
    1,
    1,
    2,
    3,
    2,
    2,
    1,
    2,
    1,
    2,
)
W = (2, 1, 2, 2, 4, 2, 3, 1, 1, 1, 1, 3, 5, 1, 1, 1, 2, 3, 1, 1, 4, 1, 3, 3, 1, 3)
Z = (
    2,
    1,
    2,
    2,
    4,
    2,
    3,
    1,
    1,
    1,
    1,
    3,
    5,
    1,
    1,
    1,
    2,
    3,
    1,
    1,
    4,
    1,
    3,
    1,
    1,
    1,
    1,
    1,
    2,
    1,
    1,
    1,
    1,
    1,
    1,
    1,
    2,
    1,
    4,
    2,
    3,
    4,
    1,
    2,
)
J = (2, 2, 2, 1, 1, 3, 2, 2, 3, 1, 1, 3, 2, 1, 1, 3, 4, 4, 1, 3, 1, 3)


def source(word):
    return sum((A if c == 'A' else B for c in word), ())


def state_str(state):
    return [str(c) for c in state]


def comps(total, length):
    for cuts in combinations(range(1, total), length - 1):
        xs = (0,) + cuts + (total,)
        yield tuple((xs[i + 1] - xs[i] for i in range(length)))


def affine(word, base=3):
    a, b = (F(1), F(0))
    for e in word:
        a, b = (base * a / 2**e, (base * b + 1) / 2**e)
    return (a, b)


def compose(first, second):
    a, b = first
    c, d = second
    return (c * a, c * b + d)


def fixed(word):
    a, b = affine(word)
    return b / (1 - a)


def prods(word, state=(F(1), F(0))):
    a, b = state
    out = []
    for e in word:
        a, b = (3 * a, 3 * b + 1)
        out.append((a, b))
        a, b = (a / 2**e, b / 2**e)
    return out


def eval_at(state, x):
    return state[0] * x + state[1]


def rational_cycle(word):
    x = fixed(word)
    out = []
    for e in word:
        out.append(x)
        x = (3 * x + 1) / 2**e
    require(x == out[0], 'x == out[0]')
    return (out, max((3 * x + 1 for x in out)))


def class_witness():
    s = (1, 1, 2, 3, 1, 1, 2, 4)
    n, E = (len(s), sum(s))
    D = 2**E - 3**n
    t = tuple((((j + 1) * E + n - 1) // n - (j * E + n - 1) // n for j in range(n)))
    xs, ms = rational_cycle(s)
    xt, mt = rational_cycle(t)
    Ns = int(xs[0] * D)
    Nt = int(xt[0] * D)
    d = gcd(Ns, D)
    H = (F(Nt, Ns), F(0))
    require(
        compose(H, affine(t)) == compose(affine(s), H),
        'compose(H, affine(t)) == compose(affine(s), H)',
    )
    require(mt < ms, 'mt < ms')
    gamma = H[0].denominator
    return dict(
        s=s,
        t=t,
        D=D,
        Ns=Ns,
        Nt=Nt,
        g=d,
        H=state_str(H),
        gamma=gamma,
        gamma_gcd_D=gcd(gamma, D),
        source_max=str(ms),
        target_max=str(mt),
    )


def inverse(pair):
    a, b = pair
    return (1 / a, -b / a)


def orbit(z):
    seen = {}
    xs = []
    es = []
    while z not in seen:
        require(len(xs) < 10000, 'len(xs) < 10000')
        seen[z] = len(xs)
        xs.append(z)
        p = 3 * z + 1
        a = (p.numerator & -p.numerator).bit_length() - 1
        require(a > 0, 'a > 0')
        es.append(a)
        z = p / 2**a
    i = seen[z]
    return (tuple(es[:i]), tuple(es[i:]), z)


def val(q, p):
    a, b = (q.numerator, q.denominator)
    n = 0
    while a % p == 0:
        a //= p
        n += 1
    while b % p == 0:
        b //= p
        n -= 1
    return n


def decode(N, n, E):
    if n < 1 or E < n or N.denominator != 1 or (N <= 0) or (N.numerator % 2 == 0):
        return None
    N = int(N)
    out = []
    for r in range(n - 1, 0, -1):
        d = N - 3**r
        if d <= 0:
            return None
        a = (d & -d).bit_length() - 1
        if a < 1:
            return None
        out.append(a)
        N = d >> a
    if N != 1 or sum(out) >= E:
        return None
    out.append(E - sum(out))
    return tuple(out)


def bridge(hin, hout, source):
    ratio = hout[0] / hin[0]
    v2, v3 = (val(ratio, 2), val(ratio, 3))
    require(ratio == F(2) ** v2 * F(3) ** v3, 'ratio == F(2) ** v2 * F(3) ** v3')
    n = len(source) + v3
    E = sum(source) - v2
    if n < 1 or E < n:
        return None
    targetmap = compose(compose(inverse(hin), affine(source)), hout)
    require(
        targetmap[0] == F(3) ** n / F(2) ** E, 'targetmap[0] == F(3) ** n / F(2) ** E'
    )
    word = decode(targetmap[1] * 2**E, n, E)
    if word is not None:
        require(
            compose(hin, affine(word)) == compose(affine(source), hout),
            'compose(hin, affine(word)) == compose(affine(source), hout)',
        )
    return word
