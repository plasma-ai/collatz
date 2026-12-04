"""Exact bounded-minimum anchor tests; author scratch, not ordinary coverage."""

from fractions import Fraction as F
from .core import affine, compose
from .checks import require


def trace(seed, delta, limit=100000):
    seen = {}
    xs = []
    es = []
    z = seed
    while z not in seen:
        if len(xs) >= limit:
            return (None, len(xs), z)
        seen[z] = len(xs)
        xs.append(z)
        t = 3 * z + delta
        if t <= 0:
            return ((), len(xs), t)
        e = (t & -t).bit_length() - 1
        require(e >= 1, 'odd native input')
        es.append(e)
        z = t >> e
    i = seen[z]
    j = min(range(len(xs) - i), key=lambda k: xs[i + k])
    cyc = xs[i:]
    ew = es[i:]
    cyc = cyc[j:] + cyc[:j]
    ew = ew[j:] + ew[:j]
    return ((tuple(cyc), tuple(ew)), i, None)


def run():
    all37 = {}
    for delta, seeds in [(37, range(1, 38, 2)), (13, range(1, 14, 2)), (-1, (1, 3, 5))]:
        cycles = {}
        preperiods = []
        for seed in seeds:
            c, pre, last = trace(seed, delta)
            preperiods.append(pre)
            print(
                'seed',
                delta,
                seed,
                'pre',
                pre,
                'result',
                c if c is None else (c[0][0], len(c[0]), sum(c[1])),
                'last',
                last,
            )
            if c:
                cycles[c[0]] = c[1]
            require(c is not None, 'finite anchor exhaustion')
        for xs, es in cycles.items():
            print(
                'cycle',
                delta,
                xs,
                es,
                'type',
                (len(xs), sum(es)),
                'height',
                max((3 * z + delta for z in xs)),
            )
        if delta == 37:
            all37 = cycles
            require(max(preperiods) == 18, 'longest positive anchor preperiod')
        if delta == -1:
            require(cycles == {(1,): (1,), (5, 7): (1, 2)}, 'bounded signed anchors')
    require(
        all37
        == {
            (19, 47, 89): (1, 1, 4),
            (23, 53, 49): (1, 2, 3),
            (29, 31, 65): (2, 1, 3),
            (37,): (2,),
        },
        'all bounded-minimum positive anchors',
    )
    phases = sorted({z for cyc in all37 for z in cyc})
    retained = []
    for negative in (-5, -7):
        for z in phases:
            lam = F(z - 37 * negative, 208)
            beta = negative + 5 * lam
            den = lam.denominator
            for p in (2, 3):
                while den % p == 0:
                    den //= p
            if den == 1:
                retained.append((lam, beta))
    require(
        set(retained) == {(F(1), F(0)), (F(3, 2), F(1, 2)), (F(9, 8), F(5, 8))},
        'six-supported anchor rigidity',
    )
    print('six-supported recurring maps', retained)
    for h in range(1, 7):
        for q in range(1, 7):
            for state, ua, vb in [
                ((F(1), F(0)), (1, 2), (1, 2, 3)),
                ((F(3, 2), F(1, 2)), (2, 1), (2, 3, 1)),
                ((F(9, 8), F(5, 8)), (1, 2), (3, 1, 2)),
            ]:
                require(
                    compose(state, affine(ua * h))
                    == compose(affine((1, 2) * h), state),
                    'A phase map',
                )
                require(
                    compose(state, affine(vb * q))
                    == compose(affine((1, 2, 3) * q), state),
                    'B phase map',
                )
    bound = F(13 * 9**7, 64 * 8**7 - 27 * 9**7)
    require(9 < bound < 13, 'short-A bound')
    require((27 * 9 + 13) // 64 == 4 and (27 * 9 + 13) % 64 == 0, 'small ordinary cut')
    require(4 % 8 != 0 and 4 % 64 != 9, 'small cut has no next macro')
    require(F(27 * 9**8, 64 * 8**8) > 1, 'all long runs expand')
    print('ordinary cycle needs both A-run >=8 and A-run <=7; short-run bound', bound)
    print(
        'PASS exact anchor classification, phase identities and ordinary run obstruction'
    )
