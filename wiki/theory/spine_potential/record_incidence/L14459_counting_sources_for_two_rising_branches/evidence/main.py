"""Check the seven ternary vectors and the density inequalities in L14459.

From the repository root run
uv run --no-sync python wiki/theory/spine_potential/record_incidence/L14459_counting_sources_for_two_rising_branches/evidence/main.py

Both modes use exact arithmetic. The quick mode checks only the first
vector and the density bound given the seven multipliers. The proof
supplies the reduction to the finite operator and the projection step.
"""

from __future__ import annotations

from array import array
from fractions import Fraction as F
from itertools import product
from math import isqrt
from pathlib import Path

from tools import Checker, evidence_parser

ASSETS = Path(__file__).resolve().parent / 'assets'
ROWS = (
    (F(6), 1, 1, 288132372),
    (F(6), 4, 5, 36575350726939),
    (F(11, 2), 4, 5, 36747177510065),
    (F(11, 2), 3, 4, 4477120183304),
    (F(5), 3, 4, 4515099298188),
    (F(5), 2, 3, 253375925208),
    (F(5), 1, 2, 2503307554),
)
ORBITS = 96947


def log2_bounds(x: F) -> tuple[F, F]:
    """Enclose log2(x) by the odd series for the natural logarithm."""

    def series(y: F) -> F:
        z = (y - 1) / (y + 1)
        return 2 * sum((z**j / j for j in range(1, 50, 2)), F(0))

    exponent = x.numerator.bit_length() - x.denominator.bit_length()
    if x < F(2) ** exponent:
        exponent -= 1
    numerator = series(x / F(2) ** exponent)
    denominator = series(F(2))
    error = F(3, 3**51)
    low = exponent + numerator / (denominator + error)
    high = exponent + (numerator + error) / denominator
    unit = F(1, 10**13)
    return (low // unit) * unit, (high // unit + 1) * unit


def check_cost(checker: Checker) -> None:
    """Certify each blend by the sign of a quadratic on one closed interval."""
    low, high = log2_bounds(F(3))
    c = F(3961, 5000)
    budget = 4 * (1 - (high - 1) / c) / high
    bound = F(41189683, 10**8) * (low - 1) / c
    costs = []
    for order, u, v, num in ROWS:
        intercept = log2_bounds(F(v, u))[1]
        slope = log2_bounds(F(num, 10**8 * v**8))[1] / 4
        costs.append((1 - 1 / order, intercept, slope))
    for p in (F(836, 1000), F(880, 1000), F(955, 1000)):
        s = (1 - p) / (2 * p - 1)
        a = log2_bounds(1 / s)[1]
        b = log2_bounds(1 / (1 - s))[1]
        costs.append((F(0), a - 2 * b, 3 * b - a))

    ends = [
        F(2, 3),
        F(785, 1000),
        budget * 6 / 5,
        budget * 11 / 9,
        F(816, 1000),
        budget * 5 / 4,
        F(848, 1000),
        F(920, 1000),
        F(1),
    ]
    blends = [(0, 0), (1, 1), (1, 2), (3, 4), (3, 5), (5, 7), (6, 8), (6, 9)]
    for i, (left, right) in enumerate(blends):
        lo, hi = ends[i : i + 2]
        r, a, b = costs[left]
        t, d, e = costs[right]
        if left == right:
            feasible = r * hi <= budget
            u, v = F(0), F(1)
        else:
            feasible = t * hi <= budget <= r * lo and t < r
            u, v = budget / (r - t), -t / (r - t)
        # Weight of left entry is u/p + v.
        quadratic = e + v * (b - e)
        linear = d + v * (a - d) + u * (b - e) - bound
        constant = u * (a - d)
        points = [lo, hi]
        if quadratic < 0:
            vertex = -linear / (2 * quadratic)
            if lo < vertex < hi:
                points.append(vertex)
        maximum = max((quadratic * p + linear) * p + constant for p in points)
        checker.check(f'density interval {i}', lo < hi and feasible and maximum < 0)


def orbit_rows(checker: Checker) -> tuple[array, list[int]]:
    """Index active rows in lexicographic order by their least representative."""
    labels = array('i', [-1]) * (18**3 * 16 * 27)
    reps = []
    possible = 0
    for a, b, c in product(range(18), repeat=3):
        shifts = (0, a, b, c)
        permutations = []
        for i in range(4):
            for j in (i ^ 2, i ^ 3):
                order = (i, i ^ 1, j, j ^ 1)
                prefix = 0
                for k in order[1:]:
                    prefix = 18 * prefix + (shifts[k] - shifts[i]) % 18
                factor = (1 if i < 2 else -1) * pow(2, -shifts[i], 27)
                permutations.append((prefix, factor, order))
        for mask in range(16):
            bits = tuple((mask >> k) & 1 for k in (3, 2, 1, 0))
            row = ((a * 18 + b) * 18 + c) * 16 + mask
            child, step, shift = transition(row)
            # A first step is followed by a possible second step exactly
            # when the child's first congruence holds for some allowed mask.
            residues = set()
            for t in range(16):
                if t & mask:
                    continue
                _, scale, offset = transition(child * 16 + t)
                residues.add((-offset * scale) % 3)
            for w in range(27):
                delta = step * w + shift
                if delta % 3 or (delta // 3) % 3 not in residues:
                    continue
                possible += 1
                key = 27 * row + w
                if labels[key] >= 0:
                    continue
                for prefix, factor, order in permutations:
                    digit = 0
                    for k in order:
                        digit = 2 * digit + bits[k]
                    other = (16 * prefix + digit) * 27 + (factor * w) % 27
                    labels[other] = len(reps)
                reps.append(key)
    checker.check('active rows', possible == len(labels) - labels.count(-1) == 734832)
    checker.check('orbit representatives', len(reps) == ORBITS)
    return labels, reps


def transition(row: int) -> tuple[int, int, int]:
    """Return the new triple index and the affine numerator modulo 27."""
    triple, s = divmod(row, 16)
    tail, c = divmod(triple, 18)
    a, b = divmod(tail, 18)
    bit = s >> 3
    a = (a + bit - ((s >> 2) & 1)) % 18
    b = (b + bit - ((s >> 1) & 1)) % 18
    c = (c + bit - (s & 1)) % 18
    return (a * 18 + b) * 18 + c, 2 << bit, -1 - (1 << a) + (1 << b) + (1 << c)


def check_vectors(checker: Checker, quick: bool) -> None:
    """Compare the operator to every supplied integer entry."""
    labels, reps = orbit_rows(checker)
    vectors = []
    for i, (order, u, v, num) in enumerate(ROWS[:1] if quick else ROWS):
        path = ASSETS / f'vector{i}.txt'
        vector = list(map(int, path.read_text().splitlines()))
        valid = len(vector) == ORBITS and min(vector) > 0
        checker.check(f'vector {i} entries', valid)
        if not valid:
            return
        power = order.numerator
        weights = [(10**8 * u**j * v ** (8 - j)) ** power for j in range(9)]
        vectors.append((power, weights, num, vector))
    passed = 0
    for index, key in enumerate(reps):
        row, w = divmod(key, 27)
        mask = row % 16
        child, scale, offset = transition(row)
        base = (scale * w + offset) // 3 % 9
        children = [[], [], []]
        for t in range(16):
            if mask & t:
                continue
            start = (child * 16 + t) * 27 + base
            for j in range(3):
                label = labels[start + 9 * j]
                if label >= 0:
                    children[j].append(label)
        for power, weights, num, vector in vectors:
            sums = [sum(vector[k] for k in group) for group in children]
            if power == 11:
                value = sum(isqrt(x**11 - 1) + 1 for x in sums if x) ** 2
            else:
                value = sum(x**power for x in sums)
            passed += (
                weights[4 + mask.bit_count()] * value <= (num * vector[index]) ** power
            )
    checker.check(
        'operator comparisons', passed == ORBITS * len(vectors), f'{passed} passed'
    )


def main() -> int:
    """Verify the density intervals and the finite operator."""
    args = evidence_parser('Check the ternary bounds on rising paths.').parse_args()
    checker = Checker()
    check_cost(checker)
    check_vectors(checker, args.quick)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
