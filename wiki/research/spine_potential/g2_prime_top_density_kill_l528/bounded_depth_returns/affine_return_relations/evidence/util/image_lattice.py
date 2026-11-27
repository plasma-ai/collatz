"""Complete signed-relation images and integer-root separation."""

from __future__ import annotations

import json
import random
import sys
from functools import reduce
from math import gcd, log2
from pathlib import Path

from flint import fmpz_mat

from .guards import require
from .window_lattices import fibonacci_word

P, Q = (243, 128)
HERE = Path(__file__).resolve().parent.parent / 'output'
sys.set_int_max_str_digits(0)


def form(a, b, M):
    g = gcd(a, b)
    require(g, 'Exact obligation: g')
    a, b = (a // g, b // g)
    M -= (g & -g).bit_length() - 1
    if a < 0 or (a == 0 and b < 0):
        a, b = (-a, -b)
    root = -b if a == 1 else None
    return dict(
        A=a,
        B=b,
        gcd=g,
        M=M,
        height=abs(a) + abs(b),
        surplus=M - log2(abs(a) + abs(b)),
        excluded_positive_integer_root=a != 1 or root < 4,
        possible_integer_root=root,
    )


def analyze(ds, m, n, T, binary=True, seed=None, qbase=3, sign=1):
    P, Q = (qbase**5, 128)
    base_e = sign * (4 * qbase**3 + 64)
    difference = sign * (4 * qbase**3 - 8 * qbase**2)
    starts = list(range(n + 1)) + [T]
    rows = [ds[i : i + m] for i in starts] + [[-1] * m]
    H, U = fmpz_mat(rows).hnf(transform=True)
    rank = sum((any((H[i, j] for j in range(m))) for i in range(len(rows))))
    digits = [base_e - difference * b for b in ds] if binary else ds
    E = [0]
    for i, e in enumerate(digits):
        E.append(P * E[-1] + Q**i * e)
    columns = []
    for i in starts:
        columns.append(
            (
                (P - Q) * P**i * Q ** (T - i),
                (P - Q) * E[i] * Q ** (T - i) + (base_e * Q**T if binary else 0),
            )
        )
    columns.append((0, -difference * Q**T if binary else Q**T))
    images = []
    kernel = []
    for i in range(rank, len(rows)):
        coeff = [int(U[i, j]) for j in range(len(rows))]
        require(
            all(
                (
                    sum((c * row[k] for c, row in zip(coeff, rows))) == 0
                    for k in range(m)
                )
            ),
            'Exact obligation: all((sum((c * row[k] for c, row in zip(coeff, rows))) == 0 for k in range(m)))',
        )
        image = [sum((c * col[k] for c, col in zip(coeff, columns))) for k in (0, 1)]
        images.append(image)
        kernel.append(coeff)
    F = fmpz_mat(images)
    image_rank = F.rank()
    result = dict(
        m=m,
        n=n,
        T=T,
        word=ds,
        binary=binary,
        row_rank=rank,
        image_rank=image_rank,
        qbase=qbase,
        sign=sign,
    )
    if image_rank == 0:
        return result
    J, V = F.hnf(transform=True)
    basis = fmpz_mat([[int(J[i, j]) for j in (0, 1)] for i in range(image_rank)])
    reduced, transform = basis.lll(transform=True)
    forms = []
    M = 7 * (T + m)
    for i in range(image_rank):
        coeff = [
            sum((int(transform[i, k]) * int(V[k, j]) for k in range(image_rank)))
            for j in range(len(images))
        ]
        original = [
            sum((c * row[j] for c, row in zip(coeff, kernel))) for j in range(len(rows))
        ]
        a, b = (int(reduced[i, j]) for j in (0, 1))
        require(
            (a, b)
            == tuple(
                (sum((c * col[j] for c, col in zip(original, columns))) for j in (0, 1))
            ),
            'Exact obligation: (a, b) == tuple((sum((c * col[j] for c, col in zip(original, columns))) for j in (0, 1)))',
        )
        f = form(a, b, M)
        f['relation_coefficients'] = original
        if seed is not None:
            val = f['A'] * seed + f['B']
            require(
                val % (1 << max(f['M'], 0)) == 0,
                "Exact obligation: val % (1 << max(f['M'], 0)) == 0",
            )
            f['evaluation_at_control_seed'] = val
        forms.append(f)
    common = reduce(gcd, (v for row in images for v in row))
    normalized_precision = M - ((common & -common).bit_length() - 1)
    if image_rank == 2:
        index = abs(int(basis.det())) // common**2
        require(
            index % (1 << normalized_precision) == 0,
            'Exact obligation: index % (1 << normalized_precision) == 0',
        )
        result['index_over_dyadic_congruence'] = index // (1 << normalized_precision)
    result.update(
        forms=forms, common_content=common, normalized_precision=normalized_precision
    )
    residue = -E[-1] * pow(P ** len(ds), -1, Q ** len(ds)) % Q ** len(ds)
    if binary:
        modulus = Q ** len(ds)
        lattice = qbase - 2
        residue += modulus * ((sign - residue) * pow(modulus, -1, lattice) % lattice)
        z = residue
        require(
            z >= 4 and (z - sign) % lattice == 0,
            'Exact obligation: z >= 4 and (z - sign) % lattice == 0',
        )
        for symbol in ds:
            for depth in (2, 3) if symbol == 0 else (3, 2):
                require(
                    z > 0 and (z & -z).bit_length() - 1 == depth,
                    'Exact obligation: z > 0 and (z & -z).bit_length() - 1 == depth',
                )
                numerator = qbase**depth * z + sign * 2**depth
                require(
                    numerator % 2 ** (depth + 1) == 0,
                    'Exact obligation: numerator % 2 ** (depth + 1) == 0',
                )
                z = numerator // 2 ** (depth + 1)
                require(
                    (z - sign) % lattice == 0,
                    'Exact obligation: (z - sign) % lattice == 0',
                )
        result['least_positive_seed_bits'] = residue.bit_length()
    for f in forms:
        require(
            (f['A'] * residue + f['B']) % (1 << max(f['M'], 0)) == 0,
            "Exact obligation: (f['A'] * residue + f['B']) % (1 << max(f['M'], 0)) == 0",
        )
    return result


def run():
    out = []
    for m in (6, 12, 24, 40):
        n = 2 * m
        T = n + 12
        rng = random.Random(415600 + m)
        for name, ds in [
            ('random', [rng.randrange(2) for _ in range(T + m)]),
            ('fibonacci', fibonacci_word(T + m)),
        ]:
            r = analyze(ds, m, n, T)
            r['source'] = name
            out.append(r)
        z = 4
        ds = []
        for i in range(T + m):
            e = -P * z % Q
            ds.append(e)
            z = (P * z + e) // Q
        r = analyze(ds, m, n, T, binary=False, seed=4)
        r['source'] = 'full_digit_control'
        out.append(r)
        for r in out[-3:]:
            print(
                r['source'],
                'm',
                m,
                'ranks',
                r['row_rank'],
                r['image_rank'],
                'congruence_index',
                r.get('index_over_dyadic_congruence'),
                'surplus',
                [round(x['surplus'], 3) for x in r.get('forms', [])],
                'root',
                [x['possible_integer_root'] for x in r.get('forms', [])],
                flush=True,
            )
    for m in (6, 12):
        n, T = (2 * m, 2 * m + 12)
        rng = random.Random(415600 + m)
        ds = [rng.randrange(2) for _ in range(T + m)]
        for qbase, sign in ((3, -1), (5, 1)):
            r = analyze(ds, m, n, T, qbase=qbase, sign=sign)
            r['source'] = 'literal_control'
            out.append(r)
            print(
                'literal_control',
                qbase,
                sign,
                'm',
                m,
                'ranks',
                r['row_rank'],
                r['image_rank'],
                'congruence_index',
                r.get('index_over_dyadic_congruence'),
                'surplus',
                [round(x['surplus'], 3) for x in r.get('forms', [])],
                'root',
                [x['possible_integer_root'] for x in r.get('forms', [])],
                flush=True,
            )
    (HERE / 'image_lattice_results.json').write_text(json.dumps(out, indent=2) + '\n')
