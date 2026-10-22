"""Exact balanced-convolution controls; default and --quick agree.

Run from the repository root with uv run --no-sync python and this path.
All words through length 12, both conductor signs, and no external data.
The tests corroborate identities, not the open phase estimate. Centered
pair controls, the repetition consumer, crossing slices, unit-rotation
compensation, and exact failed-supplier witnesses are included. Expected
runtime: several seconds. Coarse shadow controls also check every positive
start through 200000, the last-ones cut and rational kernel constants;
compact controls check the exact positive joint formula, scalar
relaxation and fixed-endpoint inverse transfer. Minimum-floor controls
check the literal subset, complete first-return decomposition and the
nondecreasing band-potential obstruction. They establish neither
a strict phase gain nor a cycle theorem. Proportional-prefix controls
check the exact length normalization, fractional moments, uncapped
geometry and the distinction between first entrances and endpoint returns.
Periodic-repair controls retain actual endpoint fibers, signed differences,
varying-clock catalog boundaries and the scoped repeated-surgery obstruction.
Basin-repair controls add a complete rational lower-basin certificate,
independent clocks, fixed-word inverse pumping and fresh-address height tests.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction
from itertools import product
from math import comb

from util.basin_repair_checks import basin_repair_checks
from util.coarse_shadow_checks import coarse_shadow_checks
from util.compact_phase_checks import compact_phase_checks, inverse_transfer_checks
from util.crossing_checks import (
    correlation_counterexample,
    crossing_checks,
    crossing_controls,
    entropy_checks,
    first_difference_checks,
    repeated_graph_checks,
)
from util.folded_crossing_checks import folded_crossing_checks
from util.minimum_floor_checks import minimum_floor_checks
from util.mixed_capacity_checks import mixed_capacity_checks
from util.pair_checks import (
    center_sign_check,
    deep_multiplier_check,
    interval_obstruction_check,
    pair_identity_checks,
    peak_check,
    recurrence_check,
)
from util.periodic_repair_checks import periodic_repair_checks
from util.proportional_prefix_checks import proportional_prefix_checks
from util.unit_checks import longer_exchange_checks, unit_rotation_checks

from tools import Checker, evidence_parser


def carry(word: tuple[int, ...]) -> int:
    """Compose the literal affine branch numerators."""
    c = 0
    for i, bit in enumerate(word):
        c = 3**bit * c + bit * 2**i
    return c


def literal(x: int, length: int) -> tuple[int, tuple[int, ...]]:
    """Return the actual shortcut endpoint and parity word."""
    bits = []
    for _ in range(length):
        b = x % 2
        bits.append(b)
        x = (3 * x + 1) // 2 if b else x // 2
    return x, tuple(bits)


def main() -> int:
    """Check the stated finite cells and hypothesis controls."""
    evidence_parser(__doc__).parse_args()
    checks = Checker()
    laws = {}
    rotations = True
    for a in range(13):
        for k in range(a + 1):
            laws[a, k] = []
        for w in product((0, 1), repeat=a):
            k, c = sum(w), carry(w)
            laws[a, k].append(c)
            if a:
                rotated = w[1:] + w[:1]
                rotations &= 2 * carry(rotated) == 3**w[0] * c + w[0] * (2**a - 3**k)

    injection = support = convolution = residue = actual = True
    mutation_detected = False
    nontrivial = []
    for length in range(1, 13):
        a, b = length // 2, length - length // 2
        for k in range(length + 1):
            values = laws[length, k]
            injection &= len(set(values)) == comb(length, k)
            support &= max(values) == 2 ** (length - k) * (3**k - 2**k)
            merged = Counter()
            wrong = Counter()
            for j in range(max(0, k - b), min(a, k) + 1):
                for u in laws[a, j]:
                    for v in laws[b, k - j]:
                        merged[3 ** (k - j) * u + 2**a * v] += 1
                        wrong[3 ** (k - j) * u + 2**b * v] += 1
            convolution &= merged == Counter(values)
            mutation_detected |= wrong != Counter(values)
            delta = 2**length - 3**k
            if delta == 0:
                continue
            d = abs(delta)
            direct = sum(c % d == 0 for c in values)
            from_merge = sum(n for c, n in merged.items() if c % d == 0)
            # Sum over nonzero characters, by exact root-of-unity orthogonality.
            signed_numerator = sum(d - 1 if c % d == 0 else -1 for c in values)
            residue &= direct == from_merge
            residue &= signed_numerator + len(values) == d * direct
            if delta > 0 and k:
                for w in product((0, 1), repeat=length):
                    if sum(w) != k:
                        continue
                    c = carry(w)
                    if c % delta == 0:
                        x = c // delta
                        actual &= literal(x, length) == (x, w)
                        if x not in (1, 2):
                            nontrivial.append((length, k, w, x))
    checks.check('carry injection and exact maximum on every finite cell', injection and support)
    checks.check('balanced conditional convolution on every finite cell', convolution)
    checks.check('closing incidence and signed group-ring orthogonality', residue)
    checks.check('rotation identity with the signed conductor', rotations)
    checks.check('integral positive fixed points have actual branch parities', actual)
    checks.check('no nontrivial positive cycle in this finite test', not nontrivial, str(nontrivial[:2]))
    checks.check('mutation: replacing 2^a by 2^b is detected', mutation_detected)

    weights = [Fraction(comb(3, j) * comb(3, 3 - j), comb(6, 3)) for j in range(4)]
    checks.check('three-plus-three split includes both singleton fibers',
                 weights == [Fraction(n, 20) for n in (1, 9, 9, 1)]
                 and [c for c in laws[6, 3] if c % 37 == 0] == [74, 37])
    checks.check('top-peel support is not a three-term arithmetic progression',
                 sorted(laws[3, 1]) == [1, 2, 4] and 1 + 4 != 2 * 2)
    checks.check('translation preserves the profile but changes the zero phase',
                 sum(c % 5 == 0 for c in laws[3, 1]) == 0
                 and sum((c - 1) % 5 == 0 for c in laws[3, 1]) == 1)
    end, twin = literal(-17, 11)
    checks.check('negative-conductor twin remains an actual negative cycle',
                 end == -17 and sum(twin) == 7 and 2**11 - 3**7 == -139
                 and carry(twin) == 2363)
    checks.check('exact entropy and nontrivial-cycle strip comparisons',
                 7**700 < 2**1493 * 3**300 and 10**4 < 2**7 * 3**4)
    for label, passed in pair_identity_checks().items():
        checks.check(label, passed)
    checks.check('signed pair recurrence at four global moduli', recurrence_check())
    checks.check('explicit even deep-conductor repetition multiplier', deep_multiplier_check())
    checks.check('full-order positive phase peaks with exact rational bounds', peak_check())
    checks.check('all-frequency interval obstruction and actual avoiding family',
                 interval_obstruction_check())
    checks.check('profile type counts do not determine the center sign', center_sign_check())
    for label, passed in crossing_checks().items():
        checks.check(label, passed)
    checks.check('uniform crossing-tail entropy on both finite cut ranges', entropy_checks())
    checks.check('first-disagreement factorization, weights and exact binary depth',
                 first_difference_checks())
    checks.check('unequal-cut repeated-word graph retains its half-cell closure',
                 repeated_graph_checks())
    checks.check('actual CRT near-zero bands can have positive correlation',
                 correlation_counterexample())
    checks.check('crossing slice preserves the trivial and negative controls and actual phase',
                 crossing_controls())
    for label, passed in unit_rotation_checks().items():
        checks.check(label, passed)
    for label, passed in longer_exchange_checks().items():
        checks.check(label, passed)
    for label, passed in folded_crossing_checks().items():
        checks.check(label, passed)
    for label, passed in mixed_capacity_checks().items():
        checks.check(label, passed)
    for label, passed in coarse_shadow_checks().items():
        checks.check(label, passed)
    for label, passed in compact_phase_checks().items():
        checks.check(label, passed)
    for label, passed in inverse_transfer_checks().items():
        checks.check(label, passed)
    for label, passed in minimum_floor_checks().items():
        checks.check(label, passed)
    for label, passed in proportional_prefix_checks().items():
        checks.check(label, passed)
    for label, passed in periodic_repair_checks().items():
        checks.check(label, passed)
    for label, passed in basin_repair_checks().items():
        checks.check(label, passed)
    return checks.finish()


if __name__ == '__main__':
    raise SystemExit(main())
