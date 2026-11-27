"""Exact preperiod content split and primitive-period diagnostics for P5."""

from util.obligations import require
import itertools
import math


def data(word):
    t = o = e = 0
    for d in word:
        e = 3**d * e + 2 ** (t + d)
        t += d + 1
        o += d
    return (t, o, e)


def forms(v, u):
    a, r, ev = data(v)
    p, s, eu = data(u)
    delta = 3**s - 2**p
    return (3**r * delta, delta * ev + 2**a * eu)


def v3(n):
    r = 0
    while n % 3 == 0:
        n //= 3
        r += 1
    return r


def words(n, nonempty=False):
    return [
        w
        for k in range(int(nonempty), n + 1)
        for w in itertools.product((2, 3), repeat=k)
    ]


def run():
    """Run the declared deterministic finite checks."""
    count = 0
    for v in words(7):
        for u in words(7, True):
            A, B = forms(v, u)
            p, s, eu = data(u)
            delta = 3**s - 2**p
            g = math.gcd(A, B)
            require(
                g == 3 ** min(data(v)[1], v3(B)) * math.gcd(delta, eu),
                'g == 3 ** min(data(v)[1], v3(B)) * math.gcd(delta, eu)',
            )
            vv, uu, cancelled = (v, u, 0)
            while vv and vv[-1] == uu[-1]:
                cancelled += vv[-1]
                vv = vv[:-1]
                uu = uu[-1:] + uu[:-1]
            AA, BB = forms(vv, uu)
            require(
                (A, B) == (3**cancelled * AA, 3**cancelled * BB),
                '(A, B) == (3 ** cancelled * AA, 3 ** cancelled * BB)',
            )
            expected = cancelled + (2 if vv else 0)
            require(v3(g) == expected, 'v3(g) == expected')
            require(
                math.gcd(delta, data(uu)[2]) == math.gcd(delta, eu),
                'math.gcd(delta, data(uu)[2]) == math.gcd(delta, eu)',
            )
            count += 1
    family_rows = []
    for k in range(1, 101):
        u = (2,) + (2, 3) * (k - 1) + (2, 3) + (3, 2) * (k - 1) + (3,)
        p, s, e = data(u)
        U, V = (243**k, 128**k)
        delta = 3**s - 2**p
        g = math.gcd(delta, e)
        require((p, s) == (14 * k, 10 * k), '(p, s) == (14 * k, 10 * k)')
        require(g == (U - V) // 115, 'g == (U - V) // 115')
        require(
            (delta // g, e // g) == (115 * (U + V), 4 * (51 * U + 43 * V)),
            '(delta // g, e // g) == (115 * (U + V), 4 * (51 * U + 43 * V))',
        )
        cyclic = u + u[:1]
        require(
            sum((cyclic[i : i + 2] == (2, 2) for i in range(len(u)))) == 1,
            'sum((cyclic[i:i + 2] == (2, 2) for i in range(len(u)))) == 1',
        )
        require(
            sum((cyclic[i : i + 2] == (3, 3) for i in range(len(u)))) == 1,
            'sum((cyclic[i:i + 2] == (3, 3) for i in range(len(u)))) == 1',
        )
        if k in (1, 2, 3, 4, 8, 16, 32, 64, 100):
            family_rows.append(
                {
                    'k': k,
                    'period_time': p,
                    'g_bits': g.bit_length(),
                    'primitive_height_bits': ((delta + e) // g).bit_length(),
                    'raw_height_bits': (delta + e).bit_length(),
                }
            )
    return {'preperiod_pairs_checked': count, 'explicit_family_through_k': 100}
