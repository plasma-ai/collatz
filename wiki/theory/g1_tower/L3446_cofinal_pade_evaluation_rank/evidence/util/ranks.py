"""Counterexample-oriented finite checks of the rank and norm interfaces."""

import json, math
from flint import fmpz_mat, fmpq_mat, fmpq
from .kernel import coeffs, carry, kernel, toeplitz_rank


def ev(p, x):
    v = fmpq(0)
    for a in reversed(p):
        v = v * x + a
    return v


def run_checks():
    checks = 0
    for name, fun in [
        ('F', coeffs),
        ('C', carry),
        ('zero', lambda n: [0] * (n + 1)),
        ('geometric', lambda n: [2**i for i in range(n + 1)]),
        (
            'factorial',
            lambda n: [int(i in [1, 2, 6, 24, 120, 720]) for i in range(n + 1)],
        ),
    ]:
        ranks = []
        for D in range(3, 16):
            L = 9 * D // 5 + 1
            cs = fun(L + 3)
            B = kernel(cs, D, L)
            ra, na = toeplitz_rank(cs, D, L)
            rb, nb = toeplitz_rank(cs, D - 1, L)
            delta = na - ra - (nb - rb)
            for x in [fmpq(1), fmpq(-1), fmpq(2, 3), fmpq(256, 6561)]:
                A = fmpq_mat([[ev(row[: D + 1], x), ev(row[D + 1 :], x)] for row in B])
                check('A.rank() == delta', A.rank() == delta)
                checks += 1
            if name in ['zero', 'geometric']:
                check('delta == 1', delta == 1)
                checks += 1
            if name == 'factorial':
                ranks.append([D, delta])
            l = 2 * D + 1
            c = fun(l + 1)
            r, n = toeplitz_rank(c, D, l)
            r0, n0 = toeplitz_rank(c, D - 1, l)
            check('n - r - (n0 - r0) <= 1', n - r - (n0 - r0) <= 1)
            checks += 1
        if name == 'factorial':
            print(json.dumps(dict(lacunary_rank_profile=ranks)))
    for base, toll, step in [(2, 1, 1), (2, 1, 2), (8, 7, 2)]:
        for D in [6, 10]:
            L = 9 * D // 5 + 1
            cs = [
                toll * base ** (i // step) if i % step == 0 else 0 for i in range(L + 2)
            ]
            r, n = toeplitz_rank(cs, D, L)
            r0, n0 = toeplitz_rank(cs, D - 1, L)
            check('n - r - (n0 - r0) == 1', n - r - (n0 - r0) == 1)
            checks += 1
    for j in [1, 2, 3]:
        D = 4**j
        d = D // 4
        L = 2 * D - d
        A = {0: 1} | {4**i: 1 for i in range(j)}
        p1 = A | {D: 1}
        q1 = {0: 1}
        q2 = {D - d: 1}
        p2 = {k + D - d: v for k, v in A.items()}

        def mul(a, b):
            out = {}
            for i, x in a.items():
                for k, y in b.items():
                    out[i + k] = out.get(i + k, 0) + x * y
            return out

        cross = mul(p1, q2)
        for k, v in mul(p2, q1).items():
            cross[k] = cross.get(k, 0) - v
        check(
            '{k: v for k, v in cross.items() if v} == {L: 1}',
            {k: v for k, v in cross.items() if v} == {L: 1},
        )
        checks += 1
        check('max(p1 | p2 | q1 | q2) <= D', max(p1 | p2 | q1 | q2) <= D)
        checks += 1
        check('2 ** 5 > 5 ** 2', 2**5 > 5**2)
        checks += 1
    print(
        json.dumps(
            dict(
                checks=checks,
                standing='finite interface checks, not independent verification',
            )
        )
    )


CHECKER = None


def check(label, condition):
    if CHECKER is None:
        raise RuntimeError('evidence checker not initialized')
    if not CHECKER.check(label, bool(condition)):
        raise ArithmeticError(label)
