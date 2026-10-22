"""Exact controls for the integral-lattice attempt and relation consumer.

Run from the repository root with uv run --no-sync python -O and this path.
Full deterministic coverage: the declared relation box; every positive-cell
composition with 2 <= K <= 6 and K < A <= 2K; two retained odd subsolutions.
Arithmetic uses standard-library integers and fractions and tools.Checker.
Runtime is a few seconds. There is no extraction theorem, cycle census,
source-proof verification, or infinite conclusion from sampling.
"""

from __future__ import annotations

import json
from collections import Counter
from collections.abc import Iterator, Sequence
from fractions import Fraction
from itertools import combinations, product
from math import comb, gcd, lcm
from pathlib import Path
from typing import TypedDict

from tools import Checker, evidence_parser


class SmallControl(TypedDict):
    """Exact five-row witness and its expected arithmetic."""

    word: list[int]
    states: list[int]
    edge_residuals: list[int]
    rational_numerators: list[int]
    delta: int
    rho: int
    gcd: int


class TailControl(TypedDict):
    """Construction parameters and expected large-control statistics."""

    initial: int
    initial_ones: int
    block: list[int]
    copies: int
    length: int
    exponent_sum: int
    terminal_exponent: int
    circuits: int
    minimum_defects: int
    gcd: int
    denominator_bits: int
    nonzero_residual_rows: int
    first_states: list[int]
    first_residuals: list[int]


def require(ok: bool, message: str) -> None:
    """Reject an invalid construction even under optimized Python."""
    if not ok:
        raise ArithmeticError(message)


def monomials(u: int, v: int) -> tuple[int, int]:
    """Clear the denominators of a signed exponent vector."""
    return (
        2 ** max(u, 0) * 3 ** max(v, 0),
        2 ** max(-u, 0) * 3 ** max(-v, 0),
    )


def reduce_relation(a: int, k: int, u: int, v: int) -> tuple[int, int, int]:
    """Preserve the relation and determinant while bounding both heights."""
    if min(a, k) <= 0 or 2**a <= 3**k:
        raise ValueError('Require a positive cell.')
    determinant = a * v + k * u
    if determinant == 0 or abs(determinant) > a * k:
        raise ValueError('Require 0 < |A v + K u| <= A K.')
    if determinant < 0:
        u, v = -u, -v
        determinant = -determinant
    quotient, residue = divmod(u, a)
    other = v + quotient * k
    if 2 * k * residue <= a * k + determinant:
        return residue, other, determinant
    return residue - a, other + k, determinant


def check_relations(checker: Checker) -> None:
    """Check every signed relation in the declared finite box."""
    preserved = height = nonzero = strict_bound = True
    cases = nontrivial = minus = 0
    for k in range(1, 13):
        for a in range(k + 1, 2 * k + 1):
            delta = 2**a - 3**k
            if delta <= 0:
                continue
            for u, v in product(range(-a, a + 1), range(-k, k + 1)):
                determinant = a * v + k * u
                if determinant == 0 or abs(determinant) > a * k:
                    continue
                r, s, size = reduce_relation(a, k, u, v)
                p, q = monomials(r, s)
                old_p, old_q = monomials(u, v)
                preserved &= a * s + k * r == size == abs(determinant)
                height &= max(p, q) ** (2 * k) <= 2 ** (a * k + size)
                for sign in (1, -1):
                    modulus = gcd(delta, old_p - sign * old_q)
                    difference = p - sign * q
                    nonzero &= difference != 0
                    preserved &= difference % modulus == 0
                    extra = 0 if sign == 1 else 2 * k
                    strict_bound &= abs(difference) ** (2 * k) < 2 ** (
                        a * k + size + extra
                    )
                    cases += 1
                    nontrivial += modulus > 1
                    minus += sign == -1
    checker.check(
        'relation/sign box coverage', (cases, nontrivial, minus) == (32008, 4494, 16004)
    )
    checker.check('original modulus, sign and nonzero determinant preserved', preserved)
    checker.check('reduced monomial heights by exact powers', height)
    checker.check('cleared binomials are nonzero', nonzero)
    checker.check('both strict signed-relation bounds', strict_bound)
    rejected = 0
    for args in ((5, 3, 5, -3), (5, 3, 10, 0), (3, 2, 1, 0)):
        try:
            reduce_relation(*args)
        except ValueError:
            rejected += 1
    checker.check(
        'parallel, oversized and negative-cell inputs rejected', rejected == 3
    )
    checker.check(
        'integer threshold base, induction margin and stated-floor comparison',
        2**11 > 88 + 112 * 12 > 112 and 2048 < 72000000000,
    )


def words(a: int, k: int) -> Iterator[tuple[int, ...]]:
    """Enumerate every ordered positive composition of the cell."""
    for cuts in combinations(range(1, a), k - 1):
        ends = (0, *cuts, a)
        yield tuple(ends[i + 1] - ends[i] for i in range(k))


def numerator(word: Sequence[int], carries: Sequence[int] | None = None) -> int:
    """Compute the affine return numerator by exact prefix accumulation."""
    carries = [1] * len(word) if carries is None else carries
    value, power_two = 0, 1
    for e, carry in zip(word, carries, strict=True):
        value = 3 * value + carry * power_two
        power_two *= 2**e
    return value


def rational_rows(
    word: Sequence[int],
    carries: Sequence[int] | None = None,
) -> list[Fraction]:
    """Solve the prescribed cyclic edge equations over the rationals."""
    carries = [1] * len(word) if carries is None else carries
    delta = 2 ** sum(word) - 3 ** len(word)
    first = Fraction(numerator(word, carries), delta)
    value, rows = first, []
    for e, carry in zip(word, carries, strict=True):
        rows.append(value)
        value = (3 * value + carry) / 2**e
    require(value == first, 'Rational return failed.')
    return rows


def matrix(word: Sequence[int]) -> list[list[int]]:
    """Build the whole cycle lattice with the stated row shift."""
    k = len(word)
    result = [[0] * k for _ in word]
    for i in range(k):
        result[i][i] = 2 ** word[i - 1]
        result[i][(i - 1) % k] -= 3
    return result


def apply_matrix(
    mat: Sequence[Sequence[int]],
    vector: Sequence[int | Fraction],
) -> list[int | Fraction]:
    """Apply an integer matrix without floating-point conversion."""
    return [sum(a * b for a, b in zip(row, vector, strict=True)) for row in mat]


def determinant(mat: Sequence[Sequence[int]]) -> Fraction:
    """Evaluate a determinant by exact rational elimination."""
    rows = [[Fraction(entry) for entry in row] for row in mat]
    value = Fraction(1)
    for col in range(len(rows)):
        pivot = next((i for i in range(col, len(rows)) if rows[i][col]), None)
        if pivot is None:
            return Fraction(0)
        if pivot != col:
            rows[pivot], rows[col] = rows[col], rows[pivot]
            value = -value
        diagonal = rows[col][col]
        value *= diagonal
        for i in range(col + 1, len(rows)):
            ratio = rows[i][col] / diagonal
            rows[i] = [a - ratio * b for a, b in zip(rows[i], rows[col], strict=True)]
    return value


def check_small_matrices(checker: Checker) -> None:
    """Check every positive cell and composition in the declared small box."""
    determinants = minors = denominators = inverses = binary = True
    count = expected = 0
    nontrivial_gcd = False
    for k in range(2, 7):
        for a in range(k + 1, 2 * k + 1):
            delta = 2**a - 3**k
            if delta <= 0:
                continue
            expected += comb(a - 1, k - 1)
            for word in words(a, k):
                count += 1
                mat = matrix(word)
                determinants &= determinant(mat) == delta
                minor_two = determinant([row[1:] for row in mat[1:]])
                minor_three = determinant([row[:-1] for row in mat[1:]])
                minors &= (
                    minor_two == 2 ** sum(word[:-1])
                    and minor_three == (-3) ** (k - 1)
                    and gcd(int(minor_two), int(minor_three)) == 1
                )
                rows = rational_rows(word)
                common = gcd(delta, numerator(word))
                nontrivial_gcd |= 1 < common < delta
                denominators &= (
                    apply_matrix(mat, rows) == [1] * k
                    and lcm(*(x.denominator for x in rows)) == delta // common
                    and all(x.denominator == delta // common for x in rows)
                )
                for j in range(k):
                    carries = [int(i == j) for i in range(k)]
                    column = rational_rows(word, carries)
                    inverses &= all(x > 0 for x in column)
                    inverses &= apply_matrix(mat, column) == [
                        carries[i - 1] for i in range(k)
                    ]
                binary_superstable = all(
                    any(x > 1 for x in apply_matrix(mat, support))
                    for support in product((0, 1), repeat=k)
                    if any(support)
                )
                binary &= binary_superstable == (max(word) >= 3)
    checker.check('complete positive-cell composition box', count == expected == 1145)
    checker.check(
        'original determinant and coprime maximal minors', determinants and minors
    )
    checker.check(
        'positive inverse columns with edge/row convention retained', inverses
    )
    checker.check(
        'original common denominator, including proper nontrivial gcds',
        denominators and nontrivial_gcd,
    )
    checker.check('binary firing criterion with every support tested', binary)


def residuals(word: Sequence[int], states: Sequence[int]) -> list[int]:
    """Return residuals in edge order, before the matrix's row shift."""
    return [
        3 * value + 1 - 2**e * states[(i + 1) % len(word)]
        for i, (e, value) in enumerate(zip(word, states, strict=True))
    ]


def check_small_control(checker: Checker, control: SmallControl) -> None:
    """Reconstruct the five-row counterexample and its strict energy drop."""
    word, states = control['word'], control['states']
    delta = 2 ** sum(word) - 3 ** len(word)
    rho = numerator(word)
    exact_rows = rational_rows(word)
    edge_residuals = residuals(word, states)
    checker.check(
        'five-row original conductor, numerator and rational states',
        (delta, rho, gcd(delta, rho))
        == (control['delta'], control['rho'], control['gcd'])
        and exact_rows == [Fraction(x, delta) for x in control['rational_numerators']],
    )
    checker.check(
        'distinct positive odd units and exact nonzero residual',
        len(set(states)) == len(states)
        and all(x > 1 and x % 6 in (1, 5) for x in states)
        and edge_residuals == control['edge_residuals']
        and any(edge_residuals)
        and all(r >= 0 and r % 2 == 0 for r in edge_residuals),
    )
    difference = [x - z for x, z in zip(exact_rows, states, strict=True)]
    mat = matrix(word)
    energy_drop = sum(x * x for x in exact_rows) - sum(x * x for x in difference)
    exact_drop = sum(z * z + 2 * z * y for z, y in zip(states, difference, strict=True))
    checker.check(
        'whole-lattice residual and strict energy decrease',
        apply_matrix(mat, difference)
        == [edge_residuals[i - 1] for i in range(len(word))]
        and all(x > 0 for x in difference)
        and energy_drop == exact_drop > 0,
    )
    checker.check(
        'reject replacing inequalities by exact original branches',
        2 ** word[1] * states[2] != 3 * states[1] + 1
        and not all(r == 0 for r in edge_residuals),
    )


def rounded_unit_step(n: int, exponent: int) -> int:
    """Find and certify the largest admissible positive unit modulo six."""
    value = (3 * n + 1) // (2**exponent)
    if value % 2 == 0:
        value -= 1
    if value % 3 == 0:
        value -= 2
    require(value > 0 and value % 6 in (1, 5), 'Invalid rounded unit.')
    next_unit = value + (2 if value % 6 == 5 else 4)
    require(
        2**exponent * value <= 3 * n + 1 < 2**exponent * next_unit,
        'Not the maximal unit.',
    )
    return value


def check_tail(checker: Checker, control: TailControl) -> None:
    """Reconstruct the large word and stream every state and residual."""
    n, copies = control['initial'], control['copies']
    opening, block = control['initial_ones'], tuple(control['block'])
    require(opening == 8 and block == (1, 1, 2, 1, 1, 1, 2), 'Construction changed.')
    require(
        (n + 1) % 512 == 0 and n % 6 in (1, 5) and n >= 511, 'Invalid initial state.'
    )
    prefix = (1,) * opening + block * copies
    k = len(prefix) + 1
    power_three = 3**k
    a = power_three.bit_length()
    delta = 2**a - power_three
    final_e = a - sum(prefix)
    checker.check(
        'large primitive word and certified positive cell gap',
        (k, a, final_e)
        == (control['length'], control['exponent_sum'], control['terminal_exponent'])
        and final_e > 3
        and k < a < 2 * k
        and 0 < 2 * n * delta < power_three,
    )
    value, largest, second = n, n, 0
    first_states, first_residuals = [n], []
    nonzero = 0
    rho, power_two = 0, 1
    ordered = units = carries = exact_opening = True
    for i, e in enumerate(prefix):
        nxt = rounded_unit_step(value, e)
        residual = 3 * value + 1 - 2**e * nxt
        nonzero += residual != 0
        units &= nxt > n and nxt % 6 in (1, 5)
        carries &= 0 <= residual <= (6 if e == 1 else 14) and residual % 2 == 0
        if i < opening:
            exact_opening &= residual == 0
        if e == 1:
            ordered &= nxt > largest
            second, largest = largest, nxt
        else:
            ordered &= second < nxt < largest
            second = nxt
        if len(first_states) < 11:
            first_states.append(nxt)
        if len(first_residuals) < 11:
            first_residuals.append(residual)
        rho = 3 * rho + power_two
        power_two *= 2**e
        value = nxt
    closing = 3 * value + 1 - 2**final_e * n
    nonzero += closing != 0
    rho = 3 * rho + power_two
    common = gcd(delta, rho)
    checker.check(
        'large control: exact opening and bounded odd-unit carries',
        units and carries and exact_opening,
    )
    checker.check(
        'large control: all states distinct by disjoint insertion intervals', ordered
    )
    checker.check(
        'large control: strict closing row and rational gap',
        closing >= 2
        and closing % 2 == 0
        and rho > n * delta
        and 2 * value * power_two > (2 * n + 1) * 3 ** len(prefix),
    )
    checker.check(
        'large control: original gcd and denominator retained',
        common == control['gcd'] == 1
        and (delta // common).bit_length() == control['denominator_bits'],
    )
    circuits = Counter(
        {(11, 1): 1, (3, 1): copies - 1, (4, 1): copies, (1, final_e - 1): 1}
    )
    # Reconstruct the circuit list from letters independently of that formula.
    actual, run = Counter(), 1
    for e in (*prefix, final_e):
        if e == 1:
            run += 1
        else:
            actual[(run, e - 1)] += 1
            run = 1
    total = sum(actual.values())
    checker.check(
        'large control: circuit complexity and residual coverage',
        actual == circuits
        and total == control['circuits']
        and total - max(actual.values()) == control['minimum_defects']
        and nonzero == control['nonzero_residual_rows']
        and first_states == control['first_states']
        and first_residuals == control['first_residuals'],
    )
    ratios = [Fraction(2 ** sum(block[:j]), 3**j) for j in range(len(block))]
    negative_budget = sum(
        (5 if e == 1 else 13) * t / 3 for e, t in zip(block, ratios, strict=True)
    )
    negative_budget /= 1 - Fraction(2 ** sum(block), 3 ** len(block))
    checker.check(
        'uniform tail budget and positive-slack base are exact',
        negative_budget == Fraction(16511, 1675) < 10
        and 1 - 11 * Fraction(2, 3) ** 8 == Fraction(3745, 6561) > Fraction(1, 2),
    )


def main() -> int:
    """Run all declared exact checks and propagate any failure."""
    evidence_parser(__doc__, quick=False).parse_args()
    controls = json.loads(
        (Path(__file__).parent / 'assets' / 'controls.json').read_text()
    )
    checker = Checker()
    check_relations(checker)
    check_small_matrices(checker)
    check_small_control(checker, controls['small'])
    check_tail(checker, controls['tail'])
    return checker.finish()


if __name__ == '__main__':
    raise SystemExit(main())
