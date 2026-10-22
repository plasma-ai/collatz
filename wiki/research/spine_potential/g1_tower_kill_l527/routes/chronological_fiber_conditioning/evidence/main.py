"""Exact finite evidence for chronological fiber conditioning.

Run from the repository root with ``uv run --no-sync python`` and this path.
The default checks all binary words of lengths 3 through 7, natural seeds
1 through 100, all length-4 two-column sums, three periodic contact spaces,
and the printed mixed-sign and zero-angle witnesses. Arithmetic is exact
integer/Fraction, dependencies are stdlib and the repository Checker.
No external inputs, threads or output files; expected runtime under 15 seconds.
This does not prove the infinite selector, DIV*/TENDING construction or GT import.
The --mutation option deliberately damages the retained mixed-sign witness.
"""

from __future__ import annotations

from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import gcd, lcm

from tools import Checker, evidence_parser


def data(
    word: tuple[int, ...], u: int
) -> tuple[list[int], list[list[F]], list[list[int]]]:
    """Construct both the unscaled contact matrix and its primitive integer rows."""
    counts = [0]
    for bit in word:
        counts.append(counts[-1] + bit)
    raw = []
    integer = []
    for h in range(len(word) - u):
        row = [
            F(word[b + h], 3 ** (counts[b + h + 1] - counts[b]))
            for b in range(1, u + 1)
        ]
        raw.append(row)
        if any(row):
            scale = lcm(*(x.denominator for x in row))
            integer.append([int(scale * x) for x in row])
    return counts, raw, integer


def kernel(matrix: list[list[int]], width: int) -> list[list[int]]:
    """Return a primitive integer basis of the rational kernel by exact elimination."""
    rows = [list(map(F, row)) for row in matrix]
    pivots = []
    for col in range(width):
        pivot = next((i for i in range(len(pivots), len(rows)) if rows[i][col]), None)
        if pivot is None:
            continue
        index = len(pivots)
        rows[index], rows[pivot] = rows[pivot], rows[index]
        value = rows[index][col]
        rows[index] = [x / value for x in rows[index]]
        for i in range(len(rows)):
            if i != index and rows[i][col]:
                value = rows[i][col]
                rows[i] = [
                    x - value * y for x, y in zip(rows[i], rows[index], strict=True)
                ]
        pivots.append(col)
    basis = []
    for free in range(width):
        if free in pivots:
            continue
        row = [F(0)] * width
        row[free] = F(1)
        for i, pivot in enumerate(pivots):
            row[pivot] = -rows[i][free]
        scale = lcm(*(x.denominator for x in row))
        result = [int(x * scale) for x in row]
        common = gcd(*result)
        basis.append([x // common for x in result])
    return basis


def affine(word: tuple[int, ...], seed: int) -> list[F]:
    """Follow prescribed branches; this makes no integrality assumption."""
    states = [F(seed)]
    for bit in word:
        states.append((3**bit * states[-1] + bit) / 2)
    return states


def pair(
    word: tuple[int, ...], weights: list[int]
) -> tuple[list[int], list[int], list[F]]:
    """Reconstruct P,Q and every coefficient of QF below the tested order."""
    u = len(weights)
    counts, _, _ = data(word, u)
    q = [0] * u
    for b, weight in enumerate(weights, 1):
        q[u - b] = 3 ** counts[b] * weight
    series = [F(bit, 3 ** counts[i + 1]) for i, bit in enumerate(word)]
    convolution = [
        sum((q[j] * series[i - j] for j in range(min(i + 1, u))), F(0))
        for i in range(len(word))
    ]
    if any(x.denominator != 1 for x in convolution[:u]):
        raise ValueError('nonintegral low coefficient in chronological reconstruction')
    return [int(x) for x in convolution[:u]], q, convolution


def evaluate(poly: list[int]) -> int:
    """Evaluate an integer polynomial at 2."""
    return sum(c * 2**i for i, c in enumerate(poly))


def dot(left: list[int] | list[F], right: list[int] | list[F]) -> F:
    """Exact dot product, rejecting an interface length mismatch."""
    return sum((x * y for x, y in zip(left, right, strict=True)), F(0))


def general_contacts(check: Checker) -> None:
    """Check reconstruction and the mass identity across a fully stated finite domain."""
    words = vectors = 0
    valid = True
    for length in range(3, 8):
        u = (3 * length + 4) // 5
        r = length - u
        for word in product((0, 1), repeat=length):
            counts, raw, integer = data(word, u)
            words += 1
            for weights in kernel(integer, u):
                vectors += 1
                p, q, convolution = pair(word, weights)
                valid &= all(dot(row, weights) == 0 for row in raw)
                valid &= all(x == 0 for x in convolution[u:])
                valid &= sum(weights) == sum(
                    F(weight, 3 ** (counts[b + r] - counts[b]))
                    for b, weight in enumerate(weights, 1)
                )
                for seed in (1, 7):
                    states = affine(word, seed)
                    valid &= evaluate(p) + seed * evaluate(q) == 2**u * dot(
                        weights, states[1 : u + 1]
                    )
    check.check('all short-word contact, integrality and mass identities', valid)
    check.check(
        'short-word coverage is nonempty and complete', words == 248 and vectors > words
    )
    print(f'coverage: {words} words, {vectors} kernel-basis rows')


def natural_graph(check: Checker) -> None:
    """Check the modular graph and its exact-value upgrade in small paid boxes."""
    u, r = 6, 8
    valid = True
    paid_boxes = collisions = 0
    for seed in range(1, 101):
        states = [seed]
        word_list = []
        for _ in range(u + r):
            bit = states[-1] % 2
            word_list.append(bit)
            states.append((3**bit * states[-1] + bit) // 2)
        word = tuple(word_list)
        counts, raw, integer = data(word, u)
        for b in range(1, u + 1):
            reconstructed = -sum(2**h * raw[h][b - 1] for h in range(r)) + F(
                2**r * states[b + r], 3 ** (counts[b + r] - counts[b])
            )
            valid &= reconstructed == states[b]
        paid = seed * sum(affine(word, 1)[1 : u + 1]) < 2**r
        paid_boxes += int(paid)
        values: dict[tuple[F, ...], int] = {}
        for point_tuple in product((0, 1), repeat=u):
            point = list(point_tuple)
            image = tuple(dot(row, point) for row in integer)
            value = int(dot(states[1 : u + 1], point))
            if image in values:
                collisions += 1
                valid &= (value - values[image]) % 2**r == 0
                if paid:
                    valid &= value == values[image]
            else:
                values[image] = value
    check.check('natural modular graph and paid exact-value fibers', valid)
    check.check(
        'natural graph exercises paid boxes and collisions',
        paid_boxes > 0 and collisions > 0,
    )
    print(
        f'coverage: 100 natural prefixes, {paid_boxes} paid boxes, {collisions} collisions'
    )


def swap_classification(check: Checker) -> None:
    """Compare column sums and count-path multisets independently at length four."""
    columns = []
    histories = []
    for word in product((0, 1), repeat=4):
        count = 0
        col, hist = [], [0]
        for bit in word:
            count += bit
            col.append(F(bit, 3**count))
            hist.append(count)
        columns.append(col)
        histories.append(hist)
    by_column: dict[tuple[F, ...], set[tuple[tuple[int, int], ...]]] = defaultdict(set)
    by_counts: dict[tuple[tuple[int, int], ...], set[tuple[F, ...]]] = defaultdict(set)
    multiplicities: dict[tuple[F, ...], int] = defaultdict(int)
    for a, b in combinations_with_replacement(range(16), 2):
        col = tuple(x + y for x, y in zip(columns[a], columns[b], strict=True))
        hist = tuple(
            tuple(sorted((x, y)))
            for x, y in zip(histories[a], histories[b], strict=True)
        )
        by_column[col].add(hist)
        by_counts[hist].add(col)
        multiplicities[col] += 1
    check.check(
        'all length-four pair sums match exactly the count-path multisets',
        all(len(x) == 1 for x in by_column.values())
        and all(len(x) == 1 for x in by_counts.values())
        and max(multiplicities.values()) > 1,
    )


def periodic_spaces(check: Checker) -> None:
    """Check every basis row in three exact periodic rational contact spaces."""
    valid = True
    vectors = 0
    for k, p in ((3, 5), (5, 8), (12, 19)):
        period = (1,) * k + (0,) * (p - k)
        word = period * 3
        u = 2 * p
        _, _, integer = data(word, u)
        for weights in kernel(integer, u):
            vectors += 1
            _, q, convolution = pair(word, weights)
            valid &= all(x == 0 for x in convolution[u:])
            remainder = q.copy()
            for j in range(len(q) - 1, p - 1, -1):
                value = remainder[j]
                remainder[j] = 0
                remainder[j - p] += value * 3**k
            valid &= all(x == 0 for x in remainder)
            ratio = max(F(3**k, 2**p), F(2**p, 3**k)) ** 2
            bound = (ratio - 1) / (ratio + 1)
            valid &= abs(evaluate(q)) <= bound * sum(
                abs(x) * 2**j for j, x in enumerate(q)
            )
    check.check(
        'periodic kernels have the forced denominator and rational angle bound', valid
    )
    check.check('periodic space coverage', vectors == 5 + 8 + 19)


def witnesses(check: Checker, mutation: str | None) -> None:
    """Check the retained finite certificates and meaningful damaged controls."""
    word = tuple(map(int, '0011001010'))
    weights = [1, 0, 1, 0, -1, -1]
    if mutation == 'contact':
        weights[0] += 1
    _, raw, _ = data(word, 6)
    p, q, convolution = pair(word, weights)
    offset = evaluate(p) + int(mutation == 'literal')
    check.check('mixed-sign contact witness', all(x == 0 for x in convolution[6:]))
    check.check('mixed-sign positive literal form', evaluate(q) == 29 and offset == -28)
    check.check(
        'mixed-sign exact price',
        dot(list(map(abs, weights)), affine(word, 1)[1:7]) == F(175, 64),
    )
    states = affine(word, 460)
    check.check(
        'mixed-sign actual natural prefix',
        states == [460, 230, 115, 173, 260, 130, 65, 98, 49, 74, 37],
    )
    damaged = [2, 0, 1, 0, -1, -1]
    check.check(
        'damaged contact is rejected', any(dot(row, damaged) != 0 for row in raw)
    )
    word = tuple(map(int, '001101111'))
    weights = [-9, -9, -3, 8, 12]
    p, q, convolution = pair(word, weights)
    check.check(
        'zero-angle witness has nonzero literal evaluation and is too expensive',
        all(x == 0 for x in convolution[5:])
        and evaluate(q) == 0
        and evaluate(p) == 512
        and dot(list(map(abs, weights)), affine(word, 1)[1:6]) == F(139, 4),
    )


def main() -> int:
    """Run every stated finite check; failed checks survive python -O."""
    parser = evidence_parser(__doc__, quick=False)
    parser.add_argument('--mutation', choices=('contact', 'literal'))
    args = parser.parse_args()
    check = Checker()
    general_contacts(check)
    natural_graph(check)
    swap_classification(check)
    periodic_spaces(check)
    witnesses(check, args.mutation)
    return check.finish()


if __name__ == '__main__':
    raise SystemExit(main())
