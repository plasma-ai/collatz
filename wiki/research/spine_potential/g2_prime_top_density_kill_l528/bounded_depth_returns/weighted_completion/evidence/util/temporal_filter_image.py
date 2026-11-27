"""Actual-source temporal-filter image versus the ordinary prefix lattice."""

from __future__ import annotations

import json
from fractions import Fraction as F
from math import gcd
from pathlib import Path

from flint import fmpq_mat, fmpz_mat
from util.temporal_filter_controls import path

EVIDENCE = Path(__file__).resolve().parents[1]
P, Q, D = 243, 128, 115


def need(ok, message):
    if not ok:
        raise ArithmeticError(message)


def image_for(y, length, k):
    ys, bits = path(y, length)
    d = length - k
    columns = [[1, ys[i]] + [bits[j + i] for j in range(k)] for i in range(d + 1)]
    matrix = fmpz_mat(columns)
    hermite, transform = matrix.hnf(transform=True)
    need(hermite == transform * matrix, 'complete integral Hermite transform')
    m = k + 2
    rank = matrix.rank()
    row = {
        'input_length': length,
        'output_length': k,
        'degree': d,
        'rank': rank,
        'required_rank': m,
    }
    if rank != m:
        return row
    basis = fmpz_mat([[hermite[i, j] for j in range(m)] for i in range(m)])
    index = abs(int(basis.det()))
    mandatory = D * Q**k
    need(index % mandatory == 0, 'ordinary prefix lattice divides entire image index')
    row.update(
        {
            'image_index': index,
            'ordinary_prefix_index': mandatory,
            'index_quotient': index // mandatory,
            'full_ordinary_prefix_image': index == mandatory,
        }
    )
    # A legal zero-prefix donor is an original integer, with its entire real size paid.
    target = Q**k * (107 * pow(Q**k, -1, D) % D)
    need(
        107 <= target < y and target % D == 107 and target % Q**k == 0,
        'actual smaller original target with known k-letter future',
    )
    rhs = fmpq_mat([[1, target] + [0] * k])
    solution = rhs * fmpq_mat(basis).inv()
    if any(solution[0, j].q != 1 for j in range(m)):
        row['zero_prefix_target_member'] = False
        return row
    coeff = [
        sum(int(solution[0, j]) * int(transform[j, i]) for j in range(m))
        for i in range(d + 1)
    ]
    need(
        sum(coeff) == 1 and sum(h * a for h, a in zip(coeff, ys)) == target,
        'source-adapted exact original target',
    )
    need(
        all(sum(h * bits[j + i] for i, h in enumerate(coeff)) == 0 for j in range(k)),
        'entire target prefix exactly legal',
    )
    A = sum(h * P**i * Q ** (d - i) for i, h in enumerate(coeff))
    # Native pullback is reconstructed from the same complete source and endpoint.
    need((36 * y - 172) % D == 0 and (36 * target - 172) % D == 0, 'native coordinates')
    z, zp = (36 * y - 172) // D, (36 * target - 172) // D
    B = Q**d * zp - A * z
    content = gcd(A, B)
    primitive = [A // content, B // content]
    precision = max(0, 7 * d - (content & -content).bit_length() + 1)
    need(A * z + B == Q**d * zp > 0, 'same fixed-seed positive raw evaluation')
    need(primitive[0] * z + primitive[1] != 0, 'same-index nonzero after all content')
    need(
        (primitive[0] * z + primitive[1]) % (2**precision) == 0,
        'remaining primitive precision',
    )
    row.update(
        {
            'zero_prefix_target_member': True,
            'target': target,
            'source': y,
            'coefficients': coeff,
            'max_coefficient_bits': max(abs(h).bit_length() for h in coeff),
            'alpha': str(F(A, Q**d)),
            'raw_z_pair': [A, B],
            'full_content': content,
            'primitive_z_pair': primitive,
            'guaranteed_primitive_precision': precision,
            'primitive_height_bits': (
                abs(primitive[0]) + abs(primitive[1])
            ).bit_length(),
            'target_residue_after_zero_prefix': target // Q**k % Q,
        }
    )
    return row


def run():
    data = json.loads((EVIDENCE / 'assets/binary_two_ended.json').read_text())['minima']
    entry = next(r for r in data if r['target'] == 107 and r['n'] == 24)
    rows = []
    for k in (1, 4, 8, 12, 16, 20, 22, 23):
        row = image_for(int(entry['source']), 48, k)
        rows.append(row)
    return rows
