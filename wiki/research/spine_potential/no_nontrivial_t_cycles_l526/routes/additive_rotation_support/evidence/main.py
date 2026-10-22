"""Exact controls for additive support and its failed transport inverse.

Run from the repository root with:
uv run --no-sync python -O wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/additive_rotation_support/evidence/main.py

The full deterministic check takes a few seconds. Arithmetic is exact;
inputs resolve beside this file and no outputs are written. Small supports
are enumerated or computed by integer bitsets. Large supports are bounded
by proved capacity, never enumerated. No all-word growth theorem is tested.
"""

from __future__ import annotations

import json
from collections import Counter
from fractions import Fraction
from functools import reduce
from math import gcd
from pathlib import Path

from util.dual_heights import run_dual_heights

from tools import Checker, evidence_parser


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def primitive(word: list[int]) -> bool:
    length = len(word)
    return all(
        word != word[:d] * (length // d)
        for d in range(1, length)
        if length % d == 0
    )


def original_orbit(word: list[int]) -> tuple[int, list[int], int]:
    """Use the original prefix formula, then all exact rotation equations."""
    require(bool(word) and all(e >= 1 for e in word), 'positive word required')
    numerator = prefix = 0
    for exponent in word:
        numerator = 3 * numerator + 2**prefix
        prefix += exponent
    delta = 2**prefix - 3 ** len(word)
    values = [numerator]
    for exponent in word:
        new = 3 * values[-1] + delta
        require(new % 2**exponent == 0, 'rotation lost integer numerator')
        values.append(new // 2**exponent)
    require(values.pop() == numerator, 'rotation failed to close')
    common = gcd(abs(delta), numerator)
    require(reduce(gcd, values) == common, 'original whole-gcd identity failed')
    return delta, values, common


def marked_polynomial(values: list[int]) -> Counter[tuple[int, int]]:
    result = Counter({(0, 0): 1})
    for value in values:
        added = Counter({(s + 1, t + value): count for (s, t), count in result.items()})
        result.update(added)
    return result


def support_counts(values: list[int]) -> tuple[int, int]:
    """Complete cardinality-indexed bitsets; used only on the small controls."""
    require(all(v > 0 for v in values), 'bitsets require positive values')
    support = [1] + [0] * len(values)
    for j, value in enumerate(values):
        for s in range(j + 1, 0, -1):
            support[s] |= support[s - 1] << value
    projected = 0
    for row in support:
        projected |= row
    return projected.bit_count(), sum(row.bit_count() for row in support)


def transport(word: list[int], vector: list[int]) -> list[int]:
    return [2 ** word[i - 1] * vector[i - 1] for i in range(len(word))]


def marker_matrix(word: list[int]) -> list[list[int]]:
    length = len(word)
    rows = []
    for t in range(length):
        rows.append([2 ** sum(word[(i + j) % length] for j in range(t)) for i in range(length)])
    return rows


def exact_rank(rows: list[list[int]]) -> int:
    matrix = [[Fraction(value) for value in row] for row in rows]
    rank = 0
    for column in range(len(matrix[0])):
        pivot = next((i for i in range(rank, len(matrix)) if matrix[i][column]), None)
        if pivot is None:
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        scale = matrix[rank][column]
        matrix[rank] = [value / scale for value in matrix[rank]]
        for i in range(rank + 1, len(matrix)):
            scale = matrix[i][column]
            matrix[i] = [a - scale * b for a, b in zip(matrix[i], matrix[rank], strict=True)]
        rank += 1
    return rank


def run_short_checks(checker: Checker) -> None:
    word = [1, 1, 1, 3, 1, 3]
    delta, numerators, common = original_orbit(word)
    checker.check('six-letter original data',
                  (delta, common, numerators) ==
                  (295, 5, [905, 1505, 2405, 3755, 1445, 2315]) and primitive(word))
    polynomial = marked_polynomial(numerators)
    counts = support_counts([value // common for value in numerators])
    checker.check('complete small support and equal-cardinality collision',
                  counts == (63, 63) and polynomial[(3, 6165)] == 2)
    projected = {value for _, value in polynomial}
    checker.check('independent bitset and explicit polynomial counts agree',
                  counts == (len(projected), len(polynomial)))
    left = Counter({(s, 3 * value + s * delta): count
                    for (s, value), count in polynomial.items()})
    targets = [2**e * numerators[(i + 1) % len(word)] for i, e in enumerate(word)]
    checker.check('cardinality-marked identity retains incoming-edge targets',
                  left == marked_polynomial(targets))
    wrong = [2**e * numerators[(i + 2) % len(word)] for i, e in enumerate(word)]
    checker.check('shifted-target negative control breaks the identity',
                  left != marked_polynomial(wrong))
    checker.check('whole-gcd spacing and projection direction',
                  common * (counts[0] - 1) <= sum(numerators)
                  and counts[0] <= counts[1] <= (len(word) + 1) * counts[0])

    z = [1, 1, -1, 1, -1, -1]
    vectors = [z]
    for _ in range(len(word)):
        vectors.append(transport(word, vectors[-1]))
    cards = [sum(vector) for vector in vectors]
    dots = [sum(a * b for a, b in zip(vector, numerators, strict=True))
            for vector in vectors]
    checker.check('collision loses marked invariance at the second marker',
                  cards[:3] == [0, 0, -24] and dots[:4] == [0, 0, 0, -7080])
    checker.check('all retained transport carries and the cyclic endpoint',
                  all(dots[t + 1] == 3 * dots[t] + delta * cards[t]
                      for t in range(len(word)))
                  and vectors[-1] == [2**sum(word) * value for value in z])
    divisor = reduce(gcd, vectors[1])
    checker.check('maximal common dyadic division increases coefficient mass',
                  divisor == 2 and sum(abs(value // divisor) for value in vectors[1]) == 12
                  and sum(abs(value) for value in z) == 6)
    matrix = marker_matrix(word)
    recovered = [sum(3 ** (len(word) - 1 - t) * row[i] for t, row in enumerate(matrix))
                 for i in range(len(word))]
    checker.check('small marker rank and numerator recovery',
                  exact_rank(matrix) == 6 and recovered == numerators)

    trivial = [2] * 5
    td, tr, tg = original_orbit(trivial)
    checker.check('repeated trivial word has small support and rank one',
                  not primitive(trivial) and tg == td
                  and support_counts([v // tg for v in tr]) == (6, 6)
                  and exact_rank(marker_matrix(trivial)) == 1)
    negative = [1, 1, 1, 2, 1, 1, 4]
    nd, nr, ng = original_orbit(negative)
    checker.check('attained negative conductor is outside the positive consumer',
                  nd == -139 and ng == 139 and nr[0] == 2363
                  and support_counts([v // ng for v in nr])[0] == 112)


def run_retained_controls(checker: Checker) -> None:
    asset = Path(__file__).parent / 'assets' / 'transport_controls.json'
    controls = json.loads(asset.read_text())['controls']
    require([row['K'] for row in controls] == [26, 6687], 'missing retained control')
    for row in controls:
        word, q, initial = row['word'], row['q'], row['initial']
        length, total = len(word), sum(word)
        values = []
        current = initial
        exact = True
        for exponent in word:
            values.append(current)
            numerator = 3 * current + q
            exact &= exponent == (numerator & -numerator).bit_length() - 1
            require(numerator % 2**exponent == 0, 'retained edge division is not exact')
            current = numerator // 2**exponent
        label = f'{length}-letter'
        checker.check(f'{label} exact positive first-return itinerary',
                      exact and current == initial and len(set(values)) == length
                      and all(v > 0 and v % 2 == 1 for v in values) and primitive(word))
        checker.check(f'{label} specified coprime positive cell',
                      (length, total) == (row['K'], row['A']) and gcd(length, total) == 1
                      and length < total < 2 * length and 2**total > 3**length)
        checker.check(f'{label} extrema and total mass',
                      min(values) == initial and max(values) == row['maximum']
                      and sum(values) == row['sum'])
        delta, numerators, common = original_orbit(word)
        checker.check(f'{label} denominator and whole original gcd',
                      q > 1 and gcd(q, initial) == 1 and common * q == delta
                      and q * numerators[0] == delta * initial
                      and all(r == common * a for r, a in zip(numerators, values, strict=True)))
        capacity = (length + 1) * (1 + sum(values))
        if length == 26:
            counts = support_counts(values)
            checker.check('coprime small control has complete marked support below trial',
                          counts == (row['subset_count'], row['marked_count'])
                          and counts[1] * 5**length < 8**length and initial > q)
        else:
            checker.check('large full-rank control defeats the marked growth threshold',
                          length >= 4096 and capacity == row['marked_capacity']
                          and capacity < 2**48 and capacity * 5**length < 8**length)
            checker.check('large control retains almost all the original conductor',
                          delta > 2 ** (total - 1) and q < 2**19
                          and common > 2 ** (total - 20)
                          and common**8 > 2 ** (7 * total + 8))
            checker.check('large rational control does not have integral unit states',
                          initial < q and Fraction(numerators[0], delta) == Fraction(265, 373019))


def run_two_period_control(checker: Checker) -> None:
    p, q = 8, 9
    blocks = 2 * p * q
    bits = [int((j % 2 == 0 and (j // 2) % p == 0)
                or (j % 2 == 1 and ((j - 1) // 2) % q == 0))
            for j in range(blocks)]
    word = [e for j in range(blocks) for e in (2, 1, 2 + bits[(j + 1) % blocks] - bits[j])]
    delta, numerators, common = original_orbit(word)
    length = len(word)
    capacity = sum(numerators) // common + 1
    checker.check('retained two-period support capacity has the original denominator',
                  (length, sum(word)) == (432, 720) and primitive(word)
                  and delta > common and max(numerators) < 24 * delta
                  and capacity == 12167027386567590668220106667307442974145336708262827)
    checker.check('two-period marked capacity also refutes rational-word growth',
                  (length + 1) * capacity * 5**length < 8**length)


def run_consumers(checker: Checker) -> None:
    checker.check('unmarked consumer endpoint and decreasing ratio',
                  2**12 * 2048**16 * 15**2048 < 16**2048
                  and 15 * 2049**16 < 16 * 2048**16)
    checker.check('marked projection loss is affordable from eight onward',
                  8**8 >= 2 * 9 * 5**8 and Fraction(8, 5) > Fraction(10, 9))
    checker.check('marked consumer endpoint and decreasing ratio',
                  2**13 * 4096**17 * 15**4096 < 16**4096
                  and 15 * 4097**17 < 16 * 4096**17)


def main() -> int:
    evidence_parser(__doc__).parse_args()
    checker = Checker()
    run_short_checks(checker)
    run_retained_controls(checker)
    run_two_period_control(checker)
    run_consumers(checker)
    run_dual_heights(checker)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
