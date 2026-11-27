"""Exact small generating families for the aligned rectangular lattice."""

from __future__ import annotations
import itertools
import json
import random
import time
from math import gcd, lcm
from flint import fmpq_mat, fmpz, fmpz_mat, fmpz_poly
from .core import sequence, tape


def primitive_minor(A, B, n, columns):
    am = fmpq_mat([[A[i + 10 * j] for j in columns] for i in range(n)])
    bm = fmpq_mat([[B[i + 10 * j] for j in columns] for i in range(n)])
    f = (-am.solve(bm)).charpoly()
    denominator = lcm(*(int(c.denominator) for c in f))
    coeffs = [int(c * denominator) for c in f]
    content = gcd(*coeffs)
    return [c // content for c in coeffs]


def clocks(n):
    ds, gs = tape(10, 22 * n + 30)
    S, G = ([0], [0])
    for d, g in zip(ds, gs):
        S.append(S[-1] + d)
        G.append(G[-1] + g)
    theta = lambda r: 13 * ((r + 1) // 2) + (10 if r % 2 == 0 else 0)
    W = 0
    for i in range(n):
        r = n - 1 - i
        k = (r + 1) // 2
        W += G[i + k] - G[i] + S[i + k + (r % 2 == 0)] - S[i]

    def lower(J):
        E = sum((S[i + 10 * j] + G[i + 10 * j] - 10 for i, j in enumerate(J)))
        return E + W + sum((theta(r) * J[n - 1 - r] for r in range(n)))

    return lower


def hermite_basis(vectors):
    """Insert rows by checked unimodular gcd updates, keeping a small basis."""
    width = len(vectors[0])
    basis = {}
    for original in vectors:
        vector = [fmpz(value) for value in original]
        for k in range(width):
            if vector[k] == 0:
                continue
            if k not in basis:
                basis[k] = vector if vector[k] > 0 else [-value for value in vector]
                break
            row = basis[k]
            quotient = vector[k] // row[k]
            vector = [x - quotient * y for x, y in zip(vector, row)]
            if vector[k] == 0:
                continue
            divisor = row[k].gcd(vector[k])
            p, q = row[k] // divisor, vector[k] // divisor
            t = pow(q, -1, p)
            s = (1 - t * q) // p
            if s * p + t * q != 1:
                raise ValueError('gcd row update is not unimodular')
            new_row = [s * x + t * y for x, y in zip(row, vector)]
            remainder = [-q * x + p * y for x, y in zip(row, vector)]
            if any(p * x - t * y != old for x, y, old in zip(new_row, remainder, row)):
                raise ValueError('gcd row update inverse for basis row')
            if any(
                q * x + s * y != old for x, y, old in zip(new_row, remainder, vector)
            ):
                raise ValueError('gcd row update inverse for inserted row')
            basis[k], vector = new_row, remainder
        # Positive pivots and reduction above each pivot give canonical row HNF.
        for k in sorted(basis):
            for i in sorted(basis):
                if i >= k:
                    break
                quotient = basis[i][k] // basis[k][k]
                if quotient:
                    basis[i] = [x - quotient * y for x, y in zip(basis[i], basis[k])]
    answer = [[int(value) for value in basis[k]] for k in sorted(basis)]
    canonical = fmpz_mat(vectors).hnf()
    expected = [
        [int(canonical[i, j]) for j in range(width)]
        for i in range(canonical.nrows())
        if any(canonical[i, j] for j in range(width))
    ]
    if answer != expected:
        raise ValueError('checked row updates and library Hermite form differ')
    return answer


def measure(n, family='windows', a=3, eta=1):
    start = time.monotonic()
    A, B = sequence(a, eta, 10, 21 * n + 20)
    columns = {tuple(range(t, t + n)) for t in range(n + 1)}
    if family == 'sample':
        rng = random.Random(1000 + n)
        for _ in range(8 * n):
            columns.add(tuple(sorted(rng.sample(range(2 * n), n))))
    if family == 'all':
        columns = set(itertools.combinations(range(2 * n), n))
    lower = clocks(n)
    K = lower(tuple(range(n, 2 * n)))
    coefficients = []
    for j, J in enumerate(sorted(columns)):
        p = primitive_minor(A, B, n, J)
        coefficients.append([c << K - lower(J) for c in p])
    mat = fmpz_mat(coefficients)
    if len(coefficients) != n + 1:
        mat = fmpz_mat(hermite_basis(coefficients))
    rank = mat.rank()
    result = dict(n=n, family=family, a=a, eta=eta, count=len(columns), K=K, rank=rank)
    if rank == n + 1:
        determinant = abs(int(mat.det()))
        result['determinant_bits'] = determinant.bit_length()
        result['determinant_v2'] = (determinant & -determinant).bit_length() - 1
        reduced, transform = mat.lll(transform=True)
        if not transform * mat == reduced:
            raise ValueError(
                'Exact evidence obligation failed: transform * mat == reduced'
            )
        common = None
        rows = []
        for i in range(n + 1):
            coeffs = [int(reduced[i, j]) for j in range(n + 1)]
            content = gcd(*coeffs)
            vcontent = (content & -content).bit_length() - 1
            p = [c // content for c in coeffs]
            H = sum((abs(c) for c in p)).bit_length()
            rawH = sum((abs(c) for c in coeffs)).bit_length()
            poly = fmpz_poly(p)
            common = poly if common is None else common.gcd(poly)
            signs = {1 if c > 0 else -1 for c in p if c}
            rows.append(
                dict(
                    H=H,
                    rawH=rawH,
                    content_v2=vcontent,
                    margin=K - vcontent - H,
                    single_sign=len(signs) == 1,
                    coefficients_hex=[hex(c) for c in p],
                )
            )
        result['basis'] = rows
        result['gcd_degree'] = common.degree()
        result['min_margin'] = min((r['margin'] for r in rows))
        result['max_rawH'] = max((r['rawH'] for r in rows))
        result['single_sign_rows'] = sum((r['single_sign'] for r in rows))
    result['seconds'] = round(time.monotonic() - start, 3)
    print(json.dumps({k: v for k, v in result.items() if k != 'basis'}), flush=True)
    return result
