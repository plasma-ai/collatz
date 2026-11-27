"""Exact finite arithmetic controls; no asymptotic upper estimate. Invoked by the owning evidence/main.py, with all checks active under -O."""

import json
from fractions import Fraction as F
from itertools import combinations
from math import log2
from flint import fmpq, fmpq_mat
from energy_tests import HERE, check, dot


def matrix(rows):
    return fmpq_mat([[fmpq(v.numerator, v.denominator) for v in row] for row in rows])


def main():
    N, height = (520, 4)
    odds, gamma, hs = ([0], [F(1)], [])
    for n in range(N):
        rare = n > 0 and n & n - 1 == 0
        a, b = (4, 65) if rare else (3, 19)
        odds.append(odds[-1] + a)
        h = F(16**n * b, 3 ** odds[-1])
        hs.append(h)
        gamma.append(gamma[-1] + h)
    C = [gamma[:12]] + [hs[i : i + 12] for i in range(height)]
    fixed = None
    for columns in combinations(range(12), height + 1):
        square = matrix([[row[j] for j in columns] for row in C])
        if square.det():
            fixed = list(columns)
            inverse = square.inv()
            break
    check(fixed is not None, 'independent correction columns')
    results = []
    for exponent, windows in [
        (0, [(16, 64), (32, 128), (64, 256)]),
        (1, [(8, 64), (16, 256), (32, 512)]),
        (2, [(16, 64), (32, 128), (64, 256)]),
    ]:
        for J, K in windows:
            u2 = [F((j + 1) ** exponent) for j in range(K + 1)]
            normalizer = sum((gamma[j] ** 2 / u2[j] for j in range(J, K + 1)))
            beta = [F(0)] * (K + 1)
            for j in range(J, K + 1):
                beta[j] = gamma[j] / (u2[j] * normalizer)
            check(dot(beta, gamma[: K + 1]) == 1, 'tail source before correction')
            residuals = [dot(beta, hs[i : i + K + 1]) for i in range(height)]
            target = matrix([[F(0)]] + [[-v] for v in residuals])
            correction = inverse * target
            for k, j in enumerate(fixed):
                beta[j] += F(str(correction[k, 0]))
            check(dot(beta, gamma[: K + 1]) == 1, 'full source after correction')
            check(
                all((dot(beta, hs[i : i + K + 1]) == 0 for i in range(height))),
                'all finite original rows after correction',
            )
            cost = sum((w * b * b for w, b in zip(u2, beta)))
            critical_l1 = sum(map(abs, beta))
            source_on_fixed = sum((beta[j] * gamma[j] for j in fixed))
            check(source_on_fixed == 0, 'correction preserves original source exactly')
            rec = {
                'u_squared_exponent': exponent,
                'J': J,
                'K': K,
                'squared_cost': str(cost),
                'log2_norm': log2(cost) / 2,
                'critical_l1': str(critical_l1),
                'fixed_coefficient_mass': str(sum((abs(beta[j]) for j in fixed))),
                'largest_row_residual_before': str(max(residuals)),
                'fixed_columns': fixed,
                'tail_normalizer': str(normalizer),
                'fixed_corrections': [str(beta[j]) for j in fixed],
            }
            results.append(rec)
            pass
    output = {
        'standing': 'Formal aperiodic literal word; no ordinary-positive admission',
        'height': height,
        'word': '1111 at positive powers of two, 1110 elsewhere',
        'real_start': 1,
        'witness_formula': 'beta_j=Gamma_j/((j+1)^e Z) on J<=j<=K, zero elsewhere, plus the listed fixed-column corrections; e is u_squared_exponent and Z is tail_normalizer',
        'cases': results,
    }
    return output
