"""Test a bounded-ratio current-weight repair on the completed prefix cells.

This uses existing exact cylinder outputs, not new orbit samples. It tests
whether comparability of the two current weights alone would imply the
observed prefix-pair contraction, when the next-depth phases coalesce.
"""

from collections import defaultdict
from fractions import Fraction
import json

from locations import OUTPUT as HERE


def need(p, message):
    if not p:
        raise RuntimeError(message)


def code_cost(code):
    return sum(2 + int(bit) for bit in bin(code)[3:])


def collect(obj, ell):
    cells = defaultdict(dict)
    for prefix, r, d, w, *a in obj['profiles'][ell]['phase_rows']:
        if r == 4 or code_cost(prefix) == ell:
            continue
        if r in cells[prefix]:
            ow, oa = cells[prefix][r]
            need(oa == a, 'overshoot coalesces next-depth phases')
            cells[prefix][r] = [ow + w, a]
        else:
            cells[prefix][r] = [w, a]
    return {p: c for p, c in cells.items() if set(c) == {8, 12}}


def weighted_profile(cell, ratio):
    return [ratio * cell[8][1][h] + cell[12][1][h] for h in range(4)]


objects = [json.loads((HERE / f'completion_{b}.json').read_text()) for b in (60, 91)]
tests = []
for kappa in (Fraction(1), Fraction(5, 4), Fraction(3, 2), Fraction(2)):
    total = failures = 0
    witness = None
    max_actual_imbalance = Fraction(1)
    for ell in range(12):
        cells = [collect(o, ell) for o in objects]
        for left_code, left in cells[0].items():
            for right_code, right in cells[1].items():
                actual = [Fraction(c[8][0], c[12][0]) for c in (left, right)]
                if any(r < 1 / kappa or r > kappa for r in actual):
                    continue
                if any(
                    weighted_profile(c, r)[0] == 0
                    for c, r in zip((left, right), actual)
                ):
                    continue
                total += 1
                max_actual_imbalance = max(
                    max_actual_imbalance, *actual, *(1 / r for r in actual)
                )
                bounds = []
                for c in (left, right):
                    values = [weighted_profile(c, r) for r in (1 / kappa, kappa)]
                    bounds.append(
                        max((Fraction(v[3], v[0]), v) for v in values if v[0])
                    )
                excess = 27 * bounds[0][0] * bounds[1][0]
                if excess > 1:
                    failures += 1
                    if witness is None:
                        witness = dict(
                            ell=ell,
                            prefixes=[left_code, right_code],
                            actual_ratios=[str(r) for r in actual],
                            cells=[left, right],
                            maximal_scaled_ratio=str(excess),
                        )
    tests.append(
        dict(
            kappa=str(kappa),
            tested=total,
            failures=failures,
            max_actual_imbalance=str(max_actual_imbalance),
            first_failure=witness,
        )
    )
out = dict(
    tests=tests, scope='Complete prefix overshoot cells in bands60/91, ell0..11.'
)
(HERE / 'current_comparison_result.json').write_text(json.dumps(out, indent=2) + '\n')
print(json.dumps(out, indent=2))
