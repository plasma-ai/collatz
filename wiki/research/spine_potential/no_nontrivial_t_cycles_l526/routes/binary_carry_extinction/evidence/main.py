"""Exact evidence for binary carry division and its failed period supplier.

Run from the repository root:
uv run --no-sync python -O wiki/research/spine_potential/no_nontrivial_t_cycles_l526/routes/binary_carry_extinction/evidence/main.py

The full deterministic check takes a few seconds. It uses only exact
integers/Fractions and the shared tools harness, and writes no output files.
It checks finite identity grids, the complete one-exception path, and three
explicit primitive uniform-forcing controls. The general proofs, including
the infinite family and the qualified height implication, are on the page.
No unrestricted cycle search or unit-forcing extinction bound is certified.
"""

from __future__ import annotations

from fractions import Fraction
from itertools import pairwise, product
from math import comb, gcd

from tools import Checker, evidence_parser

PATH = (
    41, 31, 47, 71, 107, 161, 121, 91, 137, 103, 155, 233, 175, 263,
    395, 593, 445, 167, 251, 377, 283, 425, 319, 479, 719, 1079, 1619,
    2429, 911, 1367, 2051, 3077, 577, 433, 325, 61, 23, 35, 53, 5,
)


def require(condition: bool, message: str) -> None:
    """Reject malformed exact data even when Python optimization is enabled."""
    if not condition:
        raise ValueError(message)


def rows(word: list[int], values: list[int]) -> list[int]:
    """Evaluate all original cyclic row equations at an integer vector."""
    require(bool(word) and len(word) == len(values), 'row dimensions')
    return [
        (values[(i + 1) % len(word)] << exponent) - 3 * values[i]
        for i, exponent in enumerate(word)
    ]


def divide(word: list[int], carry: list[int]) -> list[int]:
    """Remove the simultaneous lowest binary digits of the recovered states."""
    require(len(word) == len(carry), 'division dimensions')
    bits = [value % 2 for value in carry]
    return [
        (value + 3 * bits[i] - (bits[(i + 1) % len(word)] << exponent)) // 2
        for i, (exponent, value) in enumerate(zip(word, carry, strict=True))
    ]


def numerator(word: list[int], carry: list[int] | None = None) -> int:
    """Compute the original Cramer numerator for the displayed forcing."""
    if carry is None:
        carry = [1] * len(word)
    require(len(word) == len(carry), 'numerator dimensions')
    value, scale = 0, 1
    for exponent, forcing in zip(word, carry, strict=True):
        value = 3 * value + scale * forcing
        scale <<= exponent
    return value


def primitive(word: list[int]) -> bool:
    """Linear prefix-function period test; no enumeration of rotations."""
    require(bool(word), 'nonempty word')
    prefix = [0] * len(word)
    for i in range(1, len(word)):
        j = prefix[i - 1]
        while j and word[i] != word[j]:
            j = prefix[j - 1]
        if word[i] == word[j]:
            j += 1
        prefix[i] = j
    period = len(word) - prefix[-1]
    return period == len(word) or len(word) % period != 0


def compositions(total: int, length: int):
    """Yield every ordered positive composition with the given dimensions."""
    if length == 1:
        yield [total]
        return
    for first in range(1, total - length + 2):
        for rest in compositions(total - first, length - 1):
            yield [first, *rest]


def run_identity_grid(checker: Checker) -> None:
    """Check recovery and the full original gcd on the complete finite grid."""
    identity = recovery = whole_gcd = box = True
    count = 0
    expected = sum(
        comb(total - 1, length - 1)
        for length in range(1, 7)
        for total in range(length + 1, 2 * length + 1)
        if 2**total > 3**length
    )
    for length in range(1, 7):
        for total in range(length + 1, 2 * length + 1):
            delta = 2**total - 3**length
            if delta <= 0:
                continue
            for word in compositions(total, length):
                count += 1
                rho = numerator(word)
                orbit = [rho]
                for exponent in word:
                    lifted = 3 * orbit[-1] + delta
                    require(lifted % 2**exponent == 0, 'rotation numerator divisibility')
                    orbit.append(lifted >> exponent)
                require(orbit.pop() == rho, 'rotation closure')
                carry, digits = [1] * length, [0] * length
                common = gcd(delta, rho)
                for height in range(11):
                    scale = 2**height
                    value = numerator(word, carry)
                    identity &= scale * value == rho - delta * digits[0]
                    whole_gcd &= gcd(delta, value) == common
                    recovery &= all(
                        left + scale * right == 1
                        for left, right in zip(rows(word, digits), carry, strict=True)
                    )
                    inverse = pow(delta, -1, scale) if scale > 1 else 0
                    recovery &= digits == [r * inverse % scale for r in orbit]
                    box &= all(
                        1 - 2**exponent <= value <= 2
                        for exponent, value in zip(word, carry, strict=True)
                    )
                    bits = [value % 2 for value in carry]
                    digits = [
                        value + scale * bit
                        for value, bit in zip(digits, bits, strict=True)
                    ]
                    carry = divide(word, carry)
    checker.check('complete positive composition grid: 1146 words, eleven heights',
                  count == expected == 1146)
    checker.check('Cramer identity preserves the unit multiplier at every tested height', identity)
    checker.check('full row recovery agrees with independent 2-adic residues', recovery)
    checker.check('the entire original gcd is retained, including zero numerators', whole_gcd)
    checker.check('unit-start carry vectors remain in the stated finite box', box)

    fixed = True
    for word in ([2], [1, 2], [1, 1, 1, 3, 1, 3]):
        for mask in product((0, 1), repeat=len(word)):
            carry = [-value for value in rows(word, list(mask))]
            fixed &= divide(word, carry) == carry
    checker.check('negative binary vectors give the predicted nonzero fixed carry states', fixed)

    word = [1, 1, 1, 3, 1, 3]
    first = divide(word, [1] * len(word))
    corrupt = first.copy()
    corrupt[0] += 1
    delta = 2**sum(word) - 3**len(word)
    checker.check('a changed carry breaks the original-conductor recovery identity',
                  2 * numerator(word, corrupt) != numerator(word) - delta)


def run_attained_controls(checker: Checker) -> None:
    """Check actual signed cycles and the retained one-exception integer path."""
    word = [2] * 10
    checker.check('repeated trivial unit cycles refute a period bound without primitivity',
                  not primitive(word) and divide(word, [1] * 10) == [0] * 10)
    word = [1, 2]
    points = [-5, -7]
    carry = [1, 1]
    for height in range(4):
        require(carry == rows(word, [point // 2**height for point in points]),
                'negative unit cycle coarsening')
        carry = divide(word, carry)
    checker.check('the negative attained cycle has a nonzero terminal vector',
                  carry == [1, -1] and divide(word, carry) == carry)

    points = list(PATH)
    word = []
    exact_path = True
    for point, successor in pairwise(points):
        lifted = 3 * point + 1
        exponent = (lifted & -lifted).bit_length() - 1
        exact_path &= lifted >> exponent == successor
        word.append(exponent)
    word.append(3)
    forcing = rows(word, points)
    height = max(points).bit_length()
    checker.check('the retained full path has exactly one nonunit closing row',
                  exact_path and forcing == [1] * 39 + [313]
                  and len(set(points)) == 40
                  and all(point > 1 and point % 2 and point % 3 for point in points))
    checker.check('the path labels are primitive with the displayed positive corridor',
                  primitive(word) and (len(word), sum(word), height) == (40, 68, 12)
                  and 2**sum(word) > 3**len(word))
    carry, unit = forcing, [1] * 40
    for h in range(height):
        require(carry == rows(word, [point >> h for point in points]),
                'path integer quotient recovery')
        carry, unit = divide(word, carry), divide(word, unit)
    checker.check('complete integer path coarsening extinguishes at exactly twelve',
                  not any(carry) and any(rows(word, [point >> 11 for point in points])))
    checker.check('unit forcing leaves exactly the three stated closing defects',
                  [(i, value) for i, value in enumerate(unit) if value]
                  == [(35, -6), (36, 1), (38, 2)])
    delta = 2**68 - 3**40
    checker.check('the path control keeps its original gcd and is outside the integral domain',
                  delta == 282990239720295897055
                  and gcd(delta, numerator(word)) == gcd(delta, 312) == 1)


def family_data(r: int) -> tuple[list[int], list[int], int]:
    """Construct the primitive two-period word and its integer forcing cycle."""
    s = r + 1
    require(r >= 8, 'family lower parameter')
    decoration = [
        int(i % period == 0) for i in range(r * s) for period in (r, s)
    ]
    word = [
        exponent
        for j, value in enumerate(decoration)
        for exponent in (2, 1, 2 + decoration[(j + 1) % len(decoration)] - value)
    ]
    fr, fs = 32**(2 * r) - 27**(2 * r), 32**(2 * s) - 27**(2 * s)
    start = Fraction(29, 2) * (
        Fraction(1, 5) + Fraction(27**(2 * r - 1), fr)
        + Fraction(32 * 27**(2 * s - 2), fs)
    )
    q, point = start.denominator, start.numerator
    points = []
    for exponent in word:
        points.append(point)
        lifted = 3 * point + q
        require(lifted % 2**exponent == 0, 'family integer transition')
        point = lifted >> exponent
    require(point == points[0], 'family closes')
    return word, points, q


def run_family_controls(checker: Checker) -> None:
    """Check whole words, original denominators and selected binary divisions."""
    structural = box = division = original = unit_box = True
    summaries = []
    for parameter in (8, 32, 74):
        word, points, q = family_data(parameter)
        length, total = len(word), sum(word)
        height = max(points).bit_length()
        delta = 2**total - 3**length
        rho = numerator(word)
        structural &= (
            primitive(word) and len(set(points)) == length
            and all(point % 2 and point % 3 for point in points)
            and (length, total) == (6 * parameter * (parameter + 1),
                                    10 * parameter * (parameter + 1))
            and rows(word, points) == [q] * length
        )
        original &= (
            q > 1 and gcd(q, 6) == 1 and rho * q == delta * points[0]
            and delta // gcd(delta, rho) == q
        )
        box &= (
            min(points) * 40 > 97 * q and max(points) < 14 * q
            and height <= 20 * parameter + 6 and 5 * height < 3 * length
        )
        # Sample transitions directly from the original integer states.
        # The proof supplies the other heights; no long simulation is implied.
        for h in sorted({0, 1, 2, height // 2, height - 1, height, height + 1}):
            carry = rows(word, [point >> h for point in points])
            division &= divide(word, carry) == rows(word, [point >> (h + 1) for point in points])
        division &= (
            any(rows(word, [point >> (height - 1) for point in points]))
            and not any(rows(word, [point >> height for point in points]))
        )
        unit = [1] * length
        for _ in range(12):
            unit = divide(word, unit)
        unit_box &= any(unit) and all(
            1 - 2**exponent <= value <= 2
            for exponent, value in zip(word, unit, strict=True)
        )
        summaries.append((length, total, height, q.bit_length()))
    checker.check('all three family words and actual odd-forcing cycles are primitive and exact', structural)
    checker.check('literal numerators recover each full original gcd and nonunit denominator', original)
    checker.check('all family states obey the proved constant real box and sublinear bit bound', box)
    checker.check('selected division transitions and the exact first extinction heights agree', division)
    checker.check('the original unit-forcing vectors remain nonzero in their finite boxes', unit_box)
    checker.check('complete displayed family summaries, including a period above the tail threshold',
                  summaries == [(432, 720, 165, 162), (6336, 10560, 646, 642),
                                (33300, 55500, 1486, 1482)])


def main() -> int:
    """Run every retained exact check and return the shared harness status."""
    evidence_parser(__doc__, quick=False).parse_args()
    checker = Checker()
    run_identity_grid(checker)
    run_attained_controls(checker)
    run_family_controls(checker)
    checker.check('exact dyadic comparison supplies the qualified extinction-height tail',
                  3**80 < 2**127 and 2**15 > 80 * (27 + 15 * 15)
                  and 2**15 > 80 * 15)
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
