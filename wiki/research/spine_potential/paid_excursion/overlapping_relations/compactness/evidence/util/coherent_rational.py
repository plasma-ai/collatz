"""Exact finite arithmetic controls; no asymptotic upper estimate. Invoked by the owning evidence/main.py, with all checks active under -O."""

import json
from fractions import Fraction as F
from math import lcm, log2
from flint import fmpq_mat
from native import PARENT_ASSETS
from first_tests import (
    HERE,
    dot,
    fq,
    fraction,
    kernel_basis,
    orbit,
    primitive_rows,
    raw_rows,
    require,
)


def main():
    witness = json.loads((PARENT_ASSETS / 'weighted_chain.json').read_text())['forward']
    m, h0, end = (witness['m'], 10, 26)
    X, powers, carries, odds = orbit(m, 2 * end + 12)
    current = [F(v, 16**h0) for v in witness['initial']]
    radius = F(17, 256)
    initial_cost = sum(
        (abs(v) * 3 ** odds[j] * radius**j for j, v in enumerate(current))
    )
    total_charge = F(0)
    records = []
    previous_cost = initial_cost
    for h in range(h0, end):
        K = h + 9
        current += [F(0)] * (K + 1 - len(current))
        A = primitive_rows(raw_rows(carries, odds, h + 1, K))
        require(dot(X, current) == 1, 'old original source')
        require(all((dot(row, current) == 0 for row in A[:h])), 'old rows')
        basis = kernel_basis(A[:h] + [X[: K + 1]])
        W = [3 ** odds[j] * 17**j * 256 ** (K - j) for j in range(K + 1)]
        WB = [[v * w for v, w in zip(row, W)] for row in basis]
        gram = [[dot(a, b) for b in WB] for a in WB]
        f = [dot(A[h], row) for row in basis]
        coeff = fmpq_mat([[fq(v) for v in row] for row in gram]).inv() * fmpq_mat(
            [[fq(v)] for v in f]
        )
        alpha = [fraction(coeff[i, 0]) for i in range(len(basis))]
        pi = [sum((t * row[j] for t, row in zip(alpha, WB))) for j in range(K + 1)]
        pi2 = dot(pi, pi)
        target = -dot(A[h], current)
        require(pi2 > 0 or target == 0, 'correction is admitted over Q')
        correction = (
            [target * p / (pi2 * w) for p, w in zip(pi, W)]
            if target
            else [F(0)] * (K + 1)
        )
        require(dot(X, correction) == 0, 'source-zero correction')
        require(
            all((dot(row, correction) == 0 for row in A[:h])), 'old rows of correction'
        )
        require(dot(A[h], correction) == target, 'new row of correction')
        current = [u + v for u, v in zip(current, correction)]
        require(dot(X, current) == 1, 'source preserved')
        require(all((dot(row, current) == 0 for row in A)), 'all rows')
        charge = sum((abs(v) * w for v, w in zip(correction, W))) / 256**K
        total_charge += charge
        cost = sum((abs(v) * w for v, w in zip(current, W))) / 256**K
        require(
            cost <= initial_cost + total_charge, 'initial boundary plus full charges'
        )
        denominator = lcm(*(v.denominator for v in current))
        integer_vector = [int(v * denominator) for v in current]
        require(dot(X, integer_vector) == denominator, 'actual integer source')
        require(denominator % 16 ** (h + 1) == 0, 'original terminal divisibility')
        for i in range(h + 2):
            value = sum(
                (
                    F(integer_vector[j] * 3 ** odds[j] * X[i + j], 3 ** odds[i + j])
                    for j in range(K + 1)
                )
            )
            require(value == F(denominator, 16**i), 'complete transported value')
        records.append(
            {
                'old_h': h,
                'K': K,
                'endpoint': X[h + 1 + K],
                'source_bits': denominator.bit_length(),
                'charge': str(charge),
                'cost': str(cost),
                'charge_log2': log2(charge) if charge else None,
                'cost_log2': log2(cost),
                'cost_increased': cost > previous_cost,
            }
        )
        previous_cost = cost
    result = {
        'm': m,
        'h0': h0,
        'final_height': end,
        'radius': str(radius),
        'initial_cost': str(initial_cost),
        'total_charge': str(total_charge),
        'final_source': denominator,
        'final_vector': integer_vector,
        'records': records,
    }
    return result
    pass
    for index in (0, 5, 10, 15):
        row = records[index]
        pass
