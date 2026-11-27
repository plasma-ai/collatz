"""Separate inverse-tree and forward-orbit oracles and eighteen complete two-run tests."""

from fractions import Fraction
import json
from .common import OUT, T, V, affine, anchor, crt_w, follow, require
from .dyadic import B, unit_interval_images
from .two_runs import run_suppliers
from itertools import product


def run():
    roots = states = 0
    for d in range(1, 9):
        for bits in product('EO', repeat=d - 1):
            P = 'E' + ''.join(bits)
            roots += 1
            stack = [(anchor(P), '')]
            expected = {0: set(), 1: set()}
            while stack:
                a, U = stack.pop()
                states += 1
                L = len(U)
                if L >= d:
                    continue
                if 0 < a < 2:
                    band = a.numerator // a.denominator
                    if band in expected:
                        expected[band].add((d - L, a.numerator, U.count('O'), U[::-1]))
                for ch, v in [('E', 2 * a), ('O', (2 * a + 1) / 3)]:
                    den = v.denominator
                    if den & den - 1 == 0:
                        stack.append((v, U + ch))
            for band in [0, 1]:
                got = {
                    (h['b'], h['p'], h['q'], h['Q'])
                    for h in unit_interval_images(P, band)
                }
                require(got == expected[band], 'compound_checks: got == expected[band]')
    print('band decoder independent oracle:', roots, 'roots,', states, 'inverse states')
    comparisons = 0
    for n in [16, 32, 80, 128]:
        reachable = set()
        for h in range(1, n, 2):
            x = h
            run = 0
            previous = 'E'
            while True:
                ch = 'O' if x % 2 else 'E'
                if ch == 'O' and previous == 'E':
                    run += 1
                if run > 2:
                    break
                x = T(x)
                reachable.add(x)
                previous = ch
        for y in range(n, 1001):
            found = bool(run_suppliers(n, y)['hits'])
            require(
                found == (y in reachable), 'compound_checks: found == (y in reachable)'
            )
            comparisons += 1
    print('two-run backward search agrees with forward oracle:', comparisons, 'pairs')
    for ell in range(13):
        for bits in product('EO', repeat=ell):
            W = ''.join(bits)
            k, c, L = affine(W)
            require(c >= 3**k - 2**L, 'compound_checks: c >= 3 ** k - 2 ** L')
    print('affine carry inequality checked on every word through length 12')
    A = 3**36
    D = 2**57
    C = 70 * 3**35 - 17 * D
    d = A - D
    alpha = Fraction(C, d)
    beta = alpha - 17
    lam = Fraction(A, D)
    rho = Fraction(2187, 2048)
    require(
        10 - 3 * alpha < 0 and beta > 0 and (lam > 1),
        'compound_checks: 10 - 3 * alpha < 0 and beta > 0 and (lam > 1)',
    )
    require(
        Fraction(9, 8) * rho**75 < beta < Fraction(9, 8) * rho**76,
        'compound_checks: Fraction(9, 8) * rho ** 75 < beta < Fraction(9, 8) * rho ** 76',
    )
    for q in range(1, 21):
        aq = alpha - beta * lam**q
        ay = (3 * aq - 2) / 8
        require(
            ay == anchor(B * q + 'EOE'), "compound_checks: ay == anchor(B * q + 'EOE')"
        )
        if q <= 2:
            require(ay > 1, 'compound_checks: ay > 1')
        if q >= 3:
            require(ay < 0, 'compound_checks: ay < 0')
        if ay <= 0:
            require(
                3 * lam**q / 8 / (1 - ay) > 1 / beta,
                'compound_checks: 3 * lam ** q / 8 / (1 - ay) > 1 / beta',
            )
    print('unbounded-run normal form and exact r=76 threshold checked')
    instances = []
    for r in [15, 76]:
        for q in [1, 2, 5]:
            P = B * q + 'EOE'
            for Sdepth in [2, 8, 12]:
                w = crt_w(P, r, ternary_power=Sdepth, zero_direction=True)
                n = (2 ** (11 * r + 3) * w - 47) // 3
                z = 3 ** (7 * r + 1) * w - 17
                require(
                    follow(n, 'OOE' + V * r) == z and n % 3 ** (Sdepth - 1) == 0,
                    "compound_checks: follow(n, 'OOE' + V * r) == z and n % 3 ** (Sdepth - 1) == 0",
                )
                M = d * z + C
                require(
                    M > 0 and (M & -M).bit_length() - 1 == 57 * q + 2,
                    'compound_checks: M > 0 and (M & -M).bit_length() - 1 == 57 * q + 2',
                )
                x = z
                for ch in P:
                    x = follow(x, ch)
                    require(x > n, 'compound_checks: x > n')
                result = run_suppliers(n, x)
                require(not result['hits'], "compound_checks: not result['hits']")
                require(
                    result['max_odd_seen'] < 7 * r + 1 + 36 * q + 1,
                    "compound_checks: result['max_odd_seen'] < 7 * r + 1 + 36 * q + 1",
                )
                instances.append(
                    {
                        'r': r,
                        'q': q,
                        'S': Sdepth,
                        'w': str(w),
                        'n': str(n),
                        'y': str(x),
                        'two_run_cases': result['cases'],
                        'max_odd': result['max_odd_seen'],
                    }
                )
    print('18 actual source guards and complete two-run noncoverage replayed')
    for u in [0, 1, 2, 100]:
        m = 32 * u + 8
        t = 27 * u + 7
        n = 2 * m - 1
        upper = 3 * m - 1
        h = 2 * t - 1
        require(t < m and 0 < h < n, 'compound_checks: t < m and 0 < h < n')
        require(
            follow(upper, 'OOOEE') == 3 * t - 1 == T(h),
            "compound_checks: follow(upper, 'OOOEE') == 3 * t - 1 == T(h)",
        )
        require(
            follow(n, 'OOOOEE') == T(h), "compound_checks: follow(n, 'OOOOEE') == T(h)"
        )
    for u in [0, 1, 2, 100]:
        n = 96 * u + 69
        h = n // 3
        require(
            0 < h < n and follow(n, 'OEEEO') == follow(h, 'OOOEE'),
            "compound_checks: 0 < h < n and follow(n, 'OEEEO') == follow(h, 'OOOEE')",
        )
    for x in range(1, 3000):
        if x % 3:
            require(T(x) % 3, 'compound_checks: T(x) % 3')
        if x % 2:
            require(T(x) % 3 == 2, 'compound_checks: T(x) % 3 == 2')
    require(273 % 3 == 0, 'compound_checks: 273 % 3 == 0')
    print('original first test, homogeneous identity, and modulo-3 invariant checked')

    def cycle(x, a, c):
        seen = {}
        xs = []
        while x not in seen:
            seen[x] = len(xs)
            xs.append(x)
            x = (a * x + c) // 2 if x % 2 else x // 2
        return set(xs[seen[x] :])

    require(
        cycle(3, 3, -1).isdisjoint(cycle(7, 3, -1)),
        'compound_checks: cycle(3, 3, -1).isdisjoint(cycle(7, 3, -1))',
    )
    require(
        cycle(3, 5, 1).isdisjoint(cycle(13, 5, 1)),
        'compound_checks: cycle(3, 5, 1).isdisjoint(cycle(13, 5, 1))',
    )
    print('both disjoint native control pairs retained')
    (OUT / 'checks.json').write_text(
        json.dumps(
            {
                'band_roots': roots,
                'band_states': states,
                'supplier_comparisons': comparisons,
                'instances': instances,
            },
            indent=2,
        )
        + '\n'
    )

    require(len(instances) == 18, 'eighteen actual residual instances')
    first = instances[0]
    require(first['w'] == '2009236638047708855', 'displayed counterinstance w')
    require(
        first['n']
        == '250581558296914367366284232263860340259817320288223214103093184211611',
        'displayed counterinstance n',
    )
    require(
        first['y']
        == '294829390013030874386166831838002271320215332379942156162478081572056',
        'displayed counterinstance y',
    )
    require(first['two_run_cases'] == 6855, 'displayed complete two-run case count')
