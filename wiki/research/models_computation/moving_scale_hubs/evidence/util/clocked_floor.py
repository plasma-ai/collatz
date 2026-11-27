"""Verify the proposed fast-floor certificate without an optimization solver.

Every probability refers to an actual integral inverse child. Integer powers
verify both exponential majorants and the tail constant. The separate long
e=1 path tests why the conclusion retains a subset of the leaves.
"""

from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

from util.clocked_floor_law import CV, floor149, probabilities


def verify():
    cert = json.loads(
        (
            Path(__file__).resolve().parents[1] / 'assets/clocked_floor_9_4.json'
        ).read_text()
    )
    if not (cert['lambda_'] == '9/4' and cert['delta'] == '1/64'):
        raise ValueError("cert['lambda_'] == '9/4' and cert['delta'] == '1/64'")
    h = {int(m): Fraction(v) for m, v in cert['potential'].items()}
    weights = {int(e): Fraction(v) for e, v in cert['upper_weights'].items()}
    rows = probabilities()
    if not set(rows) == set(h) == set(CV):
        raise ValueError('set(rows) == set(h) == set(CV)')
    if not (min(h.values()) > 0 and min(CV.values()) == 1 and (max(CV.values()) < 16)):
        raise ValueError(
            'min(h.values()) > 0 and min(CV.values()) == 1 and (max(CV.values()) < 16)'
        )
    lower_weights = {}
    for e in range(1, 55):
        low = floor149.derive_weight(e, 21, 32)
        lower_weights[e] = low
        a, b = (low.numerator, low.denominator)
        if e == 1:
            if not a**1024 * 2**21 <= b**1024:
                raise ValueError('a ** 1024 * 2 ** 21 <= b ** 1024')
        elif not a**32 * 2 ** (21 * e) <= 3**21 * b**32:
            raise ValueError('a ** 32 * 2 ** (21 * e) <= 3 ** 21 * b ** 32')
        a, b = (weights[e].numerator, weights[e].denominator)
        if e == 1:
            if not a**8192 >= b**8192 * 2**119:
                raise ValueError('a ** 8192 >= b ** 8192 * 2 ** 119')
        elif not a**256 * 2 ** (5 * e) >= b**256 * 3**9:
            raise ValueError('a ** 256 * 2 ** (5 * e) >= b ** 256 * 3 ** 9')
    slacks = []
    for v in range(729):
        if v % 3 == 0:
            continue
        m = v % 243
        lhs = Fraction(0)
        if not sum((p for e, r, p in rows[m])) == 1:
            raise ValueError('sum((p for e, r, p in rows[m])) == 1')
        for e, r, p in rows[m]:
            residue = pow(2, e, 729) * v % 729
            if not residue % 3 == 1:
                raise ValueError('residue % 3 == 1')
            child = (residue - 1) // 3
            if not (child % 3 and child % 81 == r):
                raise ValueError('child % 3 and child % 81 == r')
            if not p * CV[m] <= lower_weights[e] * CV[child]:
                raise ValueError('p * CV[m] <= lower_weights[e] * CV[child]')
            lhs += p * weights[e] * h[child]
        if not lhs < h[m]:
            raise ValueError('lhs < h[m]')
        slacks.append((h[m] - lhs, v))
    ratio = max(h.values()) / min(h.values())
    B = 0
    while (2 * ratio) ** 64 > 2**B:
        B += 1
    if not B == cert['tail_constant'] == 67:
        raise ValueError("B == cert['tail_constant'] == 67")
    if not 3**9 < 2**16:
        raise ValueError('3 ** 9 < 2 ** 16')
    exponent = 320
    root = 2 * 3**exponent - 1
    v = root
    probability = Fraction(1)
    for i in range(exponent):
        if not v == 2 ** (i + 1) * 3 ** (exponent - i) - 1:
            raise ValueError('v == 2 ** (i + 1) * 3 ** (exponent - i) - 1')
        if not (v % 2 and v % 3):
            raise ValueError('v % 2 and v % 3')
        options = {e: p for e, r, p in rows[v % 243]}
        if 1 not in options:
            raise ValueError('1 in options')
        probability *= options[1]
        v = (2 * v - 1) // 3
    if not (v == 2**321 - 1 and v % 3):
        raise ValueError('v == 2 ** 321 - 1 and v % 3')
    if not Fraction(64) - Fraction(exponent, 32) == 54:
        raise ValueError('Fraction(64) - Fraction(exponent, 32) == 54')
    if not exponent > Fraction(9, 4) * 64 + B:
        raise ValueError('exponent > Fraction(9, 4) * 64 + B')
    if not probability < Fraction(1, 2):
        raise ValueError('probability < Fraction(1, 2)')
    v = root
    seen = set()
    for clock in range(200001):
        if v == 1:
            break
        if not v not in seen:
            raise ValueError('v not in seen')
        seen.add(v)
        v = v // 2 if v % 2 == 0 else (3 * v + 1) // 2
    else:
        raise ValueError('explicit root-resolution cap; nonperiodicity unresolved')
    if not root != 1:
        raise ValueError('root != 1')
    result = dict(
        rows=len(slacks),
        states=len(h),
        weights=len(weights),
        minimum_slack=str(min(slacks)[0]),
        minimum_at=min(slacks)[1],
        potential_ratio=str(ratio),
        tail_constant=B,
        floor_time_coefficient='9/4',
        floor_time_constant=B + 10,
        slow_leaf=dict(
            root_bits=root.bit_length(),
            budget=64,
            steps=320,
            claimed_all_leaf_bound=211,
            root_to_one=clock,
            probability_numerator_bits=probability.numerator.bit_length(),
            probability_denominator_bits=probability.denominator.bit_length(),
        ),
    )
    print(json.dumps(result))


def run_checks():
    verify()
