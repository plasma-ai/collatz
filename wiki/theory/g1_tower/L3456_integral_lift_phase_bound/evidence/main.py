# evidence: full
"""Rational dual certificates for every lift, and explicit finite repairs."""

import importlib.util
import json
import math
from fractions import Fraction as F
from pathlib import Path

from flint import fmpq_mat
from tools import Checker, evidence_parser

AREA = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
_spec = importlib.util.spec_from_file_location(
    'contact_exact', AREA / 'L3453_contact_defect_image_update/evidence/util/exact.py'
)
ex = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ex)


def duals(J):
    G = fmpq_mat([[ex.dot(u, v) for v in J] for u in J]).inv()
    ys = []
    for i in range(len(J)):
        y = [
            sum(
                F(int(G[i, j].numerator), int(G[i, j].denominator)) * J[j][k]
                for j in range(len(J))
            )
            for k in range(len(J[0]))
        ]
        ex.check(
            [ex.dot(y, v) for v in J] == [int(i == j) for j in range(len(J))],
            'exact rational dual in the kernel span',
        )
        ys.append(y)
    return ys


def bounds(row, weights, ys):
    heights, costs = [], []
    for y in ys:
        frac = ex.dot(y, row) % 1
        delta = min(frac, 1 - frac)
        heights.append(delta / sum(map(abs, y)))
        costs.append(delta / max(abs(z) / w for z, w in zip(y, weights)))
    return max(heights), max(costs)


def main():
    evidence_parser(__doc__).parse_args()
    checker = Checker(quiet=True)
    ex.CHECKER = checker
    source = ex.burst(306)
    rec = json.loads((HERE / 'assets/burst_dual.json').read_text())
    J = rec['evaluation_kernel_basis']
    low = [ex.divide_factor(r, 80) for r in J]
    ex.full_check(low, source, 79, 153)
    for row in J:
        ex.pair_check(row, source, 80, 153)
        ex.check(ex.evaluate(row, 80) == [0, 0], 'full evaluation kernel row')
    ex.check(
        [max(map(abs, r)).bit_length() for r in J] == [51, 51, 51, 92, 93, 157, 160],
        'declared long kernel directions',
    )
    ys = duals(J)
    weights = ex.weights(80, 1, 27)
    strip = json.loads(
        (
            AREA / 'L3455_real_tail_lift_bound/evidence/assets/burst_80_153.json'
        ).read_text()
    )
    for i, row in enumerate(strip['new_lifts']):
        ex.pair_check(row, source, 80, 153)
        A, B = ex.evaluate(row, 80)
        h, c = bounds(row, weights, ys)
        ex.check(
            ex.oddpart(math.gcd(A, 27 * B)) == 1,
            'no odd bank content removes the lift obstruction',
        )
        ex.check(
            h > 2 ** (156 + i) and c > 2 ** (240 + 2 * i),
            'all integral lifts exceed the declared paid lower bounds',
        )
    ad = json.loads((HERE / 'assets/adaptive.json').read_text())
    ex.check(
        [r['extra'] for r in ad] == [16, 32, 48, 64, 96],
        'exact tested real-weight choices',
    )
    f, U, sigma = ex.finite_strip(source, 80, 153, 306)
    for r in ad:
        kappa = 28 * sigma / U * 2 ** r['extra']
        images = [ex.evaluate(row, 80) for row in r['lifts']]

        def metric(v, w):
            return (
                v[0] * w[0]
                + 27**2 * v[1] * w[1]
                + kappa * kappa * (v[0] - f * v[1]) * (w[0] - f * w[1])
            )

        ex.check(
            ex.index(images) == ex.index(strip['new_images']),
            'adaptive rows retain the full image',
        )
        ex.check(
            metric(images[0], images[0]) <= metric(images[1], images[1])
            and 2 * abs(metric(*images)) <= metric(images[0], images[0]),
            'adaptive source metric exactly reduced',
        )
        for row, (A, B) in zip(r['lifts'], images):
            ex.pair_check(row, source, 80, 153)
            _, cost = bounds(row, weights, ys)
            odd = ex.oddpart(math.gcd(A, 27 * B))
            ex.check(
                cost > 2**179 * odd,
                'adaptive real penalty fails for every lift of each tested row',
            )
    small = rec['source_choice']
    ex.pair_check(small, source, 80, 153)
    A, B = ex.evaluate(small, 80)
    content = math.gcd(A, 27 * B)
    ex.check(
        A * B > 0 and max(map(abs, small)).bit_length() == 50,
        'paid alternative source row has a positive guard',
    )
    ex.check(
        content == 6912 and ex.v2(content) == 8,
        'full bank content and its exact dyadic loss',
    )
    ex.check(
        ex.dot(weights, list(map(abs, small))) * 2**25 < 2**179 * ex.oddpart(content),
        'alternative row gives more than twenty-five bits of primitive weighted gain',
    )
    released = json.loads(
        (
            AREA / 'L3455_real_tail_lift_bound/evidence/assets/burst_80_145.json'
        ).read_text()
    )
    row = released['new_lifts'][released['chosen']]
    ex.pair_check(row, source, 80, 145)
    A, B = ex.evaluate(row, 80)
    full = ex.kernel(source, 80, 145)
    ex.full_check(full, source, 80, 145)
    ex.check(
        ex.precision(source, ex.image(full, 80)) == 164,
        'released full image common precision',
    )
    ex.check(
        not ex.bad([A, B], d=3) and max(map(abs, row)).bit_length() == 50,
        'released guarded lift',
    )
    ex.check(
        ex.dot(weights, list(map(abs, row))) < 2**164 * ex.oddpart(math.gcd(A, 27 * B)),
        'released guarded lift has positive primitive weighted gain',
    )
    witnesses = json.loads((HERE / 'assets/realizers.json').read_text())
    for w in witnesses.values():
        ex.realize(w['depths'], w['gaps'], w)
    w = witnesses['burst_realization']
    ex.check(
        len(w['gaps']) == 77 and w['M'].bit_length() == 384,
        'finite burst bank size and reset count',
    )
    ex.check(
        ex.prefix_series(w['depths'], w['gaps'], 306) == source,
        'all real-metric coefficients are actual source tolls',
    )
    ex.check(
        min(ex.v2(A + 27 * w['M'] * B) for A, B in strip['new_images']) == 179,
        'full source precision at the same positive bank',
    )
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
