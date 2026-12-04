"""Check the precise frame in finite singular Hankel runs.

Exact domain: all 1024 binary carry words of length ten at P/Q=9/8,
orders 1 through 4; 80-block Fibonacci, Thue, period-five and seeded
random tapes in three native families, orders 2,3,4,6,8,12. The retained
native counterexample is also checked directly. Integer/Fraction arithmetic
and python-flint only; normally under one minute. The finite enumeration
checks identities, not the universal proof. JSON is generated diagnostics.
"""

from __future__ import annotations

import json
import random
import sys
from functools import reduce
from itertools import product
from math import gcd
from pathlib import Path

from flint import fmpz_mat

from tools import Checker, evidence_parser

CHECKER = Checker(quiet=True)
HERE = Path(__file__).resolve().parent / 'output'
FAMILIES = [(9, 8, (5, 7)), (243, 128, (287, 251)), (2187, 2048, (2363, 2491))]


def check(name, condition):
    if not CHECKER.check(name, condition):
        raise ValueError(name)


def tape(kind, n, seed=1):
    if kind == 'thue':
        return [i.bit_count() % 2 for i in range(n)]
    if kind == 'fib':
        w = '0'
        while len(w) < n:
            w = ''.join('01' if b == '0' else '0' for b in w)
        return list(map(int, w[:n]))
    if kind == 'period5':
        return [[0, 1, 1, 0, 1][i % 5] for i in range(n)]
    if kind == 'random':
        rng = random.Random(seed)
        return [rng.randrange(2) for _ in range(n)]
    raise ValueError(kind)


def endpoint_coeffs(P, Q, cs):
    bs = [0]
    for i, c in enumerate(cs):
        bs.append(P * bs[-1] + Q**i * c)
    return bs


def realize(P, Q, cs):
    B = len(cs)
    bs = endpoint_coeffs(P, Q, cs)
    mod = Q**B
    m = -bs[-1] * pow(P**B, -1, mod) % mod or mod
    xs = [m]
    for c in cs:
        v, r = divmod(P * xs[-1] + c, Q)
        check('r == 0 and v > 0', r == 0 and v > 0)
        xs.append(v)
    return (m, xs, bs)


def primitive(a):
    g = reduce(gcd, a, 0)
    if not g:
        return a
    if next(v for v in a if v) < 0:
        g = -g
    return [v // g for v in a]


def kernel_rows(rows, saturated=False):
    mat = fmpz_mat(rows)
    M, n = (mat.nrows(), mat.ncols())
    if saturated:
        H, U = mat.transpose().hnf(transform=True)
        out = [
            [int(U[i, j]) for j in range(n)]
            for i in range(n)
            if all(H[i, j] == 0 for j in range(M))
        ]
    else:
        X, d = mat.nullspace()
        out = [primitive([int(X[i, j]) for i in range(n)]) for j in range(d)]
    for f in out:
        check(
            'all((sum((a * b for a, b in zip(r, f))) == 0 for r in rows))',
            all(sum((a * b for a, b in zip(r, f))) == 0 for r in rows),
        )
    return out


def D(xs, k, r):
    if r == 0:
        return 1
    return int(fmpz_mat([xs[k + i : k + i + r] for i in range(r)]).det())


def proper_relations(xs, r):
    rows = [xs[i : i + r + 1] for i in range(len(xs) - r)]
    ker = kernel_rows(rows)
    return bool(ker) and any(f[0] for f in ker) and any(f[-1] for f in ker)


def framed(xs, k, M, L):
    check(
        'all((D(xs, j, M + 1) == 0 for j in range(k, k + L)))',
        all(D(xs, j, M + 1) == 0 for j in range(k, k + L)),
    )
    a = k
    for r in range(M, 0, -1):
        check(
            'all((D(xs, j, r + 1) == 0 for j in range(a, a + L)))',
            all(D(xs, j, r + 1) == 0 for j in range(a, a + L)),
        )
        middle = [D(xs, j, r) for j in range(a + 1, a + L + 1)]
        if any(middle):
            check(
                'all((D(xs, j, r) != 0 for j in range(a, a + L + 2)))',
                all(D(xs, j, r) != 0 for j in range(a, a + L + 2)),
            )
            block = xs[a : a + L + 2 * r]
            ker = kernel_rows([block[i : i + r + 1] for i in range(len(block) - r)])
            check(
                'len(ker) == 1 and ker[0][0] and ker[0][-1]',
                len(ker) == 1 and ker[0][0] and ker[0][-1],
            )
            return (a, r, ker[0], block)
        a += 1
    raise AssertionError('positive entries must terminate the descent')


def check_frames():
    P, Q, c = FAMILIES[0]
    cs = [c[0]] * 6 + [c[1]]
    m, xs, bs = realize(P, Q, cs)
    check('D(xs, 0, 4) == D(xs, 1, 4) == 0', D(xs, 0, 4) == D(xs, 1, 4) == 0)
    check(
        'not any((proper_relations(xs, r) for r in range(1, 4)))',
        not any(proper_relations(xs, r) for r in range(1, 4)),
    )
    a, r, f, block = framed(xs, 0, 3, 2)
    counter = {
        'P': P,
        'Q': Q,
        'carries': cs,
        'm': m,
        'xs': xs,
        'det_order4': [D(xs, 0, 4), D(xs, 1, 4)],
        'proper_recurrence_order_at_most3': False,
        'repair': {'a': a, 'r': r, 'f': f, 'block': block},
    }
    print('counterexample', counter, flush=True)
    exhaustive = 0
    for bits in product(range(2), repeat=10):
        cs = [c[b] for b in bits]
        m, xs, bs = realize(P, Q, cs)
        for M in range(1, 5):
            zeros = [D(xs, k, M + 1) == 0 for k in range(len(xs) - 2 * M)]
            k = 0
            while k < len(zeros):
                if not zeros[k]:
                    k += 1
                    continue
                end = k + 1
                while end < len(zeros) and zeros[end]:
                    end += 1
                framed(xs, k, M, end - k)
                exhaustive += 1
                k = end
    print('exhaustive framed runs', exhaustive, flush=True)
    profiles = []
    for P, Q, c in FAMILIES:
        for kind in ('fib', 'thue', 'period5', 'random'):
            cs = [c[b] for b in tape(kind, 80)]
            m, xs, bs = realize(P, Q, cs)
            for M in (2, 3, 4, 6, 8, 12):
                zeros = [D(xs, k, M + 1) == 0 for k in range(len(xs) - 2 * M)]
                k = 0
                while k < len(zeros):
                    if not zeros[k]:
                        k += 1
                        continue
                    end = k + 1
                    while end < len(zeros) and zeros[end]:
                        end += 1
                    a, r, f, block = framed(xs, k, M, end - k)
                    carryblock = cs[a : a + len(block) - 1]
                    check(
                        'all((sum((f[j] * carryblock[i + j] for j in range(r + 1))) == 0 for i in range(len(carryblock) - r)))',
                        all(
                            sum(f[j] * carryblock[i + j] for j in range(r + 1)) == 0
                            for i in range(len(carryblock) - r)
                        ),
                    )
                    period = None
                    if len(carryblock) >= 2**r + r:
                        states = {}
                        for j in range(len(carryblock) - r + 1):
                            s = tuple(carryblock[j : j + r])
                            if s in states:
                                period = j - states[s]
                                break
                            states[s] = j
                        check(
                            'period is not None and period <= 2 ** r',
                            period is not None and period <= 2**r,
                        )
                        check(
                            'all((carryblock[j] == carryblock[j + period] for j in range(len(carryblock) - period)))',
                            all(
                                carryblock[j] == carryblock[j + period]
                                for j in range(len(carryblock) - period)
                            ),
                        )
                        repeats = len(carryblock) // period
                        CV = 0
                        for j, C in enumerate(carryblock[:period]):
                            CV = P * CV + Q**j * C
                        from math import gcd

                        g = gcd(CV, P**period - Q**period)
                        b = (P**period - Q**period) // g
                        aa = CV // g
                        value = b * xs[a] + aa
                        check(
                            'value > 0 and value % Q ** (repeats * period) == 0',
                            value > 0 and value % Q ** (repeats * period) == 0,
                        )
                        check(
                            'Q ** (repeats * period) <= value',
                            Q ** (repeats * period) <= value,
                        )
                    profiles.append(
                        {
                            'P': P,
                            'Q': Q,
                            'kind': kind,
                            'M': M,
                            'k': k,
                            'L': end - k,
                            'a': a,
                            'r': r,
                            'f': f,
                            'period': period,
                            'source': m,
                        }
                    )
                    k = end
    (HERE / 'hankel_frames.json').write_text(
        json.dumps(
            {
                'counterexample': counter,
                'exhaustive_runs': exhaustive,
                'profiles': profiles,
            },
            indent=2,
        )
    )
    print(
        'profiles',
        len(profiles),
        'paid periodic reductions',
        sum(p['period'] is not None for p in profiles),
        flush=True,
    )


def main():
    evidence_parser(__doc__, quick=False).parse_args()
    HERE.mkdir(exist_ok=True)
    check_frames()
    _, xs, _ = realize(9, 8, [5] * 6 + [7])
    for r in range(1, 4):
        for k in range(len(xs) - 2 * r):
            check(
                'condensation at the native witness',
                D(xs, k, r + 1) * D(xs, k + 2, r - 1)
                == D(xs, k, r) * D(xs, k + 2, r) - D(xs, k + 1, r) ** 2,
            )
    check('exact original native source', xs[0] == 1572859)
    x = xs[0]
    for bit in '110' * 6 + '101':
        check('counterexample native parity', x % 2 == int(bit))
        x = (3 * x + 1) // 2 if x % 2 else x // 2
    check('counterexample native terminal endpoint', x == xs[-1])
    return CHECKER.finish()


if __name__ == '__main__':
    sys.exit(main())
