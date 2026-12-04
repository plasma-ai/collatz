"""Finite clock counts and the fully specified per-edge radical majorant.

This imports neither an equidistribution theorem nor abc. The counts calibrate
a proposed inference; the displayed radical majorant has no unknown constant.
"""

import math

import gmpy2 as gp
from gmpy2 import mpz, mpq

from .model import log2, require
from .place_separation import cap, v


def run(checker, fixtures):
    results = {}
    for name in ('slow_256', 'clock_120', 'clock_160'):
        path = fixtures[name]
        counts = {p: 0 for p in (3, 5, 10)}
        expected = {p: mpq(0) for p in counts}
        least = []
        for i, (_, k, _) in enumerate(path.seq):
            upper = {
                p: min(1 << 16, max(2, int(gp.iroot(mpz(1) << (p * k), 100)[0])))
                for p in counts
            }
            half = mpz(1) << k
            modulus = 2 * half
            ceiling = cap(checker, k)
            probability = mpq(v(checker, k), half)
            residue = 9 * path.m[i] % modulus
            first = None
            # Precompute the exact toll ceiling. Testing c<=ceiling avoids
            # raising each candidate residue to the thousandth power.
            for d in range(2, (1 << 16) + 1):
                c = -residue % half
                if 0 < c <= ceiling and c % 3 and (residue + c) % modulus == half:
                    if first is None:
                        first = d
                    for p in counts:
                        if d <= upper[p]:
                            counts[p] += 1
                if d >= max(upper.values()) and first is not None:
                    break
                residue = residue * 3 % modulus
            require(
                checker,
                'least-hit calibration found a hit within its stated bound',
                first is not None,
            )
            least.append(math.log2(first) / k)
            for p in counts:
                expected[p] += (upper[p] - 1) * probability
        violations = []
        margins = []
        for i, (_, k, c) in enumerate(path.seq):
            left = path.m[i + 1] << k
            base = 6 * path.m[i] * path.m[i + 1] * c
            if left**100 > base**101:
                violations.append(i)
            margins.append(log2(left) - 1.01 * log2(base))
        least.sort()
        results[name] = dict(
            counts={
                str(p / 100): dict(observed=counts[p], expected=float(expected[p]))
                for p in counts
            },
            least_D_log2_over_K=dict(
                min=least[0], median=least[len(least) // 2], max=least[-1]
            ),
            radical_majorant=dict(
                eps='1/100',
                omitted_additive_constant=True,
                violating_edge_indices=violations,
                maximum_shortfall=max(margins),
            ),
        )
    return results
