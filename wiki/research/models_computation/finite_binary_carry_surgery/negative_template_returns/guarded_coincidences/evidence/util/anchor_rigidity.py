"""Exact finite-scale terminal input-anchor uniqueness and excess charge.

Near pairs of allowed core times 2^e 3^f are reduced by their common smooth
factor. Above a small explicit bound, the remaining powers are separated:
one side is s*2^e, the other t*3^f. Merging those two monotone sequences is
linear in the bit scale, rather than enumerating all boundary integers.
"""

from __future__ import annotations

from fractions import Fraction as F

from .common import require
from .terminal_blocks import LN2, LN3, PHASES, S, length_floor, row_count, w


def core(n: int) -> int:
    """Remove all factors two and three from a positive integer."""
    for p in (2, 3):
        while n % p == 0:
            n //= p
    return n


def ambiguous_pair_test(k: int, small_verify: bool = False) -> dict[str, object]:
    """Check every possible large-row ambiguity by reduced power merging."""
    maximum = 2**k + 136
    differences = {abs(a - b) for a in PHASES for b in PHASES if a != b}
    smooth = []
    a = 1
    while a <= 135:
        b = a
        while b <= 135:
            smooth.append(b)
            b *= 3
        a *= 2
    smooth.sort()
    near = set()
    comparisons = 0
    for s in S:
        for t in S:
            u, v = (s, t)
            e = f = 0
            while min(u, v) <= maximum:
                comparisons += 1
                d = abs(u - v)
                if 0 < d <= 135:
                    for g in smooth:
                        if g * d > 135:
                            break
                        U, V = (g * u, g * v)
                        if abs(U - V) not in differences:
                            continue
                        for a in PHASES:
                            x = U - a
                            if x <= 0 or x > 2**k:
                                continue
                            for b in PHASES:
                                if a != b and x + b == V:
                                    require(
                                        core(x + a) in S and core(x + b) in S,
                                        'core(x + a) in S and core(x + b) in S',
                                    )
                                    near.add((x, a, b))
                                    near.add((x, b, a))
                if u <= v:
                    u *= 2
                    e += 1
                else:
                    v *= 3
                    f += 1
    small_case_bound = 135 * 137 + 135
    if small_verify:
        expected = set()
        for x in range(small_case_bound + 1, 2**k + 1):
            anchors = [a for a in PHASES if core(x + a) in S]
            for a in anchors:
                for b in anchors:
                    if a != b:
                        expected.add((x, a, b))
        require(
            {t for t in near if t[0] > small_case_bound} == expected,
            '{t for t in near if t[0] > small_case_bound} == expected',
        )
    largest = max(near, default=(0, 0, 0))
    require(
        largest[0] < 2**71 and small_case_bound < 2**71,
        'largest[0] < 2 ** 71 and small_case_bound < 2 ** 71',
    )
    return {
        'k': k,
        'comparisons': comparisons,
        'restored_near_triples': len(near),
        'largest_separated_case': largest,
        'same_side_case_upper': small_case_bound,
        'all_ambiguous_rows_at_most': max(largest[0], small_case_bound),
        'checked_upper_bound': '2**' + str(k),
    }


def excess_threshold() -> dict[str, object]:
    """Certify the terminal boundary excess threshold."""
    V = 2**71
    alpha = (LN3[1] + F(1, 3 * V)) / LN2[0]
    K = length_floor()['K_min']
    e_lower = (2 - alpha) * K
    emin = e_lower.numerator // e_lower.denominator + 1
    theta_values = sorted({w(z + a) - (z == 2) for z in (1, 2) for a in PHASES})
    spread = max(theta_values) - min(theta_values)
    require(
        theta_values == [-1, 0, 1, 2, 3, 5] and spread == 6,
        'theta_values == [-1, 0, 1, 2, 3, 5] and spread == 6',
    )
    lo, hi = (71, 10000)
    require(
        6 * row_count(lo) < emin <= 6 * row_count(hi),
        '6 * row_count(lo) < emin <= 6 * row_count(hi)',
    )
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if 6 * row_count(mid) < emin:
            lo = mid
        else:
            hi = mid

    def record(k: int) -> dict[str, int]:
        """Record the exact boundary count and excess charge."""
        r = row_count(k)
        return {'k': k, 'boundary_count_upper': r, 'source_excess_upper': 6 * r}

    return {
        'conditional_source_excess_min': emin,
        'terminal_theta_values': theta_values,
        'last_excluded': record(lo),
        'first_not_excluded': record(hi),
    }


def run() -> dict[str, object]:
    """Check the finite anchor theorem and its conditional consequence."""
    report = {
        'small_reduction_test': ambiguous_pair_test(16, small_verify=True),
        'anchor_uniqueness': ambiguous_pair_test(10000),
        'terminal_excess_charge': excess_threshold(),
        'standing': 'author-recorded, conditional on the external 2**71 basin floor',
    }
    return report
