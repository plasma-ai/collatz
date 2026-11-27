"""Separate finite word oracle, three uniform clauses, false shortcuts and controls."""

from fractions import Fraction
import json
from .common import (
    CYCLE5,
    CYCLE17,
    OUT,
    S,
    T,
    V,
    affine,
    anchor,
    crt_w,
    follow,
    integer_anchor_images,
    replay,
    require,
)
from itertools import product


def run():
    for d in range(1, 11):
        oracle = {}
        for p in [1, 5, 7, 10, 17]:
            table = {}
            for bits in product('EO', repeat=d):
                Q = ''.join(bits)
                q, c, _ = affine(Q)
                N = p * 3**q - c
                if N % 2:
                    table.setdefault(N, set()).add((q, Q))
            oracle[p] = table
        for bits in product('EO', repeat=d - 1):
            P = 'E' + ''.join(bits)
            a = anchor(P)
            N = a.numerator
            require(a.denominator == 2**d, 'refill_checks: a.denominator == 2 ** d')
            got = integer_anchor_images(P, list(oracle))
            for p, table in oracle.items():
                require(
                    {(h['q'], h['Q']) for h in got if h['anchor'] == p}
                    == table.get(N, set()),
                    "refill_checks: {(h['q'], h['Q']) for h in got if h['anchor'] == p} == table.get(N, set())",
                )
    print('exact decoder agrees with exhaustive word oracle through length 10')
    for ss in range(1, 20):
        hh = integer_anchor_images('EO' + V * ss, [1] + CYCLE5 + CYCLE17)
        require(
            [(z['anchor'], z['j']) for z in hh] == [(17, 0)],
            "refill_checks: [(z['anchor'], z['j']) for z in hh] == [(17, 0)]",
        )
    require(anchor('EO' + V * 18) > 1, "refill_checks: anchor('EO' + V * 18) > 1")
    require(
        0 < anchor('EO' + V * 19) < 1 and anchor('EO' + V * 19).numerator > 1,
        "refill_checks: 0 < anchor('EO' + V * 19) < 1 and anchor('EO' + V * 19).numerator > 1",
    )
    require(anchor('EO' + V * 20) < 0, "refill_checks: anchor('EO' + V * 20) < 0")
    print('complete known-cycle exclusions for refill lengths 1 through 19')
    clauses = []
    for lengths in [(20,), (19, 1), (12, 5)]:
        P = ''.join(('EO' + V * s for s in lengths))
        hs = integer_anchor_images(P, [1])
        hit = next((h for h in hs if h['j'] == 18))
        for r in [5, 15, 20, 100]:
            for Sdepth in [2, 8, 12]:
                w = crt_w(P + 'E', r, ternary_power=Sdepth, zero_direction=True)
                entry = {'b': 7 * r + 19, 'Q': hit['Q']}
                value = replay(P, r, entry, w)
                n = int(value['n'])
                require(
                    n % 3 ** (Sdepth - 1) == 0,
                    'refill_checks: n % 3 ** (Sdepth - 1) == 0',
                )
                require(
                    follow(n, 'OOE' + V * r + P) % 2 == 0,
                    "refill_checks: follow(n, 'OOE' + V * r + P) % 2 == 0",
                )
        clauses.append(
            {'lengths': list(lengths), 'P': P, 'Q': hit['Q'], 'q': hit['q'], 'j': 18}
        )
    print('three uniform clauses replayed at r=5,15,20,100 and S=2,8,12')
    rho = Fraction(2187, 2048)
    a = Fraction(17)
    delta = Fraction(0)
    for count in range(1, 6):
        delta = 3 * rho / 4 * (delta + Fraction(19, 3))
        a = 17 - delta
        require(
            a == anchor(('EO' + V) * count),
            "refill_checks: a == anchor(('EO' + V) * count)",
        )
        if count < 5:
            require(a > 0, 'refill_checks: a > 0')
    require(a < 0, 'refill_checks: a < 0')
    print(
        'all-short chain has negative companion by its fifth refill (monotone minimum)'
    )
    P = ('EO' + V) * 5
    r = 80
    w = crt_w(P + 'E', r)
    n = (2 ** (11 * r + 3) * w - 47) // 3
    x = 3 ** (7 * r + 1) * w - 17
    for ch in P:
        x = follow(x, ch)
        require(x > n, 'refill_checks: x > n')
    require(
        anchor(P) < 0 and integer_anchor_images(P, [1]) == [],
        'refill_checks: anchor(P) < 0 and integer_anchor_images(P, [1]) == []',
    )
    print(
        'five-refill actual counterexample w=',
        w,
        'at r=80: negative anchor, no singular identity, no physical descent',
    )
    P = 'EEEEE' + 'OO'
    r = 80
    w = 955
    n = (2 ** (11 * r + 3) * w - 47) // 3
    x = follow(n, 'OOE' + V * r)
    require(x > n, 'refill_checks: x > n')
    for ch in P:
        x = follow(x, ch)
        require(x > n, 'refill_checks: x > n')
    require(
        anchor(P) == Fraction(-7, 128), 'refill_checks: anchor(P) == Fraction(-7, 128)'
    )
    require(
        integer_anchor_images(P, [1]) == [],
        'refill_checks: integer_anchor_images(P, [1]) == []',
    )
    print('negative-anchor counterexample r=80,w=955,P=EEEEEOO holds')
    P = 'EO' + V * 20
    r = 15
    K = 7 * r + 1
    w = crt_w(P + 'E', r)
    wrong = 2 ** (7 * r + 18) * w - 1
    right = 2 ** (7 * r + 19) * w - 1
    pi = ''
    pp = 19 * 2**17 + 1
    while pp != 17 and len(pi) < 10000:
        pi += 'O' if pp % 2 else 'E'
        pp = S(pp)
    require(
        pp == 17
        and len(pi) == 239
        and (pi.count('O') == 140)
        and (pi.count('E') == 99),
        "refill_checks: pp == 17 and len(pi) == 239 and (pi.count('O') == 140) and (pi.count('E') == 99)",
    )
    W = 'O' * (K + 1) + pi
    bad = False
    try:
        follow(wrong, W)
    except AssertionError:
        bad = True
    require(bad, 'refill_checks: bad')
    require(
        follow(right, W)
        == follow((2 ** (11 * r + 3) * w - 47) // 3, 'OOE' + V * r + P),
        "refill_checks: follow(right, W) == follow((2 ** (11 * r + 3) * w - 47) // 3, 'OOE' + V * r + P)",
    )
    print(
        'mutated long-refill exponent fails its guard; corrected exponent meets exactly'
    )

    def orbit_cycle(x, a, c):
        seen = {}
        seq = []
        while x not in seen:
            seen[x] = len(seq)
            seq.append(x)
            x = (a * x + c) // 2 if x % 2 else x // 2
            if len(seq) > 10000:
                raise AssertionError('unresolved control')
        return set(seq[seen[x] :])

    require(
        orbit_cycle(3, 3, -1).isdisjoint(orbit_cycle(7, 3, -1)),
        'refill_checks: orbit_cycle(3, 3, -1).isdisjoint(orbit_cycle(7, 3, -1))',
    )
    require(
        orbit_cycle(3, 5, 1).isdisjoint(orbit_cycle(13, 5, 1)),
        'refill_checks: orbit_cycle(3, 5, 1).isdisjoint(orbit_cycle(13, 5, 1))',
    )
    print('both native m=3 control branches remain disjoint')
    x = follow(27291, 'OOE' + V)
    require(
        x == 32788 and T(10929) == T(x) == 16394 and (10929 < 27291),
        'refill_checks: x == 32788 and T(10929) == T(x) == 16394 and (10929 < 27291)',
    )
    print('27291 -> 32788 and later 10929 join reproduced')
    (OUT / 'clauses.json').write_text(json.dumps(clauses, indent=2) + '\n')

    return {'clauses': clauses, 'long_refill_signed_path': pi}
