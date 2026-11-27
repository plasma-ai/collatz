"""Exact integral completion, primitive forms, and a same-seed integer control."""

from __future__ import annotations

import json
import random
from fractions import Fraction
from math import gcd, lcm, log2
from pathlib import Path

from flint import fmpz_mat

from .guards import require

HERE = Path(__file__).resolve().parent.parent / 'output'
P, Q = (243, 128)


def small_lift(rows, target, allow_multiplier=False):
    """Return an exact row-lattice lift; no minimum claim is made."""
    A = fmpz_mat(rows)
    H, U = A.hnf(transform=True)
    rank = A.rank()
    m = len(target)
    if rank != m:
        return dict(rank=rank, dimension=m, status='rank_deficient')
    x = []
    for j in range(m):
        v = Fraction(target[j]) - sum((x[k] * int(H[k, j]) for k in range(j)))
        x.append(v / int(H[j, j]))
    multiplier = lcm(*(v.denominator for v in x))
    if multiplier != 1 and (not allow_multiplier):
        return dict(
            rank=rank,
            dimension=m,
            status='not_in_integer_span',
            diagonal=[int(H[j, j]) for j in range(m)],
            least_target_multiplier=multiplier,
        )
    x = [v * multiplier for v in x]
    coefficients = [
        sum((int(x[k]) * int(U[k, j]) for k in range(m))) for j in range(len(rows))
    ]
    kernel = fmpz_mat(
        [[int(U[i, j]) for j in range(len(rows))] for i in range(m, len(rows))]
    )
    K = kernel.lll()
    basis = [[int(K[i, j]) for j in range(K.ncols())] for i in range(K.nrows())]
    if basis:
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
                multiple = round(
                    sum((x * y for x, y in zip(coefficients, orth[i]))) / norms[i]
                )
                coefficients = [
                    a - multiple * k for a, k in zip(coefficients, basis[i])
                ]
    require(
        all(
            (
                sum((c * row[j] for c, row in zip(coefficients, rows)))
                == multiplier * target[j]
                for j in range(m)
            )
        ),
        'Exact obligation: all((sum((c * row[j] for c, row in zip(coefficients, rows))) == multiplier * target[j] for j in range(m)))',
    )
    return dict(
        rank=rank,
        dimension=m,
        status='lift',
        coefficients=coefficients,
        diagonal=[int(H[j, j]) for j in range(m)],
        target_multiplier=multiplier,
    )


def analyze(ds, m, n, T, binary=True, allow_multiplier=False):
    rows = [ds[i : i + m] for i in range(n + 1)] + [[-1] * m]
    result = small_lift(rows, [-d for d in ds[T : T + m]], allow_multiplier)
    result.update(m=m, n=n, T=T, binary=binary, word=ds)
    if result['status'] != 'lift':
        return result
    coeff = result['coefficients']
    gam = coeff[:-1]
    t = coeff[-1]
    target_multiplier = result['target_multiplier']
    theta = sum((abs(c) * Fraction(P, Q) ** (i - T) for i, c in enumerate(gam)))
    result.update(
        dominated=theta < Fraction(target_multiplier, 2),
        theta=float(theta),
        max_weight=max(map(abs, gam)),
    )
    E = [0]
    digits = [172 - 36 * d for d in ds] if binary else ds
    for i, e in enumerate(digits):
        E.append(P * E[-1] + Q**i * e)
    weights = [(i, c) for i, c in enumerate(gam)] + [(T, target_multiplier)]
    kappa = 172 * (sum(gam) + target_multiplier) - 36 * t if binary else t
    A = (P - Q) * sum((c * P**i * Q ** (T - i) for i, c in weights))
    B = (P - Q) * sum((c * E[i] * Q ** (T - i) for i, c in weights)) + kappa * Q**T
    g = gcd(A, B)
    if g == 0:
        result.update(form='identically_zero', A=0, B=0)
        return result
    vg = (g & -g).bit_length() - 1
    ap, bp = (A // g, B // g)
    M = 7 * (T + m) - vg
    result.update(
        form='nonzero_polynomial',
        A=ap,
        B=bp,
        full_gcd=g,
        M=M,
        surplus=M - log2(abs(ap) + abs(bp)),
        root_free_zge4=ap >= 0 and 4 * ap + bp > 0,
    )
    modulus = Q ** len(ds)
    z0 = -E[-1] * pow(P ** len(ds), -1, modulus) % modulus
    if binary:
        z = z0
        require(z >= 4, 'Exact obligation: z >= 4')
        for symbol in ds:
            for depth in (2, 3) if symbol == 0 else (3, 2):
                require(
                    (z & -z).bit_length() - 1 == depth,
                    'Exact obligation: (z & -z).bit_length() - 1 == depth',
                )
                numerator = 3**depth * z + 2**depth
                require(
                    numerator % 2 ** (depth + 1) == 0,
                    'Exact obligation: numerator % 2 ** (depth + 1) == 0',
                )
                z = numerator // 2 ** (depth + 1)
    val = ap * z0 + bp
    require(val % 2**M == 0, 'Exact obligation: val % 2 ** M == 0')
    result['least_seed_bits'] = z0.bit_length()
    if val:
        require(
            2**M <= abs(val) <= max(z0, 1) * (abs(ap) + abs(bp)),
            'Exact obligation: 2 ** M <= abs(val) <= max(z0, 1) * (abs(ap) + abs(bp))',
        )
    return result


def run():
    rows = []
    for m in (7, 11, 13, 20, 30, 50):
        n = 2 * m
        T = n + 12
        for seed in range(4):
            rng = random.Random(415200 + 100 * m + seed)
            ds = [rng.randrange(2) for _ in range(T + m)]
            r = analyze(ds, m, n, T)
            require(
                r['status'] == 'lift' and r['target_multiplier'] == 1,
                'all specified binary samples have monic lifts',
            )
            require(
                r['max_weight'] <= 3 and r['root_free_zge4'],
                'specified binary lifts have small weights and positive evaluation for z>=4',
            )
            r['sample_seed'] = seed
            rows.append(r)
        z = 4
        ds = []
        for _ in range(T + m):
            e = -P * z % Q
            ds.append(e)
            z = (P * z + e) // Q
        r = analyze(ds, m, n, T, binary=False)
        r['control_seed'] = 4
        if r['status'] == 'lift' and r.get('form') == 'nonzero_polynomial':
            val = 4 * r['A'] + r['B']
            require(val % 2 ** r['M'] == 0, "Exact obligation: val % 2 ** r['M'] == 0")
            if val:
                require(r['surplus'] <= 2, "Exact obligation: r['surplus'] <= 2")
        rows.append(r)
    (HERE / 'adaptive_results.json').write_text(json.dumps(rows, indent=2) + '\n')
    for r in rows:
        print(
            r['m'],
            'binary' if r['binary'] else 'integer control',
            r['status'],
            'weights',
            r.get('max_weight'),
            'theta',
            round(r.get('theta', 0), 4),
            'form',
            r.get('form'),
            'surplus',
            round(r.get('surplus', 0), 4),
            'rootfree',
            r.get('root_free_zge4'),
        )
    ds = [int(x) for x in '101000' * 3] + [0] * 6 + [1, 0, 0, 0, 0, 0]
    failure = analyze(ds, 6, 12, 24)
    require(
        failure['rank'] == 6 and failure['status'] == 'not_in_integer_span',
        "Exact obligation: failure['rank'] == 6 and failure['status'] == 'not_in_integer_span'",
    )
    repair = analyze(ds, 6, 12, 24, allow_multiplier=True)
    require(
        repair['target_multiplier'] == 2 and repair['status'] == 'lift',
        "Exact obligation: repair['target_multiplier'] == 2 and repair['status'] == 'lift'",
    )
    require(repair['root_free_zge4'], "Exact obligation: repair['root_free_zge4']")
    (HERE / 'monic_failure_repair.json').write_text(
        json.dumps([failure, repair], indent=2) + '\n'
    )
    print(
        'monic_failure',
        failure['diagonal'],
        'minimal target',
        failure['least_target_multiplier'],
    )
    print(
        'free_target_repair',
        repair['target_multiplier'],
        'theta',
        repair['theta'],
        'surplus',
        repair['surplus'],
        'rootfree',
        repair['root_free_zge4'],
    )
