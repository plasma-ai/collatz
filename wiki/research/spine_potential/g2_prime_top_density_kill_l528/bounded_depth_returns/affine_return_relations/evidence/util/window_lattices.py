"""Rank-aware completion and finite structured-word comparisons."""

from __future__ import annotations

import json
import random
from fractions import Fraction
from math import gcd, isqrt, lcm, log2
from pathlib import Path

from flint import fmpz_mat

from . import adaptive
from .guards import require

HERE = Path(__file__).resolve().parent.parent / 'output'
P, Q = (243, 128)


def exact_small_lift(rows, target, allow_multiplier=False):
    A = fmpz_mat(rows)
    H, U = A.hnf(transform=True)
    rank = A.rank()
    m = len(target)
    residual = list(map(Fraction, target))
    coeff = []
    pivots = []
    for i in range(rank):
        pivot = next((j for j in range(m) if H[i, j]))
        pivots.append(pivot)
        ci = residual[pivot] / int(H[i, pivot])
        coeff.append(ci)
        residual = [a - ci * int(H[i, j]) for j, a in enumerate(residual)]
    if any(residual):
        return dict(
            rank=rank,
            dimension=m,
            status='outside_rational_span',
            residual=[str(x) for x in residual],
        )
    multiplier = lcm(*(x.denominator for x in coeff)) if coeff else 1
    diagonal = [int(H[i, j]) for i, j in enumerate(pivots)]
    if multiplier > 1 and (not allow_multiplier):
        return dict(
            rank=rank,
            dimension=m,
            status='not_in_integer_span',
            diagonal=diagonal,
            least_target_multiplier=multiplier,
        )
    coeff = [int(x * multiplier) for x in coeff]
    lift = [
        sum((coeff[i] * int(U[i, j]) for i in range(rank))) for j in range(len(rows))
    ]
    kernel = fmpz_mat(
        [[int(U[i, j]) for j in range(len(rows))] for i in range(rank, len(rows))]
    )
    reduced = kernel.lll()
    basis = [
        [int(reduced[i, j]) for j in range(len(rows))] for i in range(reduced.nrows())
    ]
    orth = []
    norms = []
    for i, bi in enumerate(basis):
        vi = list(map(Fraction, bi))
        for j in range(i):
            scale = sum((x * y for x, y in zip(bi, orth[j]))) / norms[j]
            vi = [x - scale * y for x, y in zip(vi, orth[j])]
        orth.append(vi)
        norms.append(sum((x * x for x in vi)))
        require(norms[-1] > 0, 'Exact obligation: norms[-1] > 0')
    for _ in range(2):
        for i in reversed(range(len(basis))):
            multiple = round(sum((x * y for x, y in zip(lift, orth[i]))) / norms[i])
            lift = [x - multiple * y for x, y in zip(lift, basis[i])]
    require(
        all(
            (
                sum((c * row[j] for c, row in zip(lift, rows)))
                == multiplier * target[j]
                for j in range(m)
            )
        ),
        'Exact obligation: all((sum((c * row[j] for c, row in zip(lift, rows))) == multiplier * target[j] for j in range(m)))',
    )
    return dict(
        rank=rank,
        dimension=m,
        status='lift',
        coefficients=lift,
        diagonal=diagonal,
        target_multiplier=multiplier,
    )


def periodic_bank(bits):
    """All macro cuts/periods supported by this finite prefix, no optimality
    assertion for parity cuts or other form families. M uses the first known
    different macro (+2 shared parity bits), or the prefix-end lower bound.
    """
    N = len(bits)
    ps = [P**i for i in range(N + 1)]
    qs = [Q**i for i in range(N + 1)]
    E = [0]
    for i, b in enumerate(bits):
        E.append(P * E[-1] + Q**i * (172 - 36 * b))
    best = None
    for s in range(N):
        for p in range(1, N - s + 1):
            end = s + p
            while end < N and bits[end] == bits[s + (end - s) % p]:
                end += 1
            ew = (E[s + p] - ps[p] * E[s]) // qs[s]
            A = (ps[p] - qs[p]) * ps[s]
            B = (ps[p] - qs[p]) * E[s] + qs[s] * ew
            g = gcd(A, B)
            require(g % 2 == 1, 'Exact obligation: g % 2 == 1')
            M = 7 * end + (2 if end < N else 0)
            a, b = (A // g, B // g)
            h = a + b
            surplus = M - log2(h)
            if best is None or surplus > best['surplus']:
                best = dict(
                    start=s,
                    period=p,
                    matched_end=end,
                    A=a,
                    B=b,
                    gcd=g,
                    M=M,
                    height=h,
                    surplus=surplus,
                )
    require(
        best['A'] > 0 and best['B'] >= 0,
        "Exact obligation: best['A'] > 0 and best['B'] >= 0",
    )
    residue = -E[-1] * pow(ps[N], -1, qs[N]) % qs[N]
    require(
        (best['A'] * residue + best['B']) % 2 ** min(best['M'], 7 * N) == 0,
        "Exact obligation: (best['A'] * residue + best['B']) % 2 ** min(best['M'], 7 * N) == 0",
    )
    return best


def fibonacci_word(N):
    w = '0'
    while len(w) < N:
        w = ''.join(('01' if a == '0' else '0' for a in w))
    return list(map(int, w[:N]))


def debruijn(k):
    a = [0] * (2 * k + 1)
    out = []

    def db(t, p):
        if t > k:
            if k % p == 0:
                out.extend(a[1 : p + 1])
            return
        a[t] = a[t - p]
        db(t + 1, p)
        for j in range(a[t - p] + 1, 2):
            a[t] = j
            db(t + 1, t)

    db(1, 1)
    return out


def sources(m, N):
    yield ('thue_morse', [i.bit_count() % 2 for i in range(N)])
    yield ('rudin_shapiro', [(i & i >> 1).bit_count() % 2 for i in range(N)])
    yield ('fibonacci', fibonacci_word(N))
    yield (
        'sqrt2_mechanical',
        [isqrt(2 * (i + 1) ** 2) - isqrt(2 * i * i) - 1 for i in range(N)],
    )
    yield ('powers_two', [int(i + 1 & i == 0) for i in range(N)])
    prime = 2 * m + 1
    while any((prime % d == 0 for d in range(2, isqrt(prime) + 1))):
        prime += 1
    yield (
        f'legendre_period_{prime}',
        [int(pow(i % prime, (prime - 1) // 2, prime) == prime - 1) for i in range(N)],
    )
    rng = random.Random(415300 + m)
    period = [rng.randrange(2) for _ in range(m)]
    yield (f'random_period_{m}', [period[i % m] for i in range(N)])
    db = debruijn((N - 1).bit_length())
    yield (f'debruijn_{len(db)}', db[:N])


def run():
    adaptive.small_lift = exact_small_lift
    out = []
    for m in (6, 13, 24, 40):
        n = 2 * m
        T = n + 12
        for name, bits in sources(m, T + m):
            r = adaptive.analyze(bits, m, n, T, allow_multiplier=True)
            require(
                r['status'] == 'lift' and r['target_multiplier'] == 1,
                'all specified structured samples have monic lifts',
            )
            require(
                r['max_weight'] <= 3 and r['root_free_zge4'],
                'specified structured lifts have small weights and positive evaluation for z>=4',
            )
            r['source'] = name
            r['periodic_bank'] = periodic_bank(bits)
            out.append(r)
            print(
                name,
                'm',
                m,
                'rank',
                r['rank'],
                r['status'],
                'c',
                r.get('target_multiplier'),
                'weights',
                r.get('max_weight'),
                'theta',
                round(r.get('theta', 0), 4),
                'rootfree',
                r.get('root_free_zge4'),
                'adaptive',
                round(r.get('surplus', 0), 3),
                'periodic',
                round(r['periodic_bank']['surplus'], 3),
                flush=True,
            )
    (HERE / 'window_lattices_results.json').write_text(json.dumps(out, indent=2) + '\n')
