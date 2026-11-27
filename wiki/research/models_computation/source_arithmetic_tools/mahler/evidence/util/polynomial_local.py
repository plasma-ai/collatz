"""Degree-capped integral characters, certified by exact rank and local pivots."""

from __future__ import annotations

import json
import math
from functools import lru_cache

from flint import fmpz_mat, nmod_mat, nmod_poly

from . import polynomial_images as pi
from .checks import require
from .newton_polynomials import check_polynomial, primitive_pair


def valuation(x: int) -> int:
    """Binary valuation of a positive modular representative."""
    return (x & -x).bit_length() - 1


@lru_cache(None)
def character(n: int, d: int, J: int, D: int) -> tuple[int, int]:
    """Compute the exact ideal valuation using tracked-precision elimination."""
    A = pi.equations(n, d, J, D)
    N = A.ncols()
    R = d + 1 - n
    S = d * n * (n - 1) // 2 - n * (n - 1) * (n - 2) // 3
    nullity_bound = R * (D + 1) - S
    require(nullity_bound > 0, 'degree-sum gives a positive kernel bound')
    prime = 1000000007
    reduced = nmod_mat(
        [[int(A[i, j]) % prime for j in range(N)] for i in range(A.nrows())], prime
    )
    expected = N - nullity_bound
    require(
        reduced.rank() == expected,
        'modular rank reaches the universal rational upper bound',
    )
    pivots = []
    for i in range(A.nrows()):
        bits = 512
        row = {j: int(A[i, j]) % (1 << bits) for j in range(N) if A[i, j]}
        row = {j: x for j, x in row.items() if x}
        for col, prow, pbits in pivots:
            value = row.pop(col, 0)
            if not value:
                continue
            outbits = min(bits, pbits + valuation(value))
            mask = (1 << outbits) - 1
            if outbits < bits:
                row = {j: x & mask for j, x in row.items() if x & mask}
            for j, x in prow.items():
                if j == col:
                    continue
                z = (row.get(j, 0) - value * x) & mask
                if z:
                    row[j] = z
                else:
                    row.pop(j, None)
            bits = outbits
        if not row:
            continue
        v = min(valuation(x) for x in row.values())
        bits -= v
        require(bits > 0, 'certified local pivot precision')
        row = {j: x >> v for j, x in row.items()}
        col = min(j for j, x in row.items() if x % 2)
        modulus = 1 << bits
        inverse = pow(row[col], -1, modulus)
        row = {j: x * inverse % modulus for j, x in row.items()}
        require(row[col] == 1, 'unit local pivot normalization')
        pivots.append((col, row, bits))
    require(len(pivots) == expected, 'no independent row lost at finite precision')
    bits = min(p[2] for p in pivots)
    mask = (1 << bits) - 1
    functional = {n * (D + 1): 1}
    for col, row, _ in pivots:
        a = functional.pop(col, 0)
        if not a:
            continue
        for j, x in row.items():
            if j == col:
                continue
            z = (functional.get(j, 0) - a * x) & mask
            if z:
                functional[j] = z
            else:
                functional.pop(j, None)
    pivot_columns = {p[0] for p in pivots}
    require(
        all(j not in pivot_columns for j in functional),
        'constant functional on free coordinates',
    )
    require(bool(functional), 'working precision resolves the constant ideal')
    v = min(valuation(x) for x in functional.values())
    require(v < bits, 'exact ideal valuation, not a zero truncation')
    return v, bits


def degree34_lift() -> dict[str, object]:
    """Reconstruct the retained large witness from its exact subsystem seed."""
    data = json.loads((pi.BASE / 'newton_degree34_lift.json').read_text())
    n, d, J, D = data['parameters']
    A = pi.equations(n, d, J, D)
    rows, columns = data['pivot_rows'], data['pivot_columns']
    free = data['free_column']
    require(
        len(set(rows)) == len(rows) and len(set(columns)) == len(columns),
        'distinct subsystem pivots',
    )
    B = fmpz_mat([[A[i, j] for j in columns] for i in rows])
    solution = B.solve(fmpz_mat([[-A[i, free]] for i in rows]))
    den = math.lcm(*(int(x.denominator) for x in solution.entries()))
    require(den % 2 == 1, 'odd denominator for the integral character witness')
    vector = [0] * A.ncols()
    vector[free] = den
    for i, j in enumerate(columns):
        vector[j] = int(solution[i, 0] * den)
    content = math.gcd(*vector)
    vector = [x // content for x in vector]
    check_polynomial(vector, n, d, J, D, A)
    require(vector[n * (D + 1)] % 2 == 1, 'degree-34 odd constant')
    require(
        max(abs(x).bit_length() for x in vector) == data['coefficient_bits'],
        'large witness coefficient price',
    )
    rec = primitive_pair(pi.evaluated(vector, d, D), J)
    require(
        (rec['K'], rec['H']) == (data['K'], data['H']),
        'large witness whole original price',
    )
    require(abs(int(rec['pair'][0])) > 1, 'large witness integer nonzero guard')
    return rec


def modular_profile(n: int, d: int, J: int, D: int, prime: int) -> list[int]:
    """Maintain an exact polynomial approximation basis over a prime field."""
    _, w, _ = pi.source(J + n + d + 1)
    weights = [x.numerator % prime * pow(x.denominator, -1, prime) % prime for x in w]
    require(all(weights), 'nonzero finite-field source weights')
    zero, one, Q = nmod_poly([], prime), nmod_poly([1], prime), nmod_poly([0, 1], prime)
    width = d + 1
    basis = [[one if i == j else zero for j in range(width)] for i in range(width)]
    degrees = [0] * width
    for t in range(n):
        row = [
            nmod_poly([0] * (t * j) + [weights[J + t + j]], prime) for j in range(width)
        ]
        residual = [
            sum((row[j] * basis[i][j] for j in range(width)), zero)
            for i in range(width)
        ]
        for k in range(D + t * d + 1):
            nonzero = [i for i in range(width) if residual[i][k]]
            if not nonzero:
                continue
            p = min(nonzero, key=lambda i: (degrees[i], i))
            inverse = pow(int(residual[p][k]), -1, prime)
            for i in nonzero:
                if i == p:
                    continue
                a = int(residual[i][k]) * inverse % prime
                basis[i] = [basis[i][j] - a * basis[p][j] for j in range(width)]
                residual[i] -= a * residual[p]
            basis[p] = [x * Q for x in basis[p]]
            residual[p] *= Q
            degrees[p] += 1
    for i in range(width):
        actual = max(p.degree() for p in basis[i])
        require(actual == degrees[i], 'exact approximation row degree')
        leading = max(j for j in range(width) if basis[i][j].degree() == actual)
        require(leading == i, 'distinct predictable-degree leading positions')
        if actual <= D:
            for t in range(n):
                val = sum(
                    (
                        nmod_poly([0] * (t * j) + [weights[J + t + j]], prime)
                        * basis[i][j]
                        for j in range(width)
                    ),
                    zero,
                )
                require(not val, 'complete polynomial kernel over the prime field')
    indices = sorted(degrees[i] for i in range(width) if degrees[i] <= D)
    S = d * n * (n - 1) // 2 - n * (n - 1) * (n - 2) // 3
    R = d + 1 - n
    a, b = divmod(S, R)
    require(
        indices == [a] * (R - b) + [a + 1] * b,
        'balanced indices attain the rational degree-sum bound',
    )
    return indices


def replay() -> dict[str, object]:
    """Certify the finite degree ideals, minimum degrees and explicit lift."""
    old = [
        (4, 8, 7, 8, 2),
        (4, 8, 7, 10, 1),
        (4, 8, 7, 11, 1),
        (4, 8, 7, 12, 0),
        (4, 6, 9, 14, 0),
        (5, 8, 13, 21, 1),
        (5, 8, 16, 21, 0),
        (6, 9, 14, 31, 1),
        (6, 9, 15, 31, 1),
    ]
    thresholds = [
        (4, 6, 9, 12),
        (5, 8, 16, 20),
        (6, 9, 15, 34),
        (7, 11, 18, 44),
        (8, 12, 29, 58),
    ]
    relaxed = [
        (4, 7, 9, 16, 0),
        (5, 8, 16, 24, 0),
        (6, 10, 15, 35, 0),
        (7, 11, 18, 47, 0),
        (8, 13, 17, 61, 1),
    ]
    output = []
    for n, d, J, D, v in (
        old
        + relaxed
        + [(n, d, J, D - 1, 1) for n, d, J, D in thresholds]
        + [(*x, 0) for x in thresholds]
    ):
        result, bits = character(n, d, J, D)
        require(result == v, 'specified exact integral constant-term ideal')
        output.append(
            {'parameters': [n, d, J, D], 'valuation': result, 'precision': bits}
        )
    profiles = json.loads((pi.BASE / 'newton_degrees.json').read_text())
    for case in profiles:
        indices = modular_profile(*case['parameters'], case['prime'])
        require(indices == case['indices'], 'retained finite rational degree profile')
    return {'ideals': output, 'profiles': len(profiles), 'degree34': degree34_lift()}
